"""
PILOTO (23 nov 2026, petición del usuario): ¿qué pasa si el parto solo procede cuando el progenitor puede pagarlo?

Un solo cambio, en una COPIA del simulador (el programa vigente y las 2,087 corridas no se tocan):
  control  el código tal cual (debe reproducir exactamente las corridas del lote con la misma semilla; 23 nov: lo hace en edad 55 y no en 12 y 33.5, porque el lote se corrio en otro equipo. Por eso el control se corre completo aqui)
  A        el parto procede solo si Energía > costo (costo = 10 x número de hijo)
  B        el parto procede solo si Energía - costo >= energiaminima (10, parámetro que ya existe)

  C        DOTE (E1): el hijo n recibe (Energía - umbral) / (n + 1) y Seguridad / (n + 1); el padre pierde exactamente eso; el
           parto procede solo si la dote de Energía es >= energiaminima. Con KillSwitch activo la Energía se toma del total.
  E2ctrl   E2 (KillSwitch activo) con el código tal cual;  D = E2 con la DOTE
  C, E2ctrl y D usan una SEGUNDA copia (simulador_piloto_dote.py) y se lanzan con --filtro dote o dote_larga

Cortas: E1, edades 12/33.5/55, semillas k = 1..10 del lote (3,650 días), brazos A y B; control con k = 1 de cada edad.
Largas: E1, edad 12, semillas de E_largas k = 1..3, 10,000 días, brazos A y B.

  python piloto_parto_verifica_pago.py --lanzar [--trabajadores 7]
"""
import argparse
import csv
import json
import os
import random
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import OFAT_lanzador_1547 as lote

RAIZ = os.path.join(lote.R, "resultados_simulacion", "07_piloto_parto_verifica_pago")
COPIA = os.path.join(RAIZ, "_codigo", "simulador_piloto_parto.py")
COPIA_DOTE = os.path.join(RAIZ, "_codigo", "simulador_piloto_dote.py")
DOTE_BRAZOS = {"C": ("E1", "C"), "E2ctrl": ("E2", "control"), "D": ("E2", "C")}
ANCLA = "        nuevas_crias = len(self.children) + 1\n\n        # Crear nuevo agente."
CAMBIO = '''        nuevas_crias = len(self.children) + 1

        # PILOTO 20261123: verificar que el progenitor puede pagar el parto (único cambio)
        _costo_piloto = nuevas_crias * self.model.energiaminima
        if ((PARTO_MODO == "A" and self.recursos <= _costo_piloto)
                or (PARTO_MODO == "B" and self.recursos - _costo_piloto < self.model.energiaminima)):
            self._ultima_causa_fallo_reproduccion = "no_puede_pagar"
            return False

        # Crear nuevo agente.'''


def crear_copia():
    s = open(lote.SIM, encoding="utf-8").read()
    assert s.count(ANCLA) == 1, s.count(ANCLA)
    s = s.replace(ANCLA, CAMBIO)
    i = s.index("\nclass TurtleAgent")
    s = s[:i] + '\nPARTO_MODO = "control"   # PILOTO 20261123: lo fija el lanzador\n' + s[i:]
    os.makedirs(os.path.dirname(COPIA), exist_ok=True)
    open(COPIA, "w", encoding="utf-8").write(s)
    compile(s, COPIA, "exec")


