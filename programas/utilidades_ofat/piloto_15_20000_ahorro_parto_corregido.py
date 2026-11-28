"""
PILOTO 15 (27 nov 2026). Repite el piloto 13 con el ahorro para el parto corregido (no se apaga al alcanzar la meta,
sino al nacer el hijo). En el piloto 13 la población se extinguió hacia el año 25 porque casi ningún sorteo ganado
terminaba en parto. Texto del piloto 13: igual que el piloto 12 pero a 20,000 días (unos 55 años), para ver si el costo en Seguridad
de usar tecnología frena el crecimiento de T a largo plazo (en el piloto 09, sin ese costo, T pasó de 25). Prueba juntos los cuatro cambios de la línea base decididos ese día:
  1. ahorro para el parto (quien gana el sorteo y no puede pagar la dote junta Energía hasta poder pagarla);
  2. edades iniciales parejas y simétricas alrededor de la edad objetivo (media = mediana);
  3. segunda etapa de la elección de ruta en equivalentes de Energía (pesos de la pirámide 5:4:3:2);
  4. usar tecnología gasta Seguridad (t - 1 unidades por extracción).
Consumo 0.18 (línea base del lanzador). Se compara contra el piloto 11 (mismas semillas, mismos brazos a 0.18).
Brazos: E1, E17 y E28 con edad 12, y E1 con edad 55; réplicas 91 y 92; 3,650 días.

  python piloto_15_20000_ahorro_parto_corregido.py --lanzar [--trabajadores 8]
"""
import argparse, json, os, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
import OFAT_lanzador_1547 as lote
import piloto_20000_coetaneidad_ponderada as base

RAIZ = os.path.join(lote.R, "resultados_simulacion", "15_piloto_20000_ahorro_parto_corregido")
COPIA = os.path.join(RAIZ, "_codigo", "20261015_MaslowSimulacion_optimizado.py")
base.RAIZ, base.COPIA = RAIZ, COPIA
BRAZOS = (("E1", 12.0), ("E17", 12.0))


def plan():
    c = []
    for esc, edad in BRAZOS:
        for k in (91, 92):
            s = lote.semilla(esc, lote.EDADES.index(edad), k, duracion=2)
            c.append(dict(esc=esc, edad=edad, semilla=s, dias=20_000, carpeta=f"{esc}_edad{edad}_semilla{s}"))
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
        json.dump({"bloque": "piloto_15_20000_ahorro_parto_corregido", "escenario": c["esc"],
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
