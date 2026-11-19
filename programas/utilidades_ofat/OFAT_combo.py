"""
20260817/18 -- OFAT (One Factor At A Time) acordado con el usuario: 7
escenarios (E1-E5, E6, E7; antes E1-E5, E6, E7) x 3 edades (12/33.5/55, limites de edad fertil)
x replicas. Un proceso por corrida (semilla, escenario, edad).

20260818 -- BUG DETECTADO: corridas largas (30,000 ticks) a veces se
re-ejecutan solas (segundo proceso hijo con los mismos argumentos, causa
exacta no aislada del todo -- no reproducible con corridas cortas de
prueba, asi que no es literalmente "sin guion __main__" aunque se agrego
igual como defensa). Proteccion de dos capas agregada:
  1. `if __name__ == "__main__":` -- defensa estandar contra el patron
     clasico de reejecucion de Windows con multiprocessing.
  2. Lock por archivo con creacion EXCLUSIVA (os.O_EXCL) -- si dos
     procesos llegan aqui para la MISMA combinacion, solo uno logra crear
     el lock (operacion atomica del sistema operativo); el otro sale de
     inmediato sin tocar la simulacion ni los archivos de salida. Esto
     protege sin importar la causa raiz exacta del bug.

Uso: python OFAT_combo.py <escenario> <edad> <semilla>
"""
import os, random, importlib.util, json, shutil, sys


def main():
    escenario = sys.argv[1]
    edad = float(sys.argv[2])
    semilla = int(sys.argv[3])

    # 20260906: rutas actualizadas tras la reorganizacion de .venv2 --
    # el simulador vive en programas/, y este era el batch OFAT_20260817
    # (ya movido y renombrado a resultados_simulacion/, ver
    # scratchpad/reorganizar_resultados_OFAT.py). Para un batch nuevo,
    # cambiar "base" a una carpeta de scratchpad propia de ese batch.
    sim_file = r"C:\Users\alter\Desktop\.venv2\programas\20260729_MaslowSimulacion_optimizado.py"
    base = r"C:\Users\alter\Desktop\.venv2\scratchpad\OFAT_nuevo_batch"

    # Parametros por escenario -- cada uno es UNA perturbacion sobre E1
    # baseline (disciplina OFAT: una variable a la vez), salvo E5 que
    # combina E3+E4 a proposito (ya estaba asi en el diseno original del
    # 30 de julio).
    escenarios = {
        "E1": dict(KillSwitch=False, ConcentratedResources=False, ConcentratedStart=False,
                   COETANEIDAD_MODO="bandas_comoda", MUERTE_SOLO_ENERGIA=False),
        "E2": dict(KillSwitch=True, ConcentratedResources=False, ConcentratedStart=False,
                   COETANEIDAD_MODO="bandas_comoda", MUERTE_SOLO_ENERGIA=False),
        "E3": dict(KillSwitch=False, ConcentratedResources=True, ConcentratedStart=False,
                   COETANEIDAD_MODO="bandas_comoda", MUERTE_SOLO_ENERGIA=False),
        "E4": dict(KillSwitch=False, ConcentratedResources=False, ConcentratedStart=True,
                   COETANEIDAD_MODO="bandas_comoda", MUERTE_SOLO_ENERGIA=False),
        "E5": dict(KillSwitch=False, ConcentratedResources=True, ConcentratedStart=True,
                   COETANEIDAD_MODO="bandas_comoda", MUERTE_SOLO_ENERGIA=False),
        "E6": dict(KillSwitch=False, ConcentratedResources=False, ConcentratedStart=False,
                   COETANEIDAD_MODO="comoda", MUERTE_SOLO_ENERGIA=False),
        "E7": dict(KillSwitch=False, ConcentratedResources=False, ConcentratedStart=False,
                   COETANEIDAD_MODO="bandas_comoda", MUERTE_SOLO_ENERGIA=True),
        # 20261013: OFAT nuevos (cada uno cambia SOLO un parámetro de E1)
        "E8": dict(KillSwitch=False, ConcentratedResources=False, ConcentratedStart=False,
                   COETANEIDAD_MODO="bandas_comoda", MUERTE_SOLO_ENERGIA=False, NeedsGrowthFactor=0.0),
        "E9": dict(KillSwitch=False, ConcentratedResources=False, ConcentratedStart=False,
                   COETANEIDAD_MODO="bandas_comoda", MUERTE_SOLO_ENERGIA=False, NeedsGrowthFactor=0.001),
        "E10": dict(KillSwitch=False, ConcentratedResources=False, ConcentratedStart=False,
                    COETANEIDAD_MODO="bandas_comoda", MUERTE_SOLO_ENERGIA=False, RENOVABLE_POR_UNIDAD=True),
    }

    if escenario not in escenarios:
        print(f"ERROR: escenario desconocido {escenario}")
        sys.exit(1)

    carpeta = os.path.join(base, f"{escenario}_edad{edad}_semilla{semilla}")
    os.makedirs(carpeta, exist_ok=True)

    # --- Capa 1: ¿ya hay un resultado guardado para esta combinación? ---
    resultado_path = os.path.join(carpeta, "resultado.json")
    if os.path.exists(resultado_path):
        print(f"YA_EXISTE {escenario} edad={edad} semilla={semilla} -- resultado.json ya existe, no se re-ejecuta")
        return

    # --- Capa 2: lock exclusivo -- solo UN proceso puede crear este archivo ---
    lock_path = os.path.join(carpeta, ".lock")
    try:
        fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
    except FileExistsError:
        print(f"LOCK_EXISTENTE {escenario} edad={edad} semilla={semilla} -- otro proceso ya la tiene, salgo sin tocar nada")
        return

    os.chdir(carpeta)

    if escenario == "E1" and edad == 12.0 and semilla == 20260730:
        shutil.copy2(sim_file, os.path.join(base, "codigo_usado_20260729_MaslowSimulacion_optimizado.py"))

    spec = importlib.util.spec_from_file_location(f"maslow_ofat_{escenario}_{edad}_{semilla}", sim_file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    random.seed(semilla)

    resumen, model = mod.run_simulation_optimizada(
        sim_id=1,
        sim_start_time=f"OFAT_{escenario}_edad{edad}_semilla{semilla}",
        N_AGENTS=100,
        GridSize=30,
        edad_objetivo=edad,
        LIMIT_BY_MAX_TICKS=True,
        MAX_TICKS=3650,  # 20260819 (petición del usuario): 30,000 hacía el OFAT de meses; 3650 = 10 años
        FLUSH_CADA_TICKS=500,  # 20260819: bajado de 5000 -- con MAX_TICKS=3650 nunca se veia avance
        GenerateGraphs=False,
        FIX_Y_PROTECCION_ACTIVA=False,
        FIX_AE_MORTALIDAD_LOGISTICA=True,
        FIX_AF_REPRODUCCION_LOGISTICA=True,
        normalizacion_tipo="percentiles",
        HAZARD_DISPARO_MODO="directa",
        **escenarios[escenario],
    )

    with open(resultado_path, "w", encoding="utf-8") as f:
        json.dump({"escenario": escenario, "edad": edad, "semilla": semilla, **resumen}, f, indent=2, default=str)

    print(f"RESULTADO {escenario} edad={edad} semilla={semilla} :: ticks={resumen['ticks_totales']} "
          f"muertes={resumen['muertes_totales']} nacimientos={resumen['nacimientos_totales']} "
          f"pob_final={resumen['poblacion_final']}")


if __name__ == "__main__":
    main()
