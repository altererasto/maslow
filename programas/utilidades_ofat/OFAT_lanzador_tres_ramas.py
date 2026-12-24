"""
OFAT_lanzador_tres_ramas.py -- lanzador del OFAT nuevo (23 dic 2026). Sustituye al diseño de noviembre de OFAT_lanzador_1547.py, que se
conserva porque correr_una_base.py y las rondas de pilotos toman de él los parámetros comunes (parametros("E1")).

DISEÑO (decidido por el usuario el 17, 18 y 23 dic): tres ramas (159 sin motor de muerte, 166 monoanclada, 170 bianclada), 32 semillas
(1 a 32, iguales en todos los niveles para comparar en pares), 30 años (10,950 días) y edad inicial de 33.5 años. Cada nivel cambia un
factor respecto a la línea base de su rama (lineas_base.json). Las dos combinaciones de recursos mueven dos factores y se reportan aparte.

ESTADO de cada nivel: "si" = decidido. "por_decidir" = no entra salvo con --incluir_por_decidir.
NO LANZAR hasta tener las líneas base cerradas y la bianclada recalibrada, y con la aprobación del usuario.

USO
  python OFAT_lanzador_tres_ramas.py --plan
  python OFAT_lanzador_tres_ramas.py --lanzar --raiz CARPETA [--trabajadores 8] [--ramas 170,166,159] [--niveles base,kfactorial]
  python OFAT_lanzador_tres_ramas.py --verificar --raiz CARPETA
  --dias y --semillas acortan una prueba (p. ej. --dias 60 --semillas 1).
BLINDAJE: el de OFAT_lanzador_1547.py (se reutiliza): un proceso por corrida, copia congelada del simulador y de las líneas base,
intentos interrumpidos apartados en _interrumpidas, un solo lanzador por carpeta, validación al terminar y espacio mínimo en disco.
Una corrida detenida por desborde numérico (k!) se guarda como válida: su resultado.json trae detenida_por_desborde y dia_desborde, y se
compara con la línea base en los mismos días.
"""
import argparse
import importlib.util
import json
import os
import random
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import OFAT_lanzador_1547 as L

LINEAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lineas_base.json")
RAMAS = {"170": "bianclada", "166": "monoanclada", "159": "sin_motor"}   # la bianclada primero: es la referencia
SEMILLAS = 32
DIAS = 10_950
EDAD = 33.5
CORRIDAS_POR_DIA = 84      # medido en la ronda 39 (24 corridas de 30 años en 6.9 horas), con reglas anteriores: es una estimación

