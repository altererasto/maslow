# 20260707 CG438600 — Ajustes de compatibilidad con optimizaciones del simulador (OPT-1..OPT-12):
#   - COLUMN_MAPPING: agrega Rm_calculado, Rr_calculado (nombres sin unicode) como aliases.
#   - _leer_csv_robusto: ya usa comment='#' para ignorar encabezados de metadatos.
#   - calcular_tasas_demograficas: np.mean en lugar de calcular_media en rutas criticas.
#   - No requiere otros cambios: el analytics lee CSVs, no objetos del simulador.

"""
# 20260413 CG438592 - Ver listado completo de cambios en documento adjunto.
# Cambios: captions, N_sims, vlines, correlaciones entradas/salidas, Energia en
# necesidades, Persona en P4, P5 umbral, P9 tipo recurso, P10 R/N en heatmap,
# P14 leyenda colores, MultiGraph redes, encabezados metadatos CSV.
maslow_analytics_integrado.py
==============================
Programa unificado de análisis post-simulación para el modelo Maslow ABM.

20260411 CG438591 — SOPORTE PARA SIMULACIONES TRUNCADAS (MULTI-LOTE)
    _cargar_individuales() ahora asigna un Simulacion_ID compuesto
    "{sim_id}_{timestamp}" para evitar colisiones entre lotes distintos
    que comparten el mismo número interno de simulación.
    Modo B funciona con archivos S*.csv de cualquier cantidad de lotes.

Integra funcionalidades de:
  - 202512181523_MaslowAnalytics.py  (estadísticas, redes, Gompertz, fragilidad,
                                      normalización, correlaciones, gráficos interactivos)
  - analisis_maslow.py               (20 preguntas de investigación)

Archivos de entrada (en el directorio de trabajo o ruta indicada):
  - datos_simulacion_ACUMULADO_*.csv
  - muertes_ACUMULADO_*.csv
  - relaciones_ACUMULADO_*.csv
  - cambios_energia_ACUMULADO_*.csv
  - parches_transito_ACUMULADO_*.csv
  - tabla_tiempo_real_ACUMULADO_*.csv      (opcional)
  - parametros_simulacion_ACUMULADO_*.csv  (opcional)
  - factores_detallados_ACUMULADO_*.csv    (opcional)

Salidas:
  - reporte_investigacion_AAAAMMDD_HHMMSS.csv
  - reporte_investigacion_AAAAMMDD_HHMMSS.txt
  - estadisticas_completas_AAAAMMDD_HHMMSS.csv
  - tabla_normalizada_AAAAMMDD_HHMMSS.csv
  - graficas/  (directorio con todas las gráficas PNG)
"""

# ======================================================================
# IMPORTACIONES
# ======================================================================
import os
import sys
import glob
import re
import math
import warnings
import hashlib
import unicodedata
from datetime import datetime
from collections import defaultdict

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import networkx as nx
from scipy import stats
from scipy.optimize import curve_fit, least_squares
from scipy.stats import pearsonr, spearmanr
from tabulate import tabulate
from tqdm import tqdm

try:
    import chardet
    CHARDET_AVAILABLE = True
except ImportError:
    CHARDET_AVAILABLE = False

try:
    from community import community_louvain
    COMMUNITY_LOUVAIN_AVAILABLE = True
except ImportError:
    COMMUNITY_LOUVAIN_AVAILABLE = False

warnings.filterwarnings('ignore')

# ======================================================================
# CONFIGURACIÓN GLOBAL
# ======================================================================
TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")
DIR_GRAFICAS = "graficas"
ARCHIVO_REPORTE_CSV = f"reporte_investigacion_{TIMESTAMP}.csv"
ARCHIVO_REPORTE_TXT = f"reporte_investigacion_{TIMESTAMP}.txt"
TICKS_PER_YEAR = 365

os.makedirs(DIR_GRAFICAS, exist_ok=True)


# ==============================================================================
# 20260413 CG438592 - HELPERS GLOBALES
# ==============================================================================

VARS_RESULTANTES = [
    'Poblacion_Total','Gini_Material','CV_Relacional',
    'Energia_Promedio','Seguridad_Promedio','Social_Promedio','Estima_Promedio',
    'AR_Activa','Total_Trucks','Total_wrench',
    'Muertos_30ticks','Nacimientos_30ticks',
    'Densidad_Promedio','Hazard_Muerte_Promedio','Hazard_Reproduccion_Promedio',
    'Renovables_restantes','No_Renovables_restantes',
]
VARS_ENTRADA = [
    'KillSwitch','ConcentratedResources','TortugasConcentradas',
    'NeedsGrowthFactor','disminucion','energiaminima',
    'ReproduccionSexual','Edad_Objetivo','NoRenovablesTotales',
]

_DESC_METODOS = {
    'spearman': 'r de Spearman: correlacion monotona entre variables. |r|>0.7 fuerte, 0.3-0.7 moderada, <0.3 debil. p<0.05 significativo.',
    'pearson':  'r de Pearson: correlacion lineal. r en [-1,1]. Asume normalidad y relacion lineal.',
    'gini':     'Indice de Gini: desigualdad en distribucion. G=0 igualdad perfecta, G=1 concentracion total.',
    'cv':       'CV (Coef. de Variacion): sigma/mu. CV>1 alta variabilidad (rol transitorio), CV<0.5 estable.',
    # 20260804: cambiado de curva de crecimiento poblacional P(t) a ley de
    # mortalidad por edad mu(a) -- ver changelog_maslow_v3.md, tarea 9. El
    # modelo no programa esta relacion; un buen ajuste es evidencia de que la
    # mortalidad emergente reproduce un patron robusto de poblaciones humanas
    # reales, no una confirmacion de que el modelo sea "mas realista".
    'gompertz': 'Gompertz mu(a)=K0*exp(d*a): riesgo de muerte crece exponencialmente con la edad. No implica ajuste perfecto en todo el rango -- desviaciones en mortalidad infantil/joroba juvenil/vejez son esperables y no invalidan el resultado.',
    'shannon':  'Shannon H: diversidad de categorias. H=0 una sola categoria, H_max=ln(N_cat).',
}

def _n_sims(df):
    if df is None or df.empty: return 0
    return df['Simulacion_ID'].nunique() if 'Simulacion_ID' in df.columns else 0

def _vlines_fin_sims(ax, df_sim, color='#888888', alpha=0.55, lw=0.9):
    """20260413: lineas verticales en tick final de cada simulacion."""
    if df_sim is None or df_sim.empty or 'Simulacion_ID' not in df_sim.columns: return
    tick_col = 'Tick' if 'Tick' in df_sim.columns else None
    if tick_col is None: return
    ticks_fin = df_sim.groupby('Simulacion_ID')[tick_col].max()
    ylims = ax.get_ylim()
    y_lbl = ylims[1] * 0.95 if ylims[1] > ylims[0] else 0
    for sid, tf in ticks_fin.items():
        ax.axvline(tf / 365.0 if tf > 1000 else tf, color=color,
                   linestyle=':', alpha=alpha, linewidth=lw)
        ax.text(tf / 365.0 if tf > 1000 else tf, y_lbl, str(sid)[:8],
                fontsize=6.5, color=color, ha='center', va='top', rotation=90)

def _caption(fig, pregunta='', desc='', n_sims=None, metodo_key=None):
    """20260413: pie de figura con pregunta, descripcion, N sims y metodo."""
    partes = []
    if pregunta: partes.append(f'Pregunta: {pregunta}')
    if desc:     partes.append(desc)
    if n_sims is not None: partes.append(f'N simulaciones: {n_sims}')
    if metodo_key and metodo_key in _DESC_METODOS:
        partes.append(_DESC_METODOS[metodo_key])
    if not partes: return
    import textwrap
    txt = ' | '.join(partes)
    lineas = textwrap.wrap(txt, 130)
    fig.text(0.5, -0.015 * len(lineas), '\n'.join(lineas),
             ha='center', va='top', fontsize=6.5, color='#555', style='italic')

def _leer_csv_con_meta(ruta):
    """Lee CSV ignorando lineas de comentario (#) del encabezado de metadatos."""
    import pandas as pd
    for enc in ['latin-1','utf-8-sig','cp1252']:
        try:
            return pd.read_csv(ruta, comment='#', low_memory=False, encoding=enc)
        except Exception:
            continue
    return pd.DataFrame()

# ======================================================================
# MAPEO CANÓNICO DE COLUMNAS
# Traduce los nombres reales del simulador a nombres internos estándar.
# Basado en los encabezados exactos generados por 20260317_MaslowSimulacion_optimizado.py
# ======================================================================
COLUMN_MAPPING = {
    # Identificación
    'simulacion_id': 'Simulacion_ID',
    'id_simulacion': 'Simulacion_ID',
    'id': 'Simulacion_ID',
    'sim_id': 'Simulacion_ID',
    'inicio': 'Inicio',
    'tick': 'Tick',
    't': 'Tick',
    'tiempo': 'Tick',
    # Población
    'nindividuos': 'nindividuos',
    'poblacion_total': 'Poblacion_Total',
    'pob_total': 'Poblacion_Total',
    'pop_total': 'Poblacion_Total',
    'poblacion': 'Poblacion_Total',
    # Grupos etarios — nombres exactos del simulador (con guión)
    'tortugas_0-14': 'Poblacion_0_14',
    'tortugas_15-64': 'Poblacion_15_64',
    'tortugas_65+': 'Poblacion_65_mas',
    # Grupos etarios — variantes con guión bajo
    'tortugas_0_14': 'Poblacion_0_14',
    'tortugas_15_64': 'Poblacion_15_64',
    'tortugas_65_mas': 'Poblacion_65_mas',
    'tortugas_65': 'Poblacion_65_mas',
    'poblacion_0_14': 'Poblacion_0_14',
    'poblacion_15_64': 'Poblacion_15_64',
    'poblacion_65_mas': 'Poblacion_65_mas',
    'pop_0_14': 'Poblacion_0_14',
    'pop_15_64': 'Poblacion_15_64',
    'pop_65_mas': 'Poblacion_65_mas',
    # Necesidades de Maslow — nombre exacto del simulador es 'Energía_avg' etc.
    # Después de limpiar tildes queda 'energia_avg', 'seguridad_avg', etc.
    'energia_avg': 'Energia_Promedio',
    'energia_total': 'Energia_Promedio',
    'seguridad_avg': 'Seguridad_Promedio',
    'seguridad_total': 'Seguridad_Promedio',
    'social_avg': 'Social_Promedio',
    'social_total': 'Social_Promedio',
    'estima_avg': 'Estima_Promedio',
    'estima_total': 'Estima_Promedio',
    'autorealizacion': 'Autorealizacion_Promedio',
    # Autorrealización
    'ar_activa': 'AR_Activa',
    'ar_medio_na': 'AR_Medio_NA',
    'ar_alto_na': 'AR_Alto_NA',
    # Roles
    'total_trucks': 'Total_Trucks',
    'total_wrench': 'Total_wrench',
    # Muertes/nacimientos
    'muertos_30ticks': 'Muertos_30ticks',
    'edad_muertos': 'Edad_muertos',
    'nacimientos_30ticks': 'Nacimientos_30ticks',
    'natalidad_365ticks': 'Natalidad_365ticks',
    'natalidad_demografica': 'Natalidad_Demografica',
    # OPT-1 aliases: nombres sin unicode generados por _calcular_Rm_Rr_todos
    'rm_calculado':  'Rm_calculado',
    'rr_calculado':  'Rr_calculado',
    'muertos': 'Muertos_30ticks',
    'nacimientos': 'Nacimientos_30ticks',
    # Recursos — nombres exactos del simulador
    'renovables_restantes': 'Renovables_restantes',
    'no_renovables_restantes': 'No_Renovables_restantes',
    'parches_con_renovables': 'Parches_con_renovables',
    'parches_con_no_renovables': 'Parches_con_no_renovables',
    'norenovablestotales': 'NoRenovablesTotales',
    # Configuración de la simulación
    # El simulador escribe 'RecursosConcentrados' y 'TortugasConcentradas'
    # Después de limpiar quedan 'recursosconcentrados' y 'tortugasconcentradas'
    'recursosconcentrados': 'ConcentratedResources',
    'tortugasconcentradas': 'TortugasConcentradas',
    'killswitch': 'KillSwitch',
    'reproduccionsexual': 'ReproduccionSexual',
    'needsgrowthfactor': 'NeedsGrowthFactor',
    'muerteprob': 'MuerteProb',
    'reproduccionprob': 'ReproduccionProb',
    'limitcrias': 'LimitCrias',
    'maxcrias': 'MaxCrias',
    'energiaminima': 'energiaminima',
    'disminucion': 'disminucion',
    'muertenormal': 'MuerteNormal',
    'vidapromedio': 'VidaPromedio',
    'esperanzavida': 'EsperanzaVida',
    # Desigualdad
    'gini_material': 'Gini_Material',
    'cv_relacional': 'CV_Relacional',
    'media_material': 'Media_Material',
    'media_relacional': 'Media_Relacional',
    # Densidad poblacional
    'densidad_promedio': 'Densidad_Promedio',
    'densidad_maxima': 'Densidad_Maxima',
    'penalizacion_security_prom': 'Penalizacion_Security_Prom',
    'penalizacion_social_prom': 'Penalizacion_Social_Prom',
    # Variable independiente
    'variable_independiente_nombre': 'Variable_Independiente_Nombre',
    'variable_independiente_valor': 'Variable_Independiente_Valor',
    # Instrumentación avanzada
    'hazard_muerte_promedio': 'Hazard_Muerte_Promedio',
    'hazard_reproduccion_promedio': 'Hazard_Reproduccion_Promedio',
    'nacimientos_tick': 'Nacimientos_Tick',
    'muertes_tick': 'Muertes_Tick',
    'ratio_nacimientos_muertes': 'Ratio_Nacimientos_Muertes',
    'tiempo_medio_reproduccion': 'Tiempo_Medio_Reproduccion',
    'tiempo_medio_muerte': 'Tiempo_Medio_Muerte',
    'poblacion_min': 'Poblacion_Min',
    'poblacion_max': 'Poblacion_Max',
    'esperanza_vida_media': 'Esperanza_Vida_Media',
    'edad_media_poblacion': 'Edad_Media_Poblacion',
    'varianza_edad_poblacion': 'Varianza_Edad_Poblacion',
    # Referencia fija
    'referencia_fija_p75': 'Referencia_Fija_P75',
    'ref_cohorte_0_14': 'Ref_Cohorte_0_14',
    'ref_cohorte_15_64': 'Ref_Cohorte_15_64',
    'ref_cohorte_65_plus': 'Ref_Cohorte_65_plus',
    'sistema_referencia': 'Sistema_Referencia',
    'normalizaciontipo': 'NormalizacionTipo',
    'normalizacion_tipo': 'NormalizacionTipo',
    'edad_objetivo': 'Edad_Objetivo',
    # Relaciones
    'source': 'source',
    'target': 'target',
    'tipo': 'tipo',
    # ──────────────────────────────────────────────────────────────────
    # 20260716 FIX-F: mapear 'tick' -> 'Tick'.
    # El simulador escribe el encabezado de relaciones_* con 'tick' en
    # minúscula (registrar_relacion_acumulativo, línea ~1456). _clean_column_name
    # lo deja en 'tick' y, sin esta entrada, nunca se convertía a 'Tick'.
    # P7 (analizar_linajes_extintos) exige verificar_columnas(..., ['Tick'])
    # y fallaba siempre con "Sin datos", en todos los escenarios y edades.
    # ──────────────────────────────────────────────────────────────────
    'tick': 'Tick',
    'origen': 'Origen',
    'destino': 'Destino',
    # Energía
    'fuente': 'Fuente',
    'cantidad': 'Cantidad',
    # Parches
    'parche_x': 'Parche_X',
    'parche_y': 'Parche_Y',
    'visitas': 'Visitas',
    'es_top_5': 'Es_Top_5',
    # ──────────────────────────────────────────────────────────────────
    # 202603150008 CORRECCIÓN: columnas del archivo muertes_ACUMULADO
    # Después de _clean_column_name quedan en minúsculas; sin estas
    # entradas permanecen en minúsculas y las funciones P6/P7/P8/P20
    # que buscan 'Agente_ID', 'Edad_Anos', 'Edad_Dias', 'Causa' fallan.
    # ──────────────────────────────────────────────────────────────────
    'agente_id':           'Agente_ID',
    'edad_dias':           'Edad_Dias',
    'edad_anos':           'Edad_Anos',
    'causa':               'Causa',
    'probabilidad_muerte': 'Probabilidad_Muerte',
    # ──────────────────────────────────────────────────────────────────
    # 202603150008 CORRECCIÓN: columnas exclusivas de tabla_tiempo_real
    # Generadas por inicializar_csv_tabla_tiempo_real() en el simulador.
    # No colisionan con datos_simulacion porque están en DataFrames distintos.
    # ──────────────────────────────────────────────────────────────────
    'muertes_acumuladas':       'Muertes_Acumuladas',
    'nacimientos_acumulados':   'Nacimientos_Acumulados',
    'edad_promedio_anos':       'Edad_Promedio_Anos',
    'edad_maxima_anos':         'Edad_Maxima_Anos',
    # 'penalizacion_security' (tabla_rt) ≠ 'penalizacion_security_prom' (datos_sim)
    'penalizacion_security':    'Penalizacion_Security',
    'penalizacion_social':      'Penalizacion_Social',
    'p_muerte_promedio':        'P_Muerte_Promedio',
    'p_reproduccion_promedio':  'P_Reproduccion_Promedio',
    'referencia_p75_anos':      'Referencia_P75_Anos',
    'desviacion_edad_promedio': 'Desviacion_Edad_Promedio',
}


# ======================================================================
# SECCIÓN 1: UTILIDADES DE COLUMNAS
# ======================================================================

def _clean_column_name(col):
    """Normaliza un nombre de columna: sin tildes, minúsculas, guión bajo."""
    s = str(col).strip()
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = s.lower()
    s = s.replace(' ', '_').replace('-', '_').replace('.', '_')
    s = re.sub(r'[^\w_]', '', s)
    if not s or s.startswith('unnamed'):
        return None
    return s


def _normalize_df_columns(df):
    """Aplica limpieza y mapeo canónico a los nombres de columnas del DataFrame."""
    if df.empty:
        return df.copy()

    original_cols = df.columns.tolist()
    new_names = []
    keep = []

    for col in original_cols:
        cleaned = _clean_column_name(col)
        if cleaned is not None:
            new_names.append(cleaned)
            keep.append(col)

    df = df[keep].copy()
    df.columns = new_names

    # Deduplicar
    seen = {}
    final = []
    for c in df.columns:
        cnt = seen.get(c, 0)
        final.append(c if cnt == 0 else f"{c}_{cnt}")
        seen[c] = cnt + 1
    df.columns = final

    # Aplicar mapeo canónico
    rename = {}
    for c in df.columns:
        if c in COLUMN_MAPPING:
            rename[c] = COLUMN_MAPPING[c]
    df = df.rename(columns=rename)

    # Volver a deduplicar tras el renombrado
    seen2 = {}
    final2 = []
    for c in df.columns:
        cnt = seen2.get(c, 0)
        final2.append(c if cnt == 0 else f"{c}_{cnt}")
        seen2[c] = cnt + 1
    df.columns = final2
    return df


def _reduce_memory_usage(df):
    """Reduce el uso de memoria optimizando tipos de datos."""
    if df.empty:
        return df
    for col in df.columns:
        if df[col].dtype == 'float64':
            try:
                df[col] = df[col].astype('float32')
            except Exception:
                pass
        elif df[col].dtype == 'int64':
            try:
                cmin, cmax = df[col].min(), df[col].max()
                if cmin > np.iinfo(np.int32).min and cmax < np.iinfo(np.int32).max:
                    df[col] = df[col].astype('int32')
            except Exception:
                pass
    return df


# ======================================================================
# SECCIÓN 2: CARGA DE ARCHIVOS
# ======================================================================

def encontrar_archivo(patron, directorio='.'):
    """Encuentra el archivo más reciente que coincide con el patrón glob."""
    ruta_patron = os.path.join(directorio, patron)
    archivos = glob.glob(ruta_patron)
    if not archivos:
        print(f"  ⚠️  No encontrado: {patron}")
        return None
    archivos.sort(key=os.path.getmtime, reverse=True)
    print(f"  ✓ Cargando: {os.path.basename(archivos[0])}")
    return archivos[0]


def _cargar_individuales(prefijo, directorio='.'):
    """
    20260326 — Carga y concatena archivos individuales por simulación
    cuando no existe el archivo ACUMULADO.

    Busca archivos con patrón:  {prefijo}_S*.csv
    Ejemplo:  datos_simulacion_S0001_*.csv, datos_simulacion_S0002_*.csv ...

    20260411 — Manejo de múltiples lotes (timestamps):
    El mismo Simulacion_ID (ej. S0001) puede existir en varios lotes
    (20260318225344, 20260318232046, etc.) porque son ejecuciones distintas
    del simulador. Para evitar colisiones, se crea un ID compuesto:
        Simulacion_ID  →  "{sim_id}_{timestamp}"
    Ejemplo: "1_20260318225344", "1_20260318232046"

    Returns (DataFrame concatenado, n_archivos, n_sims) o (DataFrame vacío, 0, 0)
    """
    patron = os.path.join(directorio, f"{prefijo}_S*.csv")
    archivos = sorted(glob.glob(patron))
    if not archivos:
        return pd.DataFrame(), 0, 0

    frames = []
    sim_ids_vistos = set()

    for ruta in archivos:
        try:
            df = _leer_csv_robusto(ruta)
            if df.empty:
                continue

            nombre = os.path.basename(ruta)
            # Extraer sim_id y timestamp del nombre:
            # formato: {prefijo}_S{sim_id}_{timestamp}.csv
            m = re.search(r'_S(\d+)_(\d+)\.csv$', nombre)
            if m:
                sim_id_str  = m.group(1)   # ej. "0001"
                timestamp   = m.group(2)   # ej. "20260318225344"
                sim_id_num  = int(sim_id_str)
                id_compuesto = f"{sim_id_num}_{timestamp}"

                # Inyectar/sobreescribir Simulacion_ID e Inicio con valores únicos
                df['Simulacion_ID'] = id_compuesto
                if 'Inicio' not in df.columns:
                    df['Inicio'] = timestamp

                sim_ids_vistos.add(id_compuesto)

            frames.append(df)
        except Exception:
            continue

    if not frames:
        return pd.DataFrame(), 0, 0

    df_concat = pd.concat(frames, ignore_index=True)
    return df_concat, len(archivos), len(sim_ids_vistos)


def _detect_encoding(file_path):
    """Detecta la codificación de un archivo."""
    if CHARDET_AVAILABLE:
        try:
            with open(file_path, 'rb') as f:
                raw = f.read(100_000)
            result = chardet.detect(raw)
            return result.get('encoding', 'latin-1')
        except Exception:
            pass
    return 'latin-1'


def _leer_csv_robusto(ruta):
    """Lee un CSV probando múltiples codificaciones."""
    if ruta is None:
        return pd.DataFrame()
    enc = _detect_encoding(ruta)
    for codificacion in [enc, 'utf-8-sig', 'latin-1', 'cp1252', 'iso-8859-1']:
        try:
            # 20260413: comment='#' ignora encabezados de metadatos
            df = pd.read_csv(ruta, low_memory=False, encoding=codificacion, comment='#')
            return df
        except Exception:
            continue
    return pd.DataFrame()


