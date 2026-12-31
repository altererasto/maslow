# Método de calibración

> **Al 24 de diciembre de 2026:** la etapa 1 está en curso con las líneas base cerradas ese día (ronda 57, pilotos 355 a 374, 160 corridas, semillas 1 a 8, 30 años, edad promedio de inicio 33.5 años). Plan: `resultados_simulacion/ronda57_calibracion_30a.json`. Las 87 corridas anteriores usaron otras reglas y no cuentan.

16 dic 2026. Pedido del usuario: "En algún lugar de la tesis o registro debe quedar registrado el método (de alto nivel y a detalle) para calibrar". La versión para el lector está en `main.tex`: el resumen va en el Capítulo 4, en el párrafo "Método de calibración", y el detalle en el apéndice "Método de calibración paso a paso". Este archivo agrega lo operativo: archivos, comandos y comprobaciones.

## Cómo se corre desde el 24 dic 2026 (vigente)

El procedimiento es una opción del simulador y la tabla la calcula el Analytics. El detalle para el lector está en `main.tex`, apéndice "Método de calibración paso a paso".

- **Con menú:** correr `programas/20261015_MaslowSimulacion_optimizado.py` y elegir 2 (calibrar) o 3 (ver la tabla).
- **Sin menú:** `--calibrar [CARPETA] [--procesos N] [--si]` o `--tabla-calibracion [CARPETA]`. Solo la tabla, desde el Analytics: `--calibracion CARPETA`.
- **Qué hace solo:** etapa 1 (rejilla), ampliación de la rejilla si no encierra 1 %, etapa 2 (32 semillas) y elección. No escribe en `lineas_base.json`: la ganadora se aprueba aparte.
- **Archivos en `resultados_simulacion/calibracion_bianclada_<fecha>/`:** `plan.json` (valores y criterio, escritos antes de correr), `codigo_usado.py`, `calibracion_tabla.md` y `.csv`, `calibracion_resultado.json`.
- **Criterio:** crecimiento de 0.8 a 1.2 % al año, población final mayor que 100 personas, cero semillas extintas y, entre las que cumplan, la menor distancia de calibración.
- **Calibración vigente desde el 31 dic 2026:** `calibracion_bianclada_20261231`, con las líneas base del 31 dic, sin relleno y con la constante en −8, −7 y −6 (se amplía sola). Se lanza con `--solo-etapa1`; la etapa 2 espera aprobación.
- **Calibración anterior, sustituida:** `calibracion_bianclada_20261224_1351`. Su etapa 1 es la ronda 57 (pilotos 355 a 374).

Lo que sigue es historia del método.

**Cambio del 17 dic 2026 (decisión del usuario), manda sobre lo que sigue donde choque.** La bianclada (170) es el modelo de referencia y su meta es 1 % de crecimiento al año (Gurven y Kaplan 2007). Se prueban combinaciones de la pendiente b (MUERTE_PENDIENTE_B, la misma para muerte y reproducción) y de REPRO_C. La ordenada de la muerte se queda en 1 % anual. Entre las combinaciones que dan 1 % (a 0.2 puntos o menos, con población final mayor que la inicial) gana la de menor distancia de la pizarra. La distancia sirve a la vez para validar y para elegir. Plan concreto (18 dic): etapa 1 con b en 0.5, 1, 1.5 y 2 por REPRO_C de −8 a −4, 8 semillas; etapa 2 con el REPRO_C interpolado de cada b, 32 semillas (las mismas del OFAT). Ver bitácora, pendiente C3.

## 1. Alto nivel

- **Un parámetro, una meta.** Solo se calibra lo que no tiene un dato directo en la literatura. Hoy eso es únicamente el intercepto de la reproducción (REPRO_C), y solo en la 170 (bianclada). Su meta es la fecundidad por agente: 2.85 hijos, la mitad de los 5.7 hijos por mujer de los cazadores-recolectores (Kaplan et al. 2000, Gurven y Kaplan 2007).
- **Lo que no se calibra:**
  - La 166 (monoanclada) se reporta como un barrido de su pendiente MONOANCLA_K, sin elegir un valor (usuario, 16 dic).
  - La 159 (sin motor) no tiene sorteo, así que no tiene intercepto.
  - La mortalidad usa b = 1 y 1 % anual (Gurven y Kaplan 2007), sin ajuste.