# nombre: (cambios, edad inicial, estado, descripción)
NIVELES = {
    "base": ({}, EDAD, "si", "línea base de la rama"),
    "killswitch": (dict(KillSwitch=True), EDAD, "si", "se puede quitar toda la Energía a otra persona"),
    "recursos_concentrados": (dict(ConcentratedResources=True), EDAD, "si", "recursos en una zona"),
    "personas_concentradas": (dict(ConcentratedStart=True), EDAD, "si", "la población empieza junta"),
    "ambos_concentrados": (dict(ConcentratedResources=True, ConcentratedStart=True), EDAD, "si", "recursos y personas concentrados"),
    "misma_celda": (dict(VECINDAD_INTERCAMBIO="misma_celda"), EDAD, "si", "solo se intercambia con quien está en la misma celda"),
    "fundadores_x3": (dict(STOCK_INICIAL_FUNDADORES=3.0), EDAD, "si", "75 unidades de cada satisfactor por fundador"),
    "fundadores_x033": (dict(STOCK_INICIAL_FUNDADORES=0.33), EDAD, "si", "8.25 unidades de cada satisfactor por fundador"),
    "nacidos_x3": (dict(STOCK_INICIAL_NACIDOS=3.0), EDAD, "si", "Social y Estima iniciales de los nacidos por 3"),
    "nacidos_x033": (dict(STOCK_INICIAL_NACIDOS=0.33), EDAD, "si", "Social y Estima iniciales de los nacidos por 0.33"),
    "sin_tecnologia": (dict(TECNOLOGIA_AGENTE_FIJA=True), EDAD, "si", "T = 1 siempre"),
    "sin_encarecimiento": (dict(TAU_PARCHES_FIJO=True), EDAD, "si", "la Seguridad cuesta lo mismo en todas las eras"),
    "sin_reposicion": (dict(NO_RENOVABLES_SIN_REPOSICION=True), EDAD, "si", "un parche de Seguridad agotado no se rellena"),
    "kfactorial": (dict(EXTRACCION_TECNOLOGIA_MODO="Extraccion_Paquetes_Kurzweil"), EDAD, "si", "cada unidad de renovable da k! de Energía"),
    "fibonacci": (dict(BASE_ERA=1.618033988749895), EDAD, "si", "la Seguridad cuesta 1.618^era unidades de Energía"),
    "rinde_igual_precio": (dict(EXTRACCION_TECNOLOGIA_MODO="Extraccion_Igual_Que_Precio"), EDAD, "por_decidir",
                           "cada unidad de renovable da e^era de Energía"),
    "sin_compraventa_seguridad": (dict(TRANSMUTATION_SWITCH=False), EDAD, "por_decidir", "no se compra Seguridad a otra persona"),
    "sin_recargo": (dict(MERCADO_RECARGO=False), EDAD, "si", "el vendedor no sube el precio al ser elegido"),
    "vendedor_por_distancia": (dict(ELECCION_COSTO_TOTAL=False), EDAD, "por_decidir", "se elige al vendedor más cercano"),
    "informacion_plena": (dict(INFORMACION_MERCADO="plena"), EDAD, "si", "se sabe desde lejos que el destino ya no sirve"),
    "renovables_mas": (dict(RENOVABLES_FACTOR=2.0), EDAD, "si", "más renovables, mismos no renovables"),
    "renovables_menos": (dict(RENOVABLES_FACTOR=0.5), EDAD, "si", "menos renovables, mismos no renovables"),
    "no_renovables_mas": (dict(NO_RENOVABLES_FACTOR=10.0), EDAD, "si", "mismos renovables, más no renovables"),
    "no_renovables_menos": (dict(NO_RENOVABLES_FACTOR=0.5), EDAD, "si", "mismos renovables, menos no renovables"),
    "ambos_mas": (dict(RENOVABLES_FACTOR=2.0, NO_RENOVABLES_FACTOR=10.0), EDAD, "si", "más de ambos (combinación)"),
    "ambos_menos": (dict(RENOVABLES_FACTOR=0.5, NO_RENOVABLES_FACTOR=0.5), EDAD, "si", "menos de ambos (combinación)"),
    "no_renovables_x1540": (dict(NO_RENOVABLES_FACTOR=1540.0), EDAD, "por_decidir", "la era no cambia en toda la corrida"),
    "sin_crecimiento": (dict(UMBRAL_CRECE_PIB=False, METABOLISMO_CRECE_PIB=False, NeedsGrowthFactor=0.0), EDAD, "si",
                        "las necesidades no crecen (contraste, fuera de la teoría)"),
    "edad_3": ({}, 3.0, "si", "edad inicial de 3 años"),
    "edad_12": ({}, 12.0, "si", "edad inicial de 12 años"),
    "edad_55": ({}, 55.0, "si", "edad inicial de 55 años"),
}


def parametros(rama, nivel, archivo_lineas=LINEAS):
    p = dict(L.parametros("E1"))
    p.update(json.load(open(archivo_lineas, encoding="utf-8"))["lineas"][rama]["extra"])
    p.update(NIVELES[nivel][0])
    return p


def plan(ramas, niveles, semillas, dias):
    return [dict(bloque=f"{r}_{RAMAS[r]}", rama=r, esc=n, edad=NIVELES[n][1], semilla=s, dias=dias,
                 carpeta=f"{r}_{RAMAS[r]}/{n}_semilla{s:02d}")
            for r in ramas for n in niveles for s in range(1, semillas + 1)]


def _lineas_congeladas(raiz):
    return os.path.join(raiz, "lineas_base_usadas.json")