def cargar_datos(directorio='.'):
    """
    Carga todos los archivos CSV generados por el simulador.

    Modo A (preferido): archivos *_ACUMULADO_*.csv  (generados por merge_sim_files)
    Modo B (fallback):  archivos individuales *_S*.csv  — se concatenan en memoria.

    20260326: Se agrega Modo B para que el programa funcione directamente
    con los archivos por-simulación sin necesidad de ejecutar merge previo.
    """
    print("\n" + "=" * 70)
    print("CARGANDO ARCHIVOS DE SIMULACIÓN")
    print("=" * 70)

    datos = {}

    TIPOS = [
        # (clave interna,  prefijo_archivo,        nombre legible,                  requerido)
        ('simulacion',  'datos_simulacion',     'datos_simulacion',              True),
        ('muertes',     'muertes',              'muertes',                       True),
        ('relaciones',  'relaciones',           'relaciones',                    True),
        ('energia',     'cambios_energia',      'cambios_energia',               True),
        ('parches',     'parches_transito',     'parches_transito',              True),
        ('tabla_rt',    'tabla_tiempo_real',    'tabla_tiempo_real',             False),
        ('parametros',  'parametros_simulacion','parametros_simulacion',         False),
        ('factores',    'factores_detallados',  'factores_detallados',           False),
        # 20260804 (tarea 9): exposición poblacional por franja de edad, para
        # tasas de mortalidad ajustadas por exposición (agente-días vividos),
        # no solo conteos brutos de muertes. Opcional: corridas anteriores a
        # esta instrumentación no lo tienen.
        ('exposicion_edad', 'exposicion_edad', 'exposicion_edad',                False),
    ]

    for clave, prefijo, nombre_legible, requerido in TIPOS:
        # ── Modo A: buscar ACUMULADO ────────────────────────────────────
        ruta = encontrar_archivo(f"{prefijo}_ACUMULADO_*.csv", directorio)
        if ruta:
            df = _leer_csv_robusto(ruta)
            if prefijo == 'datos_simulacion':
                df = df.loc[:, ~df.columns.str.startswith('Disponible')]
            df = _normalize_df_columns(df)
            n_sims = df['Simulacion_ID'].nunique() if 'Simulacion_ID' in df.columns else '?'
            print(f"  ✓ {nombre_legible} [ACUMULADO]: {len(df):,} filas, {n_sims} simulaciones")
            datos[clave] = df
            continue

        # ── Modo B: buscar archivos individuales S*.csv ────────────────
        df_ind, n_arch, n_sims = _cargar_individuales(prefijo, directorio)
        if not df_ind.empty:
            if prefijo == 'datos_simulacion':
                df_ind = df_ind.loc[:, ~df_ind.columns.str.startswith('Disponible')]
            df_ind = _normalize_df_columns(df_ind)
            n_sims_real = df_ind['Simulacion_ID'].nunique() if 'Simulacion_ID' in df_ind.columns else n_sims
            print(f"  ✓ {nombre_legible} [individuales]: {len(df_ind):,} filas, "
                  f"{n_arch} archivos, {n_sims_real} simulaciones")
            datos[clave] = df_ind
            continue

        # ── No encontrado ──────────────────────────────────────────────
        if requerido:
            print(f"  ⚠️  No encontrados: {prefijo}_ACUMULADO_*.csv ni {prefijo}_S*.csv")
        else:
            print(f"  ⚠️  No encontrados (opcional): {prefijo}")
        datos[clave] = pd.DataFrame()

    print("=" * 70 + "\n")

    # 20260713 FIX: normalizar Simulacion_ID a string en todos los DataFrames
    # para evitar errores de tipo en pd.merge cuando un archivo viene de
    # Modo A (ACUMULADO, int64) y otro de Modo B (individuales, object).
    for clave_df, df_val in datos.items():
        if isinstance(df_val, pd.DataFrame) and 'Simulacion_ID' in df_val.columns:
            datos[clave_df]['Simulacion_ID'] = df_val['Simulacion_ID'].astype(str)

    # ------------------------------------------------------------------
    # 20260817 (petición del usuario -- Población Mínima Viable, lado
    # Analytics). `resultados_totales_*.csv` es un archivo aparte: una
    # fila por RÉPLICA (no por tick), escrito por el propio simulador al
    # final de un lote OFAT -- columnas en snake_case (vienen directo del
    # dict `resumen` de `run_simulation_optimizada`, no pasan por
    # `_normalize_df_columns`, que es para la otra familia de archivos).
    # Opcional: corridas de antes del 20260816 no tienen la columna
    # `poblacion_min_historico`.
    # ------------------------------------------------------------------
    ruta_resultados_totales = encontrar_archivo("resultados_totales_*.csv", directorio)
    if ruta_resultados_totales:
        df_rt = _leer_csv_robusto(ruta_resultados_totales)
        print(f"  ✓ resultados_totales: {len(df_rt):,} réplicas")
        datos['resultados_totales'] = df_rt
    else:
        print("  ⚠️  No encontrado (opcional): resultados_totales_*.csv")
        datos['resultados_totales'] = pd.DataFrame()

    return datos


def clean_simulacion_data(df):
    """
    Limpia y convierte tipos de datos en el DataFrame principal de simulación.
    Columnas fuente: exactamente las generadas por datos_simulacion_ACUMULADO.
    """
    if df.empty:
        return df

    # Garantizar Poblacion_Total si sólo existe nindividuos
    if 'Poblacion_Total' not in df.columns and 'nindividuos' in df.columns:
        df = df.copy()
        df['Poblacion_Total'] = pd.to_numeric(df['nindividuos'], errors='coerce').fillna(0).astype('int32')

    # Convertir columnas clave
    for col in ['Tick', 'Poblacion_Total']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

    # Eliminar filas sin Tick ni Poblacion
    df = df.dropna(subset=[c for c in ['Tick', 'Poblacion_Total'] if c in df.columns])

    # Convertir columnas numéricas conocidas
    numeric_int = ['nindividuos', 'MaxCrias', 'Poblacion_Total', 'AR_Activa',
                   'Total_Trucks', 'Total_wrench', 'Muertos_30ticks',
                   'Nacimientos_30ticks', 'Parches_con_renovables', 'Parches_con_no_renovables']
    numeric_float = ['Energia_Promedio', 'Seguridad_Promedio', 'Social_Promedio', 'Estima_Promedio',
                     'Gini_Material', 'CV_Relacional', 'Densidad_Promedio',
                     'Renovables_restantes', 'No_Renovables_restantes',
                     'Penalizacion_Security_Prom', 'Penalizacion_Social_Prom',
                     'NeedsGrowthFactor', 'energiaminima', 'disminucion',
                     'Hazard_Muerte_Promedio', 'Hazard_Reproduccion_Promedio',
                     'Edad_muertos', 'Edad_Media_Poblacion', 'Varianza_Edad_Poblacion',
                     'Esperanza_Vida_Media', 'Referencia_Fija_P75']

    for col in numeric_int:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype('int32')
    for col in numeric_float:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    return _reduce_memory_usage(df)


def calcular_nacimientos_y_natalidad(df, ticks_por_reporte=30):
    """
    Calcula Nacimientos_30ticks y Natalidad_365ticks a partir de
    Poblacion_Total y Muertos_30ticks si no existen en el DataFrame.

    Columnas fuente del simulador:
      - Poblacion_Total  (generada como columna directa)
      - Muertos_30ticks  (generada como columna directa)

    202603150008 CORRECCIÓN: Si Nacimientos_30ticks ya existe en el
    DataFrame (el simulador la emite directamente), NO se recomputa —
    el recálculo por delta-población introduce error. Solo se calcula
    Natalidad_365ticks si ésta falta.
    """
    if df.empty or 'Muertos_30ticks' not in df.columns:
        return df

    df = df.copy()
    df['Poblacion_Total'] = pd.to_numeric(df['Poblacion_Total'], errors='coerce')
    df['Muertos_30ticks'] = pd.to_numeric(df['Muertos_30ticks'], errors='coerce').fillna(0)

    # ── 202603150008: solo calcular Nacimientos_30ticks si no existe ──
    nacimientos_ya_presentes = 'Nacimientos_30ticks' in df.columns
    if not nacimientos_ya_presentes:
        nacimientos_list = []
        for sim_id, grupo in df.groupby('Simulacion_ID'):
            grupo = grupo.sort_values('Tick')
            pob = grupo['Poblacion_Total'].values
            muertos = grupo['Muertos_30ticks'].values
            pob_prev = np.concatenate(([pob[0]], pob[:-1]))
            delta = pob - pob_prev
            nac = delta + muertos
            nac[nac < 0] = 0
            nacimientos_list.append(pd.Series(nac, index=grupo.index))

        if nacimientos_list:
            df['Nacimientos_30ticks'] = pd.concat(nacimientos_list)

    # ── Calcular Natalidad_365ticks siempre que falte ──
    if 'Natalidad_365ticks' not in df.columns and 'Nacimientos_30ticks' in df.columns:
        df['Natalidad_365ticks'] = (
            pd.to_numeric(df['Nacimientos_30ticks'], errors='coerce')
            / df['Poblacion_Total'].replace(0, np.nan)
            * (TICKS_PER_YEAR / ticks_por_reporte) * 1000
        ).replace([np.inf, -np.inf], np.nan).fillna(0)

    return df


def filter_completed_simulations(df, min_ticks=1000):
    """
    Filtra simulaciones que alcanzaron al menos min_ticks.
    Columnas fuente: Simulacion_ID, Tick, Poblacion_Total.
    """
    if df.empty or 'Simulacion_ID' not in df.columns or 'Tick' not in df.columns:
        return df, df['Simulacion_ID'].unique().tolist() if 'Simulacion_ID' in df.columns else []

    completas = []
    for sim_id, grupo in df.groupby('Simulacion_ID'):
        if grupo['Tick'].max() >= min_ticks:
            completas.append(sim_id)

    if completas:
        df_filtrado = df[df['Simulacion_ID'].isin(completas)].copy()
    else:
        df_filtrado = df.copy()
        completas = df['Simulacion_ID'].unique().tolist()

    return df_filtrado, completas


# ======================================================================
# SECCIÓN 4: FUNCIONES AUXILIARES COMPARTIDAS
# ======================================================================

def guardar_grafica(fig, nombre_archivo):
    """Guarda una figura matplotlib en el directorio de gráficas.
    20260715 FIX: crea el directorio en el momento de guardar (no solo al importar),
    garantizando que exista independientemente del directorio de trabajo.
    """
    os.makedirs(DIR_GRAFICAS, exist_ok=True)
    ruta = os.path.join(DIR_GRAFICAS, nombre_archivo)
    fig.savefig(ruta, dpi=150, bbox_inches='tight')
    plt.close(fig)
    print(f"   → Gráfica: {ruta}")
    return ruta


def agregar_resultado(resultados, pregunta_id, pregunta_texto, hallazgo,
                      valor_clave=None, unidad=""):
    """Agrega un resultado al listado de hallazgos de investigación."""
    resultados.append({
        'Pregunta_ID': pregunta_id,
        'Pregunta': pregunta_texto,
        'Hallazgo': hallazgo,
        'Valor_Clave': valor_clave,
        'Unidad': unidad,
        'Timestamp': TIMESTAMP
    })


def verificar_columnas(df, columnas_requeridas, nombre_df):
    """Verifica que un DataFrame contenga las columnas necesarias."""
    if df is None or df.empty:
        print(f"  ⚠️  {nombre_df}: DataFrame vacío")
        return False
    faltantes = [c for c in columnas_requeridas if c not in df.columns]
    if faltantes:
        print(f"  ⚠️  {nombre_df}: columnas faltantes: {faltantes}")
        return False
    return True

# ======================================================================
# SECCIÓN 5: LAS 20 PREGUNTAS DE INVESTIGACIÓN
# Fuentes de datos: exactamente los archivos ACUMULADO del simulador.
# ======================================================================

def analizar_especializacion_reproduccion(datos, resultados):
    """
    P1: ¿Hay individuos que se especializan en reproducción?
    Fuente: relaciones_ACUMULADO — columnas: source, target, tipo, Simulacion_ID
    """
    print("─" * 50)
    print("P1: Especialización en reproducción")
    df_rel = datos['relaciones']
    if not verificar_columnas(df_rel, ['source', 'target', 'tipo'], 'relaciones'):
        agregar_resultado(resultados, 'P1', '¿Hay especialistas en reproducción?', 'Datos insuficientes')
        return

    padres = df_rel[df_rel['tipo'] == 'padre']
    if padres.empty:
        agregar_resultado(resultados, 'P1', '¿Hay especialistas en reproducción?',
                          'Sin eventos reproductivos registrados', 0)
        return

    hijos_por_agente = padres.groupby(['Simulacion_ID', 'source'])['target'].count().reset_index()
    hijos_por_agente.columns = ['Simulacion_ID', 'Agente_ID', 'Num_Hijos']
    p90 = hijos_por_agente['Num_Hijos'].quantile(0.90)
    hiperfecundos = hijos_por_agente[hijos_por_agente['Num_Hijos'] >= p90]
    pct = len(hiperfecundos) / len(hijos_por_agente) * 100

    print(f"   Agentes con hijos: {len(hijos_por_agente)}")
    print(f"   Umbral P90: {p90:.1f} hijos | Hiperfecundos: {len(hiperfecundos)} ({pct:.1f}%)")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P1: Especialización en Reproducción', fontsize=13, fontweight='bold')
    axes[0].hist(hijos_por_agente['Num_Hijos'],
                 bins=range(0, int(hijos_por_agente['Num_Hijos'].max()) + 2),
                 color='steelblue', edgecolor='white', alpha=0.8)
    axes[0].axvline(p90, color='red', linestyle='--', label=f'P90={p90:.1f}')
    axes[0].set_xlabel('Número de hijos por agente')
    axes[0].set_ylabel('Frecuencia')
    axes[0].set_title('Distribución de descendencia por agente')
    axes[0].legend()
    axes[1].boxplot(hijos_por_agente['Num_Hijos'])
    axes[1].set_ylabel('Número de hijos')
    axes[1].set_title('Dispersión de la fecundidad')
    axes[1].set_xticks([1])
    axes[1].set_xticklabels(['Todos los agentes'])
    _caption(fig, pregunta='¿Hay individuos especializados en reproduccion?', desc='Izq: distribucion del numero de hijos por agente. Der: agentes en rojo superan el P90 (hiperfecundos).')
    guardar_grafica(fig, 'P1_especializacion_reproduccion.png')
    agregar_resultado(resultados, 'P1', '¿Hay especialistas en reproducción?',
                      f'El {pct:.1f}% supera P90={p90:.1f} hijos', pct, '%')


def analizar_linajes_fertiles(datos, resultados):
    """
    P2: ¿Hay linajes más fértiles que otros?
    Fuente: relaciones_ACUMULADO — columnas: source, target, tipo, tick, Simulacion_ID
    """
    print("─" * 50)
    print("P2: Linajes más fértiles")
    df_rel = datos['relaciones']
    # 202603150008: COLUMN_MAPPING mapea 'tick' → 'Tick'; verificar con mayúscula
    if not verificar_columnas(df_rel, ['source', 'target', 'tipo', 'Tick'], 'relaciones'):
        agregar_resultado(resultados, 'P2', '¿Hay linajes más fértiles?', 'Datos insuficientes')
        return

    padres = df_rel[df_rel['tipo'] == 'padre'].copy()
    if padres.empty:
        agregar_resultado(resultados, 'P2', '¿Hay linajes más fértiles?',
                          'Sin relaciones padre-hijo registradas', 0)
        return

    resultados_linajes = []
    for sim_id in padres['Simulacion_ID'].unique():
        df_sim = padres[padres['Simulacion_ID'] == sim_id]
        todos_sources = set(df_sim['source'].unique())
        todos_targets = set(df_sim['target'].unique())
        fundadores = todos_sources - todos_targets
        rel_dict = defaultdict(list)
        for _, row in df_sim.iterrows():
            rel_dict[row['source']].append(row['target'])
        for fundador in fundadores:
            visitados = set()
            cola = [fundador]
            while cola:
                actual = cola.pop(0)
                if actual in visitados:
                    continue
                visitados.add(actual)
                cola.extend(rel_dict.get(actual, []))
            resultados_linajes.append({
                'Simulacion_ID': sim_id,
                'Fundador': fundador,
                'Descendencia_Total': len(visitados) - 1
            })

    if not resultados_linajes:
        agregar_resultado(resultados, 'P2', '¿Hay linajes más fértiles?',
                          'No se identificaron fundadores', 0)
        return

    df_linajes = pd.DataFrame(resultados_linajes)
    mediana = df_linajes['Descendencia_Total'].median()
    p90_d = df_linajes['Descendencia_Total'].quantile(0.90)
    desc_top10 = df_linajes[df_linajes['Descendencia_Total'] >= p90_d]['Descendencia_Total'].sum()
    conc = desc_top10 / df_linajes['Descendencia_Total'].sum() * 100 if df_linajes['Descendencia_Total'].sum() > 0 else 0

    print(f"   Fundadores: {len(df_linajes)} | Mediana desc.: {mediana:.1f} | Top10% acumula: {conc:.1f}%")

    fig, ax = plt.subplots(figsize=(10, 5))
    fig.suptitle('P2: Tamaño de Linajes', fontsize=13, fontweight='bold')
    df_sorted = df_linajes.sort_values('Descendencia_Total', ascending=False).reset_index(drop=True)
    colores = ['firebrick' if v >= p90_d else 'steelblue' for v in df_sorted['Descendencia_Total']]
    ax.bar(range(len(df_sorted)), df_sorted['Descendencia_Total'], color=colores)
    ax.axhline(mediana, color='black', linestyle='--', label=f'Mediana={mediana:.1f}')
    ax.set_xlabel('Fundador')
    ax.set_ylabel('Descendientes')
    ax.set_title(f'Top 10% acumula {conc:.1f}% de la descendencia')
    ax.legend()
    _caption(fig, pregunta='¿Hay linajes mas fertiles que otros?', desc='Barras rojas = top 10% de fundadores por descendencia. Cada fundador es un agente inicial sin padre registrado.')
    guardar_grafica(fig, 'P2_linajes_fertiles.png')
    agregar_resultado(resultados, 'P2', '¿Hay linajes más fértiles?',
                      f'Top 10% concentra {conc:.1f}% de descendencia. Mediana={mediana:.1f}',
                      conc, '%')


def analizar_impacto_distribucion_recursos(datos, resultados):
    """
    P3: ¿Qué impacto tiene la distribución de recursos y agentes?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: ConcentratedResources, TortugasConcentradas, Poblacion_Total,
              Gini_Material, Tick, AR_Activa, Simulacion_ID
    """
    print("─" * 50)
    print("P3: Impacto de la distribución de recursos y agentes")
    df = datos['simulacion']
    if not verificar_columnas(df, ['ConcentratedResources', 'TortugasConcentradas',
                                   'Poblacion_Total', 'Gini_Material', 'Tick'], 'simulacion'):
        agregar_resultado(resultados, 'P3', '¿Qué impacto tiene la distribución?', 'Datos insuficientes')
        return

    df_dur = df.groupby('Simulacion_ID').agg(
        Tick_Max=('Tick', 'max'),
        Pob_Max=('Poblacion_Total', 'max'),
        Gini_Promedio=('Gini_Material', 'mean'),
        AR_Promedio=('AR_Activa', 'mean'),
        RecConc=('ConcentratedResources', 'first'),
        AgtConc=('TortugasConcentradas', 'first')
    ).reset_index()
    df_dur['Condicion'] = df_dur.apply(
        lambda r: f"Rec={'Conc' if r['RecConc'] else 'Disp'}_Agt={'Conc' if r['AgtConc'] else 'Disp'}",
        axis=1)
    resumen = df_dur.groupby('Condicion').agg(
        N=('Tick_Max', 'count'),
        Tick_Mediano=('Tick_Max', 'median'),
        Pob_Max_Med=('Pob_Max', 'median'),
        Gini_Avg=('Gini_Promedio', 'mean'),
        AR_Avg=('AR_Promedio', 'mean')
    ).reset_index()
    print(resumen.to_string(index=False))

    fig, axes = plt.subplots(2, 2, figsize=(13, 10))
    fig.suptitle('P3: Impacto Distribución Recursos/Agentes', fontsize=13, fontweight='bold')
    for ax, met, tit, col in zip(axes.flatten(),
                                  ['Tick_Mediano', 'Pob_Max_Med', 'Gini_Avg', 'AR_Avg'],
                                  ['Duración (ticks)', 'Pob. máxima mediana',
                                   'Gini promedio', 'AR activos prom.'],
                                  ['#2196F3', '#4CAF50', '#FF5722', '#9C27B0']):
        bars = ax.bar(resumen['Condicion'], resumen[met], color=col, alpha=0.8)
        ax.set_title(tit)
        ax.set_xticklabels(resumen['Condicion'], rotation=20, ha='right', fontsize=8)
        for bar, val in zip(bars, resumen[met]):
            ax.text(bar.get_x() + bar.get_width() / 2,
                    bar.get_height() * 1.02, f'{val:.1f}', ha='center', va='bottom', fontsize=8)
    plt.tight_layout()
    _caption(fig, pregunta='¿Que impacto tiene la distribucion de recursos y agentes?', desc='Comparacion de duracion, poblacion maxima, Gini y AR segun configuracion de recursos y agentes.')
    guardar_grafica(fig, 'P3_impacto_distribucion.png')
    mejor = resumen.loc[resumen['Tick_Mediano'].idxmax(), 'Condicion']
    agregar_resultado(resultados, 'P3', '¿Qué impacto tiene la distribución?',
                      f'Mayor duración: {mejor} ({resumen["Tick_Mediano"].max():.0f} ticks)',
                      resumen['Tick_Mediano'].max(), 'ticks')


