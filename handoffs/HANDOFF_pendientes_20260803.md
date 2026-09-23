# HANDOFF — Pendientes y decisiones al 3 ago 2026

**Edgar Erasto Rodríguez Martínez — MCC UACM**
**Sustituye a `HANDOFF_pendientes_20260730.md`.** Ese documento (Tanda 1) se completó y quedó documentado en `changelog_maslow_v3.md`. Este HANDOFF cierra la investigación de la extinción que siguió a Tanda 1 y abre un rediseño mayor del sistema de mortalidad (FIX-AE) — **decidido pero no implementado**, con una pregunta de diseño explícitamente abierta que hay que resolver antes de tocar código.

---

## 0. Cómo usar este documento

Orden de lectura sugerido: §1 (qué se completó desde el 30 jul), §2 (FIX-AE — la decisión central, con su pregunta abierta), §3 (tres tareas menores, no bloqueadas por FIX-AE), §4 (archivar las 20 réplicas OFAT), §5 (piloto pendiente), §6 (orden de trabajo recomendado), §7 (notas de contexto).

---

## 1. Qué se completó desde el 30 jul (resumen — detalle completo en `changelog_maslow_v3.md`)

- **Tanda 1** (FIX-Y apagado, movimiento diagonal, costo vectorial de movimiento, distancia Chebyshev, FIX-X probado): código aplicado y verificado.
- **Piloto de calibración de Tanda 1** (3,000 ticks): pasó los 3 criterios de `Guia_Escenarios_Simulacion.md`, pero la población se extinguió en el tick 1,892. Esto disparó toda la investigación siguiente.
- **Investigación de la extinción — diseño 2×2×3, 12+ celdas (A-L), semilla fija 20260730:**
  - **Hallazgo 1:** la extinción la produce FIX-Y (protección de muerte apagada), no el costo vectorial de movimiento.
  - **Hallazgo 2 (el que motiva todo lo que sigue):** la demografía del simulador es **puramente relativa/competitiva**. `_calcular_probabilidad_muerte_netlogo` y `_calcular_probabilidad_reproduccion_netlogo` (lo que llamamos **Capa 2**) mapean Rm/Rr al **cuantil** del agente dentro de la población viva — un ranking, no una tasa. Por construcción matemática la media de un cuantil ronda 0.5 sin importar las condiciones absolutas: Rr fue de 0.31 a 0.49 en las dieciocho celdas corridas (12 originales + 6 de verificación con `percentiles`) mientras los desenlaces iban de extinción total a población estable de 159. El filtro de protección de muerte (FIX-Y) era el **único término absoluto** de todo el sistema — por eso quitarlo colapsa la población: sin él, muerte y reproducción compiten en una carrera puramente relativa y pareja.
  - **Verificado con datos reales del proyecto:** el agente mediano de estos pilotos muere alrededor de los 2 años de vida simulada cuando no hay protección — la mortalidad relativa es agresiva incluso cuando "todos están igual de bien".
- **FIX-AC (disparo probabilístico del hazard de muerte/reproducción):** interruptor `HAZARD_DISPARO_MODO` (`"determinista"` default / `"acumulado"` / `"semanal"`). "Acumulado" empeora la extinción (adelanta el colapso). "Semanal" (sortea contra la probabilidad fresca de cada semana, no el acumulado) evita la extinción categórica pero no basta — sigue habiendo colapso poblacional severo sin protección.
- **Embudo de reproducción instrumentado** (`embudo_reproduccion_S*.csv`): reveló que en modo "semanal", solo 14.5-18% de quienes ganaban el sorteo de reproducción tenían la edad mínima — el resto promediaba 7-9 años, porque `edad_factor` premiaba cercanía a la mediana de edad de la población viva (sesgada joven por el 40% de la cohorte fundadora <12 años), no la elegibilidad reproductiva real.
- **FIX-AD (sorteo de reproducción restringido a edad reproductiva):** interruptor `FIX_AD_REPRO_RESTRINGIDA_EDAD`. Rango consolidado a **12-55 años** (el techo de 55 ya existía como constante muerta dentro de `ReproduccionSexual=False`, nunca aplicada al propio agente — ahora se aplica siempre, en todos los modos, independientemente del interruptor). Con el embudo arreglado (100% de conversión, edad promedio de ganadores 29-31 años, Rr sin diluir): **la población sin protección sigue colapsando casi igual** (celdas N y P terminan con 4 y 1 agentes de 100 iniciales). Confirma con la mayor limpieza posible que el cuello de botella nunca fue el embudo de reproducción — es el Hallazgo 2.
- **`normalizacion_tipo` default cambiado de `"promedios"` a `"percentiles"`** (coincide con lo que usa el OFAT real vía menú). Verificado: el Hallazgo 1 y 2 se sostienen bajo `percentiles` en las 6 celdas clave replicadas (A, D, I, J, M, N) — no son artefacto de haber corrido con `"promedios"`.
- **Limitación declarada:** los 18+ pilotos de esta investigación (A-P + verificación de percentiles) corrieron para diagnosticar mecanismo, no para producir resultados de tesis. No son comparables a las 20 réplicas OFAT conservadas (ver §4).

