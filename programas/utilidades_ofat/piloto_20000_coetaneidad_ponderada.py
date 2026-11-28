"""
PILOTO (25 nov 2026, aprobado por el usuario): ¿la línea base nueva aguanta 20,000 días (unos 55 años)?

Línea base nueva = E1 del lanzador OFAT_lanzador_1547.py: dote, velocidad que baja desde los 33.5 años sin piso y factor
de vínculo emergente. Se comparan dos modos de coetaneidad (con quién se compara cada persona para su riesgo de morir y
de reproducirse):
  bandas_suavizadas     grupos de edad suavizados; elige la referencia más fácil de superar
  ponderado_suavizadas  grupos de edad suavizados; promedia las tres referencias pesando cada una por cuántas personas
                        tiene detrás (modo nuevo, pedido por el usuario)
3 semillas x 2 modos, edad inicial 12, 20,000 días = 6 corridas. Cada una en su proceso y en una carpeta que no existía;
el simulador se congela en _codigo/ al lanzar. Al terminar cada corrida se valida con OFAT_lanzador_1547.validar.

  python piloto_20000_coetaneidad_ponderada.py --lanzar [--trabajadores 6]
"""
import argparse, csv, json, os, random, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
import OFAT_lanzador_1547 as lote

RAIZ = os.path.join(lote.R, "resultados_simulacion", "09_piloto_20000_linea_base_nueva")
COPIA = os.path.join(RAIZ, "_codigo", "20261015_MaslowSimulacion_optimizado.py")
MODOS = ("bandas_suavizadas", "ponderado_suavizadas")
DIAS = 20_000


def plan():
    c = []
    for k in range(1, 4):
        for modo in MODOS:
            s = 2_090_000 + k
            c.append(dict(modo=modo, edad=12.0, semilla=s, dias=DIAS, carpeta=f"{modo}/E1_edad12.0_semilla{s}"))
    return c


def una(c):
    import importlib.util
    carpeta = os.path.join(RAIZ, c["carpeta"])
    os.makedirs(carpeta, exist_ok=False)      # nunca escribir sobre un intento anterior
    os.chdir(carpeta)
    spec = importlib.util.spec_from_file_location("sim_piloto", COPIA)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(c["semilla"])
    par = dict(lote.parametros("E1"), COETANEIDAD_MODO=c["modo"])
    res, _ = mod.run_simulation_optimizada(
        sim_id=1, sim_start_time=f"OFAT_E1_edad{c['edad']}_semilla{c['semilla']}", N_AGENTS=100, GridSize=30,
        edad_objetivo=c["edad"], LIMIT_BY_MAX_TICKS=True, MAX_TICKS=c["dias"], FLUSH_CADA_TICKS=500, GenerateGraphs=False,
        FIX_Y_PROTECCION_ACTIVA=False, FIX_AE_MORTALIDAD_LOGISTICA=True, FIX_AF_REPRODUCCION_LOGISTICA=True,
        normalizacion_tipo="percentiles", HAZARD_DISPARO_MODO="directa", **par)
    with open("resultado.json", "w", encoding="utf-8") as f:
        json.dump({"bloque": "piloto_20000", "escenario": "E1", **{k: c[k] for k in ("modo", "edad", "semilla", "dias")},
                   "parametros_escenario": par, **res}, f, indent=2, default=str)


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
    estado = "ok" if ok else f"ERROR({r.returncode})"
    if not ok:
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "error.txt"), "w", encoding="utf-8").write((r.stderr or "")[-4000:])
    else:
        pr = lote.validar(d)
        if pr:
            estado = "INVALIDA: " + "; ".join(pr)
            os.replace(os.path.join(d, "resultado.json"), os.path.join(d, "resultado_INVALIDO.json"))
    with open(os.path.join(RAIZ, "piloto_log.csv"), "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([time.strftime("%Y-%m-%d %H:%M:%S"), c["carpeta"], estado, round(time.time() - t)])
    return c["carpeta"], estado, round(time.time() - t)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lanzar", action="store_true")
    ap.add_argument("--trabajadores", type=int, default=6)
    ap.add_argument("--una")
    a = ap.parse_args()
    if a.una:
        una(json.loads(a.una))
        sys.exit(0)
    p = plan()
    print(len(p), "corridas en", RAIZ)
    if a.lanzar:
        if not os.path.exists(COPIA):
            os.makedirs(os.path.dirname(COPIA), exist_ok=True)
            shutil.copy2(lote.SIM, COPIA)
        elif open(COPIA, "rb").read() != open(lote.SIM, "rb").read():
            sys.exit("El simulador cambió desde que se congeló la copia de este piloto: revisar antes de seguir.")
        with ThreadPoolExecutor(a.trabajadores) as ex:
            for f in as_completed([ex.submit(proceso, c) for c in p]):
                print(*f.result(), flush=True)