def analizar_estabilidad_roles(datos, resultados):
    """
    P4: ¿Son los roles estables o transitorios?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: Total_Trucks, Total_wrench, AR_Activa, Poblacion_Total, Tick, Simulacion_ID
    """
    print("─" * 50)
    print("P4: Estabilidad de roles")
    df = datos['simulacion']
    if not verificar_columnas(df, ['Total_Trucks', 'Total_wrench', 'AR_Activa', 'Poblacion_Total'], 'simulacion'):
        agregar_resultado(resultados, 'P4', '¿Son los roles estables?', 'Datos insuficientes')
        return

    df = df.copy()
    df['Prop_Trucks'] = df['Total_Trucks'] / df['Poblacion_Total'].clip(lower=1)
    df['Prop_Wrench'] = df['Total_wrench'] / df['Poblacion_Total'].clip(lower=1)
    df['Prop_AR'] = df['AR_Activa'] / df['Poblacion_Total'].clip(lower=1)

    cv_sim = df.groupby('Simulacion_ID').agg(
        CV_Trucks=('Prop_Trucks', lambda x: x.std() / x.mean() if x.mean() > 0 else 0),
        CV_Wrench=('Prop_Wrench', lambda x: x.std() / x.mean() if x.mean() > 0 else 0),
        CV_AR=('Prop_AR', lambda x: x.std() / x.mean() if x.mean() > 0 else 0)
    ).reset_index()
    cv_prom = cv_sim[['CV_Trucks', 'CV_Wrench', 'CV_AR']].mean()
    estabilidad = "ESTABLE" if cv_prom.max() < 0.5 else "TRANSITORIO"
    print(f"   CV Trucks={cv_prom['CV_Trucks']:.3f} Wrench={cv_prom['CV_Wrench']:.3f} AR={cv_prom['CV_AR']:.3f}")

    # 20260413: incluir Persona (agente sin rol especial) + vlines
    n_p4 = _n_sims(df)
    if 'Poblacion_Total' in df.columns:
        df['Prop_Persona'] = (df['Poblacion_Total'] - df['Total_Trucks'] - df['Total_wrench'] - df['AR_Activa']).clip(0) / df['Poblacion_Total'].clip(lower=1)
    else:
        df['Prop_Persona'] = 0

    cv_persona = df.groupby('Simulacion_ID').agg(
        CV_Persona=('Prop_Persona', lambda x: x.std() / x.mean() if x.mean() > 0 else 0)
    )['CV_Persona'].mean()

    df_avg = df.groupby('Tick')[['Prop_Trucks','Prop_Wrench','Prop_AR','Prop_Persona']].mean().reset_index()
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle(f'P4: Estabilidad de Roles  |  N simulaciones: {n_p4}', fontsize=12, fontweight='bold')
    axes[0].plot(df_avg['Tick'], df_avg['Prop_Trucks'],  label='Camión (extractor)', color='#2196F3')
    axes[0].plot(df_avg['Tick'], df_avg['Prop_Wrench'],  label='Llave (productor)',  color='#FF5722')
    axes[0].plot(df_avg['Tick'], df_avg['Prop_AR'],      label='Mariposa (AR)',      color='#4CAF50')
    axes[0].plot(df_avg['Tick'], df_avg['Prop_Persona'], label='Persona (normal)',   color='#9C27B0', linestyle='--')
    axes[0].set_xlabel('Tick')
    axes[0].set_ylabel('Proporción de la población')
    axes[0].legend(fontsize=8)
    axes[0].grid(True, linestyle='--', alpha=0.4)
    _vlines_fin_sims(axes[0], df)
    roles = ['Camión','Llave','Mariposa','Persona']
    cv_vals = [cv_prom.get('CV_Trucks', cv_prom['CV_Trucks']),
               cv_prom.get('CV_Wrench', cv_prom['CV_Wrench']),
               cv_prom.get('CV_AR', cv_prom['CV_AR']), cv_persona]
    axes[1].bar(roles, cv_vals, color=['#2196F3','#FF5722','#4CAF50','#9C27B0'], alpha=0.8)
    axes[1].axhline(0.5, color='red', linestyle='--', label='Umbral estabilidad (0.5)')
    axes[1].set_ylabel('Coeficiente de Variación (CV)')
    axes[1].set_xlabel('Rol')
    axes[1].legend()
    axes[1].grid(True, axis='y', linestyle='--', alpha=0.4)
    _caption(fig, pregunta='¿Son los roles estables o transitorios?',
             desc='Izq: evolucion temporal de la proporcion de cada rol. Der: CV por rol (CV>0.5 = transitorio).',
             n_sims=n_p4, metodo_key='cv')
    guardar_grafica(fig, 'P4_estabilidad_roles.png')
    agregar_resultado(resultados, 'P4', '¿Son los roles estables?',
                      f'Roles {estabilidad}. CV máx={cv_prom.max():.3f}', cv_prom.max(), 'CV')


def analizar_donadores_cronicos(datos, resultados):
    """
    P5: ¿Hay agentes que donan energía sistemáticamente sin recibir?
    Fuente: cambios_energia_ACUMULADO
    Columnas: Fuente, Destino, Cantidad, Simulacion_ID
    """
    print("─" * 50)
    print("P5: Donadores crónicos de energía")
    df = datos['energia']
    if not verificar_columnas(df, ['Fuente', 'Destino', 'Cantidad', 'Simulacion_ID'], 'energia'):
        agregar_resultado(resultados, 'P5', '¿Hay donadores crónicos?', 'Datos insuficientes')
        return

    df_ag = df[df['Fuente'].apply(lambda x: str(x).isdigit()) &
               df['Destino'].apply(lambda x: str(x).isdigit())].copy()
    df_ag['Fuente'] = df_ag['Fuente'].astype(int)
    df_ag['Destino'] = df_ag['Destino'].astype(int)
    df_ag['Cantidad'] = pd.to_numeric(df_ag['Cantidad'], errors='coerce').fillna(0)

    if df_ag.empty:
        agregar_resultado(resultados, 'P5', '¿Hay donadores crónicos?',
                          'Sin transferencias entre agentes', 0)
        return

    donado = df_ag.groupby(['Simulacion_ID', 'Fuente'])['Cantidad'].sum().reset_index()
    donado.columns = ['Simulacion_ID', 'Agente_ID', 'Total_Donado']
    recibido = df_ag.groupby(['Simulacion_ID', 'Destino'])['Cantidad'].sum().reset_index()
    recibido.columns = ['Simulacion_ID', 'Agente_ID', 'Total_Recibido']
    balance = pd.merge(donado, recibido, on=['Simulacion_ID', 'Agente_ID'], how='outer').fillna(0)
    balance['Balance_Neto'] = balance['Total_Recibido'] - balance['Total_Donado']
    # 20260413: excluir balance==0 antes de calcular percentil
    balance_activos = balance[balance['Balance_Neto'] != 0]
    if balance_activos.empty:
        balance_activos = balance
    p10 = balance_activos['Balance_Neto'].quantile(0.10)
    donadores = balance[balance['Balance_Neto'] < 0]  # donadores netos reales
    pct = len(donadores) / max(len(balance), 1) * 100

    print(f"   Agentes con transf.: {len(balance)} | Donadores crónicos P10: {len(donadores)} ({pct:.1f}%)")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P5: Donadores Crónicos de Energía', fontsize=13, fontweight='bold')
    axes[0].hist(balance['Balance_Neto'], bins=50, color='steelblue', edgecolor='white', alpha=0.8)
    axes[0].axvline(p10, color='red', linestyle='--', label=f'P10={p10:.1f}')
    axes[0].axvline(0, color='black', linewidth=0.8)
    axes[0].set_xlabel('Balance neto')
    axes[0].legend()
    lim = max(balance['Total_Donado'].max(), balance['Total_Recibido'].max())
    axes[1].scatter(balance['Total_Donado'], balance['Total_Recibido'], alpha=0.3, s=10)
    axes[1].plot([0, lim], [0, lim], 'r--', label='Balance=0')
    axes[1].set_xlabel('Total donado')
    axes[1].set_ylabel('Total recibido')
    axes[1].legend()
    n_p5 = _n_sims(df)
    axes[0].set_xlabel('Balance neto (recibido - donado)')
    axes[0].set_ylabel('Frecuencia')
    axes[0].set_title(f'Distribucion del balance neto\n(P10={p10:.1f}, excluye balance=0)')
    axes[1].set_xlabel('Total donado')
    axes[1].set_ylabel('Total recibido')
    axes[1].set_title('Donado vs Recibido por agente')
    _caption(fig, pregunta='¿Hay donadores cronicos de energia?',
             desc='Agentes con balance neto negativo (donan mas de lo que reciben). Se excluyen agentes con balance=0.',
             n_sims=n_p5)
    guardar_grafica(fig, 'P5_donadores_cronicos.png')
    agregar_resultado(resultados, 'P5', '¿Hay donadores crónicos?',
                      f'{pct:.1f}% con balance neto negativo (excluye balance=0)', pct, '%')


def analizar_reproduccion_joven_y_longevidad(datos, resultados):
    """
    P6: ¿La reproducción joven acorta la esperanza de vida del progenitor?
    Fuente: relaciones_ACUMULADO (source, tipo, tick, Simulacion_ID)
            + muertes_ACUMULADO (Agente_ID, Edad_Anos, Simulacion_ID)
    """
    print("─" * 50)
    print("P6: Reproducción joven y longevidad")
    df_rel = datos['relaciones']
    df_muertes = datos['muertes']
    # 202603150008: COLUMN_MAPPING mapea 'tick' → 'Tick'; verificar y acceder con mayúscula
    if not verificar_columnas(df_rel, ['source', 'tipo', 'Tick', 'Simulacion_ID'], 'relaciones'):
        agregar_resultado(resultados, 'P6', '¿Reproducción joven acorta la vida?', 'Datos insuficientes')
        return
    if not verificar_columnas(df_muertes, ['Agente_ID', 'Edad_Anos', 'Simulacion_ID'], 'muertes'):
        agregar_resultado(resultados, 'P6', '¿Reproducción joven acorta la vida?', 'Datos insuficientes')
        return

    padres = df_rel[df_rel['tipo'] == 'padre'].copy()
    if padres.empty:
        agregar_resultado(resultados, 'P6', '¿Reproducción joven acorta la vida?',
                          'Sin eventos reproductivos', None)
        return

    primer_hijo = padres.groupby(['Simulacion_ID', 'source'])['Tick'].min().reset_index()
    primer_hijo.columns = ['Simulacion_ID', 'Agente_ID', 'Tick_Primer_Hijo']
    combinado = pd.merge(primer_hijo,
                         df_muertes[['Simulacion_ID', 'Agente_ID', 'Edad_Anos']],
                         on=['Simulacion_ID', 'Agente_ID'])

    if len(combinado) < 10:
        agregar_resultado(resultados, 'P6', '¿Reproducción joven acorta la vida?',
                          'Muestra insuficiente', None)
        return

    p25 = combinado['Tick_Primer_Hijo'].quantile(0.25)
    jovenes = combinado[combinado['Tick_Primer_Hijo'] <= p25]['Edad_Anos']
    tardios = combinado[combinado['Tick_Primer_Hijo'] > p25]['Edad_Anos']
    r, p_val = spearmanr(combinado['Tick_Primer_Hijo'], combinado['Edad_Anos'])

    print(f"   n={len(combinado)} | r={r:.3f}, p={p_val:.4f}")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P6: Reproducción Temprana y Longevidad', fontsize=13, fontweight='bold')
    axes[0].scatter(combinado['Tick_Primer_Hijo'], combinado['Edad_Anos'], alpha=0.3, s=10)
    z = np.polyfit(combinado['Tick_Primer_Hijo'], combinado['Edad_Anos'], 1)
    xr = np.linspace(combinado['Tick_Primer_Hijo'].min(), combinado['Tick_Primer_Hijo'].max(), 100)
    axes[0].plot(xr, np.poly1d(z)(xr), 'r-', linewidth=2)
    axes[0].set_xlabel('Tick del primer hijo')
    axes[0].set_ylabel('Edad de muerte (años)')
    axes[0].set_title(f'r={r:.3f} (p={p_val:.4f})')
    axes[1].boxplot([jovenes.tolist(), tardios.tolist()],
                    tick_labels=[f'Jóvenes (≤P25)', 'Tardíos'],
                    patch_artist=True, boxprops=dict(facecolor='lightblue'),
                    medianprops=dict(color='red'))
    axes[1].set_ylabel('Edad de muerte (años)')
    _caption(fig, pregunta='¿La reproduccion joven acorta la longevidad del progenitor?', desc='Izq: scatter tick primer hijo vs edad muerte. Der: boxplot jovenes vs tardios.')
    guardar_grafica(fig, 'P6_reproduccion_joven_longevidad.png')
    dir_str = "negativa" if r < 0 else "positiva"
    sig_str = "significativa" if p_val < 0.05 else "no significativa"
    agregar_resultado(resultados, 'P6', '¿Reproducción joven acorta la vida?',
                      f'Correlación {dir_str} {sig_str} (r={r:.3f}). '
                      f'Vida: jóvenes={jovenes.mean():.1f} vs tardíos={tardios.mean():.1f} años',
                      r, 'Spearman r')


def analizar_linajes_extintos_fundadores(datos, resultados):
    """
    P7: ¿Los linajes extintos tempranamente muestran patrones en la generación fundadora?
    Fuente: relaciones_ACUMULADO (source, target, tipo, Simulacion_ID)
            + muertes_ACUMULADO (Agente_ID, Tick, Edad_Anos, Causa, Simulacion_ID)
    """
    print("─" * 50)
    print("P7: Patrones en linajes extintos")
    df_rel = datos['relaciones']
    df_muertes = datos['muertes']
    if (not verificar_columnas(df_rel, ['source', 'target', 'tipo', 'Simulacion_ID'], 'relaciones') or
            not verificar_columnas(df_muertes, ['Agente_ID', 'Tick', 'Edad_Anos', 'Causa', 'Simulacion_ID'], 'muertes')):
        agregar_resultado(resultados, 'P7', '¿Linajes extintos tienen patrón?', 'Datos insuficientes')
        return

    padres = df_rel[df_rel['tipo'] == 'padre'].copy()
    if padres.empty:
        agregar_resultado(resultados, 'P7', '¿Linajes extintos tienen patrón?', 'Sin relaciones', None)
        return

    res_p7 = []
    for sim_id in padres['Simulacion_ID'].unique():
        df_sr = padres[padres['Simulacion_ID'] == sim_id]
        df_sm = df_muertes[df_muertes['Simulacion_ID'] == sim_id]
        todos_targets = set(df_sr['target'].unique())
        fundadores = [s for s in df_sr['source'].unique() if s not in todos_targets]
        rel_dict = defaultdict(list)
        for _, row in df_sr.iterrows():
            rel_dict[row['source']].append(row['target'])
        agentes_muertos = set(df_sm['Agente_ID'].unique())
        tick_p25 = df_sm['Tick'].quantile(0.25) if len(df_sm) > 0 else 0

        for fundador in fundadores:
            visitados = set()
            cola = [fundador]
            while cola:
                actual = cola.pop(0)
                if actual in visitados:
                    continue
                visitados.add(actual)
                cola.extend(rel_dict.get(actual, []))
            familia = visitados
            muertos_familia = familia.intersection(agentes_muertos)
            if len(muertos_familia) == 0:
                continue
            muertos_tempranos = df_sm[(df_sm['Agente_ID'].isin(familia)) & (df_sm['Tick'] <= tick_p25)]
            extincion_temprana = len(muertos_tempranos) == len(familia)
            datos_fund = df_sm[df_sm['Agente_ID'] == fundador]
            edad_fund = datos_fund['Edad_Anos'].values[0] if len(datos_fund) > 0 else None
            causa_fund = datos_fund['Causa'].values[0] if len(datos_fund) > 0 else 'Vivo'
            res_p7.append({'Simulacion_ID': sim_id, 'Fundador': fundador,
                           'Tam_Familia': len(familia), 'Extincion_Temprana': extincion_temprana,
                           'Edad_Fundador': edad_fund, 'Causa_Fundador': causa_fund})

    if not res_p7:
        agregar_resultado(resultados, 'P7', '¿Linajes extintos tienen patrón?', 'Sin datos', None)
        return

    df_p7 = pd.DataFrame(res_p7)
    extintos = df_p7[df_p7['Extincion_Temprana'] == True]
    sobrevivientes = df_p7[df_p7['Extincion_Temprana'] == False]
    edad_ext = extintos['Edad_Fundador'].dropna().mean()
    edad_surv = sobrevivientes['Edad_Fundador'].dropna().mean()
    pct_ext = len(extintos) / len(df_p7) * 100

    print(f"   Linajes: {len(df_p7)} | Extinción temprana: {pct_ext:.1f}%")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P7: Fundadores de Linajes Extintos', fontsize=13, fontweight='bold')
    if len(extintos) > 0 and len(sobrevivientes) > 0:
        axes[0].boxplot([extintos['Edad_Fundador'].dropna().tolist(),
                         sobrevivientes['Edad_Fundador'].dropna().tolist()],
                        tick_labels=['Extintos', 'Sobrevivientes'],
                        patch_artist=True, boxprops=dict(facecolor='lightcoral'),
                        medianprops=dict(color='red'))
        axes[0].set_ylabel('Edad fundador (años)')
    if len(extintos) > 0:
        cc = extintos['Causa_Fundador'].value_counts()
        axes[1].pie(cc.values, labels=cc.index, autopct='%1.1f%%')
        axes[1].set_title('Causas de muerte en fundadores extintos')
    _caption(fig, pregunta='¿Los linajes extintos tienen patrones en el fundador?', desc='Comparacion de edad de fundadores de linajes extintos vs sobrevivientes.')
    guardar_grafica(fig, 'P7_linajes_extintos_fundadores.png')
    diff = edad_ext - edad_surv if not pd.isna(edad_ext) and not pd.isna(edad_surv) else None
    agregar_resultado(resultados, 'P7', '¿Linajes extintos tienen patrón?',
                      f'{pct_ext:.1f}% extinción temprana. Edad fund: ext={edad_ext:.1f} vs surv={edad_surv:.1f}',
                      diff, 'diff años')


def analizar_amigos_longevidad(datos, resultados):
    """
    P8: ¿Los agentes con más amigos viven más?
    Fuente: relaciones_ACUMULADO (source, target, tipo, Simulacion_ID)
            + muertes_ACUMULADO (Agente_ID, Edad_Anos, Simulacion_ID)
    """
    print("─" * 50)
    print("P8: Amistades y longevidad")
    df_rel = datos['relaciones']
    df_muertes = datos['muertes']
    if (not verificar_columnas(df_rel, ['source', 'target', 'tipo', 'Simulacion_ID'], 'relaciones') or
            not verificar_columnas(df_muertes, ['Agente_ID', 'Edad_Anos', 'Simulacion_ID'], 'muertes')):
        agregar_resultado(resultados, 'P8', '¿Más amigos → más longevidad?', 'Datos insuficientes')
        return

    # ======================================================================
    # 20260716 FIX-H: normalizar el filtro y separar iniciales vs emergentes.
    # ----------------------------------------------------------------------
    # MOTIVO: hasta el 20260716 este PI reportaba "Sin amistades" en los 13
    #   escenarios. La causa NO estaba aquí sino en el simulador: las amistades
    #   iniciales se escribían con un timestamp distinto al del lote y quedaban
    #   fuera del ACUMULADO (ver FIX-A1). Este bloque añade robustez al filtro
    #   (espacios, mayúsculas) y distingue las amistades sembradas en la
    #   inicialización (tick 0) de las emergentes (tick > 0), que es la
    #   distinción relevante para la hipótesis de protección social.
    # ======================================================================
    df_rel = df_rel.copy()
    df_rel['tipo'] = df_rel['tipo'].astype(str).str.strip().str.lower()
    # 20260721 (congruencia FIX-R): solo vínculos vigentes de tipo 'amigo'.
    # Las filas examigo_olvido / examigo_cupo son disoluciones y NO se cuentan
    # como amistades; el filtro '== amigo' ya las excluye, se documenta aquí.
    amistades = df_rel[df_rel['tipo'] == 'amigo'].copy()
    if amistades.empty:
        agregar_resultado(resultados, 'P8', '¿Más amigos → más longevidad?', 'Sin amistades', None)
        return

    # Desglose iniciales (tick 0) vs emergentes (tick > 0)
    if 'Tick' in amistades.columns:
        _t = pd.to_numeric(amistades['Tick'], errors='coerce').fillna(-1)
        n_ini = int((_t == 0).sum())
        n_eme = int((_t > 0).sum())
        print(f"   Amistades: {n_ini} iniciales (tick 0) | {n_eme} emergentes (tick > 0)")

    am_src = amistades.groupby(['Simulacion_ID', 'source'])['target'].count().reset_index()
    am_src.columns = ['Simulacion_ID', 'Agente_ID', 'Am_Source']
    am_tgt = amistades.groupby(['Simulacion_ID', 'target'])['source'].count().reset_index()
    am_tgt.columns = ['Simulacion_ID', 'Agente_ID', 'Am_Target']
    total = pd.merge(am_src, am_tgt, on=['Simulacion_ID', 'Agente_ID'], how='outer').fillna(0)
    total['Total_Amistades'] = total['Am_Source'] + total['Am_Target']
    combinado = pd.merge(total[['Simulacion_ID', 'Agente_ID', 'Total_Amistades']],
                         df_muertes[['Simulacion_ID', 'Agente_ID', 'Edad_Anos']],
                         on=['Simulacion_ID', 'Agente_ID'])

    if len(combinado) < 10:
        agregar_resultado(resultados, 'P8', '¿Más amigos → más longevidad?', 'Muestra insuficiente', None)
        return

    r, p_val = spearmanr(combinado['Total_Amistades'], combinado['Edad_Anos'])
    print(f"   n={len(combinado)} | r={r:.3f}, p={p_val:.4f}")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P8: Amistades y Longevidad', fontsize=13, fontweight='bold')
    axes[0].scatter(combinado['Total_Amistades'], combinado['Edad_Anos'], alpha=0.3, s=10)
    if len(combinado) > 2:
        xr = np.linspace(combinado['Total_Amistades'].min(), combinado['Total_Amistades'].max(), 100)
        axes[0].plot(xr, np.poly1d(np.polyfit(combinado['Total_Amistades'],
                                               combinado['Edad_Anos'], 1))(xr), 'r-')
    axes[0].set_xlabel('Amistades acumuladas')
    axes[0].set_ylabel('Edad de muerte (años)')
    axes[0].set_title(f'r={r:.3f}, p={p_val:.4f}')
    try:
        combinado['Cuartil'] = pd.qcut(combinado['Total_Amistades'], q=4,
                                        labels=['Q1', 'Q2', 'Q3', 'Q4'], duplicates='drop')
        if combinado['Cuartil'].notna().any():
            combinado.boxplot(column='Edad_Anos', by='Cuartil', ax=axes[1])
            axes[1].set_title('Longevidad por cuartil de amistades')
    except Exception:
        pass
    _caption(fig, pregunta='¿Tener mas amigos implica mayor longevidad?', desc='Scatter numero de amigos al morir vs edad de muerte.')
    guardar_grafica(fig, 'P8_amigos_longevidad.png')
    sig_str = "significativa" if p_val < 0.05 else "no significativa"
    agregar_resultado(resultados, 'P8', '¿Más amigos → más longevidad?',
                      f'Correlación Spearman {sig_str} (r={r:.3f}, p={p_val:.4f})', r, 'Spearman r')


def analizar_dinamica_amistades(datos, resultados):
    """
    PI-red (20260721): dinámica de formación y disolución de amistades.

    Congruente con FIX-P/Q/R del simulador: las amistades ya no son permanentes.
    Se forman (tipo 'amigo', tick>0), se disuelven por enfriamiento
    ('examigo_olvido') o por exceder el cupo Dunbar ('examigo_cupo'). Esta
    función cuantifica el equilibrio entre entrada y salida y la composición de
    las disoluciones por causa.

    Fuente: relaciones_ACUMULADO (source, target, tipo, Tick, Simulacion_ID)
    """
    print("─" * 50)
    print("PI-red: Dinámica de amistades (formación/olvido/cupo)")
    df_rel = datos['relaciones']
    if not verificar_columnas(df_rel, ['tipo', 'Tick', 'Simulacion_ID'], 'relaciones'):
        agregar_resultado(resultados, 'PI-red', 'Dinámica de amistades', 'Datos insuficientes')
        return

    tipos = df_rel['tipo'].astype(str).str.lower().str.strip()
    n_emergentes = int(((tipos == 'amigo') & (df_rel['Tick'] > 0)).sum())
    n_iniciales = int(((tipos == 'amigo') & (df_rel['Tick'] == 0)).sum())
    n_olvido = int((tipos == 'examigo_olvido').sum())
    n_cupo = int((tipos == 'examigo_cupo').sum())
    n_disueltas = n_olvido + n_cupo

    if n_emergentes == 0 and n_disueltas == 0:
        agregar_resultado(resultados, 'PI-red', 'Dinámica de amistades',
                          'Sin dinámica de amistades registrada', None)
        return

    print(f"   Iniciales (tick 0): {n_iniciales} | Emergentes: {n_emergentes}")
    print(f"   Disueltas: {n_disueltas} (olvido={n_olvido}, cupo={n_cupo})")

    # Gráfica: composición de disoluciones + balance formación/disolución
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('Dinámica de amistades: formación y disolución', fontsize=13, fontweight='bold')

    axes[0].bar(['Emergentes', 'Olvido', 'Cupo'], [n_emergentes, n_olvido, n_cupo],
                color=['#e6781e', '#b2abd2', '#d6604d'])
    axes[0].set_ylabel('Número de eventos')
    axes[0].set_title('Formación vs. disolución por causa')

    if n_disueltas > 0:
        axes[1].pie([n_olvido, n_cupo], labels=['Olvido', 'Cupo'],
                    colors=['#b2abd2', '#d6604d'], autopct='%1.1f%%', startangle=90)
        axes[1].set_title('Composición de las disoluciones')
    else:
        axes[1].text(0.5, 0.5, 'Sin disoluciones', ha='center', va='center')
        axes[1].axis('off')

    _caption(fig, pregunta='¿Cómo se forman y disuelven las amistades emergentes?',
             desc='Conteo de amistades emergentes y disoluciones por causa (olvido vs cupo Dunbar).')
    guardar_grafica(fig, 'PIred_dinamica_amistades.png')

    # Razón disolución/formación como indicador de equilibrio
    razon = (n_disueltas / n_emergentes) if n_emergentes > 0 else float('nan')
    agregar_resultado(resultados, 'PI-red', 'Dinámica de amistades',
                      f'Emergentes={n_emergentes}, disueltas={n_disueltas} '
                      f'(olvido={n_olvido}, cupo={n_cupo}); razón disol/form={razon:.2f}',
                      razon, 'disueltas/formadas')


