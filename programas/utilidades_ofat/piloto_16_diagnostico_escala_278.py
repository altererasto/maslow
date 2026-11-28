"""
PILOTO 16 (27 nov 2026), DIAGNÓSTICO, no cambia la línea base. Con consumo 0.18 y la proporción 5:4:3:2, la población
de E1 baja de 100 a unas 30 personas en 10 años y E17 se extingue hacia el año 20, casi sin muertes de hambre (pilotos 13
y 15). Aquí la Energía baja 0.18 pero Seguridad, Social y Estima bajan como antes (0.04, 0.03, 0.02: escala de la
pirámide 2.78 en vez de 10), para ver si lo que despuebla es el desgaste rápido de esos tres. 10 años, E1 y E17, edad 12.
Antecedente (piloto 12): los cuatro cambios de la línea base decididos ese día:
  1. ahorro para el parto (quien gana el sorteo y no puede pagar la dote junta Energía hasta poder pagarla);
  2. edades iniciales parejas y simétricas alrededor de la edad objetivo (media = mediana);
  3. segunda etapa de la elección de ruta en equivalentes de Energía (pesos de la pirámide 5:4:3:2);
  4. usar tecnología gasta Seguridad (t - 1 unidades por extracción).
Consumo 0.18 (línea base del lanzador). Se compara contra el piloto 11 (mismas semillas, mismos brazos a 0.18).
Brazos: E1, E17 y E28 con edad 12, y E1 con edad 55; réplicas 91 y 92; 3,650 días.

  python piloto_16_diagnostico_escala_278.py --lanzar [--trabajadores 8]
"""
import argparse, json, os, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
import OFAT_lanzador_1547 as lote
import piloto_20000_coetaneidad_ponderada as base

RAIZ = os.path.join(lote.R, "resultados_simulacion", "16_piloto_diagnostico_escala_278")
COPIA = os.path.join(RAIZ, "_codigo", "20261015_MaslowSimulacion_optimizado.py")
base.RAIZ, base.COPIA = RAIZ, COPIA
BRAZOS = (("E1", 12.0), ("E17", 12.0))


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
    par = dict(lote.parametros(c["esc"]), ESCALA_CONSUMO_PIRAMIDE=10 * 0.05 / 0.18)
    res, _ = mod.run_simulation_optimizada(
        sim_id=1, sim_start_time=f"OFAT_{c['esc']}_edad{c['edad']}_semilla{c['semilla']}", N_AGENTS=100, GridSize=30,
        edad_objetivo=c["edad"], LIMIT_BY_MAX_TICKS=True, MAX_TICKS=c["dias"], FLUSH_CADA_TICKS=500, GenerateGraphs=False,
        FIX_Y_PROTECCION_ACTIVA=False, FIX_AE_MORTALIDAD_LOGISTICA=True, FIX_AF_REPRODUCCION_LOGISTICA=True,
        normalizacion_tipo="percentiles", HAZARD_DISPARO_MODO="directa", **par)
    with open("resultado.json", "w", encoding="utf-8") as f:
        json.dump({"bloque": "piloto_16_diagnostico_escala_278", "escenario": c["esc"],
                   **{k: c[k] for k in ("edad", "semilla", "dias")}, "parametros_escenario": par, **res},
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
