"""
OFAT_lanzador_1547.py -- lanzador del lote OFAT (nació el 15 oct 2026 con 1,547 simulaciones; desde el 27 nov 2026 son 4,350).
Sustituye a OFAT_lanzador_1412.py (que lanzó el lote interrumpido sin penalización efectiva; ver
resultados_simulacion/05_OFAT_1412_sin_penalizacion_hacinamiento_INTERRUMPIDO/LEEME.md). Usa el simulador
programas/20261015_MaslowSimulacion_optimizado.py: la penalización por hacinamiento resta de Seguridad y Social (máximo = 2 veces el
consumo diario) y el umbral de hacinamiento es relativo (media + 1 desviación estándar de la densidad local de todos los parches).

NUMERACIÓN DE ESCENARIOS (la de la tesis; ojo: en las pruebas del 11 al 15 de octubre el escenario "muerte solo por energía"
se llamó E9 en las carpetas de prueba, pero en el diseño es E7):
  E1  línea base                       E6  coetaneidad "comoda" (sin bandas de edad)
  E2  KillSwitch                       E7  muerte solo por falta de energía
  E3  recursos concentrados            E8  NeedsGrowthFactor = 0        (f = 0)
  E4  inicio concentrado               E9  NeedsGrowthFactor = 0.001    (f diez veces mayor)
  E5  E3 + E4                          E10 extracción de renovables por unidad (RENOVABLE_POR_UNIDAD = True)
  E11 SIN penalización por hacinamiento sobre Seguridad y Social (DENSIDAD_PENALIZA_SATISFACTORES = False; el hacinamiento solo frena)

  E12-E15 dotación inicial de fundadores y de nacidos;  E16-E26 interruptores;  E28-E30 recursos renovables y consumo;  E31-E32 extracción y hacinamiento;  E33 herencia de umbrales;  E34-E35 amistad;  E36 NeedsGrowthFactor a la décima;  E37-E38 vecindad de intercambio
  (E27 y E23 retirados). Descripción en docs/OFAT_tabla_escenarios.md

BLOQUES (20261128: suman 4,890; el nombre del archivo conserva el 1547 histórico):
  A  principal            E1-E7  x 3 edades x 45 réplicas              = 945   (3,650 días)
  B  OFAT de f            E8, E9, E36 x 3 edades x 45 réplicas         = 405   (3,650 días)
  C  OFAT de extracción   E10    x 3 edades x 45 réplicas              = 135   (3,650 días)
  F  OFAT de hacinamiento E11    x 3 edades x 45 réplicas              = 135   (3,650 días)
  G  OFAT de fundadores   E12, E13 x 3 edades x 45 réplicas            = 270   (3,650 días)
  H  OFAT de nacidos      E14, E15 x 3 edades x 45 réplicas            = 270   (3,650 días)
  I  OFAT de interruptores E16-E26 sin E23 (10) x 3 edades x 45 réplicas = 1,350 (3,650 días)
  J  OFAT de recursos y consumo E28-E30 x 3 edades x 45 réplicas       = 405   (3,650 días)
  K  OFAT de extracción y hacinamiento E31-E32 x 3 edades x 45 réplicas = 270 (3,650 días)
  L  OFAT de herencia de umbrales E33 x 3 edades x 45 réplicas           = 135 (3,650 días)
  M  OFAT de amistad E34, E35 x 3 edades x 45 réplicas                   = 270 (3,650 días)
  N  OFAT de la vecindad de intercambio E37, E38 x 3 edades x 45 réplicas = 270 (3,650 días)
  E  corridas largas      E1, E7 y E17, edad 12, 10 semillas cada uno  = 30    (20,000 días)
  (El bloque D de reproducibilidad se quitó el 26 nov 2026 por decisión del usuario: con la misma semilla y el mismo
  código los pilotos ya salen idénticos.)

SEMILLAS LEGIBLES (26 nov 2026, petición del usuario: "Las semillas deben tener un nombre amigable y claro"). Se leen
por grupos de dígitos  T EE AA RR :  T = duración (1 = 10 años, 2 = 20,000 días), EE = número del escenario (E17 -> 17),
AA = edad inicial (12, 33 = 33.5, 55), RR = réplica (01 a 45).  Ej.: 1_17_33_08 = E17, edad 33.5, réplica 8, 10 años;
2_07_12_03 = E7, edad 12, réplica 3, 20,000 días.
Cada simulación corre
en su PROPIO proceso (evita el caché del vector de edades entre semillas) y la reanudación es segura: se omite toda carpeta que ya
tenga resultado.json.

USO
  python OFAT_lanzador_1547.py --plan                       cuenta, verifica semillas únicas y estima el tiempo
  python OFAT_lanzador_1547.py --piloto [--trabajadores N]  4 semillas x 11 escenarios, edad 12, 3,650 días (44 corridas)
  python OFAT_lanzador_1547.py --lanzar [--trabajadores N] [--bloques A,B,C,D,E,F]
  python OFAT_lanzador_1547.py --verificar [--piloto]       qué corridas faltan o están incompletas
  --raiz CARPETA   lote en otra carpeta (obligatorio para --lanzar: el lote viejo no se toca)
BLINDAJE (24 nov 2026): cada corrida empieza en una carpeta nueva (un intento interrumpido se aparta en <raiz>/_interrumpidas, no se
borra); usa la copia congelada del simulador de <raiz> y se detiene si no coincide con el vigente; al terminar se valida (días, filas
repetidas, muertes, censo y balance de población) y, si falla, queda como resultado_INVALIDO.json; un solo lanzador por carpeta; se
detiene con menos de GB_MINIMOS libres.
REGLA ACORDADA: antes de --lanzar, correr --piloto, pasar el analizador (completo y --diagnostico) sobre el piloto y revisar.
"""
import argparse
import csv
import json
import os
import random
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

