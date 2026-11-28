"""
PILOTO 18 (27 nov 2026). Brazos de amistad (decisión del usuario, "Los dos escenarios propuestos: sí a todo"):
  E34 = olvido de la amistad a plazo fijo (365 días sin reencuentro), E35 = sin cupo de amigos.
Además la gracia de amistad quedó fija en 365 días para todas las corridas (antes max(90, 10 % de la duración)).
En corridas de 10 años la gracia ya era 365, así que E1 debe salir IDÉNTICO al E1 del piloto 17 (mismas semillas):
es la prueba de que el cambio de la gracia no movió las corridas cortas.
10 años, edad 12, réplicas 91 y 92.

  python piloto_18_amistad.py --lanzar [--trabajadores 6]
"""
import argparse, json, os, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
import OFAT_lanzador_1547 as lote
import piloto_20000_coetaneidad_ponderada as base

RAIZ = os.path.join(lote.R, "resultados_simulacion", "18_piloto_amistad")
COPIA = os.path.join(RAIZ, "_codigo", "20261015_MaslowSimulacion_optimizado.py")
base.RAIZ, base.COPIA = RAIZ, COPIA
BRAZOS = (("E1", 12.0), ("E34", 12.0), ("E35", 12.0))


def plan():
    c = []
    for esc, edad in BRAZOS:
        for k in (91, 92):
            s = lote.semilla(esc, lote.EDADES.index(edad), k)
            c.append(dict(esc=esc, edad=edad, semilla=s, dias=3650, carpeta=f"{esc}_edad{edad}_semilla{s}"))
    return c


def una(c):
    import importlib.util, random
    carpeta = os.path.join(RAIZ, c["carpeta"])
    os.makedirs(carpeta, exist_ok=False)
    os.chdir(carpeta)
    spec = importlib.util.spec_from_file_location("sim_piloto", COPIA)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(c["semilla"])
    par = lote.parametros(c["esc"])
    res, _ = mod.run_simulation_optimizada(
        sim_id=1, sim_start_time=f"OFAT_{c['esc']}_edad{c['edad']}_semilla{c['semilla']}", N_AGENTS=100, GridSize=30,
        edad_objetivo=c["edad"], LIMIT_BY_MAX_TICKS=True, MAX_TICKS=c["dias"], FLUSH_CADA_TICKS=500, GenerateGraphs=False,
        FIX_Y_PROTECCION_ACTIVA=False, FIX_AE_MORTALIDAD_LOGISTICA=True, FIX_AF_REPRODUCCION_LOGISTICA=True,
        normalizacion_tipo="percentiles", HAZARD_DISPARO_MODO="directa", **par)
    with open("resultado.json", "w", encoding="utf-8") as f:
        json.dump({"bloque": "piloto_18_amistad", "escenario": c["esc"],
                   **{k: c[k] for k in ("edad", "semilla", "dias")}, "parametros_escenario": par, **res},
                  f, indent=2, default=str)


base.una = una
base.__file__ = os.path.abspath(__file__)

if __name__ == "__main__":
    import shutil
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
    for c in p:
        print("  ", c["carpeta"])
    if a.lanzar:
        if not os.path.exists(COPIA):
            os.makedirs(os.path.dirname(COPIA), exist_ok=True)
            shutil.copy2(lote.SIM, COPIA)
        with ThreadPoolExecutor(a.trabajadores) as ex:
            for f in as_completed([ex.submit(base.proceso, c) for c in p]):
                print(*f.result(), flush=True)