def analizar_parches_top5_tipo_recurso(datos, resultados):
    """
    P9: ¿Los parches top-5 más visitados son renovables o no renovables?
    Fuente: parches_transito_ACUMULADO (Parche_X, Parche_Y, Visitas, Es_Top_5, Simulacion_ID)
            + datos_simulacion_ACUMULADO (ConcentratedResources, Simulacion_ID)
    """
    print("─" * 50)
    print("P9: Tipo de recurso en parches top-5")
    df = datos['parches']
    df_sim = datos['simulacion']
    if not verificar_columnas(df, ['Parche_X', 'Parche_Y', 'Visitas', 'Es_Top_5', 'Simulacion_ID'], 'parches'):
        agregar_resultado(resultados, 'P9', '¿Top-5 son renovables o no?', 'Datos insuficientes')
        return

    CENTRO = 15
    config = df_sim.groupby('Simulacion_ID')['ConcentratedResources'].first().to_dict() \
        if 'ConcentratedResources' in df_sim.columns else {}

    def tipo_recurso(row):
        conc = config.get(row['Simulacion_ID'], True)
        if conc:
            return 'Renovable' if row['Parche_X'] < CENTRO else 'No_Renovable'
        return 'Desconocido'

    df = df.copy()
    df['Tipo_Recurso'] = df.apply(tipo_recurso, axis=1)
    top5 = df[df['Es_Top_5'] == 1]
    no_top5 = df[df['Es_Top_5'] == 0]
    if top5.empty:
        agregar_resultado(resultados, 'P9', '¿Top-5 son renovables o no?', 'Sin parches top-5', None)
        return

    tipo_t = top5['Tipo_Recurso'].value_counts()
    tipo_nt = no_top5['Tipo_Recurso'].value_counts()
    print(f"   Top-5: {tipo_t.to_dict()} | No-top5: {tipo_nt.to_dict()}")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P9: Tipo de Recurso en Parches Top-5', fontsize=13, fontweight='bold')
    if not tipo_t.empty:
        axes[0].pie(tipo_t.values, labels=tipo_t.index, autopct='%1.1f%%')
        axes[0].set_title('TOP-5')
    if not tipo_nt.empty:
        axes[1].pie(tipo_nt.values, labels=tipo_nt.index, autopct='%1.1f%%')
        axes[1].set_title('No top-5')
    n_p9 = _n_sims(df)
    _caption(fig, pregunta='¿Los parches top-5 mas visitados son renovables o no renovables?',
             desc='Izq: tipo de recurso en top-5 parches mas visitados. Der: tipo en el resto.',
             n_sims=n_p9)
    guardar_grafica(fig, 'P9_top5_tipo_recurso.png')
    dom = tipo_t.idxmax() if not tipo_t.empty else 'N/D'
    pct = tipo_t.max() / tipo_t.sum() * 100 if not tipo_t.empty else 0
    agregar_resultado(resultados, 'P9', '¿Top-5 son renovables o no?',
                      f'Tipo dominante top-5: {dom} ({pct:.1f}%)', pct, '%')


def analizar_corredor_transito(datos, resultados):
    """
    P10: ¿Aparece un corredor de tránsito de alta densidad?
    Fuente: parches_transito_ACUMULADO (Parche_X, Parche_Y, Visitas, Simulacion_ID)
            + datos_simulacion_ACUMULADO (ConcentratedResources, Simulacion_ID)
    """
    print("─" * 50)
    print("P10: Corredor de tránsito")
    df = datos['parches']
    df_sim = datos['simulacion']
    if not verificar_columnas(df, ['Parche_X', 'Parche_Y', 'Visitas', 'Simulacion_ID'], 'parches'):
        agregar_resultado(resultados, 'P10', '¿Emerge corredor de tránsito?', 'Datos insuficientes')
        return

    GRID_SIZE = 30
    config = df_sim.groupby('Simulacion_ID')['ConcentratedResources'].first().to_dict() \
        if 'ConcentratedResources' in df_sim.columns else {}

    res_p10 = []
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle('P10: Mapa de Calor de Tránsito', fontsize=13, fontweight='bold')

    for idx, concentrado in enumerate([True, False]):
        sims = [k for k, v in config.items() if v == concentrado]
        if not sims:
            axes[idx].set_title('Sin datos')
            continue
        df_f = df[df['Simulacion_ID'].isin(sims)]
        mapa = df_f.groupby(['Parche_X', 'Parche_Y'])['Visitas'].sum().reset_index()
        grid = np.zeros((GRID_SIZE, GRID_SIZE))
        for _, row in mapa.iterrows():
            x, y = int(row['Parche_X']), int(row['Parche_Y'])
            if 0 <= x < GRID_SIZE and 0 <= y < GRID_SIZE:
                grid[y, x] = row['Visitas']
        flat = grid.flatten()
        total = flat.sum()
        cs = np.cumsum(np.sort(flat))
        n = len(flat)
        gini = (n + 1 - 2 * np.sum(cs) / total) / n if total > 0 else 0
        titulo = "Recursos Concentrados" if concentrado else "Recursos Dispersos"
        im = axes[idx].imshow(grid, cmap='hot', origin='lower', aspect='equal')
        plt.colorbar(im, ax=axes[idx], label='Visitas acumuladas')
        axes[idx].set_xlabel('Coordenada X')
        axes[idx].set_ylabel('Coordenada Y')
        # 20260413: marcar parches R (renovable) y N (no renovable)
        # Si los datos de simulacion tienen info de posiciones, se usa
        if not concentrado:
            # Para recursos dispersos marcar con letras segun tipo
            # Se usan las posiciones conocidas de los primeros sims del grupo
            df_f_last = df_f.copy()
            if 'tipo_recurso' not in df_f_last.columns:
                df_f_last['tipo_recurso'] = 'Desconocido'
            ren_xy  = df_f_last[df_f_last.get('tipo_recurso','Desconocido') == 'Renovable'][['Parche_X','Parche_Y']].drop_duplicates() if 'tipo_recurso' in df_f_last.columns else pd.DataFrame()
            nren_xy = df_f_last[df_f_last.get('tipo_recurso','Desconocido') == 'No_Renovable'][['Parche_X','Parche_Y']].drop_duplicates() if 'tipo_recurso' in df_f_last.columns else pd.DataFrame()
            for _, rw in ren_xy.head(90).iterrows():
                axes[idx].text(rw['Parche_X'], rw['Parche_Y'], 'R', ha='center', va='center',
                               fontsize=4, color='cyan', fontweight='bold')
            for _, rw in nren_xy.head(90).iterrows():
                axes[idx].text(rw['Parche_X'], rw['Parche_Y'], 'N', ha='center', va='center',
                               fontsize=4, color='lime', fontweight='bold')
        axes[idx].set_title(f'{titulo}\nGini visitas={gini:.3f}')
        res_p10.append({'Config': titulo, 'Gini': gini})
        print(f"   {titulo}: Gini visitas={gini:.3f}")

    n_p10 = _n_sims(df)
    _caption(fig, pregunta='¿Aparece un corredor de transito de alta densidad?',
             desc='Mapa de calor de visitas acumuladas por celda. R=renovable, N=no-renovable. '
                  'Gini de visitas: 0=distribucion uniforme, 1=un solo parche concentra todo.',
             metodo_key='gini', n_sims=n_p10)
    guardar_grafica(fig, 'P10_corredor_transito.png')
    if res_p10:
        max_g = max(r['Gini'] for r in res_p10)
        agregar_resultado(resultados, 'P10', '¿Emerge corredor de tránsito?',
                          ', '.join(f"{r['Config']}={r['Gini']:.3f}" for r in res_p10), max_g, 'Gini visitas')
    else:
        agregar_resultado(resultados, 'P10', '¿Emerge corredor de tránsito?', 'Sin datos', None)


def analizar_agotamiento_no_renovables(datos, resultados):
    """
    P11: ¿El agotamiento de no-renovables se correlaciona con caídas poblacionales?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: Tick, No_Renovables_restantes, Poblacion_Total, Simulacion_ID
    """
    print("─" * 50)
    print("P11: Agotamiento de no-renovables")
    df = datos['simulacion']
    if not verificar_columnas(df, ['Tick', 'No_Renovables_restantes', 'Poblacion_Total', 'Simulacion_ID'],
                              'simulacion'):
        agregar_resultado(resultados, 'P11', '¿No-renovables → caída poblacional?', 'Datos insuficientes')
        return

    corrs = []
    for sim_id, grupo in df.groupby('Simulacion_ID'):
        grupo = grupo.sort_values('Tick')
        if len(grupo) > 5:
            r, p = pearsonr(grupo['No_Renovables_restantes'], grupo['Poblacion_Total'])
            corrs.append({'Simulacion_ID': sim_id, 'r': r, 'p': p})

    if not corrs:
        agregar_resultado(resultados, 'P11', '¿No-renovables → caída poblacional?', 'Sin datos', None)
        return

    df_c = pd.DataFrame(corrs)
    r_med = df_c['r'].median()
    pct_sig = (df_c['p'] < 0.05).mean() * 100
    print(f"   r mediano={r_med:.3f} | {pct_sig:.1f}% sims con p<0.05")

    df_avg = df.groupby('Tick').agg(
        Pob=('Poblacion_Total', 'mean'),
        NR=('No_Renovables_restantes', 'mean')
    ).reset_index()

    fig, ax1 = plt.subplots(figsize=(12, 5))
    fig.suptitle('P11: No-Renovables y Dinámica Poblacional', fontsize=13, fontweight='bold')
    ax1.plot(df_avg['Tick'], df_avg['NR'], color='#FF5722', label='No renovables')
    ax1.set_ylabel('No renovables (prom.)', color='#FF5722')
    ax2 = ax1.twinx()
    ax2.plot(df_avg['Tick'], df_avg['Pob'], color='#2196F3', label='Población')
    ax2.set_ylabel('Población (prom.)', color='#2196F3')
    ax1.set_title(f'Correlación mediana r={r_med:.3f}')
    _caption(fig, pregunta='¿El agotamiento de no-renovables se correlaciona con caidas poblacionales?', desc='Serie temporal de no-renovables (rojo) y poblacion (azul). Correlacion de Pearson por simulacion.')
    guardar_grafica(fig, 'P11_no_renovables_poblacion.png')
    agregar_resultado(resultados, 'P11', '¿No-renovables → caída poblacional?',
                      f'r mediano={r_med:.3f}. {pct_sig:.1f}% con p<0.05', r_med, 'Pearson r')


