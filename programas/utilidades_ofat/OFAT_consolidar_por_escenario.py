"""
20260906 -- consolida los CSV por tick de todas las réplicas de un mismo
escenario en un solo archivo por tipo (formato *_ACUMULADO_*.csv, el que
el programa de Analytics prefiere -- ver cargar_datos, "Modo A").

Por qué hace falta: cada réplica trae Simulacion_ID=1 siempre (un solo
sim por proceso) -- concatenar tal cual generaría 10 filas con el mismo
ID por escenario, y Analytics las trataría como una sola simulación.
Este script reemplaza esa columna por un ID único por réplica
(escenario_edad_semilla) antes de concatenar.

Uso: python OFAT_consolidar_por_escenario.py [ruta_resultados_simulacion]
Default: resultados_simulacion/ al lado de programas/
"""
import csv
import glob
import os
import re
import sys
from collections import defaultdict

RESULTADOS = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "resultados_simulacion", "01_OFAT_agosto_codigo_congelado", "simulaciones",  # 20261015: reorganizado en conjuntos
)
SALIDA_BASE = os.path.join(os.path.dirname(RESULTADOS), "consolidado_por_escenario")

patron_carpeta = re.compile(r"^\d{8}_(E\d+)_edad([\d.]+)_semilla(\d+)")
patron_archivo = re.compile(r"^(.+)_S\d{4}_(.+)\.csv$")

# carpeta -> (escenario, edad, semilla)
carpetas_por_escenario = defaultdict(list)
for carpeta in sorted(glob.glob(os.path.join(RESULTADOS, "2*"))):
    nombre = os.path.basename(carpeta)
    m = patron_carpeta.match(nombre)
    if m and os.path.isdir(carpeta):
        escenario, edad, semilla = m.groups()
        carpetas_por_escenario[escenario].append((carpeta, edad, semilla))

if not carpetas_por_escenario:
    print("No se encontraron carpetas de corridas -- revisa la ruta.")
    raise SystemExit(1)

resumen = []
for escenario, replicas in sorted(carpetas_por_escenario.items()):
    salida_escenario = os.path.join(SALIDA_BASE, escenario)
    os.makedirs(salida_escenario, exist_ok=True)

    # tipo -> lista de (encabezado, filas)
    datos_por_tipo = defaultdict(list)
    encabezados = {}

    for carpeta, edad, semilla in replicas:
        id_unico = f"{escenario}_edad{edad}_semilla{semilla}"
        for ruta_csv in glob.glob(os.path.join(carpeta, "*_S*.csv")):
            nombre_archivo = os.path.basename(ruta_csv)
            m = patron_archivo.match(nombre_archivo)
            if not m:
                continue
            tipo = m.group(1)
            with open(ruta_csv, encoding="utf-8") as f:
                lector = csv.reader(f)
                encabezado = next(lector, None)
                if encabezado is None:
                    continue
                encabezados[tipo] = encabezado
                for fila in lector:
                    if fila:
                        fila[0] = id_unico  # reemplaza Simulacion_ID
                    datos_por_tipo[tipo].append(fila)

    for tipo, filas in datos_por_tipo.items():
        ruta_salida = os.path.join(salida_escenario, f"{tipo}_ACUMULADO_{escenario}.csv")
        with open(ruta_salida, "w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow(encabezados[tipo])
            escritor.writerows(filas)

    resumen.append((escenario, len(replicas), len(datos_por_tipo)))
    print(f"{escenario}: {len(replicas)} réplicas -> {len(datos_por_tipo)} archivos ACUMULADO en {salida_escenario}")

print(f"\nListo. Carpeta base: {SALIDA_BASE}")
print("Para analizar un escenario en Analytics, apunta la ruta a: "
      f"{SALIDA_BASE}\\<ESCENARIO>")