def crear_copia_dote():
    s = open(lote.SIM, encoding="utf-8").read()

    def cambia(a, b):
        nonlocal s
        assert s.count(a) == 1, (s.count(a), a[:60])
        s = s.replace(a, b)
    cambia(ANCLA, '''        nuevas_crias = len(self.children) + 1

        # PILOTO 20261123 (brazo C): dote = disponible / (n + 1); lo que paga el padre es lo que recibe el hijo
        _dote_e = _dote_s = None
        if PARTO_MODO == "C":
            _disp = self.recursos if getattr(self.model, 'KillSwitch', False) \\
                else max(0.0, self.recursos - self.umbral_energia_personal)
            _dote_e = _disp / (nuevas_crias + 1)
            _dote_s = max(0.0, self.satisfactores["Security"]) / (nuevas_crias + 1)
            if _dote_e < self.model.energiaminima:
                self._ultima_causa_fallo_reproduccion = "dote_insuficiente"
                return False

        # Crear nuevo agente.''')
    cambia("        # Actualizar relaciones\n        self.children.append(new_agent)",
           "        if _dote_e is not None:\n            new_agent.recursos = _dote_e\n            new_agent.satisfactores[\"Security\"] = _dote_s\n"
           "            _antes = (self.recursos, self.satisfactores[\"Security\"])\n\n"
           "        # Actualizar relaciones\n        self.children.append(new_agent)")
    cambia("        self.recursos = max(0.0, self.recursos - costo_energia)\n\n        # 2. Security: DESCUENTO progresivo\n"
           "        self.satisfactores[\"Security\"] = max(0.0, self.satisfactores[\"Security\"] - costo_energia)\n",
           "        if _dote_e is not None:\n            self.recursos -= _dote_e\n            self.satisfactores[\"Security\"] -= _dote_s\n"
           "            PARTO_LOG.append((self.model.schedule.steps, self.unique_id, nuevas_crias, _antes[0], _dote_e, self.recursos, _antes[1], _dote_s,\n"
           "                              self.satisfactores[\"Security\"], new_agent.recursos, new_agent.satisfactores[\"Security\"], self.umbral_energia_personal))\n"
           "        else:\n            self.recursos = max(0.0, self.recursos - costo_energia)\n\n            # 2. Security: DESCUENTO progresivo\n"
           "            self.satisfactores[\"Security\"] = max(0.0, self.satisfactores[\"Security\"] - costo_energia)\n")
    cambia('            "Cantidad": -costo_energia,\n        })\n\n        # 20260801 FIX-AC (embudo', '            "Cantidad": -(costo_energia if _dote_e is None else _dote_e),\n        })\n\n        # 20260801 FIX-AC (embudo')
    i = s.index("\nclass TurtleAgent")
    s = s[:i] + '\nPARTO_MODO = "control"   # PILOTO 20261123: lo fija el lanzador\nPARTO_LOG = []           # registro de partos con dote\n' + s[i:]
    os.makedirs(os.path.dirname(COPIA_DOTE), exist_ok=True)
    open(COPIA_DOTE, "w", encoding="utf-8").write(s)
    compile(s, COPIA_DOTE, "exec")


def plan_completar():
    """24 nov 2026: completar a 45 réplicas por edad el control (E1 con el código del 1 nov) y C (E1 con dote, futuro E16)."""
    c = [dict(brazo=b, edad=edad, semilla=lote.semilla("E1", a, k), dias=3650)
         for k in range(11, 46) for a, edad in enumerate(lote.EDADES) for b in ("control", "C")]
    for x in c:
        x["carpeta"] = f"{x['brazo']}/E1_edad{x['edad']}_semilla{x['semilla']}"
    return c


def plan_c20():
    return [dict(brazo="C", edad=12.0, semilla=2_010_000 + k, dias=20_000,
                 carpeta=f"C/larga20_E1_edad12.0_semilla{2_010_000 + k}") for k in range(1, 4)]


def plan_dote():
    c = [dict(brazo="C", edad=12.0, semilla=2_010_000 + k, dias=10_000) for k in range(1, 4)]
    for k in range(1, 11):
        for a, edad in enumerate(lote.EDADES):
            for b, (esc, _) in DOTE_BRAZOS.items():
                c.append(dict(brazo=b, edad=edad, semilla=lote.semilla(esc, a, k), dias=3650))
    for x in c:
        x["carpeta"] = f"{x['brazo']}/{'larga_' if x['dias'] > 3650 else ''}{DOTE_BRAZOS[x['brazo']][0]}_edad{x['edad']}_semilla{x['semilla']}"
    return c


def plan():
    c = []
    for k in range(1, 4):
        for b in ("control", "B", "A"):
            c.append(dict(brazo=b, edad=12.0, semilla=2_010_000 + k, dias=10_000))
    for k in range(1, 11):
        for a, edad in enumerate(lote.EDADES):
            for b in ("control", "A", "B"):
                c.append(dict(brazo=b, edad=edad, semilla=lote.semilla("E1", a, k), dias=3650))
    for x in c:
        x["carpeta"] = f"{x['brazo']}/{'larga_' if x['dias'] > 3650 else ''}E1_edad{x['edad']}_semilla{x['semilla']}"
    return c


