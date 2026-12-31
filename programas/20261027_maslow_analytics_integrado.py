# 20261027 (petición del usuario) — Renombrado de 20260721 a 20261027 para que la fecha del
#   archivo concuerde con su última modificación. Cambios acumulados desde el 20260721 que
#   motivan el nuevo nombre:
#   - Modo 3 (--ofat --raiz <carpeta>): verificación de integridad contra el plan, consolidación
#     (ofat_consolidar), prueba de reproducibilidad (ofat_reproducibilidad), diagnóstico ligero
#     por bloque y preguntas P21-P30 (ofat_comparar_vs_base). Sustituye a OFAT_posproceso.py y a
#     los scripts sueltos ofat_comparaciones.py / efecto_hacinamiento_E11_vs_E1.py (borrados):
#     "todo proceso de análisis debe estar en el analytics".
#   - P21-P30: una pregunta de investigación por cada escenario OFAT (E2-E11) contra la línea
#     base E1, en nueve variables (población, muertes, nacimientos, Gini, autorrealizados,
#     desigualdad relacional, seguridad, social, esperanza de vida), con Mann-Whitney + Holm.
#   - ofat_consolidar() reescrito para leer esas variables directo de resultado.json (ya las
#     trae calculadas) en vez de reabrir CSVs; solo esperanza de vida y el tick de colapso de
#     seguridad siguen necesitando un CSV.
#   Probado de extremo a extremo contra las 1,547 corridas reales del lote
#   06_OFAT_definitivo_con_penalizacion_hacinamiento (0 fallas, 270 comparaciones P21-P30).
#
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
import shutil
import sys
import glob
import re
import math
import warnings
import hashlib
import json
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


def _leer_parametros_tolerante(ruta):
    """
    20261014: `parametros_simulacion_S*.csv` trae descripciones con comas sin comillas; pandas falla con
    'Error tokenizing data'. Se parte cada línea en a lo más (n_columnas − 1) comas.
    """
    with open(ruta, encoding='utf-8-sig', errors='replace') as f:
        lineas = [ln.rstrip('\r\n') for ln in f if ln.strip() and not ln.lstrip().startswith('#')]
    if len(lineas) < 2:
        return pd.DataFrame()
    cols = lineas[0].split(',')
    filas = [ln.split(',', len(cols) - 1) for ln in lineas[1:]]
    filas = [r + [''] * (len(cols) - len(r)) for r in filas]
    return pd.DataFrame(filas, columns=cols)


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
        # 20261021: un lote OFAT trae una subcarpeta por corrida (no los CSV sueltos
        # en la raiz) -- sin esto, cargar_datos() fallaba con "No se encontraron
        # archivos" en cualquier carpeta que no fuera la de una sola corrida.
        # Mismo criterio de busqueda recursiva que ya usaba _encontrar_corridas()
        # para el diagnostico ligero.
        archivos = sorted(glob.glob(os.path.join(directorio, '**', f"{prefijo}_S*.csv"),
                                     recursive=True))
    if not archivos:
        return pd.DataFrame(), 0, 0

    frames = []
    sim_ids_vistos = set()

    for ruta in archivos:
        try:
            df = _leer_parametros_tolerante(ruta) if prefijo == 'parametros_simulacion' else _leer_csv_robusto(ruta)
            if df.empty:
                continue

            nombre = os.path.basename(ruta)
            # Extraer sim_id y etiqueta del nombre:
            # formato: {prefijo}_S{sim_id}_{timestamp o etiqueta de corrida}.csv  (20261014: acepta etiquetas)
            m = re.search(r'_S(\d+)_(.+)\.csv$', nombre)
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
        # 20261014: tipo de cada parche (renovable / no renovable), para P9 con recursos dispersos
        ('parches_tipo', 'parches_tipo', 'parches_tipo',                          False),
        # 20261123: vivos al final con su edad (P6 y P20 corregidas)
        ('censo', 'censo_final', 'censo_final',                                   False),
        # 20261118: agentes_foto ya no se carga aquí. P39 (homofilia_corrida) lo lee por corrida
        # directamente de cada carpeta, junto con trayectos y regalos_menores, que serían
        # demasiado grandes para concatenar en memoria sobre todo el lote.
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
    20261123: corregida (antes usaba el tick del primer hijo y solo a los muertos). Ver pc_p6_filas y pc_p6_cox.
    """
    print("─" * 50)
    print("P6: Reproducción joven y longevidad")
    preg = '¿Reproducción joven acorta la vida?'
    rel, mue, cen = datos['relaciones'], datos['muertes'], datos.get('censo', pd.DataFrame())
    if (not verificar_columnas(rel, ['source', 'target', 'tipo', 'Tick', 'Simulacion_ID'], 'relaciones')
            or not verificar_columnas(mue, ['Agente_ID', 'Tick', 'Edad_Dias', 'Simulacion_ID'], 'muertes')
            or not verificar_columnas(cen, ['Agente_ID', 'Tick_final', 'Edad_Dias', 'Simulacion_ID'], 'censo_final')):
        agregar_resultado(resultados, 'P6', preg, 'Datos insuficientes')
        return
    padres = rel[rel['tipo'] == 'padre']
    partes = []
    for sid, g in padres.groupby('Simulacion_ID'):
        ed = pc_edades(mue[mue['Simulacion_ID'] == sid], cen[cen['Simulacion_ID'] == sid])
        partes.append(pc_p6_filas(g, ed).assign(corrida=str(sid)))
    filas = pd.concat(partes, ignore_index=True) if partes else pd.DataFrame(columns=['entrada', 'salida', 'murio', 'corrida'])
    r = pc_p6_cox(filas) if len(filas) else {'razon_riesgo_5a': np.nan, 'n_muertes': 0}
    if not np.isfinite(r['razon_riesgo_5a']):
        agregar_resultado(resultados, 'P6', preg, f"Muestra insuficiente ({r['n_muertes']} muertes de progenitores)", None)
        return
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist([filas.loc[filas['murio'] == 1, 'entrada'], filas.loc[filas['murio'] == 0, 'entrada']], bins=25,
            stacked=True, label=['murió durante la corrida', 'vivo al final'])
    ax.set_xlabel('Edad al primer hijo (años)')
    ax.set_ylabel('Progenitores')
    ax.set_title(f"Razón de riesgo por 5 años más tarde = {r['razon_riesgo_5a']:.3f} "
                 f"[{r['ic_inf']:.3f}, {r['ic_sup']:.3f}]")
    ax.legend()
    _caption(fig, pregunta='¿La reproduccion joven acorta la longevidad del progenitor?',
             desc='Modelo de Cox con entrada tardia en el primer hijo, estratos por corrida. Menor que 1: tener el primer '
                  'hijo mas tarde se asocia con menos riesgo de morir a cada edad.')
    guardar_grafica(fig, 'P6_reproduccion_joven_longevidad.png')
    agregar_resultado(resultados, 'P6', preg,
                      f"Razón de riesgo por 5 años más tarde={r['razon_riesgo_5a']:.3f} "
                      f"[{r['ic_inf']:.3f}, {r['ic_sup']:.3f}], p={r['p']:.4f}, "
                      f"{r['n_progenitores']} progenitores, {r['n_muertes']} muertes", r['razon_riesgo_5a'], 'razón de riesgo')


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
    # 20261014: con recursos dispersos no se puede inferir el tipo por la posición ('Desconocido' al 100%). Si la corrida trae
    # `parches_tipo_S*.csv` (Parche_X, Parche_Y, Tipo) se usa ese registro; si no, el comportamiento anterior.
    _pt = datos.get('parches_tipo', pd.DataFrame())
    if _pt is not None and not _pt.empty:
        _c = {str(c).lower(): c for c in _pt.columns}
        if all(k in _c for k in ('simulacion_id', 'parche_x', 'parche_y', 'tipo')):
            _pt = _pt.rename(columns={_c['simulacion_id']: 'Simulacion_ID', _c['parche_x']: 'Parche_X',
                                      _c['parche_y']: 'Parche_Y', _c['tipo']: 'Tipo_Registrado'})
            _pt['Simulacion_ID'] = _pt['Simulacion_ID'].astype(str)
            df['Simulacion_ID'] = df['Simulacion_ID'].astype(str)
            df = df.merge(_pt[['Simulacion_ID', 'Parche_X', 'Parche_Y', 'Tipo_Registrado']].drop_duplicates(),
                          on=['Simulacion_ID', 'Parche_X', 'Parche_Y'], how='left')
    if 'Tipo_Registrado' in df.columns:
        df['Tipo_Recurso'] = df['Tipo_Registrado'].fillna('Sin_recurso')
    else:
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

    # 20261123: se correlacionan los CAMBIOS (sin tendencia) y se reporta si la población cayó. Ver pc_p11.
    det = []
    for sim_id, grupo in df.groupby('Simulacion_ID'):
        g_ = grupo.sort_values('Tick')
        x_ = pc_p11(g_['No_Renovables_restantes'], g_['Poblacion_Total'], _pc_semilla(sim_id))
        if x_:
            det.append(x_)
    if not det:
        agregar_resultado(resultados, 'P11', '¿No-renovables → caída poblacional?', 'Sin datos', None)
        return
    df_c = pd.DataFrame(det)
    r_med = df_c['r_cambios'].median()
    pct_sig = (df_c['p'] < 0.05).mean() * 100
    crecen = (df_c['cambio_poblacion'] > 0).mean() * 100
    print(f"   r mediano de los cambios={r_med:.3f} | {pct_sig:.1f}% sims con p<0.05 | {crecen:.1f}% crecen")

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
    ax1.set_title(f'Correlación mediana de los cambios r={r_med:.3f}')
    _caption(fig, pregunta='¿El agotamiento de no-renovables se correlaciona con caidas poblacionales?', desc='Serie temporal de no-renovables (rojo) y poblacion (azul). Correlacion de Pearson por simulacion.')
    guardar_grafica(fig, 'P11_no_renovables_poblacion.png')
    agregar_resultado(resultados, 'P11', '¿No-renovables → caída poblacional?',
                      f'r mediano de los cambios={r_med:.3f}. {pct_sig:.1f}% con p<0.05. La población crece en {crecen:.1f}% '
                      f'de las corridas (mayor caída, mediana: {df_c["mayor_caida_pct"].median():.1f}%)', r_med, 'Pearson r')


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
    if len(ks_t) == 0 or len(ks_f) == 0:
        # 20261014: sin los dos grupos no hay comparación (antes daba 'COLAPSO MÁS RÁPIDO (0 vs 3650)' con un grupo vacío)
        presente = 'KillSwitch=True' if len(ks_t) else 'KillSwitch=False'
        agregar_resultado(resultados, 'P13', '¿KillSwitch genera extractores o colapso?',
                          f'Sin comparación: todas las corridas tienen {presente}', None)
        return
    dur_t = ks_t['Tick_Med'].values[0]
    dur_f = ks_f['Tick_Med'].values[0]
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
    if len(conc) == 0 or len(disp) == 0:
        # 20261014: con un grupo vacío el Gini del grupo ausente salía 0 y concluía 'mayor desigualdad con dispersos'
        presente = 'recursos concentrados' if len(conc) else 'recursos dispersos'
        agregar_resultado(resultados, 'P15', '¿Recursos conc. → mayor desigualdad?',
                          f'Sin comparación: todas las corridas tienen {presente}', None)
        return
    mayor = "concentrados" if g_c > g_d else "dispersos"
    agregar_resultado(resultados, 'P15', '¿Recursos conc. → mayor desigualdad?',
                      f'Mayor desigualdad con {mayor}. Gini: conc={g_c:.4f}, disp={g_d:.4f}',
                      g_c - g_d, 'diff Gini')


def analizar_densidad_anticonceptivo(datos, resultados):
    """
    P16: ¿La densidad actúa como anticonceptivo?
    Fuente: datos_simulacion_ACUMULADO
    Columnas: Densidad_Promedio, Nacimientos_30ticks, Seguridad_avg, Social_avg, Simulacion_ID

    20261021: Penalizacion_Security_Prom/Penalizacion_Social_Prom son un reporte historico
    (exceso_densidad * density_penalty_*_max) que, desde el fix de hacinamiento del 15 oct 2026
    (DENSIDAD_PENALIZA_SATISFACTORES), quedó desconectado del castigo que de verdad se resta a los
    satisfactores (ver _aplicar_efectos_densidad en el simulador). Se usan aquí Seguridad_avg y
    Social_avg -- los satisfactores reales -- en vez de ese proxy.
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

    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    fig.suptitle('P16: Densidad, Nacimientos y Satisfactores', fontsize=13, fontweight='bold')
    axes[0].scatter(df_l['Densidad_Promedio'], df_l['Nacimientos_30ticks'], alpha=0.2, s=5)
    axes[0].set_xlabel('Densidad promedio')
    axes[0].set_ylabel('Nacimientos 30 ticks')
    axes[0].set_title(f'r={r:.3f}')

    r_seg = r_soc = None
    if 'Seguridad_avg' in df.columns:
        df_s = df[['Densidad_Promedio', 'Seguridad_avg']].dropna()
        df_s = df_s[df_s['Densidad_Promedio'] > 0]
        if len(df_s) > 5:
            r_seg, _ = spearmanr(df_s['Densidad_Promedio'], df_s['Seguridad_avg'])
            axes[1].scatter(df_s['Densidad_Promedio'], df_s['Seguridad_avg'], alpha=0.2, s=5, color='orange')
            axes[1].set_xlabel('Densidad promedio')
            axes[1].set_ylabel('Seguridad (satisfactor real)')
            axes[1].set_title(f'Densidad vs Seguridad: r={r_seg:.3f}')
    if 'Social_avg' in df.columns:
        df_so = df[['Densidad_Promedio', 'Social_avg']].dropna()
        df_so = df_so[df_so['Densidad_Promedio'] > 0]
        if len(df_so) > 5:
            r_soc, _ = spearmanr(df_so['Densidad_Promedio'], df_so['Social_avg'])
            axes[2].scatter(df_so['Densidad_Promedio'], df_so['Social_avg'], alpha=0.2, s=5, color='green')
            axes[2].set_xlabel('Densidad promedio')
            axes[2].set_ylabel('Social (satisfactor real)')
            axes[2].set_title(f'Densidad vs Social: r={r_soc:.3f}')

    _caption(fig, pregunta='¿La densidad poblacional frena la reproduccion y castiga los satisfactores reales?',
             desc='Scatter densidad vs nacimientos, seguridad y social (satisfactores reales, no el proxy historico de reporte). Correlacion de Spearman por simulacion.')
    guardar_grafica(fig, 'P16_densidad_anticonceptivo.png')
    efecto = "SUPRIME" if r < -0.2 else ("INCREMENTA" if r > 0.2 else "NO AFECTA")
    detalle = f'Densidad {efecto} nacimientos (r={r:.3f})'
    if r_seg is not None:
        detalle += f'; densidad-seguridad r={r_seg:.3f}'
    if r_soc is not None:
        detalle += f'; densidad-social r={r_soc:.3f}'
    agregar_resultado(resultados, 'P16', '¿Densidad frena reproducción?', detalle, r, 'Spearman r')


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
    sim_val = sim_val[sim_val >= PC_MIN_REGISTROS].index.tolist()
    if not sim_val:
        agregar_resultado(resultados, 'P17', '¿Existe oscilación cíclica?',
                          f'Ninguna sim ≥ {PC_MIN_REGISTROS} registros', None)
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
    # 20261123: periodograma contra azar con memoria (pc_p17), no autocorrelación > 0.2
    p_pob, p_ren = [], []
    for sim_id in sim_val:
        gr = df[df['Simulacion_ID'] == sim_id].sort_values('Tick')
        rng_ = _pc_semilla(sim_id)
        for col_, lst_ in (('Poblacion_Total', p_pob), ('Renovables_restantes', p_ren)):
            x_ = pc_p17(gr[col_], rng_)
            if x_:
                lst_.append(x_['p'])
    def _pct(v):
        return float(np.mean(np.array(v) < 0.05) * 100) if v else float('nan')
    ciclo_pob, ciclo_ren = (f'{_pct(v):.1f}% de {len(v)} corridas con p<0.05 (azar: 5%)' for v in (p_pob, p_ren))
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
        axes[1, 0].set_title('Autocorrelación, población')
    if len(ren_mean) > 0:
        axes[1, 1].plot(range(1, len(ren_mean) + 1), ren_mean, color='#4CAF50')
        axes[1, 1].axhline(0.2, color='red', linestyle='--')
        axes[1, 1].axhline(-0.2, color='red', linestyle='--')
        axes[1, 1].set_title('Autocorrelación, renovables')
    _caption(fig, pregunta='¿Existe oscilacion ciclica tipo Lotka-Volterra?', desc='Serie temporal de poblacion y renovables. Se detecta ciclicidad por autocorrelacion.')
    guardar_grafica(fig, 'P17_oscilacion_lotka_volterra.png')
    agregar_resultado(resultados, 'P17', '¿Existe oscilación cíclica?',
                      f'Ciclos pob: {ciclo_pob}. Ciclos renov: {ciclo_ren}',
                      round(_pct(p_pob), 1), '% corridas')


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
    20261123: corregida (antes: muerte antes de 12 años, inalcanzable en 10 años de corrida). Ver pc_p20.
    """
    print("─" * 50)
    print("P20: Mortalidad neonatal en linajes fértiles")
    preg = '¿Linajes fértiles → menor mortalidad neonatal?'
    rel, mue, cen = datos['relaciones'], datos['muertes'], datos.get('censo', pd.DataFrame())
    if (not verificar_columnas(rel, ['source', 'target', 'tipo', 'Tick', 'Simulacion_ID'], 'relaciones')
            or not verificar_columnas(mue, ['Agente_ID', 'Tick', 'Edad_Dias', 'Simulacion_ID'], 'muertes')
            or not verificar_columnas(cen, ['Agente_ID', 'Tick_final', 'Edad_Dias', 'Simulacion_ID'], 'censo_final')):
        agregar_resultado(resultados, 'P20', preg, 'Datos insuficientes')
        return
    padres = rel[rel['tipo'] == 'padre']
    rs, lin = [], []
    for sid, g in padres.groupby('Simulacion_ID'):
        c = cen[cen['Simulacion_ID'] == sid]
        ed = pc_edades(mue[mue['Simulacion_ID'] == sid], c)
        fin = pd.to_numeric(c['Tick_final'], errors='coerce').max() if len(c) else ed['Tick'].max()
        x, r = pc_p20(g, ed, fin, 1)
        rs.append(r)
        lin.append(x)
    lin = pd.concat(lin, ignore_index=True) if lin else pd.DataFrame()
    rs = pd.Series(rs, dtype=float).dropna()
    if lin.empty or rs.empty:
        agregar_resultado(resultados, 'P20', preg, 'Correlación indefinida (sin variación en la mortalidad del primer año)', None)
        return
    tasa = lin['muertos'].sum() / lin['nacidos'].sum()
    p = _pc_wilcoxon(rs)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(lin['nacidos'], lin['tasa'], alpha=0.3, s=15)
    ax.set_xlabel('Nacidos del linaje con un año de observación')
    ax.set_ylabel('Mortalidad en el primer año')
    ax.set_title(f'r mediana por corrida={rs.median():.3f}')
    _caption(fig, pregunta='¿Los linajes mas fertiles tienen menor mortalidad neonatal?',
             desc='Un punto por linaje. Solo nacidos en la corrida con un ano completo de observacion.')
    guardar_grafica(fig, 'P20_mortalidad_neonatal_linajes.png')
    agregar_resultado(resultados, 'P20', preg,
                      f'r mediana por corrida={rs.median():.3f} (p Wilcoxon={p:.4f}, {len(rs)} corridas). '
                      f'Mortalidad en el primer año={tasa:.3f}', float(rs.median()), 'Spearman r')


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
    COL_0_14 = next((c for c in ['Poblacion_0_14', 'Tortugas_0_14', 'tortugas_0-14', 'Tortugas_0-14']
                     if c in df_sim.columns), None)
    COL_15_64 = next((c for c in ['Poblacion_15_64', 'Tortugas_15_64', 'tortugas_15-64', 'Tortugas_15-64']
                      if c in df_sim.columns), None)
    COL_65 = next((c for c in ['Poblacion_65_mas', 'Tortugas_65_mas', 'tortugas_65+', 'Tortugas_65+']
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


def _aristas_vigentes(df_s):
    """
    20261014: red vigente al final de una simulación a partir del registro de eventos `relaciones`:
    los vínculos 'padre'/'hermano' son fijos; 'amigo' agrega la arista y 'examigo_*' la quita. Antes se usaban solo los
    eventos del último tick (unos pocos vínculos que forman una clique: densidad 1.0) y el dibujo pintaba todo el historial.
    Devuelve {(origen, destino): tipo}. Incluye a agentes ya fallecidos (el registro no trae sus muertes).
    """
    col_t = 'Tick' if 'Tick' in df_s.columns else ('tick' if 'tick' in df_s.columns else None)
    c_o = 'Origen' if 'Origen' in df_s.columns else 'source'
    c_d = 'Destino' if 'Destino' in df_s.columns else 'target'
    d = df_s.sort_values(col_t) if col_t else df_s
    tipos = d['tipo'].fillna('amigo').astype(str).str.lower().str.strip() if 'tipo' in d.columns else pd.Series('amigo', index=d.index)
    aristas = {}
    for u, v, tp in zip(d[c_o].astype(str), d[c_d].astype(str), tipos):
        clave = (u, v) if u <= v else (v, u)
        if tp.startswith('examigo'):
            if aristas.get(clave) == 'amigo':
                del aristas[clave]
        elif tp == 'amigo':
            aristas.setdefault(clave, 'amigo')
        else:
            aristas[clave] = tp
    return aristas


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
        if df_s.empty:
            continue
        try:
            G = nx.Graph()
            G.add_edges_from(_aristas_vigentes(df_s).keys())  # 20261014: red vigente, no los eventos del último tick
            if G.number_of_nodes() == 0:
                continue
            dc = nx.degree_centrality(G)
            # 20261101 (rescate, petición del usuario): la centralidad por agente ya se calculaba
            # (serie `dc`) pero se descartaba — solo se guardaba el promedio de densidad y
            # modularidad del lote. Se agrega el Gini de esa serie (misma fórmula que la
            # desigualdad de visitas, c. línea 1558) como medida de qué tan concentrada está la
            # red en pocos agentes "hub", sin necesitar una nueva corrida: los datos ya existen
            # en relaciones_ACUMULADO.
            valores = np.sort(np.array(list(dc.values()), dtype=float))
            n_dc = len(valores)
            total_dc = valores.sum()
            gini_centralidad = ((n_dc + 1 - 2 * np.sum(np.cumsum(valores)) / total_dc) / n_dc
                                 if total_dc > 0 and n_dc > 0 else 0.0)
            network_results[sim_id] = {
                'nodes': G.number_of_nodes(),
                'edges': G.number_of_edges(),
                'density': nx.density(G),
                'avg_clustering': nx.average_clustering(G),
                'gini_centralidad': gini_centralidad,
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
        if df_s.empty:
            continue
        try:
            G = nx.Graph()
            G.add_edges_from(_aristas_vigentes(df_s).keys())  # 20261014: red vigente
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


# ======================================================================
# P39 — HOMOFILIA POR PATRÓN DE COMPORTAMIENTO (20261118, rediseño acordado con el usuario)
# ======================================================================
# 20261123 (petición del usuario): P6, P11, P17 y P20 CORREGIDAS. Las versiones anteriores medían otra cosa:
#   P6  usaba el TICK del primer hijo (no la edad del progenitor), contaba los vínculos del tick 0 y solo a quienes
#       murieron; además quien tiene un hijo tarde tuvo que sobrevivir hasta entonces (sesgo de tiempo inmortal).
#   P11 correlacionaba dos series con tendencia (la población crece y el recurso baja), no caídas.
#   P17 llamaba ciclo a cualquier autocorrelación > 0.2, que cumple toda serie con tendencia.
#   P20 llamaba neonatal a morir antes de los 12 años, edad que nadie nacido en 10 años puede alcanzar, y sumaba
#       nacidos con distinto tiempo de observación.
# Los núcleos pc_* reciben los datos de UNA corrida; los usan el modo --corregidas (lote) y las 4 funciones analizar_*.
# ======================================================================
PC_EDAD_MIN_PADRE = 12.0     # años; edad mínima reproductiva del modelo
PC_N_SUSTITUTOS = 999        # series de azar por corrida (P11 y P17)
PC_CICLOS_MIN = 3            # un periodo cuenta solo si caben al menos 3 ciclos en la ventana
PC_MIN_REGISTROS = 60


def pc_edades(muertes, censo):
    """{Agente_ID: (tick de nacimiento, tick final observado, murió)} con los muertos y los vivos del censo final.
    El tick de nacimiento de un fundador es negativo (nació antes de empezar)."""
    m = muertes[['Agente_ID', 'Tick', 'Edad_Dias']].apply(pd.to_numeric, errors='coerce').dropna()
    v = censo[['Agente_ID', 'Tick_final', 'Edad_Dias']].apply(pd.to_numeric, errors='coerce').dropna()
    v.columns = ['Agente_ID', 'Tick', 'Edad_Dias']
    m['murio'], v['murio'] = 1, 0
    d = pd.concat([m, v]).drop_duplicates('Agente_ID', keep='first').astype({'Agente_ID': int})
    d['nac'] = d['Tick'] - d['Edad_Dias']
    return d.set_index('Agente_ID')[['nac', 'Tick', 'murio']]


def pc_p6_filas(padres, edades):
    """Una fila por progenitor con su primer hijo DURANTE la corrida y sin hijos en el tick 0 (de esos se ignora la
    edad del primero): edad al primer hijo, edad final y si murió. La observación empieza en el primer hijo."""
    p = padres[['source', 'Tick']].apply(pd.to_numeric, errors='coerce').dropna()
    con_previos = set(p.loc[p['Tick'] <= 0, 'source'].astype(int))
    pr = p[p['Tick'] > 0].groupby('source')['Tick'].min()
    pr.index = pr.index.astype(int)
    pr = pr[~pr.index.isin(con_previos)]
    d = edades.join(pr.rename('t1'), how='inner')
    d['entrada'] = (d['t1'] - d['nac']) / 365.0
    d['salida'] = (d['Tick'] - d['nac']) / 365.0
    menores = int((d['entrada'] < PC_EDAD_MIN_PADRE - 0.01).sum())
    d = d[(d['entrada'] >= PC_EDAD_MIN_PADRE - 0.01) & (d['salida'] >= d['entrada'])]
    d.attrs['menores'] = menores
    return d[['entrada', 'salida', 'murio']].reset_index(drop=True)


def pc_p6_cox(filas):
    """Modelo de Cox con la edad como reloj y entrada tardía en el primer hijo: compara agentes de la MISMA edad
    alcanzada. Covariable: edad al primer hijo (por cada 5 años). Estratos: la corrida. Razón de riesgo < 1 = tener
    el primer hijo MÁS TARDE se asocia con menos riesgo de morir a cada edad."""
    from lifelines import CoxPHFitter
    d = filas.copy()
    d['salida'] = np.maximum(d['salida'], d['entrada'] + 0.5 / 365)   # muerte el mismo día: medio día de exposición
    d['x'] = d['entrada'] / 5.0
    base = dict(n_progenitores=len(d), n_muertes=int(d['murio'].sum()),
                edad_primer_hijo_mediana=float(d['entrada'].median()) if len(d) else np.nan)
    if base['n_muertes'] < 20 or d['x'].std() == 0:
        return {**base, 'razon_riesgo_5a': np.nan, 'ic_inf': np.nan, 'ic_sup': np.nan, 'p': np.nan}
    try:
        c = CoxPHFitter().fit(d[['entrada', 'salida', 'murio', 'x', 'corrida']], duration_col='salida',
                              event_col='murio', entry_col='entrada', strata=['corrida'])
        s = c.summary.loc['x']
        return {**base, 'razon_riesgo_5a': float(s['exp(coef)']), 'ic_inf': float(s['exp(coef) lower 95%']),
                'ic_sup': float(s['exp(coef) upper 95%']), 'p': float(s['p'])}
    except Exception as e:
        return {**base, 'razon_riesgo_5a': np.nan, 'ic_inf': np.nan, 'ic_sup': np.nan, 'p': np.nan,
                'nota': str(e)[:80]}


def _pc_semilla(nombre):
    return np.random.default_rng(int(hashlib.md5(str(nombre).encode()).hexdigest()[:8], 16))


def pc_p11(nr, pob, rng):
    """Con CAMBIOS entre registros (sin tendencia): correlación máxima en valor absoluto entre el cambio de los no
    renovables y el de la población 0 a 4 registros después. p por desplazamientos circulares (conservan la memoria
    de cada serie y rompen su relación). Incluye cuánto cambió la población y su mayor caída."""
    nr, pob = np.asarray(nr, float), np.asarray(pob, float)
    ok = np.isfinite(nr) & np.isfinite(pob)
    nr, pob = nr[ok], pob[ok]
    if len(pob) < 20:
        return None
    tope = np.maximum.accumulate(pob)
    r = dict(r_niveles=float(np.corrcoef(nr, pob)[0, 1]) if nr.std() > 0 and pob.std() > 0 else np.nan,
             cambio_poblacion=float(pob[-1] - pob[0]),
             mayor_caida_pct=float(np.max((tope - pob) / np.maximum(tope, 1)) * 100))
    dn, dp = np.diff(nr), np.diff(pob)
    if dn.std() == 0 or dp.std() == 0:
        return {**r, 'r_cambios': np.nan, 'r_max_rezagos': np.nan, 'rezago': np.nan, 'p': np.nan}

    def correl(a):
        return np.array([np.corrcoef(a[:len(a) - k], dp[k:])[0, 1] for k in range(5)])
    obs = correl(dn)
    k = int(np.nanargmax(np.abs(obs)))
    despl = rng.integers(6, len(dn) - 5, PC_N_SUSTITUTOS)
    nulo = np.array([np.nanmax(np.abs(correl(np.roll(dn, s)))) for s in despl])
    p = (1 + (nulo >= abs(obs[k])).sum()) / (1 + len(nulo))
    return {**r, 'r_cambios': float(obs[0]), 'r_max_rezagos': float(obs[k]), 'rezago': k, 'p': float(p)}


def pc_p17(serie, rng):
    """¿Hay un periodo que sobresalga? Se quita la tendencia (polinomio de grado 3), se ajusta un azar con memoria
    (AR1: cada valor depende del anterior) y se compara el pico del periodograma, dividido entre el espectro de ese
    azar, con el pico de 999 series AR1 simuladas a las que se quita la tendencia igual. Solo periodos con 3 ciclos
    o más dentro de la ventana."""
    x = np.asarray(serie, float)
    x = x[np.isfinite(x)]
    n = len(x)
    if n < PC_MIN_REGISTROS or x.std() == 0:
        return None
    t = np.linspace(-1, 1, n)
    V = np.vander(t, 4)
    Q, _ = np.linalg.qr(V)
    quitar = lambda Y: Y - (Y @ Q) @ Q.T
    d = quitar(x[None, :])[0]
    if d.std() == 0:
        return None
    phi = float(np.clip(np.corrcoef(d[:-1], d[1:])[0, 1] + 4.0 / n, -0.99, 0.99))  # corrección de sesgo del AR1
    f = np.fft.rfftfreq(n)
    banda = (f >= PC_CICLOS_MIN / n) & (f <= 0.25)
    esp = (1 - phi ** 2) / (1 + phi ** 2 - 2 * phi * np.cos(2 * np.pi * f[banda]))

    def pico(Y):
        P = np.abs(np.fft.rfft(Y, axis=1)[:, banda]) ** 2
        R = P / esp
        R = R / R.mean(axis=1, keepdims=True)
        return R
    obs = pico(d[None, :])[0]
    e = rng.standard_normal((PC_N_SUSTITUTOS, n + 200))
    from scipy.signal import lfilter
    Y = quitar(lfilter([1.0], [1.0, -phi], e, axis=1)[:, 200:])
    nulo = pico(Y).max(axis=1)
    j = int(obs.argmax())
    return dict(periodo_registros=float(1 / f[banda][j]), ciclos=float(f[banda][j] * n), fi_ar1=phi,
                p=float((1 + (nulo >= obs[j]).sum()) / (1 + PC_N_SUSTITUTOS)))


def pc_p20(padres, edades, fin, limite_anios=1):
    """Mortalidad antes de `limite_anios` por linaje. Solo nacidos DURANTE la corrida con al menos ese tiempo de
    observación por delante (todos se observan lo mismo). Tamaño del linaje = nacidos así de cada fundador.
    La correlación se mide por NACIDO (tamaño de su linaje contra si murió) y no por linaje: con uno o dos nacidos la
    tasa solo puede valer 0, 0.5 o 1, y eso da correlación positiva (~0.2 en datos sin efecto) por puro artefacto.
    Devuelve (por linaje, correlación de Spearman de la corrida)."""
    p = padres[['source', 'target', 'Tick']].apply(pd.to_numeric, errors='coerce').dropna().astype(int)
    padre_de = dict(zip(p['target'], p['source']))
    raiz = {}

    def fundador(a):
        camino = []
        while a in padre_de and a not in raiz:
            camino.append(a)
            a = padre_de[a]
            if len(camino) > 10000:
                break
        r = raiz.get(a, a)
        for c in camino:
            raiz[c] = r
        return r
    L = limite_anios * 365
    h = p[(p['Tick'] > 0) & (p['Tick'] <= fin - L)].drop_duplicates('target')
    if h.empty:
        return pd.DataFrame(columns=['fundador', 'nacidos', 'muertos', 'tasa']), np.nan
    e = edades.reindex(h['target'])
    conocido = e['nac'].notna().to_numpy()
    murio = ((e['murio'] == 1) & (e['Tick'] - e['nac'] < L)).to_numpy()
    q = pd.DataFrame({'fundador': [fundador(a) for a in h['target']], 'm': murio})[conocido]
    g = q.groupby('fundador')['m'].agg(nacidos='size', muertos='sum').reset_index()
    g['tasa'] = g['muertos'] / g['nacidos']
    tam = q['fundador'].map(g.set_index('fundador')['nacidos'])
    r = spearmanr(tam, q['m'])[0] if len(g) >= 5 and tam.nunique() > 1 and q['m'].nunique() > 1 else np.nan
    return g, float(r) if np.isfinite(r) else np.nan


def _pc_csv(carpeta, prefijo, columnas):
    a = glob.glob(os.path.join(glob.escape(carpeta), f'{prefijo}_S*.csv'))
    return pd.read_csv(a[0], usecols=columnas, low_memory=False) if a else pd.DataFrame(columns=columnas)


def _pc_padres(carpeta):
    """Solo las aristas 'padre', por bloques (el archivo de relaciones de una corrida larga pesa varios GB)."""
    a = glob.glob(os.path.join(glob.escape(carpeta), 'relaciones_S*.csv'))
    if not a:
        return pd.DataFrame(columns=['source', 'target', 'Tick'])
    partes = [b.loc[b['tipo'] == 'padre', ['source', 'target', 'tick']]
              for b in pd.read_csv(a[0], usecols=['source', 'target', 'tipo', 'tick'], dtype={'tipo': 'category'},
                                   chunksize=1_000_000)]
    p = pd.concat(partes, ignore_index=True).rename(columns={'tick': 'Tick'})
    # 20261126: el simulador (hasta el 26 nov) escribía cada par ORDENADO por número de agente, no padre primero.
    # En los nacidos durante la corrida da igual (el hijo siempre tiene número mayor), pero en las familias que se
    # arman el día 0 entre fundadores casi la mitad de los pares quedaba al revés. Se corrigen por edad inicial:
    # el padre es el de mayor edad (edad inicial = Edad_Dias - Tick, de muertes o del censo final).
    t0 = p['Tick'] <= 0
    if t0.any():
        e = pd.concat([_pc_csv(carpeta, 'muertes', ['Agente_ID', 'Tick', 'Edad_Dias']),
                       _pc_csv(carpeta, 'censo_final', ['Agente_ID', 'Tick_final', 'Edad_Dias']).rename(columns={'Tick_final': 'Tick'})])
        e = e.apply(pd.to_numeric, errors='coerce').dropna()
        ini = dict(zip(e['Agente_ID'].astype(int), e['Edad_Dias'] - e['Tick']))
        s_, t_ = p.loc[t0, 'source'].astype(int).map(ini), p.loc[t0, 'target'].astype(int).map(ini)
        al_reves = (s_ < t_).reindex(p.index, fill_value=False)
        p.loc[al_reves, ['source', 'target']] = p.loc[al_reves, ['target', 'source']].to_numpy()
    return p


def pc_corrida(carpeta):
    """Las cuatro preguntas corregidas de una corrida: (fila, progenitores de P6, linajes de P20)."""
    j = json.load(open(os.path.join(carpeta, 'resultado.json'), encoding='utf-8'))
    ident = dict(carpeta=os.path.basename(carpeta), bloque=j['bloque'], escenario=j['escenario'],
                 edad_inicial=float(j['edad']), dias=int(j['dias']))
    rng = _pc_semilla(ident['carpeta'] + str(ident['dias']))
    padres = _pc_padres(carpeta)
    edades = pc_edades(_pc_csv(carpeta, 'muertes', ['Agente_ID', 'Tick', 'Edad_Dias']),
                       _pc_csv(carpeta, 'censo_final', ['Agente_ID', 'Tick_final', 'Edad_Dias']))
    s = _pc_csv(carpeta, 'datos_simulacion', ['Tick', 'Poblacion_Total', 'No_Renovables_restantes',
                                             'Renovables_restantes']).sort_values('Tick')
    fila = dict(ident)
    p6 = pc_p6_filas(padres, edades)
    fila['P6_padres_menores_12'] = p6.attrs.get('menores', 0)
    for k, v in (pc_p11(s['No_Renovables_restantes'], s['Poblacion_Total'], rng) or {}).items():
        fila['P11_' + k] = v
    paso = float(s['Tick'].diff().median())
    for nom, col in (('pob', 'Poblacion_Total'), ('ren', 'Renovables_restantes')):
        r = pc_p17(s[col], rng)
        if r:
            fila.update({f'P17_{nom}_p': r['p'], f'P17_{nom}_periodo_dias': r['periodo_registros'] * paso,
                         f'P17_{nom}_fi_ar1': r['fi_ar1']})
    lin = []
    for a in (1, 5):
        g, r = pc_p20(padres, edades, ident['dias'], a)
        fila[f'P20_r_{a}a'] = r
        fila[f'P20_nacidos_{a}a'] = int(g['nacidos'].sum()) if len(g) else 0
        fila[f'P20_tasa_{a}a'] = float(g['muertos'].sum() / g['nacidos'].sum()) if len(g) else np.nan
        lin.append(g.assign(limite_anios=a, **ident))
    return fila, p6.assign(**ident), pd.concat(lin, ignore_index=True)


def pc_hallazgos(df, p6, lin):
    """{pregunta: (hallazgo, valor, unidad)} de un subconjunto de corridas, para los reportes."""
    h = {}
    c = pc_p6_cox(p6) if len(p6) else {'razon_riesgo_5a': np.nan, 'n_muertes': 0}
    h['P6'] = ((f"Razón de riesgo por tener el primer hijo 5 años más tarde={c['razon_riesgo_5a']:.3f} "
                f"[{c['ic_inf']:.3f}, {c['ic_sup']:.3f}], p={c['p']:.4f}, {c['n_progenitores']} progenitores, "
                f"{c['n_muertes']} muertes") if np.isfinite(c['razon_riesgo_5a'])
               else f"Muestra insuficiente ({c['n_muertes']} muertes de progenitores)",
               c['razon_riesgo_5a'], 'razón de riesgo')
    m = df['P11_r_cambios'].median()
    h['P11'] = (f"r mediano de los cambios={m:.3f}. {(df['P11_p'] < 0.05).mean() * 100:.1f}% con p<0.05. La población crece en "
                f"{(df['P11_cambio_poblacion'] > 0).mean() * 100:.1f}% de las corridas (mayor caída, mediana: "
                f"{df['P11_mayor_caida_pct'].median():.1f}%)", m, 'Pearson r')
    pct = lambda c: (df[c].dropna() < 0.05).mean() * 100
    h['P17'] = (f"Corridas con un periodo que sobresale del azar (p<0.05, el azar daría 5%): población "
                f"{pct('P17_pob_p'):.1f}%, renovables {pct('P17_ren_p'):.1f}%", pct('P17_pob_p'), '% corridas')
    r = df['P20_r_1a'].dropna()
    g = lin[lin['limite_anios'] == 1]
    h['P20'] = (f"r mediana por corrida={r.median():.3f} (p Wilcoxon={_pc_wilcoxon(r):.4f}, {len(r)} corridas). Mortalidad en "
                f"el primer año={g['muertos'].sum() / max(1, g['nacidos'].sum()):.3f}" if len(r)
                else 'Correlación indefinida (sin muertes en el primer año)', r.median() if len(r) else np.nan, 'Spearman r')
    return h


def _pc_figuras(df, p6, lin, h, carpeta):
    """Reemplaza las gráficas viejas de P6, P11 y P20 (y agrega P17) en la carpeta de un reporte."""
    def guardar(fig, nombre, titulo):
        fig.suptitle(titulo, fontsize=9)
        fig.tight_layout()
        fig.savefig(os.path.join(carpeta, nombre), dpi=150)
        plt.close(fig)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist([p6.loc[p6['murio'] == 1, 'entrada'], p6.loc[p6['murio'] == 0, 'entrada']], bins=25, stacked=True,
            label=['murió durante la corrida', 'vivo al final'])
    ax.set_xlabel('Edad al primer hijo (años)')
    ax.set_ylabel('Progenitores')
    ax.legend()
    guardar(fig, 'P6_reproduccion_joven_longevidad.png', 'P6: ' + h['P6'][0])
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df['P11_r_cambios'].dropna(), bins=25)
    ax.axvline(0, color='red', linestyle='--')
    ax.set_xlabel('Correlación entre cambios de no renovables y de población (una por corrida)')
    ax.set_ylabel('Corridas')
    guardar(fig, 'P11_no_renovables_poblacion.png', 'P11: ' + h['P11'][0])
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist([df['P17_pob_p'].dropna(), df['P17_ren_p'].dropna()], bins=np.linspace(0, 1, 21), label=['población', 'renovables'])
    ax.axvline(0.05, color='red', linestyle='--')
    ax.set_xlabel('p de cada corrida (si no hay ciclos, se reparten parejo entre 0 y 1)')
    ax.set_ylabel('Corridas')
    ax.legend()
    guardar(fig, 'P17_oscilacion_lotka_volterra.png', 'P17: ' + h['P17'][0])
    g = lin[lin['limite_anios'] == 1].groupby(pd.cut(lin.loc[lin['limite_anios'] == 1, 'nacidos'], [0, 1, 2, 4, 8, np.inf],
                                                     labels=['1', '2', '3-4', '5-8', '9+']), observed=True)[['muertos', 'nacidos']].sum()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(g.index.astype(str), g['muertos'] / g['nacidos'])
    ax.set_xlabel('Nacidos del linaje')
    ax.set_ylabel('Mortalidad en el primer año')
    guardar(fig, 'P20_mortalidad_neonatal_linajes.png', 'P20: ' + h['P20'][0])


def pc_actualizar_reportes(raiz, df, p6, lin):
    """Sobrescribe P6, P11, P17 y P20 (texto, CSV y gráficas) en los reportes de _analisis_preguntas_1_20. Las demás
    preguntas no se tocan: su código no cambió. Los analisis_log.txt son bitácoras y conservan lo que se imprimió."""
    base = os.path.join(raiz, '_analisis_preguntas_1_20')
    hechos = 0
    for d in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        ed = re.search(r'edad([0-9.]+)$', d)
        esc = [f'E{k}' for k in range(1, 8)] if d.startswith('los_siete') else re.findall(r'E\d+', d)
        if not esc:
            continue
        sel = lambda x: x[(x['dias'] == 3650) & x['escenario'].isin(esc) & ((x['edad_inicial'] == float(ed[1])) if ed else True)]
        a, b, c = sel(df), sel(p6), sel(lin)
        if a.empty:
            continue
        h = pc_hallazgos(a, b, c)
        for f in glob.glob(os.path.join(glob.escape(os.path.join(base, d)), 'reporte_investigacion_*')):
            if f.endswith('.txt'):
                s = open(f, encoding='utf-8').read()
                for q, (txt, val, uni) in h.items():
                    s = re.sub(r'(?m)^(' + q + r': [^\n]*\n)(?:   →[^\n]*\n)+',
                               lambda m: f'{m[1]}   → {txt} [corregida 20261123]\n   → Valor clave: {val} {uni}\n', s)
                open(f, 'w', encoding='utf-8').write(s)
            else:
                x = pd.read_csv(f, encoding='utf-8-sig', dtype=str, keep_default_na=False)
                for q, (txt, val, uni) in h.items():
                    x.loc[x['Pregunta_ID'] == q, ['Hallazgo', 'Valor_Clave', 'Unidad']] = [txt + ' [corregida 20261123]', str(val), uni]
                x.to_csv(f, index=False, encoding='utf-8-sig')
        g = os.path.join(base, d, 'graficas')
        os.makedirs(g, exist_ok=True)
        _pc_figuras(a, b, c, h, g)
        hechos += 1
    print(f'   Reportes de P1-P20 actualizados (P6, P11, P17, P20): {hechos} carpetas')


def _pc_trabajo(c):
    try:
        return pc_corrida(c)
    except Exception as e:
        return dict(carpeta=os.path.basename(c), error=repr(e)), None, None


def _pc_wilcoxon(v):
    v = pd.Series(v).dropna()
    return float(stats.wilcoxon(v).pvalue) if len(v) >= 10 and (v != 0).any() else np.nan


def pc_lote(raiz, n_proc=None, salida=None, limite=None):
    """P6, P11, P17 y P20 corregidas sobre todo el lote (sin el bloque de reproducibilidad, que repite corridas)."""
    from multiprocessing import Pool
    carpetas = []
    for b, c in _ofat_carpetas_bloque(raiz).items():
        if b != 'D_reproducibilidad':
            carpetas += [os.path.dirname(p) for p in glob.glob(os.path.join(glob.escape(c), '*', 'resultado.json'))]
    carpetas = sorted(carpetas)[:limite]
    salida_lote = salida is None   # solo la corrida completa en la carpeta del lote sobrescribe los reportes
    salida = salida or os.path.join(raiz, '_posproceso', 'P6_P11_P17_P20_corregidas')
    if os.path.isdir(salida):
        shutil.rmtree(salida)
    os.makedirs(salida)
    with Pool(n_proc or max(1, (os.cpu_count() or 2) - 2)) as pool:
        res = list(tqdm(pool.imap_unordered(_pc_trabajo, carpetas), total=len(carpetas), desc='Corregidas'))
    esc = lambda d, n: d.to_csv(os.path.join(salida, n), index=False, encoding='utf-8-sig')
    df = pd.DataFrame([r[0] for r in res])
    if 'error' in df.columns:
        if df['error'].notna().any():
            esc(df[df['error'].notna()][['carpeta', 'error']], 'errores.csv')
            print('⚠️ corridas con error:', int(df['error'].notna().sum()))
        df = df[df['error'].isna()].drop(columns='error')
    df = df.sort_values(['dias', 'escenario', 'edad_inicial', 'carpeta'])
    p6 = pd.concat([r[1] for r in res if r[1] is not None], ignore_index=True)
    p6['corrida'] = p6['bloque'] + '/' + p6['carpeta']
    lin = pd.concat([r[2] for r in res if r[2] is not None], ignore_index=True)
    esc(df, 'por_corrida.csv')
    esc(p6, 'P6_progenitores.csv')
    esc(lin, 'P20_linajes.csv')

    # P6: un Cox por escenario y duración (las tres edades juntas, estratos por corrida) y otro por edad inicial.
    filas = []
    for (d, e), g in p6.groupby(['dias', 'escenario']):
        filas.append(dict(dias=d, escenario=e, edad_inicial='todas', **pc_p6_cox(g)))
        for ed, h in g.groupby('edad_inicial'):
            filas.append(dict(dias=d, escenario=e, edad_inicial=ed, **pc_p6_cox(h)))
    r6 = pd.DataFrame(filas)
    r6['p_holm'] = np.nan
    for m in (r6['edad_inicial'] == 'todas', r6['edad_inicial'] != 'todas'):
        r6.loc[m, 'p_holm'] = _p39_holm(r6.loc[m, 'p'])
    esc(r6, 'P6_resumen.csv')

    a11, a17, a20 = [], [], []
    for (d, e), g in df.groupby(['dias', 'escenario']):
        a11.append(dict(dias=d, escenario=e, n=len(g), r_niveles_mediana=g['P11_r_niveles'].median(),
                        r_cambios_mediana=g['P11_r_cambios'].median(), p_wilcoxon=_pc_wilcoxon(g['P11_r_cambios']),
                        pct_corridas_p05=(g['P11_p'] < 0.05).mean() * 100,
                        cambio_poblacion_mediana=g['P11_cambio_poblacion'].median(),
                        pct_corridas_crecen=(g['P11_cambio_poblacion'] > 0).mean() * 100,
                        mayor_caida_pct_mediana=g['P11_mayor_caida_pct'].median()))
        for nom in ('pob', 'ren'):
            v = g[f'P17_{nom}_p'].dropna() if f'P17_{nom}_p' in g else pd.Series(dtype=float)
            k = int((v < 0.05).sum())
            a17.append(dict(dias=d, escenario=e, serie={'pob': 'poblacion', 'ren': 'renovables'}[nom], n=len(v),
                            corridas_p05=k, pct_p05=k / len(v) * 100 if len(v) else np.nan,
                            p_binomial=stats.binomtest(k, len(v), 0.05, 'greater').pvalue if len(v) else np.nan,
                            periodo_dias_mediana_sig=g.loc[g.get(f'P17_{nom}_p') < 0.05, f'P17_{nom}_periodo_dias'].median()
                            if k else np.nan))
        for a in (1, 5):
            r = g[f'P20_r_{a}a']
            a20.append(dict(dias=d, escenario=e, limite_anios=a, corridas=int(r.notna().sum()), r_mediana=r.median(),
                            pct_r_positivo=(r.dropna() > 0).mean() * 100 if r.notna().any() else np.nan,
                            p_wilcoxon=_pc_wilcoxon(r), nacidos=int(g[f'P20_nacidos_{a}a'].sum()),
                            tasa=(g[f'P20_tasa_{a}a'] * g[f'P20_nacidos_{a}a']).sum() / max(1, g[f'P20_nacidos_{a}a'].sum())))
    for lst, n, p in ((a11, 'P11_resumen.csv', 'p_wilcoxon'), (a17, 'P17_resumen.csv', 'p_binomial'),
                      (a20, 'P20_resumen.csv', 'p_wilcoxon')):
        t = pd.DataFrame(lst)
        t['p_holm'] = _p39_holm(t[p])
        esc(t, n)
    lin['tamano'] = pd.cut(lin['nacidos'], [0, 1, 2, 4, 8, np.inf], labels=['1', '2', '3-4', '5-8', '9+'])
    t = lin.groupby(['dias', 'escenario', 'limite_anios', 'tamano'], observed=True).agg(
        linajes=('nacidos', 'size'), nacidos=('nacidos', 'sum'), muertos=('muertos', 'sum')).reset_index()
    t['tasa'] = t['muertos'] / t['nacidos']
    esc(t, 'P20_tasa_por_tamano_linaje.csv')
    with open(os.path.join(salida, 'LEEME.txt'), 'w', encoding='utf-8') as fh:
        fh.write(
            'P6, P11, P17 y P20 corregidas (Analytics --corregidas). Se excluye el bloque D (repite corridas).\n\n'
            'P6  ' + pc_p6_cox.__doc__ + '\n    ' + pc_p6_filas.__doc__ + '\n\n'
            'P11 ' + pc_p11.__doc__ + '\n\nP17 ' + pc_p17.__doc__ +
            '\n    p_binomial: si hay más corridas con p<0.05 que el 5 % que daría el puro azar.\n\n'
            'P20 ' + pc_p20.__doc__ + '\n    Se reporta antes de 1 año y antes de 5 años.\n\n'
            'p_holm: p corregida por haber hecho varias pruebas. Todo es asociación, no causa.\n')
    print('   →', salida)
    if limite is None and salida_lote:
        pc_actualizar_reportes(raiz, df, p6, lin)
    return df


# ======================================================================
# 20261123: MUERTES ADULTAS (petición del usuario). Separa las muertes por falta de energía que ocurren al día siguiente
# de un parto: el progenitor paga hijos·energiaminima sin que se verifique si puede, queda en 0 y muere en el tick
# siguiente (simulador: _ejecutar_reproduccion y _check_death_resource_exhaustion).
# ======================================================================
MA_EDADES = [0, 1, 5, 10, 11, 12, 12.25, 12.5, 13, 14, 18, 120]


def ma_corrida(carpeta):
    j = json.load(open(os.path.join(carpeta, 'resultado.json'), encoding='utf-8'))
    ident = dict(carpeta=os.path.basename(carpeta), escenario=j['escenario'], edad_inicial=float(j['edad']), dias=int(j['dias']))
    p = _pc_padres(carpeta).sort_values('Tick')
    p['orden'] = p.groupby('source').cumcount() + 1
    m = _pc_csv(carpeta, 'muertes', ['Agente_ID', 'Tick', 'Edad_Dias', 'Edad_Anos', 'Causa'])
    c = _pc_csv(carpeta, 'censo_final', ['Agente_ID', 'Tick_final', 'Edad_Dias']).rename(columns={'Tick_final': 'Tick'})
    m['hambre'] = m['Causa'].str.contains('energ')
    h = p[p['Tick'] > 0]
    m = m.join(h.groupby('source')['Tick'].max().rename('ult'), on='Agente_ID')
    m['parto'] = m['hambre'] & ((m['Tick'] - m['ult']) <= 1)
    muertos = m.set_index('Agente_ID')
    x = h.join(muertos[['Tick', 'hambre']].rename(columns={'Tick': 'tm'}), on='source')
    x['mortal'] = x['hambre'].eq(True) & ((x['tm'] - x['Tick']) <= 1)
    e = _pc_csv(carpeta, 'exposicion_edad', ['Pob_12_18', 'Pob_18_30', 'Pob_30_45', 'Pob_45_65', 'Pob_65_plus'])
    ad = m[m['Edad_Anos'] >= 12]
    fila = dict(ident, partos=len(h), partos_mortales=int(x['mortal'].sum()), muertes_menores=int((m['Edad_Anos'] < 12).sum()),
                menores_hambre=int(((m['Edad_Anos'] < 12) & m['hambre']).sum()), muertes_adultas=len(ad),
                adultas_hambre=int(ad['hambre'].sum()), adultas_parto=int(ad['parto'].sum()),
                adultos_dia=float(e.to_numpy().sum()))
    orden = x.groupby('orden')['mortal'].agg(partos='size', mortales='sum').reset_index().assign(**ident)
    z = pd.concat([m.assign(ev=1), c.assign(ev=0, hambre=False, parto=False)])
    z['nac'] = z['Tick'] - z['Edad_Dias']
    desde = 10000 if ident['dias'] > 10000 else 0
    r = []
    for lo, hi in zip(MA_EDADES[:-1], MA_EDADES[1:]):
        ex = np.clip(np.minimum(z['Tick'], z['nac'] + hi * 365) - np.maximum(z['nac'] + lo * 365, desde), 0, None).sum()
        d = z[(z['ev'] == 1) & (z['Edad_Dias'] >= lo * 365) & (z['Edad_Dias'] < hi * 365) & (z['Tick'] > desde)]
        r.append(dict(ident, edad_desde=lo, edad_hasta=hi, personas_anio=ex / 365, muertes=len(d), parto=int(d['parto'].sum()),
                      hambre_sin_parto=int((d['hambre'].eq(True) & ~d['parto'].eq(True)).sum())))
    return fila, orden, pd.DataFrame(r)


def ma_lote(raiz, n_proc=None, salida=None, limite=None):
    """Escribe <raiz>/_posproceso/Muertes_adultas/ (sin el bloque de reproducibilidad)."""
    from multiprocessing import Pool
    carpetas = sorted(os.path.dirname(p) for b, c in _ofat_carpetas_bloque(raiz).items() if b != 'D_reproducibilidad'
                      for p in glob.glob(os.path.join(glob.escape(c), '*', 'resultado.json')))[:limite]
    salida = salida or os.path.join(raiz, '_posproceso', 'Muertes_adultas')
    if os.path.isdir(salida):
        shutil.rmtree(salida)
    os.makedirs(salida)
    with Pool(n_proc or max(1, (os.cpu_count() or 2) - 2)) as pool:
        res = list(tqdm(pool.imap_unordered(ma_corrida, carpetas), total=len(carpetas), desc='Muertes adultas'))
    esc = lambda d, n: d.to_csv(os.path.join(salida, n), index=False, encoding='utf-8-sig')
    df = pd.DataFrame([r[0] for r in res]).sort_values(['dias', 'escenario', 'edad_inicial', 'carpeta'])
    esc(df, 'por_corrida.csv')
    k = ['dias', 'escenario']
    s = df.groupby(k).sum(numeric_only=True).drop(columns='edad_inicial')
    s.insert(0, 'corridas', df.groupby(k).size())
    s['pct_adultas_parto'] = s['adultas_parto'] / s['muertes_adultas'] * 100
    s['pct_hambre_parto'] = s['adultas_parto'] / s['adultas_hambre'] * 100
    s['pct_partos_mortales'] = s['partos_mortales'] / s['partos'] * 100
    s['pct_esperado_por_azar'] = 2 * s['partos'] / s['adultos_dia'] * 100   # día del parto y el siguiente
    esc(s.reset_index(), 'resumen_por_escenario.csv')
    o = pd.concat([r[1] for r in res]).groupby(k + ['orden'])[['partos', 'mortales']].sum().reset_index()
    o['pct_mortales'] = o['mortales'] / o['partos'] * 100
    o['costo_energia'] = o['orden'] * 10
    esc(o, 'mortalidad_por_orden_de_hijo.csv')
    q = pd.concat([r[2] for r in res]).groupby(k + ['edad_desde', 'edad_hasta'])[['personas_anio', 'muertes', 'parto', 'hambre_sin_parto']].sum().reset_index()
    for c in ('muertes', 'parto', 'hambre_sin_parto'):
        q[c + '_por_100'] = q[c] / q['personas_anio'] * 100
    esc(q, 'riesgo_por_edad.csv')
    with open(os.path.join(salida, 'LEEME.txt'), 'w', encoding='utf-8') as fh:
        fh.write('Muertes adultas (12 años o más) y partos. "parto": muerte por falta de energía el día del parto o el siguiente.\n'
                 'pct_esperado_por_azar: parte de los días-adulto que caen en esa ventana, es decir, lo que se vería si el parto\n'
                 'no tuviera que ver. riesgo_por_edad: por 100 personas-año (en las corridas de 20,000 días, desde el día 10,000).\n')
    print('   →', salida)
    return s


# ======================================================================
# Pregunta: ¿los agentes con un mismo patrón de comportamiento terminan conectados entre sí
# (homofilia) más de lo que daría el azar? Se generaliza el P39 original (solo recursos) a
# todos los patrones que tienen dato por agente en las salidas del simulador.
#
# Por qué cambió respecto a la versión del 20261115 (run_homofilia_recursos, retirada):
#   1. La red mezclaba amistad con parentesco (_aristas_vigentes incluye 'padre'/'hermano').
#      Un agente con 8 hijos queda unido a 8 agentes por construcción, lo que fabrica
#      homofilia en "reproductivos" y probablemente en recursos (hijos parecidos a sus padres).
#      Ahora se miden por separado: red de amistad y red de parentesco.
#   2. No había modelo nulo: una asortatividad de 0.08 no dice nada por sí sola. Ahora cada
#      medición se compara contra P39_N_PERM permutaciones de las etiquetas entre los mismos
#      agentes vivos (misma red, etiquetas revueltas).
#   3. Desfase temporal: la etiqueta salía de la última foto del agente pero la red era la
#      acumulada al final (con amistades ya rotas y agentes muertos). Ahora la red se
#      reconstruye CADA AÑO (cada fotografía anual de agentes_foto): solo vínculos vigentes en
#      ese tick (las amistades rotas con 'examigo_*' se quitan) y solo agentes vivos en ese tick
#      (los que aparecen en la fotografía).
#   4. La etiqueta de cada agente es la de "la mayor parte de su vida" (petición del usuario):
#      cada año se compara al agente contra la mediana de la población observada ese mismo año
#      (mismo principio que bandas_comoda: nunca contra una vara fija) y la etiqueta es la que
#      tuvo en más de la mitad de sus años. Empates exactos (mitad y mitad) quedan sin etiqueta.
#
# Advertencias para la redacción:
#   - En el simulador no existe ninguna regla de "amistad por parecido": la amistad nace de los
#     encuentros frecuentes (_calcular_candidatos_contactos, top-5 de contactos sobre el umbral
#     vigente). Cualquier homofilia es por COINCIDENCIA (agentes en situación parecida
#     frecuentan los mismos lugares), no por preferencia.
#   - La etiqueta de toda la vida usa información futura (en el año 2 el agente ya lleva la
#     etiqueta de toda su vida). Sirve para describir quién terminó junto a quién, no para
#     afirmar que el estado del momento causó la amistad.
#   - Ningún patrón es un tipo fijo de agente: son estados que dependen de la necesidad
#     activa, la edad y los recursos. Por eso se mide la cohorte de nacimiento como control:
#     si los patrones muestran homofilia parecida a la de la cohorte, puede ser efecto de edad.
#   - Agentes vivos al final de la corrida: se etiquetan con la parte de vida que alcanzaron.
# ----------------------------------------------------------------------

P39_DIAS_ANIO = 365
P39_EDAD_FERTIL = (12.0, 55.0)   # misma ventana que la compuerta de reproducción del simulador (12-55 años)
P39_EDAD_ADULTA = 12.0           # el simulador separa "menores de 12" del resto (ESTIMA_BONO_ADAPTATIVO, regalos_menores)
P39_MIN_PERIODOS = 2             # años observados mínimos para asignar etiqueta de vida
P39_N_PERM = 1000                # permutaciones del modelo nulo por medición
P39_ANCHO_COHORTE_ANIOS = 5      # ancho de la banda de año de nacimiento (control de edad)
P39_MAX_CELDAS = 20_000_000      # tope de trabajo por medición (permutaciones x aristas), ver _p39_medir
P39_UMBRAL_GRANDE_BYTES = 300 * 1024 ** 2   # relaciones > 300 MB = corrida grande (ver p39_homofilia_lote)
P39_PROCESOS_GRANDES = 1         # medido 20261118: la corrida larga más pesada llega a 8.7 GB de memoria;
                                 # dos a la vez rozarían los 24 GB de LapGrande

P39_PATRONES = {
    'recursos':    'Energía por encima/debajo de la mediana de los vivos, la mayor parte de sus años',
    'tecnologia':  'Factor tecnológico por encima/debajo de la mediana de los vivos, la mayor parte de sus años',
    'extraccion':  'Parte del tiempo de viaje dirigida a parches (extraer) vs. a otros agentes (interactuar), '
                   'por encima/debajo de la mediana del año, la mayor parte de sus años',
    'necesidad':   'Necesidad que tuvo activa más tiempo en su vida (Energía/Seguridad/Social/Estima)',
    # 20261118: casi todos tienen Seguridad como necesidad dominante (~97% del tiempo de viaje en
    # corridas de prueba), así que 'necesidad' casi no separa grupos. Este patrón compara CUÁNTO de
    # su tiempo de viaje dedica cada agente a Seguridad contra los demás vivos del mismo año.
    'seguridad':   'Parte del tiempo de viaje buscando Seguridad por encima/debajo de la mediana del año, '
                   'la mayor parte de sus años',
    'autorrealizacion': 'Autorrealizado la mayor parte de sus años: un año cuenta si la mayor parte de su tiempo '
                        'de viaje de ese año terminó con el agente autorrealizado (trayectos registra el estado '
                        'al TERMINAR cada viaje, no a lo largo de él)',
    'donacion':    'Energía regalada a menores por encima/debajo de la mediana de los adultos del año, '
                   'la mayor parte de sus años adultos',
    'reproduccion': 'Hijos nacidos por año vivido en edad fértil (12-55), por encima/debajo de la mediana '
                    'de los agentes de la corrida que pasaron al menos 2 años en edad fértil',
    'cohorte':     f'Banda de {P39_ANCHO_COHORTE_ANIOS} años de fecha de nacimiento (control de edad)',
}


def _p39_leer(carpeta, prefijo, columnas):
    """Lee el CSV {prefijo}_S*.csv de una corrida con solo las columnas pedidas (las que existan)."""
    arch = sorted(glob.glob(os.path.join(carpeta, f"{prefijo}_S*.csv")))
    if not arch:
        return pd.DataFrame()
    for enc in ('utf-8', 'utf-8-sig', 'latin-1'):
        try:
            return pd.read_csv(arch[0], usecols=lambda c: c in columnas, encoding=enc,
                               comment='#', low_memory=False)
        except UnicodeDecodeError:
            continue
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()


_P39_NECESIDADES = ('Energy', 'Security', 'Social', 'Esteem')
_P39_TAM_BLOQUE = 1_000_000      # filas por bloque al leer archivos grandes (corridas largas: GB por archivo)


def _p39_trayectos_por_anio(carpeta):
    """Resume trayectos_ACUMULADO_S*.csv a una fila por (agente, año) con el tiempo de viaje total,
    el dirigido a parches, el que terminó autorrealizado y el de cada necesidad. Se lee por bloques
    porque en las corridas largas el archivo pesa varios GB.

    Repara un defecto de escritura del simulador: cuando el destino es un parche, Destino_ID se
    escribe como '(21, 24)' SIN comillas, así que la coma interna parte el campo en dos y esa fila
    trae una columna de más que el encabezado. Leído de forma normal, pandas toma la primera
    columna como índice y DESALINEA todo el archivo (comprobado 20261118: 'Tick' terminaba con
    valores de Agente_ID y 'Autorrealizado' con la densidad local). Aquí se lee por posición: las
    columnas anteriores a Destino_ID no se mueven, y las posteriores se toman una posición más a
    la derecha en las filas que traen el campo extra.

    CORREGIDO en el simulador el 20261120 (20261015_MaslowSimulacion_optimizado.py ahora escribe
    Destino_ID como '21_24'). Los lotes nuevos ya no traen la columna extra y este lector los lee
    tal cual. El lote OFAT definitivo (2,087 corridas) conserva el formato viejo, así que cualquier
    otro lector de trayectos debe seguir usando esta función y no pd.read_csv directo.

    Nota: el simulador escribe cada fila al TERMINAR el viaje (Tick = fin del viaje) y
    Autorrealizado es el estado del agente en ese momento."""
    arch = sorted(glob.glob(os.path.join(carpeta, "trayectos*_S*.csv")))
    if not arch:
        return pd.DataFrame()
    with open(arch[0], encoding='utf-8', errors='replace') as fh:
        encabezado = fh.readline().strip().split(',')
    n = len(encabezado)
    ix = {c: i for i, c in enumerate(encabezado)}
    requeridas = ('Tick', 'Agente_ID', 'Necesidad_Activa', 'Tipo_Destino', 'Ticks_Reales', 'Autorrealizado', 'Destino_ID')
    if not all(c in ix for c in requeridas):
        return pd.DataFrame()
    i_d = ix['Destino_ID']
    if not all(ix[c] < i_d for c in ('Tick', 'Agente_ID', 'Necesidad_Activa', 'Tipo_Destino')):
        return pd.DataFrame()   # el arreglo por posición supone que estas columnas van antes de Destino_ID
    i_tr, i_ar = ix['Ticks_Reales'], ix['Autorrealizado']
    usar = sorted({ix['Tick'], ix['Agente_ID'], ix['Necesidad_Activa'], ix['Tipo_Destino'],
                   i_tr, i_tr + 1, i_ar, i_ar + 1, n})
    partes = []
    lector = pd.read_csv(arch[0], header=None, skiprows=1, names=list(range(n + 1)), usecols=usar,
                         dtype=str, chunksize=_P39_TAM_BLOQUE, encoding='utf-8', encoding_errors='replace')
    for b in lector:
        extra = b[n].notna().to_numpy()
        tr = np.where(extra, b[i_tr + 1], b[i_tr])
        ar = np.where(extra, b[i_ar + 1], b[i_ar])
        d = pd.DataFrame({
            'Agente_ID': pd.to_numeric(b[ix['Agente_ID']], errors='coerce'),
            'periodo': pd.to_numeric(b[ix['Tick']], errors='coerce') // P39_DIAS_ANIO,
        })
        # Peso = duración del viaje (uno de 0 ticks cuenta como 1 para no desaparecer).
        d['peso'] = pd.to_numeric(pd.Series(tr, index=b.index), errors='coerce').fillna(0).clip(lower=1)
        d['a_parche'] = (b[ix['Tipo_Destino']].str.lower() == 'parche') * d['peso']
        d['ar'] = (pd.Series(ar, index=b.index).astype(str).str.lower() == 'true') * d['peso']
        nec = b[ix['Necesidad_Activa']]
        for k in _P39_NECESIDADES:
            d['nec_' + k] = (nec == k) * d['peso']
        d = d.dropna(subset=['Agente_ID', 'periodo'])
        partes.append(d.groupby(['Agente_ID', 'periodo']).sum())
    if not partes:
        return pd.DataFrame()
    t = pd.concat(partes).groupby(level=[0, 1]).sum().reset_index()
    t[['Agente_ID', 'periodo']] = t[['Agente_ID', 'periodo']].astype(int)
    return t


def _p39_etiqueta_binaria(obs, alta, baja):
    """obs: DataFrame (periodo, Agente_ID, valor). Cada periodo se compara al agente contra la
    mediana de los observados en ese periodo (valor > mediana = arriba; empates con la mediana
    cuentan como 'no arriba'). Periodos sin variación se omiten (no distinguen a nadie).
    Etiqueta de vida: `alta` si estuvo arriba en más de la mitad de sus periodos válidos,
    `baja` si en menos de la mitad; exactamente la mitad, o menos de P39_MIN_PERIODOS
    periodos, queda sin etiqueta."""
    obs = obs.dropna(subset=['valor'])
    if obs.empty:
        return {}
    g = obs.groupby('periodo')['valor']
    obs = obs.assign(_med=g.transform('median'), _var=g.transform('nunique'))
    obs = obs[obs['_var'] > 1]
    if obs.empty:
        return {}
    arriba = (obs['valor'] > obs['_med']).astype(float)
    res = arriba.groupby(obs['Agente_ID']).agg(['mean', 'size'])
    res = res[res['size'] >= P39_MIN_PERIODOS]
    etiquetas = {}
    for aid, frac in res['mean'].items():
        if frac > 0.5:
            etiquetas[int(aid)] = alta
        elif frac < 0.5:
            etiquetas[int(aid)] = baja
    return etiquetas


def _p39_etiquetas(foto, nacimientos, tray, donado):
    """Diccionario {patron: {Agente_ID: etiqueta}} con la etiqueta de vida de cada agente.
    foto: agentes_foto; nacimientos: Serie {Agente_ID: hijos nacidos durante la corrida};
    tray: salida de _p39_trayectos_por_anio; donado: Serie {(Agente_ID, periodo): energía regalada}."""
    et = {}
    foto = foto.copy()
    foto['periodo'] = foto['Tick'] // P39_DIAS_ANIO

    # Recursos y tecnología: directo de la fotografía anual.
    et['recursos'] = _p39_etiqueta_binaria(
        foto[['periodo', 'Agente_ID']].assign(valor=foto['Energia']), 'alto', 'bajo')
    col_tec = 'Factor_tec' if 'Factor_tec' in foto.columns else ('Nivel_tec' if 'Nivel_tec' in foto.columns else None)
    et['tecnologia'] = (_p39_etiqueta_binaria(
        foto[['periodo', 'Agente_ID']].assign(valor=foto[col_tec]), 'alta', 'baja') if col_tec else {})

    # Cohorte de nacimiento (control de edad): fija para cada agente.
    nac = (foto['Tick'] - foto['Edad_Anos'] * P39_DIAS_ANIO).groupby(foto['Agente_ID']).median()
    ancho = P39_ANCHO_COHORTE_ANIOS * P39_DIAS_ANIO
    et['cohorte'] = {int(a): f"nac_{int(np.floor(t / ancho)) * P39_ANCHO_COHORTE_ANIOS:+d}a"
                     for a, t in nac.items()}

    # Trayectos: extracción vs. interacción, necesidad dominante, autorrealización.
    et['extraccion'], et['necesidad'], et['autorrealizacion'], et['seguridad'] = {}, {}, {}, {}
    if tray is not None and not tray.empty:
        et['extraccion'] = _p39_etiqueta_binaria(
            tray[['periodo', 'Agente_ID']].assign(valor=tray['a_parche'] / tray['peso']), 'extractor', 'interactor')
        et['seguridad'] = _p39_etiqueta_binaria(
            tray[['periodo', 'Agente_ID']].assign(valor=tray['nec_Security'] / tray['peso']),
            'mas_seguridad', 'menos_seguridad')

        anios = tray.groupby('Agente_ID')['periodo'].nunique()
        validos = anios[anios >= P39_MIN_PERIODOS].index
        cols_nec = ['nec_' + k for k in _P39_NECESIDADES]
        tot = tray[tray['Agente_ID'].isin(validos)].groupby('Agente_ID')[cols_nec].sum()
        for aid, fila in tot.iterrows():
            v = fila.to_numpy()
            if v.max() <= 0:
                continue
            orden = np.sort(v)[::-1]
            if orden[0] == orden[1]:
                continue   # empate exacto entre las dos primeras necesidades: sin etiqueta
            et['necesidad'][int(aid)] = _P39_NECESIDADES[int(v.argmax())]

        # Año "autorrealizado" = la mayor parte de su tiempo de viaje de ese año terminó autorrealizado.
        anio_ar = (tray['ar'] / tray['peso'] > 0.5).astype(float).groupby(tray['Agente_ID']).agg(['mean', 'size'])
        anio_ar = anio_ar[anio_ar['size'] >= P39_MIN_PERIODOS]
        et['autorrealizacion'] = {int(a): ('autorrealizado' if f > 0.5 else 'no_autorrealizado')
                                  for a, f in anio_ar['mean'].items() if f != 0.5}

    # Donación a menores: solo años adultos (edad >= 12 en la foto que cierra ese año).
    adultos = foto[foto['Edad_Anos'] >= P39_EDAD_ADULTA][['Tick', 'Agente_ID']].copy()
    # La foto del tick T resume el año (T-365, T]: se le asigna el periodo del año que cierra.
    adultos['periodo'] = (adultos['Tick'] - 1) // P39_DIAS_ANIO
    if donado is not None and len(donado):
        don = donado.rename('Cantidad').reset_index()
        adultos = adultos.merge(don, on=['Agente_ID', 'periodo'], how='left')
        adultos['valor'] = adultos['Cantidad'].fillna(0.0)
        et['donacion'] = _p39_etiqueta_binaria(adultos[['periodo', 'Agente_ID', 'valor']], 'donador', 'no_donador')
    else:
        et['donacion'] = {}

    # Reproducción: hijos nacidos durante la corrida (aristas 'padre' con tick > 0; origen = padre o madre)
    # por año vivido en edad fértil (fotos con 12 <= edad <= 55).
    fertil = foto[(foto['Edad_Anos'] >= P39_EDAD_FERTIL[0]) & (foto['Edad_Anos'] <= P39_EDAD_FERTIL[1])]
    anios_fertiles = fertil.groupby('Agente_ID').size()
    anios_fertiles = anios_fertiles[anios_fertiles >= P39_MIN_PERIODOS]
    et['reproduccion'] = {}
    if len(anios_fertiles):
        tasa = nacimientos.reindex(anios_fertiles.index).fillna(0) / anios_fertiles
        if tasa.nunique() > 1:
            med = tasa.median()
            et['reproduccion'] = {int(a): ('alta_reproduccion' if v > med else 'baja_reproduccion')
                                  for a, v in tasa.items()}
    return et


def _p39_asortatividad(cu, cv, k):
    """Asortatividad categórica de Newman, vectorizada. cu, cv: arreglos (P, E) con la categoría
    de cada extremo de cada arista en P asignaciones de etiquetas. Devuelve r de cada asignación
    (NaN si la red no permite el cálculo, p. ej. todos los extremos en una sola categoría)."""
    P = cu.shape[0]
    base = (np.arange(P)[:, None] * k * k)
    c = np.bincount((base + cu * k + cv).ravel(), minlength=P * k * k).reshape(P, k, k)
    m = c + c.transpose(0, 2, 1)
    tot = m.sum(axis=(1, 2)).astype(float)
    e = m / tot[:, None, None]
    a = e.sum(axis=2)
    traza = np.trace(e, axis1=1, axis2=2)
    sa = (a ** 2).sum(axis=1)
    with np.errstate(invalid='ignore', divide='ignore'):
        r = (traza - sa) / (1.0 - sa)
    r[np.isclose(1.0 - sa, 0.0)] = np.nan
    return r


def _p39_permutar_en_estratos(cod, estrato, n, rng):
    """n permutaciones de `cod` que solo mezclan etiquetas DENTRO de cada estrato (cohorte).
    Truco vectorizado: ordenar por (estrato + ruido uniforme) deja cada estrato en su bloque
    con su orden interno al azar."""
    orden_fijo = np.argsort(estrato, kind='stable')
    orden_azar = np.argsort(estrato[None, :] + rng.random((n, len(cod))), axis=1)
    perm = np.empty((n, len(cod)), dtype=cod.dtype)
    perm[:, orden_fijo] = cod[orden_azar]
    return perm


def _p39_medir(aristas, vivos, etiquetas, rng, n_perm, estratos=None):
    """Una medición (una red, un patrón, un año). Las permutaciones revuelven las etiquetas
    entre TODOS los agentes vivos etiquetados (incluidos los aislados), que es la hipótesis
    nula de 'la etiqueta no tiene que ver con quién está conectado con quién'.

    Con `estratos` ({agente: cohorte}) se calcula además un segundo azar que revuelve las
    etiquetas solo entre agentes de la MISMA cohorte de nacimiento (20261119, control de edad).
    Ese azar conserva la relación entre edad y etiqueta, así que el exceso sobre él
    (r_obs - r_nulo_cohorte_media) es la homofilia que NO se explica porque los amigos tienden
    a tener la misma edad."""
    nodos = [n for n in vivos if n in etiquetas]
    fila = dict(n_vivos=len(vivos), n_etiquetados=len(nodos), n_aristas=0, categorias=np.nan, n_perm=0,
                r_obs=np.nan, r_nulo_media=np.nan, r_nulo_de=np.nan, z=np.nan, p_valor=np.nan,
                r_nulo_cohorte_media=np.nan, r_nulo_cohorte_de=np.nan, p_valor_cohorte=np.nan,
                grupo_a=np.nan, grupo_b=np.nan, n_a=np.nan, n_b=np.nan,
                densidad_a=np.nan, densidad_b=np.nan, densidad_cruzada=np.nan)
    if len(nodos) < 4:
        return fila
    cats = sorted({etiquetas[n] for n in nodos})
    fila['categorias'] = len(cats)
    if len(cats) < 2:
        return fila
    pos = {n: i for i, n in enumerate(nodos)}
    cod = np.array([cats.index(etiquetas[n]) for n in nodos])
    pares = [(pos[u], pos[v]) for u, v in aristas if u in pos and v in pos]
    fila['n_aristas'] = len(pares)

    if len(cats) == 2:
        na, nb = int((cod == 0).sum()), int((cod == 1).sum())
        fila.update(grupo_a=cats[0], grupo_b=cats[1], n_a=na, n_b=nb)
    if len(pares) < 2:
        return fila
    U = np.fromiter((p[0] for p in pares), int, len(pares))
    V = np.fromiter((p[1] for p in pares), int, len(pares))
    k = len(cats)
    r_obs = _p39_asortatividad(cod[U][None, :], cod[V][None, :], k)[0]
    # Redes enormes (corridas largas con miles de agentes): se limita el trabajo a ~P39_MAX_CELDAS
    # (permutaciones x aristas) con un mínimo de 200 permutaciones, y se procesa por bloques para
    # no agotar la memoria. Con decenas de miles de aristas la distribución nula es muy estrecha y
    # 200 permutaciones bastan; el número usado queda registrado en la columna n_perm.
    n_usar = int(min(n_perm, max(200, P39_MAX_CELDAS // len(pares))))
    bloque = max(1, int(2_000_000 // len(pares)))
    r_nulo = []
    for ini in range(0, n_usar, bloque):
        perm = rng.permuted(np.tile(cod, (min(bloque, n_usar - ini), 1)), axis=1)
        r_nulo.append(_p39_asortatividad(perm[:, U], perm[:, V], k))
    r_nulo = np.concatenate(r_nulo)
    r_nulo = r_nulo[~np.isnan(r_nulo)]
    fila['r_obs'] = r_obs
    fila['n_perm'] = n_usar
    if len(r_nulo) and not np.isnan(r_obs):
        mu, de = float(r_nulo.mean()), float(r_nulo.std(ddof=1)) if len(r_nulo) > 1 else np.nan
        fila.update(r_nulo_media=mu, r_nulo_de=de,
                    z=(r_obs - mu) / de if de and de > 0 else np.nan,
                    p_valor=(np.sum(np.abs(r_nulo - mu) >= abs(r_obs - mu)) + 1) / (len(r_nulo) + 1))
    if estratos is not None and not np.isnan(r_obs):
        cods_estr = {}
        estr = np.array([cods_estr.setdefault(estratos.get(n), len(cods_estr)) for n in nodos], dtype=float)
        r_c = []
        for ini in range(0, n_usar, bloque):
            perm = _p39_permutar_en_estratos(cod, estr, min(bloque, n_usar - ini), rng)
            r_c.append(_p39_asortatividad(perm[:, U], perm[:, V], k))
        r_c = np.concatenate(r_c)
        r_c = r_c[~np.isnan(r_c)]
        if len(r_c) > 1:
            mu_c, de_c = float(r_c.mean()), float(r_c.std(ddof=1))
            fila.update(r_nulo_cohorte_media=mu_c, r_nulo_cohorte_de=de_c,
                        p_valor_cohorte=(np.sum(np.abs(r_c - mu_c) >= abs(r_obs - mu_c)) + 1) / (len(r_c) + 1))
    if len(cats) == 2:
        cu, cv = cod[U], cod[V]
        e_aa, e_bb = int(((cu == 0) & (cv == 0)).sum()), int(((cu == 1) & (cv == 1)).sum())
        e_ab = len(pares) - e_aa - e_bb
        fila.update(densidad_a=e_aa / (na * (na - 1) / 2) if na > 1 else np.nan,
                    densidad_b=e_bb / (nb * (nb - 1) / 2) if nb > 1 else np.nan,
                    densidad_cruzada=e_ab / (na * nb) if na and nb else np.nan)
    return fila


_P39_TIPO_COD = {'amigo': 0, 'padre': 2, 'hermano': 3}   # 'examigo_*' -> 1, otros -> -1


def _p39_leer_relaciones(carpeta):
    """Lee relaciones_S*.csv por bloques (en corridas largas pesa varios GB) y devuelve arreglos
    numpy (origen, destino, código de tipo, tick) ordenados por tick, más los hijos nacidos durante
    la corrida por cada padre o madre (aristas 'padre' con tick > 0)."""
    arch = sorted(glob.glob(os.path.join(carpeta, "relaciones_S*.csv")))
    if not arch:
        return None, pd.Series(dtype=float)
    with open(arch[0], encoding='utf-8', errors='replace') as fh:
        enc = fh.readline().strip().split(',')
    c_o = 'source' if 'source' in enc else 'Origen'
    c_d = 'target' if 'target' in enc else 'Destino'
    c_t = 'tick' if 'tick' in enc else 'Tick'
    us, vs, ts, tks, nacs = [], [], [], [], []
    for b in pd.read_csv(arch[0], usecols=[c_o, c_d, 'tipo', c_t], dtype={'tipo': str},
                         chunksize=_P39_TAM_BLOQUE * 5, encoding='utf-8', encoding_errors='replace'):
        b = b.dropna(subset=[c_o, c_d, c_t])
        tipo = b['tipo'].fillna('amigo').str.lower().str.strip()
        cod = tipo.map(_P39_TIPO_COD).fillna(-1).astype(np.int8)
        cod[tipo.str.startswith('examigo').to_numpy()] = 1
        # int32 basta (identificadores y ticks muy por debajo de 2^31) y reduce a la mitad la
        # memoria en las corridas largas, que traen más de 100 millones de eventos.
        u = b[c_o].astype(np.int32).to_numpy()
        v = b[c_d].astype(np.int32).to_numpy()
        tk = b[c_t].astype(np.int32).to_numpy()
        us.append(np.minimum(u, v)); vs.append(np.maximum(u, v)); ts.append(cod.to_numpy()); tks.append(tk)
        es_nac = (cod.to_numpy() == 2) & (tk > 0)
        if es_nac.any():
            nacs.append(pd.Series(u[es_nac]).value_counts())
    if not us:
        return None, pd.Series(dtype=float)
    U, V, T, K = (np.concatenate(x) for x in (us, vs, ts, tks))
    orden = np.argsort(K, kind='stable')
    nacimientos = pd.concat(nacs).groupby(level=0).sum() if nacs else pd.Series(dtype=float)
    return (U[orden], V[orden], T[orden], K[orden]), nacimientos


def _p39_donaciones(carpeta):
    """Energía regalada a menores por (Agente_ID donador, año), leída por bloques."""
    arch = sorted(glob.glob(os.path.join(carpeta, "regalos_menores_S*.csv")))
    if not arch:
        return pd.Series(dtype=float)
    partes = []
    try:
        for b in pd.read_csv(arch[0], usecols=['Tick', 'Donador_ID', 'Cantidad'], chunksize=_P39_TAM_BLOQUE * 5,
                             encoding='utf-8', encoding_errors='replace'):
            b = b.dropna()
            partes.append(b.groupby([b['Donador_ID'].astype(int).rename('Agente_ID'),
                                     (b['Tick'] // P39_DIAS_ANIO).astype(int).rename('periodo')])['Cantidad'].sum())
    except ValueError:
        return pd.Series(dtype=float)
    return pd.concat(partes).groupby(level=[0, 1]).sum() if partes else pd.Series(dtype=float)


def p39_distribucion_necesidades(tray):
    """Reparto del tiempo de viaje entre necesidades, año por año, en una corrida (20261118, petición
    del usuario: 'distribución de búsqueda de necesidades en el tiempo').
    frac_tiempo_<k>: parte del tiempo de viaje de todos los agentes de ese año dirigida a la necesidad k
    (sin_necesidad = viajes sin necesidad activa registrada). frac_agentes_dom_<k>: parte de los
    agentes cuya necesidad con más tiempo ese año fue k. Mide solo tiempo de VIAJE: lo que el agente
    hace al llegar (extraer, comerciar, convivir) no está en trayectos."""
    if tray is None or tray.empty:
        return pd.DataFrame()
    cols = ['nec_' + k for k in _P39_NECESIDADES]
    g = tray.groupby('periodo')
    tot = g[cols + ['peso']].sum()
    d = pd.DataFrame({'anio': tot.index + 1, 'n_agentes': g['Agente_ID'].nunique().to_numpy(),
                      'tiempo_viaje_total': tot['peso'].to_numpy()})
    for k in _P39_NECESIDADES:
        d['frac_tiempo_' + k] = (tot['nec_' + k] / tot['peso']).to_numpy()
    d['frac_tiempo_sin_necesidad'] = (1 - tot[cols].sum(axis=1) / tot['peso']).clip(lower=0).to_numpy()
    con = tray[tray[cols].sum(axis=1) > 0]
    dom = pd.Series(np.array(_P39_NECESIDADES)[con[cols].to_numpy().argmax(axis=1)], index=con.index)
    reparto = pd.crosstab(con['periodo'], dom, normalize='index').reindex(tot.index).fillna(0)
    for k in _P39_NECESIDADES:
        d['frac_agentes_dom_' + k] = reparto[k].to_numpy() if k in reparto.columns else 0.0
    return d.reset_index(drop=True)


def homofilia_corrida(carpeta, n_perm=P39_N_PERM, con_distribucion=False):
    """P39 sobre UNA corrida (su carpeta). Devuelve una fila por (red, patrón, año). Con
    con_distribucion=True devuelve (filas, reparto de necesidades por año de p39_distribucion_necesidades)."""
    vacio = (pd.DataFrame(), pd.DataFrame()) if con_distribucion else pd.DataFrame()
    foto = _p39_leer(carpeta, 'agentes_foto', {'Tick', 'Agente_ID', 'Edad_Anos', 'Factor_tec', 'Nivel_tec', 'Energia'})
    if foto.empty:
        return vacio
    eventos, nacimientos = _p39_leer_relaciones(carpeta)
    if eventos is None:
        return vacio
    foto = foto.dropna(subset=['Tick', 'Agente_ID'])
    foto[['Tick', 'Agente_ID']] = foto[['Tick', 'Agente_ID']].astype(int)
    tray = _p39_trayectos_por_anio(carpeta)
    etiquetas = _p39_etiquetas(foto, nacimientos, tray, _p39_donaciones(carpeta))

    meta = {}
    rj = os.path.join(carpeta, 'resultado.json')
    if os.path.isfile(rj):
        try:
            r = json.load(open(rj, encoding='utf-8'))
            meta = dict(bloque=r.get('bloque'), escenario=r.get('escenario'), edad_inicial=r.get('edad'),
                        semilla=r.get('semilla'), dias=r.get('dias'))
        except Exception:
            pass
    nombre = os.path.basename(os.path.normpath(carpeta))
    rng = np.random.default_rng(int(hashlib.md5(nombre.encode()).hexdigest()[:8], 16))

    vivos_por_tick = foto.groupby('Tick')['Agente_ID'].apply(lambda s: set(s.tolist())).to_dict()
    U, V, TIPO, TK = eventos
    amistad, parentesco = set(), set()
    i = 0
    filas = []
    for T in sorted(vivos_por_tick):
        j = int(np.searchsorted(TK, T, side='right'))
        for u, v, tp in zip(U[i:j].tolist(), V[i:j].tolist(), TIPO[i:j].tolist()):
            if tp == 0:
                amistad.add((u, v))
            elif tp == 1:
                amistad.discard((u, v))
            elif tp >= 2:
                parentesco.add((u, v))
        i = j
        vivos = vivos_por_tick[T]
        for red, aristas in (('amistad', amistad), ('parentesco', parentesco)):
            # Solo aristas entre agentes vivos en este año (las de agentes muertos no cuentan).
            vigentes = [(u, v) for u, v in aristas if u in vivos and v in vivos]
            for patron in P39_PATRONES:
                # Control de edad: azar dentro de la misma cohorte (no aplica a la propia cohorte).
                estr = etiquetas.get('cohorte') if patron != 'cohorte' else None
                f = _p39_medir(vigentes, vivos, etiquetas.get(patron, {}), rng, n_perm, estratos=estr)
                filas.append(dict(carpeta=nombre, **meta, red=red, patron=patron,
                                  anio=T / P39_DIAS_ANIO, tick=T,
                                  n_etiquetados_en_vida=len(etiquetas.get(patron, {})), **f))
    if con_distribucion:
        dist = p39_distribucion_necesidades(tray)
        if len(dist):
            for c, v in reversed(list(dict(carpeta=nombre, **meta).items())):
                dist.insert(0, c, v)
        return pd.DataFrame(filas), dist
    return pd.DataFrame(filas)


def _p39_holm(p):
    """Corrección de Holm sobre un arreglo de p-valores (NaN se conserva)."""
    p = np.asarray(p, float)
    out = np.full_like(p, np.nan)
    ok = ~np.isnan(p)
    if not ok.any():
        return out
    pv = p[ok]
    orden = np.argsort(pv)
    m = len(pv)
    aj = np.maximum.accumulate((m - np.arange(m)) * pv[orden])
    res = np.empty(m)
    res[orden] = np.minimum(aj, 1.0)
    out[ok] = res
    return out


def p39_resumir(df):
    """Tres resúmenes a partir de la tabla por (corrida, red, patrón, año):
      - por_anio: curva en el tiempo por escenario/edad (cuánto se separa la red del azar cada año).
      - por_escenario y global: una sola cifra por corrida (promedio en el tiempo del exceso
        r_obs - r_nulo_media), y prueba de Wilcoxon de una muestra entre corridas (¿el exceso es
        distinto de cero?), con corrección de Holm. Una cifra por corrida evita contar cada año
        como si fuera una observación independiente.
    El bloque de reproducibilidad (D) se excluye: son copias exactas de corridas de A."""
    if df is None or df.empty:
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()
    d = df[~df['bloque'].astype(str).str.startswith('D')].copy()
    d['exceso_r'] = d['r_obs'] - d['r_nulo_media']
    d['exceso_r_cohorte'] = (d['r_obs'] - d['r_nulo_cohorte_media']) if 'r_nulo_cohorte_media' in d.columns else np.nan
    d['homofilia_sig'] = (d['p_valor'] < 0.05) & (d['exceso_r'] > 0)
    d['heterofilia_sig'] = (d['p_valor'] < 0.05) & (d['exceso_r'] < 0)
    medido = d['exceso_r'].notna()

    por_anio = (d[medido].groupby(['escenario', 'edad_inicial', 'red', 'patron', 'anio'])
                .agg(n_corridas=('carpeta', 'nunique'), r_obs_media=('r_obs', 'mean'),
                     r_nulo_media=('r_nulo_media', 'mean'), exceso_r_media=('exceso_r', 'mean'),
                     exceso_r_de=('exceso_r', 'std'), exceso_r_cohorte_media=('exceso_r_cohorte', 'mean'),
                     frac_homofilia_sig=('homofilia_sig', 'mean'),
                     frac_heterofilia_sig=('heterofilia_sig', 'mean')).reset_index())

    por_corrida = (d[medido].groupby(['carpeta', 'escenario', 'edad_inicial', 'red', 'patron'])
                   .agg(exceso_r=('exceso_r', 'mean'), exceso_r_cohorte=('exceso_r_cohorte', 'mean'),
                        anios_medidos=('anio', 'size'),
                        frac_anios_homofilia_sig=('homofilia_sig', 'mean')).reset_index())

    def _probar_col(g, col, suf):
        x = g[col].dropna().to_numpy()
        p = np.nan
        if len(x) >= 6 and np.any(x != 0):
            try:
                p = stats.wilcoxon(x).pvalue
            except Exception:
                p = np.nan
        return {f'n_corridas{suf}': len(x), f'exceso_r_mediana{suf}': np.median(x) if len(x) else np.nan,
                f'exceso_r_media{suf}': x.mean() if len(x) else np.nan,
                f'frac_corridas_exceso_positivo{suf}': (x > 0).mean() if len(x) else np.nan,
                f'p_wilcoxon{suf}': p}

    def _probar(g):
        # Sin sufijo: contra el azar libre. Sufijo _cohorte: contra el azar dentro de la misma
        # cohorte de nacimiento (control de edad; vacío para el patrón 'cohorte').
        return pd.Series({**_probar_col(g, 'exceso_r', ''), **_probar_col(g, 'exceso_r_cohorte', '_cohorte')})

    por_escenario = (por_corrida.groupby(['escenario', 'edad_inicial', 'red', 'patron'])
                     .apply(_probar, include_groups=False).reset_index())
    glob_ = por_corrida.groupby(['red', 'patron']).apply(_probar, include_groups=False).reset_index()
    for t in (por_escenario, glob_):
        for suf in ('', '_cohorte'):
            t[f'p_holm{suf}'] = _p39_holm(t[f'p_wilcoxon{suf}'])
            t[f'lectura{suf}'] = np.where(t[f'p_holm{suf}'] < 0.05,
                                          np.where(t[f'exceso_r_mediana{suf}'] > 0, 'homofilia', 'heterofilia'),
                                          np.where(t[f'p_wilcoxon{suf}'].isna(), 'sin dato', 'no distinguible del azar'))
    return por_anio, por_escenario, glob_


def _p39_trabajo(args):
    carpeta, n_perm = args
    try:
        return homofilia_corrida(carpeta, n_perm, con_distribucion=True)
    except Exception as e:
        return pd.DataFrame([dict(carpeta=os.path.basename(carpeta), error=str(e))]), pd.DataFrame()


def p39_homofilia_lote(raiz, n_proc=None, n_perm=P39_N_PERM, salida=None, limite=None):
    """Corre P39 sobre todas las corridas bajo `raiz` (<raiz>/<bloque>/<corrida>/resultado.json),
    una corrida por proceso, y escribe las tablas en <raiz>/_posproceso/P39_homofilia/."""
    from multiprocessing import Pool
    carpetas = sorted(os.path.dirname(p) for p in glob.glob(os.path.join(raiz, '*', '*', 'resultado.json')))
    if limite:
        carpetas = carpetas[:limite]
    salida = salida or os.path.join(raiz, '_posproceso', 'P39_homofilia')
    os.makedirs(salida, exist_ok=True)
    n_proc = n_proc or max(1, (os.cpu_count() or 2) - 1)

    # Corridas grandes (las largas de 20,000 días: relaciones de varios GB) se procesan aparte con
    # pocos procesos a la vez, para no agotar la memoria (cada una ocupa del orden de 2-4 GB).
    def _peso(c):
        a = glob.glob(os.path.join(c, 'relaciones_S*.csv'))
        return os.path.getsize(a[0]) if a else 0
    grandes = [c for c in carpetas if _peso(c) > P39_UMBRAL_GRANDE_BYTES]
    normales = [c for c in carpetas if c not in set(grandes)]
    print(f"P39 homofilia: {len(carpetas)} corridas ({len(normales)} normales con {n_proc} procesos, "
          f"{len(grandes)} grandes con {min(n_proc, P39_PROCESOS_GRANDES)}), hasta {n_perm} permutaciones por medición")
    partes, dists = [], []
    for grupo, procesos in ((normales, n_proc), (grandes, min(n_proc, P39_PROCESOS_GRANDES))):
        if not grupo:
            continue
        with Pool(procesos) as pool:
            for r, d in tqdm(pool.imap_unordered(_p39_trabajo, [(c, n_perm) for c in grupo]),
                             total=len(grupo), desc="P39 homofilia", unit="corrida"):
                partes.append(r)
                dists.append(d)
    df = pd.concat([p for p in partes if p is not None and len(p)], ignore_index=True) if partes else pd.DataFrame()
    dist = pd.concat([d for d in dists if d is not None and len(d)], ignore_index=True) if dists else pd.DataFrame()
    errores = df[df['error'].notna()] if 'error' in df.columns else pd.DataFrame()
    if len(errores):
        errores[['carpeta', 'error']].to_csv(os.path.join(salida, 'P39_errores.csv'), index=False, encoding='utf-8-sig')
        print(f"   ⚠️  {len(errores)} corridas con error (ver P39_errores.csv)")
        df = df[df['error'].isna()].drop(columns='error')
    p39_escribir(df, salida, dist)
    return df


def p39_escribir_distribucion(dist, salida):
    """Reparto del tiempo de viaje entre necesidades: tabla por corrida y año, y promedio entre
    corridas por escenario, edad inicial y año (sin el bloque D de reproducibilidad)."""
    if dist is None or dist.empty:
        return
    dist.to_csv(os.path.join(salida, 'P39_necesidades_por_corrida_anio.csv'), index=False, encoding='utf-8-sig')
    d = dist[~dist['bloque'].astype(str).str.startswith('D')] if 'bloque' in dist.columns else dist
    fr = [c for c in d.columns if c.startswith('frac_')]
    claves = [c for c in ('escenario', 'edad_inicial', 'dias', 'anio') if c in d.columns]
    res = d.groupby(claves)[fr].mean().add_suffix('_media')
    res.insert(0, 'n_corridas', d.groupby(claves).size())
    res.reset_index().to_csv(os.path.join(salida, 'P39_necesidades_resumen_por_escenario_anio.csv'),
                             index=False, encoding='utf-8-sig')


def p39_escribir(df, salida, dist=None):
    """Escribe la tabla detallada, los tres resúmenes y un LEEME con el significado de cada columna."""
    os.makedirs(salida, exist_ok=True)
    # Las salidas nuevas reemplazan a las viejas: se borran antes los P39_* de esta carpeta, para
    # que no quede ningún archivo de una versión anterior (p. ej. P39_errores.csv de otra corrida).
    for viejo in glob.glob(os.path.join(salida, 'P39_*')):
        if os.path.isfile(viejo):
            os.remove(viejo)
    p39_escribir_distribucion(dist, salida)
    por_anio, por_escenario, glob_ = p39_resumir(df)
    df.to_csv(os.path.join(salida, 'P39_por_corrida_red_patron_anio.csv'), index=False, encoding='utf-8-sig')
    por_anio.to_csv(os.path.join(salida, 'P39_resumen_por_anio.csv'), index=False, encoding='utf-8-sig')
    por_escenario.to_csv(os.path.join(salida, 'P39_resumen_por_escenario.csv'), index=False, encoding='utf-8-sig')
    glob_.to_csv(os.path.join(salida, 'P39_resumen_global.csv'), index=False, encoding='utf-8-sig')
    with open(os.path.join(salida, 'P39_LEEME.txt'), 'w', encoding='utf-8') as f:
        f.write("P39: homofilia por patrón de comportamiento (¿los parecidos terminan conectados entre sí?)\n\n")
        f.write("Patrones (etiqueta de 'la mayor parte de su vida'):\n")
        for k, v in P39_PATRONES.items():
            f.write(f"  {k}: {v}\n")
        f.write("\nRedes, medidas por separado cada año simulado: 'amistad' (vínculos vigentes, sin amistades ya rotas) "
                "y 'parentesco' (padre/hijo y hermanos). Solo agentes vivos en ese año.\n\n")
        f.write("Columnas principales:\n"
                "  r_obs: asortatividad observada (-1 a 1; positiva = los iguales se conectan entre sí).\n"
                f"  r_nulo_media, r_nulo_de: media y desviación de la asortatividad al revolver {P39_N_PERM} veces las "
                "etiquetas entre los mismos agentes vivos (lo que daría el puro azar).\n"
                "  exceso_r: r_obs - r_nulo_media.\n"
                "  r_nulo_cohorte_media, p_valor_cohorte, exceso_r_cohorte, lectura_cohorte: lo mismo, pero con el azar "
                "revolviendo etiquetas SOLO entre agentes de la misma cohorte de nacimiento (control de edad). Si la "
                "homofilia sobrevive aquí, no es la edad disfrazada. Vacío para el patrón 'cohorte'.\n"
                "  p_valor: qué tan raro es r_obs bajo el azar (dos colas).\n"
                "  densidad_a/_b/_cruzada: fracción de pares posibles conectados dentro de cada grupo y entre grupos "
                "(solo patrones de dos categorías).\n"
                "  frac_homofilia_sig: fracción de corridas con p<0.05 y exceso positivo en ese año.\n"
                "  p_wilcoxon / p_holm: prueba entre corridas de que el exceso promedio de cada corrida es distinto de "
                "cero, corregida por Holm. 'lectura' resume el resultado.\n\n"
                "Reparto de necesidades (P39_necesidades_*.csv): frac_tiempo_<necesidad> = parte del tiempo de "
                "viaje de todos los agentes del año dirigida a esa necesidad; frac_agentes_dom_<necesidad> = parte "
                "de los agentes cuya necesidad con más tiempo ese año fue esa. Solo cuenta tiempo de VIAJE, no lo "
                "que el agente hace al llegar. Social casi nunca aparece como activa porque en el simulador se "
                "satisface de paso en los encuentros, antes de que le toque su turno en la jerarquía.\n\n"
                "Advertencias: la amistad nace de encuentros frecuentes, sin regla de parecido, así que la homofilia "
                "es por coincidencia de lugares, no por preferencia. La etiqueta de vida usa información futura. "
                "Comparar cada patrón contra 'cohorte' para descartar que sea efecto de la edad. "
                "El bloque D (reproducibilidad) se excluye de los resúmenes.\n")
    print(f"   → {salida}")
    return por_anio, por_escenario, glob_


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
        # 20261014: la normalización de columnas las pasa a minúsculas ('pob_0_1'); se comparan sin importar mayúsculas
        _mapa_cols = {str(c).lower(): c for c in df_exposicion.columns}
        if all(c.lower() in _mapa_cols for c in cols_pob):
            agente_dias = [float(pd.to_numeric(df_exposicion[_mapa_cols[c.lower()]], errors='coerce').sum()) for c in cols_pob]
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
        # 20261014 (inconsistencia hallada al revisar las 8 corridas de línea base): las dos columnas NO cubren la misma ventana.
        # `Nacimientos_30ticks` cuenta los nacimientos de una ventana de 30 ticks por cada registro (un MUESTREO: el registro
        # es cada 50 ticks), pero `Muertos_30ticks` acumula las defunciones de TODO el intervalo entre registros (suma = total
        # de `muertes`: cobertura 100%). Tratar ambas como ventanas de 30 ticks sobreestimaba la mortalidad 50/30 = 1.67 veces
        # (crecimiento natural negativo con población creciente). Ahora cada tasa usa su propia ventana.
        paso = float(grp['Tick'].diff().median()) if 'Tick' in grp.columns and len(grp) > 1 else 30.0
        if not np.isfinite(paso) or paso <= 0:
            paso = 30.0
        nacimientos   = grp[col_nac].sum()
        defunciones   = grp[col_mue].sum()
        personas_anio_nac = (grp[col_pob] * (min(30.0, paso) / 365.0)).sum()   # ventana muestreada de 30 ticks
        personas_anio     = (grp[col_pob] * (paso / 365.0)).sum()              # intervalo completo entre registros
        ticks_obs     = grp['Tick'].max() if 'Tick' in grp.columns else np.nan

        if personas_anio <= 0:
            continue

        natalidad  = nacimientos  * 1000.0 / personas_anio_nac if personas_anio_nac > 0 else np.nan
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
            # 20261014: solo los vínculos VIGENTES (no todo el historial de eventos) y, si la red es grande, una
            # muestra de los 300 agentes con más vínculos; kamada-kawai (cúbico) se sustituye por spring con pocas
            # iteraciones (en una corrida de 20,000 días el dibujo anterior tardaba horas y ocupaba 6.8 GB).
            edge_attrs = _aristas_vigentes(df_s)
            G = nx.MultiGraph()
            G.add_edges_from(edge_attrs.keys())
            if G.number_of_nodes() == 0:
                continue
            n_total_nodos = G.number_of_nodes()
            nota_muestra = ''
            if n_total_nodos > 400:
                grado = dict(G.degree())
                top = set(sorted(grado, key=grado.get, reverse=True)[:300])
                G = G.subgraph(top).copy()
                edge_attrs = {k: v for k, v in edge_attrs.items() if k[0] in top and k[1] in top}
                nota_muestra = f' (muestra de los 300 agentes con más vínculos de {n_total_nodos})'

            # Layout — spring (con pocas iteraciones si la red es grande)
            n_nodes = G.number_of_nodes()
            if n_nodes <= 150:
                pos = nx.spring_layout(G, seed=42, k=1.5 / max(1, n_nodes ** 0.5))
            else:
                pos = nx.spring_layout(G, seed=42, iterations=40)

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
                f'{n_nodes} agentes · {G.number_of_edges()} vínculos{nota_muestra}',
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

# ======================================================================
# SECCIÓN 6-bis (20261014): DIAGNÓSTICO DEL DISEÑO DE TECNOLOGÍA, MERCADO Y COSECHA
# Registros que lee (los escribe el simulador del 10 al 14 de octubre de 2026, uno por corrida, SIN normalizar columnas):
#   datos_simulacion, muertes, factor_tecnologico, capacidad_carga, mercado_seguridad, adopciones_tecnologia,
#   diagnostico_cosecha. Funciona sobre una carpeta de UNA corrida o sobre una carpeta con VARIAS corridas en subcarpetas
#   y es ligero (no carga relaciones, cambios_energia ni parches_transito): sirve para corridas de 20,000 días.
# Uso:  python 20260721_maslow_analytics_integrado.py --diagnostico --path <carpeta>
# ======================================================================
_REGISTROS_DIAGNOSTICO = ['datos_simulacion', 'muertes', 'factor_tecnologico', 'capacidad_carga',
                          'mercado_seguridad', 'adopciones_tecnologia', 'diagnostico_cosecha']
_PALETA_DIAG = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4', '#008300', '#4a3aa7', '#e34948']
_ESTILOS_DIAG = ['-', '--', '-.', ':']
_P_RENOVABLES = 90      # parches renovables (para la reposición logística teórica 4·g·P·s·(1−s), con g = 1)


def _encontrar_corridas(ruta):
    """{etiqueta: carpeta} de las corridas bajo `ruta` (la propia carpeta si trae datos_simulacion_S*.csv)."""
    ruta = os.path.abspath(ruta)
    if glob.glob(os.path.join(ruta, 'datos_simulacion_S*.csv')):
        return {os.path.basename(ruta): ruta}
    corridas = {}
    for dp, dn, fn in os.walk(ruta):
        # No entrar a carpetas derivadas (_posproceso, _analisis*): _analisis_preguntas_1_20 trae
        # copias idénticas de 539 corridas de G y H, que se contarían dos veces (verificado 20261118).
        dn[:] = [d for d in dn if not d.startswith('_')]
        if any(f.startswith('datos_simulacion_S') and f.endswith('.csv') for f in fn):
            corridas[os.path.relpath(dp, ruta).replace('\\', '/')] = dp
    return dict(sorted(corridas.items()))


def cargar_registros_diagnostico(ruta):
    """Devuelve (corridas, datos) con datos[prefijo][etiqueta] = DataFrame (columnas tal como las escribe el simulador)."""
    corridas = _encontrar_corridas(ruta)
    datos = {p: {} for p in _REGISTROS_DIAGNOSTICO}
    for etiqueta, carpeta in corridas.items():
        for p in _REGISTROS_DIAGNOSTICO:
            arch = sorted(glob.glob(os.path.join(carpeta, f'{p}_S*.csv')))
            if not arch:
                continue
            try:
                datos[p][etiqueta] = pd.read_csv(arch[0], comment='#')
            except Exception as e:
                print(f"  ⚠️  {etiqueta}: no se pudo leer {p}: {e}")
    return corridas, datos


def _tick_colapso_seguridad(df, umbral=5.0, desde=2000):
    """Primer tick (después de `desde`) en que la media móvil de 10 registros de la seguridad media baja de `umbral`."""
    if df is None or 'Seguridad_avg' not in df.columns or 'Tick' not in df.columns:
        return None
    s = df.set_index('Tick')['Seguridad_avg'].rolling(10).mean()
    t = s[(s < umbral) & (s.index > desde)]
    return int(t.index[0]) if len(t) else None


def _media_ventana(df, col, desde, hasta=None):
    if df is None or col not in df.columns or 'Tick' not in df.columns:
        return np.nan
    w = df[(df['Tick'] >= desde) & ((df['Tick'] <= hasta) if hasta is not None else True)]
    return float(w[col].mean()) if len(w) else np.nan


def resumen_diagnostico_por_corrida(corridas, datos):
    """Tabla con una fila por corrida: población, colapso de seguridad, tecnología, capacidad de carga, mercado y cosecha."""
    filas = []
    for et in corridas:
        d = datos['datos_simulacion'].get(et)
        if d is None or d.empty:
            continue
        f = {'Corrida': et, 'Ticks': int(d['Tick'].max())}
        f['Poblacion_final'] = int(d['Poblacion_Total'].iloc[-1]) if 'Poblacion_Total' in d.columns else np.nan
        ult = max(0, f['Ticks'] - 5000)
        f['Pob_media_ultimos_5000'] = _media_ventana(d, 'Poblacion_Total', ult)
        tc = _tick_colapso_seguridad(d)
        f['Tick_colapso_seguridad'] = tc
        if tc is not None:
            f['Seguridad_antes'] = _media_ventana(d, 'Seguridad_avg', max(2000, tc - 2500), tc - 1000)
            f['Seguridad_despues'] = _media_ventana(d, 'Seguridad_avg', tc + 1000, tc + 3000)
            f['Pob_en_colapso'] = _media_ventana(d, 'Poblacion_Total', tc - 250, tc + 250)
        f['Energia_media_final'] = float(d['Energía_avg'].iloc[-1]) if 'Energía_avg' in d.columns else np.nan
        ft = datos['factor_tecnologico'].get(et)
        if ft is not None and not ft.empty:
            u = ft.iloc[-1]
            f['Era_final'] = int(u.get('Era_global', np.nan)) if pd.notna(u.get('Era_global', np.nan)) else np.nan
            f['Tau_medio_final'] = u.get('Tau_medio', np.nan)
            f['Tau_max_final'] = u.get('Tau_max', np.nan)
        cc = datos['capacidad_carga'].get(et)
        if cc is not None and not cc.empty:
            w = cc[cc['Tick'] > max(0, f['Ticks'] - 5000)]
            if 'N_estrella_efectiva' in w.columns:
                f['N_estrella_efectiva_media'] = float(w['N_estrella_efectiva'].mean())
                f['N_sobre_Nef_media'] = float((w['N'] / w['N_estrella_efectiva'].replace(0, np.nan)).mean())
            if 'Progreso_real' in w.columns:
                f['Progreso_real_T_sobre_costo'] = float(w['Progreso_real'].mean())
            if 'Umbral_energia_medio' in w.columns:
                f['Umbral_energia_medio_final'] = float(cc['Umbral_energia_medio'].iloc[-1])
        mk = datos['mercado_seguridad'].get(et)
        if mk is not None and not mk.empty and 'Ventas_acum' in mk.columns:
            f['Ventas_totales'] = int(mk['Ventas_acum'].iloc[-1])
            antes = mk[mk['Tick'] <= max(0, f['Ticks'] - 5000)]
            f['Ventas_ultimos_5000'] = int(mk['Ventas_acum'].iloc[-1] - (antes['Ventas_acum'].iloc[-1] if len(antes) else 0))
        mu = datos['muertes'].get(et)
        if mu is not None and not mu.empty and 'Causa' in mu.columns:
            f['Muertes_totales'] = len(mu)
            f['Muertes_falta_energia'] = int((mu['Causa'] == 'falta de energía').sum())
        dc = datos['diagnostico_cosecha'].get(et)
        if dc is not None and not dc.empty:
            w = dc[dc['Tick'] > dc['Tick'].max() - 1500]
            s = float(w['Stock_renov_medio_frac'].mean())
            f['Stock_renovables_medio_final'] = s
            cosecha = float((w['Ren_extracciones_dia'] * w['Ren_unidades_por_extraccion']).mean())
            f['Cosecha_unid_dia_final'] = cosecha
            f['Reposicion_teorica_unid_dia'] = 4.0 * _P_RENOVABLES * s * (1.0 - s)
            f['Cosecha_sobre_reposicion'] = cosecha / f['Reposicion_teorica_unid_dia'] if f['Reposicion_teorica_unid_dia'] > 0 else np.nan
            f['Unidades_por_extraccion_final'] = float(w['Ren_unidades_por_extraccion'].mean())
            f['Frac_agentes_necesidad_energia'] = float(w['Necesidad_Energy_frac'].mean())
        filas.append(f)
    return pd.DataFrame(filas)


def alertas_diagnostico(corridas, datos, resumen):
    """Chequeos automáticos de posibles fallos o rarezas en los registros nuevos."""
    al = []

    def a(et, tipo, detalle):
        al.append({'Corrida': et, 'Alerta': tipo, 'Detalle': detalle})

    for et in corridas:
        d = datos['datos_simulacion'].get(et)
        if d is None or d.empty:
            a(et, 'sin_datos', 'No se encontró datos_simulacion_S*.csv')
            continue
        if d['Tick'].duplicated().any():
            a(et, 'ticks_duplicados', f"{int(d['Tick'].duplicated().sum())} ticks repetidos (¿proceso clonado?)")
        if not d['Tick'].is_monotonic_increasing:
            a(et, 'ticks_no_monotonos', 'La serie de ticks no es creciente')
        mu = datos['muertes'].get(et)
        if 'Energía_avg' in d.columns and float(d['Energía_avg'].max()) > 9e15:
            a(et, 'precision_numerica', 'Energía media por encima de 9e15: restar 0.05 ya no cambia el número en coma flotante')
        mk = datos['mercado_seguridad'].get(et)
        if mk is not None and not mk.empty and {'Precio_max', 'Costo_sistema'}.issubset(mk.columns):
            if ((mk['Precio_max'] >= 1e12 - 1) & (mk['Costo_sistema'] > 1e12)).any():
                a(et, 'tope_de_precio', 'El precio máximo quedó clavado en 1e12 con un costo del sistema mayor (tope numérico antiguo)')
        dc = datos['diagnostico_cosecha'].get(et)
        if dc is not None and not dc.empty:
            if (dc['Stock_renov_medio_frac'].iloc[-30:].mean() < 0.2):
                a(et, 'renovables_agotados', f"Stock medio de renovables {dc['Stock_renov_medio_frac'].iloc[-30:].mean():.2f} de la capacidad al final")
        r = resumen[resumen['Corrida'] == et]
        if len(r):
            r = r.iloc[0]
            if pd.notna(r.get('Tick_colapso_seguridad', np.nan)):
                a(et, 'colapso_de_seguridad', f"Seguridad media < 5 desde el día {int(r['Tick_colapso_seguridad'])}")
            if pd.notna(r.get('Ventas_ultimos_5000', np.nan)) and r['Ticks'] > 6000 and r['Ventas_ultimos_5000'] < 50:
                a(et, 'mercado_inactivo', f"Solo {int(r['Ventas_ultimos_5000'])} ventas en los últimos 5,000 días")
    return pd.DataFrame(al, columns=['Corrida', 'Alerta', 'Detalle'])  # con encabezados aunque no haya alertas


def _serie_por_corrida(ax, serie_por_corrida, ylabel, escala='lineal'):
    for i, (et, (x, y)) in enumerate(serie_por_corrida.items()):
        ax.plot(x, y, color=_PALETA_DIAG[i % len(_PALETA_DIAG)], ls=_ESTILOS_DIAG[(i // len(_PALETA_DIAG)) % len(_ESTILOS_DIAG)],
                lw=1.8, label=et)
    ax.set_ylabel(ylabel)
    ax.grid(axis='y', alpha=0.3)
    if escala == 'log':
        ax.set_yscale('log')


def graficos_diagnostico(corridas, datos):
    """Cuatro figuras: población y seguridad; cosecha de renovables; capacidad de carga y umbrales; tecnología y mercado."""
    et_all = list(corridas)
    if not et_all:
        return
    # 1. Población y seguridad
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11.5, 8), sharex=True)
    _serie_por_corrida(a1, {e: (d['Tick'], d['Poblacion_Total']) for e, d in datos['datos_simulacion'].items() if 'Poblacion_Total' in d.columns},
                       'Población (agentes vivos)')
    _serie_por_corrida(a2, {e: (d['Tick'], d['Seguridad_avg']) for e, d in datos['datos_simulacion'].items() if 'Seguridad_avg' in d.columns},
                       'Seguridad media por agente')
    a2.set_xlabel('Días de simulación')
    a1.legend(fontsize=8, ncol=2, frameon=False)
    fig.suptitle('Diagnóstico: población y seguridad media', fontweight='bold')
    guardar_grafica(fig, 'DIAG_poblacion_seguridad.png')
    # 2. Cosecha de renovables
    dcs = datos['diagnostico_cosecha']
    if dcs:
        fig, ax = plt.subplots(2, 2, figsize=(13, 8.5), sharex=True)
        _serie_por_corrida(ax[0][0], {e: (d['Tick'], d['Stock_renov_medio_frac']) for e, d in dcs.items()}, 'Stock medio de los renovables (fracción de K)')
        _serie_por_corrida(ax[0][1], {e: (d['Tick'], d['Ren_unidades_por_extraccion']) for e, d in dcs.items()}, 'Unidades por extracción')
        _serie_por_corrida(ax[1][0], {e: (d['Tick'], d['Ren_extracciones_dia'] * d['Ren_unidades_por_extraccion']) for e, d in dcs.items()},
                           'Cosecha de renovables (unidades por día)')
        _serie_por_corrida(ax[1][1], {e: (d['Tick'], d['Necesidad_Energy_frac']) for e, d in dcs.items()}, 'Fracción de agentes con la energía como necesidad')
        ax[1][0].set_xlabel('Días de simulación'); ax[1][1].set_xlabel('Días de simulación')
        ax[0][0].legend(fontsize=7, frameon=False)
        fig.suptitle('Diagnóstico: agotamiento de los parches renovables', fontweight='bold')
        guardar_grafica(fig, 'DIAG_cosecha_renovables.png')
    # 3. Capacidad de carga y umbrales
    ccs = datos['capacidad_carga']
    if ccs:
        fig, ax = plt.subplots(1, 2, figsize=(13, 5))
        _serie_por_corrida(ax[0], {e: (d['Tick'], d['N'] / d['N_estrella_efectiva'].replace(0, np.nan)) for e, d in ccs.items()
                                   if 'N_estrella_efectiva' in d.columns}, 'N ÷ capacidad de carga efectiva')
        _serie_por_corrida(ax[1], {e: (d['Tick'], d['Umbral_energia_medio']) for e, d in ccs.items() if 'Umbral_energia_medio' in d.columns},
                           'Umbral de energía medio')
        for x in ax:
            x.set_xlabel('Días de simulación')
        ax[0].legend(fontsize=7, frameon=False)
        fig.suptitle('Diagnóstico: capacidad de carga efectiva y umbrales', fontweight='bold')
        guardar_grafica(fig, 'DIAG_capacidad_carga.png')
    # 4. Tecnología y mercado
    fts, mks = datos['factor_tecnologico'], datos['mercado_seguridad']
    if fts or mks:
        fig, ax = plt.subplots(1, 3, figsize=(16, 5))
        _serie_por_corrida(ax[0], {e: (d['Tick'], d['Tau_medio']) for e, d in fts.items() if 'Tau_medio' in d.columns}, 'τ medio de los parches no renovables')
        _serie_por_corrida(ax[1], {e: (d['Tick'], d['Progreso_real']) for e, d in ccs.items() if 'Progreso_real' in d.columns},
                           'Progreso real: T ÷ costo pagado')
        _serie_por_corrida(ax[2], {e: (d['Tick'], d['Ventas_acum']) for e, d in mks.items() if 'Ventas_acum' in d.columns}, 'Ventas acumuladas de seguridad')
        for x in ax:
            x.set_xlabel('Días de simulación')
        ax[0].legend(fontsize=7, frameon=False)
        fig.suptitle('Diagnóstico: tecnología, progreso real y mercado', fontweight='bold')
        guardar_grafica(fig, 'DIAG_tecnologia_mercado.png')


def _registrar_hallazgos_diagnostico(resumen, alertas, resultados):
    if resumen.empty:
        return
    n = len(resumen)
    col = resumen['Tick_colapso_seguridad'].dropna() if 'Tick_colapso_seguridad' in resumen.columns else pd.Series(dtype=float)
    agregar_resultado(resultados, 'T1', '¿La seguridad media colapsa en la corrida?',
                      f"{len(col)} de {n} corridas con seguridad media < 5 sostenida; día del colapso: "
                      + (', '.join(f"{int(x)}" for x in col) if len(col) else 'ninguno'), len(col), 'corridas')
    if 'Stock_renovables_medio_final' in resumen.columns:
        s = resumen['Stock_renovables_medio_final'].dropna()
        if len(s):
            agregar_resultado(resultados, 'T2', '¿Se agotan los parches renovables?',
                              f"Stock medio final de renovables entre {s.min():.2f} y {s.max():.2f} de la capacidad; cosecha ÷ reposición teórica "
                              f"entre {resumen['Cosecha_sobre_reposicion'].min():.2f} y {resumen['Cosecha_sobre_reposicion'].max():.2f}",
                              float(s.mean()), 'fracción de K')
    if 'N_sobre_Nef_media' in resumen.columns:
        r = resumen['N_sobre_Nef_media'].dropna()
        if len(r):
            agregar_resultado(resultados, 'T3', '¿Qué tan cerca está la población de la capacidad de carga efectiva?',
                              f"N ÷ N*ef medio de los últimos 5,000 días entre {r.min():.2f} y {r.max():.2f}", float(r.mean()), 'razón')
    if 'Tau_medio_final' in resumen.columns:
        t = resumen['Tau_medio_final'].dropna()
        if len(t):
            agregar_resultado(resultados, 'T4', '¿Cuánto crece la tecnología (τ)?',
                              f"τ medio final entre {t.min():.2f} y {t.max():.2f}", float(t.mean()), 'τ')
    if 'Ventas_ultimos_5000' in resumen.columns:
        v = resumen['Ventas_ultimos_5000'].dropna()
        if len(v):
            agregar_resultado(resultados, 'T5', '¿Sigue activo el mercado de seguridad?',
                              f"Ventas en los últimos 5,000 días entre {int(v.min())} y {int(v.max())}", float(v.mean()), 'ventas')
    agregar_resultado(resultados, 'T6', 'Alertas automáticas sobre los registros', f"{len(alertas)} alertas", len(alertas), 'alertas')


def analizar_diseno_nuevo(directorio, resultados, guardar_tablas=True):
    """Ejecuta el diagnóstico sobre `directorio` y agrega hallazgos T1-T6 a `resultados`. Devuelve (resumen, alertas)."""
    print("─" * 50)
    print("DIAGNÓSTICO: tecnología, mercado, capacidad de carga y cosecha")
    corridas, datos = cargar_registros_diagnostico(directorio)
    if not corridas:
        print("   Sin registros del diseño nuevo en esta carpeta.")
        return pd.DataFrame(), pd.DataFrame()
    resumen = resumen_diagnostico_por_corrida(corridas, datos)
    alertas = alertas_diagnostico(corridas, datos, resumen)
    if guardar_tablas:
        resumen.to_csv(f"diagnostico_resumen_{TIMESTAMP}.csv", index=False, encoding='utf-8-sig')
        alertas.to_csv(f"diagnostico_alertas_{TIMESTAMP}.csv", index=False, encoding='utf-8-sig')
        print(f"   → diagnostico_resumen_{TIMESTAMP}.csv · diagnostico_alertas_{TIMESTAMP}.csv")
    try:
        graficos_diagnostico(corridas, datos)
    except Exception as e:
        print(f"  ⚠️  Gráficos de diagnóstico: {e}")
    _registrar_hallazgos_diagnostico(resumen, alertas, resultados)
    if not alertas.empty:
        print(alertas.to_string(index=False))
    return resumen, alertas


def main_diagnostico(directorio='.'):
    """Modo ligero: solo el diagnóstico del diseño nuevo, sobre una carpeta de una corrida o de varias corridas."""
    print("\n" + "=" * 70)
    print("  DIAGNÓSTICO LIGERO — TECNOLOGÍA, MERCADO, CAPACIDAD DE CARGA Y COSECHA")
    print("=" * 70)
    resultados = []
    resumen, alertas = analizar_diseno_nuevo(directorio, resultados)
    generar_reporte_csv(resultados)
    with open(f"diagnostico_reporte_{TIMESTAMP}.txt", 'w', encoding='utf-8') as f:
        f.write("DIAGNÓSTICO LIGERO — " + TIMESTAMP + "\n\n")
        f.write(resumen.to_string(index=False) if not resumen.empty else "Sin corridas.")
        f.write("\n\nALERTAS\n")
        f.write(alertas.to_string(index=False) if not alertas.empty else "Ninguna.")
        f.write("\n\nHALLAZGOS\n")
        for r in resultados:
            f.write(f"{r['Pregunta_ID']}: {r['Pregunta']} -> {r['Hallazgo']}\n")
    print(f"  ✓ diagnostico_reporte_{TIMESTAMP}.txt")


# ======================================================================
# POSPROCESO OFAT: verificación, consolidación, reproducibilidad, diagnóstico
# ligero por bloque y comparación Mann-Whitney/Holm contra la línea base.
#
# 20261026 (petición del usuario): "todo proceso de análisis debe estar en
# el analytics" -- reemplaza a OFAT_posproceso.py y al script suelto
# ofat_comparaciones.py (y generaliza efecto_hacinamiento_E11_vs_E1.py: la
# comparación ya no se limita a población, también compara Seguridad_avg/
# Social_avg reales para cualquier escenario, no solo E11 vs E1).
# ======================================================================

def _ofat_md5(ruta):
    h = hashlib.md5()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def _ofat_huella_corrida(carpeta):
    out = {}
    for pref in ("datos_simulacion", "muertes", "mercado_seguridad"):
        a = glob.glob(os.path.join(carpeta, f"{pref}_S*.csv"))
        out[pref] = _ofat_md5(a[0]) if a else None
    return out


def _ofat_carpetas_bloque(raiz):
    """{bloque interno: carpeta} de un lote OFAT. El bloque interno ('A_principal', 'E_largas',
    'D_reproducibilidad', ...) se lee de resultado.json y no del nombre de la carpeta, porque las
    carpetas se renombraron después del lote (20261118: 'A_principal' pasó a 'A_E1-E7_principal',
    'E_largas' a 'E_E1 y E7 a 20,000 días_largas', etc.). Se omiten carpetas que empiezan con '_'
    (_posproceso, _analisis, _analisis_preguntas_1_20: esta última trae COPIAS de corridas de G y H)."""
    mapa = {}
    for d in sorted(os.listdir(raiz)):
        c = os.path.join(raiz, d)
        if d.startswith('_') or not os.path.isdir(c):
            continue
        for rj in glob.glob(os.path.join(c, "*", "resultado.json")):
            try:
                b = json.load(open(rj, encoding="utf-8")).get("bloque")
            except Exception:
                continue
            if b:
                mapa[b] = c
                break
    return mapa


def ofat_consolidar(raiz):
    """Una fila por corrida bajo `raiz` (recorre <raiz>/<bloque>/<carpeta>/resultado.json).
    La mayoría de las variables ya vienen calculadas en resultado.json (población, muertes,
    nacimientos, Gini, autorrealizados, desigualdad relacional, seguridad/social/estima
    promedio, ventas del mercado); de ahí se toman directo, sin reabrir CSVs. Solo dos cosas
    no están en resultado.json y sí requieren leer un CSV: el tick de colapso de seguridad
    (serie completa en datos_simulacion) y la esperanza de vida (edad al morir, en muertes_S*)."""
    filas = []
    for rj in glob.glob(os.path.join(raiz, "*", "*", "resultado.json")):
        carpeta = os.path.dirname(rj)
        if os.path.basename(os.path.dirname(carpeta)).startswith('_'):
            continue   # _analisis*, _posproceso: copias o derivados, no corridas del lote
        r = json.load(open(rj, encoding="utf-8"))
        # Bloque interno desde resultado.json (las carpetas se renombraron; ver _ofat_carpetas_bloque).
        bloque = r.get("bloque") or os.path.basename(os.path.dirname(carpeta))
        f = dict(
            bloque=bloque, carpeta=os.path.basename(carpeta), escenario=r.get("escenario"),
            edad=r.get("edad"), semilla=r.get("semilla"), dias=r.get("dias"),
            poblacion_final=r.get("poblacion_final"), poblacion_maxima=r.get("poblacion_maxima_historico"),
            poblacion_minima=r.get("poblacion_min_historico"), muertes_totales=r.get("muertes_totales"),
            nacimientos_totales=r.get("nacimientos_totales"), gini_final=r.get("gini_final"),
            ar_count_final=r.get("ar_count_final"), cv_relacional_final=r.get("cv_relacional_final"),
            seguridad_final=r.get("seguridad_promedio_final"), social_final=r.get("social_promedio_final"),
            estima_final=r.get("estima_promedio_final"), edad_promedio_final=r.get("edad_promedio_final"),
            ventas_totales=r.get("mercado_ventas_total"),
        )
        d = glob.glob(os.path.join(carpeta, "datos_simulacion_S*.csv"))
        if d:
            x = pd.read_csv(d[0], usecols=lambda c: c in ("Tick", "Seguridad_avg"))
            if "Seguridad_avg" in x.columns and "Tick" in x.columns:
                s = x.set_index("Tick")["Seguridad_avg"].rolling(10).mean()
                t = s[(s < 5) & (s.index > 2000)]
                f["tick_colapso_seguridad"] = int(t.index[0]) if len(t) else None
        mu = glob.glob(os.path.join(carpeta, "muertes_S*.csv"))
        if mu:
            e = pd.read_csv(mu[0], usecols=lambda c: c == "Edad_Anos")
            f["esperanza_vida_final"] = float(e["Edad_Anos"].mean()) if len(e) else None
        filas.append(f)
    return pd.DataFrame(filas)


def ofat_resumen_por_celda(df):
    d = df[~df["carpeta"].str.contains("_repro")].copy()
    return d.groupby(["bloque", "escenario", "edad"]).agg(
        n=("semilla", "count"), pob_media=("poblacion_final", "mean"), pob_sd=("poblacion_final", "std"),
        pob_mediana=("poblacion_final", "median"), pob_min=("poblacion_final", "min"),
        pob_max=("poblacion_final", "max"), extintas=("poblacion_final", lambda s: int((s == 0).sum())),
        seg_media=("seguridad_final", "mean"), ventas_media=("ventas_totales", "mean"),
        colapsos=("tick_colapso_seguridad", lambda s: int(s.notna().sum()))).reset_index()


def ofat_reproducibilidad(raiz, bloque_principal="A_principal"):
    """Para cada combinación del bloque D_reproducibilidad compara la corrida principal con sus
    dos repeticiones (resultado.json y huella MD5 de datos_simulacion/muertes/mercado_seguridad).
    Misma semilla = resultados idénticos."""
    filas = []
    mapa = _ofat_carpetas_bloque(raiz)
    dir_repro = mapa.get("D_reproducibilidad", os.path.join(raiz, "D_reproducibilidad"))
    dir_principal = mapa.get(bloque_principal, os.path.join(raiz, bloque_principal))
    for rep2 in glob.glob(os.path.join(dir_repro, "*_repro2")):
        base = os.path.basename(rep2)[:-len("_repro2")]
        carpetas = {"repro2": rep2, "repro3": rep2[:-len("_repro2")] + "_repro3"}
        c_principal = os.path.join(dir_principal, base)
        if os.path.isdir(c_principal):
            carpetas["principal"] = c_principal
        huellas, res = {}, {}
        for nombre, c in carpetas.items():
            if c and os.path.exists(os.path.join(c, "resultado.json")):
                huellas[nombre] = _ofat_huella_corrida(c)
                r = json.load(open(os.path.join(c, "resultado.json"), encoding="utf-8"))
                res[nombre] = (r.get("poblacion_final"), r.get("muertes_totales"), r.get("nacimientos_totales"))
        completo = len(huellas) == 3
        iguales_huella = completo and all(huellas[n] == huellas["principal"] for n in ("repro2", "repro3"))
        iguales_res = completo and all(res[n] == res["principal"] for n in ("repro2", "repro3"))
        filas.append(dict(combinacion=base, corridas_disponibles=len(huellas), resultado_identico=iguales_res,
                            huellas_identicas=iguales_huella, detalle=str(res)))
    return pd.DataFrame(filas)


# 20261027 (petición del usuario): preguntas de investigación P21-P30, una por cada
# escenario OFAT que cambia UN solo parámetro contra la línea base E1. Antes de esto solo
# existían P1-P20, PI-red y PMV (ver Tabla G3 de docs/Guia_Analisis_20261002.md); el usuario
# pidió que, al referirse a cualquier Pxx, siempre se escriba también de qué trata (no basta
# el número) -- por eso PREGUNTAS_P21_P30 guarda el texto completo de cada una.
PREGUNTAS_P21_P30 = {
    "E2":  ("P21", "¿Permitir que los habitantes se extraigan seguridad entre sí (KillSwitch) cambia la población, muertes, nacimientos, Gini, autorrealización, desigualdad relacional, seguridad, vida social o esperanza de vida final?"),
    "E3":  ("P22", "¿Concentrar los recursos en el espacio cambia esos mismos resultados?"),
    "E4":  ("P23", "¿Arrancar con la población agrupada en el espacio (sin concentrar recursos) cambia esos mismos resultados?"),
    "E5":  ("P24", "¿Combinar recursos concentrados e inicio agrupado cambia esos mismos resultados?"),
    "E6":  ("P25", "¿Que los habitantes convivan con cualquier edad, no solo edades parecidas (coetaneidad \"cómoda\"), cambia esos mismos resultados?"),
    "E7":  ("P26", "¿Que la única causa de muerte sea quedarse sin energía (no vejez, no azar) cambia esos mismos resultados?"),
    "E8":  ("P27", "¿Apagar el crecimiento de las necesidades con la edad (NeedsGrowthFactor = 0) cambia esos mismos resultados?"),
    "E9":  ("P28", "¿Que ese crecimiento sea diez veces más rápido (NeedsGrowthFactor = 0.001) cambia esos mismos resultados?"),
    "E10": ("P29", "¿Extraer los recursos renovables de uno en uno, en vez de continuo, cambia esos mismos resultados?"),
    "E11": ("P30", "¿Quitar la penalización por hacinamiento sobre Seguridad y Social (dejando que el hacinamiento solo frene el movimiento) cambia esos mismos resultados?"),
    # 20261101 (OFAT nuevo, petición del usuario): dotación inicial de fundadores (E12/E13) y de
    # recién nacidos durante la corrida (E14/E15). P31 ya se usó para la pregunta de centralidad
    # de red (PI~34/P31, run_network_analysis) -- se sigue con P35-P38 para no colisionar.
    "E12": ("P35", "¿Que los fundadores arranquen con el triple de la dote inicial (STOCK_INICIAL_FUNDADORES=3.0) cambia esos mismos resultados?"),
    "E13": ("P36", "¿Que los fundadores arranquen con un tercio de la dote inicial (STOCK_INICIAL_FUNDADORES=0.33) cambia esos mismos resultados?"),
    "E14": ("P37", "¿Que los nacidos durante la corrida reciban el triple de la dote inicial (STOCK_INICIAL_NACIDOS=3.0) cambia esos mismos resultados?"),
    "E15": ("P38", "¿Que los nacidos durante la corrida reciban un tercio de la dote inicial (STOCK_INICIAL_NACIDOS=0.33) cambia esos mismos resultados?"),
    # 20261126 (usuario pidió contexto de "nombres de pregunta para E16-E30 en el reporte de Holm"): borradores de
    # pregunta para los escenarios nuevos. P39 es la homofilia por necesidad y P40 queda para el destino del vínculo
    # emergente, así que se sigue en P41. E27 está retirado. E28 y E29 se interpretan contra E17 (tecnología apagada).
    "E16": ("P41", "¿Volver a la regla original del parto (cuesta 10 x número de hijo y puede matar al progenitor) en vez de la dote cambia esos mismos resultados?"),
    "E17": ("P42", "¿Apagar la tecnología (la Energía por unidad de renovable se queda en 1) cambia esos mismos resultados?"),
    "E18": ("P43", "¿Fijar en 1 el factor de costo de los parches no renovables (ni costo creciente ni tecnología) cambia esos mismos resultados?"),
    "E19": ("P44", "¿Quitar los regalos de familiares y conocidos a los menores de 12 años cambia esos mismos resultados?"),
    "E20": ("P45", "¿Quitar la compraventa de Seguridad entre personas cambia esos mismos resultados?"),
    "E21": ("P46", "¿Quitar el recargo que cobra el vendedor de Seguridad mientras más lo eligen cambia esos mismos resultados?"),
    "E22": ("P47", "¿Elegir dónde conseguir Seguridad por distancia, en vez de por la Energía total gastada, cambia esos mismos resultados?"),
    # E23 (P48, umbral fijo de amistad) retirado el 28 nov (decisión del usuario: con la amistad por valor un umbral
    # fijo sería un número arbitrario). P48 no se reutiliza.
    "E24": ("P49", "¿Quitar la muerte extra después de los 100 años (ruleta rusa) cambia esos mismos resultados?"),
    "E25": ("P50", "¿Que la velocidad baje desde los 65 años casi nada, en vez de bajar desde los 33.5 sin mínimo, cambia esos mismos resultados?"),
    "E26": ("P51", "¿Compararse con grupos de edad sin suavizar, en vez de suavizados, cambia esos mismos resultados?"),
    "E28": ("P52", "Sin tecnología, ¿tener la mitad de renovables y de su reposición cambia esos mismos resultados (contra E17)?"),
    "E29": ("P53", "Sin tecnología, ¿tener el doble de renovables y de su reposición cambia esos mismos resultados (contra E17)?"),
    "E30": ("P54", "¿Un consumo diario de 0.1 en vez de 0.05 cambia esos mismos resultados?"),
    "E31": ("P55", "¿Quitar la extracción cooperativa (varios en el mismo parche sacan de más) cambia esos mismos resultados?"),
    "E32": ("P56", "¿Que el hacinamiento no frene la velocidad cambia esos mismos resultados?"),
    # 20261129 (petición del usuario, "Sí a todo"): preguntas de los escenarios del lote 21 (27 y 28 nov).
    "E33": ("P57", "¿Que el hijo nazca con umbrales fijos (2 × 10 × 1, 0.8, 0.6, 0.4), en vez de copiar los del progenitor, cambia esos mismos resultados?"),
    "E34": ("P58", "¿Perder una amistad tras 365 días sin reencontrarse, en vez de cuando lo recibido del amigo cae bajo el percentil 10 de la población, cambia esos mismos resultados?"),
    "E35": ("P59", "¿Quitar el límite de amigos por deciles de valor recibido (tipo Dunbar) cambia esos mismos resultados?"),
    "E36": ("P60", "¿Que las necesidades crezcan y la memoria de intercambios se desgaste diez veces más despacio (NeedsGrowthFactor = 0.00001) cambia esos mismos resultados?"),
    "E37": ("P61", "¿Intercambiar, contar como 'juntos' y buscar pareja solo con las 4 celdas de los lados (von Neumann), en vez de las 8 que rodean (Moore), cambia esos mismos resultados?"),
    "E38": ("P62", "¿Ampliar ese alcance a las 24 celdas a dos pasos (Moore de alcance 2) cambia esos mismos resultados?"),
}

# 20261126/29: E28 y E29 cambian los renovables CON la tecnología apagada, así que su línea base es E17, no E1.
BASE_ALTERNA_OFAT = {"E28": "E17", "E29": "E17"}

VARIABLES_P21_P30 = ("poblacion_final", "muertes_totales", "nacimientos_totales", "gini_final",
                      "ar_count_final", "cv_relacional_final", "seguridad_final", "social_final",
                      "esperanza_vida_final")


def ofat_comparar_vs_base(df, escenarios, edades, baseline="E1", variables=VARIABLES_P21_P30):
    """P21-P30 (ver PREGUNTAS_P21_P30): Mann-Whitney U bilateral de cada escenario contra
    `baseline`, misma edad, con Holm-Bonferroni DENTRO de cada (edad, variable). `diff_pct` = %
    de diferencia entre la mediana del escenario y la mediana de `baseline`. Excluye E_largas
    (otro horizonte) y las réplicas de D_reproducibilidad."""
    d = df[(df["bloque"] != "E_largas") & (~df["carpeta"].str.contains("_repro"))]
    filas = []
    for edad in edades:
        base_g = d[(d.escenario == baseline) & (d.edad == edad)]
        for var in variables:
            if var not in d.columns:
                continue
            pend = []
            for esc in escenarios:
                if esc == baseline:
                    continue
                a = base_g[var].dropna()
                b = d[(d.escenario == esc) & (d.edad == edad)][var].dropna()
                if len(a) < 5 or len(b) < 5:
                    continue
                u, p = stats.mannwhitneyu(a, b, alternative="two-sided")
                med_a, med_b = a.median(), b.median()
                diff_pct = 100 * (med_b - med_a) / med_a if med_a else float("nan")
                pid, ptxt = PREGUNTAS_P21_P30.get(esc, (esc, ""))
                pend.append(dict(pregunta_id=pid, pregunta=ptxt, edad=edad, variable=var, escenario=esc,
                                   n_base=len(a), n_esc=len(b), mediana_base=med_a, mediana_esc=med_b,
                                   diff_pct=diff_pct, p_crudo=p))
            pend.sort(key=lambda r: r["p_crudo"])
            m = len(pend)
            p_prev = 0.0
            for i, r in enumerate(pend):
                p_aj = min(1.0, r["p_crudo"] * (m - i))
                p_aj = max(p_aj, p_prev)
                p_prev = p_aj
                r["p_holm"] = p_aj
                r["sig_0.05"] = "SI" if p_aj < 0.05 else "no"
            filas.extend(pend)
    return pd.DataFrame(filas)


# ======================================================================
# 20261129 (petición del usuario, "Sí a todo" sobre las propuestas del 28-29 nov): LOTE 21.
#   - Tamaños de efecto con intervalo de confianza, ordenados (no solo valores p).
#   - Canal de cada escenario: cuánto cambia cada término de la fórmula de muerte.
#   - Validación contra patrones reales (mortalidad por edad, capas de Dunbar, intervalo entre nacimientos).
#   - P40: hacia quién se dirige el vínculo (regalos a menores y Social ganado, por relación) y su
#     asociación con la mortalidad de menores. Incluye el escalón de "otros familiares".
#   - Liderazgos: concentración y persistencia de quién da Social a más personas.
# Todo sale de archivos que el lote ya escribe; no se vuelve a correr nada.
# Límites comprobados el 29 nov (leídos en el código y en resultado.json):
#   - Los contadores de ahorro para el parto (model._ahorro_parto_ticks) y de Seguridad gastada en
#     tecnología NO se guardan en las corridas: no se pueden medir sin cambiar el simulador.
#   - La fórmula de muerte suma 7 términos de protección y terminos_formula_S*.csv guarda 6 de ellos más el
#     riesgo: falta "contactos con amigos" (_term_muerte_contactos_amigos). El canal se descompone sin él.
# ======================================================================

BANDAS_EDAD = [("0_1", 0, 1), ("1_5", 1, 5), ("5_12", 5, 12), ("12_18", 12, 18),
               ("18_30", 18, 30), ("30_45", 30, 45), ("45_65", 45, 65), ("65_plus", 65, 999)]
TERMINOS_MUERTE = ["energy", "security", "social", "esteem", "familia", "amistad", "riesgo"]
RELACIONES_P40 = ["padre", "hermano", "otro_familiar", "amigo", "extrano"]
VARIABLES_EFECTO = ("poblacion_final", "nacimientos_totales", "muertes_totales", "esperanza_vida_final",
                    "gini_final", "cv_relacional_final", "seguridad_final", "social_final", "ar_count_final")

# Valores de referencia: (central, mínimo, máximo, fuente). ESCRITOS DE MEMORIA: verificarlos en los artículos
# antes de citarlos en la tesis. El rango es aproximado y sirve para saber si el modelo cae "en la zona" real.
REFERENCIAS_VALIDACION = {
    # 29 nov 2026: verificado en Gurven y Kaplan (2007), Tabla 2, p. 327: l15 de los cinco grupos de
    # cazadores-recolectores (Hadza 0.57, Ache 0.66, Hiwi 0.53, !Kung 0.59, Agta 0.45; promedio 0.57) y l45/l15
    # (0.70, 0.65, 0.55, 0.66, 0.58; promedio del texto, p. 326: 0.64). Volk y Atkinson (2013, Tabla 1):
    # muerte antes de los 15 años 48.8 % (DE 5.8), o sea supervivencia de 0.51.
    "sobrevivir_0_15": (0.57, 0.45, 0.66, "Gurven y Kaplan (2007, Tabla 2): fracción que llega a los 15 años en cinco grupos de cazadores-recolectores"),
    "sobrevivir_15_45": (0.64, 0.55, 0.70, "Gurven y Kaplan (2007, Tabla 2): de quienes llegan a 15, fracción que llega a 45"),
    "amigos_adultos_mediana": (5, 5, 15, "Dunbar: capa de apoyo de unas 5 personas y de simpatía de unas 15"),
    "intervalo_nac_mediana_anios": (3.5, 3.0, 4.0, "Intervalo típico entre nacimientos en cazadores-recolectores"),
}


def _l21_csv(carpeta, prefijo, columnas=None):
    a = glob.glob(os.path.join(glob.escape(carpeta), f"{prefijo}_S*.csv"))
    if not a:
        return pd.DataFrame(columns=columnas or [])
    if columnas:
        return pd.read_csv(a[0], usecols=lambda c: c in columnas, low_memory=False)
    return pd.read_csv(a[0], low_memory=False)


def _l21_gini(x):
    x = np.sort(np.asarray(x, float))
    n, s = len(x), x.sum()
    return float((2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * s)) if n and s > 0 else np.nan


def _l21_parentesco(padres):
    """{hijo: progenitor} desde las aristas 'padre' (reproducción asexual: un solo progenitor)."""
    return dict(zip(padres["target"].astype(int), padres["source"].astype(int)))


def _l21_relacion(donador, receptor, padre_de, es_amigo):
    """Relación del donador con el menor, en el orden de la cascada: padre, hermanos, otros familiares,
    amigos, extraños. Otros familiares = abuelo, tíos, primos y sobrinos (los que arma la cascada)."""
    p = padre_de.get(receptor)
    pd_ = padre_de.get(donador)
    if p is not None and donador == p:
        return "padre"
    if p is not None and pd_ == p:
        return "hermano"
    abuelo = padre_de.get(p) if p is not None else None
    if abuelo is not None and (donador == abuelo or pd_ == abuelo or
                               (pd_ is not None and padre_de.get(pd_) == abuelo)):
        return "otro_familiar"            # abuelo, tío o primo
    if p is not None and pd_ is not None and padre_de.get(pd_) == p:
        return "otro_familiar"            # sobrino (hijo de un hermano del menor)
    return "amigo" if es_amigo else "extrano"


def l21_corrida(carpeta):
    """Una fila por corrida con todo lo que necesitan los análisis del lote 21."""
    r = json.load(open(os.path.join(carpeta, "resultado.json"), encoding="utf-8"))
    f = dict(carpeta=os.path.basename(carpeta), bloque=r.get("bloque"), escenario=r.get("escenario"),
             edad=r.get("edad"), semilla=r.get("semilla"), dias=r.get("dias"),
             nacimientos_totales=r.get("nacimientos_totales"))

    # 1. Términos de la fórmula de muerte, promedio de todos los días pesado por la población del día.
    t = _l21_csv(carpeta, "terminos_formula")
    if len(t) and t["Poblacion"].sum() > 0:
        w = t["Poblacion"].clip(lower=0)
        for n in TERMINOS_MUERTE:
            c = f"term_{n}_avg"
            if c in t:
                f[f"term_{n}"] = float((t[c] * w).sum() / w.sum())

    # 2. Años-persona vividos y muertes por franja de edad (exposicion_edad es diaria).
    ex = _l21_csv(carpeta, "exposicion_edad")
    mu = _l21_csv(carpeta, "muertes", ["Edad_Anos"])
    edades_muerte = pd.to_numeric(mu["Edad_Anos"], errors="coerce").dropna() if len(mu) else pd.Series(dtype=float)
    if len(ex):
        for b, lo, hi in BANDAS_EDAD:
            c = f"Pob_{b}"
            f[f"anios_persona_{b}"] = float(ex[c].sum() / 365.0) if c in ex else np.nan
            f[f"muertes_{b}"] = int(((edades_muerte >= lo) & (edades_muerte < hi)).sum())
        ap = sum(f[f"anios_persona_{b}"] for b in ("0_1", "1_5", "5_12"))
        dm = sum(f[f"muertes_{b}"] for b in ("0_1", "1_5", "5_12"))
        f["mortalidad_menores_por_mil"] = 1000 * dm / ap if ap > 0 else np.nan

    # 3. Amigos (Dunbar) y liderazgos, desde la foto anual de cada persona.
    fo = _l21_csv(carpeta, "agentes_foto", ["Tick", "Agente_ID", "Edad_Anos", "Riqueza", "N_amigos",
                                            "N_contactos_distintos", "Social_dado_anio", "Receptores_distintos_anio"])
    if len(fo):
        ult = fo[fo["Tick"] == fo["Tick"].max()]
        ad = ult[ult["Edad_Anos"] >= 18]
        if len(ad):
            f["amigos_adultos_mediana"] = float(ad["N_amigos"].median())
            f["amigos_adultos_p90"] = float(ad["N_amigos"].quantile(0.9))
            f["contactos_distintos_adultos_mediana"] = float(ad["N_contactos_distintos"].median())
        gin, parte, jac, azar, r_edad, r_riq = [], [], [], [], [], []
        previo = None
        for _, g in fo.sort_values("Tick").groupby("Tick"):
            x = g["Social_dado_anio"].clip(lower=0)
            if len(g) < 10 or x.sum() <= 0:
                previo = None
                continue
            k = max(1, int(round(0.1 * len(g))))
            gin.append(_l21_gini(x))
            parte.append(float(x.nlargest(k).sum() / x.sum()))
            top = set(g.nlargest(k, "Receptores_distintos_anio")["Agente_ID"])
            if previo is not None:
                jac.append(len(top & previo) / len(top | previo))
                e = k * k / len(g)                       # coincidencia esperada si el 10 % de arriba fuera al azar
                azar.append(e / (2 * k - e))
            previo = top
            if g["Receptores_distintos_anio"].nunique() > 1:
                r_edad.append(spearmanr(g["Receptores_distintos_anio"], g["Edad_Anos"])[0])
                r_riq.append(spearmanr(g["Receptores_distintos_anio"], g["Riqueza"])[0])
        f["lider_gini_social_dado"] = float(np.nanmean(gin)) if gin else np.nan
        f["lider_parte_top10"] = float(np.nanmean(parte)) if parte else np.nan
        f["lider_persistencia_top10"] = float(np.nanmean(jac)) if jac else np.nan
        f["lider_persistencia_azar"] = float(np.nanmean(azar)) if azar else np.nan
        f["lider_rho_edad"] = float(np.nanmean(r_edad)) if r_edad else np.nan
        f["lider_rho_riqueza"] = float(np.nanmean(r_riq)) if r_riq else np.nan

    # 4. Intervalo entre nacimientos del mismo progenitor (partos_dote: una fila por parto).
    pa = _l21_csv(carpeta, "partos_dote", ["Padre", "Tick"])
    f["partos_registrados"] = len(pa)
    if len(pa) > 1:
        iv = pa.sort_values("Tick").groupby("Padre")["Tick"].diff().dropna() / 365.0
        f["intervalo_nac_mediana_anios"] = float(iv.median()) if len(iv) else np.nan
        f["intervalo_nac_n"] = len(iv)

    # 5. P40: de quién vienen los regalos a menores y el Social ganado, por relación.
    rg = _l21_csv(carpeta, "regalos_menores", ["Donador_ID", "Receptor_ID", "Tipo", "Cantidad", "Es_amigo"])
    if len(rg):
        padre_de = _l21_parentesco(_pc_padres(carpeta))
        rg["rel"] = [_l21_relacion(int(d), int(r), padre_de, bool(a))
                     for d, r, a in zip(rg["Donador_ID"], rg["Receptor_ID"], rg["Es_amigo"])]
        for letra, nombre in (("E", "energia"), ("S", "seguridad")):
            sub = rg[rg["Tipo"].astype(str).str.startswith(letra)]
            tot = sub["Cantidad"].sum()
            for rel in RELACIONES_P40:
                f[f"p40_{nombre}_{rel}"] = float(sub.loc[sub["rel"] == rel, "Cantidad"].sum() / tot) if tot > 0 else np.nan
        tot = rg["Cantidad"].sum()
        fam = rg.loc[rg["rel"].isin(["padre", "hermano", "otro_familiar"]), "Cantidad"].sum()
        f["p40_parte_familia_regalos"] = float(fam / tot) if tot > 0 else np.nan
    se = _l21_csv(carpeta, "social_estima_relacion")
    if len(se):
        for menor, etiqueta in ((1, "menor"), (0, "adulto")):
            sub = se[se["Receptor_menor"] == menor]
            tot = sub["Social_ganado"].sum()
            for rel, g in sub.groupby("Relacion"):
                f[f"p40_social_{etiqueta}_{rel}"] = float(g["Social_ganado"].sum() / tot) if tot > 0 else np.nan
    return f


def _l21_trabajo(c):
    try:
        return l21_corrida(c)
    except Exception as e:
        return dict(carpeta=os.path.basename(c), error=repr(e))


def l21_lote(raiz, n_proc=None, limite=None, por_celda=None):
    """Una fila por corrida del lote. `por_celda` = solo las primeras N corridas de cada escenario y edad
    (para probar el código mientras el lote corre; esas corridas NO son una muestra al azar)."""
    from multiprocessing import Pool
    carpetas = []
    for b, c in _ofat_carpetas_bloque(raiz).items():
        if b != "D_reproducibilidad":
            carpetas += [os.path.dirname(p) for p in glob.glob(os.path.join(glob.escape(c), "*", "resultado.json"))]
    carpetas = sorted(carpetas)
    if por_celda:
        cuenta, elegidas = defaultdict(int), []
        for c in carpetas:
            celda = (os.path.basename(os.path.dirname(c)), os.path.basename(c).split("_semilla")[0])
            if cuenta[celda] < por_celda:
                cuenta[celda] += 1
                elegidas.append(c)
        carpetas = elegidas
    carpetas = carpetas[:limite]
    if n_proc == 1:
        filas = [_l21_trabajo(c) for c in tqdm(carpetas, desc="lote 21")]
    else:
        with Pool(n_proc or max(1, (os.cpu_count() or 2) - 1)) as pool:
            filas = list(tqdm(pool.imap_unordered(_l21_trabajo, carpetas, chunksize=4), total=len(carpetas), desc="lote 21"))
    return pd.DataFrame(filas)


def _l21_cliff(a, b):
    """Delta de Cliff: probabilidad de que una corrida del escenario supere a una de la línea base, menos la
    probabilidad contraria. Va de -1 a 1; 0 = sin diferencia."""
    return float(((b[:, None] > a[None, :]).sum() - (b[:, None] < a[None, :]).sum()) / (len(a) * len(b)))


def _l21_tamano(d):
    d = abs(d)   # umbrales de Romano y colaboradores (2006)
    return "insignificante" if d < 0.147 else "pequeño" if d < 0.33 else "mediano" if d < 0.474 else "grande"


def _l21_pares(d, esc, base, var):
    pares = []
    for edad in sorted(d["edad"].dropna().unique()):
        a = pd.to_numeric(d[(d.escenario == base) & (d.edad == edad)][var], errors="coerce").dropna().to_numpy(float)
        b = pd.to_numeric(d[(d.escenario == esc) & (d.edad == edad)][var], errors="coerce").dropna().to_numpy(float)
        if len(a) >= 5 and len(b) >= 5:
            pares.append((a, b))
    return pares


def _l21_resumen_pares(pares):
    w = [len(a) + len(b) for a, b in pares]
    return (np.average([b.mean() - a.mean() for a, b in pares], weights=w),
            np.average([_l21_cliff(a, b) for a, b in pares], weights=w),
            np.average([a.mean() for a, b in pares], weights=w))


def l21_efectos(df, variables=VARIABLES_EFECTO, n_boot=1000, semilla=20261129):
    """Tamaño de efecto de cada escenario contra su línea base (E1, o E17 para E28 y E29), juntando las tres
    edades iniciales: cada edad se compara solo con su misma edad y luego se promedia. Intervalo de 95 % por
    remuestreo (bootstrap) dentro de cada edad. Ordenado de mayor a menor efecto en cada variable."""
    d = df[(df["bloque"] != "E_largas") & (~df["carpeta"].astype(str).str.contains("_repro"))]
    rng = np.random.default_rng(semilla)
    filas = []
    escs = sorted(set(d["escenario"].dropna()) - {"E1"}, key=lambda e: int(str(e)[1:]))
    for esc in escs:
        base = BASE_ALTERNA_OFAT.get(esc, "E1")
        for var in variables:
            if var not in d.columns:
                continue
            pares = _l21_pares(d, esc, base, var)
            if not pares:
                continue
            dif, cl, mb = _l21_resumen_pares(pares)
            boots = np.array([_l21_resumen_pares([(rng.choice(a, len(a)), rng.choice(b, len(b))) for a, b in pares])[:2]
                              for _ in range(n_boot)])
            lo, hi = np.nanpercentile(boots, [2.5, 97.5], axis=0)
            pid, ptxt = PREGUNTAS_P21_P30.get(esc, (esc, ""))
            filas.append(dict(escenario=esc, pregunta_id=pid, pregunta=ptxt, linea_base=base, variable=var,
                              n_base=sum(len(a) for a, _ in pares), n_escenario=sum(len(b) for _, b in pares),
                              media_base=mb, diferencia_media=dif, dif_ic95_inf=lo[0], dif_ic95_sup=hi[0],
                              diferencia_pct=100 * dif / mb if mb else np.nan,
                              cliff=cl, cliff_ic95_inf=lo[1], cliff_ic95_sup=hi[1], tamano=_l21_tamano(cl),
                              ic_cruza_cero=bool(lo[1] <= 0 <= hi[1])))
    t = pd.DataFrame(filas)
    if len(t):
        t = t.assign(_o=t["cliff"].abs()).sort_values(["variable", "_o"], ascending=[True, False]).drop(columns="_o")
    return t


def l21_canales(df21, n_boot=1000):
    """Por qué vía cambia la muerte en cada escenario. D = riesgo - protección y P(muerte) = 1/(1+e^-D):
    subir un término de protección BAJA la muerte; subir el riesgo la SUBE. `efecto_en_D` ya trae el signo
    (positivo = más muerte). El canal principal es el término con mayor efecto. Falta el término de contactos
    con amigos, que el simulador no guarda (ver encabezado de la sección)."""
    t = l21_efectos(df21, [f"term_{n}" for n in TERMINOS_MUERTE], n_boot)
    if not len(t):
        return t, t
    t["termino"] = t["variable"].str.replace("term_", "", regex=False)
    t["efecto_en_D"] = np.where(t["termino"] == "riesgo", t["diferencia_media"], -t["diferencia_media"])
    filas = []
    for esc, g in t.groupby("escenario"):
        g = g.assign(_a=g["efecto_en_D"].abs()).sort_values("_a", ascending=False)
        filas.append(dict(escenario=esc, pregunta_id=g["pregunta_id"].iloc[0], linea_base=g["linea_base"].iloc[0],
                          suma_efecto_en_D=float(g["efecto_en_D"].sum()),
                          canal_principal=g["termino"].iloc[0], efecto_canal_principal=float(g["efecto_en_D"].iloc[0]),
                          segundo_canal=g["termino"].iloc[1] if len(g) > 1 else "",
                          efecto_segundo_canal=float(g["efecto_en_D"].iloc[1]) if len(g) > 1 else np.nan))
    r = pd.DataFrame(filas)
    r = r.assign(_a=r["suma_efecto_en_D"].abs()).sort_values("_a", ascending=False).drop(columns="_a")
    return t.drop(columns="variable"), r


def _l21_supervivencia(g):
    m = {b: g[f"muertes_{b}"].sum() / g[f"anios_persona_{b}"].sum() if g[f"anios_persona_{b}"].sum() > 0 else np.nan
         for b, _, _ in BANDAS_EDAD}
    s015 = np.exp(-(m["0_1"] * 1 + m["1_5"] * 4 + m["5_12"] * 7 + m["12_18"] * 3))
    s1545 = np.exp(-(m["12_18"] * 3 + m["18_30"] * 12 + m["30_45"] * 15))
    return s015, s1545


def l21_validacion(df21, escenarios=("E1",), n_boot=1000, semilla=20261129):
    """Compara el modelo con patrones reales que NO se usaron para ajustarlo. La supervivencia sale de las tasas
    de muerte por franja de edad (muertes / años-persona), no de las edades al morir, porque en 10 años casi
    nadie nacido en la corrida llega a viejo. Los 60 días sin comer NO están aquí: se usaron para calibrar."""
    rng = np.random.default_rng(semilla)
    filas = []
    for esc in escenarios:
        for largas in (False, True):
            g = df21[(df21["escenario"] == esc) & ((df21["bloque"] == "E_largas") == largas)]
            if not len(g) or "anios_persona_0_1" not in g:
                continue
            horizonte = "20,000 días" if largas else "3,650 días"
            s = _l21_supervivencia(g)
            bs = np.array([_l21_supervivencia(g.iloc[rng.integers(0, len(g), len(g))]) for _ in range(n_boot)])
            lo, hi = np.nanpercentile(bs, [2.5, 97.5], axis=0)
            for i, clave in enumerate(("sobrevivir_0_15", "sobrevivir_15_45")):
                ref, rmin, rmax, fuente = REFERENCIAS_VALIDACION[clave]
                filas.append(dict(escenario=esc, horizonte=horizonte, n_corridas=len(g), patron=clave,
                                  modelo=s[i], ic95_inf=lo[i], ic95_sup=hi[i], referencia=ref,
                                  referencia_min=rmin, referencia_max=rmax, fuente=fuente))
            for clave in ("amigos_adultos_mediana", "intervalo_nac_mediana_anios"):
                if clave not in g:
                    continue
                v = pd.to_numeric(g[clave], errors="coerce").dropna()
                if not len(v):
                    continue
                bm = [np.median(rng.choice(v.to_numpy(), len(v))) for _ in range(n_boot)]
                ref, rmin, rmax, fuente = REFERENCIAS_VALIDACION[clave]
                filas.append(dict(escenario=esc, horizonte=horizonte, n_corridas=len(v), patron=clave,
                                  modelo=float(v.median()), ic95_inf=float(np.percentile(bm, 2.5)),
                                  ic95_sup=float(np.percentile(bm, 97.5)), referencia=ref,
                                  referencia_min=rmin, referencia_max=rmax, fuente=fuente))
    t = pd.DataFrame(filas)
    if len(t):
        # ¿El intervalo del modelo toca el rango real? (sí = compatible; no = el modelo queda fuera de la zona real)
        t["compatible_con_rango_real"] = (t["ic95_sup"] >= t["referencia_min"]) & (t["ic95_inf"] <= t["referencia_max"])
        t["veces_la_referencia"] = t["modelo"] / t["referencia"]
    return t


def l21_p40(df21):
    """P40: ¿hacia quién se dirige el vínculo emergente a lo largo de la vida (padre, hermanos, otros familiares,
    amigos o extraños) y cambia eso la supervivencia de los menores? Reparto promedio por escenario y, dentro de
    cada escenario, correlación de Spearman entre corridas de la parte de regalos que da la familia y la
    mortalidad de menores. Es asociación, no causa."""
    d = df21[df21["bloque"] != "E_largas"]
    cols = [c for c in d.columns if c.startswith("p40_")]
    reparto = d.groupby("escenario")[cols].mean().reset_index()
    filas = []
    for esc, g in d.groupby("escenario"):
        x = g[["p40_parte_familia_regalos", "mortalidad_menores_por_mil"]].apply(pd.to_numeric, errors="coerce").dropna()
        if len(x) >= 10 and x.iloc[:, 0].nunique() > 1:
            rho, p = spearmanr(x.iloc[:, 0], x.iloc[:, 1])
            filas.append(dict(escenario=esc, n=len(x), rho_familia_vs_mortalidad_menores=rho, p_crudo=p))
    asoc = pd.DataFrame(filas)
    if len(asoc):
        asoc["p_holm"] = _p39_holm(asoc["p_crudo"].to_numpy())
    return reparto, asoc


def l21_liderazgos(df21):
    """Liderazgos: si unas pocas personas dan Social a muchas y siguen siendo las mismas año con año.
    `persistencia_top10` contra `persistencia_azar` (lo que coincidiría el 10 % de arriba si se eligiera al azar):
    muy por encima del azar sugiere liderazgos estables."""
    d = df21[df21["bloque"] != "E_largas"]
    cols = [c for c in d.columns if c.startswith("lider_")]
    t = d.groupby("escenario")[cols].mean().reset_index()
    if "lider_persistencia_top10" in t:
        t["persistencia_veces_el_azar"] = t["lider_persistencia_top10"] / t["lider_persistencia_azar"]
    return t


def l21_reporte(raiz, df_ofat=None, n_proc=None, por_celda=None, n_boot=1000, salida=None):
    """Corre todos los análisis del lote 21 y escribe tablas y una lectura en lenguaje llano."""
    salida = salida or os.path.join(raiz, "_posproceso", "lote21_efectos_canales_validacion")
    if os.path.isdir(salida):
        shutil.rmtree(salida)   # las salidas nuevas reemplazan a las viejas (petición del usuario, 19 nov)
    os.makedirs(salida, exist_ok=True)
    df21 = l21_lote(raiz, n_proc=n_proc, por_celda=por_celda)
    errores = df21[df21["error"].notna()] if "error" in df21 else df21.iloc[0:0]
    df21.to_csv(os.path.join(salida, "por_corrida.csv"), index=False, encoding="utf-8-sig")
    if df_ofat is None:
        df_ofat = ofat_consolidar(raiz)
    if por_celda:
        df_ofat = df_ofat[df_ofat["carpeta"].isin(df21["carpeta"])]
    ef = l21_efectos(df_ofat, n_boot=n_boot)
    ef.to_csv(os.path.join(salida, "1_tamanos_de_efecto.csv"), index=False, encoding="utf-8-sig")
    terminos, canales = l21_canales(df21, n_boot=n_boot)
    terminos.to_csv(os.path.join(salida, "2a_canales_por_termino.csv"), index=False, encoding="utf-8-sig")
    canales.to_csv(os.path.join(salida, "2b_canal_principal_por_escenario.csv"), index=False, encoding="utf-8-sig")
    val = l21_validacion(df21, n_boot=n_boot)
    val.to_csv(os.path.join(salida, "3_validacion_patrones.csv"), index=False, encoding="utf-8-sig")
    reparto, asoc = l21_p40(df21)
    reparto.to_csv(os.path.join(salida, "4a_P40_reparto_por_relacion.csv"), index=False, encoding="utf-8-sig")
    asoc.to_csv(os.path.join(salida, "4b_P40_familia_vs_mortalidad_menores.csv"), index=False, encoding="utf-8-sig")
    lid = l21_liderazgos(df21)
    lid.to_csv(os.path.join(salida, "5_liderazgos.csv"), index=False, encoding="utf-8-sig")

    with open(os.path.join(salida, "LEEME_lectura.txt"), "w", encoding="utf-8") as f:
        f.write("ANÁLISIS DEL LOTE 21 (generado " + datetime.now().strftime("%Y-%m-%d %H:%M") + ")\n")
        f.write(f"Corridas leídas: {len(df21)}; con error de lectura: {len(errores)}.\n")
        if por_celda:
            f.write(f"PRUEBA: solo {por_celda} corridas por escenario y edad, las primeras en terminar. NO son una "
                    "muestra al azar y no sirven para conclusiones.\n")
        f.write("\n1_tamanos_de_efecto.csv: cuánto cambia cada resultado contra la línea base (E1; E17 para E28 y E29).\n"
                "  diferencia_media y su intervalo de 95 % (dif_ic95_inf/sup). cliff: de -1 a 1, la probabilidad de que una\n"
                "  corrida del escenario salga más alta que una de la base, menos la contraria. tamano: insignificante,\n"
                "  pequeño, mediano o grande (umbrales de Romano y colaboradores, 2006). Ordenado de mayor a menor efecto.\n"
                "2a/2b_canales: cuánto cambia cada término de la fórmula de muerte. efecto_en_D positivo = más muerte.\n"
                "  El canal principal es el término que más cambia. Falta el término 'contactos con amigos', que el\n"
                "  simulador no guarda. Los términos comparan a cada quien con medianas de la población (parte fija desde\n"
                "  el inicio y parte del momento), así que un cambio que afecta a todos por igual se ve atenuado.\n"
                "3_validacion: supervivencia 0-15 y 15-45 calculada con tasas por edad, mediana de amigos de los adultos e\n"
                "  intervalo entre nacimientos, contra rangos de referencia ESCRITOS DE MEMORIA (verificar antes de citar).\n"
                "  compatible_con_rango_real: si el intervalo del modelo toca ese rango. veces_la_referencia: modelo / valor central.\n"
                "  E7 no usa la fórmula de muerte (solo muere quien se queda sin Energía): su fila de canales no se interpreta.\n"
                "  Los 60 días sin comer no aparecen: se usaron para calibrar y no pueden validar.\n"
                "4a/4b_P40: de quién reciben los menores Energía y Seguridad regaladas (padre, hermano, otro familiar,\n"
                "  amigo, extraño) y de quién ganan Social menores y adultos; correlación entre la parte que da la familia y\n"
                "  la mortalidad de menores dentro de cada escenario (asociación, no causa; Holm por ser varias pruebas).\n"
                "5_liderazgos: concentración de quién da Social (Gini y parte del 10 % que más da) y si los que llegan a\n"
                "  más personas son los mismos año con año (persistencia contra el azar).\n"
                "No medibles en este lote (no se guardan): días de ahorro para el parto y Seguridad gastada en tecnología.\n")
    print(f"   Lote 21: {len(df21)} corridas, {len(errores)} con error. Salidas en {salida}")
    return dict(por_corrida=df21, efectos=ef, terminos=terminos, canales=canales, validacion=val,
                p40_reparto=reparto, p40_asociacion=asoc, liderazgos=lid)


def _pd_revisar(carpeta):
    """Problemas de integridad de una corrida (lista vacía = limpia). Las filas repetidas aparecen
    cuando una corrida se interrumpe y se relanza sobre la misma carpeta."""
    j = json.load(open(os.path.join(carpeta, 'resultado.json'), encoding='utf-8'))
    pr = []
    if j['ticks_totales'] != j['dias']:
        pr.append('días incompletos')
    if _pc_csv(carpeta, 'datos_simulacion', ['Tick'])['Tick'].duplicated().any():
        pr.append('días repetidos')
    m = _pc_csv(carpeta, 'muertes', ['Agente_ID'])
    if len(m) != j['muertes_totales'] or m['Agente_ID'].duplicated().any():
        pr.append('muertes repetidas o incompletas')
    if len(_pc_csv(carpeta, 'censo_final', ['Agente_ID'])) != j['poblacion_final']:
        pr.append('censo distinto de la población final')
    if 100 + j['nacimientos_totales'] - j['muertes_totales'] != j['poblacion_final']:
        pr.append('balance de población')
    return pr


def pd_piloto_dote(raiz, raiz_piloto, salida=None):
    """E16 (regla de la dote en el parto) contra E1 con el código actual, y E12-E15 contra ese mismo E1
    (el E1 del lote usó el código anterior al arreglo de los fundadores de edad 0). Mann-Whitney + Holm
    sobre los cinco escenarios dentro de cada (edad, variable); E16 además en pares por semilla
    (Wilcoxon + Holm sobre las variables de cada edad). Solo corridas de 3,650 días."""
    salida = salida or os.path.join(raiz_piloto, '_posproceso')
    os.makedirs(salida, exist_ok=True)
    esc = lambda d, n: d.to_csv(os.path.join(salida, n), index=False, encoding='utf-8-sig')
    dp = ofat_consolidar(raiz_piloto)
    dp = dp[dp['bloque'].isin(['piloto_control', 'piloto_C']) & (dp['dias'] == 3650)].copy()
    carp = {(b, c): os.path.join(raiz_piloto, b.replace('piloto_', ''), c) for b, c in zip(dp['bloque'], dp['carpeta'])}
    val = pd.DataFrame([dict(bloque=k[0], carpeta=k[1], problemas='; '.join(_pd_revisar(c))) for k, c in carp.items()])
    esc(val, 'validacion.csv')
    malas = val[val['problemas'] != '']
    print(f'Validación: {len(val)} corridas, {len(malas)} con problemas')
    if len(malas):
        print(malas.to_string(index=False))
        return
    extra = pd.DataFrame([dict(bloque=k[0], carpeta=k[1], **{v: ma_corrida(c)[0][v] for v in
                          ('partos_mortales', 'muertes_adultas', 'adultas_hambre', 'muertes_menores')},
                          adultos_final=int((_pc_csv(c, 'censo_final', ['Edad_Dias'])['Edad_Dias'] >= 12 * 365).sum()))
                          for k, c in carp.items()])
    dp = dp.merge(extra, on=['bloque', 'carpeta'])
    dp['escenario'] = dp['bloque'].map({'piloto_control': 'E1', 'piloto_C': 'E16'})
    dl = ofat_consolidar(raiz)
    dl = dl[(dl['dias'] == 3650) & ~dl['carpeta'].str.contains('_repro')]
    df = pd.concat([dp, dl[dl['escenario'].isin(['E12', 'E13', 'E14', 'E15'])]], ignore_index=True)
    esc(dp, 'por_corrida.csv')
    edades = sorted(df['edad'].unique())
    comp = ofat_comparar_vs_base(df, ['E12', 'E13', 'E14', 'E15', 'E16'], edades)
    esc(comp, 'E12_E16_vs_E1_codigo_actual.csv')
    # Qué cambió solo por el código: E1 del lote contra E1 actual.
    v1 = pd.concat([dp[dp['escenario'] == 'E1'], dl[dl['escenario'] == 'E1'].assign(escenario='E1_lote')], ignore_index=True)
    esc(ofat_comparar_vs_base(v1, ['E1_lote'], edades), 'E1_lote_vs_E1_codigo_actual.csv')
    a, b = dp[dp['escenario'] == 'E1'], dp[dp['escenario'] == 'E16']
    m = a.merge(b, on=['edad', 'semilla'], suffixes=('_E1', '_E16'))
    filas = []
    for edad, g in m.groupby('edad'):
        sub = []
        for v in VARIABLES_P21_P30 + ('partos_mortales', 'muertes_adultas', 'adultas_hambre', 'muertes_menores', 'adultos_final'):
            d = g[v + '_E16'] - g[v + '_E1']
            sub.append(dict(edad=edad, variable=v, pares=len(d), media_E1=g[v + '_E1'].mean(), media_E16=g[v + '_E16'].mean(),
                            dif_media=d.mean(), dif_mediana=d.median(), pares_sube=int((d > 0).sum()), pares_baja=int((d < 0).sum()),
                            p_wilcoxon=stats.wilcoxon(d).pvalue if (d != 0).any() else 1.0))
        for f, h in zip(sub, _p39_holm([s['p_wilcoxon'] for s in sub])):
            filas.append(dict(f, p_holm=h))
    pares = pd.DataFrame(filas)
    esc(pares, 'E16_vs_E1_pares_por_semilla.csv')
    pd.set_option('display.width', 220, 'display.max_columns', 30, 'display.max_rows', 500)
    print(pares.round(4).to_string(index=False))
    print(comp[['escenario', 'edad', 'variable', 'mediana_base', 'mediana_esc', 'diff_pct', 'p_holm', 'sig_0.05']]
          .sort_values(['variable', 'escenario', 'edad']).round(3).to_string(index=False))
    print('Salidas en', salida)


def es_corrida(carpeta):
    """Indicadores de estructura social de una corrida, con cuatro ajustes: duración de amistades por Kaplan-Meier
    (las vivas al final cuentan como observación incompleta), reciprocidad solo entre menores (los regalos se registran
    únicamente hacia menores), cruces de umbral por necesidad, y mortalidad como tasa."""
    j = json.load(open(os.path.join(carpeta, 'resultado.json'), encoding='utf-8'))
    T = int(j['dias'])
    f = dict(escenario=j.get('escenario'), bloque=j.get('bloque'), edad=j.get('edad'), semilla=j.get('semilla'), dias=T)
    e = _pc_csv(carpeta, 'exposicion_edad', ['Tick', 'Pob_0_1', 'Pob_1_5', 'Pob_5_12', 'Pob_12_18', 'Pob_18_30', 'Pob_30_45', 'Pob_45_65', 'Pob_65_plus'])
    e = e.drop(columns='Tick')
    men = float(e[['Pob_0_1', 'Pob_1_5', 'Pob_5_12']].to_numpy().sum())
    adu = float(e.to_numpy().sum()) - men
    # cruces por necesidad
    c = _pc_csv(carpeta, 'cruces_umbral', ['Tick', 'Agente_ID', 'Edad_Anos', 'Necesidad'])
    for n, g in c.groupby('Necesidad'):
        f[f'cruces_{n}_menores_por_100_agente_dia'] = 100 * (g['Edad_Anos'] < 12).sum() / max(men, 1)
        f[f'cruces_{n}_adultos_por_100_agente_dia'] = 100 * (g['Edad_Anos'] >= 12).sum() / max(adu, 1)
        d = g.sort_values(['Agente_ID', 'Tick']).groupby('Agente_ID')['Tick'].diff().dropna()
        f[f'intervalo_{n}_mediana_dias'] = d.median()
    f['agentes_total'] = int(100 + j['nacimientos_totales'])
    f['pct_agentes_sin_ningun_cruce'] = 100 * (1 - c['Agente_ID'].nunique() / f['agentes_total'])
    # amistades
    a = glob.glob(os.path.join(glob.escape(carpeta), 'relaciones_S*.csv'))
    x = pd.concat([b[b['tipo'].astype(str).str.contains('amigo')] for b in
                   pd.read_csv(a[0], usecols=['source', 'target', 'tipo', 'tick'], chunksize=1_000_000)])
    x['par'] = np.minimum(x['source'], x['target']).astype(str) + '-' + np.maximum(x['source'], x['target']).astype(str)
    x = x.sort_values('tick', kind='stable')
    m = _pc_csv(carpeta, 'muertes', ['Agente_ID', 'Tick', 'Edad_Dias', 'Edad_Anos'])
    tm = dict(zip(m['Agente_ID'], m['Tick']))
    dur, ev, abierta = [], [], {}
    for par, tipo, tk in zip(x['par'], x['tipo'], x['tick']):
        if tipo == 'amigo':
            abierta.setdefault(par, tk)
        elif par in abierta:
            dur.append(tk - abierta.pop(par)); ev.append(True)
    nvivas = 0
    for par, ini in abierta.items():
        u, v = (int(float(k)) for k in par.split('-'))
        fin = min(tm.get(u, T), tm.get(v, T))        # muerte de un amigo o fin de la corrida: incompleta
        nvivas += int(fin >= T)
        dur.append(max(0, fin - ini)); ev.append(False)
    dur, ev = np.array(dur, float), np.array(ev, bool)
    f.update(amistades_iniciadas=len(dur), amistades_por_olvido=int(ev.sum()), amistades_abiertas_al_final=nvivas)
    if len(dur):
        S, med, s365 = 1.0, np.nan, np.nan
        for q in np.unique(dur[ev]):
            if q >= 365 and np.isnan(s365):
                s365 = S
            S *= 1 - ((dur == q) & ev).sum() / (dur >= q).sum()
            if np.isnan(med) and S <= 0.5:
                med = q
        f['amistad_km_mediana_dias'] = med           # vacío = más de la mitad nunca se olvida
        f['amistad_km_pct_llega_a_1_anio'] = 100 * (S if np.isnan(s365) else s365)
    # red de ayuda (solo regalos hacia menores)
    g = _pc_csv(carpeta, 'regalos_menores', ['Tick', 'Donador_ID', 'Receptor_ID', 'Tipo', 'Cantidad', 'Factor_vinculo', 'Donador_Edad_Anos', 'Receptor_Huerfano'])
    f['regalos_por_menor_dia'] = len(g) / max(men, 1)
    h = g[g['Receptor_Huerfano'] == 1]
    f['donantes_por_huerfano_mediana'] = h.groupby('Receptor_ID')['Donador_ID'].nunique().median() if len(h) else np.nan
    nom = {0.2: 'padre_hijo', 0.175: 'hermano', 0.15: 'amigo', 0.1: 'otro'}
    # 20261125: con VINCULO_MODO="emergente" el factor es continuo (0.1 a 0.2) y las categorías de arriba no aplican;
    # se reporta además el factor medio y el porcentaje con el factor máximo (el contacto más frecuente del menor).
    f['factor_vinculo_medio_a_huerfanos'] = h['Factor_vinculo'].mean() if len(h) else np.nan
    f['factor_vinculo_medio_a_menores'] = g['Factor_vinculo'].mean() if len(g) else np.nan
    # 20261126 (petición del usuario: "hay que medirlo"): con el vínculo emergente el factor ya no dice el parentesco,
    # así que la relación se reconstruye: padre (relaciones_S*.csv, tipo "padre": source = padre, target = hijo),
    # hermano (mismo padre), amigo (columna Es_amigo del regalo) y otro. Vale para cualquier VINCULO_MODO.
    pp = _pc_padres(carpeta)
    padre_de = dict(zip(pp['target'].astype(int), pp['source'].astype(int)))
    am = _pc_csv(carpeta, 'regalos_menores', ['Es_amigo'])['Es_amigo'].to_numpy()   # misma lectura, mismas filas que g
    pr = g['Receptor_ID'].astype(int).map(padre_de)
    pd_ = g['Donador_ID'].astype(int).map(padre_de)
    relacion = np.where(pr == g['Donador_ID'].astype(int), 'padre',
               np.where(pr.notna() & (pd_ == pr), 'hermano', np.where(am == 1, 'amigo', 'otro')))
    g = g.assign(Relacion=relacion)
    h = g[g['Receptor_Huerfano'] == 1]
    cp = g[g['Receptor_Huerfano'] == 0]                  # menores con padre vivo
    for n in ('padre', 'hermano', 'amigo', 'otro'):
        for rec in ('E', 'S'):
            t = g[g['Tipo'].str.startswith(rec)]
            f[f'pct_{rec}_a_menores_de_{n}'] = 100 * (t['Relacion'] == n).mean() if len(t) else np.nan
            f[f'pct_{rec}_cantidad_a_menores_de_{n}'] = 100 * t.loc[t['Relacion'] == n, 'Cantidad'].sum() / t['Cantidad'].sum() if len(t) and t['Cantidad'].sum() > 0 else np.nan
            t = cp[cp['Tipo'].str.startswith(rec)]
            f[f'pct_{rec}_a_menores_con_padre_vivo_de_{n}'] = 100 * (t['Relacion'] == n).mean() if len(t) else np.nan
            if n != 'padre':                             # un huérfano no tiene padre vivo que le regale
                t = h[h['Tipo'].str.startswith(rec)]
                f[f'pct_{rec}_a_huerfanos_de_{n}'] = 100 * (t['Relacion'] == n).mean() if len(t) else np.nan
        f[f'factor_vinculo_medio_de_{n}'] = g.loc[g['Relacion'] == n, 'Factor_vinculo'].mean() if (g['Relacion'] == n).any() else np.nan
    mm = g[g['Donador_Edad_Anos'] < 12]              # entre menores: los únicos pares que pueden ser recíprocos
    par = set(zip(mm['Donador_ID'], mm['Receptor_ID']))
    nodir = {tuple(sorted(p)) for p in par}
    f['pct_pares_de_menores_con_ayuda_mutua'] = 100 * sum((b, a_) in par and (a_, b) in par for a_, b in nodir) / max(len(nodir), 1)
    # mortalidad como tasa
    f['muertes_menores_por_100_persona_anio'] = 100 * 365 * (m['Edad_Anos'] < 12).sum() / max(men, 1)
    f['muertes_adultos_por_100_persona_anio'] = 100 * 365 * (m['Edad_Anos'] >= 12).sum() / max(adu, 1)
    nac = m[(m['Tick'] - m['Edad_Dias'] > 0) & (m['Edad_Dias'] < 365)]
    f['muertes_menores_de_1_por_100_nacidos'] = 100 * len(nac) / max(j['nacimientos_totales'], 1)
    # 20261125 (petición del usuario: "medir el comportamiento y situación de quienes llegan a cero"): la velocidad
    # compuesta se acerca a cero sin tocarlo, así que se miden dos grupos: lentos (velocidad < 0.25, se mueven menos de
    # un día de cada cuatro) y casi inmóviles (< 0.1). Requiere la columna Velocidad (simulador desde el 25 nov).
    fo = glob.glob(os.path.join(glob.escape(carpeta), 'agentes_foto_S*.csv'))
    mv = glob.glob(os.path.join(glob.escape(carpeta), 'muertes_S*.csv'))
    if fo and mv:
        a = pd.read_csv(fo[0], comment='#')
        q = pd.read_csv(mv[0], comment='#')
        if 'Velocidad' in a.columns and 'Velocidad' in q.columns:
            ad = a[a['Edad_Anos'] >= 12]
            for nom, lim in (('lentos', 0.25), ('casi_inmoviles', 0.1)):
                g_ = ad[ad['Velocidad'] < lim]
                f[f'{nom}_pct_fotos_adultas'] = 100 * len(g_) / max(len(ad), 1)
                for col in ('Energia', 'Seguridad', 'Social', 'Estima', 'N_amigos', 'Familiares_vivos', 'Energia_extraida', 'Energia_recibida'):
                    f[f'{nom}_{col}_mediana'] = g_[col].median() if len(g_) else np.nan
                    f[f'resto_adultos_{col}_mediana'] = ad.loc[ad['Velocidad'] >= lim, col].median() if len(ad) else np.nan
                mq = q[q['Velocidad'] < lim]
                f[f'{nom}_muertes'] = len(mq)
                for causa, patron in (('hambre', 'energ'), ('probabilidad', 'probabilidad'), ('ruleta', 'ruleta')):
                    f[f'{nom}_muertes_por_{causa}'] = int(mq['Causa'].astype(str).str.contains(patron).sum())
                f[f'{nom}_edad_media_al_morir'] = mq['Edad_Anos'].mean() if len(mq) else np.nan
            f['velocidad_minima_observada'] = float(min(a['Velocidad'].min(), q['Velocidad'].min()))
        # 20261126 (pregunta del usuario: "¿tenemos información para medir el comportamiento por grupo de edad?"): sí,
        # la foto anual trae la edad. OJO: en la base la velocidad depende SOLO de la edad, así que "lentos" (< 0.25)
        # son exactamente los mayores de 71.5 años y "casi inmóviles" (< 0.1) los mayores de 96.6. El efecto de la
        # velocidad, separado del de la edad, sale de comparar el mismo grupo de edad entre E1 y E25 (velocidad vejez).
        for nom, lo, hi in (('g00_12', 0, 12), ('g12_33', 12, 33.5), ('g33_55', 33.5, 55), ('g55_71', 55, 71.5),
                            ('g71_96', 71.5, 96.6), ('g96_mas', 96.6, 1e9)):
            g_ = a[(a['Edad_Anos'] >= lo) & (a['Edad_Anos'] < hi)]
            f[f'edad_{nom}_pct_fotos'] = 100 * len(g_) / max(len(a), 1)
            for col in ('Energia', 'Seguridad', 'Social', 'Estima', 'N_amigos', 'Familiares_vivos', 'Energia_extraida',
                        'Energia_recibida', 'Seguridad_extraida', 'Seguridad_recibida', 'N_contactos_distintos'):
                if col in g_.columns:
                    f[f'edad_{nom}_{col}_mediana'] = g_[col].median() if len(g_) else np.nan
            mq = q[(q['Edad_Anos'] >= lo) & (q['Edad_Anos'] < hi)]
            f[f'edad_{nom}_muertes'] = len(mq)
            for causa, patron in (('hambre', 'energ'), ('probabilidad', 'probabilidad'), ('ruleta', 'ruleta')):
                f[f'edad_{nom}_muertes_por_{causa}'] = int(mq['Causa'].astype(str).str.contains(patron).sum())
    return f


MM_GRUPOS = (('0_1', 0, 1), ('1_5', 1, 5), ('5_12', 5, 12))
MM_COLS = ('Energy', 'Security', 'Social', 'Esteem', 'Num_Amigos', 'Num_Familiares_Vivos')
MM_FOTO = {'Energy': 'Energia', 'Security': 'Seguridad', 'Social': 'Social', 'Esteem': 'Estima',
           'Num_Amigos': 'N_amigos', 'Num_Familiares_Vivos': 'Familiares_vivos'}


def mm_corrida(carpeta):
    """20261126 (usuario: la mortalidad infantil "no es aceptable"; "¿Tenemos forma de conocer los valores de sus
    satisfactores?"). Muertes de menores de 12 años: cuántas son de fundadores (nacieron antes del día 1) y cuántas de
    nacidos en la corrida, a qué edad mueren, y sus satisfactores, amigos y familiares al morir (perfil_muerte_S*.csv)
    contra los de los menores VIVOS de la misma edad en la foto anual (agentes_foto_S*.csv). Funciona con corridas
    sin terminar (lee lo que ya se escribió)."""
    a_ = lambda p: glob.glob(os.path.join(glob.escape(carpeta), p))
    m = pd.read_csv(a_('muertes_S*.csv')[0], usecols=['Agente_ID', 'Tick', 'Edad_Dias', 'Edad_Anos', 'Causa'])
    pm = pd.read_csv(a_('perfil_muerte_S*.csv')[0], usecols=['Agente_ID'] + list(MM_COLS) + ['Num_Hijos'])
    m = m.merge(pm.drop_duplicates('Agente_ID'), on='Agente_ID', how='left')
    m['nacido'] = (m['Tick'] - m['Edad_Dias']) > 0
    fo = pd.read_csv(a_('agentes_foto_S*.csv')[0], usecols=lambda c: c in {'Tick', 'Edad_Anos', *MM_FOTO.values()})
    for c in MM_FOTO.values():          # corridas viejas sin N_amigos o Familiares_vivos en la foto
        if c not in fo.columns:
            fo[c] = np.nan
    nac = 0
    dd = a_('diagnostico_demografico_S*.csv')
    if dd:
        nac = int(pd.read_csv(dd[0], usecols=['Nacimientos_Tick'])['Nacimientos_Tick'].sum())
    T = int(max(m['Tick'].max(), fo['Tick'].max()))
    f = dict(carpeta=carpeta, dias_leidos=T, muertes=len(m), nacimientos=nac,
             muertes_menores=int((m['Edad_Anos'] < 12).sum()),
             muertes_menores_fundadores=int(((m['Edad_Anos'] < 12) & ~m['nacido']).sum()),
             muertes_menores_nacidos=int(((m['Edad_Anos'] < 12) & m['nacido']).sum()))
    f['pct_muertes_que_son_menores'] = 100 * f['muertes_menores'] / max(len(m), 1)
    nm = m[m['nacido']]
    f['nacidos_muertos_antes_7_dias'] = int((nm['Edad_Dias'] < 7).sum())
    f['nacidos_muertos_antes_30_dias'] = int((nm['Edad_Dias'] < 30).sum())
    f['nacidos_muertos_antes_1_anio'] = int((nm['Edad_Dias'] < 365).sum())
    f['pct_nacidos_muertos_antes_1_anio'] = 100 * f['nacidos_muertos_antes_1_anio'] / max(nac, 1)
    f['edad_mediana_al_morir_nacidos_menores_dias'] = nm.loc[nm['Edad_Anos'] < 12, 'Edad_Dias'].median()
    for g, lo, hi in MM_GRUPOS:
        mu = nm[(nm['Edad_Anos'] >= lo) & (nm['Edad_Anos'] < hi)]
        vi = fo[(fo['Edad_Anos'] >= lo) & (fo['Edad_Anos'] < hi)]
        f[f'm{g}_muertes_nacidos'] = len(mu)
        for c in MM_COLS:
            f[f'm{g}_{c}_al_morir'] = mu[c].median() if len(mu) else np.nan
            f[f'm{g}_{c}_vivos'] = vi[MM_FOTO[c]].median() if len(vi) else np.nan
            f[f'm{g}_pct_muertos_con_{c}_cero'] = 100 * (mu[c] <= 0).mean() if len(mu) else np.nan
    return f


def mm_lote(raiz, salida=None, n_proc=None):
    """Escribe <raiz>/_posproceso/Muertes_menores/por_corrida.csv para todas las carpetas con muertes_S*.csv."""
    carpetas = sorted({os.path.dirname(p) for p in glob.glob(os.path.join(glob.escape(raiz), '**', 'muertes_S*.csv'), recursive=True)
                       if os.sep + '_' not in p[len(raiz):]})
    salida = salida or os.path.join(raiz, '_posproceso', 'Muertes_menores')
    os.makedirs(salida, exist_ok=True)
    d = pd.DataFrame([mm_corrida(c) for c in carpetas])
    d['carpeta'] = [os.path.relpath(c, raiz) for c in d['carpeta']]
    d.to_csv(os.path.join(salida, 'por_corrida.csv'), index=False, encoding='utf-8-sig')
    with open(os.path.join(salida, 'LEEME.txt'), 'w', encoding='utf-8') as fh:
        fh.write("Muertes de menores de 12 años (Analytics --muertes-menores, 26 nov 2026).\n"
                 "fundadores = nacieron antes del día 1; nacidos = nacieron durante la corrida.\n"
                 "mG_<satisfactor>_al_morir: mediana al morir de los nacidos del grupo de edad G (años 0_1, 1_5, 5_12).\n"
                 "mG_<satisfactor>_vivos: mediana de los menores vivos de esa edad en la foto anual.\n"
                 "Si dias_leidos < días de la corrida, la corrida no había terminado: son datos parciales.\n")
    print(d.T.to_string())
    return d


def es_lote(raiz, salida=None, n_proc=None):
    """Indicadores de estructura social de todas las corridas bajo `raiz` (salida en _posproceso)."""
    from multiprocessing import Pool
    carpetas = sorted({os.path.dirname(p) for p in glob.glob(os.path.join(glob.escape(raiz), '**', 'resultado.json'), recursive=True)
                       if os.sep + '_' not in p[len(raiz):]})
    salida = salida or os.path.join(raiz, '_posproceso')
    os.makedirs(salida, exist_ok=True)
    with Pool(n_proc or max(1, (os.cpu_count() or 2) - 2)) as pool:
        d = pd.DataFrame([dict(carpeta=os.path.relpath(c, raiz), **f) for c, f in zip(carpetas, pool.map(es_corrida, carpetas))])
    d.to_csv(os.path.join(salida, 'estructura_social_por_corrida.csv'), index=False, encoding='utf-8-sig')
    print(len(d), 'corridas ->', os.path.join(salida, 'estructura_social_por_corrida.csv'))
    return d


def pc_piloto_coetaneidad(raiz_piloto, raiz_previo, salida=None):
    """Piloto 08 (código corregido): valida las 36 corridas, resume las largas por modo de coetaneidad y
    regla del parto, y mide en las cortas cuánto cambió el código (mismas semillas que control y C del
    piloto 07). Con 3 semillas por grupo no hay prueba estadística posible en las largas."""
    salida = salida or os.path.join(raiz_piloto, '_posproceso')
    os.makedirs(salida, exist_ok=True)
    esc = lambda d, n: d.to_csv(os.path.join(salida, n), index=False, encoding='utf-8-sig')

    def fila(c, **extra):
        j = json.load(open(os.path.join(c, 'resultado.json'), encoding='utf-8'))
        m = ma_corrida(c)[0]
        ed = _pc_csv(c, 'censo_final', ['Edad_Dias'])['Edad_Dias']
        s = _pc_csv(c, 'datos_simulacion', ['Tick', 'Poblacion_Total', 'Seguridad_avg'])
        v = lambda k: j.get(k)
        return dict(extra, edad=float(j['edad']), semilla=j['semilla'], dias=j['dias'], poblacion=v('poblacion_final'),
                    pob_min=v('poblacion_min_historico'), pob_max=v('poblacion_maxima_historico'),
                    nacimientos=v('nacimientos_totales'), muertes=v('muertes_totales'), gini=v('gini_final'), cv_rel=v('cv_relacional_final'),
                    seguridad=v('seguridad_promedio_final'), seg_min_serie=s['Seguridad_avg'].min(),
                    seg_media_ultimo_tercio=s.loc[s['Tick'] > j['dias'] * 2 / 3, 'Seguridad_avg'].mean(),
                    energia=v('recursos_promedio_final'), social=v('social_promedio_final'), estima=v('estima_promedio_final'),
                    ar=v('ar_count_final'), ventas=v('mercado_ventas_total'),
                    adultos_12=int((ed >= 12 * 365).sum()), adultos_18=int((ed >= 18 * 365).sum()), edad_max=ed.max() / 365 if len(ed) else 0,
                    **{k: m[k] for k in ('partos_mortales', 'muertes_menores', 'menores_hambre', 'muertes_adultas', 'adultas_hambre')},
                    problemas='; '.join(_pd_revisar(c))), s.assign(**extra, semilla=j['semilla'])
    filas, series = [], []
    for rj in sorted(glob.glob(os.path.join(raiz_piloto, '*', '*', '*', 'resultado.json'))):
        c = os.path.dirname(rj)
        grupo = os.path.basename(os.path.dirname(c))
        modo, regla = grupo.rsplit('_', 1)
        f, s = fila(c, tipo=os.path.basename(os.path.dirname(os.path.dirname(c))), codigo='corregido', modo=modo, regla=regla)
        filas.append(f)
        series.append(s)
    d = pd.DataFrame(filas)
    for regla, brazo in (('original', 'control'), ('dote', 'C')):
        for _, x in d[(d['tipo'] == 'cortas') & (d['regla'] == regla)].iterrows():
            c = os.path.join(raiz_previo, brazo, f"E1_edad{x['edad']}_semilla{x['semilla']}")
            if os.path.exists(os.path.join(c, 'resultado.json')):
                filas.append(fila(c, tipo='cortas', codigo='anterior', modo='bandas_comoda', regla=regla)[0])
    d = pd.DataFrame(filas)
    esc(d, 'por_corrida.csv')
    ser = pd.concat(series)
    esc(ser[ser['tipo'] == 'largas'], 'series_poblacion_seguridad_largas.csv')
    pd.set_option('display.width', 260, 'display.max_columns', 30, 'display.max_rows', 500)
    print('Corridas:', d.groupby(['tipo', 'codigo']).size().to_dict(), '| con problemas:', int((d['problemas'] != '').sum()))
    print(d.loc[d['problemas'] != '', ['tipo', 'codigo', 'modo', 'regla', 'edad', 'semilla', 'problemas']].to_string(index=False))
    num = [k for k in d.columns if k not in ('tipo', 'codigo', 'modo', 'regla', 'edad', 'semilla', 'dias', 'problemas')]
    lg = d[d['tipo'] == 'largas'].groupby(['modo', 'regla'])[num].agg(lambda x: ' / '.join(f'{v:.3g}' for v in x)).T
    esc(lg.reset_index(), 'largas_valores_por_semilla.csv')
    print(lg.to_string())
    cor = d[d['tipo'] == 'cortas'].pivot_table(index=['regla', 'edad', 'semilla'], columns='codigo', values=num)
    out = pd.DataFrame([dict(regla=r, variable=v, pares=len(g), anterior=g[(v, 'anterior')].mean(), corregido=g[(v, 'corregido')].mean(),
                             sube=int((g[(v, 'corregido')] > g[(v, 'anterior')]).sum()), baja=int((g[(v, 'corregido')] < g[(v, 'anterior')]).sum()))
                        for r, g in cor.groupby(level='regla') for v in num])
    out['cambio_pct'] = 100 * (out['corregido'] / out['anterior'] - 1)
    esc(out, 'cortas_codigo_anterior_vs_corregido.csv')
    print(out.round(3).to_string(index=False))
    s = ser[(ser['tipo'] == 'largas') & (ser['Tick'] % 1000 == 0)].groupby(['modo', 'regla', 'Tick'])['Poblacion_Total'].mean().unstack('Tick')
    print(s.round(0).to_string())


PM_FRANJAS = ['0_1', '1_5', '5_12', '12_18', '18_30', '30_45', '45_65', '65_plus']
PM_TERMINOS = ['energy', 'security', 'social', 'esteem', 'familia', 'amistad', 'contactos_amigos']


def pm_piso_muerte(raiz_piloto, salida=None):
    """Piloto 25 (1 dic 2026, petición del usuario): ¿qué parte de las muertes de 5 a 30 años viene de tener un
    término de protección en el piso de la fórmula de muerte, log(0.001) = -6.9?

    Usa dos archivos nuevos del simulador: exposicion_piso (cada evaluación semanal de muerte, por franja de edad,
    con y sin algún término en el piso) y las columnas nuevas de perfil_muerte (D, P y cada término al morir).
    Cada evaluación semanal equivale a 7 días de exposición, así que la tasa anual de cada grupo es
    muertes / (evaluaciones x 7 / 365). Las muertes por agotamiento de Energía se cuentan aparte, porque no pasan
    por el sorteo. Límite: comparar a quien tiene un término en el piso con quien no lo tiene no aísla el efecto
    del piso, porque quien está en el piso puede estar peor en otras cosas también."""
    salida = salida or os.path.join(raiz_piloto, '_posproceso')
    os.makedirs(salida, exist_ok=True)
    esc = lambda d, n: d.to_csv(os.path.join(salida, n), index=False, encoding='utf-8-sig')
    sorteo = 'probabilidad de muerte (evaluación directa)'
    corte = pd.cut  # franja de edad de cada muerte, con los mismos límites del simulador
    bordes = [0, 1, 5, 12, 18, 30, 45, 65, np.inf]

    expos, muertes = [], []
    for rj in sorted(glob.glob(os.path.join(raiz_piloto, '*', 'resultado.json'))):
        c = os.path.dirname(rj)
        sem = json.load(open(rj, encoding='utf-8'))['semilla']
        e = pd.read_csv(glob.glob(os.path.join(c, 'exposicion_piso_S*.csv'))[0])
        expos.append(e.drop(columns=['Simulacion_ID', 'Tick']).groupby('Franja').sum().reset_index().assign(semilla=sem))
        m = pd.read_csv(glob.glob(os.path.join(c, 'perfil_muerte_S*.csv'))[0], keep_default_na=False)
        m['Franja'] = corte(m['Edad_Anos'], bordes, right=False, labels=PM_FRANJAS).astype(str)
        m['semilla'] = sem
        muertes.append(m)
    e, m = pd.concat(expos), pd.concat(muertes)
    m['sorteo'] = m['Causa'] == sorteo
    m['con_piso'] = m['sorteo'] & (m['Terminos_En_Piso'] != '')
    m['sin_piso'] = m['sorteo'] & (m['Terminos_En_Piso'] == '')
    m['otra_causa'] = ~m['sorteo']
    print(f"Corridas: {m['semilla'].nunique()} | muertes: {len(m)} | por sorteo: {int(m['sorteo'].sum())}")
    print('Causas:', m['Causa'].value_counts().to_dict())

    def tabla(grupos_e, grupos_m, etiqueta):
        E = e.assign(g=e['Franja'].map(grupos_e)).dropna(subset=['g']).groupby('g').sum(numeric_only=True)
        M = m.assign(g=m['Franja'].map(grupos_m)).dropna(subset=['g']).groupby('g')[['sorteo', 'con_piso', 'sin_piso', 'otra_causa']].sum()
        t = E.join(M, how='left').fillna(0)
        anios = lambda n: n * 7 / 365
        t['anios_agente'] = anios(t['N_Eval'])
        t['pct_tiempo_con_piso'] = 100 * t['N_Con_Piso'] / t['N_Eval']
        t['tasa_total'] = (t['sorteo'] + t['otra_causa']) / t['anios_agente']
        t['tasa_sorteo'] = t['sorteo'] / t['anios_agente']
        t['tasa_con_piso'] = t['con_piso'] / anios(t['N_Con_Piso'])
        t['tasa_sin_piso'] = t['sin_piso'] / anios(t['N_Sin_Piso'])
        t['tasa_otra_causa'] = t['otra_causa'] / t['anios_agente']
        # lo que el sorteo debía dar según las P calculadas (control: debe parecerse a la tasa observada)
        t['P_media_con_piso'] = t['SumP_Con_Piso'] / t['N_Con_Piso']
        t['P_media_sin_piso'] = t['SumP_Sin_Piso'] / t['N_Sin_Piso']
        t['pct_muertes_sorteo_con_piso'] = 100 * t['con_piso'] / t['sorteo']
        # muertes de más: las que no habrían ocurrido si quien está en el piso muriera a la tasa de quien no lo está
        t['muertes_de_mas_por_piso'] = t['con_piso'] - t['tasa_sin_piso'] * anios(t['N_Con_Piso'])
        t['pct_de_todas_las_muertes'] = 100 * t['muertes_de_mas_por_piso'] / (t['sorteo'] + t['otra_causa'])
        t['tasa_total_sin_exceso'] = t['tasa_total'] - t['muertes_de_mas_por_piso'] / t['anios_agente']
        for n in PM_TERMINOS:
            t[f'pct_tiempo_piso_{n}'] = 100 * t[f'N_Piso_{n}'] / t['N_Eval']
        t = t.reset_index().rename(columns={'g': etiqueta})
        return t

    por_franja = tabla({f: f for f in PM_FRANJAS}, {f: f for f in PM_FRANJAS}, 'franja')
    junto = {'5_12': '5_30', '12_18': '5_30', '18_30': '5_30'}
    agregado = tabla(junto, junto, 'franja')
    t = pd.concat([por_franja, agregado], ignore_index=True)
    esc(t, 'piso_por_franja.csv')

    # semilla por semilla, solo 5 a 30 años: ¿el resultado se repite en cada corrida o lo cargan unas pocas?
    filas = []
    for sem in sorted(m['semilla'].unique()):
        e0, m0 = e, m
        e, m = e0[e0['semilla'] == sem], m0[m0['semilla'] == sem]
        x = tabla(junto, junto, 'franja').assign(semilla=sem)
        e, m = e0, m0
        filas.append(x)
    ps = pd.concat(filas, ignore_index=True)
    esc(ps, 'piso_5_30_por_semilla.csv')

    # qué términos están en el piso al morir, y cuánto pesa cada término en D, para 5 a 30 años
    m530 = m[m['sorteo'] & m['Franja'].isin(junto)]
    cuales = m530['Terminos_En_Piso'].replace('', '(ninguno)').value_counts().rename_axis('terminos_en_piso').reset_index(name='muertes')
    esc(cuales, 'piso_5_30_combinaciones.csv')
    medias = m530.groupby('con_piso')[['D', 'P_Muerte'] + [f'Term_{n}' for n in PM_TERMINOS] + ['Term_riesgo']].mean().T
    medias.columns = ['sin_piso' if not c else 'con_piso' for c in medias.columns]
    esc(medias.reset_index().rename(columns={'index': 'columna'}), 'piso_5_30_terminos_medios_al_morir.csv')

    pd.set_option('display.width', 260, 'display.max_columns', 40)
    col = ['franja', 'anios_agente', 'pct_tiempo_con_piso', 'tasa_total', 'tasa_otra_causa', 'tasa_con_piso', 'tasa_sin_piso',
           'P_media_con_piso', 'P_media_sin_piso', 'pct_muertes_sorteo_con_piso', 'pct_de_todas_las_muertes', 'tasa_total_sin_exceso']
    print(t[col].round(3).to_string(index=False))
    print(t[['franja'] + [f'pct_tiempo_piso_{n}' for n in PM_TERMINOS]].round(1).to_string(index=False))
    print(ps[['semilla', 'pct_tiempo_con_piso', 'tasa_total', 'tasa_con_piso', 'tasa_sin_piso', 'pct_de_todas_las_muertes', 'tasa_total_sin_exceso']].round(3).to_string(index=False))
    print(cuales.to_string(index=False))
    print(medias.round(2).to_string())
    return t


SG_CANALES = ['consumo', 'hacinamiento', 'tecnologia', 'parto', 'regalo', 'movimiento']


def sg_salidas_seguridad(raiz_piloto, salida=None):
    """Piloto 26 (1 dic 2026, petición del usuario): ¿por qué los agentes de 5 a 30 años se quedan sin Seguridad?

    Usa la foto anual (agentes_foto): las columnas acumuladas desde el nacimiento se restan contra la foto del año
    anterior del mismo agente, para tener lo que entró (extraída de parches, recibida de otros agentes) y lo que salió
    por cada canal (consumo diario, hacinamiento, tecnología, parto, regalos dados) en ese año, y cuántos días del año
    empezó con la Seguridad en cero. Solo agentes con foto el año anterior (año completo observado)."""
    salida = salida or os.path.join(raiz_piloto, '_posproceso')
    os.makedirs(salida, exist_ok=True)
    esc = lambda d, n: d.to_csv(os.path.join(salida, n), index=False, encoding='utf-8-sig')
    acum = ['Seguridad_extraida', 'Seguridad_recibida', 'Seguridad_regalo_menor', 'Energia_extraida', 'Energia_recibida', 'Dias_seg_cero'] + \
           [f'Seg_sale_{c}' for c in SG_CANALES]
    F = []
    for rj in sorted(glob.glob(os.path.join(raiz_piloto, '*', 'resultado.json'))):
        c = os.path.dirname(rj)
        sem = json.load(open(rj, encoding='utf-8'))['semilla']
        f = pd.read_csv(glob.glob(os.path.join(c, 'agentes_foto_S*.csv'))[0]).sort_values(['Agente_ID', 'Tick'])
        if 'Seguridad_regalo_menor' not in f:  # piloto 26: antes de corregir el contador de regalos a menores
            f['Seguridad_regalo_menor'] = 0.0
        g = f.groupby('Agente_ID')
        f['tick_prev'] = g['Tick'].shift(1)
        f['seg_prev'] = g['Seguridad'].shift(1)
        for k in acum:
            f[k + '_anio'] = f[k] - g[k].shift(1)
        F.append(f.assign(semilla=sem))
    f = pd.concat(F)
    f = f[f['tick_prev'].notna() & ((f['Tick'] - f['tick_prev']) == 365)].copy()
    f['edad_medio_anio'] = f['Edad_Anos'] - 0.5
    f['franja'] = pd.cut(f['edad_medio_anio'], [0, 1, 5, 12, 18, 30, 45, 200], right=False,
                         labels=['0_1', '1_5', '5_12', '12_18', '18_30', '30_45', '45_mas']).astype(str)
    f['pct_dias_cero'] = 100 * f['Dias_seg_cero_anio'] / 365
    f['grupo'] = np.where(f['Dias_seg_cero_anio'] >= 30, 'con_cero_30d_o_mas', 'sin_cero')
    f['entra'] = f['Seguridad_extraida_anio'] + f['Seguridad_recibida_anio'] + f['Seguridad_regalo_menor_anio']
    f['sale'] = f[[f'Seg_sale_{c}_anio' for c in SG_CANALES]].sum(axis=1)
    f['saldo'] = f['Seguridad'] - f['seg_prev']
    f['cuadre'] = f['entra'] - f['sale'] - f['saldo']  # debe ser ~0 si están registradas todas las vías
    esc(f, 'seguridad_agente_anio.csv')

    cols = ['entra', 'Seguridad_extraida_anio', 'Seguridad_recibida_anio', 'Seguridad_regalo_menor_anio', 'sale'] + [f'Seg_sale_{c}_anio' for c in SG_CANALES] + \
           ['saldo', 'cuadre', 'Energia_extraida_anio', 'Energia_recibida_anio', 'Energia', 'Factor_tec', 'Densidad_local', 'Hijos']
    t = f.groupby(['franja', 'grupo'])[cols].mean()
    t.insert(0, 'agente_anios', f.groupby(['franja', 'grupo']).size())
    t.insert(1, 'pct_dias_cero_medio', f.groupby(['franja', 'grupo'])['pct_dias_cero'].mean())
    t = t.reset_index()
    esc(t, 'seguridad_flujos_por_franja.csv')
    # parte de cada canal en lo que sale, por franja
    p = f.groupby('franja')[[f'Seg_sale_{c}_anio' for c in SG_CANALES]].sum()
    p = (100 * p.div(p.sum(axis=1), axis=0)).reset_index()
    esc(p, 'seguridad_salidas_pct_por_canal.csv')
    pd.set_option('display.width', 260, 'display.max_columns', 40)
    orden = ['0_1', '1_5', '5_12', '12_18', '18_30', '30_45', '45_mas']
    t['o'] = t['franja'].map({k: i for i, k in enumerate(orden)})
    print(t.sort_values(['o', 'grupo']).drop(columns='o').round(1).T.to_string())
    print(p.round(1).to_string(index=False))
    print('Cuadre |entra - sale - saldo| medio:', round(f['cuadre'].abs().mean(), 3), '| máximo:', round(f['cuadre'].abs().max(), 3))
    # qué tanto de la población paga hacinamiento: el umbral es media + 1 DE de la densidad de TODAS las celdas
    d = pd.concat(pd.read_csv(x) for x in glob.glob(os.path.join(raiz_piloto, '*', 'densidad_umbral_S*.csv')))
    d['anio'] = d['Tick'] // 365
    dd = d.groupby('anio')[['N', 'Dens_media_parches', 'Umbral', 'Dens_media_agentes', 'Pct_agentes_sobre_umbral']].mean().reset_index()
    esc(dd, 'hacinamiento_por_anio.csv')
    print(dd.round(3).to_string(index=False))
    print('Agentes sobre el umbral de hacinamiento, promedio de todos los registros:', round(d['Pct_agentes_sobre_umbral'].mean(), 1), '%')
    return f


CM_NOMBRES_TERMINO = {'energy': 'Energía', 'security': 'Seguridad', 'social': 'Social', 'esteem': 'Estima', 'familia': 'familiares vivos',
                      'amistad': 'amigos', 'contactos_amigos': 'contactos con amigos'}


def _cm_clasificar(r):
    """Causa principal de UNA muerte (fila de perfil_muerte con las columnas del 1 dic 2026)."""
    if r['Causa'] == 'falta de energía':
        return 'Falta de Energía'
    if 'ruleta' in str(r['Causa']):
        return 'Edad extrema (100 años o más)'
    piso = [x for x in str(r['Terminos_En_Piso']).split('+') if x]
    if 'security' in piso and 'social' in piso:
        return 'Fórmula: Seguridad y Social en cero'
    if piso:
        return 'Fórmula: ' + ' y '.join(CM_NOMBRES_TERMINO.get(x, x) for x in piso) + ' en cero'
    # sin satisfactor en cero: el término que más empuja D hacia arriba (el más negativo de la protección, o el riesgo)
    terms = {n: r.get(f'Term_{n}', np.nan) for n in CM_NOMBRES_TERMINO}
    if all(pd.notna(v) and abs(v) < 1e-9 for v in terms.values()) and abs(r.get('Term_riesgo', 0.0) or 0.0) < 1e-9:
        # 20261201: todos los términos en 0 (suprimidos por falta de datos, o el agente exactamente en cada vara): D = 0, P = 0.5
        return 'Fórmula, nada en cero: todos los términos en 0 (D = 0, P = 0.5)'
    peor = min(terms, key=lambda n: terms[n] if pd.notna(terms[n]) else np.inf)
    if pd.notna(r.get('Term_riesgo')) and r['Term_riesgo'] > -terms[peor]:
        return 'Fórmula, nada en cero: por hijos (riesgo)'
    return f'Fórmula, nada en cero: debajo de la vara en {CM_NOMBRES_TERMINO[peor]}'


def cm_causa_muerte(raiz, salida=None):
    """1 dic 2026 (petición del usuario: "en el Analytics y en la tesis debemos evaluar la principal causa de muerte").

    Clasifica cada muerte de cada corrida de `raiz` (una carpeta por corrida, con perfil_muerte del 1 dic 2026 o
    posterior) en UNA causa principal:
      - Falta de Energía: la Energía llegó a cero (muerte mecánica, fuera del sorteo).
      - Edad extrema: el sorteo fijo de los 100 años o más.
      - Fórmula con un satisfactor en cero: murió en el sorteo semanal con al menos un término de protección en el
        piso log(0.001) = -6.9, es decir, con ese satisfactor en cero o casi (menos de una milésima de su vara).
      - Fórmula, nada en cero: murió en el sorteo sin ningún satisfactor en cero; se nombra el término más negativo,
        el que más subió su probabilidad (o el riesgo por hijos, si pesó más).
    Tasa = muertes / años-agente vividos en la franja (exposicion_edad, una fila por día). Por franja de edad y total."""
    salida = salida or os.path.join(raiz, '_posproceso')
    os.makedirs(salida, exist_ok=True)
    M, anios = [], {}
    for rj in sorted(glob.glob(os.path.join(raiz, '*', 'resultado.json'))):
        c = os.path.dirname(rj)
        m = pd.read_csv(glob.glob(os.path.join(c, 'perfil_muerte_S*.csv'))[0], keep_default_na=False)
        if 'Terminos_En_Piso' not in m:
            raise ValueError(f'{c}: perfil_muerte sin las columnas de la fórmula (código anterior al 1 dic 2026)')
        M.append(m)
        e = pd.read_csv(glob.glob(os.path.join(c, 'exposicion_edad_S*.csv'))[0])
        for col in [k for k in e.columns if k.startswith('Pob_')]:
            anios[col[4:]] = anios.get(col[4:], 0.0) + e[col].sum() / 365.0
    m = pd.concat(M)
    for k in ['D', 'Term_riesgo'] + [f'Term_{n}' for n in CM_NOMBRES_TERMINO]:
        m[k] = pd.to_numeric(m[k], errors='coerce')
    m['causa_principal'] = m.apply(_cm_clasificar, axis=1)
    m['franja'] = pd.cut(m['Edad_Anos'], [0, 1, 5, 12, 18, 30, 45, 65, np.inf], right=False,
                         labels=['0_1', '1_5', '5_12', '12_18', '18_30', '30_45', '45_65', '65_plus']).astype(str)
    t = m.groupby(['franja', 'causa_principal']).size().rename('muertes').reset_index()
    tot = m.groupby('franja').size()
    t['pct_de_las_muertes_de_la_franja'] = 100 * t['muertes'] / t['franja'].map(tot)
    t['anios_agente_franja'] = t['franja'].map(anios)
    t['tasa_por_anio_agente'] = t['muertes'] / t['anios_agente_franja']
    g = m.groupby('causa_principal').size().rename('muertes').reset_index()
    g['pct_de_todas'] = 100 * g['muertes'] / len(m)
    g = g.sort_values('muertes', ascending=False)
    t.to_csv(os.path.join(salida, 'causa_muerte_por_franja.csv'), index=False, encoding='utf-8-sig')
    g.to_csv(os.path.join(salida, 'causa_muerte_total.csv'), index=False, encoding='utf-8-sig')
    m[['Tick', 'Agente_ID', 'Edad_Anos', 'franja', 'Causa', 'causa_principal', 'D', 'P_Muerte', 'Terminos_En_Piso']].to_csv(
        os.path.join(salida, 'causa_muerte_por_muerte.csv'), index=False, encoding='utf-8-sig')
    pd.set_option('display.width', 260, 'display.max_columns', 40, 'display.max_colwidth', 70)
    print(f'Corridas: {len(M)} | muertes: {len(m)}')
    print(g.round(1).to_string(index=False))
    orden = ['0_1', '1_5', '5_12', '12_18', '18_30', '30_45', '45_65', '65_plus']
    pv = t.pivot(index='causa_principal', columns='franja', values='pct_de_las_muertes_de_la_franja')
    pv = pv[[o for o in orden if o in pv.columns]].fillna(0)
    print('\n% de las muertes de cada franja:'); print(pv.round(1).to_string())
    pt = t.pivot(index='causa_principal', columns='franja', values='tasa_por_anio_agente')
    pt = pt[[o for o in orden if o in pt.columns]].fillna(0)
    print('\nMuertes por año-agente vivido en la franja:'); print(pt.round(3).to_string())
    print('\nCausa principal por franja:', {f: pv[f].idxmax() for f in pv.columns})
    return t, g


def pz_punto_cero(raiz, salida=None):
    """1 dic 2026 (petición del usuario: "Revisemos primero el asunto del punto cero"). Con el reparto de D de TODAS las
    evaluaciones semanales de muerte (archivo distribucion_D, intervalos de 0.25, por franja de edad), calcula qué
    mortalidad anual por la fórmula darían distintas maneras de pasar de D a P, con las MISMAS evaluaciones:
      actual:          P = 1/(1+e^-D)            (D = 0 da P = 0.5)
      restar_0.5:      P = max(0, 1/(1+e^-D) - 0.5)   (propuesta del usuario: quien está en su vara no muere por la fórmula)
      base_1pct:       P = 1/(1+e^-(D - ln 99))  (D = 0 da P = 0.01, el ~1 %/año de Gurven y Kaplan 2007, p. 348)
    P es una tasa anual (el sorteo semanal usa P/52); la probabilidad anual es 1 - e^-P. LÍMITE: es un cálculo estático:
    si la fórmula cambiara, los agentes vivirían otras trayectorias (otros D), así que esto da el orden de magnitud del
    efecto directo, no el resultado de una corrida. No incluye las muertes por falta de Energía."""
    salida = salida or os.path.join(raiz, '_posproceso')
    os.makedirs(salida, exist_ok=True)
    d = pd.concat(pd.read_csv(x) for x in glob.glob(os.path.join(raiz, '*', 'distribucion_D_S*.csv')))
    d = d.groupby(['Franja', 'D_desde'])['N_eval'].sum().reset_index()
    d['D'] = d['D_desde'] + 0.125
    sig = lambda z: 1.0 / (1.0 + np.exp(-z))
    formas = {'actual': lambda D: sig(D), 'restar_0.5': lambda D: np.maximum(0.0, sig(D) - 0.5),
              'base_1pct': lambda D: sig(D - np.log(99.0))}
    filas = []
    for fr, g in d.groupby('Franja'):
        n = g['N_eval'].sum()
        fila = dict(franja=fr, evaluaciones=int(n), anios_agente=n * 7 / 365, D_mediana=float(np.repeat(g['D'], g['N_eval']).median()),
                    pct_D_mayor_0=100 * g.loc[g['D'] > 0, 'N_eval'].sum() / n)
        for nom, f in formas.items():
            tasa = float((f(g['D'].values) * g['N_eval'].values).sum() / n)
            fila[f'prob_anual_{nom}'] = 1 - np.exp(-tasa)
        filas.append(fila)
    t = pd.DataFrame(filas)
    orden = {k: i for i, k in enumerate(['0_1', '1_5', '5_12', '12_18', '18_30', '30_45', '45_65', '65_plus'])}
    t = t.sort_values('franja', key=lambda s: s.map(orden))
    t.to_csv(os.path.join(salida, 'punto_cero_mortalidad_formula.csv'), index=False, encoding='utf-8-sig')
    pd.set_option('display.width', 260, 'display.max_columns', 40)
    print(t.round(3).to_string(index=False))
    ej = pd.DataFrame({'D': [-6.9, -2, -1, 0, 1, 2, 6.9]})
    for nom, f in formas.items():
        ej[nom] = f(ej['D'].values)
    print('\nP según D (tasa anual):'); print(ej.round(4).to_string(index=False))
    return t


def tg_desigualdad_tecnologia(carpetas, salida):
    """1 dic 2026 (petición del usuario: "Necesitamos un gini y un cv para el nivel tecnológico"). Con la foto anual de
    cada agente vivo (agentes_foto), calcula por corrida y por año el Gini y el coeficiente de variación (desviación
    estándar / media) de dos medidas: el factor tecnológico T (lo que rinde cada unidad de Energía extraída de un
    renovable) y el nivel tecnológico (entero, cuántas veces ha subido). Luego promedia entre corridas, por piloto."""
    os.makedirs(salida, exist_ok=True)
    filas = []
    for nombre, raiz in carpetas.items():
        for rj in sorted(glob.glob(os.path.join(raiz, '*', 'resultado.json'))):
            sem = json.load(open(rj, encoding='utf-8'))['semilla']
            f = pd.read_csv(glob.glob(os.path.join(os.path.dirname(rj), 'agentes_foto_S*.csv'))[0])
            for tick, g in f.groupby('Tick'):
                fila = dict(piloto=nombre, semilla=sem, anio=int(tick // 365), n=len(g))
                for col, et in (('Factor_tec', 'T'), ('Nivel_tec', 'nivel')):
                    x = g[col].astype(float)
                    fila[f'{et}_media'] = x.mean()
                    fila[f'{et}_gini'] = _l21_gini(x)
                    fila[f'{et}_cv'] = x.std(ddof=0) / x.mean() if x.mean() > 0 else np.nan
                filas.append(fila)
    d = pd.DataFrame(filas)
    d.to_csv(os.path.join(salida, 'desigualdad_tecnologia_por_corrida_anio.csv'), index=False, encoding='utf-8-sig')
    r = d.groupby(['piloto', 'anio'])[['n', 'T_media', 'T_gini', 'T_cv', 'nivel_media', 'nivel_gini', 'nivel_cv']].mean().reset_index()
    r.to_csv(os.path.join(salida, 'desigualdad_tecnologia_por_anio.csv'), index=False, encoding='utf-8-sig')
    pd.set_option('display.width', 260, 'display.max_columns', 40)
    for col in ['T_media', 'T_gini', 'T_cv', 'nivel_gini', 'nivel_cv']:
        print(f'\n{col} (promedio de las corridas, por año):')
        print(r.pivot(index='anio', columns='piloto', values=col)[list(carpetas)].round(3).to_string())
    return d


def hc_comparar_hacinamiento(carpetas, salida):
    """Pilotos 26-28 (1 dic 2026): compara la base (hacinamiento relativo), el diagnóstico sin quitar Seguridad ni Social
    por hacinamiento y el hacinamiento en la misma celda (Sphere, luego regla de Sugarscape); sirve para cualquier lista de pilotos. Mismas 12 semillas en cada uno. Por piloto: tasa anual
    de muerte por franja (todas las causas, por año-agente), tiempo con algún término de muerte en el piso, Seguridad que
    sale por hacinamiento, población final y nacimientos. Semilla por semilla para la población final."""
    import contextlib, io
    os.makedirs(salida, exist_ok=True)
    filas, pob = [], []
    for nombre, c in carpetas.items():
        with contextlib.redirect_stdout(io.StringIO()):
            t = pm_piso_muerte(c)
            f = sg_salidas_seguridad(c)
        for _, r in t.iterrows():
            filas.append(dict(piloto=nombre, franja=r['franja'], tasa_total=r['tasa_total'], prob_anual=1 - np.exp(-r['tasa_total']),
                              pct_tiempo_con_piso=r['pct_tiempo_con_piso'], pct_tiempo_piso_security=r['pct_tiempo_piso_security'],
                              pct_tiempo_piso_social=r['pct_tiempo_piso_social']))
        sal = f.groupby('franja')[['Seg_sale_hacinamiento_anio', 'sale', 'entra', 'pct_dias_cero']].mean()
        for fr, r in sal.iterrows():
            filas.append(dict(piloto=nombre, franja=fr, seg_sale_hacinamiento=r['Seg_sale_hacinamiento_anio'], seg_sale_total=r['sale'],
                              seg_entra=r['entra'], pct_dias_seg_cero=r['pct_dias_cero']))
        for rj in sorted(glob.glob(os.path.join(c, '*', 'resultado.json'))):
            j = json.load(open(rj, encoding='utf-8'))
            pob.append(dict(piloto=nombre, semilla=j['semilla'], poblacion_final=j.get('poblacion_final'),
                            nacimientos=j.get('nacimientos_totales'), muertes=j.get('muertes_totales')))
    d = pd.DataFrame(filas).groupby(['piloto', 'franja']).first().reset_index()
    p = pd.DataFrame(pob)
    d.to_csv(os.path.join(salida, 'comparacion_por_franja.csv'), index=False, encoding='utf-8-sig')
    p.to_csv(os.path.join(salida, 'comparacion_poblacion_por_semilla.csv'), index=False, encoding='utf-8-sig')
    pd.set_option('display.width', 260, 'display.max_columns', 40)
    orden = list(carpetas)
    for col in ['prob_anual', 'pct_tiempo_con_piso', 'pct_dias_seg_cero', 'seg_sale_hacinamiento', 'seg_entra', 'seg_sale_total']:
        x = d.pivot(index='franja', columns='piloto', values=col)[orden]
        x = x.reindex([k for k in ['0_1', '1_5', '5_12', '12_18', '18_30', '5_30', '30_45', '45_mas', '45_65'] if k in x.index])
        print(f'\n{col}:'); print(x.round(3).to_string())
    print('\nPoblación final y nacimientos (media, mín-máx):')
    print(p.groupby('piloto')[['poblacion_final', 'nacimientos', 'muertes']].agg(['mean', 'min', 'max']).reindex(orden).round(1).to_string())
    w = p.pivot(index='semilla', columns='piloto', values='poblacion_final')[orden]
    print(w.to_string())
    return d, p



# 20261202 (petición del usuario: "consideremos usar esos mecanismos, tanto en el analytics como en la tesis"):
# validación demográfica contra referencias humanas de cazadores-recolectores.
#  - Curva de mortalidad por edad: modelo de Siler, h(x) = a1*e^(-b1*x) + a2 + a3*e^(b3*x), parámetros del promedio de
#    cazadores-recolectores de Gurven y Kaplan (2007), Tabla 2, p. 327 (Hadza, Ache, Hiwi, !Kung, Agta).
#  - Fecundidad: Kaplan, Hill, Lancaster y Hurtado (2000), Tabla 1, p. 158, media de forrajeras (Ache, Hadza, Hiwi,
#    !Kung): supervivencia a 15 años 0.60, edad media al primer hijo 19.7, al último 39.0, intervalo entre nacimientos
#    41.3 meses (tras un hijo que sobrevive).
# OJO metodológico: si la curva de Siler se usa para calibrar la fórmula de muerte, la mortalidad por edad y la
# supervivencia a 15 años dejan de ser validación (salen de la misma curva). Las independientes son la fecundidad
# (intervalo, edades al primer hijo), el crecimiento de la población y la robustez entre semillas.
VD_SILER_HG = dict(a1=0.422, b1=1.131, a2=0.013, a3=1.47e-4, b3=0.086)
VD_KAPLAN2000 = dict(l15=0.60, edad_primer_hijo=19.7, edad_ultimo_hijo=39.0, intervalo_meses=41.3,
                     intervalo_meses_agente=82.6)
# 20261217 (usuario): el intervalo POR AGENTE es el doble del de una mujer (41.3 x 2 = 82.6 meses, ~83), porque cada
# agente tiene la mitad de hijos que una mujer (2.85 = 5.7 / 2). Edad al último hijo: media entre progenitores que
# llegaron vivos al fin de la edad fértil del modelo (VD_EDAD_FIN_FERTIL), para no contar carreras cortadas por la
# muerte o por el fin de la corrida (Kaplan et al. 2000 la miden en mujeres que sobreviven al periodo fértil).
VD_EDAD_FIN_FERTIL = 55.0  # 17 dic (usuario): 55, el fin de la edad fértil del modelo. Kaplan 2000 no define el corte para humanos (Tabla 1, p. 158). En corridas de 30 años casi nadie llega (207: el mayor, 53); se mide en corridas largas de unos 60 años de las finalistas, solo para validar
# 20261202 (noche): Gurven y Kaplan (2007), p. 347: promedio de forrajeros TFR = 5.7 hijos por mujer, l15 = 0.55,
# crecimiento observado ~1 % anual. Cada agente se reproduce solo y representa a una persona: por persona nacen la mitad
# de hijos que por mujer, así que la fecundidad total esperada POR AGENTE es 5.7 / 2 = 2.85.
VD_GURVEN2007 = dict(tfr_mujer=5.7, tfr_agente=2.85, l15=0.55, crecimiento=0.01)
VD_BORDES = [0, 1, 5, 12, 18, 30, 45, 65, 100]
VD_FRANJAS = ['0_1', '1_5', '5_12', '12_18', '18_30', '30_45', '45_65', '65_plus']


def vd_siler_prob_anual(desde, hasta, par=VD_SILER_HG):
    """Probabilidad anual media de morir en una franja según Siler: 1 - exp(-riesgo medio), con el riesgo integrado."""
    a1, b1, a2, a3, b3 = (par[k] for k in ('a1', 'b1', 'a2', 'a3', 'b3'))
    H = lambda x: a1 / b1 * (1 - np.exp(-b1 * x)) + a2 * x + a3 / b3 * (np.exp(b3 * x) - 1)
    return 1 - np.exp(-(H(hasta) - H(desde)) / (hasta - desde))



def vd_seguridad_cero(carpetas, salida, desde_dia=365):
    """20261203 (pregunta del usuario: por qué los niños se quedan con la Seguridad en cero). Por piloto y franja de edad:
    1. Riesgo semanal de muerte de la fórmula con y sin algún término en el piso log(0.001), desde exposicion_piso_S*.csv
       (suma de probabilidades = muertes esperadas), y qué parte de las muertes esperadas cae en semanas con piso.
    2. Flujos anuales de Seguridad por agente (diferencias entre fotos anuales de agentes_foto_S*.csv): entradas
       (extraída, comprada/recibida, regalada a menores) y salidas por canal (consumo, hacinamiento, tecnología, regalo,
       parto), Seguridad mediana y días al año con la Seguridad prácticamente en cero."""
    os.makedirs(salida, exist_ok=True)
    filas_p, filas_f = [], []
    acum = ['Seguridad_recibida', 'Seguridad_extraida', 'Seguridad_regalo_menor', 'Seg_sale_consumo', 'Seg_sale_hacinamiento',
            'Seg_sale_tecnologia', 'Seg_sale_regalo', 'Seg_sale_parto', 'Dias_seg_cero']
    for nombre, c in carpetas.items():
        e = pd.concat([pd.read_csv(x) for x in glob.glob(os.path.join(c, '*', 'exposicion_piso_S*.csv'))])
        e = e[e['Tick'] >= desde_dia].groupby('Franja')[['N_Eval', 'N_Sin_Piso', 'N_Con_Piso', 'SumP_Sin_Piso', 'SumP_Con_Piso',
                                                          'N_Piso_security']].sum()
        # 20261204: con el motor sin anclaje ("logistica"/"restar_mitad") el sorteo divide P entre 52; SumP viene antes
        # de esa división. Se lee el modo del archivo de parámetros de la primera corrida.
        div = 1.0
        for pj in glob.glob(os.path.join(c, '*', 'parametros_simulacion*.csv'))[:1]:
            for linea in open(pj, encoding='utf-8'):
                partes = linea.split(',', 3)  # la descripción puede traer comas
                if len(partes) >= 3 and partes[1] == 'MUERTE_PUNTO_CERO':
                    div = 1.0 if partes[2].strip() == 'calibrada' else 52.0
        e[['SumP_Sin_Piso', 'SumP_Con_Piso']] = e[['SumP_Sin_Piso', 'SumP_Con_Piso']] / div
        for fr, r in e.iterrows():
            tot = r.SumP_Sin_Piso + r.SumP_Con_Piso
            filas_p.append(dict(piloto=nombre, franja=fr, semanas_evaluadas=int(r.N_Eval),
                                frac_semanas_con_piso=r.N_Con_Piso / r.N_Eval if r.N_Eval else np.nan,
                                frac_semanas_piso_seguridad=r.N_Piso_security / r.N_Eval if r.N_Eval else np.nan,
                                p_semanal_sin_piso=r.SumP_Sin_Piso / r.N_Sin_Piso if r.N_Sin_Piso else np.nan,
                                p_semanal_con_piso=r.SumP_Con_Piso / r.N_Con_Piso if r.N_Con_Piso else np.nan,
                                frac_muertes_esperadas_en_piso=r.SumP_Con_Piso / tot if tot else np.nan))
        fo = []
        for i, x in enumerate(sorted(glob.glob(os.path.join(c, '*', 'agentes_foto_S*.csv')))):
            d = pd.read_csv(x).sort_values(['Agente_ID', 'Tick'])
            dd = d.groupby('Agente_ID')[acum].diff()
            d = pd.concat([d[['Tick', 'Edad_Anos', 'Seguridad', 'Energia']], dd.add_prefix('anual_')], axis=1).dropna()
            fo.append(d[d['Tick'] >= desde_dia + 365])
        if not fo:
            continue
        fo = pd.concat(fo)
        fo['franja'] = pd.cut(fo['Edad_Anos'], [0, 1, 5, 12, 18, 30, 55, 200], right=False,
                              labels=['0-1', '1-5', '5-12', '12-18', '18-30', '30-55', '55+'])
        t = fo.groupby('franja', observed=True).agg(agente_anios=('Tick', 'size'), seguridad_mediana=('Seguridad', 'median'),
                                                   energia_mediana=('Energia', 'median'),
                                                   **{k: (f'anual_{k}', 'mean') for k in acum})
        t.insert(0, 'piloto', nombre)
        filas_f.append(t.reset_index())
    dp = pd.DataFrame(filas_p)
    dp.to_csv(os.path.join(salida, 'seguridad_cero_riesgo.csv'), index=False, encoding='utf-8-sig')
    df = pd.concat(filas_f) if filas_f else pd.DataFrame()
    df.to_csv(os.path.join(salida, 'seguridad_flujos_anuales.csv'), index=False, encoding='utf-8-sig')
    print(dp.round(4).to_string()); print(df.round(2).to_string())
    return dp, df

def sd_seguridad_diaria(carpetas, salida, desde_dia=365):
    """
    20261221 (usuario): por piloto (NOMBRE=CARPETA con varias semillas), desde el día `desde_dia`:
    1. Tasa de muerte por cada 1,000 personas-año (muertes ÷ suma diaria de vivos / 365), además del conteo.
    2. Seguridad media de los vivos (Seguridad_avg de datos_simulacion, cada 50 días).
    3. Efecto piso: porcentaje de vivos con Seguridad > 0 y, entre ellos, su mediana. Por día si la corrida trae las
       columnas nuevas de seguridad_diaria (código del 21 dic); si no, por año desde agentes_foto (aproximación).
       Justificación (usuario): con efecto piso, la media y el Gini no distinguen "pocos tienen algo" de "nadie tiene nada".
       "> 0" se toma como > 1e-6 (la Seguridad es un número con decimales y el cero exacto puede salir como 1e-15).
    4. Parte de la Seguridad que se va en tecnología: salida por tecnología ÷ entradas (extraída + comprada o recibida +
       regalo a menores), con los incrementos anuales de agentes_foto. Aproximación: no cuenta lo de quien murió entre
       dos fotos anuales.
    5. Gini_Material medio. OJO (verificado en el simulador, _calcular_desigualdad): el Gini se calcula sobre
       Energía + Seguridad de cada vivo, no sobre la Seguridad sola. Con la Seguridad en cero, mide la Energía.
    """
    os.makedirs(salida, exist_ok=True)
    filas, diarias = [], []
    for nombre, c in carpetas.items():
        for rj in sorted(glob.glob(os.path.join(c, '*', 'resultado.json'))):
            d = os.path.dirname(rj)
            sem = json.load(open(rj, encoding='utf-8'))['semilla']
            e = pd.read_csv(glob.glob(os.path.join(d, 'exposicion_edad_S*.csv'))[0])
            e = e[e['Tick'] >= desde_dia]
            pa = e[[x for x in e.columns if x.startswith('Pob_')]].sum(axis=1).sum() / 365
            m = _vd_leer_muertes(d)
            nm = int((m['Tick'] >= desde_dia).sum())
            ds = pd.read_csv(glob.glob(os.path.join(d, 'datos_simulacion_S*.csv'))[0], usecols=['Tick', 'Seguridad_avg', 'Gini_Material'])
            ds = ds[ds['Tick'] >= desde_dia]
            fila = dict(piloto=nombre, semilla=sem, muertes=nm, personas_anio=round(pa, 1),
                        tasa_muerte_por_mil=1000 * nm / pa if pa else np.nan,
                        seguridad_media_vivos=ds['Seguridad_avg'].mean(), gini_material=ds['Gini_Material'].mean())
            sd = pd.read_csv(glob.glob(os.path.join(d, 'seguridad_diaria_S*.csv'))[0])
            if 'Vivos_seg_positiva' in sd.columns:
                sd = sd[sd['Tick'] >= desde_dia]
                fila['fuente_piso'] = 'diaria'
                fila['pct_vivos_seg_positiva'] = 100 * (sd['Vivos_seg_positiva'] / sd['Vivos'].where(sd['Vivos'] > 0)).mean()
                fila['mediana_seg_entre_positivos'] = sd['Mediana_seg_positiva'].median()
                fila['dias_sin_nadie_con_seguridad'] = int((sd['Vivos_seg_positiva'] == 0).sum())
                # 20261221 (usuario: "Debe haber 3 Gini"): de Energía + Seguridad, de Energía y de Seguridad (diarios)
                for _c, _n in (('Gini_Energia_Seguridad', 'gini_energia_seguridad'), ('Gini_Energia', 'gini_energia'),
                               ('Gini_Seguridad', 'gini_seguridad')):
                    if _c in sd.columns:
                        fila[_n] = sd[_c].mean()
                x = sd[['Tick', 'Vivos', 'Vivos_seg_positiva', 'Mediana_seg_positiva']].copy(); x['piloto'] = nombre; x['semilla'] = sem
                diarias.append(x)
            fo = pd.read_csv(glob.glob(os.path.join(d, 'agentes_foto_S*.csv'))[0])
            fo = fo[fo['Tick'] >= desde_dia]
            if 'fuente_piso' not in fila:
                g = fo.groupby('Tick')['Seguridad']
                fila['fuente_piso'] = 'anual'
                fila['pct_vivos_seg_positiva'] = 100 * g.apply(lambda v: (v > 1e-6).mean()).mean()
                fila['mediana_seg_entre_positivos'] = fo.loc[fo['Seguridad'] > 1e-6, 'Seguridad'].median()
            fo = fo.sort_values(['Agente_ID', 'Tick'])
            inc = fo.groupby('Agente_ID')[['Seguridad_extraida', 'Seguridad_recibida', 'Seguridad_regalo_menor',
                                           'Seg_sale_tecnologia']].diff().clip(lower=0).sum()
            ent = inc['Seguridad_extraida'] + inc['Seguridad_recibida'] + inc['Seguridad_regalo_menor']
            fila['parte_seguridad_a_tecnologia'] = inc['Seg_sale_tecnologia'] / ent if ent > 0 else np.nan
            filas.append(fila)
    df = pd.DataFrame(filas)
    df.to_csv(os.path.join(salida, 'seguridad_diaria_por_semilla.csv'), index=False, encoding='utf-8-sig')
    res = df.drop(columns=['semilla', 'fuente_piso']).groupby('piloto', sort=False).mean(numeric_only=True)
    res.insert(0, 'semillas', df.groupby('piloto', sort=False).size())
    res.to_csv(os.path.join(salida, 'seguridad_diaria_por_piloto.csv'), encoding='utf-8-sig')
    if diarias:
        pd.concat(diarias).to_csv(os.path.join(salida, 'seguridad_diaria_serie.csv'), index=False, encoding='utf-8-sig')
    print(res.round(3).to_string())
    return res

def ga_gini_abundancia(carpetas, salida):
    """
    20261223 (usuario: "la abundancia de recursos en el medio hace que el gini varie, debe ser algo que reporte el
    analitycs y que vaya a la tesis"): los tres Gini diarios (Energía + Seguridad, Energía, Seguridad) del último año de
    cada corrida, por piloto y por cantidad inicial de Seguridad en los parches no renovables (columna
    seguridad_en_parches = 1,000 x NO_RENOVABLES_FACTOR).
    OJO con el Gini de Seguridad: el simulador anota 0 los días en que nadie tiene Seguridad, y ese 0 no es igualdad
    sino ausencia. Aquí se promedia solo sobre los días en que alguien tiene (gini_seguridad) y se reporta aparte el
    porcentaje de días en que nadie tiene. Cuando casi nadie tiene, el Gini es alto por construcción: por eso va también
    el porcentaje de vivos con Seguridad mayor que cero.
    """
    os.makedirs(salida, exist_ok=True)
    filas = []
    for nombre, c in carpetas.items():
        for rj in sorted(glob.glob(os.path.join(c, '*', 'resultado.json'))):
            d = os.path.dirname(rj)
            sd = pd.read_csv(glob.glob(os.path.join(d, 'seguridad_diaria_S*.csv'))[0])
            sd = sd[(sd['Tick'] > sd['Tick'].max() - 365) & (sd['Vivos'] >= 2)]
            # como texto: hay descripciones con comas y el archivo no siempre tiene 4 columnas
            _t = open(glob.glob(os.path.join(d, 'parametros_simulacion_S*.csv'))[0], encoding='utf-8-sig').read()
            fac = re.search(r'NO_RENOVABLES_FACTOR"?,"?([0-9.]+)', _t)
            fac = float(fac.group(1)) if fac else 1.0
            con = sd[sd['Vivos_seg_positiva'] > 0]
            filas.append(dict(piloto=nombre, semilla=json.load(open(rj, encoding='utf-8'))['semilla'],
                              seguridad_en_parches=1000 * fac, vivos=sd['Vivos'].mean(),
                              pct_vivos_con_seguridad=100 * sd['Vivos_seg_positiva'].sum() / max(1, sd['Vivos'].sum()),
                              pct_dias_nadie_con_seguridad=100 * (sd['Vivos_seg_positiva'] == 0).mean() if len(sd) else np.nan,
                              gini_energia_seguridad=sd['Gini_Energia_Seguridad'].mean(), gini_energia=sd['Gini_Energia'].mean(),
                              gini_seguridad=con['Gini_Seguridad'].mean()))
    df = pd.DataFrame(filas)
    df.to_csv(os.path.join(salida, 'gini_abundancia_por_semilla.csv'), index=False, encoding='utf-8-sig')
    g = df.drop(columns='semilla').groupby('piloto', sort=False)
    res = g.mean(numeric_only=True)
    for _c in ('gini_energia_seguridad', 'gini_energia', 'gini_seguridad'):
        res[_c + '_min'], res[_c + '_max'] = g[_c].min(), g[_c].max()
    res.insert(0, 'semillas', g.size())
    res.to_csv(os.path.join(salida, 'gini_abundancia_por_piloto.csv'), encoding='utf-8-sig')
    print(res.round(3).to_string())
    return res


def ms_mercado_aperturas(carpetas, salida):
    """
    20261223 (usuario: "Mercado de Seguridad apertura y cierre [...] debe salir del simulador y procesarse en el
    Analytics"). Lee mercado_eras_diario, mercado_eras_pendientes y transacciones_seguridad (el simulador los escribe con
    REGISTRO_MERCADO_ERAS y ESCASEZ_ERAS). Salidas:
      mercado_episodios.csv    un renglón por apertura: día en que abrió y cerró, duración, era global, ventas.
      mercado_por_semilla.csv  aperturas, cierres, % de días abierto, si terminó abierto y qué parches lo impiden.
      mercado_por_piloto.csv   media de las semillas.
      mercado_aperturas.png    línea de tiempo: abierto o cerrado, por semilla.
    El mercado cierra cuando se vacía la lista de parches pendientes. Una apertura sin cierre está cortada por el final
    de la corrida: su duración es un mínimo, no la duración real (columna cerro = 0).
    """
    os.makedirs(salida, exist_ok=True)
    epis, filas = [], []
    for nombre, c in carpetas.items():
        for rj in sorted(glob.glob(os.path.join(c, '*', 'resultado.json'))):
            d = os.path.dirname(rj); sem = json.load(open(rj, encoding='utf-8'))['semilla']
            fm = glob.glob(os.path.join(d, 'mercado_eras_diario_S*.csv'))
            if not fm:
                print(f'  {nombre} semilla {sem}: sin mercado_eras_diario (REGISTRO_MERCADO_ERAS apagado)'); continue
            m = pd.read_csv(fm[0]).sort_values('Tick').drop_duplicates('Tick').reset_index(drop=True)
            ft = glob.glob(os.path.join(d, 'transacciones_seguridad_S*.csv'))
            t = pd.read_csv(ft[0]) if ft else pd.DataFrame(columns=['Tick', 'Seguridad'])
            ab = m['Mercado_abierto'].to_numpy(int); tk = m['Tick'].to_numpy(int)
            cambio = np.diff(np.concatenate(([0], ab, [0])))
            ini, fin = np.flatnonzero(cambio == 1), np.flatnonzero(cambio == -1) - 1
            for k, (i, j) in enumerate(zip(ini, fin), 1):
                v = t[(t['Tick'] >= tk[i]) & (t['Tick'] <= tk[j])]
                epis.append(dict(piloto=nombre, semilla=sem, apertura=k, dia_abre=tk[i], dia_cierra=tk[j] + 1 if j < len(m) - 1 else np.nan,
                                 cerro=int(j < len(m) - 1), dias_abierto=j - i + 1, era_global_al_abrir=m['Era_global'][i],
                                 era_global_al_final=m['Era_global'][j], ventas=len(v), seguridad_vendida=v['Seguridad'].sum()))
            fila = dict(piloto=nombre, semilla=sem, dias=len(m), aperturas=len(ini), cierres=int(sum(j < len(m) - 1 for j in fin)),
                        pct_dias_abierto=100 * ab.mean(), termina_abierto=int(ab[-1]), ultimo_dia_abre=tk[ini[-1]] if len(ini) else np.nan,
                        era_global_final=m['Era_global'].iloc[-1], cambios_era_global=int(m['Era_global'].max()),
                        ventas=len(t), seguridad_vendida=t['Seguridad'].sum())
            fp = glob.glob(os.path.join(d, 'mercado_eras_pendientes_S*.csv'))
            if fp and ab[-1]:
                p = pd.read_csv(fp[0], usecols=['Tick', 'X', 'Y', 'Nivel', 'Costo_unidad', 'Dist_min', 'Intentos_acum', 'Fallos_acum'])
                u = p[p['Tick'] == p['Tick'].max()]
                if u['Tick'].max() >= tk[-1] - 1:
                    fila.update(pendientes_al_final=len(u), costo_medio_pendientes=u['Costo_unidad'].mean(), nivel_medio_pendientes=u['Nivel'].mean(),
                                dist_min_media_pendientes=u['Dist_min'].mean(), costo_min_parches_final=pd.to_numeric(m['Costo_min_parches'], errors='coerce').iloc[-1])
                    # intentos fallidos durante el último año, solo en los parches que siguen pendientes
                    q = p[p['Tick'] >= tk[-1] - 365].merge(u[['X', 'Y']], on=['X', 'Y']).groupby(['X', 'Y'])[['Intentos_acum', 'Fallos_acum']]
                    fila.update(intentos_ultimo_anio=(q.max() - q.min())['Intentos_acum'].sum(), fallos_ultimo_anio=(q.max() - q.min())['Fallos_acum'].sum())
            filas.append(fila)
    if not filas:
        return None
    de, df = pd.DataFrame(epis), pd.DataFrame(filas)
    de.to_csv(os.path.join(salida, 'mercado_episodios.csv'), index=False, encoding='utf-8-sig')
    df.to_csv(os.path.join(salida, 'mercado_por_semilla.csv'), index=False, encoding='utf-8-sig')
    g = df.drop(columns='semilla').groupby('piloto', sort=False)
    res = g.mean(numeric_only=True); res.insert(0, 'semillas', g.size())
    if len(de):
        res['dias_por_apertura_cerrada'] = de[de['cerro'] == 1].groupby('piloto')['dias_abierto'].median()
        res['dias_abierto_sin_cerrar'] = de[de['cerro'] == 0].groupby('piloto')['dias_abierto'].median()
    res.to_csv(os.path.join(salida, 'mercado_por_piloto.csv'), encoding='utf-8-sig')
    fig, ax = plt.subplots(figsize=(11, 1.2 + 0.24 * len(df)))
    for y, r in df.iterrows():
        ax.plot([0, r['dias'] / 365], [y, y], color='#d9d9d6', lw=5, solid_capstyle='butt', zorder=1)
        if len(de):
            for _, e in de[(de['piloto'] == r['piloto']) & (de['semilla'] == r['semilla'])].iterrows():
                ax.plot([(e['dia_abre'] - 1) / 365, (e['dia_abre'] - 1 + e['dias_abierto']) / 365], [y, y], color='#2a78d6', lw=5, solid_capstyle='butt', zorder=2)
    ax.set_yticks(range(len(df))); ax.set_yticklabels([f"{r['piloto']} · {r['semilla']}" for _, r in df.iterrows()], fontsize=7)
    ax.invert_yaxis(); ax.set_xlabel('Años de la corrida'); ax.set_title('Mercado de Seguridad: abierto (azul) o cerrado (gris), por piloto y semilla', fontsize=10, loc='left')
    for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(salida, 'mercado_aperturas.png'), dpi=150); plt.close(fig)
    print(res.round(2).T.to_string())
    return res


def mr_muertes_por_rama(carpetas, salida, desde_dia=365):
    """
    20261223 (usuario: "comparativos de muertes por rama [...] debe salir del simulador y procesarse en el Analytics").
    Muertes por cada 1,000 personas-año desde el día `desde_dia`, por piloto, causa y franja de edad, con cada semilla
    como una observación. Tres medidas:
      cruda          muertes ÷ personas-año. Depende de cuántos niños y viejos haya en cada rama.
      estandarizada  la misma tasa si todas las ramas tuvieran la misma mezcla de edades (la de todas las corridas
                     comparadas, juntas). Es la que se debe usar para comparar ramas. Una franja sin nadie en una
                     semilla usa la tasa del piloto completo, y la columna pct_peso_cubierto dice cuánto del peso tenía gente.
      por causa      falta de Energía, sorteo del motor de muerte y ruleta de los 100 años.
    La rama se toma del nombre del piloto o de la carpeta (sin_motor, monoanclada, bianclada). La rama sin motor de muerte no tiene
    sorteo: la diferencia contra ella mezcla las muertes del sorteo y el efecto de tener otra población.
    """
    os.makedirs(salida, exist_ok=True)
    def _causa(x):
        x = str(x)
        return 'falta_energia' if 'energ' in x else 'sorteo' if x.startswith('probabilidad') else 'ruleta_100' if 'ruleta' in x else 'otra'
    reg = []
    for nombre, c in carpetas.items():
        b = (nombre + ' ' + os.path.basename(os.path.normpath(c))).lower()
        rama = 'monoanclada' if 'mono' in b else 'bianclada' if 'biancl' in b else 'sin motor de muerte' if 'sin_motor' in b or 'sin motor' in b else '?'
        for rj in sorted(glob.glob(os.path.join(c, '*', 'resultado.json'))):
            d = os.path.dirname(rj); sem = json.load(open(rj, encoding='utf-8'))['semilla']
            e = pd.read_csv(glob.glob(os.path.join(d, 'exposicion_edad_S*.csv'))[0]); e = e[e['Tick'] >= desde_dia]
            m = _vd_leer_muertes(d); m = m[m['Tick'] >= desde_dia].copy()
            m['franja'] = pd.cut(m['Edad_Anos'].clip(upper=99.99), VD_BORDES, right=False, labels=VD_FRANJAS).astype(str)
            m['causa'] = m['Causa'].map(_causa) if len(m) else []
            for fr in VD_FRANJAS:
                mf = m[m['franja'] == fr]
                r = dict(piloto=nombre, rama=rama, semilla=sem, franja=fr, personas_anio=e['Pob_' + fr].sum() / 365, muertes=len(mf))
                for k in ('falta_energia', 'sorteo', 'ruleta_100', 'otra'):
                    r['m_' + k] = int((mf['causa'] == k).sum())
                reg.append(r)
    R = pd.DataFrame(reg)
    peso = R.groupby('franja')['personas_anio'].sum(); peso = peso / peso.sum()
    pil = R.groupby(['piloto', 'franja'])[['muertes', 'personas_anio']].sum()
    pil['tasa'] = 1000 * pil['muertes'] / pil['personas_anio'].where(pil['personas_anio'] > 0)
    fs = []
    for (nombre, rama, sem), x in R.groupby(['piloto', 'rama', 'semilla'], sort=False):
        pa = x['personas_anio'].sum(); x = x.set_index('franja')
        con = x['personas_anio'] >= 1
        ta = (1000 * x['muertes'] / x['personas_anio'].where(con)).fillna(pil.loc[nombre, 'tasa']).fillna(0)
        f = dict(piloto=nombre, rama=rama, semilla=sem, muertes=int(x['muertes'].sum()), personas_anio=pa,
                 tasa_cruda=1000 * x['muertes'].sum() / pa if pa else np.nan, tasa_estandarizada=(ta * peso.reindex(x.index)).sum(),
                 pct_peso_cubierto=100 * peso.reindex(x.index)[con].sum())
        for k in ('falta_energia', 'sorteo', 'ruleta_100', 'otra'):
            f['tasa_' + k] = 1000 * x['m_' + k].sum() / pa if pa else np.nan
        men = x.loc[['0_1', '1_5', '5_12']]; adu = x.drop(['0_1', '1_5', '5_12'])
        f['tasa_menores_12'] = 1000 * men['muertes'].sum() / men['personas_anio'].sum() if men['personas_anio'].sum() else np.nan
        f['tasa_12_o_mas'] = 1000 * adu['muertes'].sum() / adu['personas_anio'].sum() if adu['personas_anio'].sum() else np.nan
        fs.append(f)
    df = pd.DataFrame(fs)
    df.to_csv(os.path.join(salida, 'muertes_por_rama_semilla.csv'), index=False, encoding='utf-8-sig')
    fr_ = R.groupby(['piloto', 'rama', 'franja'], sort=False)[['personas_anio', 'muertes', 'm_falta_energia', 'm_sorteo', 'm_ruleta_100', 'm_otra']].sum().reset_index()
    fr_['tasa_por_mil'] = 1000 * fr_['muertes'] / fr_['personas_anio'].where(fr_['personas_anio'] > 0)
    fr_.to_csv(os.path.join(salida, 'muertes_por_rama_franja.csv'), index=False, encoding='utf-8-sig')
    g = df.drop(columns='semilla').groupby(['piloto', 'rama'], sort=False)
    res = g.mean(numeric_only=True); res.insert(0, 'semillas', g.size())
    for k in ('tasa_cruda', 'tasa_estandarizada'):
        res[k + '_min'], res[k + '_max'] = g[k].min(), g[k].max()
    res.to_csv(os.path.join(salida, 'muertes_por_rama_piloto.csv'), encoding='utf-8-sig')
    print('Muertes por cada 1,000 personas-año, media de las semillas:'); print(res.round(1).T.to_string())
    print('\nPor franja de edad (todas las semillas juntas):')
    print(fr_.pivot(index='franja', columns='piloto', values='tasa_por_mil').reindex(VD_FRANJAS)[list(dict.fromkeys(fr_['piloto']))].round(1).to_string())
    return res


def _vd_leer_muertes(d):
    """20261221: muertes de una semilla; sin muertes el simulador no escribe el archivo y se devuelve una tabla vacía."""
    f = glob.glob(os.path.join(d, 'muertes_S*.csv'))
    return pd.read_csv(f[0]) if f else pd.DataFrame(columns=['Agente_ID', 'Edad_Anos', 'Tick', 'Causa'])


def vd_validacion_demografica(carpetas, salida, desde_dia=365, anios_min=20):
    """Tablero de validación (2 dic 2026). Por piloto (12 semillas):
    1. Probabilidad anual de morir por franja, TODAS las causas, desde el día `desde_dia` (el primer año se excluye por
       el arranque: los fundadores empiezan todos iguales) contra Siler (Gurven y Kaplan 2007). Puntaje de ajuste:
       raíz del promedio de (ln q_modelo - ln q_ref)^2 en las franjas con al menos `anios_min` años-agente; 0 = idéntico,
       0.69 = en promedio el doble o la mitad.
    2. Supervivencia a 15 años de la tabla de vida del periodo (producto de las franjas), contra 0.60 (Kaplan 2000).
    3. Fecundidad (requiere nacimientos_S*.csv, código del 2 dic 2026): intervalo entre nacimientos de un mismo
       progenitor (meses), edad al primer hijo, nacimientos por año-agente de 12 a 55 años. Ojo: en el modelo cada
       agente pare solo (o con pareja, pero un solo progenitor gesta), así que la fecundidad por agente se compara
       con la de una mujer solo en el intervalo y las edades, no en el número de hijos.
    4. Crecimiento anual de la población, r = ln(N_final / N_dia desde_dia) / años (cazadores-recolectores: cercano a
       cero a largo plazo; Gurven y Kaplan discuten el supuesto de población estacionaria).
    5. Robustez entre semillas: coeficiente de variación de la población final."""
    os.makedirs(salida, exist_ok=True)
    filas_m, filas_r, filas_t, filas_n = [], [], [], []
    ref = {fr: vd_siler_prob_anual(VD_BORDES[i], VD_BORDES[i + 1]) for i, fr in enumerate(VD_FRANJAS)}
    for nombre, c in carpetas.items():
        expo, muertes, muertes_f, nac, pob, perf = [], [], [], [], [], []
        nacidos = []
        muertes_edad, fin_dia = [], {}  # 20261217
        for rj in sorted(glob.glob(os.path.join(c, '*', 'resultado.json'))):
            d = os.path.dirname(rj)
            sem = json.load(open(rj, encoding='utf-8'))['semilla']
            e = pd.read_csv(glob.glob(os.path.join(d, 'exposicion_edad_S*.csv'))[0])
            e = e[e['Tick'] >= desde_dia]
            ex = (e[[f'Pob_{f}' for f in VD_FRANJAS]].sum() / 365).rename(lambda k: k[4:])
            expo.append(ex.rename(sem))
            tot = e[[f'Pob_{f}' for f in VD_FRANJAS]].sum(axis=1)
            if len(tot) > 1 and tot.iloc[0] > 0 and tot.iloc[-1] > 0:
                r = np.log(tot.iloc[-1] / tot.iloc[0]) / ((e['Tick'].iloc[-1] - e['Tick'].iloc[0]) / 365)
            else:
                r = np.nan
            pob.append(dict(semilla=sem, poblacion_final=tot.iloc[-1] if len(tot) else 0, crecimiento_anual=r))
            _fm = glob.glob(os.path.join(d, 'muertes_S*.csv'))  # 20261221: sin muertes el simulador no escribe el archivo
            m = pd.read_csv(_fm[0]) if _fm else pd.DataFrame(columns=['Tick', 'Edad_Anos', 'Causa'])
            m = m[m['Tick'] >= desde_dia]
            m['franja'] = pd.cut(m['Edad_Anos'], VD_BORDES, right=False, labels=VD_FRANJAS).astype(str)
            muertes.append(m.groupby('franja').size().rename(sem))
            # 20261202 (noche, petición del usuario: separar la fórmula del hambre): muertes por el sorteo de la fórmula
            muertes_f.append(m[m['Causa'].astype(str).str.startswith('probabilidad')].groupby('franja').size().rename(sem))
            fp = glob.glob(os.path.join(d, 'perfil_muerte_S*.csv'))
            if fp:
                pm = pd.read_csv(fp[0]); pm = pm[(pm['Tick'] >= desde_dia) & pm['Causa'].astype(str).str.startswith('probabilidad')]
                pm['franja'] = pd.cut(pm['Edad_Anos'], VD_BORDES, right=False, labels=VD_FRANJAS).astype(str)
                perf.append(pm)
            fn = glob.glob(os.path.join(d, 'nacimientos_S*.csv'))
            if fn:
                n = pd.read_csv(fn[0]); n['semilla'] = sem
                nac.append(n)
                # 20261217: edad de muerte de cada agente y día final, para la edad media al último hijo
                _mu = _vd_leer_muertes(d)[['Agente_ID', 'Edad_Anos', 'Tick']].copy()
                _mu['semilla'] = sem; muertes_edad.append(_mu)
                fin_dia[sem] = int(json.load(open(rj, encoding='utf-8')).get('dias', e['Tick'].max()))
                # 20261202 (noche): mortalidad SOLO de los nacidos en la simulación (sin fundadores, que empiezan sin
                # familia y todos iguales). Exposición exacta: de su nacimiento a su muerte o al último día, por franja.
                fin = int(json.load(open(rj, encoding='utf-8')).get('dias', e['Tick'].max()))
                mt = _vd_leer_muertes(d)[['Agente_ID', 'Tick']].rename(columns={'Tick': 'muere'})
                hijos = n[['Hijo', 'Tick']].rename(columns={'Hijo': 'Agente_ID', 'Tick': 'nace'}).merge(mt, on='Agente_ID', how='left')
                hijos['sale'] = hijos['muere'].fillna(fin)
                ex_n = {}
                for i, fr in enumerate(VD_FRANJAS):
                    lo = hijos['nace'] + VD_BORDES[i] * 365; hi = hijos['nace'] + VD_BORDES[i + 1] * 365
                    ini = np.maximum(lo, desde_dia); fin_ = np.minimum(hi, hijos['sale'])
                    ex_n[fr] = float(np.clip(fin_ - ini, 0, None).sum() / 365)
                edad_m = (hijos['muere'] - hijos['nace']) / 365
                mm = hijos[hijos['muere'].notna() & (hijos['muere'] >= desde_dia)]
                fr_m = pd.cut((mm['muere'] - mm['nace']) / 365, VD_BORDES, right=False, labels=VD_FRANJAS).astype(str).value_counts()
                nacidos.append(pd.DataFrame(dict(anios=pd.Series(ex_n), muertes=fr_m.reindex(VD_FRANJAS).fillna(0))))
            else:  # pilotos anteriores al 2 dic 2026: solo intervalos, desde el registro de relaciones (sin edad del progenitor)
                rel = glob.glob(os.path.join(d, 'relaciones_S*.csv'))
                if rel:
                    r_ = pd.read_csv(rel[0])
                    r_ = r_[(r_['tipo'] == 'padre') & (r_['tick'] > 0)]
                    nac.append(pd.DataFrame(dict(Tick=r_['tick'], Padre=r_['source'], Edad_Padre_Dias=np.nan,
                                                 Hijos_Previos=np.nan, semilla=sem)))
        E = pd.concat(expo, axis=1).fillna(0)
        M = pd.concat(muertes, axis=1).reindex(VD_FRANJAS).fillna(0)
        MF = pd.concat(muertes_f, axis=1).reindex(VD_FRANJAS).fillna(0) if muertes_f else M * 0
        anios = E.sum(axis=1); dm = M.sum(axis=1); dmf = MF.sum(axis=1)
        q_sem = 1 - np.exp(-(M / E.replace(0, np.nan)))
        for fr in VD_FRANJAS:
            tasa = dm[fr] / anios[fr] if anios[fr] > 0 else np.nan
            filas_m.append(dict(piloto=nombre, franja=fr, anios_agente=anios[fr], muertes=dm[fr], tasa_anual=tasa,
                                prob_anual=1 - np.exp(-tasa) if tasa == tasa else np.nan,
                                prob_anual_de_semilla_a_semilla=q_sem.loc[fr].std(), ref_siler=ref[fr],
                                prob_anual_formula=1 - np.exp(-dmf[fr] / anios[fr]) if anios[fr] > 0 else np.nan,
                                prob_anual_otras=1 - np.exp(-(dm[fr] - dmf[fr]) / anios[fr]) if anios[fr] > 0 else np.nan))
        # 20261202 (noche, petición del usuario: "cuál(es) fue(ron) los factores de mayor impacto en el sorteo de
        # muerte"): mediana de cada término de la fórmula al morir por el sorteo, y qué términos estaban en el piso.
        if perf:
            PM = pd.concat(perf)
            cols = [k for k in PM.columns if k.startswith('Term_')] + ['D', 'P_Muerte']
            tm = PM.groupby('franja')[cols].median().reindex(VD_FRANJAS)
            tm['muertes_formula'] = PM.groupby('franja').size().reindex(VD_FRANJAS)
            tm['pct_con_security_en_piso'] = PM.assign(x=PM['Terminos_En_Piso'].fillna('').astype(str).str.contains('security')).groupby('franja')['x'].mean().reindex(VD_FRANJAS) * 100
            tm['pct_sin_piso'] = PM.assign(x=PM['Terminos_En_Piso'].fillna('').astype(str) == '').groupby('franja')['x'].mean().reindex(VD_FRANJAS) * 100
            tm.insert(0, 'piloto', nombre)
            filas_t.append(tm.reset_index())
        t = pd.DataFrame([f for f in filas_m if f['piloto'] == nombre]).set_index('franja')
        ok = t[(t['anios_agente'] >= anios_min) & (t['prob_anual'] > 0)]
        puntaje = float(np.sqrt(np.mean((np.log(ok['prob_anual']) - np.log(ok['ref_siler'])) ** 2))) if len(ok) else np.nan
        # supervivencia a 15: 0-1, 1-5, 5-12 completas y 3 de los 6 años de 12-18
        tasas = t['tasa_anual'].fillna(0)
        l15 = float(np.exp(-(tasas['0_1'] * 1 + tasas['1_5'] * 4 + tasas['5_12'] * 7 + tasas['12_18'] * 3)))
        P = pd.DataFrame(pob)
        fila = dict(piloto=nombre, semillas=len(P), puntaje_ajuste_siler=puntaje, franjas_en_puntaje=len(ok),
                    supervivencia_15=l15, ref_supervivencia_15=VD_KAPLAN2000['l15'], ref_supervivencia_15_gurven=VD_GURVEN2007['l15'],
                    poblacion_final_media=P['poblacion_final'].mean(),
                    cv_poblacion_final=P['poblacion_final'].std() / P['poblacion_final'].mean() if P['poblacion_final'].mean() else np.nan,
                    crecimiento_anual_medio=P['crecimiento_anual'].mean(), ref_crecimiento=VD_GURVEN2007['crecimiento'],
                    semillas_extintas=int((P['poblacion_final'] == 0).sum()))
        if nac:
            N = pd.concat(nac).sort_values(['semilla', 'Padre', 'Tick'])
            N['intervalo_meses'] = N.groupby(['semilla', 'Padre'])['Tick'].diff() / (365 / 12)
            N['edad_padre'] = N['Edad_Padre_Dias'] / 365
            prim = N[N['Hijos_Previos'] == 0]
            fert = E.loc[['12_18', '18_30', '30_45', '45_65']].sum(axis=1).sum()  # años-agente de 12 a 65 (aprox. 12-55)
            fila.update(nacimientos=len(N), intervalo_mediana_meses=N['intervalo_meses'].median(),
                        intervalo_media_meses=N['intervalo_meses'].mean(), ref_intervalo_meses=VD_KAPLAN2000['intervalo_meses'],
                        edad_primer_hijo_media=prim['edad_padre'].mean(), ref_edad_primer_hijo=VD_KAPLAN2000['edad_primer_hijo'],
                        edad_al_parir_p95=N['edad_padre'].quantile(0.95), ref_edad_ultimo_hijo=VD_KAPLAN2000['edad_ultimo_hijo'],
                        nacimientos_por_anio_agente_12_65=len(N[N['Tick'] >= desde_dia]) / fert if fert else np.nan,
                        ref_intervalo_meses_agente=VD_KAPLAN2000['intervalo_meses_agente'])
            # 20261217 (usuario: añadir la edad media al último hijo): carreras reproductivas completas, es decir,
            # progenitores que murieron con VD_EDAD_FIN_FERTIL años o más, o que seguían vivos con esa edad al final.
            if muertes_edad and N['edad_padre'].notna().any():
                U = (N[N['edad_padre'].notna()].groupby(['semilla', 'Padre'])
                     .agg(ult_tick=('Tick', 'max'), ult_edad=('edad_padre', 'max')).reset_index())
                MU = pd.concat(muertes_edad).drop_duplicates(['semilla', 'Agente_ID'])
                U = U.merge(MU.rename(columns={'Agente_ID': 'Padre', 'Edad_Anos': 'edad_muerte'}), on=['semilla', 'Padre'], how='left')
                U['edad_fin'] = U['edad_muerte'].where(U['edad_muerte'].notna(),
                                                       U['ult_edad'] + (U['semilla'].map(fin_dia) - U['ult_tick']) / 365)
                comp = U[U['edad_fin'] >= VD_EDAD_FIN_FERTIL]
                # 20261217: Kaplan et al. 2000, Tabla 1, nota a: el intervalo es el que sigue a un hijo que sobrevive.
                # Aquí: intervalos en que el hijo anterior seguía vivo cuando nació el siguiente.
                if 'Hijo' in N.columns:
                    _N2 = N.copy(); _N2['hijo_previo'] = _N2.groupby(['semilla', 'Padre'])['Hijo'].shift()
                    _mt = MU[['semilla', 'Agente_ID', 'Tick']].rename(columns={'Agente_ID': 'hijo_previo', 'Tick': 'muere_previo'})
                    _N2 = _N2.merge(_mt, on=['semilla', 'hijo_previo'], how='left')
                    _sv = _N2[_N2['intervalo_meses'].notna() & (_N2['muere_previo'].isna() | (_N2['muere_previo'] > _N2['Tick']))]
                    fila.update(intervalo_sobrevive_media_meses=_sv['intervalo_meses'].mean() if len(_sv) else np.nan,
                                intervalo_sobrevive_n=len(_sv))
                fila.update(edad_ultimo_hijo_media=comp['ult_edad'].mean() if len(comp) else np.nan,
                            edad_ultimo_hijo_n=len(comp))
            # 20261202 (noche): fecundidad total por agente = suma de las tasas por edad del progenitor x ancho de franja
            # (12-18: 6 años, 18-30: 12, 30-45: 15, 45-55: 10), desde el día `desde_dia`. Meta: 5.7 / 2 = 2.85.
            Nd = N[(N['Tick'] >= desde_dia) & N['edad_padre'].notna()]
            if len(Nd):
                fb = pd.cut(Nd['edad_padre'], VD_BORDES, right=False, labels=VD_FRANJAS).astype(str).value_counts()
                tfr = sum(fb.get(fr, 0) / E.loc[fr].sum() * w for fr, w in (('12_18', 6), ('18_30', 12), ('30_45', 15), ('45_65', 10))
                          if E.loc[fr].sum() > 0)
                fila.update(fecundidad_total_por_agente=tfr, ref_fecundidad_total_por_agente=VD_GURVEN2007['tfr_agente'])
        if nacidos:
            NN = sum(x.fillna(0) for x in nacidos)
            for fr in VD_FRANJAS:
                a_, m_ = NN.loc[fr, 'anios'], NN.loc[fr, 'muertes']
                filas_n.append(dict(piloto=nombre, franja=fr, anios_agente_nacidos=a_, muertes_nacidos=m_,
                                    prob_anual_nacidos=1 - np.exp(-m_ / a_) if a_ > 0 else np.nan, ref_siler=ref[fr]))
            okn = [(r_['prob_anual_nacidos'], r_['ref_siler']) for r_ in filas_n if r_['piloto'] == nombre
                   and r_['anios_agente_nacidos'] >= anios_min and r_['prob_anual_nacidos'] > 0]
            fila['puntaje_siler_solo_nacidos'] = float(np.sqrt(np.mean([np.log(p / q) ** 2 for p, q in okn]))) if okn else np.nan
        filas_r.append(fila)
    dm = pd.DataFrame(filas_m); dr = pd.DataFrame(filas_r)
    dm.to_csv(os.path.join(salida, 'validacion_mortalidad_por_franja.csv'), index=False, encoding='utf-8-sig')
    dr.to_csv(os.path.join(salida, 'validacion_resumen.csv'), index=False, encoding='utf-8-sig')
    if filas_n:
        dn = pd.DataFrame(filas_n); dn.to_csv(os.path.join(salida, 'validacion_mortalidad_solo_nacidos.csv'), index=False, encoding='utf-8-sig')
        y = dn.pivot(index='franja', columns='piloto', values='prob_anual_nacidos')[[k for k in carpetas if k in set(dn['piloto'])]].reindex(VD_FRANJAS)
        y['Siler_HG'] = [ref[f] for f in VD_FRANJAS]
        print('\nProbabilidad anual de morir, todas las causas, SOLO nacidos en la simulación (sin fundadores):'); print(y.round(4).to_string())
        print('Años-agente de nacidos:'); print(dn.pivot(index='franja', columns='piloto', values='anios_agente_nacidos').reindex(VD_FRANJAS).round(0).to_string())
    if filas_t:
        dt = pd.concat(filas_t); dt.to_csv(os.path.join(salida, 'validacion_terminos_muerte_formula.csv'), index=False, encoding='utf-8-sig')
    pd.set_option('display.width', 260, 'display.max_columns', 40)
    x = dm.pivot(index='franja', columns='piloto', values='prob_anual')[list(carpetas)].reindex(VD_FRANJAS)
    x['Siler_HG'] = [ref[f] for f in VD_FRANJAS]
    print(f'\nProbabilidad anual de morir, todas las causas, desde el día {desde_dia}:')
    print(x.round(4).to_string())
    for col, tit in (('prob_anual_formula', 'solo por el sorteo de la fórmula'), ('prob_anual_otras', 'por otras causas (falta de Energía)')):
        y = dm.pivot(index='franja', columns='piloto', values=col)[list(carpetas)].reindex(VD_FRANJAS)
        print(f'\nProbabilidad anual de morir {tit}:'); print(y.round(4).to_string())
    print('\nAños-agente por franja:')
    print(dm.pivot(index='franja', columns='piloto', values='anios_agente')[list(carpetas)].reindex(VD_FRANJAS).round(0).to_string())
    print('\nResumen:'); print(dr.set_index('piloto').T.to_string())
    vd_deriva_anual(carpetas, salida)
    vd_fallos_reproduccion(carpetas, salida)
    vd_dias_sin_comer(carpetas, salida)
    return dm, dr


def vd_dias_sin_comer(carpetas, salida, reserva=20.0):
    """21 dic 2026 (usuario: el 0.18 debe confirmarse con un resultado del Analytics, sin pilotos especiales).
    Gasto de Energía por persona al día = (metabolismo + caminar, de resultado.json) / días-persona (integral de la
    población de datos_simulacion). Días sin comer = reserva (umbral inicial de Energía, 20) / gasto. Referencia:
    unos 60 días con agua (Kottusch 2009; 46 a 73 días en la huelga de hambre de 1981). Ojo: es el promedio de toda
    la población (los niños gastan menos por el factor de edad), no el de un adulto que deja de comer."""
    filas = []
    for nombre, c in carpetas.items():
        for rj in sorted(glob.glob(os.path.join(c, '*', 'resultado.json'))):
            d = os.path.dirname(rj); r = json.load(open(rj, encoding='utf-8'))
            fd = glob.glob(os.path.join(d, 'datos_simulacion_*.csv'))
            if not fd or 'energia_metabolismo_total' not in r:
                continue
            ds = pd.read_csv(fd[0]); t = ds['Tick'].to_numpy(float); pob = ds['Poblacion_Total'].to_numpy(float)
            if pob.ndim > 1: pob = pob[:, 0]
            t = np.concatenate(([0.0], t)); pob = np.concatenate(([float(r.get('poblacion_inicial', pob[0]))], pob))
            pd_ = float(np.trapezoid(pob, t))
            met, mov = r['energia_metabolismo_total'], r.get('energia_movimiento_total', 0.0)
            g = (met + mov) / pd_ if pd_ > 0 else np.nan
            filas.append(dict(piloto=nombre, semilla=r.get('semilla'), dias_persona=pd_, metabolismo_dia=met / pd_,
                              caminar_dia=mov / pd_, gasto_energia_dia=g, dias_sin_comer=reserva / g if g else np.nan))
    if not filas:
        return None
    df = pd.DataFrame(filas)
    df.to_csv(os.path.join(salida, 'validacion_dias_sin_comer.csv'), index=False, encoding='utf-8-sig')
    print('\nDías hasta Energía cero sin comer (reserva 20 / gasto diario por persona; referencia ~60):')
    print(df.groupby('piloto')[['metabolismo_dia', 'caminar_dia', 'gasto_energia_dia', 'dias_sin_comer']].agg(['mean', 'min', 'max']).round(3).to_string())
    return df


def vd_fallos_reproduccion(carpetas, salida, tramo_anios=10):
    """20261215 (usuario: la causa de cada nacimiento fallido es un resultado, no se afina). Del embudo de reproducción
    (embudo_reproduccion_*.csv) y, con gestación real, de gestaciones_*.csv. Por piloto y tramo de 10 años, en promedio
    por semilla y por año: cuántos ganaron el sorteo (o, sin sorteo, cumplieron la semana), cuántos tenían edad fértil,
    cuántos concibieron o tuvieron hijo, cuántos fallaron y por qué (dote insuficiente, sin pareja, otra; solo con
    REGISTRO_CAUSA_FALLO_REPRO, si no 'sin registro por causa') y cuántas madres murieron gestando (el hijo no nació).
    Escribe validacion_fallos_reproduccion.csv."""
    filas = []
    for nombre, carpeta in carpetas.items():
        acum, nsem = {}, 0
        for d in sorted(glob.glob(os.path.join(carpeta, '*'))):
            fe = glob.glob(os.path.join(d, 'embudo_reproduccion_*.csv'))
            if not fe or not os.path.exists(os.path.join(d, 'resultado.json')):
                continue
            nsem += 1
            e = pd.read_csv(fe[0], encoding='utf-8-sig')
            e['tramo'] = (e['Tick'] // (365 * tramo_anios)).astype(int)
            con_causa = 'Fallo_Dote_Insuficiente' in e.columns
            fg = glob.glob(os.path.join(d, 'gestaciones_*.csv'))
            g = pd.read_csv(fg[0], encoding='utf-8-sig') if fg else None
            for t, x in e.groupby('tramo'):
                a = acum.setdefault(t, {'dias': 0, 'gano': 0, 'edad': 0, 'efectivo': 0, 'fallos': 0, 'dote': 0,
                                        'pareja': 0, 'otra': 0, 'con_causa': True, 'muerte_gestante': 0, 'partos': 0})
                a['dias'] += len(x); a['gano'] += x['Gano_Sorteo'].sum(); a['edad'] += x['Paso_Filtro_Edad'].sum()
                a['efectivo'] += x['Nacimiento_Efectivo'].sum(); a['fallos'] += x['Fallo_Otras_Causas'].sum()
                if con_causa:
                    a['dote'] += x['Fallo_Dote_Insuficiente'].sum(); a['pareja'] += x['Fallo_Sin_Pareja'].sum()
                    a['otra'] += x['Fallo_Otra'].sum()
                else:
                    a['con_causa'] = False
                if g is not None and len(g):
                    gt = g[(g['Tick'] // (365 * tramo_anios)) == t]
                    a['muerte_gestante'] += int((gt['Evento'] == 'muerte_gestante').sum())
                    a['partos'] += int((gt['Evento'] == 'parto').sum())
        for t in sorted(acum):
            a = acum[t]; anios = a['dias'] / 365.0
            if anios <= 0:
                continue
            por = lambda v: round(v / anios, 2)
            f = {'piloto': nombre, 'desde_anio': t * tramo_anios, 'hasta_anio': (t + 1) * tramo_anios,
                 'semillas': nsem, 'anios_corrida_sumados': round(anios, 1),
                 'ganaron_sorteo_por_anio': por(a['gano']), 'en_edad_fertil_por_anio': por(a['edad']),
                 'concibieron_o_nacieron_por_anio': por(a['efectivo']), 'fallaron_por_anio': por(a['fallos']),
                 'frac_fallo': round(a['fallos'] / a['edad'], 3) if a['edad'] else float('nan')}
            if a['con_causa']:
                f.update({'fallo_dote_insuficiente_por_anio': por(a['dote']), 'fallo_sin_pareja_por_anio': por(a['pareja']),
                          'fallo_otra_por_anio': por(a['otra'])})
            else:
                f.update({'fallo_dote_insuficiente_por_anio': 'sin registro por causa',
                          'fallo_sin_pareja_por_anio': 'sin registro por causa', 'fallo_otra_por_anio': 'sin registro por causa'})
            f.update({'madres_muertas_gestando_por_anio': por(a['muerte_gestante']), 'partos_de_gestacion_por_anio': por(a['partos'])})
            filas.append(f)
    if filas:
        pd.DataFrame(filas).to_csv(os.path.join(salida, 'validacion_fallos_reproduccion.csv'), index=False, encoding='utf-8-sig')


def vd_deriva_anual(carpetas, salida):
    """20261203 (madrugada). Deriva año por año, promedio de semillas: población, agentes en edad fértil, probabilidad
    SEMANAL media de reproducirse entre fértiles, nacimientos por agente fértil y año, satisfactores medios y términos
    medios de la fórmula. Sirve para ver si el motor es estacionario: una ordenada al origen calibrada en un tramo
    corto solo sirve si los términos no se mueven solos con el tiempo. Salida: validacion_deriva_anual.csv."""
    filas = []
    for nombre, c in carpetas.items():
        por_semilla = []
        for d in sorted(glob.glob(os.path.join(c, '*', ''))):
            fp, ft, fn = (glob.glob(os.path.join(d, x)) for x in ('probabilidades_reales_S*.csv', 'terminos_formula_S*.csv', 'nacimientos_S*.csv'))
            if not (fp and ft):
                continue
            p = pd.read_csv(fp[0]); t = pd.read_csv(ft[0])
            p['anio'] = p['Tick'] // 365; t['anio'] = t['Tick'] // 365
            a_ = p.groupby('anio').agg(poblacion=('Poblacion', 'mean'), fertiles=('N_EdadFertil', 'mean'),
                                       p_repro_semanal_fertiles=('P_Reproduccion_EdadFertil_Promedio', 'mean'),
                                       energia=('Energy_avg', 'mean'), seguridad=('Security_avg', 'mean'),
                                       social=('Social_avg', 'mean'), estima=('Esteem_avg', 'mean'))
            cols = [k for k in t.columns if k.startswith('term_') and k.endswith('_avg')]
            a_ = a_.join(t.groupby('anio')[cols].mean())
            if fn:
                n = pd.read_csv(fn[0])
                a_['nacimientos'] = (n['Tick'] // 365).value_counts().reindex(a_.index).fillna(0)
            por_semilla.append(a_)
        if not por_semilla:
            continue
        g = pd.concat(por_semilla).groupby(level=0).mean()
        if 'nacimientos' in g:
            g['nacimientos_por_fertil'] = g['nacimientos'] / g['fertiles']
        g.insert(0, 'piloto', nombre)
        filas.append(g.reset_index())
    if filas:
        D = pd.concat(filas)
        D.to_csv(os.path.join(salida, 'validacion_deriva_anual.csv'), index=False, encoding='utf-8-sig')
        print('\nDeriva anual (cada 5 años): probabilidad semanal de reproducirse y nacimientos por agente fértil')
        print(D[D['anio'] % 5 == 0][['piloto', 'anio', 'poblacion', 'fertiles', 'p_repro_semanal_fertiles',
                                    'nacimientos_por_fertil', 'seguridad', 'social']].round(3).to_string(index=False))


def vd_calibrar_motores(carpeta, salida, desde_dia=365, bs=(0.5, 0.75, 1.0, 1.5, 2.0),
                        bases=(0.0025, 0.005, 0.01, 0.02, 0.04), anios_min=20):
    """20261202 (noche, autorización del usuario para calibrar los motores de probabilidad). Con un piloto ya corrido en
    el modo "calibrada" (logit P_semana = b*D - c):
    1. MUERTE (contrafactual estático): con el reparto de D de todas las evaluaciones semanales (distribucion_D) y las
       muertes medidas por otras causas (falta de Energía), calcula la probabilidad anual de morir por franja, con todas
       las causas, para cada combinación de pendiente b y nivel base (probabilidad anual en D = 0, que define c), y su
       puntaje contra Siler. Supone que los agentes no cambian de D al cambiar la regla, así que solo orienta el
       siguiente piloto. Un solo c y una sola b para todas las edades: la forma por edad tiene que salir del modelo.
    2. REPRODUCCIÓN (calibración iterativa): c_repro_nuevo = c_repro + ln(meta / medido), con la fecundidad total por
       agente (meta 2.85 = 5.7 / 2, Gurven y Kaplan 2007). Es la corrección de los momios para probabilidades chicas."""
    os.makedirs(salida, exist_ok=True)
    dm, dr = vd_validacion_demografica({'piloto': carpeta}, salida, desde_dia=desde_dia, anios_min=anios_min)
    dm = dm.set_index('franja')
    d = pd.concat(pd.read_csv(x) for x in glob.glob(os.path.join(carpeta, '*', 'distribucion_D_S*.csv')))
    d = d[d['Tick'] >= desde_dia].groupby(['Franja', 'D_desde'])['N_eval'].sum().reset_index()
    d['D'] = d['D_desde'] + 0.125
    ref = {fr: vd_siler_prob_anual(VD_BORDES[i], VD_BORDES[i + 1]) for i, fr in enumerate(VD_FRANJAS)}
    filas = []
    for b in bs:
        for base in bases:
            h = 1 - (1 - base) ** (1 / 52); c = np.log((1 - h) / h)
            fila = dict(b=b, base_anual=base, c=c)
            logs = []
            for fr, g in d.groupby('Franja'):
                if fr not in dm.index or dm.loc[fr, 'anios_agente'] < anios_min:
                    continue
                x = b * g['D'].values - c
                p = 1 / (1 + np.exp(-np.clip(x, -700, 700)))
                n = g['N_eval'].sum()
                q_sem = float((np.log1p(-np.minimum(p, 1 - 1e-12)) * g['N_eval'].values).sum() / n)   # log de sobrevivir una semana, promedio
                tasa_f = -q_sem * 52
                tasa_o = -np.log(1 - dm.loc[fr, 'prob_anual_otras']) if dm.loc[fr, 'prob_anual_otras'] < 1 else np.inf
                q = 1 - np.exp(-(tasa_f + tasa_o))
                fila[f'q_{fr}'] = q
                if q > 0:
                    logs.append(np.log(q / ref[fr]))
            fila['puntaje_siler'] = float(np.sqrt(np.mean(np.square(logs)))) if logs else np.nan
            filas.append(fila)
    t = pd.DataFrame(filas).sort_values('puntaje_siler')
    t.to_csv(os.path.join(salida, 'calibracion_muerte_contrafactual.csv'), index=False, encoding='utf-8-sig')
    print('\nMuerte, contrafactual estático (todas las causas; la falta de Energía se deja como se midió):')
    print(t.head(10).round(4).to_string(index=False))
    # reproducción
    par = None
    for pj in glob.glob(os.path.join(carpeta, '*', 'parametros_simulacion_S*.csv')):
        for linea in open(pj, encoding='utf-8'):
            partes = linea.split(',', 3)   # la descripción puede traer comas
            if len(partes) >= 3 and partes[1] == 'REPRO_C':
                par = float(partes[2]); break
        if par is not None:
            break
    r = dr.iloc[0]
    if par is not None and r.get('fecundidad_total_por_agente', 0) > 0:
        nuevo = par + np.log(VD_GURVEN2007['tfr_agente'] / r['fecundidad_total_por_agente'])
        print(f"\nReproducción: REPRO_C = {par:.3f}, fecundidad total por agente medida = {r['fecundidad_total_por_agente']:.3f}, "
              f"meta = {VD_GURVEN2007['tfr_agente']}; siguiente REPRO_C sugerido = {nuevo:.3f}")
    return t


def main_ofat(raiz, parcial=False, sin_analizador=False):
    """Posproceso completo de un lote OFAT bajo `raiz`: verificación de integridad (usa
    OFAT_lanzador_1547.py --verificar), consolidación, reproducibilidad, diagnóstico ligero por
    bloque y comparación Mann-Whitney/Holm de cada escenario contra la línea base E1."""
    import subprocess
    out = os.path.join(raiz, "_posproceso")
    os.makedirs(out, exist_ok=True)
    py = sys.executable
    lanzador = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "utilidades_ofat", "OFAT_lanzador_1547.py")

    print("1. Verificación de integridad ...")
    if os.path.isfile(lanzador):
        r = subprocess.run([py, "-I", lanzador, "--verificar"], capture_output=True, text=True,
                             encoding="utf-8", errors="replace")
        print(r.stdout.strip()[-1500:])
        with open(os.path.join(out, "verificacion.txt"), "w", encoding="utf-8") as f:
            f.write(r.stdout)
        if r.returncode != 0 and not parcial:
            print("El lote NO está completo o tiene corridas con problemas; revisar verificacion.txt. "
                  "(parcial=True para continuar igual.)")
            return
    else:
        print(f"   ⚠️  No se encontró {lanzador}; se omite la verificación contra el plan.")

    print("2. Consolidación ...")
    df = ofat_consolidar(raiz)
    df.to_csv(os.path.join(out, "resumen_OFAT_por_simulacion.csv"), index=False, encoding="utf-8-sig")
    if len(df):
        g = ofat_resumen_por_celda(df)
        g.to_csv(os.path.join(out, "resumen_OFAT_por_celda.csv"), index=False, encoding="utf-8-sig")
        pd.set_option("display.width", 220)
        print(g.round(1).to_string(index=False))
    else:
        print("   Aún no hay simulaciones terminadas.")

    print("3. Reproducibilidad ...")
    rp = ofat_reproducibilidad(raiz)
    rp.to_csv(os.path.join(out, "reproducibilidad.csv"), index=False, encoding="utf-8-sig")
    if len(rp):
        print(f"   {len(rp)} combinaciones; con las 3 corridas: {int((rp.corridas_disponibles == 3).sum())}; "
              f"idénticas (resultado y huellas): {int((rp.resultado_identico & rp.huellas_identicas).sum())}")
        malas = rp[(rp.corridas_disponibles == 3) & ~(rp.resultado_identico & rp.huellas_identicas)]
        if len(malas):
            print("   NO IDÉNTICAS:\n", malas[["combinacion", "detalle"]].to_string(index=False))
    else:
        print("   Sin pares de reproducibilidad todavía.")

    if not sin_analizador:
        print("4. Diagnóstico ligero por bloque ...")
        cwd_original = os.getcwd()
        mapa = _ofat_carpetas_bloque(raiz)
        for b in ["A_principal", "B_OFAT_f", "C_OFAT_extraccion", "F_OFAT_hacinamiento", "E_largas",
                  "G_OFAT_fundadores", "H_OFAT_nacidos", "I_OFAT_interruptores", "J_OFAT_recursos_consumo",
                  "K_OFAT_extraccion_hacinamiento", "L_OFAT_herencia_umbrales", "M_OFAT_amistad", "N_OFAT_vecindad"]:
            carpeta = os.path.abspath(mapa.get(b, os.path.join(raiz, b)))
            if not os.path.isdir(carpeta) or not glob.glob(os.path.join(carpeta, "*", "resultado.json")):
                continue
            o = os.path.join(raiz, "_analisis", b)
            # 20261119 (petición del usuario): las salidas nuevas REEMPLAZAN a las viejas. Los
            # nombres llevan fecha y hora, así que sin limpiar se acumulaban corridas de distintas
            # fechas en la misma carpeta (había del 21 oct y del 1 nov mezcladas).
            if os.path.isdir(o):
                shutil.rmtree(o)
            os.makedirs(o, exist_ok=True)
            try:
                os.chdir(o)
                analizar_diseno_nuevo(carpeta, [])
            finally:
                os.chdir(cwd_original)
            al = glob.glob(os.path.join(o, "diagnostico_alertas_*.csv"))
            if al:
                t = pd.read_csv(sorted(al)[-1])
                print(f"   {b}: {len(t)} alertas", (t.groupby('Alerta').size().to_dict() if len(t) else ""))

    if len(df):
        print("5. Preguntas P21-P30 (cada escenario OFAT contra la línea base E1, Mann-Whitney + Holm) ...")
        escenarios = sorted(e for e in df.escenario.dropna().unique() if e != "E1")
        edades = sorted(df.edad.dropna().unique())
        comp = ofat_comparar_vs_base(df, escenarios, edades)
        comp.to_csv(os.path.join(out, "P21_P30_comparacion_vs_base.csv"), index=False, encoding="utf-8-sig")
        if len(comp):
            resumen_sig = comp[comp["sig_0.05"] == "SI"].groupby(["pregunta_id", "pregunta"]).size()
            print(f"   {len(comp)} comparaciones. Significativas tras Holm: {int((comp['sig_0.05'] == 'SI').sum())}")
            for (pid, ptxt), n in resumen_sig.items():
                print(f"   {pid} ({ptxt[:90]}...): {n} variables/edades con diferencia significativa")
        # 20261129: E28 y E29 (renovables a la mitad y al doble, sin tecnología) contra E17 (tecnología apagada).
        alt = [e for e in ("E28", "E29") if e in escenarios]
        if alt and "E17" in escenarios:
            c17 = ofat_comparar_vs_base(df, alt, edades, baseline="E17")
            c17.to_csv(os.path.join(out, "P52_P53_E28_E29_vs_E17.csv"), index=False, encoding="utf-8-sig")
            print(f"   E28 y E29 contra E17: {len(c17)} comparaciones, significativas tras Holm: "
                  f"{int((c17['sig_0.05'] == 'SI').sum()) if len(c17) else 0}")

    print("6. P6, P11, P17 y P20 corregidas ...")
    pc_lote(raiz)
    print("7. Muertes adultas ...")
    ma_lote(raiz)
    if len(df):
        print("8. Lote 21: tamaños de efecto, canales de la fórmula de muerte, validación, P40 y liderazgos ...")
        l21_reporte(raiz, df_ofat=df)

    print("Listo. Salidas en", out)


# ============================================================================
# 20261206: PIZARRA DE PILOTOS (pedido del usuario: "lo que quepa en una pizarra con post-it en cuadrícula")
# Filas = pilotos agrupados por rama; columnas = métricas de viabilidad contra su referencia.
# Primera fila = referencias. Color = distancia a la referencia (verde cerca, ámbar regular, rojo lejos).
# Lee todas las carpetas _validacion_* (la más reciente manda) y la configuración de resultado.json.
# ============================================================================
PZ_METRICAS = [  # (columna en validacion_resumen, nombre, referencia, escala de la distancia, fuente)
    ('puntaje_ajuste_siler', 'Puntaje Siler (menor = mejor)', 0.0, 1.0, 'Siler (cazadores-recolectores)'),
    ('supervivencia_15', 'Supervivencia a 15 años', 0.575, 0.575, 'Gurven y Kaplan 2007 (0.55-0.60)'),
    ('crecimiento_pct', 'Crecimiento %/año', 1.0, 1.0, 'Gurven y Kaplan 2007 (~1 %/año)'),
    ('fecundidad_total_por_agente', 'Fecundidad (hijos por persona, no por mujer)', 2.85, 2.85, 'Kaplan et al. 2000'),
    ('muerte_0_1', 'Muerte antes del año (nacidos)', 0.2335, 0.2335, 'Siler'),
    # 20261217 (usuario): tres cifras más para la distancia de calibración de la bianclada
    ('intervalo_sobrevive_media_meses', 'Intervalo entre nacimientos tras hijo vivo (meses, por agente)', 82.6, 82.6, 'Kaplan et al. 2000, Tabla 1 (41.3 por mujer)'),
    ('edad_primer_hijo_media', 'Edad media al primer hijo', 19.7, 19.7, 'Kaplan et al. 2000'),
    ('edad_ultimo_hijo_media', 'Edad media al último hijo', 39.0, 39.0, 'Kaplan et al. 2000'),
]
PZ_SOLO_VALIDACION = {'edad_ultimo_hijo_media'}  # 17 dic (usuario): se mide en corridas largas, fuera de la distancia de calibración
PZ_N_HISTORICAS = 5  # 20261217: la columna 'distancia' sigue con las 5 primeras, para no reescribir la historia


def pz_config(carpeta):
    """Configuración del piloto (dict 'extra') leída del resultado.json de su primera semilla."""
    import glob, json as _j
    for r in sorted(glob.glob(os.path.join(carpeta, '*', 'resultado.json'))):
        try:
            _d = _j.load(open(r, encoding='utf-8'))
            cfg = {**(_d.get('parametros_escenario') or {}), **(_d.get('extra') or {})}
            # lo registrado por el simulador al correr manda (incluye valores por omisión de esa fecha)
            for pc in glob.glob(os.path.join(os.path.dirname(r), 'parametros_simulacion_*.csv'))[:1]:
                def _v(x):
                    t = str(x).strip()
                    if t in ('True', 'False'): return t == 'True'
                    if t in ('None', 'nan', ''): return None
                    try: return float(t)
                    except ValueError: return t
                import csv as _csv
                with open(pc, encoding='utf-8-sig', newline='') as _fh:
                    for q in _csv.reader(_fh):
                        if len(q) >= 3 and q[1] != 'Parametro':
                            cfg[q[1]] = _v(q[2])
            if isinstance(cfg.get('EDAD_MAXIMA_UNIFORME'), str):
                cfg['EDAD_MAXIMA_UNIFORME'] = [float(x) for x in cfg['EDAD_MAXIMA_UNIFORME'].strip('[]').split(',')]
            return cfg
        except Exception as _e:
            print('pizarra: no pude leer', r, _e)
            continue
    return {}


def pz_describir(ex):
    """Rama y opciones en palabras."""
    if ex.get('MUERTE_SOLO_ENERGIA'):
        rama = 'sin motor de muerte'
    elif str(ex.get('MUERTE_PUNTO_CERO')) == 'calibrada' or (ex.get('ANCLAJE_DEMOGRAFICO') and ex.get('MUERTE_PUNTO_CERO') in (None, 'None')):
        rama = 'bianclada'  # 20261208: antes "anclada"
    elif ex.get('MONOANCLA_K') not in (None, 'None', ''):
        rama = 'monoanclada'
    else:
        rama = 'desanclada'
    cm = ex.get('COETANEIDAD_MODO') or ('bandas_vecinas' if ex.get('ANCLAJE_DEMOGRAFICO') or rama == 'desanclada' else 'promedio_vecinas')
    vara = 'promedio' if 'promedio' in cm else ('suma' if 'producto' in cm else ('cómoda' if 'bandas' in cm else cm))
    if str(ex.get('TERMINO_MODO', 'log_piso')) == 'acotado':
        forma = 'acotada'
    elif ex.get('LAPLACE_SATISFACTORES'):
        forma = 'Laplace'
    else:
        forma = 'log'
    if rama == 'sin motor de muerte' and ex.get('REPRODUCCION_SIN_SORTEO') in (True, 'True'):
        forma = 'no aplica'  # 20261214 (usuario): sin sorteo de muerte ni de reproducción no hay forma del término
    otros = []
    if ex.get('PROTECCION_UMBRAL_PROPIO'): otros.append('umbral propio')
    if ex.get('CUIDADO_PADRES'): otros.append('cuidado padres')
    if ex.get('RAZON_LOCAL_ABSOLUTA'): otros.append('razón ' + str(ex['RAZON_LOCAL_ABSOLUTA']))
    if vara != 'cómoda' and ex.get('PESO_FUNDADORES', 'memoria_viva') == 'memoria_viva': otros.append('memoria viva')
    if any(k.startswith('PUNTO_NEUTRO') and v not in (False, None, 'False') for k, v in ex.items()): otros.append('punto neutro')
    if ex.get('ABUNDANCIA_LOCAL'): otros.append('abundancia local')
    if rama == 'desanclada' and 'DIVISION_SEMANAL_52' not in ex: otros.append('entre 52 (antes del interruptor)')
    if ex.get('DIVISION_SEMANAL_52') not in (None, False, 'False'): otros.append('entre 52' if ex['DIVISION_SEMANAL_52'] is True else 'semanal ' + str(ex['DIVISION_SEMANAL_52']))
    if ex.get('EDAD_MAXIMA_UNIFORME'): otros.append('edad máx. %s' % '-'.join(str(int(x)) for x in ex['EDAD_MAXIMA_UNIFORME']))
    if rama == 'monoanclada':
        _k = float(ex['MONOANCLA_K']); _h = 1.0 / (1.0 + math.exp(_k))
        otros.insert(0, 'k %.2f (%.2g %% anual en la vara)' % (_k, 100 * (1 - (1 - _h) ** 52)))
    _sin_sorteo = ex.get('REPRODUCCION_SIN_SORTEO') in (True, 'True')
    if _sin_sorteo: otros.append('sin sorteo')
    elif rama == 'sin motor de muerte' and str(ex.get('MUERTE_PUNTO_CERO')) == 'logistica': otros.append('sorteo sin constante')
    if ex.get('COSTO_PARTO_REAL') in (True, 'True'): otros.append('costo del parto')
    if ex.get('COSTO_PARTO_EN_UMBRAL') in (True, 'True'): otros.append('costo en el umbral de la madre')  # 20261210
    if ex.get('GESTACION_REAL') in (True, 'True'): otros.append('gestación real')
    if ex.get('GESTACION_DOTE_APARTADA') in (True, 'True'): otros.append('dote apartada')  # 20261212
    if ex.get('MEMORIA_SIN_MUERTOS') in (True, 'True'): otros.append('muertos fuera de la memoria')  # 20261212
    # 20261216: ciclo reproductivo, herencia y muertos fuera de las cuentas
    for _k, _lbl in (('AHORRO_PARTO_ANTICIPADO', 'ahorro anticipado'), ('CICLO_MENSTRUAL', 'ciclo menstrual'),
                     ('HIJOS_SOLO_VIVOS', 'solo hijos vivos'), ('HERENCIA_AL_MORIR', 'herencia'),
                     ('CONTACTOS_SIN_MUERTOS', 'contactos sin muertos')):
        if ex.get(_k) in (True, 'True'): otros.append(_lbl)
    # 20261214: ajustes a la amistad y la memoria (puntos 1, 5, 6, 7 y 8 del usuario)
    _am = [lbl for k, lbl in (('VALOR_DANO_COMPLETO', 'daño completo en el valor'),
                              ('VALOR_EN_ENERGIA', 'valor en energía'),
                              ('AMISTAD_CIERRE_POR_MUERTE', 'la muerte cierra la amistad'),
                              ('AMISTAD_SALE_VALOR_NEGATIVO', 'valor negativo deja de ser amigo'),
                              ('REGISTRO_CUPO_SEMANAL', 'registro semanal del cupo')) if ex.get(k) in (True, 'True')]
    if len(_am) == 5: otros.append('ajustes de amistad (los cinco)')
    else: otros.extend(_am)
    if ex.get('CUPO_SOLO_SOBRE_CORTE') in (True, 'True'): otros.append('cupo solo sobre el corte del 90 %')  # 20261214
    if ex.get('CUPO_DESPLAZA_SI_VALE_MAS') in (True, 'True'): otros.append('con cupo lleno entra solo si vale más')  # 20261214
    if ex.get('AMISTAD_MUTUA_POSITIVA') in (True, 'True'): otros.append('amistad mutua en positivo')  # 20261214
    _ucp = ex.get('UMBRAL_CRECE_PIB')  # 20261210: D1 se llama UMBRALES+PIB (petición del usuario)
    if _ucp == 'sustituye': otros.append('UMBRALES+PIB (sin constante)')
    elif _ucp in (True, 'True', 'complemento'): otros.append('UMBRALES+PIB (más la constante)')
    if ex.get('METABOLISMO_CRECE_PIB') in (True, 'True'): otros.append('metabolismo+PIB')
    if str(ex.get('VELOCIDAD_MODO')) == 'marcha': otros.append('velocidad por edad (marcha)')
    if ex.get('TASA_OLVIDO') not in (None, 'None', '') and abs(float(ex['TASA_OLVIDO']) - 1e-4) > 1e-12:
        otros.append('sin olvido' if float(ex['TASA_OLVIDO']) == 0 else 'olvido %g/día' % float(ex['TASA_OLVIDO']))
    if ex.get('EXIGENCIA_CASCADA_MENORES') in (True, 'True'): otros.append('exigencia en cascada')
    if ex.get('DEPENDENCIA_INFANTIL_ANIOS') not in (None, 'None', ''): otros.append('destete %s' % ex['DEPENDENCIA_INFANTIL_ANIOS'])
    if 'REPRO_C' in ex and not _sin_sorteo and (rama == 'bianclada' or (rama == 'sin motor de muerte' and str(ex.get('MUERTE_PUNTO_CERO')) == 'calibrada')):
        otros.append('REPRO_C %g' % ex['REPRO_C'])
    return rama, vara, forma, ', '.join(otros)


def pz_economia(carpeta, solo_completas=True):
    """20261209 (usuario: "También podemos medir inflación!"). Indicadores de reporte por piloto, promedio de sus semillas.
    Se reconstruyen de las columnas diarias de pib_per_capita_*.csv (Energia_dia, Seguridad_dia, precio del día, Vivos),
    que existen en las dos versiones del archivo (ronda 27 y desde la 28):
      - PIB a precios constantes = Energía + Seguridad × precio del día 1; a precios corrientes = × precio del día.
      - Por persona en 365 días = suma de 365 días ÷ promedio de vivos.
      - Crecimiento, %/año: (PIB per cápita a precios constantes del último año ÷ del primer año)^(1/años) − 1.
      - Inflación, %/año: lo mismo con el deflactor implícito = PIB a precios corrientes ÷ a precios constantes.
    La energía es la "moneda" del modelo (su precio siempre es 1), así que la inflación mide solo cuánto se encarece la
    Seguridad frente a la energía, pesada por su parte en el producto. No entran a la distancia.
    20261209 (usuario: con la tecnología la "moneda" pierde valor): precios en DÍAS DE TRABAJO (trabajo comandado),
    si el archivo trae Dias_trabajo_* (desde la ronda 28). Días de trabajo = agentes distintos que extrajeron ese día.
      - Producto: días totales ÷ PIB a precios constantes; energía: días en energía ÷ energía; Seguridad: días en Seguridad ÷ unidades.
      - Tasa %/año del primer año al último. Negativa = cuesta menos esfuerzo (deflación en esfuerzo).
    20261210 (usuario): productividad laboral = producto a precios constantes ÷ días de trabajo (personas ocupadas
    por día). Se reporta su crecimiento %/año (primer año contra el último) y su nivel en el último año. No va a la
    pizarra: sale en _pizarra/economia_pilotos.csv."""
    import glob
    crec, infl = [], []
    dias = {'producto': [], 'energia': [], 'seguridad': []}
    prod_pct, prod_niv = [], []
    com_pct, com_parte = [], []
    for f in glob.glob(os.path.join(carpeta, '*', 'pib_per_capita_*.csv')):
        if solo_completas and not os.path.exists(os.path.join(os.path.dirname(f), 'resultado.json')):
            continue
        try:
            d = pd.read_csv(f, encoding='utf-8-sig')
        except Exception:
            continue
        cp = 'Precio_seguridad_dia' if 'Precio_seguridad_dia' in d else ('Precio_seguridad' if 'Precio_seguridad' in d else None)
        if cp is None or len(d) < 730:
            continue
        pos = d[d[cp] > 0]
        if not len(pos):
            continue
        p0 = pos[cp].iloc[0]
        real = d['Energia_dia'] + d['Seguridad_dia'] * p0
        nom = d['Energia_dia'] + d['Seguridad_dia'] * d[cp]
        n = len(d); a, b = slice(0, 365), slice(n - 365, n)
        va, vb = d['Vivos'].iloc[a].mean(), d['Vivos'].iloc[b].mean()
        if not (va > 0 and vb > 0):
            continue
        ra, rb = real.iloc[a].sum() / va, real.iloc[b].sum() / vb
        na, nb = nom.iloc[a].sum() / va, nom.iloc[b].sum() / vb
        anios = (n - 365) / 365.0
        # 20261210 (usuario: ¿y el sector servicios?): comercio de Seguridad = energía pagada en el mercado (E_acum),
        # por persona; su crecimiento y su parte en el PIB a precios corrientes del último año.
        fmk = glob.glob(os.path.join(os.path.dirname(f), 'mercado_seguridad_*.csv'))
        if fmk:
            try:
                mk = pd.read_csv(fmk[0], encoding='utf-8-sig')[['Tick', 'E_acum']].dropna()
                e_en = lambda t: float(np.interp(t, mk['Tick'], mk['E_acum']))
                t1 = d['Tick'].iloc[-1]
                ca, cb = (e_en(d['Tick'].iloc[364]) - e_en(d['Tick'].iloc[0])) / va, (e_en(t1) - e_en(d['Tick'].iloc[n - 365])) / vb
                if nb > 0:
                    com_parte.append(cb / nb)
                if ca > 0 and cb > 0 and anios > 0:
                    com_pct.append((cb / ca) ** (1 / anios) - 1)
            except Exception:
                pass
        if ra > 0 and rb > 0 and anios > 0:
            crec.append((rb / ra) ** (1 / anios) - 1)
            infl.append(((nb / rb) / (na / ra)) ** (1 / anios) - 1)
            if 'Dias_trabajo_total' in d and anios > 0:
                for k, num, den in (('producto', 'Dias_trabajo_total', real), ('energia', 'Dias_trabajo_energia', d['Energia_dia']),
                                    ('seguridad', 'Dias_trabajo_seguridad', d['Seguridad_dia'])):
                    qa, qb = den.iloc[a].sum(), den.iloc[b].sum()
                    ta, tb = d[num].iloc[a].sum(), d[num].iloc[b].sum()
                    if qa > 0 and qb > 0 and ta > 0 and tb > 0:
                        dias[k].append(((tb / qb) / (ta / qa)) ** (1 / anios) - 1)
                        if k == 'producto':
                            prod_pct.append(((qb / tb) / (qa / ta)) ** (1 / anios) - 1)
                            prod_niv.append(qb / tb)
    m = lambda v: 100 * sum(v) / len(v) if v else float('nan')
    return (m(crec), m(infl), m(dias['producto']), m(dias['energia']), m(dias['seguridad']), m(prod_pct),
            (sum(prod_niv) / len(prod_niv)) if prod_niv else float('nan'), m(com_pct), m(com_parte))


def _md_a_html(txt):
    """Markdown mínimo (viñetas, negritas, código) a HTML, para la pizarra."""
    import html as _h, re
    out, lista = [], False
    for ln in txt.splitlines():
        t = ln.strip()
        if not t:
            continue
        es_lista = re.match(r'^[-*]\s+', t) is not None
        t2 = _h.escape(re.sub(r'^[-*]\s+', '', t)) if es_lista else _h.escape(t)
        t2 = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t2)
        t2 = re.sub(r'`(.+?)`', r'<code>\1</code>', t2)
        if es_lista:
            if not lista: out.append('<ul>'); lista = True
            out.append(f'<li>{t2}</li>')
        else:
            if lista: out.append('</ul>'); lista = False
            out.append(f'<p>{t2}</p>')
    if lista: out.append('</ul>')
    return '\n'.join(out)



def _md_variantes(raiz):
    """20261217 (usuario): docs/variantes_en_prueba.md se juntó con la bitácora. Las secciones "Líneas base vigentes"
    y "En diseño" están en la anotación de ramas de docs/bitacora_proyecto.md. Si no existe, usa el archivo viejo."""
    d = os.path.join(os.path.dirname(os.path.abspath(raiz)), 'docs')
    for f in ('bitacora_proyecto.md', 'variantes_en_prueba.md'):
        if os.path.exists(os.path.join(d, f)):
            return os.path.join(d, f)
    return os.path.join(d, 'variantes_en_prueba.md')

def pz_cabecera(raiz):
    """20261210: arriba de la pizarra, la sección "Líneas base vigentes" de docs/variantes_en_prueba.md."""
    fmd = _md_variantes(raiz)  # 20261217: la lista vive en la bitácora (anotación de ramas)
    if not os.path.exists(fmd):
        return ''
    txt, en = [], False
    for ln in open(fmd, encoding='utf-8'):
        if ln.startswith('#'):
            en = ln.strip('# \n').lower().startswith('líneas base vigentes')
            if en: txt.append('**' + ln.strip('# \n') + '**')
            continue
        if en: txt.append(ln.rstrip())
    return f'<div class="caja">{_md_a_html(chr(10).join(txt))}</div>' if txt else ''


def pz_bitacora(raiz):
    """20261210 (mecanismo propuesto al usuario): debajo de la pizarra, sus solicitudes y preguntas de cada ronda con su
    estado y la respuesta, leídas de docs/bitacora_solicitudes.md (una tabla markdown: Fecha | Solicitud o pregunta |
    Estado | Respuesta o resultado)."""
    import html as _h
    fmd = os.path.join(os.path.dirname(os.path.abspath(raiz)), 'docs', 'bitacora_solicitudes.md')
    if not os.path.exists(fmd):
        return ''
    filas = []
    for ln in open(fmd, encoding='utf-8'):
        if ln.startswith('|') and not ln.startswith('|---') and not ln.lower().startswith('| fecha'):
            c = [x.strip() for x in ln.strip().strip('|').split('|')]
            if len(c) >= 4:
                filas.append(c[:4])
    if not filas:
        return ''
    col = {'hecho': '#C0DD97', 'en curso': '#FAC775', 'pendiente': '#F1EFE8', 'respondida': '#E6F1FB', 'descartado': '#F7C1C1'}
    cuerpo = ''.join(
        f'<tr><td>{_h.escape(a)}</td><td class="bt">{_md_a_html(b)}</td>'
        f'<td style="background:{col.get(c.lower(), "#F1EFE8")}">{_h.escape(c)}</td><td class="bt">{_md_a_html(d)}</td></tr>'
        for a, b, c, d in filas)
    return ('<h3>Solicitudes y preguntas del usuario (más reciente arriba)</h3><table><thead><tr><th>Fecha</th>'
            '<th>Solicitud o pregunta</th><th>Estado</th><th>Respuesta o resultado</th></tr></thead>'
            f'<tbody>{cuerpo}</tbody></table>')


def pz_corrida_de_linea(raiz, extra):
    """20261215: carpeta de una corrida cuyo extra es idéntico al de la línea base (la de número de piloto más alto,
    prefiriendo las completas sobre las detenidas a mano)."""
    mejor = None
    for fj in glob.glob(os.path.join(raiz, '[0-9]*', '*', 'resultado.json')):
        try:
            r = json.load(open(fj, encoding='utf-8'))
        except Exception:
            continue
        _sin_reg = lambda e: {k: v for k, v in (e or {}).items() if not k.startswith('REGISTRO_')}
        if _sin_reg(r.get('extra')) != _sin_reg(extra) or not glob.glob(os.path.join(os.path.dirname(fj), 'parametros_simulacion_*.csv')):
            continue
        num = int(re.match(r'(\d+)', os.path.basename(os.path.dirname(os.path.dirname(fj)))).group(1))
        clave = (not r.get('parcial', False), num)
        if mejor is None or clave > mejor[0]:
            mejor = (clave, os.path.dirname(fj))
    return mejor[1] if mejor else None


def pz_hoja_configuracion(raiz, wb, gris, corridas=None, ajustes=None):
    """20261231: corridas = {línea: carpeta} para leer corridas fuera de resultados_simulacion; ajustes = {parámetro: valor} para lo
    que esas corridas llevaban distinto de la línea base (se anota en la descripción).
    20261215: hoja Configuración. Un renglón por parámetro del simulador con su valor en cada línea base vigente,
    leído del parametros_simulacion_*.csv de una corrida con el mismo extra (no se infiere: es lo que el simulador
    usó). Columnas: parámetro, descripción, valor en cada línea, si la línea lo fija en su extra y si difiere entre
    líneas."""
    from openpyxl.styles import Font, Alignment, PatternFill
    from openpyxl.worksheet.table import Table, TableStyleInfo
    flb = os.path.join(os.path.dirname(os.path.abspath(raiz)), 'programas', 'utilidades_ofat', 'lineas_base.json')
    if not os.path.exists(flb):
        return
    lb = json.load(open(flb, encoding='utf-8'))
    vig = [(k, v) for k, v in lb.get('lineas', {}).items() if v.get('vigente')]
    valores, desc, orden, fuentes = {}, {}, [], []
    for k, v in vig:
        d = (corridas or {}).get(k) or pz_corrida_de_linea(raiz, v['extra'])
        fuentes.append(f"{k} ({v.get('rama', '')}): {(os.path.basename(os.path.dirname(d)) + '/' + os.path.basename(d)) if d else 'sin corrida con este extra'}")
        if not d:
            continue
        fp = glob.glob(os.path.join(d, 'parametros_simulacion_*.csv'))[0]
        for i, ln in enumerate(open(fp, encoding='utf-8-sig', errors='ignore')):
            c = ln.rstrip('\n').split(',', 3)
            if i == 0 or len(c) < 3:
                continue
            nom = c[1]
            if nom not in desc:
                desc[nom] = c[3] if len(c) > 3 else ''; orden.append(nom)
            valores.setdefault(nom, {})[k] = c[2]
        # lo que el simulador no escribe en parametros_simulacion (p. ej. MUERTE_SOLO_ENERGIA) se toma de
        # parametros_escenario del resultado.json de la misma corrida
        try:
            pe = json.load(open(os.path.join(d, 'resultado.json'), encoding='utf-8')).get('parametros_escenario', {})
        except Exception:
            pe = {}
        for nom, val in list(pe.items()) + [(x, y) for x, y in v['extra'].items() if x not in pe]:
            if nom not in desc:
                desc[nom] = '(no está en parametros_simulacion; tomado de resultado.json o del extra de la línea)'; orden.append(nom)
            valores.setdefault(nom, {}).setdefault(k, str(val))
    # hueco que queda (corrida detenida a mano sin parametros_escenario): valor por omisión de DEFAULT_PARAMS
    fs = os.path.join(os.path.dirname(os.path.abspath(raiz)), 'programas', '20261015_MaslowSimulacion_optimizado.py')
    txt = open(fs, encoding='utf-8').read() if os.path.exists(fs) else ''
    for nom in orden:
        for k, _ in vig:
            if k not in valores.get(nom, {}):
                mm = re.search(r'^\s*"' + re.escape(nom) + r'"\s*:\s*([^,\n]+)', txt, re.M)
                if mm:
                    valores.setdefault(nom, {})[k] = mm.group(1).strip() + ' (por omisión)'
    for nom, val in (ajustes or {}).items():
        for k, _ in vig: valores.setdefault(nom, {})[k] = str(val)
        desc[nom] = desc.get(nom, '') + ' [valor de la línea base; la corrida de referencia usó otro]'
        if nom not in orden: orden.append(nom)
    ws = wb.create_sheet('Configuración')
    ws.append(['Configuración de las líneas base vigentes, tal como la registró el simulador en cada corrida de referencia'])
    ws['A1'].font = Font(bold=True)
    for f in fuentes:
        ws.append(['Corrida de referencia: ' + f])
    ws.append([])
    enc = ['Parámetro', 'Descripción'] + [f"{k} ({v.get('rama', '')})" for k, v in vig] + \
          ['Fijado en la línea base de', 'Difiere entre líneas']
    ws.append(enc); fila_enc = ws.max_row
    for c in ws[fila_enc]: c.fill = gris; c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical='top')
    amarillo = PatternFill('solid', fgColor='FAEEDA')
    for nom in orden:
        vals = [valores[nom].get(k, '') for k, _ in vig]
        en_extra = ', '.join(k for k, v in vig if nom in v['extra'])
        difiere = 'sí' if len(set(vals)) > 1 else ''
        ws.append([nom, desc[nom]] + vals + [en_extra, difiere])
        if difiere:
            for c in ws[ws.max_row]: c.fill = amarillo
    n = ws.max_row
    if n > fila_enc:
        t = Table(displayName='Configuracion', ref=f'A{fila_enc}:{chr(64 + len(enc))}{n}')
        t.tableStyleInfo = TableStyleInfo(name='TableStyleLight1', showRowStripes=False); ws.add_table(t)
    ws.freeze_panes = f'C{fila_enc + 1}'
    for col, w in zip('ABCDEFG', [34, 70, 16, 16, 16, 18, 12]): ws.column_dimensions[col].width = w
    for r in ws.iter_rows(min_row=fila_enc + 1):
        for c in r: c.alignment = Alignment(wrap_text=True, vertical='top')


def _pz_tabla_en_hoja(ws, nombre, fila0, ncols, anchos, gris):
    from openpyxl.styles import Font, Alignment
    from openpyxl.worksheet.table import Table, TableStyleInfo
    for c in ws[fila0]: c.fill = gris; c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical='top')
    if ws.max_row > fila0:
        t = Table(displayName=nombre, ref=f'A{fila0}:{chr(64 + ncols)}{ws.max_row}')
        t.tableStyleInfo = TableStyleInfo(name='TableStyleLight1', showRowStripes=False); ws.add_table(t)
    for col, w in zip('ABCDEFGH', anchos): ws.column_dimensions[col].width = w
    for r in ws.iter_rows(min_row=fila0 + 1):
        for c in r: c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.freeze_panes = f'C{fila0 + 1}'


def pz_hoja_reglas(raiz, wb, gris):
    """20261216: hoja Reglas (hasta el 31 dic 2026 se llamaba Otras opciones), leída de docs/reglas.md (una fila por regla, con su grupo, qué hace, si
    está encendida en cada línea base y por qué). Un resumen arriba cuenta cuántas están encendidas por rama."""
    import re
    from openpyxl.styles import Font, PatternFill
    fmd = os.path.join(os.path.dirname(os.path.abspath(raiz)), 'docs', 'reglas.md')
    if not os.path.exists(fmd):
        return
    filas, grupo = [], ''
    for ln in open(fmd, encoding='utf-8'):
        if ln.startswith('## '):
            grupo = ln.strip('# \n'); continue
        if ln.startswith('|') and not ln.startswith('|---') and not ln.startswith(('| Opción', '| Regla |')):
            c = [re.sub(r'\*\*(.+?)\*\*', r'\1', x.strip()) for x in ln.strip().strip('|').split('|')]
            if len(c) >= 6: filas.append([grupo] + c[:6])
    ws = wb.create_sheet('Reglas')
    ws.append(['Reglas: qué hacen y en qué rama están encendidas (fuente: docs/reglas.md)'])
    ws['A1'].font = Font(bold=True, size=13)
    ramas = ['Monoanclada 166', 'Bianclada 170', 'Sin motor de muerte 159']
    ws.append(['Reglas encendidas que actúan'] + [''] * 2 + [sum(1 for f in filas if 'no reglas' not in f[0] and 'registro' not in f[0].lower() and f[3 + i].startswith('sí') and 'sin efecto' not in f[3 + i]) for i in range(3)])
    ws.append(['Reglas encendidas sin efecto'] + [''] * 2 + [sum(1 for f in filas if 'sin efecto' in f[3 + i]) for i in range(3)])
    azul = PatternFill('solid', fgColor='E6F1FB')
    for r in (2, 3):
        for c in ws[r]: c.fill = azul
        ws.cell(r, 1).font = Font(bold=True)
    for i in range(3):
        ws.cell(2, 4 + i).font = Font(bold=True, size=14)
    ws.append([])
    ws.append(['Grupo', 'Regla', 'Qué hace'] + ramas + ['Por qué'])
    verde = PatternFill('solid', fgColor='EAF3DE'); ambar = PatternFill('solid', fgColor='FAEEDA')
    for f in filas:
        ws.append(f)
        for i in range(3):
            c = ws.cell(ws.max_row, 4 + i)
            if 'sin efecto' in c.value: c.fill = ambar
            elif c.value.startswith('sí'): c.fill = verde
    _pz_tabla_en_hoja(ws, 'Reglas', 5, 7, [16, 34, 40, 14, 14, 14, 50], gris)


def pz_seccion(fmd, titulo):
    """20261231: renglones de una sección de primer nivel de la bitácora, hasta el siguiente título o la línea de guiones bajos."""
    out, dentro = [], False
    for ln in open(fmd, encoding='utf-8'):
        if ln.startswith('# ') or ln.startswith('_____'):
            dentro = ln.strip() == titulo; continue
        if dentro: out.append(ln.rstrip('\n'))
    return out


def pz_hoja_lineas_base(raiz, wb, gris):
    """20261231: hoja Líneas base, leída de la sección "# LÍNEAS BASE VIGENTES" de docs/bitacora_proyecto.md (tema y detalle)."""
    import re
    from openpyxl.styles import Font
    fmd = os.path.join(os.path.dirname(os.path.abspath(raiz)), 'docs', 'bitacora_proyecto.md')
    plano = lambda t: re.sub(r'`(.+?)`', r'\1', re.sub(r'\*\*(.+?)\*\*', r'\1', t)).strip()
    sec = pz_seccion(fmd, '# LÍNEAS BASE VIGENTES')
    ws = wb.create_sheet('Líneas base')
    ws.append(['Líneas base vigentes (fuente: docs/bitacora_proyecto.md)']); ws['A1'].font = Font(bold=True, size=13)
    ws.append([next((plano(x) for x in sec if x.startswith('Última')), '')]); ws.append([])
    ws.append(['Aplica a', 'Tema', 'Qué dice'])
    grupo = 'Una rama'
    for ln in sec:
        if ln.startswith('**Lo que comparten'): grupo = 'Las tres'
        m = re.match(r'^[-*]\s+\*\*(.+?):?\*\*:?\s*(.*)$', ln)
        if m: ws.append([grupo, plano(m.group(1)).rstrip(':'), plano(m.group(2))])
    _pz_tabla_en_hoja(ws, 'LineasBase', 4, 3, [12, 34, 120], gris)


def pz_hoja_pendientes(raiz, wb, gris):
    """20261216: hoja Pendientes: una fila por punto (grupo, clave, tema, estado, detalle).
    Arriba, cuántos puntos hay abiertos, hechos con pendientes y hechos.
    20261217: los pendientes viven en docs/bitacora_proyecto.md, sección "## Pendientes" (grupos con ###).
    Si existe el docs/pendientes.md anterior y no la sección, se lee ese (grupos con ##)."""
    import re
    from openpyxl.styles import Font, PatternFill
    fmd = os.path.join(os.path.dirname(os.path.abspath(raiz)), 'docs', 'bitacora_proyecto.md')
    # 20261231: sección "# PENDIENTES" de la bitácora: grupos en negritas y una viñeta o número por punto
    items, grupo, letra = [], '', ''
    plano = lambda t: re.sub(r'`(.+?)`', r'\1', re.sub(r'\*\*(.+?)\*\*', r'\1', t)).strip()
    for ln in pz_seccion(fmd, '# PENDIENTES'):
        m = re.match(r'^\*\*([^*]+)\*\*\s*$', ln.strip())
        if m:
            grupo = m.group(1); letra = chr(ord(letra) + 1) if letra else 'A'; n = 0; continue
        m = re.match(r'^(?:[-*]|\d+\.)\s+(.*)$', ln)
        if m and grupo:
            n += 1; t = m.group(1); q = re.match(r'^\*\*(.+?):?\*\*:?\s*(.*)$', t)
            tema, det = (q.group(1).rstrip(':'), q.group(2)) if q and q.group(2) else (plano(t).split('. ')[0], '')
            if not det and '. ' in plano(t): det = plano(t).split('. ', 1)[1]
            items.append([grupo, f'{letra}{n}', plano(tema), 'en curso' if 'en curso' in t.lower() else 'abierto', plano(det)])
        elif ln.strip() and items and ln.startswith(' '):
            items[-1][4] = (items[-1][4] + '\n' + plano(ln)).strip()
    ws = wb.create_sheet('Pendientes')
    ws.append(['Pendientes (fuente: ' + os.path.relpath(fmd, os.path.dirname(os.path.dirname(fmd))).replace(os.sep, '/') + ')']); ws['A1'].font = Font(bold=True, size=13)
    azul = PatternFill('solid', fgColor='E6F1FB')
    for est in ('en curso', 'abierto'):
        ws.append([est.capitalize(), sum(1 for it in items if it[3] == est)])
        for c in ws[ws.max_row]: c.fill = azul
        ws.cell(ws.max_row, 2).font = Font(bold=True, size=14)
    ws.append([])
    ws.append(['Grupo', 'Clave', 'Tema', 'Estado', 'Detalle'])
    fila0 = ws.max_row
    roja = PatternFill('solid', fgColor='FCEBEB'); ambar = PatternFill('solid', fgColor='FAEEDA'); verde = PatternFill('solid', fgColor='EAF3DE')
    for it in items:
        ws.append(it)
        ws.cell(ws.max_row, 4).fill = {'abierto': roja, 'en curso': ambar}.get(it[3], verde)
    _pz_tabla_en_hoja(ws, 'Pendientes', fila0, 5, [22, 7, 45, 14, 100], gris)


def pz_hoja(raiz, df, salida_xlsx=None):
    """20261212 (usuario: "Mejor una hoja de cálculo", desde el móvil): la pizarra como .xlsx para subirla a Claude Sheets
    o Google Sheets, donde cada tabla se filtra por rama, vara o cualquier columna. Hojas: Pilotos (referencia arriba,
    tabla declarada debajo), Bitácora y Líneas base. Mismos valores que la pizarra HTML."""
    import re
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.worksheet.table import Table, TableStyleInfo
    def plano(s):
        s = re.sub(r'\*\*(.+?)\*\*', r'\1', str(s)); return re.sub(r'`(.+?)`', r'\1', s)
    wb = Workbook(); ws = wb.active; ws.title = 'Pilotos'
    mets = [nom for _, nom, _, _, _ in PZ_METRICAS]
    cols = ['Piloto', 'Rama', 'Distancia (menor = mejor)', 'Distancia de calibración (7 cifras)'] + mets + ['Vara', 'Forma', 'Reglas y cambios',
                                                                      'Población final (inicio 100)', 'Semillas extintas']
    ws.append(['Referencia', '', 0, 0] + [ref for _, _, ref, _, _ in PZ_METRICAS])
    ws.append(['Fuente', '', '', ''] + [src for _, _, _, _, src in PZ_METRICAS])
    ws.append([])
    ws.append(cols)
    gris = PatternFill('solid', fgColor='F3F3F3'); azul = PatternFill('solid', fgColor='E6F1FB')
    for c in ws[1] + ws[2]: c.fill = azul
    for c in ws[4]: c.fill = gris; c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical='top')
    d = df.sort_values('distancia', na_position='last') if len(df) else df
    for _, f in d.iterrows():
        _dc = f.get('distancia_calibracion', float('nan'))
        ws.append([int(f['piloto']), f['rama'], None if pd.isna(f['distancia']) else round(float(f['distancia']), 3),
                   None if pd.isna(_dc) else round(float(_dc), 3)]
                  + [None if pd.isna(f[m]) else round(float(f[m]), 3) for m in mets]
                  + [f['vara'], f['forma'], f['otros'],
                     None if pd.isna(f['pobl_final']) else int(round(f['pobl_final'])), f['extintas']])
    n = ws.max_row
    if n > 4:
        t = Table(displayName='Pilotos', ref=f'A4:{chr(64 + len(cols))}{n}')
        t.tableStyleInfo = TableStyleInfo(name='TableStyleLight1', showRowStripes=False); ws.add_table(t)
    for r in ws.iter_rows(min_row=5, min_col=3, max_col=4 + len(mets)):
        for c in r: c.number_format = '0.00'
    ws.freeze_panes = 'C5'
    for col, w in zip('ABCDEFGHIJKLM', [8, 18, 12, 12, 12, 12, 12, 12, 10, 9, 40, 12, 10]): ws.column_dimensions[col].width = w
    # Bitácora
    wb2 = wb.create_sheet('Bitácora'); wb2.append(['Fecha', 'Solicitud o pregunta', 'Estado', 'Respuesta o resultado'])
    fmd = os.path.join(os.path.dirname(os.path.abspath(raiz)), 'docs', 'bitacora_solicitudes.md')
    if os.path.exists(fmd):
        for ln in open(fmd, encoding='utf-8'):
            if ln.startswith('|') and not ln.startswith('|---') and not ln.lower().startswith('| fecha'):
                c = [x.strip() for x in ln.strip().strip('|').split('|')]
                if len(c) >= 4: wb2.append([plano(x) for x in c[:4]])
    for c in wb2[1]: c.fill = gris; c.font = Font(bold=True)
    if wb2.max_row > 1:
        t = Table(displayName='Bitacora', ref=f'A1:D{wb2.max_row}')
        t.tableStyleInfo = TableStyleInfo(name='TableStyleLight1', showRowStripes=False); wb2.add_table(t)
    for col, w in zip('ABCD', [8, 40, 12, 90]): wb2.column_dimensions[col].width = w
    for r in wb2.iter_rows(min_row=2):
        for c in r: c.alignment = Alignment(wrap_text=True, vertical='top')
    pz_hoja_lineas_base(raiz, wb, gris)
    # Configuración (20261215, usuario: "la información de configuración para que yo la estudie")
    pz_hoja_configuracion(raiz, wb, gris)
    # 20261216 (usuario: "integra 'Otras opciones' y 'pendientes' en la Pizarra... al estilo de un dashboard")
    pz_hoja_reglas(raiz, wb, gris)
    pz_hoja_pendientes(raiz, wb, gris)
    salida_xlsx = salida_xlsx or os.path.join(raiz, '_pizarra', 'pizarra_pilotos.xlsx')
    wb.save(salida_xlsx)
    return salida_xlsx


AM_CAUSAS = {'examigo_cupo': 'desplazada por cupo', 'examigo_olvido': 'abajo del corte del 10 %',
             'examigo_valor_negativo': 'valor negativo', 'examigo_muerte': 'muerte'}
AM_TRAMOS = [(0, 7, '0-7 días (parpadeo)'), (7, 30, '8-30 días'), (30, 365, '1-12 meses'),
             (365, 5 * 365, '1-5 años'), (5 * 365, 10 ** 9, 'más de 5 años')]


def am_duraciones_corrida(d):
    """20261214 (usuario, punto 6): duración de cada amistad de una corrida, a partir de relaciones_*.csv (se reutiliza
    el registro que ya existía, sin duplicarlo). Inicio = fila 'amigo' o 'amigo_primero' (progenitor-hijo, solo con
    AMISTAD_CIERRE_POR_MUERTE); fin = la siguiente fila 'examigo_*' del mismo par. Sin fin = sigue al terminar la corrida
    (censurada, duración hasta el último día). Fin sin inicio registrado = amistad progenitor-hijo de una corrida sin
    el registro de inicio: se cuenta aparte y no entra a las duraciones."""
    fr = glob.glob(os.path.join(d, 'relaciones_*.csv'))
    if not fr:
        return None, 0
    try:
        dias = int(json.load(open(os.path.join(d, 'resultado.json'), encoding='utf-8')).get('ticks_totales'))
    except Exception:
        dias = None
    r = pd.read_csv(fr[0], encoding='utf-8-sig')
    # 20261215 (AMISTAD_UNILATERAL): con amistad de un solo lado, A->B y B->A son dos amistades distintas
    dirigida = False
    fp = glob.glob(os.path.join(d, 'parametros_simulacion_*.csv'))
    if fp:
        try:  # lectura por renglón: las descripciones pueden traer comas
            for _ln in open(fp[0], encoding='utf-8-sig', errors='ignore'):
                _c = _ln.split(',')
                if len(_c) > 2 and _c[1] == 'AMISTAD_UNILATERAL':
                    dirigida = _c[2].strip() == 'True'
                    break
        except Exception:
            pass
    r = r[r['tipo'].astype(str).str.startswith(('amigo', 'examigo'))].sort_values('tick', kind='stable')
    dias = dias or int(r['tick'].max())
    abiertas, filas, sin_inicio = {}, [], 0
    for a, b, t, tk in zip(r['source'], r['target'], r['tipo'], r['tick']):
        par = (a, b) if dirigida else (min(a, b), max(a, b))
        if t in ('amigo', 'amigo_primero'):
            if par not in abiertas:
                abiertas[par] = (int(tk), t)
        else:
            ini = abiertas.pop(par, None)
            if ini is None:
                sin_inicio += 1
                continue
            filas.append((par[0], par[1], ini[0], int(tk), AM_CAUSAS.get(t, t), int(tk) - ini[0], False, ini[1]))
    for par, ini in abiertas.items():
        filas.append((par[0], par[1], ini[0], dias, 'sigue al final', dias - ini[0], True, ini[1]))
    out = pd.DataFrame(filas, columns=['a', 'b', 'inicio', 'fin', 'causa', 'duracion_dias', 'censurada',
                                       'tipo_inicio'])
    # 20261215 (usuario): edad de cada uno al formar y al romper la amistad. No se registra en relaciones_*.csv,
    # se reconstruye del día de nacimiento de cada agente (am_nacimientos_corrida).
    nac = am_nacimientos_corrida(d)
    for lado in ('a', 'b'):
        nb = out[lado].map(nac)
        out['edad_' + lado + '_inicio'] = ((out['inicio'] - nb) / 365.0).round(2)
        out['edad_' + lado + '_fin'] = ((out['fin'] - nb) / 365.0).round(2)
    return out, sin_inicio


def am_nacimientos_corrida(d):
    """20261215: día de nacimiento (tick, negativo para los fundadores) de cada agente de una corrida, para saber su
    edad en cualquier día. Fuentes, en orden de preferencia: muertes_*.csv (Tick - Edad_Dias), censo_final_*.csv
    (Tick_final - Edad_Dias), nacimientos_*.csv (Tick del hijo) y, para fundadores vivos de corridas detenidas a mano
    (sin censo final), la última foto de agentes_foto_*.csv (aproximada al día por redondeo de la edad en años).
    Comprobado en 209 semilla 1011201: las dos primeras fuentes cubren al 100 % de los agentes de relaciones y
    difieren en 1 día del Tick de nacimientos (el día de nacer cuenta como edad 1)."""
    nac = {}
    def _leer(patron):
        f = glob.glob(os.path.join(d, patron))
        return pd.read_csv(f[0], encoding='utf-8-sig') if f else None
    fo = _leer('agentes_foto_*.csv')
    if fo is not None and len(fo):
        u = fo.sort_values('Tick').drop_duplicates('Agente_ID', keep='last')
        nac.update(dict(zip(u['Agente_ID'], (u['Tick'] - u['Edad_Anos'] * 365.0).round())))
    n = _leer('nacimientos_*.csv')
    if n is not None and len(n):
        nac.update(dict(zip(n['Hijo'], n['Tick'] - 1)))
    for patron, col in (('censo_final_*.csv', 'Tick_final'), ('muertes_*.csv', 'Tick')):
        m = _leer(patron)
        if m is not None and len(m):
            nac.update(dict(zip(m['Agente_ID'], m[col] - m['Edad_Dias'])))
    return nac


def be_corrida(d):
    """Bucles de Estima de una corrida (ver be_bucles). Devuelve (resumen, lista de episodios); (None, []) si no aplica."""
    a = glob.glob(os.path.join(glob.escape(d), 'cruces_umbral_S*.csv'))
    if not a:
        return None, []
    x = pd.read_csv(a[0], encoding='utf-8-sig', low_memory=False)
    e = x[x['Necesidad'] == 'Esteem'].sort_values(['Agente_ID', 'Tick'], kind='stable').reset_index(drop=True)
    if e.empty or 'Resto_premio_Estima' not in x.columns:
        return None, []
    e['bucle'] = (e['Resto_premio_Estima'] > 0) & e['Agente_ID'].eq(e['Agente_ID'].shift())
    e['necesario'] = e['bucle'] & (e['Estima'] - e['Resto_premio_Estima'] < e['Umbral_Estima'])
    e['ep'] = (~e['bucle']).cumsum()
    m = _pc_csv(d, 'muertes', ['Agente_ID', 'Tick', 'Causa']).drop_duplicates('Agente_ID').set_index('Agente_ID')
    eps = []
    for _, g in e.groupby('ep'):
        if len(g) < 2:
            continue
        p, u = g.iloc[0], g.iloc[-1]
        dias = int(u['Tick'] - p['Tick'])
        ag = p['Agente_ID']
        eps.append({'Agente_ID': ag, 'dia_inicio': int(p['Tick']), 'edad_inicio_anios': p['Edad_Anos'],
                    'cruces_seguidos': len(g), 'cruces_que_necesitaron_el_premio': int(g['necesario'].sum()),
                    'duracion_dias': dias, 'dias_autorrealizada': int(u['Dias_autorrealizada'] - p['Dias_autorrealizada']),
                    'premio_recibido_unidades': round(g['Bono_Estima'].sum(), 3),
                    'umbral_estima_inicio': p['Umbral_Estima'],
                    'causa_de_muerte': m.at[ag, 'Causa'] if ag in m.index else 'viva al final',
                    'dias_del_fin_del_bucle_a_la_muerte': int(m.at[ag, 'Tick'] - u['Tick']) if ag in m.index else np.nan})
    con = {q['Agente_ID'] for q in eps}
    nec = {q['Agente_ID'] for q in eps if q['cruces_que_necesitaron_el_premio'] > 0}
    # % de días autorrealizada entre el primer y el último cruce registrado (de cualquier umbral) de cada persona
    g = x.sort_values('Tick', kind='stable').groupby('Agente_ID')
    v = pd.DataFrame({'dias': g['Tick'].last() - g['Tick'].first(),
                      'ar': g['Dias_autorrealizada'].last() - g['Dias_autorrealizada'].first()})
    v = v[v['dias'] > 0]
    ep_d, ep_a = {}, {}
    for q in eps:
        ep_d[q['Agente_ID']] = ep_d.get(q['Agente_ID'], 0) + q['duracion_dias']
        ep_a[q['Agente_ID']] = ep_a.get(q['Agente_ID'], 0) + q['dias_autorrealizada']
    c = v.index.isin(con)
    cruzo = v.index.isin(set(e['Agente_ID']))
    pct = lambda n, k: round(100.0 * n / k, 1) if k else np.nan
    personas = _pc_csv(d, 'nacimientos', ['Tick']).shape[0] + 100
    j = os.path.join(d, 'resultado.json')
    if os.path.exists(j):
        personas = int(json.load(open(j, encoding='utf-8')).get('nacimientos_totales', personas - 100)) + 100
    f = {'personas_que_vivieron': personas, 'cruzaron_su_umbral_de_Estima': e['Agente_ID'].nunique(),
         'cruces_de_Estima': len(e), 'cruces_en_bucle': int(e['bucle'].sum()), 'pct_cruces_en_bucle': pct(e['bucle'].sum(), len(e)),
         'cruces_que_necesitaron_el_premio': int(e['necesario'].sum()),
         'pct_cruces_que_necesitaron_el_premio': pct(e['necesario'].sum(), len(e)),
         'personas_con_bucle': len(con), 'pct_de_las_personas_que_vivieron': pct(len(con), personas),
         'personas_con_bucle_que_necesito_el_premio': len(nec),
         'pct_de_las_personas_que_vivieron_necesito_el_premio': pct(len(nec), personas), 'episodios': len(eps),
         'max_episodios_por_persona': max((sum(1 for q in eps if q['Agente_ID'] == k) for k in con), default=0),
         'cruces_seguidos_mediana': float(np.median([q['cruces_seguidos'] for q in eps])) if eps else np.nan,
         'cruces_seguidos_max': max((q['cruces_seguidos'] for q in eps), default=0),
         'duracion_mediana_dias': float(np.median([q['duracion_dias'] for q in eps])) if eps else np.nan,
         'duracion_max_dias': max((q['duracion_dias'] for q in eps), default=0),
         'pct_dias_autorrealizada_dentro_del_bucle': pct(sum(ep_a.values()), sum(ep_d.values())),
         'pct_dias_autorrealizada_mismas_personas_fuera_del_bucle': pct(v.loc[c, 'ar'].sum() - sum(ep_a.values()),
                                                                       v.loc[c, 'dias'].sum() - sum(ep_d.values())),
         'pct_dias_autorrealizada_cruzaron_sin_bucle': pct(v.loc[cruzo & ~c, 'ar'].sum(), v.loc[cruzo & ~c, 'dias'].sum()),
         'personas_con_bucle_autorrealizadas_en_el_bucle': len({k for k, n in ep_a.items() if n > 0})}
    return f, eps


def be_bucles(carpetas, salida):
    """20261228 (Edgar: "Medición de bucles de estima, debe estar presentado como resultado en las salidas"). Un bucle es
    cruzar hacia arriba el umbral de Estima mientras queda algo del premio recibido por el cruce anterior de ese mismo umbral
    (el consumo diario de Estima se descuenta primero del premio). Un cruce "necesitó el premio" si, sin lo que quedaba de él,
    la persona no habría llegado a su umbral ese día: es la prueba contable de que el premio provocó el cruce, con lo demás
    igual (no corrige lo que la persona habría hecho distinto). Un episodio son cruces seguidos en bucle de la misma persona.
      1. bucles_estima_por_corrida.csv: una fila por corrida.   2. bucles_estima_episodios.csv: una fila por episodio.
    Necesita corridas con PREMIO_CRUCE_PIRAMIDE hechas desde el 28 dic 2026 (columnas Estima, Umbral_Estima, Resto_premio_Estima)."""
    os.makedirs(salida, exist_ok=True)
    R, E = [], []
    for nombre, carpeta in carpetas.items():
        for d in sorted(glob.glob(os.path.join(carpeta, '*'))):
            if not os.path.exists(os.path.join(d, 'resultado.json')):
                continue
            f, eps = be_corrida(d)
            if f is None:
                print('sin registro de bucles:', d); continue
            k = {'piloto': nombre, 'corrida': os.path.basename(d)}
            R.append({**k, **f}); E += [{**k, **q} for q in eps]
    if not R:
        print('Ninguna corrida tiene el registro de bucles de Estima.'); return
    R = pd.DataFrame(R)
    R.to_csv(os.path.join(salida, 'bucles_estima_por_corrida.csv'), index=False, encoding='utf-8-sig')
    pd.DataFrame(E).to_csv(os.path.join(salida, 'bucles_estima_episodios.csv'), index=False, encoding='utf-8-sig')
    print(R.drop(columns='corrida').set_index('piloto').T.to_string())
    print('Salidas en', salida)


def am_kaplan_meier(dur, cens):
    """Curva de supervivencia de Kaplan-Meier: fracción de amistades que siguen después de t días, contando las que
    seguían al terminar la corrida (censuradas) sin tratarlas como terminadas."""
    o = np.argsort(dur, kind='stable')
    dur, cens = np.asarray(dur)[o], np.asarray(cens)[o]
    n, s, ts, ss = len(dur), 1.0, [0], [1.0]
    i = 0
    while i < len(dur):
        t = dur[i]
        j = i
        while j < len(dur) and dur[j] == t:
            j += 1
        muertes = int((~cens[i:j]).sum())
        if muertes and n > 0:
            s *= 1 - muertes / n
            ts.append(t); ss.append(s)
        n -= (j - i)
        i = j
    return np.array(ts), np.array(ss)


def am_amistades(carpetas, salida):
    """20261214 (usuario, puntos 2, 6 y 8 y la distribución de duraciones). Para cada piloto:
      1. amistades_duraciones.csv: una fila por amistad (inicio, fin, causa, duración, censurada).
      2. amistades_distribucion.csv: cuántas amistades caen en cada tramo de duración (0-7 días = parpadeo, el análogo
         a un encuentro de una noche), por causa de fin, en promedio por semilla.
      3. amistades_olvido_emergente.csv: el olvido como resultado. Tasa anual de pérdida = amistades terminadas por
         cupo, corte del 10 % o valor negativo ÷ años-amistad vividos (sin contar muertes), con y sin los parpadeos.
         Vida media = ln 2 ÷ tasa. Se compara con Roberts y Dunbar (2015) a mano.
      4. cupo_inicio_vs_final.csv: del registro semanal del cupo (REGISTRO_CUPO_SEMANAL), los primeros 5 años después
         de la gracia contra los últimos 5: cupo medio y máximo de los deciles, amigos por persona, fracción que llegó a
         su cupo, pérdidas por cupo por semana y personas con valor positivo en la memoria.
      5. amistades_supervivencia.png (Kaplan-Meier, eje de días en escala logarítmica), amistades_duracion_por_causa.png
         y cupo_evolucion.png.
      6. amistades_edades.csv (15 dic): edad de quien elige y del elegido al formar y al romper (por causa), con
         mediana, cuartiles, diferencia de edad y fracción con algún menor de 15 años."""
    os.makedirs(salida, exist_ok=True)
    todas, cupos, resumen_sin = [], [], []
    for nombre, carpeta in carpetas.items():
        for d in sorted(glob.glob(os.path.join(carpeta, '*'))):
            if not os.path.exists(os.path.join(d, 'resultado.json')):
                continue
            df, sin = am_duraciones_corrida(d)
            if df is None:
                continue
            df.insert(0, 'corrida', os.path.basename(d)); df.insert(0, 'piloto', nombre)
            todas.append(df)
            resumen_sin.append({'piloto': nombre, 'corrida': os.path.basename(d), 'fines_sin_inicio': sin})
            fc = glob.glob(os.path.join(d, 'cupo_semanal_*.csv'))
            if fc:
                c = pd.read_csv(fc[0], encoding='utf-8-sig')
                c.insert(0, 'corrida', os.path.basename(d)); c.insert(0, 'piloto', nombre)
                cupos.append(c)
    if not todas:
        print('Sin relaciones_*.csv en las carpetas dadas.'); return
    am = pd.concat(todas, ignore_index=True)
    am.to_csv(os.path.join(salida, 'amistades_duraciones.csv'), index=False, encoding='utf-8-sig')
    pd.DataFrame(resumen_sin).to_csv(os.path.join(salida, 'amistades_fines_sin_inicio.csv'), index=False,
                                     encoding='utf-8-sig')
    nsem = am.groupby('piloto')['corrida'].nunique()

    # 2. distribución por tramo de duración y causa (promedio por semilla)
    filas = []
    for (pil, causa), g in am.groupby(['piloto', 'causa']):
        f = {'piloto': pil, 'causa': causa, 'total_por_semilla': round(len(g) / nsem[pil], 1)}
        for lo, hi, et in AM_TRAMOS:
            f[et] = round(((g['duracion_dias'] > lo if lo else g['duracion_dias'] >= 0) & (g['duracion_dias'] <= hi)).sum()
                          / nsem[pil], 1)
        f['mediana_dias'] = float(g['duracion_dias'].median())
        filas.append(f)
    pd.DataFrame(filas).to_csv(os.path.join(salida, 'amistades_distribucion.csv'), index=False, encoding='utf-8-sig')

    # 3. olvido emergente
    filas = []
    for pil, g in am.groupby('piloto'):
        anios = g['duracion_dias'].sum() / 365.0
        no_muerte = g[(~g['censurada']) & (g['causa'] != 'muerte')]
        for etiqueta, sel in (('todas', no_muerte), ('sin parpadeos (más de 7 días)', no_muerte[no_muerte['duracion_dias'] > 7])):
            base = anios if etiqueta == 'todas' else g.loc[g['duracion_dias'] > 7, 'duracion_dias'].sum() / 365.0
            tasa = len(sel) / base if base > 0 else float('nan')
            filas.append({'piloto': pil, 'amistades': etiqueta, 'perdidas_por_semilla': round(len(sel) / nsem[pil], 1),
                          'anios_amistad_por_semilla': round(base / nsem[pil], 1),
                          'tasa_anual_perdida': round(tasa, 3),
                          'vida_media_anios': round(math.log(2) / tasa, 2) if tasa and tasa > 0 else float('nan'),
                          'por_cupo': round((sel['causa'] == 'desplazada por cupo').sum() / nsem[pil], 1),
                          'por_corte_10': round((sel['causa'] == 'abajo del corte del 10 %').sum() / nsem[pil], 1),
                          'por_valor_negativo': round((sel['causa'] == 'valor negativo').sum() / nsem[pil], 1)})
    pd.DataFrame(filas).to_csv(os.path.join(salida, 'amistades_olvido_emergente.csv'), index=False, encoding='utf-8-sig')

    # 3b. 20261215 (AMISTAD_UNILATERAL): reciprocidad al final. Entre las amistades que siguen al terminar la corrida,
    # qué fracción es correspondida (B también tiene a A). Con amistad de dos lados es 1 por construcción.
    # Referencia: Almaatouq et al. (2016, PLoS ONE): cerca de la mitad de las amistades declaradas son recíprocas.
    filas = []
    for pil, g in am.groupby('piloto'):
        recs, n = [], 0
        for cor, gc in g[g['censurada']].groupby('corrida'):
            ab = set(zip(gc['a'], gc['b']))
            n += len(ab)
            if ab:
                recs.append(sum((b, a) in ab or a == b for a, b in ab) / len(ab))
        dirig = any(((gc['a'] > gc['b']).any()) for _, gc in g.groupby('corrida'))
        filas.append({'piloto': pil, 'amistad': 'un solo lado' if dirig else 'de los dos lados',
                      'amistades_al_final_por_semilla': round(n / nsem[pil], 1),
                      'fraccion_correspondida': round(float(np.mean(recs)), 3) if (recs and dirig) else 1.0,
                      'ref_almaatouq_2016': 0.5})
    pd.DataFrame(filas).to_csv(os.path.join(salida, 'amistades_reciprocidad.csv'), index=False, encoding='utf-8-sig')

    # 3c. 20261215 (usuario): edad al formar y al romper. 'a' es quien eligió (con amistad de un solo lado) o el de menor
    # número de agente (de dos lados). Se excluye el primer amigo progenitor-hijo porque su edad está fijada al nacer.
    filas = []
    amx = am[am['tipo_inicio'] == 'amigo']
    for pil, g in amx.groupby('piloto'):
        ea, eb = g['edad_a_inicio'], g['edad_b_inicio']
        f = {'piloto': pil, 'momento': 'al formar', 'causa': 'todas', 'amistades_por_semilla': round(len(g) / nsem[pil], 1),
             'sin_edad': int(ea.isna().sum() + eb.isna().sum())}
        for et, x in (('edad_quien_elige', ea), ('edad_elegido', eb), ('diferencia_edad_abs', (ea - eb).abs())):
            f[et + '_mediana'] = round(float(x.median()), 1)
            f[et + '_p25'] = round(float(x.quantile(.25)), 1); f[et + '_p75'] = round(float(x.quantile(.75)), 1)
        f['frac_algun_menor_15'] = round(float(((ea < 15) | (eb < 15)).mean()), 3)
        filas.append(f)
        for causa, gc in g[~g['censurada']].groupby('causa'):
            fa, fb = gc['edad_a_fin'], gc['edad_b_fin']
            f = {'piloto': pil, 'momento': 'al romper', 'causa': causa,
                 'amistades_por_semilla': round(len(gc) / nsem[pil], 1), 'sin_edad': int(fa.isna().sum() + fb.isna().sum())}
            for et, x in (('edad_quien_elige', fa), ('edad_elegido', fb), ('diferencia_edad_abs', (fa - fb).abs())):
                f[et + '_mediana'] = round(float(x.median()), 1)
                f[et + '_p25'] = round(float(x.quantile(.25)), 1); f[et + '_p75'] = round(float(x.quantile(.75)), 1)
            f['frac_algun_menor_15'] = round(float(((fa < 15) | (fb < 15)).mean()), 3)
            filas.append(f)
    pd.DataFrame(filas).to_csv(os.path.join(salida, 'amistades_edades.csv'), index=False, encoding='utf-8-sig')

    # 5a. supervivencia (Kaplan-Meier) y 5b. duración por causa
    pilotos = list(carpetas.keys())
    colores = plt.rcParams['axes.prop_cycle'].by_key()['color']
    fig, ax = plt.subplots(figsize=(8, 5))
    for i, pil in enumerate(pilotos):
        g = am[am['piloto'] == pil]
        if g.empty:
            continue
        t, s = am_kaplan_meier(g['duracion_dias'].values, g['censurada'].values)
        ax.step(np.maximum(t, 1), s, where='post', lw=2, color=colores[i % len(colores)], label=pil)
    ax.set_xscale('log'); ax.set_xlabel('días de amistad (escala logarítmica)')
    ax.set_ylabel('fracción de amistades que siguen'); ax.axvline(7, color='0.6', lw=1, ls=':')
    ax.text(7, 0.02, ' 7 días', color='0.4', fontsize=8)
    ax.set_title('¿Cuánto duran las amistades? (Kaplan-Meier)'); ax.legend(fontsize=8, frameon=False)
    ax.grid(alpha=0.2); fig.tight_layout(); fig.savefig(os.path.join(salida, 'amistades_supervivencia.png'), dpi=130)
    plt.close(fig)
    causas = [c for c in ('desplazada por cupo', 'abajo del corte del 10 %', 'valor negativo', 'muerte')
              if (am['causa'] == c).any()]
    fig, axs = plt.subplots(len(pilotos), 1, figsize=(8, 2.4 * len(pilotos)), sharex=True, squeeze=False)
    bins = np.logspace(0, np.log10(max(2, am['duracion_dias'].max() + 1)), 40)
    for i, pil in enumerate(pilotos):
        a = axs[i][0]
        g = am[(am['piloto'] == pil) & (~am['censurada'])]
        datos = [np.maximum(g.loc[g['causa'] == c, 'duracion_dias'].values, 1) for c in causas]
        if any(len(x) for x in datos):
            a.hist(datos, bins=bins, stacked=True, label=causas, color=colores[:len(causas)],
                   weights=[np.full(len(x), 1.0 / nsem.get(pil, 1)) for x in datos])
        a.set_xscale('log'); a.set_ylabel('por semilla'); a.set_title(pil, fontsize=9, loc='left')
        a.grid(alpha=0.2)
    axs[0][0].legend(fontsize=8, frameon=False); axs[-1][0].set_xlabel('días que duró la amistad (escala logarítmica)')
    fig.tight_layout(); fig.savefig(os.path.join(salida, 'amistades_duracion_por_causa.png'), dpi=130); plt.close(fig)

    # 4. cupo semanal
    if cupos:
        cu = pd.concat(cupos, ignore_index=True)
        dc = [c for c in cu.columns if c.startswith('cupo_decil_')]
        cu[dc] = cu[dc].apply(pd.to_numeric, errors='coerce')
        cu['cupo_medio'] = cu[dc].mean(axis=1); cu['cupo_maximo'] = cu[dc].max(axis=1)
        cu['frac_llegaron'] = cu['llegaron_a_cupo'] / cu['vivos'].where(cu['vivos'] > 0)
        cu['anio'] = cu['tick'] / 365.0
        med = ['cupo_medio', 'cupo_maximo', 'amigos_promedio', 'frac_llegaron', 'perdidas_cupo_semana',
               'socios_valor_positivo_promedio']
        filas = []
        for pil, g in cu[cu['en_gracia'] == 0].groupby('piloto'):
            a0, a1 = g['anio'].min(), g['anio'].max()
            for et, sel in (('primeros 5 años', g[g['anio'] <= a0 + 5]), ('últimos 5 años', g[g['anio'] >= a1 - 5])):
                f = {'piloto': pil, 'periodo': et, 'desde_anio': round(sel['anio'].min(), 1),
                     'hasta_anio': round(sel['anio'].max(), 1)}
                f.update({m: round(sel[m].mean(), 3) for m in med})
                filas.append(f)
        pd.DataFrame(filas).to_csv(os.path.join(salida, 'cupo_inicio_vs_final.csv'), index=False, encoding='utf-8-sig')
        fig, axs = plt.subplots(2, 3, figsize=(13, 6.5), sharex=True)
        titulos = {'cupo_medio': 'cupo medio de los deciles', 'cupo_maximo': 'cupo del decil más alto',
                   'amigos_promedio': 'amigos por persona', 'frac_llegaron': 'fracción que llegó a su cupo',
                   'perdidas_cupo_semana': 'amistades perdidas por cupo (semana)',
                   'socios_valor_positivo_promedio': 'personas con valor positivo en la memoria'}
        for k, m in enumerate(med):
            a = axs[k // 3][k % 3]
            for i, pil in enumerate(pilotos):
                g = cu[cu['piloto'] == pil].groupby('tick')[m].mean()
                if g.empty:
                    continue
                y = g.rolling(13, min_periods=1).mean()  # promedio móvil de 13 semanas (un trimestre)
                a.plot(g.index / 365.0, y.values, lw=1.6, color=colores[i % len(colores)], label=pil)
            a.set_title(titulos[m], fontsize=9, loc='left'); a.grid(alpha=0.2)
        for a in axs[1]:
            a.set_xlabel('años de corrida')
        axs[0][0].legend(fontsize=7, frameon=False)
        fig.suptitle('¿Se afloja el cupo con el tiempo? (promedio de semillas, media móvil de 13 semanas)', fontsize=10)
        fig.tight_layout(); fig.savefig(os.path.join(salida, 'cupo_evolucion.png'), dpi=130); plt.close(fig)
    print(f'Amistades: {len(am)} filas de {am["corrida"].nunique()} corridas -> {salida}')


def rg_regalos(carpetas, salida):
    """20261217 (usuario, piloto de UMBRAL_SUMA_REGALOS): por piloto (todas sus semillas), con REGISTRO_UMBRALES_EDAD:
    (1) umbral mediano por franja de edad y necesidad, promedio de las semillas en el último año registrado
    (rg_umbrales_por_edad.csv); (2) cruces de umbral por agente vivo y año, promedio de todos los años y semillas
    (rg_cruces.csv); (3) saltos de umbral por dote y por herencia: mediana del regalo y del regalo entre el umbral de
    antes (rg_saltos.csv); (4) regalos acumulados por fuente y necesidad al final (rg_regalos_fuente.csv)."""
    import glob
    os.makedirs(salida, exist_ok=True)
    U, C, S, F = [], [], [], []
    for nom, carp in carpetas.items():
        for f in glob.glob(os.path.join(carp, '*', 'umbrales_por_edad_S*.csv')):
            d = pd.read_csv(f)
            sem = os.path.basename(os.path.dirname(f))
            ult = d[d['Tick'] == d['Tick'].max()]
            for _, r in ult.iterrows():
                U.append(dict(piloto=nom, semilla=sem, franja=r['Franja'], E=r['Umbral_E'], S=r['Umbral_S'],
                              Soc=r['Umbral_Soc'], Est=r['Umbral_Est'], anio=r['Tick'] / 365))
            a = d.drop_duplicates('Tick')
            C.append(dict(piloto=nom, semilla=sem,
                          cruces_por_agente_anio=float((a['Cruces_anio_poblacion'] / a['N_vivos'].clip(lower=1)).mean())))
        for f in glob.glob(os.path.join(carp, '*', 'saltos_umbral_S*.csv')):
            d = pd.read_csv(f)
            d['piloto'] = nom
            S.append(d)
        for f in glob.glob(os.path.join(carp, '*', 'regalos_fuente_S*.csv')):
            d = pd.read_csv(f)
            d = d[d['Tick'] == d['Tick'].max()]
            d['piloto'] = nom
            F.append(d)
    if U:
        u = pd.DataFrame(U).groupby(['piloto', 'franja'])[['E', 'S', 'Soc', 'Est', 'anio']].mean().reset_index()
        u.to_csv(os.path.join(salida, 'rg_umbrales_por_edad.csv'), index=False, encoding='utf-8-sig')
        print(u.round(2).to_string(index=False))
    if C:
        c = pd.DataFrame(C).groupby('piloto')['cruces_por_agente_anio'].agg(['mean', 'std', 'count']).reset_index()
        c.to_csv(os.path.join(salida, 'rg_cruces.csv'), index=False, encoding='utf-8-sig')
        print(c.round(3).to_string(index=False))
    if S:
        s_ = pd.concat(S)
        s_['relativo'] = s_['Regalo'] / s_['Umbral_antes'].clip(lower=1e-9)
        g = s_.groupby(['piloto', 'Fuente', 'Necesidad']).agg(eventos=('Regalo', 'size'), regalo_mediana=('Regalo', 'median'),
                                                               relativo_mediana=('relativo', 'median')).reset_index()
        g.to_csv(os.path.join(salida, 'rg_saltos.csv'), index=False, encoding='utf-8-sig')
        print(g.round(3).to_string(index=False))
    if F:
        f_ = pd.concat(F).groupby(['piloto', 'Fuente', 'Necesidad'])['Acumulado'].mean().reset_index()
        f_.to_csv(os.path.join(salida, 'rg_regalos_fuente.csv'), index=False, encoding='utf-8-sig')
        print(f_.round(1).to_string(index=False))


def pz_madres(carpetas, salida):
    """20261210 (usuario: medir las muertes maternas por número de parto y por días desde el parto anterior).
    Para cada parto (nacimientos_*.csv, tick > 0): ¿murió quien parió dentro de los 967 días siguientes? (gestación +
    lactancia de la línea base). Se cuenta toda muerte en esa ventana, de cualquier causa; la causa va aparte.
      - por orden de parto: Hijos_Previos + 1 (1, 2, 3, 4, 5 o más);
      - por días desde el parto anterior (Tick − Ultimo_Parto_Tick; primer parto aparte);
      - con GESTACION_REAL (gestaciones_*.csv): muertes desde la concepción (en la gestación o en la lactancia).
      - testigo: personas de edad parecida (±2 años), nacidas en la corrida y sin parto propio en ±967 días, vivas el
        día de un parto; qué fracción muere en los 967 días siguientes. Separa el riesgo del parto del riesgo de fondo.
    Escribe madres_por_orden.csv, madres_por_intervalo.csv, madres_causas.csv, madres_testigo.csv y madres_gestacion.csv."""
    import glob
    os.makedirs(salida, exist_ok=True)
    reg, causas, gest, testigo = [], [], [], []
    for nombre, carpeta in carpetas.items():
        for d in glob.glob(os.path.join(carpeta, '*')):
            if not os.path.exists(os.path.join(d, 'resultado.json')):
                continue
            fm, fn = glob.glob(os.path.join(d, 'muertes_*.csv')), glob.glob(os.path.join(d, 'nacimientos_*.csv'))
            if not fm or not fn:
                continue
            mu, na = pd.read_csv(fm[0], encoding='utf-8-sig'), pd.read_csv(fn[0], encoding='utf-8-sig')
            muerte = dict(zip(mu['Agente_ID'], mu['Tick'])); causa = dict(zip(mu['Agente_ID'], mu['Causa']))
            na = na[na['Tick'] > 0]
            for _, r in na.iterrows():
                tm = muerte.get(r['Padre'])
                murio = tm is not None and 0 <= tm - r['Tick'] <= 967
                ult = r['Ultimo_Parto_Tick']
                inter = (r['Tick'] - ult) if pd.notna(ult) and ult > 0 else None
                reg.append({'piloto': nombre, 'orden': int(r['Hijos_Previos']) + 1, 'intervalo': inter, 'murio': murio})
                if murio:
                    causas.append({'piloto': nombre, 'causa': causa.get(r['Padre']), 'dias_tras_parto': tm - r['Tick']})
            # Testigo: nacidos en la corrida, vivos el día del parto, de edad parecida a quien parió (±2 años) y sin
            # parto propio en los 967 días antes ni después. ¿Qué fracción muere en los 967 días siguientes?
            nac_t = dict(zip(na['Hijo'], na['Tick']))
            partos_de = na.groupby('Padre')['Tick'].apply(list).to_dict()
            import numpy as _np
            ids = _np.array(list(nac_t)); tn = _np.array([nac_t[i] for i in ids], dtype=float)
            tmu = _np.array([muerte.get(i, _np.inf) for i in ids], dtype=float)
            for _, r in na.iloc[::5].iterrows():  # uno de cada cinco partos basta para el testigo
                T = r['Tick']; edad = T - nac_t.get(r['Padre'], _np.nan)
                if not _np.isfinite(edad):
                    continue
                ok = (tn <= T - edad + 730) & (tn >= T - edad - 730) & (tmu > T)
                for i in ids[ok]:
                    if any(abs(t - T) <= 967 for t in partos_de.get(i, [])):
                        continue
                    testigo.append({'piloto': nombre, 'murio': bool(muerte.get(i, _np.inf) - T <= 967)})
            fg = glob.glob(os.path.join(d, 'gestaciones_*.csv'))
            if fg:
                g = pd.read_csv(fg[0], encoding='utf-8-sig')
                con = (g['Evento'] == 'concepcion').sum()
                par = g[g['Evento'] == 'parto']
                fin = g[g['Evento'] == 'fin_cobro']
                gest.append({'piloto': nombre, 'semilla_dir': os.path.basename(d), 'concepciones': con,
                             'muertes_gestante': (g['Evento'] == 'muerte_gestante').sum(),
                             'muertes_lactancia': (g['Evento'] == 'muerte_lactancia').sum(), 'partos': len(par),
                             'reserva_E_media_al_parto': par['Reserva_E'].mean(), 'reserva_S_media_al_parto': par['Reserva_S'].mean(),
                             'costo_E_medio': par['Costo_E'].mean(), 'costo_S_medio': par['Costo_S'].mean(),
                             'pagado_E_medio': fin['Pagado_E'].mean(), 'pagado_S_medio': fin['Pagado_S'].mean()})
    if not reg:
        print('madres: sin datos'); return None
    df = pd.DataFrame(reg)
    df['orden_g'] = df['orden'].clip(upper=5).map(lambda x: '5 o más' if x == 5 else str(x))
    bins = [0, 1000, 1100, 1300, 1600, 2200, 10 ** 7]
    etq = ['menos de 1000', '1000-1099', '1100-1299', '1300-1599', '1600-2199', '2200 o más']
    df['intervalo_g'] = pd.cut(df['intervalo'], bins=bins, labels=etq, right=False).astype(object)
    df.loc[df['intervalo'].isna(), 'intervalo_g'] = 'primer parto'
    for col, arch in (('orden_g', 'madres_por_orden.csv'), ('intervalo_g', 'madres_por_intervalo.csv')):
        t = df.groupby(['piloto', col])['murio'].agg(partos='size', madres_muertas='sum').reset_index()
        t['pct_madres_muertas'] = 100 * t['madres_muertas'] / t['partos']
        t.to_csv(os.path.join(salida, arch), index=False, encoding='utf-8-sig')
        print(t.round(1).to_string(index=False))
    if testigo:
        tt = pd.DataFrame(testigo).groupby('piloto')['murio'].agg(personas_dia='size', murieron='sum').reset_index()
        tt['pct_muertes_testigo'] = 100 * tt['murieron'] / tt['personas_dia']
        mm = df.groupby('piloto')['murio'].mean().mul(100).rename('pct_madres_muertas')
        tt = tt.merge(mm, on='piloto')
        tt.to_csv(os.path.join(salida, 'madres_testigo.csv'), index=False, encoding='utf-8-sig')
        print(tt.round(1).to_string(index=False))
    if causas:
        c = pd.DataFrame(causas)
        tc = c.groupby(['piloto', 'causa']).agg(muertes=('causa', 'size'), dias_medios_tras_parto=('dias_tras_parto', 'mean')).reset_index()
        tc.to_csv(os.path.join(salida, 'madres_causas.csv'), index=False, encoding='utf-8-sig')
        print(tc.round(0).to_string(index=False))
    if gest:
        tg = pd.DataFrame(gest)
        tg.to_csv(os.path.join(salida, 'madres_gestacion.csv'), index=False, encoding='utf-8-sig')
        print(tg.round(2).to_string(index=False))
    return df


def pz_distancias(x, ext, sem):
    """Distancia histórica (5 cifras) y de calibración (todas menos PZ_SOLO_VALIDACION): promedio de |valor - referencia| / escala,
    con tope de 3 por cifra. La de calibración queda vacía si falta alguna cifra. 20261224: antes vivía dentro de pz_pizarra."""
    dist, dist_cal = [], []
    for i_m, (col, _, ref, esc, _) in enumerate(PZ_METRICAS):
        v = x.get(col)
        if v is not None and pd.notna(v) and ext < sem:
            t_ = min(abs(float(v) - ref) / esc, 3.0)
            if col not in PZ_SOLO_VALIDACION: dist_cal.append(t_)
            if i_m < PZ_N_HISTORICAS: dist.append(t_)
    n_cal = len([m for m in PZ_METRICAS if m[0] not in PZ_SOLO_VALIDACION])
    return ((sum(dist) / len(dist)) if dist and ext < sem else float('nan'),
            (sum(dist_cal) / len(dist_cal)) if len(dist_cal) == n_cal else float('nan'))


# ============================================================================
# 20261224 (Edgar): TABLA RESUMEN DE LA CALIBRACIÓN DE LA BIANCLADA. La pide el simulador (opción 2 y 3 del menú) o directo:
#   python 20261027_maslow_analytics_integrado.py --calibracion CARPETA_DE_LA_CALIBRACION
# Lee plan.json (combinaciones y criterio fijados antes de correr), mide cada combinación con el tablero de validación
# demográfica, aplica el criterio y escribe calibracion_tabla.csv, calibracion_tabla.md y calibracion_resultado.json.
# ============================================================================
CAL_COLUMNAS = [  # (clave, encabezado en palabras, referencia, fuente, decimales)
    ('poblacion_final', 'Población final (personas)', None, 'debe pasar de 100, la inicial', 0),
    ('crecimiento_pct', 'Crecimiento de la población (% al año)', 1.0, 'Gurven y Kaplan 2007', 2),
    ('fecundidad_total_por_agente', 'Hijos por persona', 2.85, 'Kaplan et al. 2000, 5.7 por mujer', 2),
    ('supervivencia_15_pct', 'Llegan a los 15 años (%)', 57.5, 'Gurven y Kaplan 2007, 55 a 60', 0),
    ('muerte_0_1_pct', 'Mueren antes del año (%)', 23.35, 'Siler, Gurven y Kaplan 2007', 0),
    ('intervalo_sobrevive_media_meses', 'Meses entre hijos, por persona', 82.6, 'Kaplan et al. 2000, 41.3 por mujer', 0),
    ('edad_primer_hijo_media', 'Edad al primer hijo (años)', 19.7, 'Kaplan et al. 2000', 1),
    ('puntaje_ajuste_siler', 'Desajuste con la mortalidad por edad (0 = igual)', 0.0, 'Siler, Gurven y Kaplan 2007', 2),
    ('distancia', 'Distancia a las referencias (0 = igual)', 0.0, 'promedio de las 7 medidas con referencia', 2),
]


def _cal_medir(carpeta, combinaciones):
    """Una fila por combinación con al menos una corrida terminada."""
    import contextlib, io, sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'utilidades_ofat'))
    import OFAT_lanzador_1547 as _L
    dirs, con_datos = {}, []
    for i, c in enumerate(combinaciones):
        d = os.path.normpath(os.path.join(carpeta, c['carpeta']))
        rj = sorted(glob.glob(os.path.join(glob.escape(d), '*', 'resultado.json')))
        c['terminadas'], c['problemas'], c['extintas'] = len(rj), [], 0
        c['poblacion_final'] = float('nan')
        if not rj:
            continue
        rs = [json.load(open(f, encoding='utf-8')) for f in rj]
        c['poblacion_final'] = float(np.mean([r['poblacion_final'] for r in rs]))
        c['extintas'] = sum(r['poblacion_final'] == 0 for r in rs)
        for f, r in zip(rj, rs):
            for p in _L.validar(os.path.dirname(f)):
                c['problemas'].append(f"semilla {r['semilla']}: {p}")
        dirs[f'c{i}'] = d; con_datos.append((f'c{i}', c))
    if not dirs:
        return
    salida = os.path.join(carpeta, '_validacion'); os.makedirs(salida, exist_ok=True)
    with contextlib.redirect_stdout(io.StringIO()):  # el tablero completo queda en sus CSV; aquí solo va el resumen
        _, dr = vd_validacion_demografica(dirs, salida)
    dr = dr.set_index('piloto'); m01 = {}
    f = os.path.join(salida, 'validacion_mortalidad_solo_nacidos.csv')
    if os.path.exists(f):
        t = pd.read_csv(f, encoding='utf-8-sig'); m01 = dict(t[t['franja'] == '0_1'][['piloto', 'prob_anual_nacidos']].values)
    for k, c in con_datos:
        x = dr.loc[k].to_dict()
        x['crecimiento_pct'] = 100 * x['crecimiento_anual_medio']; x['muerte_0_1'] = m01.get(k, float('nan'))
        c.update({q: x.get(q, float('nan')) for q, *_ in CAL_COLUMNAS if q in x})
        c['supervivencia_15_pct'] = 100 * x['supervivencia_15']; c['muerte_0_1_pct'] = 100 * x['muerte_0_1']
        c['distancia'] = pz_distancias(x, c['extintas'], c['terminadas'])[1]


def cal_interpolar(puntos, meta):
    """puntos = [(constante, crecimiento %)]. Constante que daría la meta, en línea recta entre los dos valores vecinos que la
    encierran. Si la cruza más de una vez, el primer cruce de menor a mayor. Devuelve (constante, 'arriba'/'abajo'/None)."""
    p = sorted((c, g) for c, g in puntos if pd.notna(g))
    for (c0, g0), (c1, g1) in zip(p, p[1:]):
        if g0 == meta:
            return c0, None
        if (g0 - meta) * (g1 - meta) < 0:
            return c0 + (meta - g0) * (c1 - c0) / (g1 - g0), None
    if p and p[-1][1] == meta:
        return p[-1][0], None
    if not p:
        return None, None
    return None, ('arriba' if p[-1][1] < meta else 'abajo')


def cal_tabla(carpeta):
    carpeta = os.path.abspath(carpeta)
    plan = json.load(open(os.path.join(carpeta, 'plan.json'), encoding='utf-8'))
    cr = plan['criterio']; meta, tol = cr['crecimiento_meta'], cr['crecimiento_tolerancia']
    combos = [dict(c) for c in plan['combinaciones']]
    _cal_medir(carpeta, combos)
    for c in combos:
        c['completa'] = c['terminadas'] >= c['semillas']
        c['cumple'] = bool(c['completa'] and not c['problemas'] and c['extintas'] <= cr['semillas_extintas_max']
                           and c['poblacion_final'] > cr['poblacion_final_minima']
                           and pd.notna(c.get('crecimiento_pct')) and abs(c['crecimiento_pct'] - meta) <= tol + 1e-9
                           and pd.notna(c.get('distancia')))
    etapa1 = [c for c in combos if c['etapa'] == 1]; etapa2 = [c for c in combos if c['etapa'] == 2]
    por_b = []
    for b in sorted({c['pendiente'] for c in etapa1}):
        e = [c for c in etapa1 if c['pendiente'] == b]
        listo = all(c['completa'] for c in e)
        est, falta = cal_interpolar([(c['constante'], c.get('crecimiento_pct', float('nan'))) for c in e], meta)
        por_b.append(dict(pendiente=b, completa=listo, constante_estimada=est, falta_hacia=falta))
    # la elección solo sale de la etapa 2; antes de ella no hay ganadora
    cumplen = sorted((c for c in etapa2 if c['cumple']), key=lambda c: c['distancia'])
    ganadora = cumplen[0] if etapa2 and all(c['completa'] for c in etapa2) and cumplen else None

    limpio = lambda v: None if v is None or (isinstance(v, float) and not np.isfinite(v)) else v
    grupos = [('Etapa 1: rejilla', etapa1)] + ([('Etapa 2: confirmación', etapa2)] if etapa2 else [])
    enc = ['Pendiente b', 'Constante de reproducción', 'Semillas terminadas', 'Semillas extintas'] + [h for _, h, *_ in CAL_COLUMNAS] + ['¿Cumple el criterio?']
    ref = ['**Referencia**', '', '', '0'] + ['más de 100, la inicial' if r is None else f'{r:g} ({src})' for _, _, r, src, _ in CAL_COLUMNAS] + ['']
    lineas = [f'# Calibración de la bianclada (línea base {plan["linea"]})', '',
              f'Criterio fijado antes de correr ({plan["creado"]}): crecimiento de {meta - tol:g} a {meta + tol:g} % al año, población final mayor que '
              f'{cr["poblacion_final_minima"]} personas y ninguna semilla extinta. Entre las que cumplen gana la de menor distancia. '
              f'Corridas de {plan["dias"] / 365:.3g} años. En negritas, el valor más cercano a la referencia en cada columna.', '']
    filas_csv = []
    for titulo, cs in grupos:
        hechas, total = sum(min(c['terminadas'], c['semillas']) for c in cs), sum(c['semillas'] for c in cs)
        lineas += [f'## {titulo} ({hechas} de {total} corridas' + ('' if hechas == total else ', PARCIAL') + ')', '',
                   '| ' + ' | '.join(enc) + ' |', '|' + ' --- |' * len(enc), '| ' + ' | '.join(ref) + ' |']
        mejor = {}
        for q, _, r, _, _ in CAL_COLUMNAS:
            v = [(abs(c[q] - r), i) for i, c in enumerate(cs) if r is not None and pd.notna(c.get(q, float('nan')))]
            if v:
                mejor[q] = min(v)[1]
        for i, c in enumerate(sorted(range(len(cs)), key=lambda j: (cs[j]['pendiente'], cs[j]['constante']))):
            j, c = c, cs[c]
            cel = []
            for q, _, _, _, dec in CAL_COLUMNAS:
                v = c.get(q, float('nan'))
                t = f'{v:.{dec}f}' if pd.notna(v) else 'sin dato'
                cel.append(f'**{t}**' if mejor.get(q) == j and pd.notna(v) else t)
            est = ('sí' if c['cumple'] else 'no') if c['completa'] else 'incompleta'
            if c['problemas']:
                est = 'no: corridas con problemas'
            lineas.append('| ' + ' | '.join([f'{c["pendiente"]:g}', f'{c["constante"]:g}', f'{c["terminadas"]} de {c["semillas"]}',
                                             str(c['extintas'])] + cel + [est]) + ' |')
            filas_csv.append({'Etapa': c['etapa'], enc[0]: c['pendiente'], enc[1]: c['constante'], enc[2]: c['terminadas'], enc[3]: c['extintas'],
                              **{h: c.get(q) for q, h, *_ in CAL_COLUMNAS}, enc[-1]: est})
        lineas.append('')
    lineas += [f'## Constante que daría {meta:g} % de crecimiento, por pendiente', '',
               '| Pendiente b | Constante de reproducción estimada | Lectura |', '| --- | --- | --- |']
    for p in por_b:
        if p['constante_estimada'] is not None:
            a, l = f'{p["constante_estimada"]:.2f}', 'la rejilla encierra la meta'
        elif p['falta_hacia']:
            a = 'fuera de la rejilla'
            l = f'todos los valores probados quedan por {"debajo" if p["falta_hacia"] == "arriba" else "arriba"} de la meta'
        else:
            a, l = 'sin dato', 'todavía no hay corridas'
        lineas.append(f'| {p["pendiente"]:g} | {a} | {l}{"" if p["completa"] else " (parcial)"} |')
    lineas += ['', '## Resultado', '']
    if ganadora:
        lineas.append(f'**Gana la pendiente b = {ganadora["pendiente"]:g} con constante de reproducción = {ganadora["constante"]:g}**, con distancia '
                      f'{ganadora["distancia"]:.2f} y crecimiento de {ganadora["crecimiento_pct"]:.2f} % al año. No se aplica sola: falta que la persona a cargo la apruebe '
                      'y se escriba en programas/utilidades_ofat/lineas_base.json.')
    elif etapa2 and all(c['completa'] for c in etapa2):
        lineas.append('**Ninguna combinación de la etapa 2 cumple el criterio.** No hay valor calibrado.')
    else:
        lineas.append('Todavía no hay ganadora. Se elige al terminar la etapa 2.')
    prob = [f'- pendiente {c["pendiente"]:g}, constante {c["constante"]:g}, {p}' for c in combos for p in c['problemas']]
    if prob:
        lineas += ['', '**Corridas con problemas:**', ''] + prob
    texto = '\n'.join(lineas) + '\n'
    open(os.path.join(carpeta, 'calibracion_tabla.md'), 'w', encoding='utf-8').write(texto)
    pd.DataFrame(filas_csv).to_csv(os.path.join(carpeta, 'calibracion_tabla.csv'), index=False, encoding='utf-8-sig')
    res = dict(ganadora={k: limpio(v) for k, v in ganadora.items()} if ganadora else None, constante_por_pendiente=por_b,
               combinaciones=[{k: limpio(v) for k, v in c.items()} for c in combos])
    json.dump(res, open(os.path.join(carpeta, 'calibracion_resultado.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False,
              default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print('\n' + texto)
    print('Archivos: ' + os.path.join(carpeta, 'calibracion_tabla.md') + ' y .csv')
    return res


def pz_pizarra(raiz, salida_html=None):
    import glob, re, html as _h
    filas = {}
    vals = sorted(glob.glob(os.path.join(raiz, '_validacion_*', 'validacion_resumen.csv')), key=os.path.getmtime)
    for f in vals:
        d = os.path.dirname(f)
        try:
            res = pd.read_csv(f, encoding='utf-8-sig')
        except Exception:
            continue
        m01 = {}
        fn = os.path.join(d, 'validacion_mortalidad_solo_nacidos.csv')
        if os.path.exists(fn):
            t = pd.read_csv(fn, encoding='utf-8-sig')
            m01 = dict(t[t['franja'] == '0_1'][['piloto', 'prob_anual_nacidos']].values)
        for _, r in res.iterrows():
            mm = re.fullmatch(r'\D*(\d+)(?:\.0)?', str(r['piloto']))  # 20261214: nombres numéricos se leen como 175.0
            if not mm:
                continue
            n = int(mm.group(1))
            cs = [c for c in glob.glob(os.path.join(raiz, f'{n}_*')) if os.path.isdir(c)]
            if not cs:
                continue
            x = r.to_dict()
            x['crecimiento_pct'] = 100 * x['crecimiento_anual_medio'] if pd.notna(x.get('crecimiento_anual_medio')) else float('nan')
            x['muerte_0_1'] = m01.get(r['piloto'], float('nan'))
            x['carpeta'] = os.path.basename(cs[0]); x['validacion'] = os.path.basename(d)
            filas[n] = x  # la validación más reciente manda
    tabla = []
    for n in sorted(filas):
        x = filas[n]
        rama, vara, forma, otros = pz_describir(pz_config(os.path.join(raiz, x['carpeta'])))
        ext = int(x.get('semillas_extintas', 0) or 0); sem = int(x.get('semillas', 4) or 4)
        fila = {'piloto': n, 'rama': rama, 'vara': vara, 'forma': forma, 'otros': otros,
                'pobl_final': x.get('poblacion_final_media'), 'extintas': f'{ext}/{sem}', 'validacion': x['validacion']}
        (fila['pib_constantes_pct'], fila['inflacion_pct'], fila['dias_producto_pct'], fila['dias_energia_pct'],
         fila['dias_seguridad_pct'], fila['productividad_laboral_pct'],
         fila['productividad_laboral_nivel'], fila['comercio_pct'], fila['comercio_parte_pct']) = pz_economia(os.path.join(raiz, x['carpeta']))
        for col, nom, _, _, _ in PZ_METRICAS:
            fila[nom] = x.get(col)
        fila['distancia'], fila['distancia_calibracion'] = pz_distancias(x, ext, sem)
        tabla.append(fila)
    df = pd.DataFrame(tabla)
    dsal = os.path.join(raiz, '_pizarra'); os.makedirs(dsal, exist_ok=True)
    # 20261210 (usuario: "No necesito los valores de PIB, precios e inflación en la pizarra"): van aparte
    _eco = ['pib_constantes_pct', 'inflacion_pct', 'dias_producto_pct', 'dias_energia_pct', 'dias_seguridad_pct',
            'productividad_laboral_pct', 'productividad_laboral_nivel', 'comercio_pct', 'comercio_parte_pct']
    if len(df):
        df[['piloto', 'rama', 'otros'] + _eco].rename(columns={
            'pib_constantes_pct': 'PIB per cápita a precios constantes, %/año',
            'inflacion_pct': 'Inflación (deflactor del producto), %/año',
            'dias_producto_pct': 'Precio del producto en días de trabajo, %/año',
            'dias_energia_pct': 'Precio de la energía en días de trabajo, %/año',
            'dias_seguridad_pct': 'Precio de la Seguridad en días de trabajo, %/año',
            'productividad_laboral_pct': 'Productividad laboral (producto ÷ días de trabajo), %/año',
            'productividad_laboral_nivel': 'Productividad laboral en el último año, energía por día de trabajo',
            'comercio_pct': 'Comercio de Seguridad por persona (servicios), %/año',
            'comercio_parte_pct': 'Comercio de Seguridad como % del PIB a precios corrientes, último año'}
        ).to_csv(os.path.join(dsal, 'economia_pilotos.csv'), index=False, encoding='utf-8-sig')
        df = df.drop(columns=_eco)
    df.to_csv(os.path.join(dsal, 'pizarra_pilotos.csv'), index=False, encoding='utf-8-sig')
    # 20261212 (usuario: "muestra las que ocultaste y añade un filtro para darme la posibilidad de hacerlo yo"): todas las
    # filas van al HTML; casillas por rama y por vara las muestran u ocultan en el navegador (sin volver a correr nada).

    def color(v, ref, esc):
        if v is None or pd.isna(v): return 'var(--bg-neutral)'
        z = abs(float(v) - ref) / esc
        return '#C0DD97' if z < 0.25 else ('#FAC775' if z < 0.6 else '#F7C1C1')
    mejores = {}
    for col, nom, ref, esc, _ in PZ_METRICAS + [('distancia', 'distancia', 0.0, 1.0, '')]:
        s = df[nom].dropna() if nom in df else pd.Series(dtype=float)
        if len(s): mejores[nom] = (s - ref).abs().idxmin()
    th = ''.join(f'<th>{_h.escape(nom)}</th>' for _, nom, _, _, _ in PZ_METRICAS)
    ref_row = '<tr class="ref"><td colspan="4"><b>Referencia</b></td>' + ''.join(
        f'<td>{ref:g}<br><small>{_h.escape(src)}</small></td>' for _, _, ref, _, src in PZ_METRICAS) + '<td>0</td><td>—</td><td>0/4</td></tr>'
    # 20261208 (petición del usuario): variantes en curso (pilotos lanzados sin validar) y en diseño, sin valores
    import json as _json
    pend = []
    for fj in sorted(glob.glob(os.path.join(raiz, 'ronda*.json'))):
        _log = fj[:-5] + '_consola.log'   # solo rondas que siguen corriendo (sin "RONDA TERMINADA" en su consola)
        if not os.path.exists(_log) or 'RONDA TERMINADA' in open(_log, encoding='utf-8', errors='ignore').read():
            continue
        try:
            esp = _json.load(open(fj, encoding='utf-8'))
        except Exception:
            continue
        for pl in esp.get('pilotos', []):
            mm = re.match(r'(\d+)_', pl.get('carpeta', ''))
            if mm and int(mm.group(1)) not in filas:
                ra, va, fo, ot = pz_describir(pl.get('extra', {}))
                pend.append({'piloto': int(mm.group(1)), 'rama': ra, 'vara': va, 'forma': fo, 'otros': ot})
    diseno = []
    fmd = _md_variantes(raiz)  # 20261217: la lista vive en la bitácora (anotación de ramas)
    if os.path.exists(fmd):
        _en = False
        for ln in open(fmd, encoding='utf-8'):
            if ln.startswith('#'): _en = ln.strip('# \n').lower().startswith('en diseño')
            elif _en and ln.startswith('|') and not ln.startswith('|---') and not ln.lower().startswith('| variante'):  # 20261217: no solo D1-D4
                c = [x.strip() for x in ln.strip().strip('|').split('|')]
                diseno.append((c[0], c[1] if len(c) > 1 else ''))
    vacias = ''.join('<td class="vac"></td>' for _ in PZ_METRICAS)
    cuerpo = ''
    for rama in ['bianclada', 'monoanclada', 'desanclada', 'sin motor de muerte']:
        sub = df[df['rama'] == rama] if len(df) else df
        pr = [x for x in pend if x['rama'] == rama]
        if not len(sub) and not pr: continue
        cuerpo += f'<tr class="grupo" data-rama="{_h.escape(rama)}"><td colspan="{7 + len(PZ_METRICAS)}">Rama {rama}</td></tr>'
        for x in sorted(pr, key=lambda y: y['piloto']):
            cuerpo += (f'<tr class="pend fil" data-rama="{_h.escape(rama)}" data-vara="{_h.escape(x["vara"])}"><td>{x["piloto"]}</td><td>{_h.escape(x["vara"])}</td><td>{_h.escape(x["forma"])}</td>'
                       f'<td class="ot">{_h.escape(x["otros"])}</td>{vacias}<td>en curso</td>' + '<td></td>' * 2 + '</tr>')
        for i, f in sub.iterrows():
            celdas = ''
            for _, nom, ref, esc, _ in PZ_METRICAS:
                v = f[nom]; txt = '—' if pd.isna(v) else f'{v:.2f}'
                if mejores.get(nom) == i: txt = f'<b class="mej">{txt}</b>'
                celdas += f'<td style="background:{color(v, ref, esc)}">{txt}</td>'
            dv = f['distancia']; dtxt = 'extinto' if pd.isna(dv) else f'{dv:.2f}'
            if mejores.get('distancia') == i: dtxt = f'<b class="mej">{dtxt}</b>'
            cuerpo += (f'<tr class="fil" data-rama="{_h.escape(rama)}" data-vara="{_h.escape(f["vara"])}"><td>{f["piloto"]}</td><td>{_h.escape(f["vara"])}</td><td>{_h.escape(f["forma"])}</td>'
                       f'<td class="ot">{_h.escape(f["otros"])}</td>{celdas}'
                       f'<td style="background:{color(dv, 0, 1) if pd.notna(dv) else "#F7C1C1"}">{dtxt}</td>'
                       f'<td>{"" if pd.isna(f["pobl_final"]) else int(round(f["pobl_final"]))}</td><td>{f["extintas"]}</td>'
                       + '</tr>')
    if diseno:
        cuerpo += f'<tr class="grupo"><td colspan="{7 + len(PZ_METRICAS)}">En diseño (sin pilotos)</td></tr>'
        for nom, desc in diseno:
            cuerpo += (f'<tr class="pend"><td>—</td><td colspan="3" class="ot"><b>{_h.escape(nom)}</b>: {_h.escape(desc)}</td>'
                       f'{vacias}<td>diseño</td>' + '<td></td>' * 2 + '</tr>')
    _ramas_f = [r for r in ['bianclada', 'monoanclada', 'desanclada', 'sin motor de muerte']
                if (len(df) and (df['rama'] == r).any()) or any(x['rama'] == r for x in pend)]
    _varas_f = sorted(set(df['vara'].dropna().astype(str)) | {x['vara'] for x in pend}) if len(df) else sorted({x['vara'] for x in pend})
    def _cas(tipo, v):
        return f'<label class="cas"><input type="checkbox" checked data-{tipo}="{_h.escape(v)}"> {_h.escape(v)}</label>'
    _filtro = ('<div class="caja filtro"><b>Mostrar ramas:</b> ' + ''.join(_cas('rama', r) for r in _ramas_f)
               + '<br><b>Mostrar varas:</b> ' + ''.join(_cas('vara', v) for v in _varas_f)
               + ' <span id="cuenta"></span></div>'
               + '''<script>document.addEventListener('DOMContentLoaded',function(){
function aplica(){var r={},v={},n=0;
document.querySelectorAll('.filtro input[data-rama]').forEach(function(c){r[c.dataset.rama]=c.checked;});
document.querySelectorAll('.filtro input[data-vara]').forEach(function(c){v[c.dataset.vara]=c.checked;});
var vis={};document.querySelectorAll('tr.fil').forEach(function(t){var s=r[t.dataset.rama]!==false&&v[t.dataset.vara]!==false;
t.style.display=s?'':'none';if(s){vis[t.dataset.rama]=1;n++;}});
document.querySelectorAll('tr.grupo[data-rama]').forEach(function(t){t.style.display=vis[t.dataset.rama]?'':'none';});
var c=document.getElementById('cuenta');if(c)c.textContent='('+n+' pilotos visibles)';}
document.querySelectorAll('.filtro input').forEach(function(c){c.addEventListener('change',aplica);});aplica();});</script>''')
    doc = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Pizarra de pilotos</title>
<style>body{{font-family:system-ui,sans-serif;font-size:13px;margin:16px;color:#2C2C2A}}table{{border-collapse:separate;border-spacing:3px}}
td,th{{padding:4px 7px;border-radius:6px;vertical-align:top;text-align:center}}th{{font-weight:500;background:#F1EFE8}}
td.ot{{text-align:left;max-width:260px;color:#5F5E5A}}tr.ref td{{background:#E6F1FB}}tr.grupo td{{font-weight:500;text-align:left;padding-top:14px}}
td.bt{{text-align:left;max-width:620px}}td.bt p{{margin:2px 0}}div.caja{{background:#F7F6F2;border-radius:8px;padding:6px 14px;margin-bottom:10px;max-width:1100px}}h3{{margin-top:24px}}
b.mej{{font-size:16px}}small{{color:#5F5E5A}}thead{{position:sticky;top:0;z-index:2;background:#fff}}tr.pend td{{background:#F7F6F2;color:#5F5E5A}}td.vac{{border:1px dashed #D3D1C7}}label.cas{{display:inline-block;margin:4px 10px 4px 0;font-size:15px}}label.cas input{{width:20px;height:20px;vertical-align:middle}}</style></head><body>
<p>Cada fila es un piloto (4 semillas, 30 años). Color: verde = cerca de la referencia, ámbar = regular, rojo = lejos.
<b>Distancia</b> = promedio de lo que se aleja cada métrica, en unidades de su referencia (0 = perfecto). Negritas grandes = mejor de la columna.
PIB, precios, inflación y productividad laboral están en <code>resultados_simulacion/_pizarra/economia_pilotos.csv</code>.
</p>
{pz_cabecera(raiz)}
{_filtro}
<table><thead><tr><th>Piloto</th><th>Vara</th><th>Forma</th><th>Reglas y cambios</th>{th}<th>Distancia (menor = mejor)</th><th>Población final (inicio 100)</th><th>Semillas extintas</th></tr>
{ref_row}</thead><tbody>{cuerpo}</tbody></table>{pz_bitacora(raiz)}</body></html>'''
    salida_html = salida_html or os.path.join(os.path.dirname(os.path.abspath(raiz)), 'figuras', 'pizarra_pilotos.html')
    open(salida_html, 'w', encoding='utf-8').write(doc)
    print(f'Pizarra: {len(df)} pilotos -> {salida_html}')
    print(f'Hoja de cálculo -> {pz_hoja(raiz, df)}')  # 20261212
    return df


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
    try:
        analizar_diseno_nuevo(directorio, resultados)  # 20261014: registros del diseño de tecnología, mercado y cosecha
    except Exception as e:
        print(f"  ⚠️  Diagnóstico del diseño nuevo: {e}")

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
        # 20261101 (rescate, petición del usuario): PI~34/P31 — qué tan concentrada está la
        # centralidad de grado (preeminencia de unos agentes "hub" sobre otros en la red de
        # amistad/familia). Antes se calculaba por agente y se descartaba (ver run_network_analysis).
        ginis_centralidad = [v['gini_centralidad'] for v in network_results.values()]
        gini_centralidad_prom = float(np.mean(ginis_centralidad))
        stats_extra['Gini_Centralidad_Red_Promedio'] = f"{gini_centralidad_prom:.4f}"
        agregar_resultado(resultados, 'PI~34/P31', '¿Qué tan concentrada está la centralidad en la red de amistad/familia?',
                          f"Gini de centralidad de grado, promedio de {len(network_results)} corridas",
                          round(gini_centralidad_prom, 4), 'índice de Gini (0-1)')
        print(f"   Gini de centralidad (promedio): {gini_centralidad_prom:.4f}")

    # 6b-bis. Homofilia por patrón de comportamiento (P39, rediseño 20261118). Se calcula por
    # corrida leyendo directamente su carpeta (no usa los DataFrames concatenados de cargar_datos).
    print("\n🧲 Homofilia por patrón de comportamiento (P39)...")
    corridas_p39 = [c for c in _encontrar_corridas(directorio).values()
                    if glob.glob(os.path.join(c, 'agentes_foto_S*.csv'))]
    if not corridas_p39:
        print("   ⚠️  Sin datos: ninguna corrida trae agentes_foto (corridas anteriores a esa instrumentación).")
    else:
        pares_p39 = [homofilia_corrida(c, con_distribucion=True)
                     for c in tqdm(corridas_p39, desc="P39", unit="corrida")]
        df_p39 = pd.concat([p[0] for p in pares_p39], ignore_index=True)
        dist_p39 = pd.concat([p[1] for p in pares_p39], ignore_index=True)
        if not df_p39.empty:
            _, _, p39_glob = p39_escribir(df_p39, f'P39_homofilia_{TIMESTAMP}', dist_p39)
            for fila in p39_glob[p39_glob['red'] == 'amistad'].itertuples():
                agregar_resultado(
                    resultados, 'P39',
                    f"¿Los agentes con el mismo patrón de '{fila.patron}' terminan siendo amigos entre sí más que por azar?",
                    (f"{P39_PATRONES[fila.patron]}. Red de amistad vigente, año por año; exceso de asortatividad "
                     f"sobre {P39_N_PERM} permutaciones, mediana entre {int(fila.n_corridas)} corridas; "
                     f"lectura: {fila.lectura}; con control de edad (azar dentro de la cohorte): "
                     f"{fila.lectura_cohorte}"),
                    round(float(fila.exceso_r_mediana), 4) if pd.notna(fila.exceso_r_mediana) else 'sin dato',
                    'exceso de asortatividad sobre el azar')
                print(f"   {fila.patron:<17} exceso={fila.exceso_r_mediana:+.4f}  ({fila.lectura})")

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
        if 'Anos_Simulados' in df_ev.columns and df_ev['Anos_Simulados'].max() < 60:
            # 20261014: solo cuenta a quienes murieron dentro de la ventana simulada (con edad inicial 12 y 10 años de
            # simulación nadie puede morir de más de ~22 años): la cifra está truncada, no es esperanza de vida real.
            print("   ⚠️  Cifra TRUNCADA: la corrida dura menos de 60 años; solo se cuentan muertes ocurridas en la ventana simulada.")
            stats_extra['Esperanza_Vida_Nota'] = 'truncada por la duración de la corrida (menos de 60 años simulados)'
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
    parser.add_argument('--diagnostico', action='store_true',
                        help='Modo ligero: solo el diagnóstico del diseño nuevo (tecnología, mercado, capacidad de carga y cosecha) '
                             'sobre una carpeta de una corrida o de varias corridas en subcarpetas')
    parser.add_argument('--ofat', action='store_true',
                        help='Posproceso de un lote OFAT bajo --raiz: verificación + consolidación + reproducibilidad + '
                             'diagnóstico ligero por bloque + comparación Mann-Whitney/Holm contra la línea base')
    parser.add_argument('--homofilia', action='store_true',
                        help='Solo P39 (homofilia por patrón de comportamiento) sobre todas las corridas bajo --raiz, '
                             'una corrida por proceso; salidas en <raiz>/_posproceso/P39_homofilia/')
    parser.add_argument('--muertes-adultas', action='store_true', dest='muertes_adultas',
                        help='Muertes adultas y partos; salidas en <raiz>/_posproceso/Muertes_adultas/')
    parser.add_argument('--corregidas', action='store_true',
                        help='Solo P6, P11, P17 y P20 corregidas sobre todas las corridas bajo --raiz; salidas en '
                             '<raiz>/_posproceso/P6_P11_P17_P20_corregidas/')
    parser.add_argument('--muertes-menores', default=None, dest='muertes_menores', metavar='RAIZ',
                        help='Muertes de menores de 12 (fundadores y nacidos, satisfactores al morir contra vivos); '
                             'salidas en RAIZ/_posproceso/Muertes_menores/')
    parser.add_argument('--estructura-social', default=None, dest='estructura_social', metavar='RAIZ',
                        help='Indicadores de estructura social de todas las corridas bajo RAIZ')
    parser.add_argument('--piloto-coetaneidad', nargs=2, default=None, dest='piloto_coetaneidad', metavar=('CARPETA_08', 'CARPETA_07'),
                        help='Valida y compara el piloto de coetaneidad (08) contra el piloto 07')
    parser.add_argument('--piloto-dote', type=str, default=None, dest='piloto_dote', metavar='CARPETA_PILOTO',
                        help='E16 (dote en el parto) y E12-E15 contra E1 con el código actual; requiere --raiz (el lote); '
                             'salidas en <CARPETA_PILOTO>/_posproceso/')
    parser.add_argument('--piso-muerte', type=str, default=None, dest='piso_muerte', metavar='CARPETA_PILOTO',
                        help='Piloto 25: parte de las muertes por edad que viene de tener un término de la fórmula de muerte '
                             'en el piso; salidas en <CARPETA_PILOTO>/_posproceso/')
    parser.add_argument('--causa-muerte', type=str, default=None, dest='causa_muerte', metavar='CARPETA',
                        help='Causa principal de cada muerte (falta de Energía, satisfactor en cero, debajo de la vara) por franja de edad; '
                             'salidas en <CARPETA>/_posproceso/')
    parser.add_argument('--punto-cero', type=str, default=None, dest='punto_cero', metavar='CARPETA',
                        help='Mortalidad anual por la fórmula con otras formas de pasar de D a P, con las mismas evaluaciones '
                             '(requiere distribucion_D, código del 1 dic 2026 o posterior)')
    parser.add_argument('--desigualdad-tecnologia', nargs='+', default=None, dest='desigualdad_tecnologia', metavar='NOMBRE=CARPETA',
                        help='Gini y CV del factor y del nivel tecnológico por año (pares nombre=carpeta); requiere --salida')
    parser.add_argument('--comparar-hacinamiento', nargs='+', default=None, dest='comparar_hacinamiento', metavar='NOMBRE=CARPETA',
                        help='Pilotos 26-28: compara pilotos de hacinamiento (pares nombre=carpeta); requiere --salida')
    parser.add_argument('--calibrar-motores', default=None, dest='calibrar_motores', metavar='CARPETA',
                        help='20261202: contrafactual de la fórmula de muerte (b, nivel base) y corrección de REPRO_C para un piloto en modo calibrada (con --salida)')
    parser.add_argument('--seguridad-diaria', nargs='+', default=None, dest='seguridad_diaria', metavar='NOMBRE=CARPETA',
                        help='20261221: tasa de muerte, Seguridad media, %% de vivos con Seguridad > 0 y su mediana, parte a tecnología y Gini')
    parser.add_argument('--gini-abundancia', nargs='+', default=None, dest='gini_abundancia', metavar='NOMBRE=CARPETA',
                        help='20261223: los tres Gini del último año según la Seguridad inicial de los parches')
    parser.add_argument('--mercado-aperturas', nargs='+', default=None, dest='mercado_aperturas', metavar='NOMBRE=CARPETA',
                        help='20261223: aperturas y cierres del mercado de Seguridad, parches que impiden cerrar y ventas')
    parser.add_argument('--muertes-por-rama', nargs='+', default=None, dest='muertes_por_rama', metavar='NOMBRE=CARPETA',
                        help='20261223: muertes por 1,000 personas-anio por rama, causa y edad, cruda y estandarizada por edad')
    parser.add_argument('--seguridad-cero', nargs='+', default=None, dest='seguridad_cero', metavar='NOMBRE=CARPETA',
                        help='20261203: riesgo de muerte con Seguridad en cero y flujos de Seguridad por edad')
    parser.add_argument('--regalos', nargs='+', default=None, dest='regalos', metavar='NOMBRE=CARPETA',
                        help='20261217: umbrales por edad, cruces, saltos y regalos por fuente (piloto UMBRAL_SUMA_REGALOS)')
    parser.add_argument('--madres', nargs='+', default=None, dest='madres', metavar='NOMBRE=CARPETA',
                        help='Muertes maternas por orden de parto y por días desde el parto anterior (usa --salida)')
    parser.add_argument('--amistades', nargs='+', default=None, dest='amistades', metavar='NOMBRE=CARPETA',
                        help='Duración de las amistades (parpadeos, supervivencia, olvido emergente) y evolución del cupo')
    parser.add_argument('--bucles-estima', nargs='+', default=None, dest='bucles_estima', metavar='NOMBRE=CARPETA',
                        help='Bucles de Estima: cruces provocados por el premio del cruce anterior, episodios, duración y autorrealización')
    parser.add_argument('--pizarra', default=None, dest='pizarra', metavar='RAIZ_RESULTADOS',
                        help='20261206: pizarra de pilotos (cuadrícula pilotos x métricas contra referencia) en figuras/pizarra_pilotos.html')
    parser.add_argument('--calibracion', default=None, metavar='CARPETA',
                        help='Tabla resumen de la calibración de la bianclada (carpeta con plan.json)')
    parser.add_argument('--validacion-demografica', nargs='+', default=None, dest='validacion_demografica', metavar='NOMBRE=CARPETA',
                        help='Tablero de validación demográfica (Siler de Gurven y Kaplan 2007, fecundidad de Kaplan et al. 2000, crecimiento, '
                             'robustez entre semillas); pares nombre=carpeta; requiere --salida')
    parser.add_argument('--salidas-seguridad', type=str, default=None, dest='salidas_seguridad', metavar='CARPETA_PILOTO',
                        help='Piloto 26: entradas y salidas de Seguridad por canal, por franja de edad y según días en cero; '
                             'salidas en <CARPETA_PILOTO>/_posproceso/')
    parser.add_argument('--procesos', type=int, default=None, help='--homofilia: número de procesos (por omisión, núcleos - 1)')
    parser.add_argument('--permutaciones', type=int, default=P39_N_PERM, help='--homofilia: permutaciones del modelo nulo')
    parser.add_argument('--limite', type=int, default=None, help='--homofilia: procesar solo las primeras N corridas (prueba)')
    parser.add_argument('--salida', type=str, default=None, help='--homofilia: carpeta de salida (por omisión, la del lote)')
    parser.add_argument('--raiz', type=str, default=None, help='Carpeta raíz del lote OFAT (para --ofat)')
    parser.add_argument('--parcial', action='store_true', help='--ofat: no exige que el lote esté completo')
    parser.add_argument('--sin-analizador', action='store_true', dest='sin_analizador',
                        help='--ofat: omite el diagnóstico ligero por bloque')
    args = parser.parse_args()

    if args.debug:
        print("🔧 Modo debug activado")

    if args.diagnostico:
        main_diagnostico(args.path or '.')
        sys.exit(0)

    if args.homofilia:
        p39_homofilia_lote(args.raiz or args.path or '.', n_proc=args.procesos, n_perm=args.permutaciones,
                           salida=args.salida, limite=args.limite)
        sys.exit(0)

    if args.muertes_adultas:
        ma_lote(args.raiz or args.path or '.', n_proc=args.procesos, salida=args.salida, limite=args.limite)
        sys.exit(0)

    if args.muertes_menores:
        mm_lote(args.muertes_menores, salida=args.salida)
        sys.exit(0)
    if args.estructura_social:
        es_lote(args.estructura_social, salida=args.salida, n_proc=args.procesos)
        sys.exit(0)
    if args.piloto_coetaneidad:
        pc_piloto_coetaneidad(*args.piloto_coetaneidad, salida=args.salida)
        sys.exit(0)
    if args.piloto_dote:
        pd_piloto_dote(args.raiz, args.piloto_dote, salida=args.salida)
        sys.exit(0)
    if args.piso_muerte:
        pm_piso_muerte(args.piso_muerte, salida=args.salida)
        sys.exit(0)
    if args.causa_muerte:
        cm_causa_muerte(args.causa_muerte, salida=args.salida)
        sys.exit(0)
    if args.punto_cero:
        pz_punto_cero(args.punto_cero, salida=args.salida)
        sys.exit(0)
    if args.desigualdad_tecnologia:
        tg_desigualdad_tecnologia(dict(x.split('=', 1) for x in args.desigualdad_tecnologia), salida=args.salida)
        sys.exit(0)
    if args.comparar_hacinamiento:
        hc_comparar_hacinamiento(dict(x.split('=', 1) for x in args.comparar_hacinamiento), salida=args.salida)
        sys.exit(0)
    if getattr(args, 'calibrar_motores', None):
        vd_calibrar_motores(args.calibrar_motores, salida=args.salida)
        sys.exit(0)
    if args.seguridad_diaria:
        sd_seguridad_diaria(dict(x.split('=', 1) for x in args.seguridad_diaria), salida=args.salida or '_seguridad_diaria')
        sys.exit(0)
    if args.gini_abundancia:
        ga_gini_abundancia(dict(x.split('=', 1) for x in args.gini_abundancia), salida=args.salida or '_gini_abundancia')
        sys.exit(0)
    if args.mercado_aperturas or args.muertes_por_rama:  # pueden pedirse juntas
        for _a, _f in ((args.mercado_aperturas, ms_mercado_aperturas), (args.muertes_por_rama, mr_muertes_por_rama)):
            if _a:
                _f(dict(x.split('=', 1) for x in _a), salida=args.salida or '_mercado_y_muertes')
        sys.exit(0)
    if args.seguridad_cero:
        vd_seguridad_cero(dict(x.split('=', 1) for x in args.seguridad_cero), salida=args.salida)
    if args.bucles_estima:
        be_bucles(dict(x.split('=', 1) for x in args.bucles_estima),
                  args.salida or os.path.join(os.path.dirname(args.bucles_estima[0].split('=', 1)[1]), 'bucles_estima'))
        sys.exit(0)
    if args.amistades:
        am_amistades(dict(x.split('=', 1) for x in args.amistades), salida=args.salida or '_amistades')
        sys.exit(0)
    if args.regalos:
        rg_regalos(dict(x.split('=', 1) for x in args.regalos), salida=args.salida or '_regalos')
        sys.exit(0)
    if args.madres:
        pz_madres(dict(x.split('=', 1) for x in args.madres), salida=args.salida or '.')
        sys.exit(0)
    if args.calibracion:
        cal_tabla(args.calibracion)
        raise SystemExit(0)
    if args.pizarra:
        pz_pizarra(args.pizarra, salida_html=args.salida)
        sys.exit(0)
    if args.validacion_demografica:
        vd_validacion_demografica(dict(x.split('=', 1) for x in args.validacion_demografica), salida=args.salida)
        sys.exit(0)
    if args.salidas_seguridad:
        sg_salidas_seguridad(args.salidas_seguridad, salida=args.salida)
        sys.exit(0)

    if args.corregidas:
        pc_lote(args.raiz or args.path or '.', n_proc=args.procesos, salida=args.salida, limite=args.limite)
        sys.exit(0)

    if args.ofat:
        main_ofat(args.raiz or args.path or '.', parcial=args.parcial, sin_analizador=args.sin_analizador)
        sys.exit(0)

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
