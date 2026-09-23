# Simulación de la Jerarquía de Necesidades de Maslow — MCC UACM

**Edgar Erasto Rodríguez Martínez** — Maestría en Ciencias de la Computación, UACM.

Modelo basado en agentes (ABM, Mesa/Python) donde cada agente vive, satisface necesidades siguiendo la jerarquía de Maslow, se reproduce y muere según reglas demográficas explícitas. El objetivo es observar qué patrones poblacionales, sociales y económicos emergen de esas reglas individuales — sin programarlos directamente.

## Estructura de esta carpeta

- **`programas/`** — el simulador (Python/Mesa) y el programa de análisis (Analytics), más `utilidades_ofat/` (scripts para correr lotes de experimentos OFAT).
- **`resultados_simulacion/`** — salidas de cada corrida o lote, en subcarpetas `AAAAMMDD_ESCENARIO_edadX_semillaY[_factores]`.
- **`handoffs/`** — bitácoras de estado del proyecto, una por fecha; **la de fecha más reciente es la vigente**, las anteriores son historial.
- **`docs/`** — guías de uso, checklist, material de referencia (incluye el artículo original de Maslow).
- **`archivo/`** — versiones y documentos superados, ya no vigentes pero conservados por si hace falta consultarlos.
- **`scratchpad/`** — área de trabajo temporal (no versionada en git); se vacía cuando el trabajo madura y se traslada a su lugar definitivo.
- **`main.tex`, `referencias.bib`** — el documento de tesis.
- **`changelog_maslow_v3.md`** — historial detallado de cambios, tanto del simulador/analytics como de la tesis, fecha por fecha.
- **`CLAUDE.md`** — preferencias de comunicación para trabajar con Claude Code (no confundir con este archivo: ese es sobre *cómo* trabajar, este es sobre *qué es* el proyecto).

## Para retomar el trabajo

Empezar por el HANDOFF con la fecha más reciente en `handoffs/` — resume dónde quedaron las cosas y qué sigue.