# 20261119: antes fijo en r"C:\Users\alter\Desktop\.venv2" (LapChica). Ahora se deduce de la
# ubicación de este archivo (<proyecto>/programas/utilidades_ofat/), para que funcione en LapGrande.
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SIM = R + r"\programas\20261015_MaslowSimulacion_optimizado.py"
PY = next((p for p in (R + r"\.venv_lapgrande\Scripts\python.exe", R + r"\.venv\Scripts\python.exe")
           if os.path.isfile(p)), sys.executable)
# 26 nov 2026: carpeta NUEVA. La 06 guarda el lote anterior; si el lote nuevo escribiera ahí, la reanudación
# (omitir toda carpeta con resultado.json) se habría saltado las corridas que ya existían con el código viejo.
RAIZ_OFAT = R + r"\resultados_simulacion\21_OFAT_lote_nuevo"  # 27 nov 2026: la 20 quedó con el código anterior a la revisión de congruencia
RAIZ_PILOTO = R + r"\resultados_simulacion\04_piloto_15_oct\20261015_piloto_escenarios_con_hacinamiento"
EDADES = [12.0, 33.5, 55.0]
REPLICAS = 45
MIN_POR_CORRIDA = 8.0          # minutos-proceso por corrida de 3,650 días con 14 en paralelo (piloto del 15 oct: 40 corridas en 23 min)
GB_MINIMOS = 10
ARCHIVOS_MIN = 30              # archivos esperados por corrida

BASE = dict(KillSwitch=False, ConcentratedResources=False, ConcentratedStart=False, REGLA_PARTO="dote", VELOCIDAD_EDAD_INICIO=33.5, VELOCIDAD_PISO=0.0, VINCULO_MODO="emergente",
            COETANEIDAD_MODO="bandas_vecinas", FACTOR_EDAD_CONSUMO=True, MUERTE_SOLO_ENERGIA=False, DENSIDAD_MODO="mismo_parche", DENSIDAD_PENALIZACION_MULT=1.0, FORMULA_MENORES_BASICA=True,  # 4 dic 2026 (noche): vara cómoda en ambos brazos y fórmula básica de menores (decisiones del usuario); promedio_vecinas solo el 4 dic
             # 1 dic 2026 (decisiones del usuario): franjas vecinas + factor de edad + hacinamiento en la misma celda (regla de Sugarscape, un agente por celda, sin multiplicador 2) + menores de 12 sin Estima, amigos ni contactos en la fórmula de muerte; antes "bandas_suavizadas" sin factor (lote 21)
            # 26 nov 2026 (decisión del usuario): consumo diario 0.18, calibrado con unos 60 días de supervivencia sin
            # alimento; Seguridad, Social y Estima bajan en la proporción de la pirámide 5:4:3:2 respecto de ese valor
            # ("En esa misma proporción debe disminuir por metabolismo los niveles de los satisfactores respecto del valor
            # de disminución"), es decir 0.144, 0.108 y 0.072 al día.
            disminucion=0.18)