def una_corrida(raiz, c):
    carpeta = os.path.join(raiz, c["carpeta"])
    os.makedirs(carpeta, exist_ok=True)
    os.chdir(carpeta)
    spec = importlib.util.spec_from_file_location("ofat_sim", L._codigo_congelado(raiz))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    p = parametros(c["rama"], c["esc"], _lineas_congeladas(raiz))
    random.seed(c["semilla"])
    resumen, _ = mod.run_simulation_optimizada(
        sim_id=1, sim_start_time=f"OFAT_{c['rama']}_{c['esc']}_semilla{c['semilla']}", N_AGENTS=100, GridSize=30,
        edad_objetivo=c["edad"], LIMIT_BY_MAX_TICKS=True, MAX_TICKS=c["dias"], FLUSH_CADA_TICKS=500, GenerateGraphs=False,
        FIX_Y_PROTECCION_ACTIVA=False, FIX_AE_MORTALIDAD_LOGISTICA=True, FIX_AF_REPRODUCCION_LOGISTICA=True,
        normalizacion_tipo="percentiles", HAZARD_DISPARO_MODO="directa", **p)
    with open("resultado.json", "w", encoding="utf-8") as f:
        json.dump({"bloque": c["bloque"], "rama": c["rama"], "escenario": c["esc"], "edad": c["edad"], "semilla": c["semilla"],
                   "dias": c["dias"], "parametros_escenario": p, **resumen}, f, indent=2, default=str)


_validar_original = L.validar


def validar(carpeta):
    r = json.load(open(os.path.join(carpeta, "resultado.json"), encoding="utf-8"))
    if r.get("detenida_por_desborde"):   # el día del desborde puede quedar a medias en los archivos: no se exige que cuadre
        return []
    return _validar_original(carpeta)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for o in ("--plan", "--lanzar", "--verificar", "--incluir_por_decidir"):
        ap.add_argument(o, action="store_true")
    ap.add_argument("--raiz")
    ap.add_argument("--trabajadores", type=int, default=8)
    ap.add_argument("--ramas", default=",".join(RAMAS))
    ap.add_argument("--niveles")
    ap.add_argument("--semillas", type=int, default=SEMILLAS)
    ap.add_argument("--dias", type=int, default=DIAS)
    ap.add_argument("--una", nargs=2, help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.una:
        return una_corrida(a.una[0], json.loads(a.una[1]))
    ramas = a.ramas.split(",")
    niveles = a.niveles.split(",") if a.niveles else [n for n, v in NIVELES.items() if v[2] == "si" or a.incluir_por_decidir]
    mal = [x for x in ramas if x not in RAMAS] + [x for x in niveles if x not in NIVELES]
    if mal:
        sys.exit(f"No existen: {mal}")
    corridas = plan(ramas, niveles, a.semillas, a.dias)
    if not (a.lanzar or a.verificar):
        for n in niveles:
            print(f"  {n:28s} {NIVELES[n][3]}")
        print("Por decidir:", ", ".join(n for n, v in NIVELES.items() if v[2] != "si"))
        dias_maq = len(corridas) * a.dias / DIAS / CORRIDAS_POR_DIA
        print(f"{len(niveles)} configuraciones (con la base) x {len(ramas)} ramas x {a.semillas} semillas = {len(corridas)} corridas, "
              f"unos {dias_maq:.0f} días de máquina (estimado con el ritmo de la ronda 39)")
        return
    if not a.raiz:
        sys.exit("Indique --raiz con la carpeta del lote.")
    raiz = os.path.abspath(a.raiz)
    if a.verificar:
        faltan = [c["carpeta"] for c in corridas if not os.path.exists(os.path.join(raiz, c["carpeta"], "resultado.json"))]
        desb = [c["carpeta"] for c in corridas if c["carpeta"] not in faltan and
                json.load(open(os.path.join(raiz, c["carpeta"], "resultado.json"), encoding="utf-8")).get("detenida_por_desborde")]
        print(f"Plan: {len(corridas)} | terminadas: {len(corridas) - len(faltan)} | de ellas, detenidas por desborde: {len(desb)} | faltan: {len(faltan)}")
        for f in faltan[:20]:
            print("  falta:", f)
        return
    os.makedirs(raiz, exist_ok=True)
    cong = _lineas_congeladas(raiz)
    if not os.path.exists(cong):
        shutil.copy2(LINEAS, cong)
    elif json.load(open(cong, encoding="utf-8"))["lineas"] != json.load(open(LINEAS, encoding="utf-8"))["lineas"]:
        sys.exit(f"ALTO: las líneas base vigentes no son las congeladas en {cong}. Use otra --raiz.")
    L.__file__ = os.path.abspath(__file__)   # lanzar_proceso vuelve a llamar a ESTE archivo con --una
    L.validar = validar
    L.ejecutar(raiz, corridas, a.trabajadores)


if __name__ == "__main__":
    main()