def una(c):
    import importlib.util
    carpeta = os.path.join(RAIZ, c["carpeta"])
    os.makedirs(carpeta, exist_ok=True)
    os.chdir(carpeta)
    esc, modo = DOTE_BRAZOS.get(c["brazo"], ("E1", c["brazo"]))
    spec = importlib.util.spec_from_file_location("sim_piloto", COPIA_DOTE if c["brazo"] in DOTE_BRAZOS else COPIA)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.PARTO_MODO = modo
    random.seed(c["semilla"])
    res, _ = mod.run_simulation_optimizada(
        sim_id=1, sim_start_time=f"OFAT_{esc}_edad{c['edad']}_semilla{c['semilla']}", N_AGENTS=100, GridSize=30,
        edad_objetivo=c["edad"], LIMIT_BY_MAX_TICKS=True, MAX_TICKS=c["dias"], FLUSH_CADA_TICKS=500, GenerateGraphs=False,
        FIX_Y_PROTECCION_ACTIVA=False, FIX_AE_MORTALIDAD_LOGISTICA=True, FIX_AF_REPRODUCCION_LOGISTICA=True,
        normalizacion_tipo="percentiles", HAZARD_DISPARO_MODO="directa", **lote.parametros(esc))
    with open("resultado.json", "w", encoding="utf-8") as f:
        json.dump({"bloque": "piloto_" + c["brazo"], "escenario": esc, "brazo": c["brazo"], "edad": c["edad"],
                   "semilla": c["semilla"], "dias": c["dias"], **res}, f, indent=2, default=str)
    if getattr(mod, "PARTO_LOG", None):
        with open("partos_dote.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow("Tick,Padre,Orden,E_antes,Dote_E,E_despues,S_antes,Dote_S,S_despues,E_hijo,S_hijo,Umbral_E".split(","))
            w.writerows(mod.PARTO_LOG)


def proceso(c):
    if os.path.exists(os.path.join(RAIZ, c["carpeta"], "resultado.json")):
        return c["carpeta"], "ya_existe", 0
    t = time.time()
    r = subprocess.run([lote.PY, os.path.abspath(__file__), "--una", json.dumps(c)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    seg = time.time() - t
    ok = r.returncode == 0 and os.path.exists(os.path.join(RAIZ, c["carpeta"], "resultado.json"))
    if not ok:
        os.makedirs(os.path.join(RAIZ, c["carpeta"]), exist_ok=True)
        open(os.path.join(RAIZ, c["carpeta"], "error.txt"), "w", encoding="utf-8").write((r.stderr or "")[-4000:])
    with open(os.path.join(RAIZ, "piloto_log.csv"), "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([time.strftime("%Y-%m-%d %H:%M:%S"), c["carpeta"], "ok" if ok else f"ERROR({r.returncode})", round(seg)])
    return c["carpeta"], "ok" if ok else "ERROR", seg


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lanzar", action="store_true")
    ap.add_argument("--trabajadores", type=int, default=7)
    ap.add_argument("--filtro", default="", help="'cortas', 'largas' o 'control'")
    ap.add_argument("--una")
    a = ap.parse_args()
    if a.una:
        una(json.loads(a.una))
        sys.exit(0)
    p = plan()
    if a.filtro == "cortas":
        p = [c for c in p if c["dias"] == 3650]
    elif a.filtro == "largas":
        p = [c for c in p if c["dias"] > 3650]
    elif a.filtro == "control":
        p = [c for c in p if c["brazo"] == "control"]
    elif a.filtro in ("completar", "c20"):
        p = plan_completar() if a.filtro == "completar" else plan_c20()
    elif a.filtro in ("dote", "dote_larga"):
        p = [c for c in plan_dote() if (c["dias"] > 3650) == (a.filtro == "dote_larga")]
        if a.lanzar and not os.path.exists(COPIA_DOTE):
            crear_copia_dote()
    print(len(p), "corridas")
    if a.lanzar:
        if not os.path.exists(COPIA):
            crear_copia()
        with ThreadPoolExecutor(a.trabajadores) as ex:
            for f in as_completed([ex.submit(proceso, c) for c in p]):
                print(*f.result(), flush=True)
