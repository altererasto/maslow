"""
PILOTO 10 (26 nov 2026). Pregunta del usuario: con la tecnología apagada, ¿la población muere de hambre y deja de crecer?

En el piloto 09 (línea base, modo bandas_suavizadas) nadie murió de hambre: la Energía que da cada unidad de renovable
(T) creció de 1 a más de 25 y la capacidad del mundo creció con ella. Aquí se repiten exactamente esas 3 corridas
(mismas semillas, mismo código congelado del piloto 09) con E17: T se queda en 1 para todos.
3 semillas, edad inicial 12, 20,000 días. Cada corrida en su proceso y en una carpeta que no existía.

  python piloto_20000_sin_tecnologia.py --lanzar [--trabajadores 3]
"""
import argparse, json, os, shutil, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
import OFAT_lanzador_1547 as lote
import piloto_20000_coetaneidad_ponderada as base

RAIZ = os.path.join(lote.R, "resultados_simulacion", "10_piloto_20000_sin_tecnologia")
COPIA_09 = base.COPIA
COPIA = os.path.join(RAIZ, "_codigo", "20261015_MaslowSimulacion_optimizado.py")
base.RAIZ, base.COPIA = RAIZ, COPIA


def plan():
    return [dict(modo="bandas_suavizadas", edad=12.0, semilla=2_090_000 + k, dias=base.DIAS,
                 carpeta=f"bandas_suavizadas/E17_edad12.0_semilla{2_090_000 + k}") for k in range(1, 4)]


def una(c):
    import importlib.util, random
    carpeta = os.path.join(RAIZ, c["carpeta"])
    os.makedirs(carpeta, exist_ok=False)
    os.chdir(carpeta)
    spec = importlib.util.spec_from_file_location("sim_piloto", COPIA)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    random.seed(c["semilla"])
    par = dict(lote.parametros("E17"), COETANEIDAD_MODO=c["modo"])
    res, _ = mod.run_simulation_optimizada(
        sim_id=1, sim_start_time=f"OFAT_E17_edad{c['edad']}_semilla{c['semilla']}", N_AGENTS=100, GridSize=30,
        edad_objetivo=c["edad"], LIMIT_BY_MAX_TICKS=True, MAX_TICKS=c["dias"], FLUSH_CADA_TICKS=500, GenerateGraphs=False,
        FIX_Y_PROTECCION_ACTIVA=False, FIX_AE_MORTALIDAD_LOGISTICA=True, FIX_AF_REPRODUCCION_LOGISTICA=True,
        normalizacion_tipo="percentiles", HAZARD_DISPARO_MODO="directa", **par)
    with open("resultado.json", "w", encoding="utf-8") as f:
        json.dump({"bloque": "piloto_20000_sin_tecnologia", "escenario": "E17",
                   **{k: c[k] for k in ("modo", "edad", "semilla", "dias")}, "parametros_escenario": par, **res},
                  f, indent=2, default=str)


base.una = una
# el subproceso debe correr ESTE archivo, no el del piloto 09
base.__file__ = os.path.abspath(__file__)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lanzar", action="store_true")
    ap.add_argument("--trabajadores", type=int, default=3)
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
            shutil.copy2(COPIA_09, COPIA)     # el mismo código del piloto 09, para comparar solo la tecnología
        with ThreadPoolExecutor(a.trabajadores) as ex:
            for f in as_completed([ex.submit(base.proceso, c) for c in p]):
                print(*f.result(), flush=True)