- **Lo que sigue siendo validación:** el puntaje contra Siler, la supervivencia a los 15 años, el crecimiento, la muerte antes del año, la edad al primer hijo y la variación entre semillas. Ninguna se usa para elegir el valor (Grimm et al. 2005: un patrón usado para calibrar deja de servir como prueba).
- **Cuándo se calibra:** una sola vez, después de terminar los cambios en las líneas base. No se recalibra después de cada cambio, para no perseguir cada resultado.
- **Cuánto se refina:** no más fino que el paso de la rejilla (1 unidad de logit). Refinar más sería afinar en exceso.

## 2. Detalle

1. **Configuración fija.** El extra vigente de la línea base, tomado de `programas/utilidades_ofat/lineas_base.json` (`lineas → 170 → extra`). Solo cambia REPRO_C.
2. **Meta y criterio, escritos antes de correr.** Van en el changelog en la entrada que lanza la ronda.
3. **Rejilla.**
   - Se parte del valor vigente, que queda como control.
   - Se agregan valores con paso de 1 hacia donde indica la fecundidad medida.
   - Primera estimación del valor: REPRO_C nuevo ≈ REPRO_C actual + ln(2.85 / fecundidad medida). Se usa porque, con probabilidades semanales pequeñas, el logit casi es el logaritmo. La función `--calibrar-motores` del Analytics la calcula. La rejilla cubre ese valor con al menos un punto de cada lado.
4. **Corridas.**
   - Escena E1, 100 fundadores de 12 años, cuadrícula de 30 × 30.
   - Semillas 1011201 a 1011204, 10,950 días (30 años).
   - Cada semilla en su propio proceso, por el error del vector de edades guardado entre semillas.
   - Carpeta `resultados_simulacion/<piloto>_ronda<k>_170_reproc<valor>`, con `espec.json`, copia del código usado y `correr_una.py`. El plan de la ronda va en `resultados_simulacion/ronda<k>.json`.
5. **Comprobaciones antes de medir.**
   - Cada corrida tiene `resultado.json` con 10,950 días.
   - Los días de `datos_simulacion` no se repiten y van en orden. Esto descarta los procesos clonados.
   - Se cuentan las semillas extintas.
6. **Medición.**
   - Comando: `python programas/20261027_maslow_analytics_integrado.py --validacion-demografica <piloto>=<carpeta> ...`. Escribe `resultados_simulacion/_validacion_ronda<k>`.
   - Todo se mide desde el día 365, porque en el primer año todos los fundadores empiezan casi iguales.
   - La fecundidad por agente suma las tasas por edad de 12 a 55 años (definición de la tasa global de fecundidad).
7. **Elección.**
   - Gana el valor de la rejilla cuya fecundidad media de las 4 semillas queda más cerca de 2.85, sin semillas extintas.
   - Si dos valores quedan a la misma distancia dentro de la variación entre semillas, gana el más cercano al valor vigente, porque es el que menos cambia el modelo.
8. **Registro.**
   - El valor elegido va al extra de la 170 en `lineas_base.json`.
   - La ronda y la tabla completa van al changelog.
   - Se actualizan la pizarra (Claude Sheet) y el párrafo de la tesis con el valor final.
9. **Reporte.**
   - Las otras medidas se reportan como validación, con su referencia y su fuente, en la tabla de la pizarra y en el Capítulo 5.
   - La "distancia" de la pizarra resume esas medidas para comparar pilotos. No se usa para elegir REPRO_C.

## 3. Límites que se declaran

- La fecundidad por agente supone que todos viven hasta los 55 años. Como en el modelo los adultos mueren más que en Siler, esa cifra sobrestima los hijos que de verdad nacen. Por eso el crecimiento se reporta al lado.
- Cuatro semillas dan una idea de la variación, no un intervalo de confianza fino.
- El motor no es estacionario: un valor calibrado a 10 años no sirvió a 30 (ronda del 3 dic). Por eso se calibra a 30 años, el horizonte de las corridas oficiales.

## 4. Historia

- 2-3 dic 2026: rondas 1-4, pilotos 42-51, REPRO_C −16 con la vara más cómoda. Esa vez se miró también el crecimiento para decidir no bajar más. Desde el 16 dic el criterio queda limitado a la fecundidad, como ya decía la tesis.
- 6 dic: forma acotada, rondas 17-19, REPRO_C −6 en la bianclada.
- 16 dic: ronda 38, pilotos 211-215, REPRO_C −6 a −10 en la 170.