CAMBIOS = {
    "E1": {}, "E2": dict(KillSwitch=True), "E3": dict(ConcentratedResources=True), "E4": dict(ConcentratedStart=True),
    "E5": dict(ConcentratedResources=True, ConcentratedStart=True), "E6": dict(COETANEIDAD_MODO="comoda"),
    "E7": dict(MUERTE_SOLO_ENERGIA=True), "E8": dict(NeedsGrowthFactor=0.0), "E9": dict(NeedsGrowthFactor=0.001),
    # 20261128 (petición del usuario: "escenarios para medir el impacto de variar el tamaño de NeedsGrowthFactor"):
    # la décima parte. Con E8 (0), E1 (0.0001) y E9 (0.001) da cuatro puntos. Mueve todo lo que depende de él a la vez
    # (umbrales, metabolismo, velocidad y desgaste de la memoria), por decisión del usuario.
    "E36": dict(NeedsGrowthFactor=0.00001),
    "E10": dict(RENOVABLE_POR_UNIDAD=True), "E11": dict(DENSIDAD_PENALIZA_SATISFACTORES=False),
    # 20261101 (OFAT nuevo, petición del usuario): dotación inicial de fundadores (E12/E13) y de
    # recién nacidos durante la corrida (E14/E15), tres veces y un tercio de la dote por defecto.
    # Requiere el simulador 20261015 con STOCK_INICIAL_FUNDADORES/STOCK_INICIAL_NACIDOS (añadidos
    # ese mismo día; antes solo existía el primero, fijo en 1.0 en E1-E11).
    "E12": dict(STOCK_INICIAL_FUNDADORES=3.0), "E13": dict(STOCK_INICIAL_FUNDADORES=0.33),
    "E14": dict(STOCK_INICIAL_NACIDOS=3.0), "E15": dict(STOCK_INICIAL_NACIDOS=0.33),
    # 20261125 (petición del usuario): escenarios nuevos; descripción de cada uno en docs/OFAT_tabla_escenarios.md
    "E16": dict(REGLA_PARTO="original"), "E17": dict(TECNOLOGIA_AGENTE_FIJA=True), "E18": dict(TAU_PARCHES_FIJO=True),
    "E19": dict(REGALOS_MENORES_ACTIVOS=False), "E20": dict(TRANSMUTATION_SWITCH=False), "E21": dict(MERCADO_RECARGO=False),
    # 28 nov 2026 (decisión del usuario, "sigue teniendo sentido e23? Me parece que no"): E23 se retira del lote (ver
    # plan_completo); se deja aquí para no mover nada más. Con la amistad por valor, su umbral fijo sería un número arbitrario.
    "E22": dict(ELECCION_COSTO_TOTAL=False), "E23": dict(UMBRAL_AMISTAD_TIPO="fijo"), "E24": dict(RULETA_RUSA_ACTIVA=False),
    "E25": dict(VELOCIDAD_MODO="vejez"), "E26": dict(COETANEIDAD_MODO="bandas_comoda"),
    # 20261126 (decisión del usuario): se QUITA el antiguo E27 (VINCULO_MODO="parentesco", factores fijos
    # 0.2/0.175/0.15/0.1): "la regla con factores fijos no añade valor". El modo sigue en el simulador.
    # 20261126 (peticiones del usuario; el número E27 queda retirado para no confundirlo con el escenario quitado):
    #  E28/E29 "un escenario en que varie la cantidad inicial de renovables ... que debe cruzarse con la tecnología
    #  apagada": mitad y doble de renovables (y de su reposición máxima), con T fijo en 1. Se comparan contra E17
    #  (renovables normales, T fijo). E30 "variando el valor de consumo a 0.1": disminucion (metabolismo, paso y gasto
    #  por recepción) de 0.05 a 0.1. 26 nov 2026: la base pasó a 0.18 y E30 quedó en 0.05 (el consumo anterior).
    "E28": dict(RENOVABLES_FACTOR=0.5, TECNOLOGIA_AGENTE_FIJA=True),
    "E29": dict(RENOVABLES_FACTOR=2.0, TECNOLOGIA_AGENTE_FIJA=True),
    "E30": dict(disminucion=0.05),   # 26 nov 2026: la base pasó a 0.18; E30 conserva el consumo anterior (hambre lenta)
    #  26 nov 2026. E31 (punto 22 del Listado, "añadelo como escenario"): sin extracción cooperativa (cuando varios
    #  extraen del mismo parche el mismo día, nadie saca de más). E32 (punto 23): el hacinamiento no frena la velocidad
    #  (E11 ya apaga la resta de Seguridad y Social; aquí se apaga lo único que quedaba, el freno al movimiento).
    "E31": dict(EXTRACCION_COOPERATIVA=False),
    "E32": dict(DENSITY_SPEED_REDUCTION_MAX=1.0),
    #  27 nov 2026 (decisión del usuario): herencia de umbrales encendida en la línea base; E33 la apaga (umbrales fijos al nacer).
    "E33": dict(HERENCIA_UMBRALES=False),
    #  27 nov 2026 (decisión del usuario, "Los dos escenarios propuestos: sí a todo"): brazos de amistad que la tesis
    #  tenía como trabajo futuro. E34: la amistad se olvida tras 365 días sin reencuentro (plazo fijo) en vez de por
    #  percentil 10 de la población. E35: sin cupo de amigos (Dunbar por deciles); solo se pierden por olvido.
    "E34": dict(AMISTAD_OLVIDO_TIPO="fijo"),
    "E35": dict(CUPO_AMISTAD_ACTIVO=False),
    #  28 nov 2026 (decisión del usuario, "El radio amerita su propio OFAT!" y "Usemos las vecinas de moore, de con
    #  Newman y el que le siga en alcance en vez de los radios"): vecindad en la que dos personas intercambian cualquier
    #  satisfactor, cuentan como juntas y pueden ser pareja. Línea base Moore (8 vecinas). E37: von Neumann (4).
    #  E38: Moore de alcance 2 (24).
    "E37": dict(VECINDAD_INTERCAMBIO="von_neumann"),
    "E38": dict(VECINDAD_INTERCAMBIO="moore2"),
}
INDICE = {e: i + 1 for i, e in enumerate(CAMBIOS)}


