"""
20260821 -- reemplaza a OFAT_orchestrator.py (proceso persistente de horas,
vulnerable al bug de clonacion de procesos largos del entorno -- ver
memoria bug_clonacion_procesos_largos.md). Este script hace UNA sola
pasada -- revisa que falta, llena los cupos de concurrencia libres, y
se cierra. Se re-invoca a mano (o por tarea programada) cada vez que se
quiere avanzar la cola; al no vivir mas de unos segundos, no le da
tiempo al entorno de clonarlo con estado divergente.

Los procesos de simulacion que lanza SI viven varios minutos y podrian
clonarse, pero eso ya esta cubierto por el lock+resultado.json de
OFAT_combo.py (idempotente, sin duplicar datos, solo CPU desperdiciada).

Uso: python OFAT_topup.py
"""
import os, re, subprocess

PYTHON = r"C:\Users\alter\Desktop\.venv2\.venv\Scripts\python.exe"
BASE = os.path.dirname(os.path.abspath(__file__))
COMBO = os.path.join(BASE, "OFAT_combo.py")
OFAT_DIR = os.path.join(BASE, "OFAT_nuevo_batch")  # 20260906: cambiar por batch -- el 20260817 ya se movio a resultados_simulacion/

EDADES = [12, 33.5, 55]
SEEDS_10 = [20260730, 999, 555, 42, 2024, 8675309, 13, 130, 1300, 13000]
REPLICAS = {"E1": 10, "E2": 10, "E3": 10, "E4": 5, "E5": 5, "E6": 10, "E7": 10}
MAX_CONCURRENTES = 4

jobs_todas = []
for escenario, n_rep in REPLICAS.items():
    for edad in EDADES:
        for semilla in SEEDS_10[:n_rep]:
            jobs_todas.append((escenario, edad, semilla))


def carpeta(job):
    # 20260821: OFAT_combo.py construye su carpeta con edad=float(argv) --
    # p.ej. "edad12.0", no "edad12". El orquestador original comparaba con
    # el edad crudo de la lista (int 12/55, float 33.5 solamente), por lo
    # que nunca detectaba como completas las corridas de edad=12 y edad=55
    # (bug heredado, no solo de este script). Se normaliza aqui a float
    # para que la comparacion coincida siempre con el nombre real.
    escenario, edad, semilla = job
    return os.path.join(OFAT_DIR, f"{escenario}_edad{float(edad)}_semilla{semilla}")


def completado(job):
    return os.path.exists(os.path.join(carpeta(job), "resultado.json"))


LOCK_STALE_SEGUNDOS = 600  # 20260821: 10 min sin resultado.json -- se asume muerto, se libera


def limpiar_locks_obsoletos():
    """
    Un .lock cuyo proceso murio (o quedo colgado, p.ej. por DETACHED_PROCESS
    saliendo del arbol de procesos que el entorno mantiene vivo) bloquea esa
    corrida para siempre, porque OFAT_combo.py nunca reintenta si el lock ya
    existe. Si el lock lleva mas de LOCK_STALE_SEGUNDOS sin que aparezca
    resultado.json, se asume abandonado y se borra para permitir reintento.
    """
    liberados = []
    import time
    ahora = time.time()
    for job in jobs_todas:
        if completado(job):
            continue
        lock_path = os.path.join(carpeta(job), ".lock")
        if os.path.exists(lock_path) and (ahora - os.path.getmtime(lock_path)) > LOCK_STALE_SEGUNDOS:
            try:
                os.remove(lock_path)
                liberados.append(clave(job))
            except OSError:
                pass
    return liberados


def activos_reales():
    """Job con .lock vigente (no obsoleto) y sin resultado.json -- en progreso de verdad."""
    activos = set()
    for job in jobs_todas:
        if os.path.exists(os.path.join(carpeta(job), ".lock")) and not completado(job):
            activos.add(clave(job))
    return activos


def clave(job):
    escenario, edad, semilla = job
    return (escenario, str(edad), str(semilla))


liberados = limpiar_locks_obsoletos()

pendientes = [j for j in jobs_todas if not completado(j)]
activos = activos_reales()
pendientes_libres = [j for j in pendientes if clave(j) not in activos]

huecos = max(0, MAX_CONCURRENTES - len(activos))
a_lanzar = pendientes_libres[:huecos]

# 20260821: SIN creationflags especiales -- DETACHED_PROCESS/CREATE_NEW_PROCESS_GROUP
# los sacaba del arbol de procesos que el entorno mantiene vivo (confirmado:
# dejaban de avanzar ~1h42min despues sin ser matados por el bug de clonacion
# conocido). Popen() plano es lo que demostro aguantar horas con el
# orquestador original.
lanzados = []
for escenario, edad, semilla in a_lanzar:
    subprocess.Popen(
        [PYTHON, COMBO, escenario, str(edad), str(semilla)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    lanzados.append((escenario, edad, semilla))

completadas = len(jobs_todas) - len(pendientes)
print(f"Completadas: {completadas}/{len(jobs_todas)} | activos (dedup): {len(activos)} | lanzados ahora: {len(lanzados)} | locks obsoletos liberados: {len(liberados)}")
for j in liberados:
    print(f"  lock liberado (estaba colgado): {j}")
for j in sorted(activos):
    print(f"  activo: {j}")
for j in lanzados:
    print(f"  lanzado: {j}")
if not pendientes and not activos:
    print("=== OFAT COMPLETO ===")
