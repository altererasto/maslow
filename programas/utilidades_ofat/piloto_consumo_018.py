"""
PILOTO 11 (26 nov 2026, aprobado por el usuario: "Sí, lánzalo"). ¿Con un consumo diario (disminucion) de 0.18 muere de
hambre la gente, quién muere y aguanta la población 10 años?

0.18 sale de la calibración a unos 60 días sin comer: con 0.18 el gasto medido es 0.323 al día y una persona en su umbral
de Energía (unas 20 unidades) muere en 20 ÷ 0.323 ≈ 62 días. En una prueba de un año solo murieron de hambre bebés.
Brazos (edad inicial 12, 2 semillas cada uno, 3,650 días):
  E1_0.05   línea base con el consumo actual (control)
  E1_0.18   línea base con consumo 0.18
  E17_0.18  tecnología apagada, consumo 0.18
  E28_0.18  mitad de renovables y tecnología apagada, consumo 0.18
Semillas legibles T EE AA RR como en el lote, con réplicas 91 y 92 (para no chocar con las del lote).
Cada corrida en su proceso y en una carpeta que no existía; el simulador se congela en _codigo/.

  python piloto_consumo_018.py --lanzar [--trabajadores 8]
"""
import argparse, json, os, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
import OFAT_lanzador_1547 as lote
import piloto_20000_coetaneidad_ponderada as base

RAIZ = os.path.join(lote.R, "resultados_simulacion", "11_piloto_consumo_018")
COPIA = os.path.join(RAIZ, "_codigo", "20261015_MaslowSimulacion_optimizado.py")
base.RAIZ, base.COPIA = RAIZ, COPIA
BRAZOS = (("E1", 0.05), ("E1", 0.18), ("E17", 0.18), ("E28", 0.18))


def plan():
    c = []
    for esc, dism in BRAZOS:
        for k in (91, 92):
            s = lote.semilla(esc, lote.EDADES.index(12.0), k)
            c.append(dict(esc=esc, dism=dism, edad=12.0, semilla=s, dias=3650,
                          carpeta=f"consumo_{dism}/{esc}_edad12.0_semilla{s}"))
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
    par = dict(lote.parametros(c["esc"]), disminucion=c["dism"])
    res, _ = mod.run_simulation_optimizada(
        sim_id=1, sim_start_time=f"OFAT_{c['esc']}_edad{c['edad']}_semilla{c['semilla']}", N_AGENTS=100, GridSize=30,
        edad_objetivo=c["edad"], LIMIT_BY_MAX_TICKS=True, MAX_TICKS=c["dias"], FLUSH_CADA_TICKS=500, GenerateGraphs=False,
        FIX_Y_PROTECCION_ACTIVA=False, FIX_AE_MORTALIDAD_LOGISTICA=True, FIX_AF_REPRODUCCION_LOGISTICA=True,
        normalizacion_tipo="percentiles", HAZARD_DISPARO_MODO="directa", **par)
    with open("resultado.json", "w", encoding="utf-8") as f:
        json.dump({"bloque": "piloto_consumo_018", "escenario": c["esc"],
                   **{k: c[k] for k in ("dism", "edad", "semilla", "dias")}, "parametros_escenario": par, **res},
                  f, indent=2, default=str)


base.una = una
base.__file__ = os.path.abspath(__file__)

if __name__ == "__main__":
    import shutil
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lanzar", action="store_true")
    ap.add_argument("--trabajadores", type=int, default=8)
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