def semilla(esc, a_idx, k, duracion=1):
    """Semilla legible T EE AA RR (ver encabezado): duración, escenario, edad inicial, réplica."""
    return duracion * 1_000_000 + int(esc[1:]) * 10_000 + int(EDADES[a_idx]) * 100 + k


def plan_completo():
    """Lista de corridas: dict(bloque, esc, edad, semilla, dias, carpeta)."""
    corridas = []

    def agregar(bloque, esc, edad, sem, dias, sufijo=""):
        corridas.append(dict(bloque=bloque, esc=esc, edad=edad, semilla=sem, dias=dias,
                             carpeta=f"{bloque}/{esc}_edad{edad}_semilla{sem}{sufijo}"))

    # E: largas primero (tardan horas; conviene que arranquen temprano)
    for esc in ("E1", "E7", "E17"):   # 26 nov 2026: E17 agregado (decisión del usuario)
        for k in range(1, 11):
            agregar("E_largas", esc, 12.0, semilla(esc, EDADES.index(12.0), k, duracion=2), 20_000)
    for bloque, escs in (("A_principal", ["E1", "E2", "E3", "E4", "E5", "E6", "E7"]), ("B_OFAT_f", ["E8", "E9", "E36"]),
                         ("C_OFAT_extraccion", ["E10"]), ("F_OFAT_hacinamiento", ["E11"]),
                         ("G_OFAT_fundadores", ["E12", "E13"]), ("H_OFAT_nacidos", ["E14", "E15"]), ("I_OFAT_interruptores", [f"E{i}" for i in range(16, 27) if i != 23]),  # 28 nov: E23 retirado (amistad por valor)
                         ("J_OFAT_recursos_consumo", ["E28", "E29", "E30"]), ("K_OFAT_extraccion_hacinamiento", ["E31", "E32"]), ("L_OFAT_herencia_umbrales", ["E33"]), ("M_OFAT_amistad", ["E34", "E35"]), ("N_OFAT_vecindad", ["E37", "E38"])):
        for esc in escs:
            for a_idx, edad in enumerate(EDADES):
                for k in range(1, REPLICAS + 1):
                    agregar(bloque, esc, edad, semilla(esc, a_idx, k), 3650)
    return corridas


