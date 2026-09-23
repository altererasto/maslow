# Guía rápida de simulación — 20260721_MaslowSimulacion_optimizado.py

**Edgar Erasto Rodríguez Martínez — MCC UACM · versión 20260721**

---

## ⚠️ Lea esto primero

Esta versión (20260721) incorpora una **refactorización profunda del mecanismo social** y corrige la **causa raíz** que impedía la formación de amistades desde enero de 2026 (FIX-O), además de restaurar el agotamiento de recursos no renovables (FIX-S/T/U). El comportamiento demográfico cambió de forma sustancial respecto a **cualquier** versión anterior.

**Todas las réplicas OFAT previas quedan invalidadas.** El experimento se re-ejecuta desde cero con esta versión. No mezcle carpetas de versiones distintas en ningún merge.

Razones del cambio demográfico:

- **FIX-O** revivió la protección OR familiar (padre/hermano/amigo vivo), que llevaba meses inerte: las poblaciones se sostienen más y mueren menos.
- **FIX-T/U** restauraron el consumo de recursos no renovables: la extinción por recursos vuelve a ser posible.
- El **mecanismo de amistad** es ahora enteramente emergente (antes producía cero amistades).

---

## Cambios clave de esta versión (16–21 jul 2026)

| Bloque | Qué trata |
|---|---|
| **FIX-A…E** | Registro de amistades iniciales, MAX_TICKS real, merge de huérfanos. |
| **FIX-I…M** | Contacto por **episodio de encuentro**; umbral de amistad **emergente por percentil**. |
| **FIX-O** | **Causa raíz**: `_agentes_dict` se creaba vacío y nunca se poblaba → ningún agente era localizable → cero amistades y protección familiar muerta. Corregido. |
| **FIX-P…R** | Olvido emergente + **cupo Dunbar** por deciles de contactos, con gracia y recorte gradual. Disolución por causa: `examigo_olvido` / `examigo_cupo`. |
| **FIX-S** | Condición de agotamiento de no renovables (comparaba contra el parámetro constante); totales de necesidades en la tabla. |
| **FIX-T** | **Persistencia de destino** (restaurada del NetLogo original). |
| **FIX-U** | **Transmutación condicionada**: un agente solo obtiene Seguridad de otro cuando los no renovables se agotaron. |
| **FIX-W** | **`TRANSMUTATION_SWITCH`**: enciende/apaga la transmutación. |

---

## Parámetros nuevos del mecanismo social

Todos viven en `DEFAULT_PARAMS` y están en el menú interactivo (params 38–49).

| Parámetro | Default | Qué controla |
|---|---|---|
| `UMBRAL_AMISTAD_TIPO` | `percentil` | `percentil` (emergente) o `fijo` (contraste OFAT) |
| `UMBRAL_AMISTAD_PERCENTIL` | 97 | Percentil alto para **formar** amistad |
| `AMISTAD_OLVIDO_TIPO` | `percentil` | `percentil` / `promedio` / `fijo` / `ninguno` |
| `AMISTAD_OLVIDO_PERCENTIL` | 10 | Percentil bajo para **olvidar** amistad |
| `CUPO_AMISTAD_ACTIVO` | `True` | Activa el tope Dunbar emergente |
| `CUPO_AMISTAD_DECILES` | 10 | Tramos por nivel de contactos para derivar el cupo |
| `AMISTAD_GRACIA_TICKS` / `_FRAC` | 90 / 0.10 | Gracia inicial = `max(90, 0.10·MAX_TICKS)` |
| `CUPO_RECORTE_POR_CICLO` | 1 | Recorte gradual (amigos/ciclo al exceder cupo) |
| `TRANSMUTATION_SWITCH` | `True` | Transmutación: `True` = solo con no renovables agotados; `False` = deshabilitada |

**Semántica del mecanismo:** se forma amistad si dos agentes se reencuentran más seguido que el P97 de la población; se olvida si caen por debajo del P10; y cada agente no sostiene más amigos que el promedio de socios únicos de agentes con su nivel de contactos (cupo Dunbar emergente).

---

## Tabla de escenarios (OFAT, 100 simulaciones)

| Escenario | KillSwitch | ConcentratedResources | ConcentratedStart | normalizacion_tipo | Réplicas |
|---|---|---|---|---|---|
| E1 baseline | False | False | False | percentiles | 10 + 10 |
| E2 KillSwitch | **True** | False | False | percentiles | 10 + 10 |
| E3 RecConc | False | **True** | False | percentiles | 10 + 10 |
| E4 AgtConc | False | False | **True** | percentiles | 5 + 5 |
| E5 Ambos | False | **True** | **True** | percentiles | 5 + 5 |
| E6 normProm | False | False | False | **promedios** | 5 + 5 |
| E7 edad40 | False | False | False | percentiles | 10 |

Cada escenario E1–E6 se corre en `edad=25` (y `edad=5` si se conserva ese brazo; ver nota Macondo abajo). E7 solo en `edad=40`.

---

## ⚠️ Criterio de paro: use MAX_TICKS, no extinción

**Cambio importante respecto a versiones previas.** Con la protección social/familiar funcionando, la población puede alcanzar un régimen sostenible que **no agota** los recursos y **no llega a la extinción en tiempo razonable** (corridas de semanas sin terminar). Se recomienda:

