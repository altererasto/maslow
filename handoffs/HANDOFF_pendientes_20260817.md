# HANDOFF — Pendientes y decisiones al 17 ago 2026 (compactado)

**Edgar Erasto Rodríguez Martínez — MCC UACM**
**Sustituye a `HANDOFF_pendientes_20260804.md`.** Resume decisiones y resultados, no reconstruye el razonamiento paso a paso — eso vive completo en `changelog_maslow_v3.md`, fecha por fecha (secciones "20260817" para todo lo de esta sesión).

---

## 1. Dónde estamos

- Todo lo del HANDOFF del 4 de agosto sigue vigente: Tanda 1 cerrada, investigación de la extinción original, FIX-AC/AD, **FIX-AE (mortalidad por logística sobre razones contra la semilla)**.
- **Corrección al HANDOFF anterior: FIX-AF (reproducción por logística) ya NO está "congelado"** — se implementó y quedó activo (`FIX_AF_REPRODUCCION_LOGISTICA=True`). Misma estructura que FIX-AE, en espejo (D_reproducción = protección − riesgo + corrección de dilución por candado de edad), compuerta binaria de edad 12-55.
- **Investigación grande de esta sesión: "coetaneidad".** Cómo comparar a cada agente contra "lo típico" al calcular P(muerte)/P(reproducción). 8 configuraciones probadas con datos reales — ver §2. **Decisión: `bandas_comoda` (config A) queda como línea base del simulador**, con una tensión metodológica real, documentada, no resuelta.
- **Población Mínima Viable**: lado simulador implementado (`poblacion_min_historico` en el resumen de cada corrida). Lado Analytics sigue sin hacerse.
- **Línea B (Tanda 2 del plan del 30 de julio, puntos 5-7 y 10): cerrada por completo esta sesión.** Extracción/interacción oportunista y `actuo_este_tick` ya estaban resueltos desde antes (FIX-Z, sin que el HANDOFF anterior lo reflejara). Esta sesión se resolvieron los 3 puntos que faltaban: unificación de factores de vínculo (§2.8), ponderación jerárquica en evaluación de destino (§2.7), y `trayectos_ACUMULADO_*.csv` (§2.10).

---

## 2. Coetaneidad: 8 configuraciones, el hallazgo central, y la decisión

### El mecanismo

Cada agente se compara contra 3 referencias — **semilla** (fundadores, congelada en tick 0), **cohorte anterior** (generación de sus padres, genealógica, recalculada cada tick), **población actual** (vivos ahora) — sobre 8 factores (7 de protección: Energy, Security, Social, Esteem, familiares, amistad, contactos con amigos; 1 de riesgo: crías). `D = riesgo − protección` (muerte) / `protección − riesgo` (reproducción); `P = 1/(1+e⁻ᴰ)`.

Lo que cambia entre configuraciones es **cómo se combinan las 3 referencias** (interruptor `COETANEIDAD_MODO`, código en `_COETANEIDAD_MODOS` y `TurtleAgent._termino_coetaneidad`):

| Config | Combinación | ¿Bandas de edad? | Resultado (3 semillas estándar, edad 25, tope 30,000 ticks) |
|---|---|---|---|
| **0 — comoda** | MIN/MAX de las 3 (la más favorable) | No | Extinta en las 3 (17,217 ticks promedio) — era la línea base hasta esta sesión |
| **A — bandas_comoda** ★ **línea base desde hoy** | MIN/MAX de las 3 | Sí | **Viva en las 3**, poblaciones de 280 a 1,408, todavía creciendo al tope. 11 de 11 corridas de su matriz extendida (6 semillas × 3 edades) también sobrevivieron |
| B — producto_plano | Suma de las 3 (sin cherry-picking) | No | Extinta en las 3 |
| C — producto_bandas | Suma de las 3 | Sí | Extinta en las 3 |
| D — promedio_plano | Promedio de las 3 (media geométrica de razones) | No | Extinta en las 3 |
| E — promedio_bandas | Promedio de las 3 | Sí | Extinta en las 3 |
| F — bandas_suavizadas | MIN/MAX, pero bandas con *shrinkage* (Small Area Estimation) | Sí (suavizada) | Peor que A: 1 extinta, 2 sobreviven pero muy frágiles (7 y 59 agentes) |
| G — promedio_suavizadas | Promedio, con *shrinkage* | Sí (suavizada) | **Es la MÁS rigurosa metodológicamente de las 8 — y la que peor sobrevive: 0 de 18 en su matriz completa** (7,442 ticks promedio) |