def analizar_gini_predictor_extincion(datos, resultados):
    """
    P12: ¿El índice Gini predice la extinción?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: Tick, Gini_Material, Poblacion_Total, Simulacion_ID
    """
    print("─" * 50)
    print("P12: Gini como predictor de extinción")
    df = datos['simulacion']
    if not verificar_columnas(df, ['Tick', 'Gini_Material', 'Poblacion_Total', 'Simulacion_ID'], 'simulacion'):
        agregar_resultado(resultados, 'P12', '¿El Gini predice extinción?', 'Datos insuficientes')
        return

    # ======================================================================
    # 20260716 FIX-G: criterio de extinción robusto al muestreo.
    # ----------------------------------------------------------------------
    # MOTIVO: el criterio anterior era Poblacion_Total == 0 en el ÚLTIMO
    #   registro. Pero datos_simulacion se muestrea cada DATA_COLLECTION_INTERVAL
    #   ticks (default 50): si la población se extingue en el tick 2975, el
    #   último registro es el del tick 2950 y todavía tiene agentes vivos, así
    #   que la simulación se clasificaba como "sobreviviente".
    #   Verificado 20260715: E2_5 reportó "ninguna simulación se extinguió" con
    #   duración mediana de 2975 ticks y LIMIT_BY_MAX_TICKS=False (sin tope),
    #   es decir sólo pudo haber terminado por extinción.
    # CAMBIO: se considera extinta si (a) la población final es 0, o (b) la
    #   población final cayó por debajo del umbral UMBRAL_EXTINCION respecto de
    #   su máximo histórico, señal de colapso terminal. Se reporta el desglose
    #   para que el criterio sea auditable desde el reporte.
    # ======================================================================
    UMBRAL_EXTINCION = 0.05  # 5% del máximo histórico

    pob_final = df.groupby('Simulacion_ID')['Poblacion_Total'].last()
    pob_max = df.groupby('Simulacion_ID')['Poblacion_Total'].max()

    extintas = set()
    for sim_id in pob_final.index:
        p_fin = pob_final.loc[sim_id]
        p_max = pob_max.loc[sim_id]
        if p_fin == 0:
            extintas.add(sim_id)
        elif p_max > 0 and (p_fin / p_max) <= UMBRAL_EXTINCION:
            extintas.add(sim_id)

    sobrevivientes = set(pob_final.index) - extintas

    n_cero = sum(1 for s in extintas if pob_final.loc[s] == 0)
    n_colapso = len(extintas) - n_cero
    print(f"   Criterio extinción: pob_final==0 → {n_cero} | "
          f"pob_final<={UMBRAL_EXTINCION:.0%} del máximo → {n_colapso}")

    if len(extintas) == 0:
        agregar_resultado(resultados, 'P12', '¿El Gini predice extinción?',
                          'Ninguna simulación se extinguió ni colapsó', None)
        return

    gini_ext, gini_surv = [], []
    for sim_id, grupo in df.groupby('Simulacion_ID'):
        g = grupo.sort_values('Tick')
        ult = g.tail(max(1, len(g) // 5))['Gini_Material'].mean()
        if sim_id in extintas:
            gini_ext.append(ult)
        else:
            gini_surv.append(ult)

    g_ext_m = np.mean(gini_ext) if gini_ext else 0
    g_surv_m = np.mean(gini_surv) if gini_surv else 0
    p_val = None
    if len(gini_ext) > 1 and len(gini_surv) > 1:
        _, p_val = stats.mannwhitneyu(gini_ext, gini_surv, alternative='greater')
    print(f"   Extintas: {len(extintas)} | Gini ext={g_ext_m:.4f} surv={g_surv_m:.4f}")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P12: Gini como Predictor de Extinción', fontsize=13, fontweight='bold')
    # 20260715 FIX: ajustar ejes al rango real de los datos (evita compresión al centro)
    todos_gini = gini_ext + gini_surv
    if todos_gini:
        rango = max(todos_gini) - min(todos_gini)
        margen = max(rango * 0.20, 1e-5)
        x_min = max(0, min(todos_gini) - margen)
        x_max = max(todos_gini) + margen
    else:
        x_min, x_max = 0, 1
    axes[0].hist(gini_ext,  bins=15, alpha=0.7, color='firebrick',  label='Extintas',
                 density=True, range=(x_min, x_max))
    axes[0].hist(gini_surv, bins=15, alpha=0.7, color='steelblue', label='Sobrevivientes',
                 density=True, range=(x_min, x_max))
    axes[0].axvline(g_ext_m,  color='firebrick',  linestyle='--', linewidth=1.5,
                    label=f'Media extintas={g_ext_m:.4f}')
    axes[0].axvline(g_surv_m, color='steelblue', linestyle='--', linewidth=1.5,
                    label=f'Media surv={g_surv_m:.4f}')
    axes[0].set_xlim(x_min, x_max)
    axes[0].legend(fontsize=8)
    df_avg = df.groupby('Tick')['Gini_Material'].mean().reset_index()
    axes[1].plot(df_avg['Tick'], df_avg['Gini_Material'], color='steelblue')
    axes[1].set_title('Evolución temporal del Gini')
    _caption(fig, pregunta='¿El indice Gini predice la extincion?', desc='Comparacion del Gini en la fase final entre simulaciones extintas y sobrevivientes.')
    guardar_grafica(fig, 'P12_gini_predictor_extincion.png')
    p_str = f"p={p_val:.4f}" if p_val is not None else "n/a"
    agregar_resultado(resultados, 'P12', '¿El Gini predice extinción?',
                      f'Gini ext={g_ext_m:.4f} vs surv={g_surv_m:.4f} ({p_str})',
                      g_ext_m, 'Gini extintas')


def analizar_killswitch_extractores(datos, resultados):
    """
    P13: ¿Con KillSwitch=True emergen extractores estables o colapso?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: KillSwitch, Total_wrench, Gini_Material, Tick, Poblacion_Total, Simulacion_ID
    """
    print("─" * 50)
    print("P13: KillSwitch y extractores")
    df = datos['simulacion']
    if not verificar_columnas(df, ['KillSwitch', 'Total_wrench', 'Gini_Material', 'Tick'], 'simulacion'):
        agregar_resultado(resultados, 'P13', '¿KillSwitch genera extractores o colapso?', 'Datos insuficientes')
        return

    res = df.groupby(['Simulacion_ID', 'KillSwitch']).agg(
        Tick_Max=('Tick', 'max'),
        Wrench=('Total_wrench', 'mean'),
        Gini=('Gini_Material', 'mean'),
        Pob_Max=('Poblacion_Total', 'max')
    ).reset_index()
    por_ks = res.groupby('KillSwitch').agg(
        N=('Tick_Max', 'count'),
        Tick_Med=('Tick_Max', 'median'),
        Wrench_M=('Wrench', 'mean'),
        Gini_M=('Gini', 'mean')
    ).reset_index()
    print(por_ks.to_string(index=False))

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle('P13: KillSwitch — Extractores y Duración', fontsize=13, fontweight='bold')
    labels = ['KS=False', 'KS=True']
    for ax, met, tit in zip(axes, ['Tick_Med', 'Wrench_M', 'Gini_M'],
                             ['Duración', 'Wrench prom.', 'Gini prom.']):
        vals = [por_ks[por_ks['KillSwitch'] == v][met].values[0]
                if len(por_ks[por_ks['KillSwitch'] == v]) > 0 else 0
                for v in [False, True]]
        bars = ax.bar(labels, vals, color=['#4CAF50', '#FF5722'], alpha=0.8)
        ax.set_title(tit)
        for bar, val in zip(bars, vals):
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() * 1.02,
                    f'{val:.1f}', ha='center', va='bottom')
    _caption(fig, pregunta='¿El KillSwitch genera extractores estables o colapso?', desc='Comparacion de duracion, wrench promedio y Gini segun KillSwitch activado o no.')
    guardar_grafica(fig, 'P13_killswitch_extractores.png')
    ks_t = por_ks[por_ks['KillSwitch'] == True]
    ks_f = por_ks[por_ks['KillSwitch'] == False]
    dur_t = ks_t['Tick_Med'].values[0] if len(ks_t) > 0 else 0
    dur_f = ks_f['Tick_Med'].values[0] if len(ks_f) > 0 else 0
    concl = "COLAPSO MÁS RÁPIDO" if dur_t < dur_f else "MAYOR DURACIÓN"
    agregar_resultado(resultados, 'P13', '¿KillSwitch genera extractores o colapso?',
                      f'KS=True → {concl} ({dur_t:.0f} vs {dur_f:.0f} ticks)',
                      dur_t - dur_f, 'diff ticks')


def analizar_disociacion_gini_cv(datos, resultados):
    """
    P14: ¿El Gini material y el CV relacional se disocian?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: Gini_Material, CV_Relacional, Tick, Simulacion_ID
    """
    print("─" * 50)
    print("P14: Disociación Gini vs CV relacional")
    df = datos['simulacion']
    if not verificar_columnas(df, ['Gini_Material', 'CV_Relacional'], 'simulacion'):
        agregar_resultado(resultados, 'P14', '¿Gini y CV se disocian?', 'Datos insuficientes')
        return

    df_l = df[['Gini_Material', 'CV_Relacional']].dropna()
    if len(df_l) < 10:
        agregar_resultado(resultados, 'P14', '¿Gini y CV se disocian?', 'Muestra insuficiente')
        return

    r, p = pearsonr(df_l['Gini_Material'], df_l['CV_Relacional'])
    print(f"   r={r:.3f}, p={p:.4f}")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P14: Disociación Gini — CV Relacional', fontsize=13, fontweight='bold')
    axes[0].scatter(df_l['Gini_Material'], df_l['CV_Relacional'], alpha=0.2, s=5,
                    color='#2196F3')
    axes[0].set_xlabel('Gini Material (azul)')
    axes[0].set_ylabel('CV Relacional (rojo)')
    axes[0].set_title(f'r={r:.3f} (p={p:.4f})')
    df_avg = df.groupby('Tick')[['Gini_Material', 'CV_Relacional']].mean().reset_index()
    ax2 = axes[1]
    # 20260715 FIX: leyenda de colores explícita para ambos ejes
    line1, = ax2.plot(df_avg['Tick'], df_avg['Gini_Material'],
                      color='#2196F3', label='Gini Material (azul)', linewidth=2)
    ax2.set_ylabel('Gini Material', color='#2196F3')
    ax2.tick_params(axis='y', labelcolor='#2196F3')
    ax2b = ax2.twinx()
    line2, = ax2b.plot(df_avg['Tick'], df_avg['CV_Relacional'],
                       color='#FF5722', label='CV Relacional (rojo)', linewidth=2)
    ax2b.set_ylabel('CV Relacional', color='#FF5722')
    ax2b.tick_params(axis='y', labelcolor='#FF5722')
    ax2.set_title('Evolución temporal')
    # Leyenda combinada de ambos ejes
    lines = [line1, line2]
    labels = [l.get_label() for l in lines]
    ax2.legend(lines, labels, loc='upper right', fontsize=8)
    n_p14 = _n_sims(df)
    _caption(fig, pregunta='¿Gini material y CV relacional se disocian?',
             desc='Izq: scatter Gini Material (azul) vs CV Relacional (rojo). Der: evolución temporal con eje dual — azul=Gini, rojo=CV.',
             n_sims=n_p14)
    guardar_grafica(fig, 'P14_gini_cv_disociacion.png')
    estado = "DISOCIADOS" if abs(r) < 0.3 else "CORRELACIONADOS"
    agregar_resultado(resultados, 'P14', '¿Gini y CV se disocian?',
                      f'Están {estado} (r={r:.3f})', r, 'Pearson r')


def analizar_recursos_concentrados_desigualdad(datos, resultados):
    """
    P15: ¿Los recursos concentrados producen mayor desigualdad?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: ConcentratedResources, Gini_Material, Simulacion_ID
    """
    print("─" * 50)
    print("P15: Recursos concentrados y desigualdad")
    df = datos['simulacion']
    if not verificar_columnas(df, ['ConcentratedResources', 'Gini_Material', 'Simulacion_ID'], 'simulacion'):
        agregar_resultado(resultados, 'P15', '¿Recursos conc. → mayor desigualdad?', 'Datos insuficientes')
        return

    gini_sim = df.groupby(['Simulacion_ID', 'ConcentratedResources'])['Gini_Material'].mean().reset_index()
    conc = gini_sim[gini_sim['ConcentratedResources'] == True]['Gini_Material']
    disp = gini_sim[gini_sim['ConcentratedResources'] == False]['Gini_Material']
    g_c = conc.mean() if len(conc) > 0 else 0
    g_d = disp.mean() if len(disp) > 0 else 0
    p_val = None
    if len(conc) > 1 and len(disp) > 1:
        _, p_val = stats.mannwhitneyu(conc, disp, alternative='greater')
    print(f"   Gini conc={g_c:.4f} disp={g_d:.4f}")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P15: Recursos Concentrados vs. Desigualdad', fontsize=13, fontweight='bold')
    axes[0].bar(['Concentrado', 'Disperso'], [g_c, g_d], color=['#FF5722', '#4CAF50'], alpha=0.8)
    axes[0].set_ylabel('Gini Material promedio')
    for v, pos in zip([g_c, g_d], [0, 1]):
        axes[0].text(pos, v * 1.02, f'{v:.4f}', ha='center', va='bottom')
    data_bp = [d for d in [conc.tolist(), disp.tolist()] if d]
    lbl_bp = [l for l, d in zip(['Concentrado', 'Disperso'], [conc, disp]) if len(d) > 0]
    if data_bp:
        axes[1].boxplot(data_bp, tick_labels=lbl_bp, patch_artist=True,
                        boxprops=dict(facecolor='lightblue'), medianprops=dict(color='red'))
    _caption(fig, pregunta='¿Los recursos concentrados producen mayor desigualdad?', desc='Comparacion del indice Gini segun distribucion de recursos concentrada vs aleatoria.')
    guardar_grafica(fig, 'P15_recursos_concentrados_desigualdad.png')
    mayor = "concentrados" if g_c > g_d else "dispersos"
    agregar_resultado(resultados, 'P15', '¿Recursos conc. → mayor desigualdad?',
                      f'Mayor desigualdad con {mayor}. Gini: conc={g_c:.4f}, disp={g_d:.4f}',
                      g_c - g_d, 'diff Gini')


def analizar_densidad_anticonceptivo(datos, resultados):
    """
    P16: ¿La densidad actúa como anticonceptivo?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: Densidad_Promedio, Nacimientos_30ticks, Penalizacion_Security_Prom, Simulacion_ID
    """
    print("─" * 50)
    print("P16: Densidad como anticonceptivo")
    df = datos['simulacion']
    if not verificar_columnas(df, ['Densidad_Promedio', 'Nacimientos_30ticks'], 'simulacion'):
        agregar_resultado(resultados, 'P16', '¿Densidad frena reproducción?', 'Datos insuficientes')
        return

    df_l = df[['Densidad_Promedio', 'Nacimientos_30ticks']].dropna()
    df_l = df_l[df_l['Densidad_Promedio'] > 0]
    if len(df_l) < 10:
        agregar_resultado(resultados, 'P16', '¿Densidad frena reproducción?', 'Muestra insuficiente')
        return

    r, p = spearmanr(df_l['Densidad_Promedio'], df_l['Nacimientos_30ticks'])
    print(f"   r={r:.3f}, p={p:.4f}")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P16: Densidad y Nacimientos', fontsize=13, fontweight='bold')
    axes[0].scatter(df_l['Densidad_Promedio'], df_l['Nacimientos_30ticks'], alpha=0.2, s=5)
    axes[0].set_xlabel('Densidad promedio')
    axes[0].set_ylabel('Nacimientos 30 ticks')
    axes[0].set_title(f'r={r:.3f}')
    if 'Penalizacion_Security_Prom' in df.columns:
        df_p = df[['Penalizacion_Security_Prom', 'Nacimientos_30ticks']].dropna()
        if len(df_p) > 5:
            r2, _ = spearmanr(df_p['Penalizacion_Security_Prom'], df_p['Nacimientos_30ticks'])
            axes[1].scatter(df_p['Penalizacion_Security_Prom'], df_p['Nacimientos_30ticks'],
                            alpha=0.2, s=5, color='orange')
            axes[1].set_title(f'PenSeg vs Nac: r={r2:.3f}')
    _caption(fig, pregunta='¿La densidad poblacional frena la reproduccion?', desc='Scatter densidad vs nacimientos. Correlacion de Spearman por simulacion.')
    guardar_grafica(fig, 'P16_densidad_anticonceptivo.png')
    efecto = "SUPRIME" if r < -0.2 else ("INCREMENTA" if r > 0.2 else "NO AFECTA")
    agregar_resultado(resultados, 'P16', '¿Densidad frena reproducción?',
                      f'Densidad {efecto} nacimientos (r={r:.3f})', r, 'Spearman r')


def analizar_oscilacion_lotka_volterra(datos, resultados):
    """
    P17: ¿Existe oscilación cíclica tipo Lotka-Volterra?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: Tick, Poblacion_Total, Renovables_restantes, Simulacion_ID
    """
    print("─" * 50)
    print("P17: Oscilación cíclica Lotka-Volterra")
    df = datos['simulacion']
    if not verificar_columnas(df, ['Tick', 'Poblacion_Total', 'Renovables_restantes'], 'simulacion'):
        agregar_resultado(resultados, 'P17', '¿Existe oscilación cíclica?', 'Datos insuficientes')
        return

    sim_val = df.groupby('Simulacion_ID')['Tick'].count()
    sim_val = sim_val[sim_val >= 100].index.tolist()
    if not sim_val:
        agregar_resultado(resultados, 'P17', '¿Existe oscilación cíclica?',
                          'Ninguna sim ≥ 100 registros', None)
        return

    max_lags = 50
    ac_pob, ac_ren = [], []
    for sim_id in sim_val[:10]:
        gr = df[df['Simulacion_ID'] == sim_id].sort_values('Tick')
        pob = gr['Poblacion_Total'].values
        ren = gr['Renovables_restantes'].values
        if len(pob) > max_lags + 5:
            ac_pob.append([np.corrcoef(pob[:-lag], pob[lag:])[0, 1]
                           if len(pob[:-lag]) > 2 else 0
                           for lag in range(1, min(max_lags + 1, len(pob) - 1))])
        if len(ren) > max_lags + 5:
            ac_ren.append([np.corrcoef(ren[:-lag], ren[lag:])[0, 1]
                           if len(ren[:-lag]) > 2 else 0
                           for lag in range(1, min(max_lags + 1, len(ren) - 1))])

    min_len = min(len(a) for a in ac_pob) if ac_pob else 0
    pob_mean = np.mean([a[:min_len] for a in ac_pob], axis=0) if ac_pob else []
    ren_mean = np.mean([a[:min_len] for a in ac_ren], axis=0) if ac_ren else []
    ciclo_pob = any(abs(v) > 0.2 for v in pob_mean[5:]) if len(pob_mean) > 5 else False
    ciclo_ren = any(abs(v) > 0.2 for v in ren_mean[5:]) if len(ren_mean) > 5 else False
    print(f"   Ciclos población: {ciclo_pob} | Ciclos renovables: {ciclo_ren}")

    df_avg = df.groupby('Tick')[['Poblacion_Total', 'Renovables_restantes']].mean().reset_index()
    fig, axes = plt.subplots(2, 2, figsize=(13, 10))
    fig.suptitle('P17: Oscilación Lotka-Volterra', fontsize=13, fontweight='bold')
    axes[0, 0].plot(df_avg['Tick'], df_avg['Poblacion_Total'], color='#2196F3')
    axes[0, 0].set_title('Dinámica Poblacional')
    axes[0, 1].plot(df_avg['Tick'], df_avg['Renovables_restantes'], color='#4CAF50')
    axes[0, 1].set_title('Dinámica Renovables')
    if len(pob_mean) > 0:
        axes[1, 0].plot(range(1, len(pob_mean) + 1), pob_mean, color='#2196F3')
        axes[1, 0].axhline(0.2, color='red', linestyle='--')
        axes[1, 0].axhline(-0.2, color='red', linestyle='--')
        axes[1, 0].set_title(f'AC Población (ciclos={ciclo_pob})')
    if len(ren_mean) > 0:
        axes[1, 1].plot(range(1, len(ren_mean) + 1), ren_mean, color='#4CAF50')
        axes[1, 1].axhline(0.2, color='red', linestyle='--')
        axes[1, 1].axhline(-0.2, color='red', linestyle='--')
        axes[1, 1].set_title(f'AC Renovables (ciclos={ciclo_ren})')
    _caption(fig, pregunta='¿Existe oscilacion ciclica tipo Lotka-Volterra?', desc='Serie temporal de poblacion y renovables. Se detecta ciclicidad por autocorrelacion.')
    guardar_grafica(fig, 'P17_oscilacion_lotka_volterra.png')
    agregar_resultado(resultados, 'P17', '¿Existe oscilación cíclica?',
                      f'Ciclos pob: {ciclo_pob}. Ciclos renov: {ciclo_ren}',
                      int(ciclo_pob or ciclo_ren), 'booleano')


def analizar_diversidad_roles(datos, resultados):
    """
    P18: ¿Qué combinación de parámetros produce mayor diversidad de roles?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: Total_Trucks, Total_wrench, AR_Activa, Poblacion_Total,
              KillSwitch, ConcentratedResources, Tick, Simulacion_ID
    """
    print("─" * 50)
    print("P18: Diversidad de roles")
    df = datos['simulacion']
    req = ['Total_Trucks', 'Total_wrench', 'AR_Activa', 'Poblacion_Total', 'KillSwitch', 'ConcentratedResources']
    if not verificar_columnas(df, req, 'simulacion'):
        agregar_resultado(resultados, 'P18', '¿Qué parámetros maximizan diversidad?', 'Datos insuficientes')
        return

    df = df.copy()
    df['N_Trucks'] = df['Total_Trucks']
    df['N_Wrench'] = df['Total_wrench']
    df['N_AR'] = df['AR_Activa']
    df['N_Persona'] = (df['Poblacion_Total'] - df['N_Trucks'] - df['N_Wrench'] - df['N_AR']).clip(lower=0)

    def shannon(row):
        total = row['Poblacion_Total']
        if total == 0:
            return 0
        props = [row['N_Trucks'] / total, row['N_Wrench'] / total,
                 row['N_AR'] / total, row['N_Persona'] / total]
        return -sum(p * np.log(p + 1e-10) for p in props if p > 0)

    df['Shannon_Roles'] = df.apply(shannon, axis=1)
    df['Condicion'] = df.apply(
        lambda r: f"KS={'T' if r['KillSwitch'] else 'F'}_RC={'T' if r['ConcentratedResources'] else 'F'}",
        axis=1)
    resumen = df.groupby('Condicion')['Shannon_Roles'].mean().reset_index()
    resumen.columns = ['Condicion', 'Shannon_Prom']
    resumen = resumen.sort_values('Shannon_Prom', ascending=False)
    print(resumen.to_string(index=False))

    df_t = df.groupby('Tick').agg(
        Trucks=('N_Trucks', 'sum'), Wrench=('N_Wrench', 'sum'),
        AR=('N_AR', 'sum'), Total=('Poblacion_Total', 'sum')).reset_index()
    for c in ['Trucks', 'Wrench', 'AR']:
        df_t[c] = df_t[c] / df_t['Total'].clip(lower=1)

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    fig.suptitle('P18: Diversidad de Roles', fontsize=13, fontweight='bold')
    bars = axes[0].bar(resumen['Condicion'], resumen['Shannon_Prom'],
                       color=['#4CAF50', '#2196F3', '#FF9800', '#9C27B0'][:len(resumen)], alpha=0.8)
    axes[0].set_ylabel('Shannon H promedio')
    for bar, val in zip(bars, resumen['Shannon_Prom']):
        axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() * 1.02,
                     f'{val:.3f}', ha='center', va='bottom')
    axes[1].stackplot(df_t['Tick'], df_t['AR'], df_t['Trucks'], df_t['Wrench'],
                      1 - df_t['AR'] - df_t['Trucks'] - df_t['Wrench'],
                      labels=['Mariposa', 'Camión', 'Llave', 'Persona'],
                      colors=['#FFD700', '#2196F3', '#FF5722', '#9E9E9E'], alpha=0.8)
    axes[1].legend(loc='upper right', fontsize=8)
    axes[1].set_title('Composición de roles en el tiempo')
    _caption(fig, pregunta='¿Que parametros maximizan la diversidad de roles?', desc='Indice de Shannon de diversidad de roles por configuracion experimental.')
    guardar_grafica(fig, 'P18_diversidad_roles.png')
    mejor = resumen.iloc[0]['Condicion']
    mejor_sh = resumen.iloc[0]['Shannon_Prom']
    agregar_resultado(resultados, 'P18', '¿Qué parámetros maximizan diversidad?',
                      f'Mayor diversidad: {mejor} (Shannon={mejor_sh:.3f})', mejor_sh, 'Shannon H')


def analizar_concentracion_visitas_parches(datos, resultados):
    """
    P19: ¿Los top-5 concentran más visitas en recursos concentrados?
    Fuente: parches_transito_ACUMULADO (Visitas, Es_Top_5, Simulacion_ID)
            + datos_simulacion_ACUMULADO (ConcentratedResources, Simulacion_ID)
    """
    print("─" * 50)
    print("P19: Concentración de visitas en top-5")
    df = datos['parches']
    df_sim = datos['simulacion']
    if not verificar_columnas(df, ['Visitas', 'Es_Top_5', 'Simulacion_ID'], 'parches'):
        agregar_resultado(resultados, 'P19', '¿Top-5 concentra más visitas?', 'Datos insuficientes')
        return
    if 'ConcentratedResources' not in df_sim.columns:
        agregar_resultado(resultados, 'P19', '¿Top-5 concentra más visitas?',
                          'ConcentratedResources no disponible')
        return

    config = df_sim.groupby('Simulacion_ID')['ConcentratedResources'].first().to_dict()
    df = df.copy()
    df['Conc'] = df['Simulacion_ID'].map(config)

    res_p19 = []
    for val in [True, False]:
        df_v = df[df['Conc'] == val]
        if df_v.empty:
            continue
        total = df_v['Visitas'].sum()
        top5 = df_v[df_v['Es_Top_5'] == 1]['Visitas'].sum()
        pct = top5 / total * 100 if total > 0 else 0
        label = "Concentrado" if val else "Disperso"
        res_p19.append({'Config': label, 'Pct': pct, 'Top5': top5, 'Total': total})
        print(f"   {label}: Top-5 = {pct:.1f}% de visitas")

    if not res_p19:
        agregar_resultado(resultados, 'P19', '¿Top-5 concentra más visitas?', 'Sin datos', None)
        return

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P19: Concentración de Visitas Top-5', fontsize=13, fontweight='bold')
    labels = [r['Config'] for r in res_p19]
    pcts = [r['Pct'] for r in res_p19]
    bars = axes[0].bar(labels, pcts, color=['#FF5722', '#4CAF50'][:len(labels)], alpha=0.8)
    for bar, val in zip(bars, pcts):
        axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() * 1.02,
                     f'{val:.1f}%', ha='center', va='bottom')
    axes[0].set_ylabel('% visitas en top-5')
    tv = df[df['Es_Top_5'] == 1]['Visitas']
    ntv = df[df['Es_Top_5'] == 0]['Visitas']
    if len(tv) > 0 and len(ntv) > 0:
        axes[1].boxplot([tv.tolist(), ntv.tolist()], tick_labels=['Top-5', 'No top-5'],
                        patch_artist=True, boxprops=dict(facecolor='lightyellow'),
                        medianprops=dict(color='red'))
        axes[1].set_title('Distribución de visitas')
    _caption(fig, pregunta='¿Los top-5 parches concentran mas visitas en recursos concentrados?', desc='Porcentaje de visitas en top-5 parches segun distribucion de recursos.')
    guardar_grafica(fig, 'P19_concentracion_visitas_parches.png')
    mayor = max(res_p19, key=lambda r: r['Pct'])
    agregar_resultado(resultados, 'P19', '¿Top-5 concentra más visitas?',
                      f'Mayor concentración: {mayor["Config"]} ({mayor["Pct"]:.1f}%)',
                      mayor['Pct'], '%')


def analizar_mortalidad_neonatal_linajes_fertiles(datos, resultados):
    """
    P20: ¿Los linajes más fértiles tienen menor mortalidad neonatal?
    Fuente: relaciones_ACUMULADO (source, target, tipo, Simulacion_ID)
            + muertes_ACUMULADO (Agente_ID, Edad_Dias, Simulacion_ID)
    """
    print("─" * 50)
    print("P20: Mortalidad neonatal en linajes fértiles")
    df_rel = datos['relaciones']
    df_muertes = datos['muertes']
    if (not verificar_columnas(df_rel, ['source', 'target', 'tipo', 'Simulacion_ID'], 'relaciones') or
            not verificar_columnas(df_muertes, ['Agente_ID', 'Edad_Dias', 'Simulacion_ID'], 'muertes')):
        agregar_resultado(resultados, 'P20', '¿Linajes fértiles → menor mortalidad neonatal?',
                          'Datos insuficientes')
        return

    padres = df_rel[df_rel['tipo'] == 'padre'].copy()
    if padres.empty:
        agregar_resultado(resultados, 'P20', '¿Linajes fértiles → menor mortalidad neonatal?',
                          'Sin relaciones padre-hijo', None)
        return

    NEONATAL_DIAS = 12 * 365
    res_p20 = []

    for sim_id in padres['Simulacion_ID'].unique():
        df_sr = padres[padres['Simulacion_ID'] == sim_id]
        df_sm = df_muertes[df_muertes['Simulacion_ID'] == sim_id]
        todos_targets = set(df_sr['target'].unique())
        fundadores = [s for s in df_sr['source'].unique() if s not in todos_targets]
        rel_dict = defaultdict(list)
        for _, row in df_sr.iterrows():
            rel_dict[row['source']].append(row['target'])
        muertos_neonatal = set(df_sm[df_sm['Edad_Dias'] < NEONATAL_DIAS]['Agente_ID'].unique())

        for fundador in fundadores:
            visitados = set()
            cola = [fundador]
            while cola:
                actual = cola.pop(0)
                if actual in visitados:
                    continue
                visitados.add(actual)
                cola.extend(rel_dict.get(actual, []))
            desc = visitados - {fundador}
            if len(desc) == 0:
                continue
            neon = len(desc.intersection(muertos_neonatal))
            res_p20.append({'Simulacion_ID': sim_id, 'Fundador': fundador,
                             'Tam_Linaje': len(desc),
                             'Tasa_Mortalidad_Neonatal': neon / len(desc)})

    if len(res_p20) < 5:
        agregar_resultado(resultados, 'P20', '¿Linajes fértiles → menor mortalidad neonatal?',
                          'Muestra insuficiente', None)
        return

    df_p20 = pd.DataFrame(res_p20)
    r, p = spearmanr(df_p20['Tam_Linaje'], df_p20['Tasa_Mortalidad_Neonatal'])
    media_tasa = df_p20['Tasa_Mortalidad_Neonatal'].mean()
    print(f"   n={len(df_p20)} linajes | r={r:.3f}, p={p:.4f} | tasa media={media_tasa:.3f}")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('P20: Tamaño de Linaje y Mortalidad Neonatal', fontsize=13, fontweight='bold')
    axes[0].scatter(df_p20['Tam_Linaje'], df_p20['Tasa_Mortalidad_Neonatal'],
                    alpha=0.4, s=20, color='steelblue')
    if len(df_p20) > 2:
        xr = np.linspace(df_p20['Tam_Linaje'].min(), df_p20['Tam_Linaje'].max(), 100)
        axes[0].plot(xr, np.poly1d(np.polyfit(df_p20['Tam_Linaje'],
                                               df_p20['Tasa_Mortalidad_Neonatal'], 1))(xr), 'r-')
    axes[0].set_xlabel('Tamaño del linaje')
    axes[0].set_ylabel('Tasa mortalidad neonatal')
    axes[0].set_title(f'r={r:.3f}, p={p:.4f}')
    axes[1].hist(df_p20['Tasa_Mortalidad_Neonatal'], bins=20, color='steelblue', alpha=0.8)
    axes[1].axvline(media_tasa, color='red', linestyle='--', label=f'Media={media_tasa:.3f}')
    axes[1].legend()
    _caption(fig, pregunta='¿Los linajes mas fertiles tienen menor mortalidad neonatal?', desc='Scatter descendencia total del fundador vs tasa de mortalidad neonatal del linaje.')
    guardar_grafica(fig, 'P20_mortalidad_neonatal_linajes.png')
    sig = "significativa" if p < 0.05 else "no significativa"
    agregar_resultado(resultados, 'P20', '¿Linajes fértiles → menor mortalidad neonatal?',
                      f'Correlación {sig} (r={r:.3f}, p={p:.4f}). Tasa media={media_tasa:.3f}',
                      r, 'Spearman r')