**Conclusión que motiva §2:** reponer la protección de muerte no es la solución — sería resolver el síntoma. La solución de fondo es que el cálculo de muerte/reproducción responda a **condiciones absolutas**, no solo al ranking relativo. Eso es un rediseño de Capa 2, no un ajuste de Capa 1 (ver el intercambio sobre `edad_factor`/curva de fecundidad vs. mapeo por cuantiles, en `changelog_maslow_v3.md`, sección de FIX-AD).

---

## 2. FIX-AE — mortalidad por logística sobre razones contra la población semilla

**Decisión del usuario, 3 ago 2026. No implementado — bloqueado en el punto marcado ABIERTO más abajo.**

Recupera y adapta la estructura de `202601202124_MaslowSimulacion.py` (versión de enero 2026, que ya tenía una fórmula logística de mortalidad). **Ese archivo no se localizó todavía en el directorio de trabajo ni en las carpetas de versiones de referencia conocidas — es el primer paso de la siguiente sesión (ver §6).**

### Los 6 puntos, tal como los especificó el usuario:

1. **Guardar la población semilla.** Extender `cohortes_referencia` (ya existe, hoy solo congela distribución de edad — ver `📊 REFERENCIA FIJA CREADA` en los logs) para congelar, al inicializar, la distribución de los **cuatro satisfactores** (Energy, Security, Social, Esteem) de la cohorte fundadora, no solo la edad.
2. **Razones a nivel individual.** Cada agente compara sus propios cuatro satisfactores contra la **mediana** de la semilla:
   `razón_energy = mi_energy / mediana_energy_semilla`, y análogo para Security, Social, Esteem. No hay multiplicador poblacional aparte — el ancla absoluta entra por el denominador (la mediana semilla es una constante fija de la corrida, no se recalcula sobre la población viva actual — ahí está la diferencia con Capa 2 actual).
3. **Producto, no suma.** Las cuatro razones se **multiplican**. Deliberadamente no-compensatorio: si un satisfactor colapsa (razón→0), arrastra el resultado entero sin importar qué tan bien estén los otros tres. Es la jerarquía de Maslow codificada en la estructura de la fórmula, no en pesos.
4. **Logística sin parámetros calibrables.** `P_muerte = 1 / (1 + exp(-D))`, con `D = riesgo - protección`, igual que en la versión de enero. **No introducir pendiente, punto medio, ni ningún número nuevo que haya que calibrar** — la forma funcional se toma tal cual de enero.
5. **Reproducción sigue desacoplada.** En enero era `P_reproducción = 1 - P_muerte`. **Eso NO se restaura** — reproducción y muerte siguen siendo procesos independientes (mismo principio ya vigente hoy).
6. **Interruptor propio.** Apaga el ranking de Capa 2 (`_calcular_probabilidad_muerte_netlogo`) y lo sustituye por esta fórmula. El ranking se **conserva comentado**, no se borra, para poder revertir.

### ABIERTO — pregunta de diseño que el usuario pidió proponer y justificar, no decidir unilateralmente

**Cómo entran al `D = riesgo - protección` los factores de familia, amistad, y los demás factores de riesgo que hoy son parte de la suma en `_calcular_Rₘ_emergente`** (familia_factor, amistad_factor, densidad_factor, etc. — los mismos que hoy se SUMAN dentro del puntaje compuesto de Capa 1).

Dos opciones sobre la mesa, ninguna elegida:
- **(a) Multiplican también**, extendiendo el producto no-compensatorio a más factores que los 4 satisfactores base.
- **(b) Se suman a `protección`**, como en la versión de enero (`D = riesgo - protección`, con protección como una suma de términos, igual que hoy).

**No se investigó cuál usaba la versión de enero real** — la sesión se interrumpió en el paso de localizar y leer `202601202124_MaslowSimulacion.py` (búsqueda por filesystem cancelada por el usuario antes de completarse; hay que retomarla, posiblemente preguntando dónde está el archivo si no aparece en una búsqueda local). **Sin leer esa fórmula original no hay base para proponer con fundamento — es el primer paso antes de poder responder esta pregunta.**

### Advertencia de severidad a instrumentar (no a decidir todavía)

