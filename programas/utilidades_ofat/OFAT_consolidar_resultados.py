"""
20260906 -- junta los 180 resultado.json del OFAT (uno por carpeta,
escrito por OFAT_combo.py, no por el simulador) en un solo CSV con el
formato que el programa de Analytics espera para el analisis de
Poblacion Minima Viable y comparaciones entre escenarios:
resultados_totales_*.csv, una fila por replica, columnas snake_case.

Uso: python OFAT_consolidar_resultados.py
"""
import csv
import glob
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
OFAT_DIR = os.path.join(BASE, "OFAT_nuevo_batch")  # 20260906: cambiar por batch -- el 20260817 ya se movio a resultados_simulacion/
SALIDA = os.path.join(OFAT_DIR, "resultados_totales_OFAT_nuevo_batch.csv")

filas = []
for carpeta in sorted(glob.glob(os.path.join(OFAT_DIR, "*"))):
    ruta_json = os.path.join(carpeta, "resultado.json")
    if not os.path.isfile(ruta_json):
        continue
    with open(ruta_json, encoding="utf-8") as f:
        filas.append(json.load(f))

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