def plan_piloto():
    corridas = []
    for esc in CAMBIOS:
        for sem in (20260730, 42, 999, 13):
            corridas.append(dict(bloque="piloto", esc=esc, edad=12.0, semilla=sem, dias=3650,
                                 carpeta=f"{esc}_edad12.0_semilla{sem}"))
    return corridas


def parametros(esc):
    p = dict(BASE)
    p.update(CAMBIOS[esc])
    return p


def _codigo_congelado(raiz):
    return os.path.join(raiz, "codigo_usado_20261015_MaslowSimulacion_optimizado.py")


def _vivo(pid):
    """¿Sigue vivo ese proceso? (Windows)"""
    r = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True, errors="replace")
    return str(pid) in r.stdout and "python" in r.stdout.lower()


def validar(carpeta):
    """Lista de problemas de una corrida terminada (vacía = limpia)."""
    import glob
    import pandas as pd
    r = json.load(open(os.path.join(carpeta, "resultado.json"), encoding="utf-8"))

    def lee(prefijo, cols):
        a = glob.glob(os.path.join(glob.escape(carpeta), f"{prefijo}_S*.csv"))
        return pd.read_csv(a[0], usecols=cols) if a else pd.DataFrame(columns=cols)
    pr = []
    extinta = r.get("poblacion_final") == 0
    if r.get("ticks_totales") != r["dias"] and not extinta:
        pr.append(f"ticks={r.get('ticks_totales')} de {r['dias']}")
    x = lee("datos_simulacion", ["Tick"])["Tick"]
    if not len(x) or x.duplicated().any() or not x.is_monotonic_increasing:
        pr.append("datos_simulacion vacío o con días repetidos")
    e = lee("exposicion_edad", ["Tick"])["Tick"]
    if len(e) != r.get("ticks_totales") or e.duplicated().any():
        pr.append("exposicion_edad no tiene un renglón por día")
    m = lee("muertes", ["Agente_ID"])["Agente_ID"]
    if len(m) != r.get("muertes_totales") or m.duplicated().any():
        pr.append("muertes repetidas o incompletas")
    if len(lee("censo_final", ["Agente_ID"])) != r.get("poblacion_final"):
        pr.append("censo distinto de la población final")
    if 100 + r["nacimientos_totales"] - r["muertes_totales"] != r["poblacion_final"]:
        pr.append("no cuadra el balance de población")
    return pr


