# Guía de Análisis — 20260721_maslow_analytics_integrado.py

**Edgar Erasto Rodríguez Martínez — MCC UACM · versión 20260721**

---

## ⚠️ Lea esto primero

Los reportes generados con códigos anteriores están **invalidados**. El mecanismo de amistad cambió por completo (ahora es emergente y produce miles de vínculos donde antes producía cero), la protección familiar revivió y los recursos no renovables vuelven a agotarse. El experimento OFAT se **re-ejecuta completo** bajo el simulador 20260721 (ver `Guia_Escenarios_Simulacion.md`). No analice carpetas de códigos viejos.

---

## Novedades de esta versión del analizador (20260721)

Congruente con el simulador 20260721:

| Cambio | Qué trata |
|---|---|
| **Tipos de disolución** | El grafo de red distingue `examigo_olvido` (vínculo enfriado) y `examigo_cupo` (desplazado por cupo Dunbar), con estilo y leyenda propios. |
| **P8 congruente** | El análisis amigos↔longevidad cuenta **solo** vínculos vigentes (`tipo == 'amigo'`); las disoluciones no contaminan el conteo. |
| **PI-red nuevo** | `analizar_dinamica_amistades`: cuantifica formación vs. disolución por causa (olvido/cupo) y la razón disolución/formación como indicador de equilibrio. Genera `PIred_dinamica_amistades.png`. |

Correcciones heredadas de 20260716, aún vigentes:

| Fix | Qué corrige |
|---|---|
| **F** | Mapeo `tick` → `Tick` (sin él, P7 fallaba siempre). |
| **G** | Criterio de extinción robusto al muestreo cada 50 ticks (P12). |
| **H** | P8 separa amistades iniciales (tick 0) de emergentes (tick > 0). |

---

## Modo de ejecución

```bash
python 20260721_maslow_analytics_integrado.py --path "carpeta"
```

Sin `--path`, aparece el menú:

- **Modo 1** — una sola carpeta. Punto de partida de cada escenario.
- **Modo 2** — merge de varias carpetas. Pide rutas y etiquetas:

```
> E1_25 | C:\datos\E1 25 años
> E2_25 | C:\datos\E2 25 años
> listo
```

---

## FASE 1 — Por carpeta

Correr Modo 1 en cada carpeta de escenario. Renombrar inmediatamente:

```
estadisticas_completas_*.csv  →  E1_25_estadisticas.csv
```

### Validez de cada PI en carpeta individual

| PIs | Estado |
|---|---|
| P1, P2, P3, P4, P10, P11, P12, P14 | ✅ Válidos |
| P6, P7, P16, P17, P20 | ✅ Válidos solo en `edad≥25` — en `edad=5` la serie es demasiado corta |
| P8 | ✅ Válido — ahora con amistades reales |
| **PI-red** | ✅ Válido — dinámica formación/olvido/cupo |
| P5 | ⚠️ Verificar varianza tras re-ejecución |
| P9 | ⚠️ Solo informativo con `ConcentratedResources=True` |
| **P13, P15, P18, P19** | ❌ **Artefacto en carpeta individual.** Comparan contra un grupo vacío. Solo tras merge |

**P13, P15, P18 y P19 nunca se citan desde una carpeta individual.**

---

## FASE 2 — Merges (Modo 2)

| Merge | Responde |
|---|---|
| E1 + E2 (por edad) | P13 — efecto KillSwitch |
| E1 + E3 (por edad) | P15, P19 — recursos concentrados |
| E1 + E3 + E4 + E5 (por edad) | P3 — factorial 2×2 |
| E1 + E6 (por edad) | H6 — normalización por promedios |
| E1_25 + E7_40 | Efecto de la edad inicial |
| Todos E1–E6 (por edad) | P18 — diversidad de roles |

Renombrar: `estadisticas_completas_*.csv` → `MERGE_E1_E2_25_estadisticas.csv`

---

## FASE 3 — Mann-Whitney

```python
from scipy.stats import mannwhitneyu
import pandas as pd

e1 = pd.read_csv("E1_25_estadisticas.csv")["ticks_totales"]
e2 = pd.read_csv("E2_25_estadisticas.csv")["ticks_totales"]
stat, p = mannwhitneyu(e1, e2, alternative='two-sided')
print(f"U={stat:.1f}, p={p:.4f}")
```

- **Nivel A** (n=10): E1, E2, E3, E7 → prueba formal.
- **Nivel B** (n=5): E4, E5, E6 → solo magnitud del efecto.

### Métricas clave

| Columna | Mide |
|---|---|
| `ticks_totales` | Duración — depende ahora del criterio de paro (MAX_TICKS) |
| `nacimientos_totales` | Viabilidad reproductiva |
| `esperanza_vida_media` | Bienestar emergente |
| `gini_final` | Desigualdad material |
| `cv_relacional_final` | Desigualdad relacional |

---

## Verificación antes de analizar

```python
import pandas as pd, glob
d = pd.read_csv(glob.glob("relaciones_ACUMULADO_*.csv")[0])
print("amigo tick=0 :", ((d['tipo']=='amigo') & (d['tick']==0)).sum())
print("amigo tick>0 :", ((d['tipo']=='amigo') & (d['tick']>0)).sum())
print("examigo_olvido:", (d['tipo']=='examigo_olvido').sum())
print("examigo_cupo  :", (d['tipo']=='examigo_cupo').sum())
```

**`amigo tick>0` debe ser > 0** (amistades emergentes). Si da 0, algo del mecanismo no se activó o la carpeta viene de código viejo.

---

## Notas

- **Dinámica de amistades:** en corridas largas, formación y disolución tienden al equilibrio (razón disol/form ≈ 1). Es el comportamiento esperado del mecanismo emergente; no es un defecto.
- **examigo_cupo puede ser 0:** si el olvido por frecuencia mantiene a los agentes por debajo de su cupo, el cupo Dunbar casi no actúa y no se registran `examigo_cupo`. Es un resultado real, no un fallo.
- **Criterio de paro:** `ticks_totales` ya no es una variable de resultado libre — depende del `MAX_TICKS` fijado. Compare solo corridas con el mismo horizonte.
- **ERP_Promedio**: calculado contra censo mock hardcodeado. Sin validez empírica. **No citar.**
- **Validación demográfica**: al completar E1(edad=25) y E7(edad=40), contrastar contra Isle Royale, ovejas Soay y gorilas del Virunga.