Con producto, cualquier satisfactor en exactamente 0 anula toda la protección y dispara la mortalidad al máximo (D→-∞ si protección incluye el producto, o el producto de las 4 razones →0 en `riesgo`, según cómo se resuelva la pregunta ABIERTA de arriba). Es el comportamiento buscado en general, pero el usuario sospecha que puede ser **demasiado severo con Esteem** — que tiene swings aleatorios ±10×factor en `interact()` y puede tocar 0 con más frecuencia que los demás satisfactores por construcción, no por verdadera precariedad del agente. **Instrumentar en el piloto (§5):** cuántas muertes ocurren con un satisfactor exactamente en 0, desglosadas por cuál de los cuatro.

---

## 3. Tres tareas menores — NO bloqueadas por la pregunta abierta de FIX-AE, se pueden hacer en cualquier momento

**7. Consolidar el rango reproductivo 12-55 en todo el simulador.** Hoy hay definiciones distintas en al menos estos puntos (inventario a completar/verificar al retomar, puede haber más):
   - La compuerta de disparo de reproducción (`_check_reproduction_hazard_acumulado`) — **ya consolidada a 12-55**, aplicada siempre.
   - La población de referencia interna de FIX-AD (`_calcular_Rᵣ_emergente`, `_calcular_probabilidad_reproduccion_netlogo`) — **ya consolidada a 12-55**.
   - El diagnóstico (`registrar_diagnostico_demografico_acumulativo`, columnas `Rr_Promedio`/`Num_Edad_Reproductiva`) — **ya consolidado a 12-55**.
   - **Pendiente:** línea ~6670, `adultos_reproductivos` dentro de `initialize_agents()` — filtra `12*365 <= edad <= 50*365` pero el comentario dice "15-50 años" (desajuste comentario/código, señalado, no corregido). Uso: asignación de hijos a la cohorte fundadora al arrancar la simulación (no alimenta ningún reporte directamente, pero sí estructura familiar inicial).
   - **Pendiente, a decidir si aplica:** `_asignar_amistades_entre_adultos_sin_hijos` usa `edad >= 12*365` sin techo — pero es un mecanismo **social** (asignación de amistades), no reproductivo. Antes de tocarlo, confirmar con el usuario si "todo el simulador" incluye este uso o si debe quedar fuera por ser de otro dominio.

**8. Registro completo de configuración.** Ninguno de los 4 interruptores nuevos de esta sesión aparece en la salida de pantalla (`_reg_param`) ni en `parametros_simulacion_S*.csv`:
   - `FIX_Y_PROTECCION_ACTIVA`
   - `COSTO_MOVIMIENTO_VECTORIAL`
   - `HAZARD_DISPARO_MODO`
   - `FIX_AD_REPRO_RESTRINGIDA_EDAD`

   Falta añadir `_reg_param(...)` para los 4 (buscar el bloque donde se registran `TRANSMUTATION_SWITCH`/`FLUSH_CADA_TICKS` como plantilla — mismo patrón). Además: **auditar el conjunto completo de parámetros de `DEFAULT_PARAMS`** contra lo que efectivamente se imprime/registra, por si hay más gaps además de estos 4. Objetivo: cada réplica debe dejar constancia completa de su configuración exacta — precondición para que cualquier corrida futura sea reproducible y auditable sin tener que leer el script que la lanzó.

**9. Analytics — cambiar el ajuste de Gompertz de curva de crecimiento a mortalidad por edad.** Hoy `run_gompertz_fit` (en `20260721_maslow_analytics_integrado.py`, línea ~2316) ajusta `P(t) = K0·exp(-d·t - B·exp(-C·t))` sobre `Poblacion_Total` vs. `Tick` — una curva de **crecimiento poblacional**, no la ley de mortalidad de Gompertz. Cambiar a un ajuste de **mortalidad por edad**, `μ(a) = K0·exp(d·a)`, sobre la distribución de edades de muerte (candidatos de fuente: `edades_muertos`/`muertes_recientes_ages` del modelo, o el CSV `muertes_ACUMULADO_*.csv` que ya tiene `Edad_Anos` por defunción). Es la única forma de que ese ajuste realmente pruebe emergencia de orden en la mortalidad, en vez de en el tamaño de la población.

   **Redacción acordada para la tesis (transcribir tal cual, no parafrasear):** *"El modelo no programa ninguna ley de mortalidad; si la mortalidad emergente se ajusta a Gompertz —regularidad observada en poblaciones humanas muy diversas— eso constituye evidencia de que el modelo reproduce un patrón robusto del fenómeno real."* Deliberadamente **no** se afirma que "mejor ajuste = más realista": Gompertz falla conocidamente en la mortalidad infantil, en la joroba de accidentes de adultos jóvenes, y en la desaceleración de la mortalidad en la vejez — un ajuste perfecto en todo el rango de edades sería, de hecho, sospechoso. **Si el ajuste del modelo muestra esas mismas desviaciones (mortalidad infantil elevada, joroba juvenil, desaceleración en vejez), eso se documenta como un resultado MÁS fuerte que un Gompertz limpio**, no como una falla del ajuste.