def analizar_poblacion_minima_viable(datos, resultados):
    """
    PMV: ¿el piso poblacional que tocan las corridas que SÍ sobreviven cae
    dentro de los rangos documentados en la literatura de conservación?

    Fuente: resultados_totales_ACUMULADO/*.csv (una fila por réplica, no
    por tick -- ver cargar_datos). Columna `poblacion_min_historico`
    (20260816): el piso poblacional más bajo que tocó toda la corrida, ya
    calculado por el simulador tick a tick.

    Filtro obligatorio, decidido con el usuario: solo corridas con
    `poblacion_final > 0` (no extintas). En una corrida extinta,
    `poblacion_min_historico` es simplemente el último tramo antes de
    llegar a cero -- no evidencia de que la población pudiera sobrevivir
    desde ahí, mezclarlas sesgaría la comparación hacia abajo.

    Rangos de referencia (no calibrados con datos de este modelo, son
    puntos de comparación externos):
      - Shaffer, M.L. (1981), "Minimum population sizes for species
        conservation", BioScience 31(2) -- regla general "50/500": 50 para
        evitar depresión endogámica a corto plazo, 500 para retener
        potencial evolutivo a largo plazo.
      - Nature Scientific Reports (2020), "Minimum Number of Settlers for
        Survival on Another Planet" -- 98 personas para 100% de éxito en
        un viaje generacional aislado (simulación Monte Carlo HERITAGE),
        el escenario más comparable a una población fundadora chica y
        aislada como la de este modelo.
    """
    print("─" * 50)
    print("PMV: Población Mínima Viable")
    df_rt = datos.get('resultados_totales', pd.DataFrame())
    if not verificar_columnas(df_rt, ['poblacion_final', 'poblacion_min_historico'], 'resultados_totales'):
        agregar_resultado(resultados, 'PMV', '¿El piso poblacional cae en los rangos de la literatura?',
                          'Datos insuficientes (falta resultados_totales_*.csv o es de antes del 20260816)')
        return

    df_vivas = df_rt[df_rt['poblacion_final'] > 0].copy()
    n_extintas = (df_rt['poblacion_final'] <= 0).sum()
    if df_vivas.empty:
        print(f"   0 réplicas no-extintas de {len(df_rt)} totales -- nada que comparar")
        agregar_resultado(resultados, 'PMV', '¿El piso poblacional cae en los rangos de la literatura?',
                          f'0 de {len(df_rt)} réplicas sobrevivieron -- sin dato de piso poblacional viable')
        return

    pisos = df_vivas['poblacion_min_historico']
    n_bajo_50 = (pisos < 50).sum()
    n_50_500 = ((pisos >= 50) & (pisos < 500)).sum()
    n_500_mas = (pisos >= 500).sum()
    mediana_piso = pisos.median()
    print(f"   {len(df_vivas)} réplicas no-extintas de {len(df_rt)} totales")
    print(f"   Piso poblacional: mediana={mediana_piso:.0f} | <50: {n_bajo_50} | 50-500: {n_50_500} | ≥500: {n_500_mas}")

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(pisos, bins=max(5, min(30, len(pisos))), color='steelblue', alpha=0.8)
    for valor, etiqueta, color in [(50, 'Shaffer 1981: 50 (corto plazo)', '#E65100'),
                                    (98, 'Nature 2020: 98 (viaje aislado)', '#2E7D32'),
                                    (500, 'Shaffer 1981: 500 (largo plazo)', '#6A1B9A')]:
        ax.axvline(valor, color=color, linestyle='--', label=etiqueta)
    ax.set_xlabel('Población mínima histórica (solo réplicas no-extintas)')
    ax.set_ylabel('Número de réplicas')
    ax.set_title(f'{len(df_vivas)} de {len(df_rt)} réplicas sobrevivieron | mediana del piso={mediana_piso:.0f}')
    ax.legend(fontsize=8)
    _caption(fig, pregunta='¿El piso poblacional de las corridas que sobreviven cae en los rangos documentados?',
             desc='Histograma de la población mínima histórica, solo réplicas con población final > 0. Líneas verticales: umbrales de la literatura de conservación (Shaffer 1981, Nature 2020).',
             n_sims=len(df_vivas))
    guardar_grafica(fig, 'PMV_poblacion_minima_viable.png')

    hallazgo = (f'{len(df_vivas)}/{len(df_rt)} réplicas no-extintas ({n_extintas} extintas). '
               f'Piso mediano={mediana_piso:.0f}. Por rango: <50={n_bajo_50}, 50-500={n_50_500}, ≥500={n_500_mas}.')
    agregar_resultado(resultados, 'PMV', '¿El piso poblacional cae en los rangos de la literatura?',
                      hallazgo, mediana_piso, 'agentes')

# ======================================================================
# SECCIÓN 6: ANÁLISIS ESTADÍSTICO AVANZADO (de MaslowAnalytics)
# ======================================================================

def _load_mock_census_data():
    return pd.DataFrame({
        'Tick_Equivalente': [0, 3650, 7300, 10950],
        'Censo_Pob_0_14_Pct': [25.0, 22.0, 20.0, 18.0],
        'Censo_Pob_15_64_Pct': [65.0, 67.0, 68.0, 69.0],
        'Censo_Pob_65_mas_Pct': [10.0, 11.0, 12.0, 13.0],
        'Censo_Esperanza_Vida': [70, 72, 74, 76]
    })


def run_validacion_demografica(df_sim, census_data=None):
    """
    Valida la distribución etaria de la simulación contra datos censales.
    Columnas fuente: Simulacion_ID, Tick,
                     Poblacion_0_14, Poblacion_15_64, Poblacion_65_mas,
                     Edad_muertos (opcional)
    """
    if df_sim is None or df_sim.empty:
        return None

    if census_data is None:
        census_data = _load_mock_census_data()

    # Detectar columnas etarias con sus nombres exactos del simulador
    COL_0_14 = next((c for c in ['Poblacion_0_14', 'Tortugas_0_14', 'tortugas_0-14']
                     if c in df_sim.columns), None)
    COL_15_64 = next((c for c in ['Poblacion_15_64', 'Tortugas_15_64', 'tortugas_15-64']
                      if c in df_sim.columns), None)
    COL_65 = next((c for c in ['Poblacion_65_mas', 'Tortugas_65_mas', 'tortugas_65+']
                   if c in df_sim.columns), None)

    if not all([COL_0_14, COL_15_64, COL_65]):
        print("  ⚠️  Validación: columnas etarias no encontradas")
        return None

    df = df_sim.copy()
    df = df.rename(columns={COL_0_14: 'Poblacion_0_14',
                              COL_15_64: 'Poblacion_15_64',
                              COL_65: 'Poblacion_65_mas'})

    for col in ['Poblacion_0_14', 'Poblacion_15_64', 'Poblacion_65_mas']:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    resultados_val = []
    for sim_id, grupo in df.groupby('Simulacion_ID'):
        total = (grupo['Poblacion_0_14'].fillna(0) +
                 grupo['Poblacion_15_64'].fillna(0) +
                 grupo['Poblacion_65_mas'].fillna(0))
        total_safe = total.replace(0, np.nan)
        pct_014 = grupo['Poblacion_0_14'].fillna(0) / total_safe * 100
        pct_1564 = grupo['Poblacion_15_64'].fillna(0) / total_safe * 100
        pct_65 = grupo['Poblacion_65_mas'].fillna(0) / total_safe * 100

        df_agg = grupo.groupby('Tick').agg(
            Pct_014=('Poblacion_0_14', 'mean'),
            Pct_1564=('Poblacion_15_64', 'mean'),
            Pct_65=('Poblacion_65_mas', 'mean')
        ).reset_index()
        df_agg['Tick_match'] = df_agg['Tick'].apply(
            lambda x: min(census_data['Tick_Equivalente'],
                          key=lambda y: abs(y - x) if pd.notnull(x) else float('inf')))
        comp = pd.merge(df_agg, census_data, left_on='Tick_match', right_on='Tick_Equivalente', how='inner')

        if comp.empty:
            continue

        for col_sim, col_censo in [('Pct_014', 'Censo_Pob_0_14_Pct'),
                                    ('Pct_1564', 'Censo_Pob_15_64_Pct'),
                                    ('Pct_65', 'Censo_Pob_65_mas_Pct')]:
            tot = (comp['Pct_014'].fillna(0) + comp['Pct_1564'].fillna(0) + comp['Pct_65'].fillna(0))
            tot_safe = tot.replace(0, np.nan)
            comp[f'Pct_sim_{col_sim}'] = comp[col_sim].fillna(0) / tot_safe * 100

        erp = {}
        for col_sim, col_censo, nombre in [('Pct_014', 'Censo_Pob_0_14_Pct', 'ERP_0_14'),
                                             ('Pct_1564', 'Censo_Pob_15_64_Pct', 'ERP_15_64'),
                                             ('Pct_65', 'Censo_Pob_65_mas_Pct', 'ERP_65_mas')]:
            tot = (comp['Pct_014'].fillna(0) + comp['Pct_1564'].fillna(0) + comp['Pct_65'].fillna(0))
            tot_safe = tot.replace(0, np.nan)
            sim_pct = comp[col_sim].fillna(0) / tot_safe * 100
            erp[nombre] = np.abs((sim_pct - comp[col_censo]) /
                                  np.maximum(comp[col_censo], 1e-6) * 100).mean()

        resultados_val.append({
            'Simulacion_ID': sim_id,
            'ERP_0_14_%': erp.get('ERP_0_14', np.nan),
            'ERP_15_64_%': erp.get('ERP_15_64', np.nan),
            'ERP_65_mas_%': erp.get('ERP_65_mas', np.nan),
            'ERP_Promedio_%': np.mean(list(erp.values()))
        })

    return pd.DataFrame(resultados_val) if resultados_val else None


def run_network_analysis(df_relaciones, sim_ids):
    """
    Análisis de redes sociales por simulación.
    Columnas fuente: relaciones_ACUMULADO — Simulacion_ID, Tick, Origen (source), Destino (target)
    Los nombres source/target del simulador se mapean a Origen/Destino por COLUMN_MAPPING.
    """
    if df_relaciones is None or df_relaciones.empty:
        return {}

    # Aceptar tanto 'source'/'target' (nombre original del simulador) como 'Origen'/'Destino'
    if 'source' in df_relaciones.columns and 'Origen' not in df_relaciones.columns:
        df_relaciones = df_relaciones.rename(columns={'source': 'Origen', 'target': 'Destino'})

    required = ['Tick', 'Origen', 'Destino', 'Simulacion_ID']
    if not all(c in df_relaciones.columns for c in required):
        print(f"  ⚠️  Análisis de redes: columnas faltantes. Disponibles: {df_relaciones.columns.tolist()}")
        return {}

    network_results = {}
    for sim_id in tqdm(sim_ids, desc="Redes", unit="sim"):
        df_s = df_relaciones[df_relaciones['Simulacion_ID'] == sim_id].copy()
        max_tick = df_s['Tick'].max()
        df_red = df_s[df_s['Tick'] == max_tick]
        if df_red.empty:
            continue
        try:
            G = nx.from_pandas_edgelist(df_red, source='Origen', target='Destino',
                                         create_using=nx.Graph())
            if G.number_of_nodes() == 0:
                continue
            dc = nx.degree_centrality(G)
            network_results[sim_id] = {
                'nodes': G.number_of_nodes(),
                'edges': G.number_of_edges(),
                'density': nx.density(G),
                'avg_clustering': nx.average_clustering(G),
                'metrics': pd.Series(dc).sort_values(ascending=False).to_frame('Centralidad_Grado')
            }
        except Exception:
            continue
    return network_results


def run_fragility_analysis(df_relaciones, sim_ids):
    """
    Análisis de fragilidad de redes sociales.
    Columnas fuente: igual que run_network_analysis.
    """
    if df_relaciones is None or df_relaciones.empty:
        return {}

    if 'source' in df_relaciones.columns and 'Origen' not in df_relaciones.columns:
        df_relaciones = df_relaciones.rename(columns={'source': 'Origen', 'target': 'Destino'})

    fragility = {}
    for sim_id in tqdm(sim_ids, desc="Fragilidad", unit="sim"):
        df_s = df_relaciones[df_relaciones['Simulacion_ID'] == sim_id].copy()
        max_tick = df_s['Tick'].max()
        df_red = df_s[df_s['Tick'] == max_tick]
        if df_red.empty:
            continue
        try:
            G = nx.from_pandas_edgelist(df_red, source='Origen', target='Destino',
                                         create_using=nx.Graph())
            if G.number_of_nodes() < 2:
                continue
            if COMMUNITY_LOUVAIN_AVAILABLE:
                part = community_louvain.best_partition(G, random_state=42)
                modularity = community_louvain.modularity(part, G)
                n_com = len(set(part.values()))
            else:
                modularity = np.nan
                n_com = 1
            n_comp = nx.number_connected_components(G)
            max_comp = max(len(c) for c in nx.connected_components(G)) if n_comp > 0 else 0
            fragility[sim_id] = {
                'Modularity': modularity,
                'Num_Comunidades': n_com,
                'Num_Componentes_Conexos': n_comp,
                'Max_Componente_Size': max_comp,
                'Componente_Max_Pct': max_comp / G.number_of_nodes() * 100
            }
        except Exception:
            continue
    return fragility


# 20260804 (tarea 9): mismas 8 franjas usadas en la instrumentación del
# simulador (exposicion_edad_S*.csv / registrar_exposicion_edad_acumulativo).
_FRANJAS_EDAD_ANOS_GOMPERTZ = [
    ("0_1", 0.0, 1.0), ("1_5", 1.0, 5.0), ("5_12", 5.0, 12.0),
    ("12_18", 12.0, 18.0), ("18_30", 18.0, 30.0), ("30_45", 30.0, 45.0),
    ("45_65", 45.0, 65.0), ("65_plus", 65.0, 105.0),
]


def run_gompertz_fit(df_muertes, df_exposicion=None):
    """
    20260804 (tarea 9, petición del usuario): ajuste de la LEY DE MORTALIDAD
    DE GOMPERTZ, mu(a) = K0*exp(d*a), sobre la distribución de edades de
    muerte — reemplaza el ajuste anterior (curva de crecimiento poblacional
    P(t) vs. tick), que probaba emergencia de orden en el TAMAÑO de la
    población, no en su mortalidad por edad. Con el ajuste anterior, el
    resultado no decía nada sobre si el riesgo de morir crece con la edad.

    Redacción acordada para tesis: el modelo NO programa esta relación (ver
    FIX-AE, changelog_maslow_v3.md — `edad_factor` se retiró explícitamente
    de la fórmula de mortalidad para que cualquier patrón por edad sea
    puramente emergente). Si la mortalidad emergente se ajusta a Gompertz,
    eso es evidencia de que el modelo reproduce un patrón robusto de
    poblaciones humanas reales — NO se afirma "mejor ajuste = más realista":
    Gompertz falla conocidamente en mortalidad infantil, en la joroba de
    accidentes de adultos jóvenes, y en la desaceleración de la vejez. Un
    ajuste perfecto en TODO el rango sería sospechoso; esas desviaciones, si
    aparecen, son un resultado MÁS fuerte, no una falla del ajuste.

    Columnas fuente:
      df_muertes     — muertes_ACUMULADO: Edad_Anos (edad de cada muerte).
      df_exposicion  — exposicion_edad_ACUMULADO (opcional): población viva
                        por franja de edad, por tick. Con esto, la tasa es
                        AJUSTADA POR EXPOSICIÓN (muertes ÷ agente-días
                        vividos en la franja, anualizada) — lo
                        demográficamente correcto. Sin ella (corridas
                        anteriores a esta instrumentación, 20260804), cae a
                        un conteo de muertes normalizado por el total —
                        MENOS RIGUROSO, marcado explícitamente en el
                        resultado con 'ajustado_por_exposicion': False.
    """
    if df_muertes is None or df_muertes.empty or 'Edad_Anos' not in df_muertes.columns:
        return {}

    edades = pd.to_numeric(df_muertes['Edad_Anos'], errors='coerce').dropna()
    edades = edades[edades >= 0]
    if len(edades) < 4:
        return {}

    muertes_por_franja = []
    puntos_medios = []
    for _, lo, hi in _FRANJAS_EDAD_ANOS_GOMPERTZ:
        n = int(((edades >= lo) & (edades < hi)).sum())
        muertes_por_franja.append(n)
        puntos_medios.append((lo + hi) / 2.0)

    ajustado_por_exposicion = False
    tasas = None
    if df_exposicion is not None and not df_exposicion.empty:
        cols_pob = [f"Pob_{nombre}" for nombre, _, _ in _FRANJAS_EDAD_ANOS_GOMPERTZ]
        if all(c in df_exposicion.columns for c in cols_pob):
            agente_dias = [float(df_exposicion[c].sum()) for c in cols_pob]
            # Tasa anualizada: muertes en la franja / agente-años vividos en la franja
            tasas = [
                (muertes_por_franja[i] / (agente_dias[i] / 365.0)) if agente_dias[i] > 0 else np.nan
                for i in range(len(_FRANJAS_EDAD_ANOS_GOMPERTZ))
            ]
            ajustado_por_exposicion = True

    if tasas is None:
        total_muertes = sum(muertes_por_franja)
        if total_muertes == 0:
            return {}
        tasas = [n / total_muertes for n in muertes_por_franja]

    a = np.array(puntos_medios, dtype=float)
    mu = np.array(tasas, dtype=float)
    valid = np.isfinite(mu) & (mu > 0)
    if valid.sum() < 4:
        return {}
    a, mu = a[valid], mu[valid]

    def gompertz_mu(a, K0, d):
        return K0 * np.exp(d * a)

    p0 = [max(mu[0], 1e-9), 0.01]
    try:
        params, _ = curve_fit(gompertz_mu, a, mu, p0=p0, maxfev=200_000,
                              bounds=([1e-12, -1.0], [np.inf, 1.0]))
    except Exception:
        try:
            ls = least_squares(lambda pars: gompertz_mu(a, *pars) - mu, p0,
                               bounds=([1e-12, -1.0], [np.inf, 1.0]), max_nfev=200_000)
            params = ls.x
        except Exception:
            return {}

    K0, d = params
    a_fit = np.linspace(a.min(), a.max(), 200)
    return {
        'params': {'K0': K0, 'd': d},
        'fit_data': (a_fit, gompertz_mu(a_fit, K0, d)),
        'raw_data': (a, mu),
        'ajustado_por_exposicion': ajustado_por_exposicion,
        'franjas': [nombre for nombre, _, _ in _FRANJAS_EDAD_ANOS_GOMPERTZ],
        'muertes_por_franja': muertes_por_franja,
    }


# ======================================================================
# 20260326 CG438590 — TASAS DEMOGRÁFICAS ACUMULADAS
# Calcula natalidad y mortalidad al estilo INEGI para toda la simulación.
# Fórmula natalidad:  nacimientos_totales × 1000 / personas-año observadas
# Fórmula mortalidad: defunciones_totales × 1000 / personas-año observadas
# Personas-año = Σ(Poblacion_Total) × (30 / 365)   [cada fila cubre 30 ticks ≈ 30 días]
# ======================================================================
def calcular_tasas_demograficas(df_sim):
    """
    Calcula natalidad y mortalidad brutas acumuladas por simulación,
    expresadas en eventos / 1000 habitantes / año (estilo INEGI/ONU).

    Fuente de datos: datos_simulacion_ACUMULADO
      - Nacimientos_30ticks o Natalidad_Demografica  (nacimientos en cada período)
      - Muertos_30ticks                              (defunciones en cada período)
      - Poblacion_Total                              (población en cada período)
      - Simulacion_ID, Tick

    Retorna: DataFrame con una fila por simulación y columnas:
      Simulacion_ID, Nacimientos_Totales, Defunciones_Totales,
      Personas_Anio, Natalidad_Bruta, Mortalidad_Bruta,
      Crecimiento_Natural, Ticks_Observados
    """
    if df_sim is None or df_sim.empty:
        return pd.DataFrame()

    col_nac = 'Nacimientos_30ticks'
    col_mue = 'Muertos_30ticks'
    col_pob = 'Poblacion_Total'

    for c in [col_nac, col_mue, col_pob]:
        if c not in df_sim.columns:
            print(f"  ⚠️  calcular_tasas_demograficas: columna '{c}' no encontrada.")
            return pd.DataFrame()

    df = df_sim.copy()
    for c in [col_nac, col_mue, col_pob]:
        df[c] = pd.to_numeric(df[c], errors='coerce').fillna(0)

    resultados = []
    for sim_id, grp in df.groupby('Simulacion_ID'):
        # Cada fila del CSV representa 30 ticks (DATA_COLLECTION_INTERVAL = 50 ticks default,
        # pero Muertos_30ticks y Nacimientos_30ticks son ventanas de 30 ticks).
        # Personas-año = Σ(Pob_k) × (30 días / 365 días) para cada fila k.
        nacimientos   = grp[col_nac].sum()
        defunciones   = grp[col_mue].sum()
        personas_anio = (grp[col_pob] * (30.0 / 365.0)).sum()
        ticks_obs     = grp['Tick'].max() if 'Tick' in grp.columns else np.nan

        if personas_anio <= 0:
            continue

        natalidad  = nacimientos  * 1000.0 / personas_anio
        mortalidad = defunciones  * 1000.0 / personas_anio
        crec_nat   = natalidad - mortalidad

        resultados.append({
            'Simulacion_ID'      : sim_id,
            'Nacimientos_Totales': int(nacimientos),
            'Defunciones_Totales': int(defunciones),
            'Personas_Anio'      : round(personas_anio, 1),
            'Natalidad_Bruta'    : round(natalidad,  2),
            'Mortalidad_Bruta'   : round(mortalidad, 2),
            'Crecimiento_Natural': round(crec_nat,   2),
            'Ticks_Observados'   : ticks_obs,
        })

    if not resultados:
        return pd.DataFrame()
    return pd.DataFrame(resultados).sort_values('Simulacion_ID')


# ======================================================================
# 20260326 CG438590 — GRAFO DE RED FAMILIAR Y AMISTAD POR SIMULACIÓN
# Genera un PNG por cada simulación mostrando vínculos familiares
# (padre-hijo, hermano) y de amistad con colores y estilos distintos.
# ======================================================================
def grafico_red_familiar_por_sim(df_relaciones):
    """
    Genera un gráfico de red completa (familia + amistad) por cada simulación.

    Fuente: relaciones_ACUMULADO — columnas Simulacion_ID, Origen/source,
            Destino/target, tipo (padre / hermano / amigo).

    Convenciones visuales:
      - Nodos:   gris claro, tamaño proporcional a grado total
      - Aristas padre/hijo: azul sólido, grosor 1.5
      - Aristas hermano:    verde sólido, grosor 1.0
      - Aristas amigo:      naranja punteado, grosor 0.8
    Salida: graficas/red_familiar_S{sim_id}.png  (uno por simulación)
    """
    if df_relaciones is None or df_relaciones.empty:
        return

    # Normalizar nombres de columnas Origen/Destino
    df = df_relaciones.copy()
    if 'source' in df.columns and 'Origen' not in df.columns:
        df = df.rename(columns={'source': 'Origen', 'target': 'Destino'})
    if 'Origen' not in df.columns or 'Destino' not in df.columns:
        print("  ⚠️  red_familiar: columnas Origen/Destino no encontradas.")
        return

    # Normalizar columna tipo
    if 'tipo' not in df.columns:
        df['tipo'] = 'amigo'
    df['tipo'] = df['tipo'].fillna('amigo').str.lower().str.strip()

    # 20260721 (analytics congruente con FIX-R/Q): tipos de disolución de
    # amistad por causa. examigo_olvido = vínculo enfriado (frecuencia baja);
    # examigo_cupo = vínculo desplazado por exceder el cupo Dunbar. Se incluyen
    # en el mapa para que el grafo de red los distinga; NO cuentan como 'amigo'.
    COLOR_TIPO = {
        'padre' : ('#2166ac', 1.5, 'solid',  'Padre/hijo'),
        'hijo'  : ('#2166ac', 1.5, 'solid',  'Padre/hijo'),
        'hermano': ('#4dac26', 1.0, 'solid',  'Hermano'),
        'amigo' : ('#e6781e', 0.8, 'dashed', 'Amigo'),
        'examigo_olvido': ('#b2abd2', 0.5, 'dotted', 'Ex-amigo (olvido)'),
        'examigo_cupo'  : ('#d6604d', 0.5, 'dotted', 'Ex-amigo (cupo)'),
    }
    DEFAULT_EDGE = ('#888888', 0.6, 'dotted', 'Otro')

    sim_ids = df['Simulacion_ID'].unique()
    n_total = len(sim_ids)

    for sim_id in sim_ids:
        df_s = df[df['Simulacion_ID'] == sim_id].copy()
        if df_s.empty:
            continue

        try:
            # 20260413: MultiGraph para no sobrescribir aristas duplicadas entre mismos nodos
            G = nx.MultiGraph()
            edge_attrs = {}

            for _, row in df_s.iterrows():
                u, v = str(row['Origen']), str(row['Destino'])
                t = str(row['tipo']).lower()
                if not G.has_edge(u, v):
                    G.add_edge(u, v)
                    edge_attrs[(u, v)] = t

            if G.number_of_nodes() == 0:
                continue

            # Layout — spring para redes pequeñas, kamada-kawai para medianas
            n_nodes = G.number_of_nodes()
            if n_nodes <= 150:
                pos = nx.spring_layout(G, seed=42, k=1.5 / max(1, n_nodes ** 0.5))
            else:
                pos = nx.kamada_kawai_layout(G)

            fig, ax = plt.subplots(figsize=(14, 11))
            fig.patch.set_facecolor('#f8f8f8')
            ax.set_facecolor('#f8f8f8')

            # Dibujar aristas por tipo
            tipos_presentes = set(edge_attrs.values())
            leyenda_handles = []
            for tipo_key, (color, lw, ls, label) in COLOR_TIPO.items():
                aristas = [(u, v) for (u, v), t in edge_attrs.items() if t == tipo_key]
                if not aristas:
                    continue
                nx.draw_networkx_edges(G, pos, edgelist=aristas, ax=ax,
                                       edge_color=color, width=lw,
                                       style=ls, alpha=0.75)
                import matplotlib.lines as mlines
                leyenda_handles.append(
                    mlines.Line2D([], [], color=color, linewidth=lw,
                                  linestyle=ls, label=label))

            # Aristas de tipos no catalogados
            otros = [(u, v) for (u, v), t in edge_attrs.items()
                     if t not in COLOR_TIPO]
            if otros:
                c, lw, ls, lbl = DEFAULT_EDGE
                nx.draw_networkx_edges(G, pos, edgelist=otros, ax=ax,
                                       edge_color=c, width=lw, style=ls, alpha=0.5)

            # Nodos: tamaño proporcional a grado
            degrees = dict(G.degree())
            node_sizes = [max(30, degrees[n] * 40) for n in G.nodes()]
            nx.draw_networkx_nodes(G, pos, ax=ax, node_size=node_sizes,
                                   node_color='#d0d0d0', edgecolors='#555555',
                                   linewidths=0.5, alpha=0.9)

            # Etiquetas solo si la red es pequeña
            if n_nodes <= 60:
                nx.draw_networkx_labels(G, pos, ax=ax, font_size=6,
                                        font_color='#222222')

            ax.legend(handles=leyenda_handles, loc='upper left',
                      fontsize=9, framealpha=0.8)
            ax.set_title(
                f'Red familiar y de amistad — Simulación {sim_id}\n'
                f'{n_nodes} agentes · {G.number_of_edges()} vínculos',
                fontsize=12, fontweight='bold')
            ax.axis('off')
            plt.tight_layout()

            nombre_archivo = f'red_familiar_S{str(sim_id).zfill(4)}.png'
            guardar_grafica(fig, nombre_archivo)
            print(f"   → {nombre_archivo}  ({n_nodes} nodos, {G.number_of_edges()} aristas)")

        except Exception as e:
            print(f"  ⚠️  Error graficando red sim {sim_id}: {e}")
            continue


