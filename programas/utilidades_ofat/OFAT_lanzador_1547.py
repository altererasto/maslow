"""
OFAT_lanzador_1547.py -- lanzador de las 1,547 simulaciones del diseño definitivo con PENALIZACIÓN POR HACINAMIENTO (15 oct 2026).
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

BLOQUES (suman 1,547):
  A  principal            E1-E7  x 3 edades x 45 réplicas              = 945   (3,650 días)
  B  OFAT de f            E8, E9 x 3 edades x 45 réplicas              = 270   (3,650 días)
  C  OFAT de extracción   E10    x 3 edades x 45 réplicas              = 135   (3,650 días)
  F  OFAT de hacinamiento E11    x 3 edades x 45 réplicas              = 135   (3,650 días)
  D  reproducibilidad     las 21 combinaciones E1-E7 x 3 edades, misma semilla (k = 1), 2 repeticiones más = 42
  E  corridas largas      E1 y E7, edad 12, 10 semillas cada uno       = 20    (20,000 días)

SEMILLAS ÚNICAS:  1_000_000 + 10_000*e + 1_000*a + k   (e = 1..11 escenario, a = 0..2 edad, k = 1..45 réplica);
corridas largas:  2_000_000 + 10_000*e + k.   Las semillas de E1-E10 son las mismas del lote interrumpido. Cada simulación corre
en su PROPIO proceso (evita el caché del vector de edades entre semillas) y la reanudación es segura: se omite toda carpeta que ya
tenga resultado.json.

USO
  python OFAT_lanzador_1547.py --plan                       cuenta, verifica semillas únicas y estima el tiempo
  python OFAT_lanzador_1547.py --piloto [--trabajadores N]  4 semillas x 11 escenarios, edad 12, 3,650 días (44 corridas)
  python OFAT_lanzador_1547.py --lanzar [--trabajadores N] [--bloques A,B,C,D,E,F]
  python OFAT_lanzador_1547.py --verificar [--piloto]       qué corridas faltan o están incompletas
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
RAIZ_OFAT = R + r"\resultados_simulacion\06_OFAT_definitivo_con_penalizacion_hacinamiento"
RAIZ_PILOTO = R + r"\resultados_simulacion\04_piloto_15_oct\20261015_piloto_escenarios_con_hacinamiento"
EDADES = [12.0, 33.5, 55.0]
REPLICAS = 45
MIN_POR_CORRIDA = 8.0          # minutos-proceso por corrida de 3,650 días con 14 en paralelo (piloto del 15 oct: 40 corridas en 23 min)
ARCHIVOS_MIN = 30              # archivos esperados por corrida

BASE = dict(KillSwitch=False, ConcentratedResources=False, ConcentratedStart=False,
            COETANEIDAD_MODO="bandas_comoda", MUERTE_SOLO_ENERGIA=False)
CAMBIOS = {
    "E1": {}, "E2": dict(KillSwitch=True), "E3": dict(ConcentratedResources=True), "E4": dict(ConcentratedStart=True),
    "E5": dict(ConcentratedResources=True, ConcentratedStart=True), "E6": dict(COETANEIDAD_MODO="comoda"),
    "E7": dict(MUERTE_SOLO_ENERGIA=True), "E8": dict(NeedsGrowthFactor=0.0), "E9": dict(NeedsGrowthFactor=0.001),
    "E10": dict(RENOVABLE_POR_UNIDAD=True), "E11": dict(DENSIDAD_PENALIZA_SATISFACTORES=False),
    # 20261101 (OFAT nuevo, petición del usuario): dotación inicial de fundadores (E12/E13) y de
    # recién nacidos durante la corrida (E14/E15), tres veces y un tercio de la dote por defecto.
    # Requiere el simulador 20261015 con STOCK_INICIAL_FUNDADORES/STOCK_INICIAL_NACIDOS (añadidos
    # ese mismo día; antes solo existía el primero, fijo en 1.0 en E1-E11).
    "E12": dict(STOCK_INICIAL_FUNDADORES=3.0), "E13": dict(STOCK_INICIAL_FUNDADORES=0.33),
    "E14": dict(STOCK_INICIAL_NACIDOS=3.0), "E15": dict(STOCK_INICIAL_NACIDOS=0.33),
}
INDICE = {e: i + 1 for i, e in enumerate(CAMBIOS)}


def semilla(esc, a_idx, k):
    return 1_000_000 + 10_000 * INDICE[esc] + 1_000 * a_idx + k


def plan_completo():
    """Lista de corridas: dict(bloque, esc, edad, semilla, dias, carpeta)."""
    corridas = []

    def agregar(bloque, esc, edad, sem, dias, sufijo=""):
        corridas.append(dict(bloque=bloque, esc=esc, edad=edad, semilla=sem, dias=dias,
                             carpeta=f"{bloque}/{esc}_edad{edad}_semilla{sem}{sufijo}"))

    # E: largas primero (tardan horas; conviene que arranquen temprano)
    for esc in ("E1", "E7"):
        for k in range(1, 11):
            agregar("E_largas", esc, 12.0, 2_000_000 + 10_000 * INDICE[esc] + k, 20_000)
    for bloque, escs in (("A_principal", ["E1", "E2", "E3", "E4", "E5", "E6", "E7"]), ("B_OFAT_f", ["E8", "E9"]),
                         ("C_OFAT_extraccion", ["E10"]), ("F_OFAT_hacinamiento", ["E11"]),
                         ("G_OFAT_fundadores", ["E12", "E13"]), ("H_OFAT_nacidos", ["E14", "E15"])):
        for esc in escs:
            for a_idx, edad in enumerate(EDADES):
                for k in range(1, REPLICAS + 1):
                    agregar(bloque, esc, edad, semilla(esc, a_idx, k), 3650)
    for esc in ("E1", "E2", "E3", "E4", "E5", "E6", "E7"):
        for a_idx, edad in enumerate(EDADES):
            for rep in (2, 3):
                agregar("D_reproducibilidad", esc, edad, semilla(esc, a_idx, 1), 3650, sufijo=f"_repro{rep}")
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


def una_corrida(raiz, c):
    """Ejecuta UNA simulación en este proceso (se invoca con --una desde un subproceso propio)."""
    import importlib.util
    carpeta = os.path.join(raiz, c["carpeta"])
    os.makedirs(carpeta, exist_ok=True)
    os.chdir(carpeta)
    spec = importlib.util.spec_from_file_location(f"ofat_{c['esc']}_{c['edad']}_{c['semilla']}", SIM)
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
    os.makedirs(carpeta, exist_ok=True)
    lock = os.path.join(carpeta, ".lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
    except FileExistsError:
        return c["carpeta"], "en_curso_o_interrumpida (borrar .lock para reintentar)", 0.0
    t0 = time.time()
    r = subprocess.run([PY, "-I", os.path.abspath(__file__), "--una", raiz, json.dumps(c)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    seg = time.time() - t0
    try:
        os.remove(lock)
    except OSError:
        pass
    estado = "ok" if (r.returncode == 0 and os.path.exists(os.path.join(carpeta, "resultado.json"))) else f"ERROR({r.returncode})"
    if estado != "ok":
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
    codigo = os.path.join(raiz, "codigo_usado_20261015_MaslowSimulacion_optimizado.py")
    if not os.path.exists(codigo):
        shutil.copy2(SIM, codigo)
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
        print("Interrumpido: lo ya terminado se conserva; vuelve a lanzar para reanudar (borra los .lock huérfanos).")
    finally:
        ex1.shutdown(wait=False, cancel_futures=True)
        ex2.shutdown(wait=False, cancel_futures=True)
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
    ap.add_argument("--bloques", type=str, default=None, help="p. ej. A,B,C,D,E,F (por defecto todos)")
    ap.add_argument("--una", nargs=2, metavar=("RAIZ", "JSON"), help=argparse.SUPPRESS)
    a = ap.parse_args()

    if a.una:
        una_corrida(a.una[0], json.loads(a.una[1]))
        return

    corridas = plan_piloto() if a.piloto else plan_completo()
    raiz = RAIZ_PILOTO if a.piloto else RAIZ_OFAT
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