---

## 4. Las 20 réplicas OFAT — archivar, no borrar

**Decisión:** quedan descartadas como brazo experimental. Tras el rediseño de FIX-AE, ya no son comparables a nada que se corra después, y el contraste antes/después que las motivó (HANDOFF §2.2 del 30 jul) **queda cancelado**.

- **No borrar.** Archivar fuera de la carpeta de trabajo, etiquetadas con la versión del simulador que las produjo.
- Sirven como **registro histórico** para la sección de iteración de diseño razonada de la tesis — documentan un estado del modelo que ya no existe, con su propio valor narrativo.
- **Consecuencia metodológica:** ya no hay obligación de conservar mecanismos apagados por defecto solo para preservar comparabilidad experimental. La protección de muerte (FIX-Y) sigue en el código — pero de aquí en adelante por razón documental/de diseño, no por requisito de un contraste activo.
- **Pendiente:** localizar dónde están físicamente las 20 réplicas — no se tocaron en esta sesión. Preguntar al usuario si no aparecen en una búsqueda del directorio de trabajo.

---

## 5. Piloto propio de FIX-AE — pendiente, bloqueado hasta resolver §2 e implementar

Diseño acordado, a ejecutar una vez FIX-AE esté implementado:

- **4 celdas, 3,000 ticks, misma semilla.** Factor 1: mecanismo de Capa 2 (ranking actual vs. logística FIX-AE). Factor 2: protección de muerte (activa/apagada). 2×2.
- **Objetivo central:** ver si con la logística la población **sobrevive sin protección** — es el propósito entero del rediseño. Si no sobrevive, el rediseño no cumplió su objetivo y hay que reabrir el diagnóstico.
- **Reportar la esperanza de vida emergente.** Si sigue rondando los 2 años (el valor observado bajo el sistema de ranking sin protección), es señal de que algo no cambió de fondo pese a la nueva fórmula.
- **Instrumentar** (ver advertencia de severidad en §2): conteo de muertes con algún satisfactor exactamente en 0, desglosado por cuál satisfactor — atención particular a si Esteem domina ese conteo.

---

## 6. Orden de trabajo recomendado para la siguiente sesión

1. Localizar `202601202124_MaslowSimulacion.py` (buscar en el directorio de trabajo, en las carpetas de versiones de referencia, o preguntar al usuario dónde está si no aparece) y leer su fórmula de mortalidad logística completa — en particular cómo incorporaba familia/amistad/riesgo respecto al producto o suma de satisfactores.
2. Con esa base, **proponer y justificar** la forma de la pregunta ABIERTA de §2 (multiplican también, o se suman a protección) — presentar antes de escribir código, como pidió el usuario.
3. Una vez resuelta esa pregunta (con aprobación del usuario): implementar FIX-AE completo, los 6 puntos de §2.
4. Las tareas menores 7, 8, 9 de §3 no dependen de lo anterior — se pueden hacer en cualquier momento, incluso antes del paso 1.
5. Localizar y archivar las 20 réplicas OFAT (§4).
6. Correr el piloto de 4 celdas de §5 y reportar esperanza de vida emergente + el conteo de muertes por satisfactor-en-cero.

---

## 7. Notas de contexto útiles para la siguiente sesión

- Entorno funcional: `C:\Users\alter\Desktop\.venv2\.venv\Scripts\python.exe` (no el `Scripts\python.exe` de la raíz de `.venv2`, que está roto). Ver memoria de proyecto "Entorno venv del simulador" para el patrón de correr una simulación puntual sin el menú interactivo.
- Preferencia de trabajo: respuestas breves y concretas; para instrucciones de ejecución, lista de pasos sin desarrollo; al referirse a un FIX por su etiqueta, anotar siempre entre paréntesis de qué trata.
- El usuario revisa el código con mucho cuidado y detecta inconsistencias metodológicas rápido (ver todo §1: cada hallazgo de esta sesión vino de que el usuario cuestionó una conclusión previa — la predicción Rr/(Rm+Rr), la atribución al filtro de edad, el "factor de tres", la dilución de Rr, la ponderación de `normalizacion_tipo`). Verificar con instrumentación antes de afirmar, no asumir.
- Todos los interruptores nuevos de esta sesión (`FIX_Y_PROTECCION_ACTIVA`, `COSTO_MOVIMIENTO_VECTORIAL`, `HAZARD_DISPARO_MODO`, `FIX_AD_REPRO_RESTRINGIDA_EDAD`) tienen default que reproduce el comportamiento de Tanda 1 — no cambian nada a menos que se pasen explícitamente en `run_simulation_optimizada(...)`.
