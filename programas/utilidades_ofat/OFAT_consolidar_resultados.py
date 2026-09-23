"""
20260906 -- junta los 180 resultado.json del OFAT (uno por carpeta,
escrito por OFAT_combo.py, no por el simulador) en un solo CSV con el
formato que el programa de Analytics espera para el analisis de
Poblacion Minima Viable y comparaciones entre escenarios:
resultados_totales_*.csv, una fila por replica, columnas snake_case.

20260906 -- además, si el resultado.json no trae 'poblacion_maxima_historico'
(corridas hechas antes de ese fix en el simulador), lo recupera del último
renglón del CSV por tick de esa misma corrida (columna Poblacion_Max,
acumulativa). Para corridas nuevas ya no hace falta -- el simulador lo
incluye directo.

Uso: python OFAT_consolidar_resultados.py
"""
import csv
import glob
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OFAT_DIR = os.path.join(BASE, "OFAT_nuevo_batch")  # 20260906: cambiar por batch -- el 20260817 ya se movio a resultados_simulacion/
SALIDA = os.path.join(OFAT_DIR, "resultados_totales_OFAT_nuevo_batch.csv")


def _poblacion_maxima_de_csv(carpeta):
    csvs = glob.glob(os.path.join(carpeta, "datos_simulacion_*.csv"))
    if not csvs:
        return None
    with open(csvs[0], encoding="utf-8") as f:
        filas_csv = list(csv.DictReader(f))
    if not filas_csv:
        return None
    valor = filas_csv[-1].get("Poblacion_Max")
    return int(float(valor)) if valor not in (None, "") else None


filas = []
for carpeta in sorted(glob.glob(os.path.join(OFAT_DIR, "*"))):
    ruta_json = os.path.join(carpeta, "resultado.json")
    if not os.path.isfile(ruta_json):
        continue
    with open(ruta_json, encoding="utf-8") as f:
        fila = json.load(f)
    if "poblacion_maxima_historico" not in fila:
        fila["poblacion_maxima_historico"] = _poblacion_maxima_de_csv(carpeta)
    filas.append(fila)

if not filas:
    print("No se encontro ningun resultado.json -- nada que consolidar.")
    raise SystemExit(1)

# Union de todas las llaves, preservando el orden de aparicion (por si
# algun escenario tiene una columna que otro no tiene).
columnas = []
for fila in filas:
    for llave in fila.keys():
        if llave not in columnas:
            columnas.append(llave)

with open(SALIDA, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=columnas)
    writer.writeheader()
    for fila in filas:
        writer.writerow(fila)

print(f"Consolidadas {len(filas)} replicas en:\n  {SALIDA}")
print(f"Columnas: {', '.join(columnas)}")

# Resumen rapido por escenario, para verificar que las 180 esten completas.
from collections import Counter
por_escenario = Counter((f.get("escenario"), f.get("edad")) for f in filas)
print("\nConteo por (escenario, edad):")
for clave in sorted(por_escenario):
    print(f"  {clave}: {por_escenario[clave]}")