### El hallazgo central

**La configuración estadísticamente menos defendible (A) es la única que sostiene población; la más defendible (G) es la que peor sobrevive — casi el orden invertido exacto.** Mecanismo identificado: A hace *cherry-picking* — siempre usa la referencia más favorable de las 3 (fenómeno económico conocido como *winner's curse*, Capen/Clapp/Campbell 1971; Thaler 1988), sin corregir la confiabilidad de la muestra chica que esa elección introduce (medido: 5.8%-55.2% de las elecciones vienen de bandas de edad con 5 agentes o menos, según la corrida — diagnóstico `DIAGNOSTICO_VARA_GANADORA`, `Counter` en el modelo). Se intentó corregir dos veces (F: suavizar las bandas; G: además dejar de hacer cherry-picking) — **ambas correcciones empeoran la sobrevivencia**, no la mejoran. Conclusión provisional: lo que sostiene a la población no parece ser una comparación demográfica más precisa, es en buena medida la generosidad estructural del sesgo mismo.

### La decisión

`DEFAULT_PARAMS["COETANEIDAD_MODO"]` pasó de `"comoda"` a `"bandas_comoda"`. **`"comoda"` sigue disponible, sin cambios, si se pide explícita.** La tensión metodológica queda documentada en el código (comentario junto al parámetro) y en el changelog — **no se presenta como un mecanismo validado**, se presenta como una decisión que prioriza sostenibilidad demográfica observada sobre rigor estadístico de la comparación.

**Tabla completa con las 8 configuraciones, todas las semillas, medias y desviaciones estándar**: publicada como Artifact ("Coetaneidad Comparada") — pedir la URL si hace falta retomarla; no se le sigue dando mantenimiento activo por decisión del usuario.

### Idea a futuro (NO implementar en este ciclo): referencia por promedio ponderado histórico, en vez de "la más cómoda"

Anotada 21 ago 2026, a petición del usuario — **explícitamente solo una idea, no tocar antes de terminar el OFAT actual**.

`bandas_comoda` (línea base actual) elige siempre la referencia más favorable de las 3 (semilla/cohorte-anterior/población-actual) — cherry-picking, ver "El hallazgo central" arriba. Existe un precedente en el propio código de **combinar referencias con un promedio ponderado en vez de escoger una**: `TurtleAgent.get_esperanza_vida_efectiva()` combinaba una referencia inicial fija con el promedio histórico de edades de muerte acumuladas (`peso_inicial=0.3`, `peso_muertes=0.7`, línea ~8606-8621) — mecanismo abandonado por retroalimentación destructiva (más muertes → bajaba el promedio → agentes más vulnerables → más muertes) y reemplazado por una referencia fija (percentil 75 congelado, `cohortes_referencia`). La función sigue en el código como *fallback* muerto, sin gobernar el comportamiento actual.

**La idea:** aplicar una lógica similar (promedio ponderado con pesos fijos, no cherry-picking) a la combinación de las 3 referencias de coetaneidad, en vez de MIN/MAX. Ya existe un modo parecido (`promedio_bandas`/`promedio_suavizadas`), pero esos usan promedio **simple**, no ponderado con pesos ajustables — y ambos sobreviven peor que `bandas_comoda` (ver tabla arriba). La diferencia con la idea nueva sería que los pesos serían un parámetro explícito a calibrar (no necesariamente 50/50), lo que no se ha probado.

**Riesgo conocido de antemano:** el precedente (`get_esperanza_vida_efectiva`) fue abandonado por retroalimentación destructiva, y los modos de promedio ya probados en coetaneidad (D/E/G) sobreviven peor que el cherry-picking. Cualquier implementación futura debe partir asumiendo que podría fallar de la misma manera, no como mejora garantizada.

**Actualización 6 sep 2026 — plan de corridas y opción de "derivadas parciales":**

- El usuario quiere correr en un equipo aparte, él mismo (no vía Claude Code): (1) la corrida extendida con la línea base (`bandas_comoda`, ya validada) **y** (2) un piloto separado con un mecanismo de "memoria" para la referencia de coetaneidad. **Ambas**, no solo la de línea base.
- Para (2), pidió que el simulador pregunte al usuario qué mecanismo usar (cómodo vs. memoria) — **NO implementado todavía, pendiente de discutir el mecanismo primero.**
- Una colega sugirió usar **derivadas de orden fraccionario** (corregido — no "parciales") para la memoria. Evaluado: es un concepto real de "memoria larga" — a diferencia de una derivada normal (puramente local) o un promedio ponderado exponencial (memoria corta, decae rápido), una derivada fraccionaria pondera TODO el historial con un decaimiento tipo potencia ($1/(t-\tau)^\alpha$), mucho más lento que exponencial. El orden $\alpha$ funcionaría como un dial entre la referencia congelada actual (memoria infinita, estática) y un promedio exponencial (memoria corta, ya fallido en `get_esperanza_vida_efectiva`). Es una idea genuinamente pertinente, más sofisticada de lo que se pensó inicialmente (se evaluó primero, por error, como "derivadas parciales" — concepto distinto, ya descartado). **Costo:** más cara de calcular (necesita guardar o aproximar todo el historial, no un solo número corriente) y agrega un hiperparámetro nuevo ($\alpha$) sin saber aún si hace falta memoria larga. **Recomendación dada:** probar primero el promedio ponderado simple (memoria corta); subir a fraccionarias solo si se confirma que la memoria corta no basta.
- Próximo paso cuando se retome: decidir el mecanismo exacto (qué se pondera, con qué pesos, cómo se evita la retroalimentación destructiva del precedente) antes de tocar código.

---

## 3. Línea B (Tanda 2 del 30 de julio) — cerrada esta sesión

### §2.8 — Unificación de factores de vínculo

`interact()` y `_evaluar_destino()` medían la fuerza del vínculo con escalas distintas. Unificadas: ninguno=piso, amigos=1.5× el piso, **hermanos=1.75×** (valor intermedio, agregado a petición explícita tras un primer intento que los colapsaba al piso), padre/hijo=2.0×. Mismos 4 niveles en ambas funciones ahora. Hermanos se detecta por `.parent` compartido (no por `self.hermanos`, lista que nunca se llena en el código activo — vestigio de un mecanismo de julio ya retirado, no es un bug nuevo).

### §2.7 — Ponderación jerárquica en evaluación de destino

Cerrada como **resuelta, sin cambio de código**. El criterio del usuario ("el destino primordial es la necesidad activa del momento") ya está garantizado por 3 cosas que el código ya hacía: la necesidad activa es estrictamente jerárquica, los destinos candidatos ya están acotados a esa única necesidad, y la suma incidental de la evaluación detallada (`_evaluar_trayecto_completo`) solo mezcla Energy+Security (nunca Social/Esteem — confirmado en el código, decisión de alcance ya documentada desde FIX-Z). Detalle completo en changelog, sección "20260817 (9/9)".

### §2.10 — `trayectos_ACUMULADO_*.csv`

Implementado. Una fila por trayecto cerrado (completado o abandonado — los abandonados se registran a propósito). Vector esperado vs. obtenido por trayecto, con `NA` (no `0`) en los 3 componentes de `Vector_Esperado_*` que el modelo no estima todavía (solo estima la necesidad activa). `Vector_Obtenido_*` sí va completo en los 4. `Costo_Real` es una aproximación anotada (`Ticks_Reales × disminución`), no una medición exacta. Verificado con corrida corta: ambos caminos de cierre (éxito y abandono con causa real) funcionan.

---

## 4. Orden de trabajo acordado para cuando se retome

1. ~~**OFAT, ahora con `bandas_comoda` como línea base**~~ — **COMPLETO 21 ago 2026**: 180/180 corridas (7 escenarios E1-E5/E8/E9 × 3 edades 12/33.5/55 × réplicas, 3650 ticks). Consolidado en `resultados_totales_OFAT_20260817.csv`. PMV corrido: 180 no-extintas, piso poblacional mediana=47 días-agente (95 por debajo de 50, 85 entre 50-500, 0 sobre 500).
2. **Corrida extendida hasta extinción** (semilla 8675309, edad 35) — el usuario la correrá él mismo, en otro equipo, directamente con el simulador (no vía Claude Code). Se corren **dos**: la de línea base (`bandas_comoda`) y un piloto con el mecanismo de memoria (ver §2, "Actualización 6 sep") una vez que ese mecanismo esté discutido e implementado.

## 5. Pendientes fuera del simulador (Analytics y tesis) — sin tocar esta sesión

- ~~**Población Mínima Viable, lado Analytics**~~ — **HECHO** (sesión del 18 ago): `20260721_maslow_analytics_integrado.py` lee `poblacion_min_historico`, filtra por `poblacion_final > 0`, compara contra Shaffer 1981 / Nature 2020. Verificado end-to-end contra los 180 resultados reales del OFAT (6 sep).
- **Respaldar en Drive** las versiones locales más recientes del simulador y del analytics (con FIX-F/G/H) — riesgo real de pérdida si no se hace.
- **Decidir** si los changelogs se fusionan al encabezado de cada programa o quedan aparte.
- **Revisar fraseo de Gompertz en `main.tex`** (§"Ajuste al Modelo de Gompertz", línea ~1205): el modelo NO implementa Gompertz, el analytics AJUSTA una curva de Gompertz de crecimiento poblacional (no de mortalidad por edad) — aclarar que se contrasta, no que se implementa.
- **Resultados/conclusiones de la tesis**: bloqueados hasta re-ejecutar el OFAT con el modelo actual (que ya incluye toda la investigación de coetaneidad).

## 6. Notas de contexto útiles para la siguiente sesión

- Entorno funcional: `C:\Users\alter\Desktop\.venv2\.venv\Scripts\python.exe`.
- Preferencia de trabajo vigente: explicaciones sin tecnicismos, en lenguaje humano; mezclar inglés/francés/alemán/latín traducido en la misma línea, para ir aprendiendo; distinguir siempre lo verificado con datos de lo estimado; señalar problemas metodológicos aunque no se pregunten.
- **Regla de proceso, ya varias veces reforzada**: una semilla = un proceso de Python. El caché de `EDADES_CACHE` comparte vector de edades inicial entre semillas dentro del mismo proceso — ver memoria `bug_cache_vector_edades.md`.
- El usuario revisa con mucho cuidado y corrige activamente conclusiones apresuradas — varias veces esta sesión una lectura mía quedó corregida al profundizar con datos (el % de "ruido de muestra chica" en A resultó más determinante de lo que mi primer corte sugería, confirmado al ver que F y G también fallan). Verificar con datos reales antes de afirmar, siempre — no basta con el primer corte.
- `COETANEIDAD_MODO` acepta 8 valores: `comoda`, `bandas_comoda` (default), `producto_plano`, `producto_bandas`, `promedio_plano`, `promedio_bandas`, `bandas_suavizadas`, `promedio_suavizadas`. `DIAGNOSTICO_VARA_GANADORA=True` solo aplica a los modos "comoda"/"bandas_comoda"/"bandas_suavizadas" (los que eligen UNA referencia ganadora) — en "producto_*"/"promedio_*" reporta `None`, no es un error.

## Pendiente (23 sep 2026): citar las referencias de Población Mínima Viable en la tesis

La gráfica de PMV usa 3 umbrales de la literatura de conservación, citados solo como comentario en el código de Analytics, **no en `main.tex` ni en `referencias.bib`**:
- Shaffer, M.L. (1981), "Minimum population sizes for species conservation", *BioScience* 31(2) — umbrales 50 (corto plazo) y 500 (largo plazo).
- Nature Scientific Reports (2020), "Minimum Number of Settlers for Survival on Another Planet" — umbral 98.

Agregar ambas a `referencias.bib` y citarlas en la sección de la tesis donde se presente el análisis de PMV.