def run_correlations(df_sim):
    """
    Matriz de correlaciones de variables clave.
    Columnas fuente: Tick, Poblacion_Total, Nacimientos_30ticks, Natalidad_365ticks,
                     Muertos_30ticks, Edad_muertos, Energia_Promedio, Seguridad_Promedio,
                     Social_Promedio, Estima_Promedio, Autorealizacion_Promedio
    """
    if df_sim is None or df_sim.empty:
        return None
    cols = ['Tick', 'Poblacion_Total', 'Nacimientos_30ticks', 'Natalidad_365ticks',
            'Muertos_30ticks', 'Edad_muertos', 'Energia_Promedio', 'Seguridad_Promedio',
            'Social_Promedio', 'Estima_Promedio', 'Autorealizacion_Promedio']
    present = [c for c in cols if c in df_sim.columns]
    if len(present) < 2:
        return None
    return df_sim[present].corr()


def calcular_esperanza_vida(df_sim):
    """
    Calcula esperanza de vida ponderada por número de muertes.
    Columnas fuente: datos_simulacion_ACUMULADO
      - Edad_muertos (edad media de muertos en ese período de 30 ticks)
      - Muertos_30ticks (número de muertes en ese período)
      - Simulacion_ID, Tick
    """
    if df_sim is None or df_sim.empty:
        return pd.DataFrame()
    if not all(c in df_sim.columns for c in ['Edad_muertos', 'Muertos_30ticks']):
        return pd.DataFrame()

    df = df_sim.copy()
    df['Edad_muertos'] = pd.to_numeric(df['Edad_muertos'], errors='coerce')
    df['Muertos_30ticks'] = pd.to_numeric(df['Muertos_30ticks'], errors='coerce')
    df = df[df['Edad_muertos'].notna() & df['Muertos_30ticks'].notna() & (df['Muertos_30ticks'] > 0)]

    resultados = []
    for sim_id, grupo in df.groupby('Simulacion_ID'):
        total_años = (grupo['Edad_muertos'] * grupo['Muertos_30ticks']).sum()
        total_muertes = grupo['Muertos_30ticks'].sum()
        if total_muertes <= 0:
            continue
        ev = total_años / total_muertes
        edades_rep = []
        for _, row in grupo.iterrows():
            edades_rep.extend([row['Edad_muertos']] * int(row['Muertos_30ticks']))
        arr = np.array(edades_rep)
        resultados.append({
            'Simulacion_ID': sim_id,
            'Esperanza_Vida_Promedio': ev,
            'Desviacion_Estandar': arr.std() if len(arr) > 1 else 0,
            'Numero_Muertes': total_muertes,
            'Edad_Minima': arr.min() if len(arr) > 0 else np.nan,
            'Edad_Maxima': arr.max() if len(arr) > 0 else np.nan,
            'Edad_Mediana': np.median(arr) if len(arr) > 0 else np.nan,
            'Tick_Final': grupo['Tick'].max() if 'Tick' in grupo.columns else np.nan
        })

    if not resultados:
        return pd.DataFrame()
    df_r = pd.DataFrame(resultados)
    if 'Tick_Final' in df_r.columns:
        df_r['Anos_Simulados'] = df_r['Tick_Final'] / TICKS_PER_YEAR
    return df_r.sort_values('Esperanza_Vida_Promedio', ascending=False)


def construir_tabla_estadisticas(df_sim, completed_ids):
    """
    Construye la tabla maestra de estadísticas por simulación.
    Extrae parámetros directamente de las columnas de datos_simulacion_ACUMULADO:
      nindividuos, energiaminima, disminucion, NeedsGrowthFactor,
      MaxCrias, NoRenovablesTotales, KillSwitch, ConcentratedResources,
      TortugasConcentradas, NormalizacionTipo, Tick, Poblacion_Total, AR_Activa
    """
    if df_sim is None or df_sim.empty:
        return pd.DataFrame()

    sim_ids = completed_ids if completed_ids else df_sim['Simulacion_ID'].unique().tolist()
    tabla = []

    for sim_id in tqdm(sim_ids, desc="Tabla estadísticas", unit="sim"):
        grupo = df_sim[df_sim['Simulacion_ID'] == sim_id]
        if grupo.empty:
            continue
        fila = grupo.iloc[0]

        def get_val(col, as_int=False):
            if col not in fila.index or pd.isna(fila[col]) or fila[col] == '':
                return 'N/D'
            try:
                return int(float(fila[col])) if as_int else fila[col]
            except Exception:
                return fila[col]

        def bool_val(col, t_label, f_label):
            v = str(fila.get(col, '')).strip().upper()
            if v in ['TRUE', '1', 'YES', 'VERDADERO', 'V', 'T']:
                return t_label
            elif v in ['FALSE', '0', 'NO', 'FALSO', 'F']:
                return f_label
            return 'N/D'

        dur_ticks = float(grupo['Tick'].max()) if 'Tick' in grupo.columns else np.nan
        dur_anios = f"{dur_ticks / TICKS_PER_YEAR:.1f}" if not np.isnan(dur_ticks) else 'N/D'
        pob_max = int(grupo['Poblacion_Total'].max()) if 'Poblacion_Total' in grupo.columns else 'N/D'
        ar_max = int(grupo['AR_Activa'].max()) if 'AR_Activa' in grupo.columns else 'N/D'

        tabla.append({
            'Simulacion_ID': sim_id,
            'Poblacion_inicial': get_val('nindividuos', as_int=True),
            'Energia_Minima': get_val('energiaminima'),
            'Tasa_Consumo_Metabolico': get_val('disminucion'),
            'Tasa_Crecimiento_Necesidades': get_val('NeedsGrowthFactor'),
            'Maximo_Crias': get_val('MaxCrias', as_int=True),
            'No_Renovables_Iniciales': get_val('NoRenovablesTotales'),
            'KillSwitch': bool_val('KillSwitch', 'Permitidos', 'No Permitidos'),
            'Dist_Recursos': bool_val('ConcentratedResources', 'Concentrada', 'Aleatoria'),
            'Dist_Agentes': bool_val('TortugasConcentradas', 'Concentrada', 'Aleatoria'),
            'Tipo_Normalizacion': get_val('NormalizacionTipo'),
            'Duracion_Anos': dur_anios,
            'Poblacion_Maxima': pob_max,
            'AR_Maxima': ar_max
        })

    return pd.DataFrame(tabla)


def aplicar_normalizacion(df_tabla):
    """
    Aplica las 9 fórmulas de normalización relativa sobre la tabla de estadísticas.
    Variables normalizadas respecto a Poblacion_inicial.
    """
    if df_tabla.empty:
        return df_tabla

    df = df_tabla.copy()
    pob_ini = pd.to_numeric(df.get('Poblacion_inicial', pd.Series(dtype=float)), errors='coerce').replace(0, np.nan)

    # 1. Poblacion_inicial siempre = 1
    df['Pob_ini_norm'] = 1.0
    # 2. Pob_max / pob_ini
    if 'Poblacion_Maxima' in df.columns:
        df['Pob_max_norm'] = pd.to_numeric(df['Poblacion_Maxima'], errors='coerce') / pob_ini
    # 3. AR_max / pob_ini
    if 'AR_Maxima' in df.columns:
        df['AR_max_norm'] = pd.to_numeric(df['AR_Maxima'], errors='coerce') / pob_ini
    # 4. Natalidad_Anual_Promedio / pob_ini
    if 'Natalidad_Anual_Promedio' in df.columns:
        df['Natalidad_norm'] = pd.to_numeric(df['Natalidad_Anual_Promedio'], errors='coerce') / pob_ini
    # 5. Nacimientos_Totales / pob_ini
    if 'Nacimientos_Totales' in df.columns:
        df['Nac_totales_norm'] = pd.to_numeric(df['Nacimientos_Totales'], errors='coerce') / pob_ini
    # 6. Muertes_Totales / pob_ini
    if 'Muertes_Totales' in df.columns:
        df['Muertes_totales_norm'] = pd.to_numeric(df['Muertes_Totales'], errors='coerce') / pob_ini
    # 7. Total_wrench_promedio / pob_ini
    if 'Total_wrench_Promedio' in df.columns:
        df['Wrench_norm'] = pd.to_numeric(df['Total_wrench_Promedio'], errors='coerce') / pob_ini
    # 8. Total_Trucks_promedio / pob_ini
    if 'Total_Trucks_Promedio' in df.columns:
        df['Trucks_norm'] = pd.to_numeric(df['Total_Trucks_Promedio'], errors='coerce') / pob_ini
    # 9. Duracion_Anos / max(Duracion_Anos)
    if 'Duracion_Anos' in df.columns:
        dur = pd.to_numeric(df['Duracion_Anos'], errors='coerce')
        max_dur = dur.max()
        df['Duracion_norm'] = dur / max_dur if max_dur > 0 else np.nan

    return df

# ======================================================================
# SECCIÓN 7: GENERACIÓN DE GRÁFICOS (de MaslowAnalytics)
# ======================================================================

def grafico_evolucion_poblacion(df_sim):
    """
    20260413: N sims en subtitulo + lineas verticales en tick final de cada sim.
    Columnas fuente: Tick, Poblacion_Total, Simulacion_ID
    """
    if df_sim is None or df_sim.empty or 'Tick' not in df_sim.columns:
        return
    n = _n_sims(df_sim)
    df_avg = df_sim.groupby('Tick')['Poblacion_Total'].mean().reset_index()
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df_avg['Tick'] / TICKS_PER_YEAR, df_avg['Poblacion_Total'],
            color='#2196F3', linewidth=2, label='Promedio poblacion')
    ax.set_xlabel('Años simulados')
    ax.set_ylabel('Población total promedio')
    ax.set_title(f'Evolución de la Población Total\nPromedio de {n} simulaciones')
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.5)
    _vlines_fin_sims(ax, df_sim)
    _caption(fig, desc='Evolucion promedio de la poblacion total a lo largo del tiempo.', n_sims=n)
    guardar_grafica(fig, 'EST_evolucion_poblacion.png')


def grafico_grupos_etarios(df_sim):
    """
    Gráfico de distribución porcentual por grupos etarios en el tiempo.
    Columnas fuente: Tick, Poblacion_0_14, Poblacion_15_64, Poblacion_65_mas, Simulacion_ID
    """
    cols_eta = ['Poblacion_0_14', 'Poblacion_15_64', 'Poblacion_65_mas']
    present = [c for c in cols_eta if c in df_sim.columns]
    if len(present) < 1:
        print("  ⚠️  Gráfico etario: columnas no encontradas")
        return

    n_eta = _n_sims(df_sim)
    df_avg = df_sim.groupby('Tick')[present].mean().reset_index()
    total = df_avg[present].sum(axis=1).replace(0, np.nan)
    for c in present:
        df_avg[c] = df_avg[c] / total * 100

    fig, ax = plt.subplots(figsize=(12, 6))
    colores_eta = {'Poblacion_0_14': '#4CAF50', 'Poblacion_15_64': '#2196F3', 'Poblacion_65_mas': '#FF5722'}
    etiquetas = {'Poblacion_0_14': '0-14 años', 'Poblacion_15_64': '15-64 años', 'Poblacion_65_mas': '65+ años'}
    for c in present:
        ax.plot(df_avg['Tick'] / TICKS_PER_YEAR, df_avg[c],
                label=etiquetas.get(c, c), color=colores_eta.get(c, 'gray'), linewidth=2)
    ax.set_xlabel('Años simulados')
    ax.set_ylabel('Porcentaje de la población (%)')
    ax.set_title(f'Distribución por Grupos Etarios\nPromedio de {n_eta} simulaciones')
    ax.legend(loc='upper right')
    ax.grid(True, linestyle='--', alpha=0.5)
    _vlines_fin_sims(ax, df_sim)
    _caption(fig, desc='Distribucion porcentual por cohortes etarias a lo largo del tiempo.', n_sims=n_eta)
    guardar_grafica(fig, 'EST_grupos_etarios.png')


def grafico_necesidades_maslow(df_sim):
    """
    Gráfico de evolución de las necesidades (Jerarquía Maslow).
    Columnas fuente: Tick, Energia_Promedio, Seguridad_Promedio, Social_Promedio,
                     Estima_Promedio, AR_Activa, Simulacion_ID

    20260715 FIX: la columna de energía puede llegar bajo varios nombres según
    la versión del simulador que generó el CSV. Se busca explícitamente entre
    todas las variantes antes de usar cols_nec, para que nunca quede excluida
    por un problema de normalización de nombre.
    """
    # ── Resolver nombre real de la columna de energía ──────────────────────
    _ENERGIA_VARIANTS = [
        'Energia_Promedio',   # nombre canónico post-mapping
        'Energía_avg',        # nombre exacto simulador post-20260413
        'energia_avg',        # post _clean_column_name
        'Energia_avg',        # sin acento, mixto
        'energia_total',      # simulador pre-20260413
        'Energia_Total',
    ]
    energia_col_real = None
    for v in _ENERGIA_VARIANTS:
        if v in df_sim.columns:
            energia_col_real = v
            break

    cols_nec = {}
    if energia_col_real:
        cols_nec[energia_col_real] = ('Energía', '#FF9800')
    else:
        # Búsqueda flexible: cualquier columna cuyo nombre contenga 'energ'
        for c in df_sim.columns:
            if 'energ' in c.lower() and c not in ('energiaminima', 'disminucion'):
                cols_nec[c] = ('Energía', '#FF9800')
                break

    # Resto de necesidades (nombres canónicos post-mapping)
    cols_nec.update({
        'Seguridad_Promedio': ('Seguridad',       '#2196F3'),
        'Social_Promedio':    ('Social',           '#4CAF50'),
        'Estima_Promedio':    ('Estima',           '#9C27B0'),
        'AR_Activa':          ('Autorrealización', '#F44336'),
    })

    present = [(c, lbl, col) for c, (lbl, col) in cols_nec.items()
               if c in df_sim.columns]
    if not present:
        return

    n_nec = _n_sims(df_sim)
    df_avg = df_sim.groupby('Tick')[[c for c, _, _ in present]].mean().reset_index()
    fig, ax = plt.subplots(figsize=(12, 6))
    for c, lbl, color in present:
        if c in df_avg.columns:
            ax.plot(df_avg['Tick'] / TICKS_PER_YEAR, df_avg[c],
                    label=lbl, color=color, linewidth=2)
    ax.set_xlabel('Años simulados')
    ax.set_ylabel('Nivel promedio')
    ax.set_title(f'Evolución de Necesidades (Jerarquía Maslow)\n'
                 f'Promedio de {n_nec} simulaciones')
    ax.legend(loc='upper right')
    ax.grid(True, linestyle='--', alpha=0.5)
    _vlines_fin_sims(ax, df_sim)
    _caption(fig,
             desc='Nivel promedio de cada necesidad de la jerarquía de Maslow a lo largo del tiempo.',
             n_sims=n_nec)
    guardar_grafica(fig, 'EST_necesidades_maslow.png')


def grafico_gompertz(gompertz_res):
    """
    Gráfico del ajuste Gompertz — mortalidad por edad mu(a), escala semi-log
    (el eje Y en log hace que una relación exponencial verdadera se vea como
    una línea recta; desviaciones visibles del ajuste en los extremos —
    mortalidad infantil, joroba juvenil, vejez — son esperables, ver
    run_gompertz_fit()). 20260804 (tarea 9): antes graficaba población vs.
    tick, no mortalidad vs. edad.
    """
    if not gompertz_res:
        return
    a_fit, mu_fit = gompertz_res['fit_data']
    a_raw, mu_raw = gompertz_res['raw_data']
    params = gompertz_res['params']
    K0 = params.get("K0", 0)
    d = params.get("d", 0)
    ajustado = gompertz_res.get('ajustado_por_exposicion', False)
    n_gom = gompertz_res.get('n_sims', '?')

    from scipy.stats import pearsonr as _pr
    try:
        mu_fit_interp = np.interp(a_raw, a_fit, mu_fit)
        r_gom, _ = _pr(np.log(mu_raw), np.log(mu_fit_interp))
    except Exception:
        r_gom = float('nan')

    _tipo_tasa = 'tasa anual ajustada por exposición' if ajustado else 'conteo normalizado — SIN exposición, corrida sin instrumentar'

    fig, ax = plt.subplots(figsize=(11, 6))
    ax.scatter(a_raw, mu_raw, alpha=0.8, s=50, label='Datos reales (por franja de edad)', color='steelblue')
    ax.plot(a_fit, mu_fit, 'r-', linewidth=2, label=f'Ajuste Gompertz  R={r_gom:.3f}')
    ax.set_yscale('log')
    ecuacion = f'μ(a) = {K0:.4g} × exp({d:.4f} × a)'
    ax.set_xlabel('Edad (años)')
    ax.set_ylabel(f'Mortalidad ({_tipo_tasa})')
    ax.set_title(f'Ajuste Gompertz — mortalidad por edad  |  N simulaciones: {n_gom}\n'
                 f'{ecuacion}\n'
                 f'K₀={K0:.4g}  d={d:.4f}  R={r_gom:.3f}  |  {_tipo_tasa}')
    ax.legend()
    ax.grid(True, which='both', linestyle='--', alpha=0.5)
    _caption(fig, desc='Ajuste de la ley de mortalidad de Gompertz mu(a) a la distribucion de edades de muerte.', metodo_key='gompertz', n_sims=n_gom)
    guardar_grafica(fig, 'EST_gompertz_fit.png')


def grafico_esperanza_vida_consolidado(df_sim):
    """
    20260715: ELIMINADO a petición del usuario.
    Esta gráfica quedó suprimida del pipeline de salida.
    La esperanza de vida se reporta en EST_gompertz_fit y en el archivo esperanza_vida_*.csv.
    """
    return  # suprimido


def grafico_red_relaciones(df_relaciones, sim_id_muestra=None):
    """
    20260715: ELIMINADO a petición del usuario.
    Esta gráfica quedó suprimida del pipeline de salida.
    """
    return  # suprimido


def grafico_correlaciones(corr_matrix, n_sims=None):
    """
    Heatmap de la matriz de correlaciones.
    20260715 FIX: filtrar a solo variables resultantes (no parámetros de entrada)
    y agregar etiqueta con número de simulaciones.
    """
    if corr_matrix is None or corr_matrix.empty:
        return
    try:
        # Variables resultantes — excluir parámetros de entrada y flags binarios
        _VARS_RESULTADO = {
            'Gini_Material', 'CV_Relacional', 'Poblacion_Total', 'Poblacion_Max',
            'Poblacion_Min', 'AR_Activa', 'Densidad_Promedio', 'Densidad_Maxima',
            'Nacimientos_30ticks', 'Muertos_30ticks', 'Hazard_Muerte_Promedio',
            'Hazard_Reproduccion_Promedio', 'Total_Trucks', 'Total_wrench',
            'Esperanza_Vida_Media', 'Edad_Media_Poblacion', 'Ratio_Nacimientos_Muertes',
            'Energia_Promedio', 'Seguridad_Promedio', 'Social_Promedio', 'Estima_Promedio',
            'Renovables_restantes', 'No_Renovables_restantes',
        }
        # Filtrar columnas presentes que sean variables resultantes
        cols_resultado = [c for c in corr_matrix.columns if c in _VARS_RESULTADO]
        if len(cols_resultado) < 2:
            cols_resultado = corr_matrix.columns.tolist()  # fallback: todas

        cm = corr_matrix.loc[cols_resultado, cols_resultado]
        n = len(cols_resultado)
        n_label = f"n = {n_sims} simulaciones" if n_sims else ""

        fig, ax = plt.subplots(figsize=(max(8, n * 0.9), max(7, n * 0.9)))
        im = ax.imshow(cm.values, cmap='RdBu_r', vmin=-1, vmax=1, aspect='auto')
        plt.colorbar(im, ax=ax, shrink=0.8)
        ax.set_xticks(range(n))
        ax.set_yticks(range(n))
        ax.set_xticklabels(cols_resultado, rotation=45, ha='right', fontsize=8)
        ax.set_yticklabels(cols_resultado, fontsize=8)
        for i in range(n):
            for j in range(n):
                val = cm.values[i, j]
                if not np.isnan(val):
                    ax.text(j, i, f'{val:.2f}', ha='center', va='center', fontsize=7,
                            color='white' if abs(val) > 0.6 else 'black')
        titulo = f'Matriz de Correlaciones — Variables Resultantes'
        if n_label:
            titulo += f'\n{n_label}'
        ax.set_title(titulo, fontsize=11)
        plt.tight_layout()
        guardar_grafica(fig, 'EST_correlaciones.png')
    except Exception as e:
        print(f"  ⚠️  Error generando heatmap de correlaciones: {e}")


# ======================================================================
# SECCIÓN 8: GENERACIÓN DE REPORTES
# ======================================================================

def generar_reporte_csv(resultados):
    df = pd.DataFrame(resultados)
    df.to_csv(ARCHIVO_REPORTE_CSV, index=False, encoding='utf-8-sig')
    print(f"\n  ✓ Reporte CSV: {ARCHIVO_REPORTE_CSV}")
    return df