def una_corrida(raiz, c):
    """Ejecuta UNA simulación en este proceso (se invoca con --una desde un subproceso propio)."""
    import importlib.util
    carpeta = os.path.join(raiz, c["carpeta"])
    os.makedirs(carpeta, exist_ok=True)
    os.chdir(carpeta)
    spec = importlib.util.spec_from_file_location(f"ofat_{c['esc']}_{c['edad']}_{c['semilla']}", _codigo_congelado(raiz))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(c["semilla"])
    resumen, _ = mod.run_simulation_optimizada(
        sim_id=1, sim_start_time=f"OFAT_{c['esc']}_edad{c['edad']}_semilla{c['semilla']}", N_AGENTS=100, GridSize=30,
        edad_objetivo=c["edad"], LIMIT_BY_MAX_TICKS=True, MAX_TICKS=c["dias"], FLUSH_CADA_TICKS=500, GenerateGraphs=False,
        FIX_Y_PROTECCION_ACTIVA=False, FIX_AE_MORTALIDAD_LOGISTICA=True, FIX_AF_REPRODUCCION_LOGISTICA=True,
        normalizacion_tipo="percentiles", HAZARD_DISPARO_MODO="directa", **parametros(c["esc"]))
    with open("resultado.json", "w", encoding="utf-8") as f:
        json.dump({"bloque": c["bloque"], "escenario": c["esc"], "edad": c["edad"], "semilla": c["semilla"], "dias": c["dias"],
                   "parametros_escenario": parametros(c["esc"]), **resumen}, f, indent=2, default=str)
    print(f"RESULTADO {c['carpeta']} :: ticks={resumen['ticks_totales']} pob_final={resumen['poblacion_final']}")