```python
"LIMIT_BY_MAX_TICKS": True,
"MAX_TICKS": 8000,     # o el horizonte fijo que se decida para el OFAT
```

Un horizonte fijo hace además que las corridas sean **comparables entre sí**, requisito de un diseño OFAT. Si se corre `LIMIT_BY_MAX_TICKS: False`, verifique que la corrida efectivamente termina antes de comprometer días de cómputo.

---

## Configuración por corrida

**1. Editar `DEFAULT_PARAMS`** según la tabla de escenarios, más el criterio de paro de arriba.

**2. Menú interactivo:**

| Prompt | Valor |
|---|---|
| Número de simulaciones | 10 (o 5 según escenario) |
| Variable independiente | **28** (edad_objetivo) |
| Método | 1 (rango) |
| Mín = Máx | **25** o **40** |
| Paso | 1 |
| Normalización | **3** = percentiles · **1** = promedios (solo E6) |
| Periodo de reporte | Enter |
| Radio de densidad | Enter (→ 3) |
| Umbral de densidad | Enter (→ 0.25) |
| Penalización Security | Enter (→ 30) |
| Penalización Social | Enter (→ 20) |

---

## Reglas irrompibles

1. **Penalizaciones de densidad: siempre Enter** (Sec=30, Soc=20). Nunca 0.
2. **Fije el criterio de paro** (MAX_TICKS) y no lo cambie entre réplicas de un mismo experimento.
3. **`DIAG_CONTACTOS_INTERVAL = 0` en producción.** Solo 50 en pilotos de calibración.
4. **E1 usa `KillSwitch=False`; E2 usa `True`.**
5. **Nunca `Ctrl+C`.** Los buffers de I/O se vuelcan al final; interrumpir pierde los datos en RAM.
6. **Una carpeta por escenario.** Nunca mezclar timestamps de corridas distintas.

---

## Verificación post-corrida (obligatoria)

```python
import pandas as pd, glob
d = pd.read_csv(glob.glob("relaciones_ACUMULADO_*.csv")[0])
print(d['tipo'].value_counts())
print("iniciales (tick 0):", (d['tick'] == 0).sum())
print("emergentes (amigo, tick>0):", ((d['tick'] > 0) & (d['tipo'] == 'amigo')).sum())
print("disueltas por olvido:", (d['tipo'] == 'examigo_olvido').sum())
print("disueltas por cupo:", (d['tipo'] == 'examigo_cupo').sum())
```

**Debe aparecer `amigo` con `tick > 0`** (amistades emergentes). Si sale cero, algo del mecanismo no se activó. También deben verse `examigo_olvido` y/o `examigo_cupo` en corridas suficientemente largas.

`ls relaciones_S*.csv` debe salir **vacío** (el merge recogió todo).

---

## Corrida piloto de calibración

Antes de las 100 de producción, para verificar el mecanismo:

```python
"DIAG_CONTACTOS_INTERVAL": 50,   # activa diagnóstico [DIAG-AMISTAD] y los mensajes de formación
"LIMIT_BY_MAX_TICKS": True,
"MAX_TICKS": 3000,
```

1 simulación, edad=25, percentiles, resto Enter. Vigile en consola:

- `[DIAG-AMISTAD]`: `FORMADAS` vs `PERDIDAS (olvido / cupo)` — deben tender al equilibrio.
- La columna `Umbral_amistad` del `diagnostico_contactos_*.csv`.
- El agotamiento de no renovables en la columna `No_Renovables_Restantes` de la tabla en tiempo real: **debe bajar** hacia 0.

**Volver a `DIAG_CONTACTOS_INTERVAL: 0` para producción.**

---

## Salidas por carpeta

| Archivo | Uso |
|---|---|
| `datos_simulacion_ACUMULADO_*.csv` | Series de tiempo — fuente principal |
| `tabla_tiempo_real_ACUMULADO_*.csv` | Estado por tick, ahora con **totales de Energy/Security/Social/Esteem** y `No_Renovables_Restantes` |
| `muertes_ACUMULADO_*.csv` | Edad y causa de muerte |
| `relaciones_ACUMULADO_*.csv` | Padre, amigo, y **examigo_olvido / examigo_cupo**, con tick |
| `cambios_energia_ACUMULADO_*.csv` | Intercambios |
| `parches_transito_ACUMULADO_*.csv` | Visitas espaciales |
| `parametros_simulacion_ACUMULADO_*.csv` | Parámetros efectivos (incluye los nuevos del mecanismo social) |
| `resultados_totales_*.csv` | Resumen por réplica |

---

## Nota sobre edad_objetivo (Macondo)

`edad_objetivo` controla la **media** de la distribución de edades iniciales, no la estructura de cohortes. El régimen `edad=5` es incoherente con un asentamiento fundacional tipo Macondo (equivaldría a un orfanato en la selva); `edad=25` produce una estructura de partida fundadora plausible. Considérese esto al interpretar los escenarios y al decidir si se conserva el brazo `edad=5`.

---

## Hardware

- LAPTOP1: AMD Ryzen 5 3500U · 24 GB RAM
- LAPTOP2: AMD Ryzen 7 PRO 5850U · 16 GB RAM

Estimación: variable según horizonte de ticks y tamaño poblacional.
