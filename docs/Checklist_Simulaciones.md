# Checklist de simulaciones OFAT — 20260721

> **Documento histórico.** Lista de julio de 2026. El diseño vigente está en `docs/OFAT_tabla_escenarios.md` y en la bitácora.

**Marque `[x]` cada corrida al terminarla y verificarla.**

Cada corrida barre 5 edades (5/15/25/35/45), con 10 réplicas por edad = 50 simulaciones.

En el menú:
- Número de simulaciones: **50**
- Número de **bloques: 10** (= réplicas por edad)
- Variable independiente: **28** (edad_objetivo)
- Método: **1** (rango) → mín **5**, máx **45**, paso **10**
- Normalización: **3** percentiles (o **1** promedios en E6)

Fijo en TODAS: densidad Sec=30 / Soc=20 (Enter), `DIAG_CONTACTOS_INTERVAL=0`, `LIMIT_BY_MAX_TICKS=True`, `MAX_TICKS=9125`, `TRANSMUTATION_SWITCH=True` (salvo E8).

---

## Las corridas

| # | Hecha | Escenario | KillSwitch | ConcResources | ConcStart | Normalización (menú) | Transmut. |
|---|-------|---|---|---|---|---|---|
| 1 | [ANT] | E1 baseline | False | False | False | percentiles (3) | True |
| 2 | [NVA] | E2 KillSwitch | **True** | False | False | percentiles (3) | True |
| 3 | [ ]   | E3 RecConc | False | **True** | False | percentiles (3) | True |
| 4 | [ ]   | E4 AgtConc | False | False | **True** | percentiles (3) | True |
| 5 | [ ]   | E5 Ambos | False | **True** | **True** | percentiles (3) | True |
| 6 | [ ]   | E6 normProm | False | False | False | **promedios (1)** | True |
| 7 | [ ]   | E8 TransmutOff | False | False | False | percentiles (3) | **False** |

Cada corrida = 5 edades × 10 réplicas = 50 simulaciones. E8 aísla la transmutación (idéntico a E1, transmutación apagada).

---

## Qué cambiar en `DEFAULT_PARAMS` por corrida

```python
"KillSwitch":             <ver tabla>,
"ConcentratedResources":  <ver tabla>,
"ConcentratedStart":      <ver tabla>,
"TRANSMUTATION_SWITCH":   <True, salvo E8 = False>,
```

En el **menú**: normalización 3=percentiles, 1=promedios (solo E6). Todo lo demás Enter.

---

## Secuencia exacta en el menú (todas las corridas)

1. Número de simulaciones: **50**
2. Número de bloques: **10**
3. Parámetro variable independiente: **28**
4. Método: **1** (rango)
5. Valor mínimo: **5**
6. Valor máximo: **45**
7. Tamaño de paso: **10**
8. Normalización: **3** (o **1** en E6)
9. Resto: **Enter**

> Reparto: las 50 simulaciones reciben las 5 edades de forma cíclica (sim1→5, sim2→15, …, sim6→5, …). Con 10 bloques, cada edad queda con 10 réplicas.

---

## Verificación al terminar (antes de marcar [x])

Copie `verificar.py` a la carpeta y ejecútelo, o corra:

```python
import pandas as pd, glob
d = pd.read_csv(glob.glob("relaciones_ACUMULADO_*.csv")[0])
print(d['tipo'].value_counts())
```
Debe verse `amigo` con tick>0. `dir relaciones_S*.csv` debe salir vacío. Una carpeta por corrida.