def lanzar_proceso(raiz, c, log_csv):
    carpeta = os.path.join(raiz, c["carpeta"])
    if os.path.exists(os.path.join(carpeta, "resultado.json")):
        return c["carpeta"], "ya_existe", 0.0
    if shutil.disk_usage(raiz).free < GB_MINIMOS * 1e9:
        return c["carpeta"], "SIN_ESPACIO", 0.0
    lock = os.path.join(carpeta, ".lock")
    if os.path.exists(carpeta):
        try:
            pid = int(open(lock).read() or 0)
        except (OSError, ValueError):
            pid = 0
        if pid and _vivo(pid):
            return c["carpeta"], "en_curso", 0.0
        ap = os.path.join(raiz, "_interrumpidas", c["carpeta"].replace("/", "__") + time.strftime("_%Y%m%d%H%M%S"))
        os.makedirs(os.path.dirname(ap), exist_ok=True)
        try:
            os.replace(carpeta, ap)
        except OSError:      # otro proceso aún tiene archivos abiertos ahí
            return c["carpeta"], "en_curso", 0.0
    os.makedirs(carpeta)
    with open(lock, "x") as f:
        f.write(str(os.getpid()))
    t0 = time.time()
    r = subprocess.run([PY, "-I", "-X", "utf8", os.path.abspath(__file__), "--una", raiz, json.dumps(c)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    seg = time.time() - t0
    try:
        os.remove(lock)
    except OSError:
        pass
    estado = "ok" if (r.returncode == 0 and os.path.exists(os.path.join(carpeta, "resultado.json"))) else f"ERROR({r.returncode})"
    if estado == "ok":
        try:
            pr = validar(carpeta)
        except Exception as ex:
            pr = [f"no se pudo validar: {ex}"]
        if pr:
            estado = "INVALIDA"
            with open(os.path.join(carpeta, "problemas.txt"), "w", encoding="utf-8") as f:
                f.write("\n".join(pr))
            os.replace(os.path.join(carpeta, "resultado.json"), os.path.join(carpeta, "resultado_INVALIDO.json"))
    else:
        with open(os.path.join(carpeta, "error.txt"), "w", encoding="utf-8") as f:
            f.write((r.stderr or "")[-4000:])
    with open(log_csv, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([time.strftime("%Y-%m-%d %H:%M:%S"), c["carpeta"], estado, f"{seg:.0f}"])
    return c["carpeta"], estado, seg


def ejecutar(raiz, corridas, trabajadores, largas=0):
    """
    Dos grupos de trabajadores a la vez: `largas` para las corridas de más de 3,650 días y `trabajadores - largas` para las
    cortas. Así las 20 corridas largas (horas cada una) no ocupan todos los puestos y bloquean a las cortas.
    """
    os.makedirs(raiz, exist_ok=True)
    codigo = _codigo_congelado(raiz)
    if not os.path.exists(codigo):
        shutil.copy2(SIM, codigo)
    elif open(codigo, "rb").read() != open(SIM, "rb").read():
        sys.exit(f"ALTO: el simulador vigente no es el congelado en {codigo}. Un lote no puede mezclar versiones; use otra --raiz.")
    candado = os.path.join(raiz, ".lanzador.lock")
    if os.path.exists(candado):
        try:
            pid = int(open(candado).read() or 0)
        except ValueError:
            pid = 0
        if pid and _vivo(pid):
            sys.exit(f"ALTO: ya hay un lanzador activo en esta carpeta (proceso {pid}).")
    with open(candado, "w") as f:
        f.write(str(os.getpid()))
    log_csv = os.path.join(raiz, "lanzador_log.csv")
    pendientes = [c for c in corridas if not os.path.exists(os.path.join(raiz, c["carpeta"], "resultado.json"))]
    p_largas = [c for c in pendientes if c["dias"] > 3650]
    p_cortas = [c for c in pendientes if c["dias"] <= 3650]
    if not p_largas:
        largas = 0
    n_cortas = max(1, trabajadores - largas) if p_cortas else 0
    print(f"{len(corridas)} corridas en el plan; {len(corridas) - len(pendientes)} ya existen; {len(pendientes)} por correr: "
          f"{len(p_cortas)} cortas con {n_cortas} trabajadores y {len(p_largas)} largas con {largas} trabajadores.")
    t0 = time.time()
    hechas = errores = 0
    ex1 = ThreadPoolExecutor(max_workers=max(1, largas))
    ex2 = ThreadPoolExecutor(max_workers=max(1, n_cortas))
    try:
        futs = [ex1.submit(lanzar_proceso, raiz, c, log_csv) for c in p_largas] + \
               [ex2.submit(lanzar_proceso, raiz, c, log_csv) for c in p_cortas]
        for fut in as_completed(futs):
            nombre, estado, seg = fut.result()
            hechas += 1
            if estado != "ok":
                errores += 1
                print(f"  !! {nombre}: {estado}", flush=True)
            if hechas % 20 == 0 or hechas == len(pendientes):
                print(f"  [{time.strftime('%H:%M:%S')}] {hechas}/{len(pendientes)} terminadas, {errores} con error, "
                      f"{(time.time() - t0) / 60:.0f} min transcurridos", flush=True)
    except KeyboardInterrupt:
        print("Interrumpido: lo ya terminado se conserva; vuelve a lanzar para reanudar (los intentos a medias se apartan solos).")
    finally:
        ex1.shutdown(wait=False, cancel_futures=True)
        ex2.shutdown(wait=False, cancel_futures=True)
        try:
            os.remove(candado)
        except OSError:
            pass
    print("Fin.", f"{errores} errores." if errores else "Sin errores.")


def _carpetas_reales(raiz):
    """{bloque interno: carpeta real}. 20261119: las carpetas de bloque se renombraron después del
    lote ('A_principal' -> 'A_E1-E7_principal', etc.); el bloque interno sigue en resultado.json.
    Se omiten carpetas que empiezan con '_' (derivadas o copias)."""
    import glob
    mapa = {}
    if not os.path.isdir(raiz):
        return mapa
    for d in os.listdir(raiz):
        c = os.path.join(raiz, d)
        if d.startswith("_") or not os.path.isdir(c):
            continue
        for rj in glob.glob(os.path.join(c, "*", "resultado.json")):
            try:
                b = json.load(open(rj, encoding="utf-8")).get("bloque")
            except Exception:
                continue
            if b:
                mapa[b] = d
                break
    return mapa


def verificar(raiz, corridas):
    import glob
    faltan, incompletas = [], []
    reales = _carpetas_reales(raiz)
    for c in corridas:
        bloque, resto = c["carpeta"].split("/", 1)
        carpeta = os.path.join(raiz, reales.get(bloque, bloque), resto)
        rj = os.path.join(carpeta, "resultado.json")
        if not os.path.exists(rj):
            faltan.append(c["carpeta"])
            continue
        try:
            r = json.load(open(rj, encoding="utf-8"))
            n = len(os.listdir(carpeta))
            problemas = []
            if r.get("ticks_totales") != c["dias"]:
                problemas.append(f"ticks={r.get('ticks_totales')} (esperados {c['dias']})")
            if n < ARCHIVOS_MIN:
                problemas.append(f"{n} archivos (mínimo {ARCHIVOS_MIN})")
            datos = glob.glob(os.path.join(carpeta, "datos_simulacion_*.csv"))
            if datos:
                import pandas as pd
                x = pd.read_csv(datos[0], usecols=["Tick"])
                if x["Tick"].duplicated().any() or not x["Tick"].is_monotonic_increasing:
                    problemas.append("ticks duplicados o no crecientes (¿proceso clonado?)")
            if problemas:
                incompletas.append((c["carpeta"], "; ".join(problemas)))
        except Exception as e:
            incompletas.append((c["carpeta"], f"no se pudo leer: {e}"))
    print(f"Plan: {len(corridas)} | completas y válidas: {len(corridas) - len(faltan) - len(incompletas)} | faltan: {len(faltan)} | con problemas: {len(incompletas)}")
    for f in faltan[:20]:
        print("  falta:", f)
    for f, p in incompletas[:20]:
        print("  problema:", f, "->", p)
    return not faltan and not incompletas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--piloto", action="store_true")
    ap.add_argument("--lanzar", action="store_true")
    ap.add_argument("--verificar", action="store_true")
    ap.add_argument("--trabajadores", type=int, default=15, help="procesos simultáneos en total (cortas + largas)")
    ap.add_argument("--largas", type=int, default=5, help="de esos, los dedicados a las corridas de 20,000 días")
    ap.add_argument("--raiz", type=str, default=None, help="carpeta del lote (obligatoria para --lanzar)")
    ap.add_argument("--bloques", type=str, default=None, help="p. ej. A,B,C,D,E,F (por defecto todos)")
    ap.add_argument("--una", nargs=2, metavar=("RAIZ", "JSON"), help=argparse.SUPPRESS)
    a = ap.parse_args()

    if a.una:
        una_corrida(a.una[0], json.loads(a.una[1]))
        return

    corridas = plan_piloto() if a.piloto else plan_completo()
    raiz = os.path.abspath(a.raiz) if a.raiz else (RAIZ_PILOTO if a.piloto else RAIZ_OFAT)
    if (a.lanzar or a.piloto) and not a.raiz:
        sys.exit("Indique --raiz con la carpeta nueva del lote: la del lote viejo no se toca.")
    if a.bloques and not a.piloto:
        letras = {b.strip().upper() for b in a.bloques.split(",")}
        corridas = [c for c in corridas if c["bloque"][0] in letras]

    if a.plan or not (a.lanzar or a.verificar or a.piloto):
        por_bloque = {}
        for c in corridas:
            por_bloque[c["bloque"]] = por_bloque.get(c["bloque"], 0) + 1
        sem = [(c["semilla"], c["esc"], c["edad"], c["carpeta"]) for c in corridas if "repro" not in c["carpeta"]]
        unicas = len({s[0] for s in sem}) == len(sem)
        print("Bloques:", por_bloque, "| total:", len(corridas))
        print("Semillas únicas entre corridas distintas:", "SÍ" if unicas else "NO")
        largas = sum(1 for c in corridas if c["dias"] > 3650)
        cortas = len(corridas) - largas
        n_c = max(1, a.trabajadores - a.largas)
        print(f"Estimación (con el rendimiento medido en el piloto): {cortas} cortas x {MIN_POR_CORRIDA} min-proceso / {n_c} trabajadores "
              f"≈ {cortas * MIN_POR_CORRIDA / n_c / 60:.0f} h; las {largas} de 20,000 días (≈ 6-8 h cada una, con {a.largas} a la vez) "
              f"≈ {largas / max(1, a.largas) * 7:.0f} h. El lote termina cuando acaba lo más lento.")
        print("Carpeta de salida:", raiz)
        for c in corridas[:3]:
            print("  ej.:", c["carpeta"], f"| {c['dias']} días | semilla {c['semilla']}")
        return
    if a.verificar:
        ok = verificar(raiz, corridas)
        sys.exit(0 if ok else 1)
    if a.piloto or a.lanzar:
        ejecutar(raiz, corridas, a.trabajadores, 0 if a.piloto else a.largas)


if __name__ == "__main__":
    main()