def generar_reporte_texto(resultados, datos, stats_extra=None):
    lineas = [
        "=" * 80,
        "REPORTE DE ANÁLISIS — MODELO MASLOW ABM",
        f"Generado: {TIMESTAMP}",
        "=" * 80,
    ]
    df_sim = datos.get('simulacion', pd.DataFrame())
    if not df_sim.empty and 'Simulacion_ID' in df_sim.columns:
        lineas.append(f"\nSimulaciones analizadas: {df_sim['Simulacion_ID'].nunique()}")
        if 'Tick' in df_sim.columns:
            lineas.append(f"Ticks promedio: {df_sim.groupby('Simulacion_ID')['Tick'].max().mean():.0f}")
    for clave, nombre in [('muertes', 'muertes'), ('relaciones', 'relaciones'), ('energia', 'transf. energía')]:
        d = datos.get(clave, pd.DataFrame())
        if not d.empty:
            lineas.append(f"Total {nombre}: {len(d):,}")

    if stats_extra:
        lineas.append("\n" + "=" * 80)
        lineas.append("ESTADÍSTICAS ADICIONALES")
        lineas.append("=" * 80)
        for k, v in stats_extra.items():
            lineas.append(f"  {k}: {v}")

    lineas += ["\n" + "=" * 80, "HALLAZGOS POR PREGUNTA DE INVESTIGACIÓN", "=" * 80]
    for res in resultados:
        lineas.append(f"\n{res['Pregunta_ID']}: {res['Pregunta']}")
        lineas.append(f"   → {res['Hallazgo']}")
        if res['Valor_Clave'] is not None:
            lineas.append(f"   → Valor clave: {res['Valor_Clave']} {res['Unidad']}")

    lineas += [
        "\n" + "=" * 80,
        f"Gráficas en: {os.path.abspath(DIR_GRAFICAS)}/",
        f"Reporte CSV: {os.path.abspath(ARCHIVO_REPORTE_CSV)}",
        "=" * 80,
    ]
    texto = "\n".join(lineas)
    with open(ARCHIVO_REPORTE_TXT, 'w', encoding='utf-8') as f:
        f.write(texto)
    print(f"  ✓ Reporte texto: {ARCHIVO_REPORTE_TXT}")
    print(texto)


# ======================================================================
# SECCIÓN 9: EJECUCIÓN PRINCIPAL
# ======================================================================

def main(directorio=None):
    """
    Pipeline principal del sistema de análisis integrado.

    Orden de ejecución (respetando dependencias):
      1. Carga y normalización de archivos
      2. Limpieza de datos (clean_simulacion_data)
      3. Cálculo de nacimientos/natalidad (calcular_nacimientos_y_natalidad)
      4. Filtrado de simulaciones completas (filter_completed_simulations)
      5. Las 20 preguntas de investigación (usan datos ya procesados)
      6. Análisis estadístico avanzado (usa df_sim procesado + df_relaciones)
         6a. Validación demográfica
         6b. Análisis de redes
         6c. Fragilidad de red
         6d. Ajuste Gompertz
         6e. Esperanza de vida
         6f. Correlaciones
         6g. Tabla de estadísticas
         6h. Normalización
      7. Generación de gráficos (usa todos los resultados anteriores)
      8. Generación de reportes
    """
    print("\n" + "=" * 70)
    print("  ANÁLISIS INTEGRADO — MODELO MASLOW ABM")
    print(f"  Inicio: {TIMESTAMP}")
    print("=" * 70)

    # ------------------------------------------------------------------
    # 1. CARGA DE ARCHIVOS
    # ------------------------------------------------------------------
    if directorio is None:
        directorio = input("\nRuta de los archivos CSV (Enter = directorio actual): ").strip()
        if not directorio:
            directorio = '.'

    datos = cargar_datos(directorio)

    # 20260906: un lote OFAT (una carpeta por corrida, no CSV por tick sueltos
    # en la raiz) solo trae resultados_totales_*.csv en el directorio dado.
    # Sin esta excepcion, el programa se cerraba antes de llegar a PMV (el
    # unico analisis que usa resultados_totales) aunque ese archivo si
    # existiera.
    if datos['simulacion'].empty and datos['muertes'].empty and datos['resultados_totales'].empty:
        print("❌ No se encontraron archivos. Asegúrese de ejecutar desde el directorio de salida.")
        sys.exit(1)
    elif datos['simulacion'].empty and datos['muertes'].empty:
        print("⚠️  Sin CSV por tick en este directorio -- solo se podrá correr el análisis de "
              "Población Mínima Viable (usa resultados_totales_*.csv). El resto de las preguntas "
              "y gráficos requieren datos_simulacion_*.csv por corrida.")

    # ------------------------------------------------------------------
    # 2 & 3. LIMPIEZA Y CÁLCULO DE NACIMIENTOS / NATALIDAD
    # ------------------------------------------------------------------
    print("\n🔧 Limpiando y preparando datos...")
    df_sim = clean_simulacion_data(datos['simulacion'])
    df_sim = calcular_nacimientos_y_natalidad(df_sim)
    datos['simulacion'] = df_sim

    # ------------------------------------------------------------------
    # 4. FILTRADO DE SIMULACIONES COMPLETAS
    # ------------------------------------------------------------------
    df_sim, completed_ids = filter_completed_simulations(df_sim)
    datos['simulacion'] = df_sim
    sim_ids = df_sim['Simulacion_ID'].unique().tolist() if not df_sim.empty else []
    print(f"  → {len(sim_ids)} simulaciones cargadas, {len(completed_ids)} completas (≥1000 ticks)")

    # ------------------------------------------------------------------
    # 5. LAS 20 PREGUNTAS DE INVESTIGACIÓN
    # ------------------------------------------------------------------
    resultados = []
    print("\n" + "=" * 70)
    print("EJECUTANDO 20 ANÁLISIS DE INVESTIGACIÓN")
    print("=" * 70)

    analizar_especializacion_reproduccion(datos, resultados)
    analizar_linajes_fertiles(datos, resultados)
    analizar_impacto_distribucion_recursos(datos, resultados)
    analizar_estabilidad_roles(datos, resultados)
    analizar_donadores_cronicos(datos, resultados)
    analizar_reproduccion_joven_y_longevidad(datos, resultados)
    analizar_linajes_extintos_fundadores(datos, resultados)
    analizar_amigos_longevidad(datos, resultados)
    analizar_dinamica_amistades(datos, resultados)
    analizar_parches_top5_tipo_recurso(datos, resultados)
    analizar_corredor_transito(datos, resultados)
    analizar_agotamiento_no_renovables(datos, resultados)
    analizar_gini_predictor_extincion(datos, resultados)
    analizar_killswitch_extractores(datos, resultados)
    analizar_disociacion_gini_cv(datos, resultados)
    analizar_recursos_concentrados_desigualdad(datos, resultados)
    analizar_densidad_anticonceptivo(datos, resultados)
    analizar_oscilacion_lotka_volterra(datos, resultados)
    analizar_diversidad_roles(datos, resultados)
    analizar_concentracion_visitas_parches(datos, resultados)
    analizar_mortalidad_neonatal_linajes_fertiles(datos, resultados)
    analizar_poblacion_minima_viable(datos, resultados)

    # ------------------------------------------------------------------
    # 6. ANÁLISIS ESTADÍSTICO AVANZADO
    # ------------------------------------------------------------------
    print("\n" + "=" * 70)
    print("ANÁLISIS ESTADÍSTICO AVANZADO")
    print("=" * 70)
    stats_extra = {}

    # 6a. Validación demográfica
    print("\n📊 Validación demográfica...")
    df_validacion = run_validacion_demografica(df_sim)
    if df_validacion is not None and not df_validacion.empty:
        erp_prom = df_validacion['ERP_Promedio_%'].mean()
        print(f"   ERP promedio: {erp_prom:.2f}%")
        stats_extra['ERP_Promedio_%'] = f"{erp_prom:.2f}"
        df_validacion.to_csv(f"validacion_demografica_{TIMESTAMP}.csv", index=False, encoding='utf-8-sig')
        print(f"   → validacion_demografica_{TIMESTAMP}.csv")

    # 6b. Análisis de redes
    print("\n🔗 Análisis de redes...")
    df_rel = datos.get('relaciones', pd.DataFrame())
    network_results = run_network_analysis(df_rel, sim_ids) if not df_rel.empty else {}
    if network_results:
        densidades = [v['density'] for v in network_results.values()]
        stats_extra['Densidad_Red_Promedio'] = f"{np.mean(densidades):.4f}"
        print(f"   Redes analizadas: {len(network_results)} | Densidad prom: {np.mean(densidades):.4f}")

    # 6c. Fragilidad de red
    print("\n🔍 Fragilidad de redes...")
    fragility_results = run_fragility_analysis(df_rel, sim_ids) if not df_rel.empty else {}
    if fragility_results:
        mods = [v['Modularity'] for v in fragility_results.values()
                if not np.isnan(v.get('Modularity', np.nan))]
        if mods:
            stats_extra['Modularidad_Promedio'] = f"{np.mean(mods):.4f}"

    # 6d. Gompertz — 20260804 (tarea 9): mortalidad por edad mu(a), no
    # crecimiento poblacional P(t). Ver run_gompertz_fit().
    print("\n📈 Ajuste Gompertz (mortalidad por edad)...")
    df_muertes_gompertz = datos.get('muertes', pd.DataFrame())
    df_exposicion_gompertz = datos.get('exposicion_edad', pd.DataFrame())
    gompertz_res = run_gompertz_fit(df_muertes_gompertz, df_exposicion_gompertz)
    if gompertz_res:
        p = gompertz_res['params']
        stats_extra['Gompertz_K0'] = f"{p['K0']:.6f}"
        stats_extra['Gompertz_d'] = f"{p['d']:.6f}"
        stats_extra['Gompertz_Ajustado_Exposicion'] = str(gompertz_res['ajustado_por_exposicion'])
        _tipo_tasa = "tasa anual ajustada por exposición" if gompertz_res['ajustado_por_exposicion'] else "conteo normalizado (SIN exposición — corrida previa a la instrumentación)"
        print(f"   Parámetros: K0={p['K0']:.6f}, d={p['d']:.6f}  |  {_tipo_tasa}")

    # 6e. Esperanza de vida
    print("\n💀 Esperanza de vida...")
    df_ev = calcular_esperanza_vida(df_sim)
    if not df_ev.empty:
        ev_media = df_ev['Esperanza_Vida_Promedio'].mean()
        stats_extra['Esperanza_Vida_Media_Anos'] = f"{ev_media:.2f}"
        print(f"   Esperanza de vida media: {ev_media:.2f} años")
        df_ev.to_csv(f"esperanza_vida_{TIMESTAMP}.csv", index=False, encoding='utf-8-sig')
        print(f"   → esperanza_vida_{TIMESTAMP}.csv")

    # 6e-bis. Tasas demográficas acumuladas (natalidad y mortalidad estilo INEGI)
    print("\n📊 Tasas demográficas acumuladas (estilo INEGI)...")
    df_tasas = calcular_tasas_demograficas(df_sim)
    if not df_tasas.empty:
        nat_media = df_tasas['Natalidad_Bruta'].mean()
        mor_media = df_tasas['Mortalidad_Bruta'].mean()
        crec_medio = df_tasas['Crecimiento_Natural'].mean()
        stats_extra['Natalidad_Bruta_Media']     = f"{nat_media:.2f}"
        stats_extra['Mortalidad_Bruta_Media']    = f"{mor_media:.2f}"
        stats_extra['Crecimiento_Natural_Medio'] = f"{crec_medio:.2f}"
        print(f"   Natalidad bruta media:    {nat_media:.2f} nac/1000 hab/año")
        print(f"   Mortalidad bruta media:   {mor_media:.2f} def/1000 hab/año")
        print(f"   Crecimiento natural medio:{crec_medio:+.2f} /1000 hab/año")
        df_tasas.to_csv(f"tasas_demograficas_{TIMESTAMP}.csv", index=False, encoding='utf-8-sig')
        print(f"   → tasas_demograficas_{TIMESTAMP}.csv")

    # 6f. Correlaciones
    print("\n📉 Correlaciones...")
    corr_matrix = run_correlations(df_sim)
    if corr_matrix is not None:
        print(f"   Matriz {corr_matrix.shape[0]}×{corr_matrix.shape[1]} calculada")

    # 6g. Tabla de estadísticas
    print("\n📋 Tabla de estadísticas...")
    df_tabla = construir_tabla_estadisticas(df_sim, completed_ids)
    if not df_tabla.empty:
        # Agregar métricas adicionales calculadas
        nacimientos_por_sim = df_sim.groupby('Simulacion_ID')['Nacimientos_30ticks'].sum() \
            if 'Nacimientos_30ticks' in df_sim.columns else pd.Series(dtype=float)
        muertes_por_sim = df_sim.groupby('Simulacion_ID')['Muertos_30ticks'].sum() \
            if 'Muertos_30ticks' in df_sim.columns else pd.Series(dtype=float)
        natalidad_por_sim = df_sim.groupby('Simulacion_ID')['Natalidad_365ticks'].mean() \
            if 'Natalidad_365ticks' in df_sim.columns else pd.Series(dtype=float)
        trucks_por_sim = df_sim.groupby('Simulacion_ID')['Total_Trucks'].mean() \
            if 'Total_Trucks' in df_sim.columns else pd.Series(dtype=float)
        wrench_por_sim = df_sim.groupby('Simulacion_ID')['Total_wrench'].mean() \
            if 'Total_wrench' in df_sim.columns else pd.Series(dtype=float)

        df_tabla = df_tabla.set_index('Simulacion_ID')
        if not nacimientos_por_sim.empty:
            df_tabla['Nacimientos_Totales'] = nacimientos_por_sim
        if not muertes_por_sim.empty:
            df_tabla['Muertes_Totales'] = muertes_por_sim
        if not natalidad_por_sim.empty:
            df_tabla['Natalidad_Anual_Promedio'] = natalidad_por_sim
        if not trucks_por_sim.empty:
            df_tabla['Total_Trucks_Promedio'] = trucks_por_sim
        if not wrench_por_sim.empty:
            df_tabla['Total_wrench_Promedio'] = wrench_por_sim
        if not df_ev.empty:
            ev_idx = df_ev.set_index('Simulacion_ID')['Esperanza_Vida_Promedio']
            df_tabla['Esperanza_Vida_Calculada'] = ev_idx
        if not df_tasas.empty:
            tas_idx = df_tasas.set_index('Simulacion_ID')
            df_tabla['Natalidad_Bruta']     = tas_idx['Natalidad_Bruta']
            df_tabla['Mortalidad_Bruta']    = tas_idx['Mortalidad_Bruta']
            df_tabla['Crecimiento_Natural'] = tas_idx['Crecimiento_Natural']
        if df_validacion is not None and not df_validacion.empty:
            val_idx = df_validacion.set_index('Simulacion_ID')['ERP_Promedio_%']
            df_tabla['ERP_Demografico_%'] = val_idx
        df_tabla = df_tabla.reset_index()

        ts = f"estadisticas_completas_{TIMESTAMP}.csv"
        df_tabla.to_csv(ts, index=False, encoding='utf-8-sig')
        print(f"   → {ts} ({len(df_tabla)} simulaciones, {len(df_tabla.columns)} columnas)")

    # 6h. Normalización
    print("\n📐 Tabla normalizada...")
    df_norm = aplicar_normalizacion(df_tabla) if not df_tabla.empty else pd.DataFrame()
    if not df_norm.empty:
        tn = f"tabla_normalizada_{TIMESTAMP}.csv"
        df_norm.to_csv(tn, index=False, encoding='utf-8-sig')
        print(f"   → {tn}")

    # ------------------------------------------------------------------
    # 7. GRÁFICOS
    # ------------------------------------------------------------------
    print("\n" + "=" * 70)
    print("GENERANDO GRÁFICOS")
    print("=" * 70)

    if not df_sim.empty:
        grafico_evolucion_poblacion(df_sim)
        grafico_grupos_etarios(df_sim)
        grafico_necesidades_maslow(df_sim)
        grafico_esperanza_vida_consolidado(df_sim)

    if gompertz_res:
        grafico_gompertz(gompertz_res)

    if corr_matrix is not None:
        grafico_correlaciones(corr_matrix)

    if not df_rel.empty:
        grafico_red_relaciones(df_rel)
        print("\n🕸️  Redes familiares y de amistad por simulación...")
        grafico_red_familiar_por_sim(df_rel)

    # ------------------------------------------------------------------
    # 8. REPORTES
    # ------------------------------------------------------------------
    print("\n" + "=" * 70)
    print("GENERANDO REPORTES")
    print("=" * 70)

    generar_reporte_csv(resultados)
    generar_reporte_texto(resultados, datos, stats_extra)

    # Resumen final
    n_graficas = len(os.listdir(DIR_GRAFICAS))
    print(f"\n{'=' * 70}")
    print("✅ ANÁLISIS COMPLETADO")
    print(f"   • {len(resultados)} hallazgos de investigación")
    print(f"   • {n_graficas} gráficas en /{DIR_GRAFICAS}/")
    print(f"   • Reporte CSV: {ARCHIVO_REPORTE_CSV}")
    print(f"   • Reporte TXT: {ARCHIVO_REPORTE_TXT}")
    print(f"{'=' * 70}")


# ======================================================================
# PUNTO DE ENTRADA
# ======================================================================
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description='Maslow Analytics Integrado — Análisis completo de simulaciones ABM Maslow')
    parser.add_argument('--path', type=str, default=None,
                        help='Ruta a la carpeta con archivos CSV de simulación')
    parser.add_argument('--debug', action='store_true', help='Activar salida de depuración')
    args = parser.parse_args()

    if args.debug:
        print("🔧 Modo debug activado")

    # ------------------------------------------------------------------
    # 20260715: MODO DE ANÁLISIS — selección inicial entre análisis
    # individual (Modo 1) y combinación de escenarios previo al análisis
    # (Modo 2, merge interactivo).
    # ------------------------------------------------------------------
    def _ejecutar_merge_interactivo():
        """
        Solicita al usuario las rutas de las carpetas de escenarios a combinar,
        prefija los Simulacion_ID para garantizar unicidad, y escribe los
        ACUMULADO combinados en una carpeta temporal.

        Retorna la ruta de la carpeta combinada lista para análisis.
        """
        import glob as _glob
        import shutil as _shutil
        import tempfile as _tempfile

        print("\n" + "=" * 70)
        print("  MODO 2 — COMBINACIÓN DE ESCENARIOS (MERGE)")
        print("=" * 70)
        print("""
  DESCRIPCIÓN:
  Combina los archivos CSV de múltiples carpetas de escenarios en una
  sola carpeta temporal, prefijando los identificadores de simulación
  para garantizar su unicidad. La carpeta resultante se analiza con
  el pipeline habitual de 20 preguntas de investigación.

  CUÁNDO USARLO:
  - Comparar E1 vs E2 (efecto KillSwitch → P13)
  - Comparar E1 vs E3 (recursos concentrados → P15, P19)
  - Factorial E1/E3/E4/E5 (distribución espacial → P3)
  - Todos los escenarios juntos (diversidad de roles → P18, P23)

  INSTRUCCIONES:
  Ingrese la ruta de cada carpeta de escenario y una etiqueta corta.
  Escriba 'listo' cuando haya ingresado todos los escenarios.
  Las rutas pueden ser absolutas o relativas al directorio actual.
""")

        carpetas = {}
        print("  Ingrese escenarios a combinar (formato: etiqueta | ruta):")
        print("  Ejemplo:  E1_5 | C:\\datos\\20260710 E1 5 años")
        print("  (escriba 'listo' para terminar)\n")

        while True:
            entrada = input("  > ").strip()
            if entrada.lower() in ("listo", "done", ""):
                break
            if "|" not in entrada:
                print("  ⚠️  Formato incorrecto. Use:  etiqueta | ruta")
                continue
            partes = entrada.split("|", 1)
            etiqueta = partes[0].strip().replace(" ", "_")
            ruta = partes[1].strip().strip('"').strip("'")
            if not os.path.isdir(ruta):
                print(f"  ⚠️  Carpeta no encontrada: {ruta} — omitida")
                continue
            carpetas[etiqueta] = ruta
            print(f"  ✓  {etiqueta} → {ruta}")

        if not carpetas:
            print("  ❌ Sin carpetas válidas. Usando directorio actual.")
            return None

        # Crear carpeta temporal de merge
        destino = _tempfile.mkdtemp(prefix="maslow_merge_")
        print(f"\n  Creando merge en: {destino}")

        TIPOS = ["datos_simulacion", "muertes", "cambios_energia",
                 "parches_transito", "tabla_tiempo_real", "parametros_simulacion"]

        for tipo in TIPOS:
            dfs = []
            for etiqueta, ruta in carpetas.items():
                patron = os.path.join(ruta, f"{tipo}_ACUMULADO_*.csv")
                archivos = _glob.glob(patron)
                if not archivos:
                    continue
                try:
                    df = pd.read_csv(archivos[0], encoding="utf-8",
                                     low_memory=False)
                    if "Simulacion_ID" in df.columns:
                        df["Simulacion_ID"] = (etiqueta + "_" +
                                               df["Simulacion_ID"].astype(str))
                    dfs.append(df)
                    print(f"  ✓  {tipo}: {len(df)} filas de {etiqueta}")
                except Exception as exc:
                    print(f"  ⚠️  Error leyendo {archivos[0]}: {exc}")

            if dfs:
                combinado = pd.concat(dfs, ignore_index=True)
                out = os.path.join(destino, f"{tipo}_ACUMULADO_MERGE.csv")
                combinado.to_csv(out, index=False, encoding="utf-8")

        # Copiar relaciones individuales prefijadas
        for etiqueta, ruta in carpetas.items():
            for rel in _glob.glob(os.path.join(ruta, "relaciones_S*.csv")):
                try:
                    df_r = pd.read_csv(rel, encoding="utf-8",
                                       low_memory=False)
                    if "Simulacion_ID" in df_r.columns:
                        df_r["Simulacion_ID"] = (etiqueta + "_" +
                                                 df_r["Simulacion_ID"].astype(str))
                    nombre = f"{etiqueta}_{os.path.basename(rel)}"
                    df_r.to_csv(os.path.join(destino, nombre),
                                index=False, encoding="utf-8")
                except Exception as exc:
                    print(f"  ⚠️  {os.path.basename(rel)}: {exc}")

        # INFO
        with open(os.path.join(destino, "INFO_MERGE.txt"),
                  "w", encoding="utf-8") as f:
            f.write("Merge generado por maslow_analytics_integrado.py\n")
            for k, v in carpetas.items():
                f.write(f"  {k}: {v}\n")

        print(f"\n  ✅ Merge listo ({len(carpetas)} escenarios)")
        return destino

    # Selección de modo
    directorio_forzado = args.path
    if directorio_forzado is None:
        print("\n" + "=" * 70)
        print("  MASLOW ABM — SISTEMA DE ANÁLISIS INTEGRADO")
        print("=" * 70)
        print("\n  ¿Cómo desea analizar los datos?")
        print("  1. Analizar una sola carpeta de escenario (modo individual)")
        print("  2. Combinar carpetas de escenarios y analizar (modo merge)")
        print()
        modo = input("  Seleccione modo [1/2, Enter = 1]: ").strip()
        if modo == "2":
            directorio_forzado = _ejecutar_merge_interactivo()

    try:
        main(directorio=directorio_forzado)
    except KeyboardInterrupt:
        print("\n\n⏹️  Interrumpido por el usuario.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        if args.debug:
            import traceback
            traceback.print_exc()
