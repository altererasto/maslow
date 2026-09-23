"""
20260817 -- lanza las 180 corridas del OFAT (7 escenarios x 3 edades x
replicas), un proceso Python real por corrida (subprocess.Popen -- no
multiprocessing.Pool, para que cada una sea un proceso de SO genuinamente
separado, evitando el bug de EDADES_CACHE), con concurrencia acotada para
no saturar la maquina.
"""
import subprocess, sys, time, os

PYTHON = r"C:\Users\alter\Desktop\.venv2\.venv\Scripts\python.exe"
COMBO = os.path.join(os.path.dirname(__file__), "OFAT_combo.py")
LOG = os.path.join(os.path.dirname(__file__), "OFAT_orchestrator.log")

EDADES = [12, 33.5, 55]
SEEDS_10 = [20260730, 999, 555, 42, 2024, 8675309, 13, 130, 1300, 13000]
REPLICAS = {"E1": 10, "E2": 10, "E3": 10, "E4": 5, "E5": 5, "E8": 10, "E9": 10}
MAX_CONCURRENTES = 4

jobs_todas = []
for escenario, n_rep in REPLICAS.items():
    for edad in EDADES:
        for semilla in SEEDS_10[:n_rep]:
            jobs_todas.append((escenario, edad, semilla))

# 20260819: si se reinicia el orquestador (p.ej. tras un ajuste), no
# repetir corridas que ya tienen resultado.json -- se completaron de
# verdad en un lanzamiento anterior.
def _ya_tiene_resultado(job):
    escenario, edad, semilla = job
    carpeta = os.path.join(os.path.dirname(__file__), "OFAT_20260817",
                            f"{escenario}_edad{edad}_semilla{semilla}")
    return os.path.exists(os.path.join(carpeta, "resultado.json"))

jobs = [j for j in jobs_todas if not _ya_tiene_resultado(j)]
completados_previos = len(jobs_todas) - len(jobs)
print(f"Total de corridas: {len(jobs_todas)} | ya completadas antes: {completados_previos} | por correr: {len(jobs)}", flush=True)

activos = []  # lista de (proceso, job)
completados = completados_previos
fallidos = 0

def log(msg):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(msg + "\n")
    print(msg, flush=True)

log(f"=== OFAT orchestrator iniciado, {len(jobs)} corridas, concurrencia={MAX_CONCURRENTES} ===")

pendientes = list(jobs)
while pendientes or activos:
    while pendientes and len(activos) < MAX_CONCURRENTES:
        escenario, edad, semilla = pendientes.pop(0)
        p = subprocess.Popen(
            [PYTHON, COMBO, escenario, str(edad), str(semilla)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        )
        activos.append((p, (escenario, edad, semilla)))
        log(f"[lanzado] {escenario} edad={edad} semilla={semilla} -- {len(pendientes)} en cola, {len(activos)} activos")

    time.sleep(5)
    aun_activos = []
    for p, job in activos:
        escenario, edad, semilla = job
        # 20260819: el proceso "original" a veces no termina solo despues
        # de escribir resultado.json (bug de entorno, clones de procesos
        # largos -- ver memoria bug_clonacion_procesos_largos.md). Si el
        # archivo ya existe aunque el proceso siga "vivo" segun poll(), se
        # trata como terminado de verdad y se mata para liberar el cupo --
        # en vez de esperar indefinidamente a que salga solo.
        carpeta_job = os.path.join(os.path.dirname(__file__), "OFAT_20260817",
                                    f"{escenario}_edad{edad}_semilla{semilla}")
        resultado_ya_existe = os.path.exists(os.path.join(carpeta_job, "resultado.json"))
        if p.poll() is None and not resultado_ya_existe:
            aun_activos.append((p, job))
        elif p.poll() is None and resultado_ya_existe:
            p.kill()
            try:
                p.communicate(timeout=5)
            except Exception:
                pass
            completados += 1
            log(f"[OK {completados}/{len(jobs_todas)}] {escenario} edad={edad} semilla={semilla} "
                f"(resultado.json ya existia, proceso colgado -- liberado)")
        else:
            out, _ = p.communicate()
            escenario, edad, semilla = job
            if p.returncode == 0:
                completados += 1
                _linea = [l for l in out.splitlines() if l.startswith("RESULTADO")]
                log(f"[OK {completados}/{len(jobs_todas)}] {_linea[0] if _linea else (escenario, edad, semilla)}")
            else:
                fallidos += 1
                log(f"[FALLO] {escenario} edad={edad} semilla={semilla} -- returncode={p.returncode}\n{out[-2000:]}")
    activos = aun_activos

log(f"=== OFAT orchestrator terminado: {completados} completadas, {fallidos} fallidas de {len(jobs_todas)} ===")
