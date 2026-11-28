"""
PILOTO (24 nov 2026, petición del usuario): ¿la regla de la dote permite dejar bandas_comoda?
Todo con el simulador corregido (REV-1 a REV-7). Cada corrida en su proceso y en una carpeta que no existía.

  Largas (18): E1, edad inicial 12, 10,000 días, 3 semillas x {bandas_comoda, bandas_suavizadas,
               promedio_suavizadas} x {regla original del parto, dote}. Las 12 pedidas son las de los dos modos
               nuevos; las 6 de bandas_comoda se repiten porque las anteriores usaron el código sin corregir.
  Cortas (18): E1, bandas_comoda, 3 edades x 3 semillas x {original, dote}, 3,650 días, mismas semillas que
               control y C del piloto 07: miden cuánto cambian los resultados por las correcciones.

  python piloto_coetaneidad.py --lanzar --filtro largas|cortas [--trabajadores 7]
"""
import argparse, csv, json, os, random, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
import OFAT_lanzador_1547 as lote
import piloto_parto_verifica_pago as pp

RAIZ = os.path.join(lote.R, "resultados_simulacion", "08_piloto_coetaneidad_codigo_corregido")
COPIA = os.path.join(RAIZ, "_codigo", "simulador_corregido_con_dote.py")
REGLAS = {"original": "control", "dote": "C"}


def plan(filtro):
    c = []
    if filtro == "largas":
        for k in range(1, 4):
            for modo in ("promedio_suavizadas", "bandas_suavizadas", "bandas_comoda"):
                for r in REGLAS:
                    c.append(dict(modo=modo, regla=r, edad=12.0, semilla=2_010_000 + k, dias=10_000))
    else:
        for k in range(1, 4):
            for a, e in enumerate(lote.EDADES):
                for r in REGLAS:
                    c.append(dict(modo="bandas_comoda", regla=r, edad=e, semilla=lote.semilla("E1", a, k), dias=3650))
    for x in c:
        x["carpeta"] = f"{filtro}/{x['modo']}_{x['regla']}/E1_edad{x['edad']}_semilla{x['semilla']}"
    return c


def una(c):
    import importlib.util
    carpeta = os.path.join(RAIZ, c["carpeta"])
    os.makedirs(carpeta, exist_ok=False)      # nunca escribir sobre un intento anterior
    os.chdir(carpeta)
    spec = importlib.util.spec_from_file_location("sim_piloto", COPIA)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.PARTO_MODO = REGLAS[c["regla"]]
    random.seed(c["semilla"])
    par = dict(lote.parametros("E1"), COETANEIDAD_MODO=c["modo"])
    res, _ = mod.run_simulation_optimizada(
        sim_id=1, sim_start_time=f"OFAT_E1_edad{c['edad']}_semilla{c['semilla']}", N_AGENTS=100, GridSize=30,
        edad_objetivo=c["edad"], LIMIT_BY_MAX_TICKS=True, MAX_TICKS=c["dias"], FLUSH_CADA_TICKS=500, GenerateGraphs=False,
        FIX_Y_PROTECCION_ACTIVA=False, FIX_AE_MORTALIDAD_LOGISTICA=True, FIX_AF_REPRODUCCION_LOGISTICA=True,
        normalizacion_tipo="percentiles", HAZARD_DISPARO_MODO="directa", **par)
    with open("resultado.json", "w", encoding="utf-8") as f:
        json.dump({"bloque": "piloto_coetaneidad", "escenario": "E1", **{k: c[k] for k in ("modo", "regla", "edad", "semilla", "dias")}, **res},
                  f, indent=2, default=str)
    if mod.PARTO_LOG:
        with open("partos_dote.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow("Tick,Padre,Orden,E_antes,Dote_E,E_despues,S_antes,Dote_S,S_despues,E_hijo,S_hijo,Umbral_E".split(","))
            w.writerows(mod.PARTO_LOG)


def proceso(c):
    d = os.path.join(RAIZ, c["carpeta"])
    if os.path.exists(os.path.join(d, "resultado.json")):
        return c["carpeta"], "ya_existe", 0
    if os.path.exists(d):                     # intento interrumpido: se aparta, no se borra
        ap = os.path.join(RAIZ, "_interrumpidas", c["carpeta"].replace("/", "__") + time.strftime("_%Y%m%d%H%M%S"))
        os.makedirs(os.path.dirname(ap), exist_ok=True)
        os.replace(d, ap)
    t = time.time()
    r = subprocess.run([lote.PY, os.path.abspath(__file__), "--una", json.dumps(c)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    ok = r.returncode == 0 and os.path.exists(os.path.join(d, "resultado.json"))
    if not ok:
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "error.txt"), "w", encoding="utf-8").write((r.stderr or "")[-4000:])
    with open(os.path.join(RAIZ, "piloto_log.csv"), "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([time.strftime("%Y-%m-%d %H:%M:%S"), c["carpeta"], "ok" if ok else f"ERROR({r.returncode})", round(time.time() - t)])
    return c["carpeta"], "ok" if ok else "ERROR", round(time.time() - t)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lanzar", action="store_true")
    ap.add_argument("--filtro", default="largas", choices=("largas", "cortas"))
    ap.add_argument("--trabajadores", type=int, default=7)
    ap.add_argument("--una")
    a = ap.parse_args()
    if a.una:
        una(json.loads(a.una))
        sys.exit(0)
    p = plan(a.filtro)
    print(len(p), "corridas")
    if a.lanzar:
        if not os.path.exists(COPIA):
            pp.COPIA_DOTE = COPIA
            pp.crear_copia_dote()
        with ThreadPoolExecutor(a.trabajadores) as ex:
            for f in as_completed([ex.submit(proceso, c) for c in p]):
                print(*f.result(), flush=True)
