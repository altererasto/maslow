# Historial de cambios — Simulador Maslow ABM
**Versión 3 (reconstrucción por diff completa) — 21 jul 2026**
Elaborado según `HANDOFF_historial_de_cambios.md`. Sustituye a v1 y v2: incluye simulador Python, NetLogo y analytics reconstruidos por diff.

**Etiquetas:**
- `[documentado]` — consta en comentarios del código.
- `[diff]` — reconstruido por comparación estructural entre archivos (funciones/parámetros añadidos o eliminados). Es evidencia directa del *qué*; el *porqué* solo si hay comentario.
- `[inferido]` — deducción propia; tratar con cautela.

---

## 1. Tabla resumen (hitos del simulador Python)

| Fecha | Hito | Titular |
|---|---|---|
| 20251112 | Base Python | 1,286 líneas; primera versión Mesa conservada |
| 20251206 | Kaplan-Meier + amistad NetLogo | Nacen MAX_CONTACTOS y UMBRAL_AMISTAD_NETLOGO (inertes hasta FIX-J) |
| 20251217 | Menú + diseño experimental | edad_objetivo, desigualdad, variable independiente, trucks/persons |
| 20251218 | Densidad poblacional | 5 parámetros DENSITY_* |
| 20260112 | Motor de búsqueda NetLogo | Reemplaza búsquedas simplificadas; regeneración como NetLogo |
| 20260120-22 | Muerte/reproducción rediseñadas | Diferencia bruta + logística; presión/riesgo acumulados; periodicidad 7 ticks |
| 20260127 | Arquitectura en cascada | step() jerárquico con _resolver_* (dura 2 días) |
| 20260129 | Poda + nace Rₘ/Rᵣ | Se elimina la cascada; sistema emergente de riesgo/reproducción |
| 20260201-06 | Estabilización Rₘ/Rᵣ | Factores, CSV, periodicidad, codificación |
| 20260210-17 | Protección y amistades iniciales | Protección OR familiar; amistades entre adultos sin hijos; tabla en tiempo real |
| 20260315-17 | Infraestructura GCP | Buffers de I/O, merge, compatibilidad Mesa 3.x → versión de referencia |
| 20260706-11 | Optimización y fixes | CG438592/438600, OPT-1..12, BUG-FIX 1-3+B/C, reversión, DISPLAY-FIX, MAX_TICKS |
| 20260716-19 | FIX-A..U | Refactorización de amistad/contactos, causa raíz "0 amistades", no renovables |
| 20260721 | Archivo actual | Contiene FIX-N..U (el "20260717" de Drive llega solo hasta FIX-M) |

---

## 2. Changelog del simulador (rama Python)

### 20251112 — base (1,286 líneas, 45 funciones)
`[diff]` Modelo Mesa con: búsqueda de recursos simplificada por necesidad, muerte por ruleta/probabilidad (MuerteProb), reproducción probabilística, recolección de datos por intervalos. Sin Kaplan-Meier, sin densidad, sin menú.

### 20251206 (202512062219) — Kaplan-Meier y amistad estilo NetLogo
- `[diff]` +`_init_km_survival`, `_actualizar_esperanza_vida_dinamica`: supervivencia Kaplan-Meier con probabilidades iniciales para agentes jóvenes.
- `[diff]` +`_formar_amistades_netlogo`, `_calcular_moda_contactos`; +params `MAX_CONTACTOS`, `UMBRAL_AMISTAD_NETLOGO` — **aquí nacen los dos parámetros que quedarían inertes hasta FIX-J (conexión de parámetros) del 20260716**.
- `[documentado]` Se retiran `interaccion_frecuencia`/`social_boost`/`umbral_interacciones`: "los quito para modificar la forma de crear amigos".

### 20251207–20251209 — ajustes menores
- `[diff]` 20251207: +51 líneas. 20251208: copia idéntica. 20251209: probabilidad de muerte **modificada con factores de familia y amistad** `[documentado]`.

### 20251210 — normalización por máximos
- `[diff]` +param `normalizacion_tipo`, +`_safe_max`; método de normalización por máximos y cálculo de máximo de hijos `[documentado]`.

### 20251211 — dispersión de edad inicial
- `[diff]` +`get_esperanza_vida_efectiva`, +param `UMBRAL_MUERTES_KAPLAN_MEIER`: esperanza de vida en **dos fases** (calibración inicial → dinámica) `[documentado]`.

### 20251217 — menú y diseño experimental (+1,023 líneas)
- `[diff]` +`configurar_simulaciones`, `mostrar_descripcion_parametros`, `obtener_valores_variable_independiente`: **nace el menú interactivo y la variable independiente**.
- `[diff]` +param `edad_objetivo` y `generar_edades_ajustadas`: edades con promedio exacto `[documentado]`.
- `[diff]` +`_calcular_desigualdad` (Gini/CV), visitas de parches y top-5, formas trucks/persons.

### 20251218 — espacio y densidad
- `[diff]` .py "para añadir espacio": +`registrar_parches_transito_acumulativo` (tránsito cada 30 ticks).
- `[diff]` .txt (misma fecha): +5 params `DENSITY_*`, +`_aplicar_efectos_densidad`, `_calcular_densidad_local`, `_calcular_estadisticas_densidad`; +`registrar_muerte_detallada_acumulativo`. **Nace la penalización por densidad poblacional.**

### 20260106–07 — causa de muerte y contadores corregidos
- `[diff]` +`_morir` con atributo causa de muerte; `registrar_muerte_acumulativo` `[documentado]`.
- `[documentado]` 0107: vector de edades con cache; corrección de contadores: `*_extraida` solo de parches, `*_recibida` solo de agentes; sin cruzar energía/seguridad.

### 20260112 (202601121110) — motor de búsqueda NetLogo (+577)
- `[diff]` −`_buscar_*_simplificado` / +`_motor_busqueda_netlogo`, `_identificar_necesidad_activa`, `_generar_destinos_candidatos`, `_evaluar_destino`, `_seleccionar_mejor_destino`, `_ejecutar_busqueda`.
- `[documentado]` Regeneración de renovables "como NetLogo: en TODOS los parches cada tick"; inicialización de renovables/no renovables corregida.

### 20260112 tarde — extinción masiva
- `[documentado]` Probabilidades tomadas directamente del modelo (reproducción = 1 − p_muerte) → el propio nombre registra el resultado: **extinción masiva**.
- Variante 2: +`registrar_probabilidades_detalladas_acumulativo`; todos los jóvenes con padre; hermanos para adultos sin hijos; umbral 15 años (5,475 días). El nombre registra el diagnóstico: "no penaliza sin amigos-familia" — **precursor directo del hallazgo FIX-O** `[inferido]`.

### 20260117–20260122 — rediseño de mortalidad/reproducción
- 0117: estandarización de factores (media/desviación poblacional) `[documentado]`.
- 0118: +`_calcular_probabilidad_interaccion` (ritmos sociales, frecuencias individualizadas).
- 0119: `[documentado]` "CAMBIO CRÍTICO NETLOGO": eliminar umbrales elevados y restricciones agregadas a reproducción; usar `energiaminima` directamente.
- 0120 2124: `[documentado]` **fórmula de muerte por diferencia bruta + transformación logística** (6 factores protectores, 2 de riesgo) — reemplaza la fórmula multiplicativa.
- 0121: nacimientos_30ticks; **reproducción con periodicidad fija cada 7 ticks (offset 3)** — primer uso del ciclo semanal.
- 0121 2006: `[documentado]` **presión acumulada (reproducción) y riesgo acumulado (muerte)** reemplazan el sorteo Bernoulli puntual; probabilidad mínima 1%.
- 0122 1600: `[documentado]` se eliminan las interacciones sociales artificiales; contactos con duplicados; **umbrales de amistad reducidos a 10 contactos / 5 interacciones "para formación realista"** — origen del 10/5 que FIX-M eliminaría en julio; prioridad familiar para <15 años.
- 0122 1831: reproducción ANTES de mortalidad; asignación familiar bidireccional; jerarquía estricta de necesidades; crecimiento condicional de umbrales.

### 20260127–28 — arquitectura en cascada (vida corta)
- 0127 0852 (+513): `[diff]` step() reestructurado: `_evaluar_necesidades_en_cascada` + `_resolver_energia/seguridad/social/estima` + `_acciones_secundarias`.
- 0127 1903: `[documentado]` **hazard acumulado con evaluación cada 7 ticks** para muerte y reproducción; biología siempre se ejecuta.
- 0128: extracción de renovables/no renovables "como NetLogo"; hazard acumulado solo cada 7 ticks; **dividir por 52 → probabilidad semanal**.

### 20260129 — poda mayor y nacimiento de Rₘ/Rᵣ
- 1403: +normalización por percentiles (opción 3) y mapeo por cuantiles.
- 1910 (−481): `[documentado]` comentarios "20260129 se elimina X": cae TODA la arquitectura en cascada (`_resolver_*`, `_acciones_secundarias`, `search_and_consume`, caches de destino, `_check_and_add_friend`…). **La eliminación de los caches de destino es donde se pierde la persistencia de destino del NetLogo — restituida 6 meses después por FIX-T (persistencia de destino)** `[inferido]`.
- 2355 (+1,893): `[diff]` **nace el sistema emergente Rₘ/Rᵣ**: `_calcular_R`, `norm`, referencia fija (`_crear_referencia_fija`), `_verificar_sistema_amistades`; param `density_threshold` (minúsculas) reemplaza `DENSITY_THRESHOLD` — el origen del getattr fallido que DISPLAY-FIX (a) corregiría `[inferido]`.
- `[documentado]` (citado por FIX-O): el 2026-01-30 queda registrado por primera vez el problema "Amigos_Count = 0".

### 20260201–20260206 — estabilización de Rₘ/Rᵣ
- 0201 0917: contadores de intercambio; inicialización robusta de atributos.
- 0201 1931: `[documentado]` "Amigos_Count: contar solo amigos vivos" (III.1) — primer intento sobre el "0 amistades"; columnas de factores Rₘ/Rᵣ (III.3/III.4); Rᵣ para toda la población; se eliminan checkpoints/referencias individuales, `_actualizar_esperanza_vida_dinamica`, `calcular_moda`, `_mapeo_cuantiles_probabilidad`.
- 0201 2148: claves "Rm"/"Rr" sin subíndices Unicode (problemas de codificación); signos de factores corregidos.
- 0202: periodicidad de registro 30 → 7 ticks; **agentes primero, reporte después**.
- 0203: `norm()` con déficits de toda la población; Rₘ/Rᵣ sin recorte a 0 (negativos permitidos).
- 0204–0206: tick correcto del cálculo (correcciones sucesivas hasta "current_tick % 7 == 0 DEFINITIVA"); `_calcular_probabilidad_reproduccion_netlogo`; `_registrar_factores_a_csv`; recálculo forzado si factores vacíos.

### 20260209–20260217 — protección, amistades iniciales, tabla en vivo
- 0209: reespecificación de factores: 5 de riesgo / 5 protectores; edad óptima 25 años como distancia `[documentado]`.
- 0210 (+982): `[diff]` +`_esta_protegido_de_muerte`, `_contar_familia_viva`, `_asignar_amistades_aleatorias` — **protección OR familiar/amistad portada del NetLogo "filtros duros contra muerte" (20260212)**; réplica exacta NetLogo `[documentado]`; autorrealización actualizada cada tick.
- 0216 2211 (+1,182; editado hasta el 17 feb): `[diff]` −`_asignar_amistades_aleatorias` / +`_asignar_amistades_entre_adultos_sin_hijos`; `[documentado]` 202602170904 se desactiva `_update_satisfactores` (decaimiento de SelfAct); 202602171900 tabla en tiempo real a CSV (3 bloques); distribución equitativa de renovables; capacidad máxima de regeneración; −`_find_best_renewable_patch`.

### 20260315–17 — infraestructura para GCP
- 0315: `[diff]` +buffers de I/O (`_buf_fila`, `flush_io_buffers`), `merge_sim_files`, `_ejecutar_una_simulacion`, registro de parámetros; `[documentado]` "NO modifica lógica medular".
- 0317: `[documentado]` compatibilidad Mesa 2.x/3.x: clase `RandomActivation` propia con `_get_agent_by_id`, `_next_id`, `add`, `remove` (Mesa 3 eliminó `next_id` y `find_empty`). **Versión de referencia GCP.**

### jul 2026 — ya detallado en v1 (`[documentado]`), con precisiones del diff:
- 0706: +`_escribir_metadatos_csv`; integra CG438592 (cache de posiciones por lote).
- 0707: OPT-1..12 (+`_calcular_Rm_Rr_todos`, `_calcular_densidades_todos`, `norm_vec`).
- 0708 y 0708(1): BUG-FIX (1); luego (2), (3) y **BUG-FIX-B** (vectores compartidos vía initializer del pool, +`_pool_initializer`) — B no estaba en el encabezado del 20260721.
- 0709: **BUG-FIX-C** (alinear f_edad de OPT-1 con la fórmula original) — tampoco en el encabezado.
- 0710 y 0710 1625: reversión OPT-1/6/8 escrita en código + DISPLAY-FIX a-c.
- 0711: +param `MAX_TICKS`.
- 0716 (4 archivos): base = FIX-A1..A4 (registro de amistades iniciales), B (top-5), C/D (MAX_TICKS efectivo), E (merge), I (co-presencia), J (conectar parámetros inertes); (1) = FIX-K1..K9 (contacto exige actividad); (2) = FIX-L1..L4 (episodio de encuentro); (3) = FIX-L5 (retirar `_add_contacto` residual).
- 0717 (Drive): FIX-M (umbral emergente por percentil): +`_actualizar_umbral_amistad`, +params `UMBRAL_AMISTAD_TIPO/PERCENTIL/MINIMO`. **El archivo de Drive termina aquí.**
- 0721 (actual, +794 vs 0717): `[diff]` contiene FIX-N (diagnóstico de rechazos) a FIX-U (transmutación condicionada): +`_actualizar_cupos_amistad`, `_cupo_de_agente`, `_decil_de_contactos`, `_depurar_amistades_inactivas`, `_disolver_amistad`, `_en_periodo_gracia` (FIX-Q/R: olvido y cupo Dunbar), `_destino_sigue_valido` (FIX-T: persistencia de destino); +8 params `AMISTAD_*`/`CUPO_*`. **Resuelto el misterio de los 47 KB: el "20260717" de Drive no incluye FIX-N..U; conviene respaldar el 20260721 en Drive.**

### 20260730 — Tanda 1 (HANDOFF §3, puntos 1-4 y 13)

`[documentado]` Primer bloque de cambios operado sobre `20260729_MaslowSimulacion_optimizado.py` (9,289 líneas de base) según el plan por tandas del HANDOFF vigente (ver `HANDOFF_pendientes_20260730.md`):

- **FIX-Y** (protección de muerte apagada): se comenta la invocación de `_esta_protegido_de_muerte()` en el step de muerte del agente. Se conservan intactas esa función y `_contar_familia_viva()` — es el objeto del contraste antes/después de las 20 réplicas OFAT conservadas.
- **Movimiento diagonal**: `_move_towards_target` avanza simultáneamente en ambos ejes según el signo de `dx`/`dy`, en vez de mover un solo eje por tick.
- **Costo vectorial de movimiento**: el costo de movimiento (antes solo Energy) se extiende a Security×0.08, Social×0.06, Esteem×0.04 — mismas proporciones que el metabolismo — en los 3 sitios de costo (`_move_randomly` ×2, `_move_towards_target`).
- **Distancia Chebyshev**: `_evaluar_destino` usa `max(|dx|,|dy|)` en vez de la distancia euclidiana, coherente con el movimiento diagonal de un paso por tick.
- **FIX-X probado**: corrida corta con `FLUSH_CADA_TICKS=100` y `DETENER.txt` a media corrida — detecta la señal, vuelca el buffer, termina limpio. Verificado, no solo leído.

**Piloto de calibración (3,000 ticks, protocolo de `Guia_Escenarios_Simulacion.md`):** pasó los 3 criterios (amistades emergentes, disolución por olvido, `No_Renovables_Restantes` descendente), pero la población se extinguió en el tick 1,892 de 3,000 — hallazgo que motivó la investigación de las dos secciones siguientes antes de dar la tanda por cerrada.

### 20260730-31 — Investigación de la extinción: diseño 2×2, FIX-AC y el embudo de reproducción

`[documentado]` No estaba en el plan de tandas del HANDOFF — surge de que el piloto de Tanda 1 se extinguiera mucho antes del horizonte programado. Precedente para el método: no se cambia nada más hasta explicar el colapso, siguiendo la misma lógica de ir por tandas que ya evitó mezclar FIX-Y con el costo vectorial en un solo piloto.

**Instrumentación nueva (sin cambiar comportamiento):**
- `diagnostico_demografico_S*.csv` — una fila por tick: Rm/Rr promedio, agentes que cumplen la condición real de reproducción (no la probabilidad Rr), edad promedio, agentes en edad reproductiva (15-50), nacimientos y muertes del tick desglosadas por causa. Ver `registrar_diagnostico_demografico_acumulativo`.
- `embudo_reproduccion_S*.csv` — una fila por tick, 3 etapas: ganó el sorteo/cruce de umbral de reproducción → pasó el filtro de edad≥12 → produjo un nacimiento efectivo, más la edad promedio de quienes ganan el sorteo y las causas de cualquier fallo. Ver `registrar_embudo_reproduccion_acumulativo`. `_ejecutar_reproduccion()` ahora devuelve `True`/`False` (antes no devolvía nada) para que la etapa 3 se verifique, no se asuma.

**Diseño 2×2 (Protección×Costo) × 3 modos de disparo, 12 celdas A-L, semilla fija 20260730, 3,000 ticks, N_AGENTS=100:**

| Celda | Protección | Costo | Disparo | Resultado (ticks/pob. final) |
|---|---|---|---|---|
| A | activa | energy | determinista | 3000 / 159 |
| B | apagada | energy | determinista | **1885 / 0 (extinta)** |
| C | activa | vectorial | determinista | 3000 / 143 |
| D | apagada | vectorial | determinista | **1794 / 0 (extinta)** |
| E | activa | energy | acumulado (FIX-AC) | 3000 / 81 |
| F | apagada | energy | acumulado (FIX-AC) | **296 / 0 (extinta)** |
| G | activa | vectorial | acumulado (FIX-AC) | 3000 / 48 |
| H | apagada | vectorial | acumulado (FIX-AC) | **296 / 0 (extinta)** |
| I | activa | energy | semanal (FIX-AC) | 3000 / 131 |
| J | apagada | energy | semanal (FIX-AC) | 3000 / **5** |
| K | activa | vectorial | semanal (FIX-AC) | 3000 / 111 |
| L | apagada | vectorial | semanal (FIX-AC) | 3000 / **2** |

**Hallazgo 1 — la extinción la produce FIX-Y, no el costo vectorial.** A/C (protección activa) sobreviven los 3,000 ticks con cualquier costo de movimiento; B/D (protección apagada) se extinguen con cualquier costo. El costo vectorial solo adelanta un poco la extinción (1885→1794) y sube algo la mortalidad cuando hay protección — efecto secundario real, no la causa.

**Hallazgo 2 — mecanismo: la demografía del simulador es enteramente relativa, no absoluta.** `_calcular_probabilidad_muerte_netlogo`/`_reproduccion_netlogo` mapean Rm/Rr al CUANTIL del agente dentro de la población viva — un ranking, no una tasa. Por construcción matemática, la media de un cuantil ronda 0.5 sin importar las condiciones absolutas de la población: prueba en la propia tabla, Rr va de 0.43 a 0.49 en las doce celdas mientras los desenlaces van de extinción en 296 ticks a población estable de 159. **Una predicción original de este análisis — que el reparto muerte/nacimiento debía acercarse a Rr/(Rm+Rr)≈52/48 — era inválida de origen por esta razón, no fue "falsificada": el estadístico no tiene capacidad de discriminar entre esos desenlaces.** El filtro de protección (FIX-Y) era el único término ABSOLUTO del sistema — congela por completo `riesgo_acumulado_muerte` de un agente protegido sin tocar `presion_acumulada_reproduccion` — y por eso quitarlo colapsa la población: sin ese término absoluto, muerte y reproducción compiten en una carrera puramente relativa y pareja.

**FIX-AC — disparo probabilístico del hazard de muerte/reproducción.** Interruptor `HAZARD_DISPARO_MODO` (`"determinista"` default / `"acumulado"` / `"semanal"`), en `_check_reproduction_hazard_acumulado` y su bloque gemelo de muerte:
- `"acumulado"` (celdas E-H): sortea cada evaluación semanal usando el ACUMULADO como probabilidad. Empeora el problema — adelanta la extinción de ~1800 a 296 ticks porque elimina el piso de ~364 ticks (52 semanas) que el diseño determinista daba gratis a cualquier agente antes de poder morir por este mecanismo.
- `"semanal"` (celdas I-L): sortea contra la probabilidad SEMANAL FRESCA de cada evaluación, no el acumulado — preserva la media del proceso determinista, solo añade dispersión (riesgo constante por periodo, el estándar de análisis de supervivencia). **Hallazgo firme: evita la extinción categórica** — J y L llegan a los 3,000 ticks con 5 y 2 agentes vivos, contra 0 en TODAS las demás celdas sin protección (B, D, F, H). Atribuible a que la dispersión rompe la sincronía de muertes que el acumulador determinista produce en una cohorte fundadora que envejece junta. No es viabilidad poblacional, solo una cola de supervivencia más larga.

**El mecanismo del embudo — por qué el reparto no se acercaba a la paridad ni en modo "semanal".** Instrumentando el embudo en I-L: solo 14.5-18.2% de quienes ganan el sorteo semanal de reproducción tienen ≥12 años; el resto —la mayoría— promedia **7-9 años**. `_ejecutar_reproduccion()` no tiene ninguna vía de fallo (0 fallos registrados, 100% de conversión etapa 2→3, sin tope de `MaxCrias` para uno mismo ni chequeo de energía) — el cuello de botella está enteramente en la etapa 1→2. La causa: `edad_factor` en `_calcular_Rᵣ_emergente` (línea ~2726) es `-abs(self.age - mediana)/normalizacion` — premia la cercanía a la MEDIANA de edad de la población viva, no la pertenencia a edad reproductiva. Y esa mediana está sesgada joven: el 40% de la cohorte fundadora nace con <12 años (verificado contando el vector de edades semilla, edad_objetivo=25). El sorteo semanal, entonces, premia sistemáticamente a agentes que no pueden cobrar el premio — este es el mecanismo completo detrás del "factor de tres" entre la expectativa ingenua de nacimientos (a partir de Rm/Rr promedio, asumiendo independencia edad-sorteo) y lo observado.

**Verificado explícitamente:** no hay límite superior de edad para reproducirse en el camino asexual (`AGE_MAX_REPRO_DAYS=55*365` solo filtra parejas en modo `ReproduccionSexual`, apagado por defecto) — con `edad_factor` basado en distancia a la mediana, un agente de 70 años cercano a la mediana puede ganar el sorteo sin restricción. El factor de edad es simétrico (penaliza igual 20 años arriba que 20 abajo de la mediana), no es una curva de fecundidad. Sustituirlo por una curva asimétrica (tipo Hadwiger, pico ~20-29 años) es de bajo costo de código pero depende de una decisión de diseño demográfico (forma y parámetros de la curva) — y no resolvería por sí sola el Hallazgo 2, porque el mapeo por cuantiles posterior seguiría promediando ~0.5 sin importar la forma de `edad_factor`. Evaluado, no implementado — decisión aparte.

### 20260801-02 — FIX-AD (sorteo de reproducción restringido a edad reproductiva)

`[documentado]` Interruptor `FIX_AD_REPRO_RESTRINGIDA_EDAD` (default `False`), dos cambios simultáneos cuando está encendido:
1. Los agentes fuera del rango 12-55 años no entran al proceso de reproducción en absoluto — `_check_reproduction_hazard_acumulado` retorna de inmediato, sin acumular presión ni participar del sorteo.
2. El mapeo por cuantiles de Rᵣ se normaliza exclusivamente sobre agentes en ese rango (`_calcular_probabilidad_reproduccion_netlogo`), y la población de referencia interna de `_calcular_Rᵣ_emergente` —incluida la mediana de edad de la que depende `edad_factor`— también se restringe al mismo subgrupo (`poblacion_referencia`, línea ~2607).

**Asimetría deliberada frente a muerte, documentada explícitamente en el código y aquí:** la muerte NO se toca — sigue normalizada sobre toda la población viva. Es la distinción demográfica estándar entre tasa BRUTA (mortalidad: el riesgo de morir aplica a cualquier edad, población de referencia = todos los vivos) y tasa ESPECÍFICA POR EDAD (natalidad: solo aplica a quien puede protagonizar el evento, población de referencia = solo elegibles). Cada evento demográfico usa la población de referencia que le corresponde; no es una inconsistencia entre los dos mecanismos, es la asimetría correcta.

**20260802 — techo de 55 años, aplicado SIEMPRE (todos los modos, no solo con FIX-AD encendido).** `_check_reproduction_hazard_acumulado` ya tenía una constante `AGE_MAX_REPRO_DAYS=55*365`, pero vivía dentro de `if self.model.ReproduccionSexual:` (default `False`, nunca se ejecuta en ninguna de las 16 celdas corridas) y solo filtraba candidatos a *pareja* — nunca gateaba al propio agente que dispara la reproducción. La compuerta real (`if self.age >= (12*365):`, sin techo) permitía que cualquier agente, sin importar la edad, reprodujera si ganaba el sorteo y su `edad_factor` (distancia a la mediana poblacional) resultaba favorable — un agente de 70 años cercano a la mediana podía reproducirse sin restricción. Se corrige a `12*365 <= self.age <= 55*365`, incondicional. **No se implementó una curva de fecundidad asimétrica** (evaluada, no construida — ver más abajo): con el rango 12-55 ya acotado, la mediana del grupo elegible cae cerca de los 33 años (confirmado empíricamente: edad promedio de quienes ganan el sorteo en M-P v2 = 29-31 años) y el factor simétrico de distancia-a-mediana queda razonablemente centrado sobre la vida reproductiva humana, sin el sesgo hacia los 7-9 años que producía sin techo.

**Tres definiciones de "edad reproductiva" distintas en el mismo archivo, revisadas:** (1) la compuerta de disparo, ahora 12-55 en todos los modos; (2) `adultos_reproductivos` en `initialize_agents()` (línea ~6670), `12*365 <= edad <= 50*365` — uso único de inicialización, para repartir 1-2 hijos de la cohorte fundadora <12 años a cada "adulto reproductivo" y darle a la población lazos padre-hijo desde el tick 0; no alimenta ningún reporte directamente, aunque sí determina estructura familiar que luego afecta protección y conteos de familiares. El comentario de esa línea dice "15-50 años" pero el código filtra 12-50 — comentario y código no coinciden; señalado, no corregido. (3) `_asignar_amistades_entre_adultos_sin_hijos` usa edad≥12 sin techo, para el pool de asignación de amistades iniciales — mecanismo distinto (social, no reproductivo), no tocado.

**Resultado — 4 celdas M-P, mismo diseño y semilla que I-L (modo "semanal" + FIX-AD), dos corridas:**

| Celda (≡ I-L) | Ganó sorteo | Edad prom. ganadores | Etapa 1→2 | Rr promedio | Nacimientos | Pob. final |
|---|---|---|---|---|---|---|
| I→M v1 (12+, sin techo) →v2 (12-55) | 525→131→74 | 9.1→49.6→**29.2** años | 14.5%→100%→100% | .494→—→**.467** | 76→131→74 | 131→131→102 |
| J→N v1→v2 | 140→35→27 | 7.4→38.6→**29.3** años | 15.0%→100%→100% | .446→.083→**.320** | 21→35→27 | 5→5→**4** |
| K→O v1→v2 | 433→132→97 | 9.3→46.7→**31.5** años | 18.2%→100%→100% | .492→—→**.468** | 79→132→97 | 111→135→119 |
| L→P v1→v2 | 130→27→28 | 7.5→39.7→**31.4** años | 14.6%→100%→100% | .448→.041→**.311** | 19→27→28 | 2→4→**1** |

**v1→v2 confirma la hipótesis de dilución del usuario y la cierra.** En v1 (solo piso ≥12, sin techo), Rr promedio en N/P caía a 0.083/0.041 — se leyó inicialmente como posible inestabilidad del mapeo por cuantiles con muestras pequeñas. Verificación: Rr_promedio/fracción_elegible ≈ constante en ambas celdas (no varía como para ser "inestabilidad"), confirmando dilución aritmética — pero la fracción usada en `registrar_diagnostico_demografico_acumulativo` (mi columna `Num_Edad_Reproductiva`, 15-50 años) no coincidía con la población real usada por FIX-AD (≥12 sin techo), así que la verificación inicial dio con el denominador equivocado. **Corregido:** `Rr_Promedio` y `Num_Edad_Reproductiva` ahora se calculan sobre el mismo subgrupo 12-55 que usa FIX-AD internamente — una sola definición consolidada en todo el archivo para este propósito. Con eso, Rr en N/P sube a 0.32/0.31 (v2), coherente con el ~0.5 esperado por el mapeo por cuantiles. **Retirado de las observaciones abiertas — no era inestabilidad, era una discrepancia de definiciones entre el filtro real y el diagnóstico.**

**El resultado de fondo no cambia — se confirma con más fuerza.** Con el embudo funcionando perfectamente (100% de conversión etapa 1→2, edad promedio de ganadores 29-31 años, Rr sin diluir), **N termina con 4 agentes y P con apenas 1** — P incluso peor que en v1 (4→1), porque el techo de 55 retira reproductores tardíos que antes sostenían artificialmente la población. Con el mecanismo de reproducción funcionando exactamente como debería, sin protección la población sigue camino a la extinción. Es la confirmación más limpia obtenida en esta investigación de que el cuello de botella nunca fue el embudo de reproducción: es que sin FIX-Y no hay ningún término absoluto en el sistema (Hallazgo 2). FIX-AD hace más correcto el embudo de reproducción; no sustituye lo que hacía FIX-Y.

**Declaración para tesis (petición explícita del usuario) — la demografía del modelo es puramente competitiva y comparativa, no absoluta.** La mortalidad y la fecundidad de un agente dependen de su POSICIÓN relativa frente a los demás agentes vivos (vía el mapeo por cuantiles de Capa 2, `_calcular_probabilidad_muerte_netlogo`/`_calcular_probabilidad_reproduccion_netlogo`), no de su estado absoluto de bienestar. Es un supuesto deliberado y estructural del diseño del modelo, confirmado en el Hallazgo 2 de la sección anterior (Rr entre 0.43 y 0.49 en las doce celdas A-L, sin correlación con que la población terminara extinta o estable) — no es un defecto a corregir, pero debe quedar declarado como límite del modelo: cualquier mejora generalizada en las condiciones de la población entera, por definición, no puede desplazar el promedio poblacional de Rm/Rr, porque el ranking relativo entre agentes no cambia solo porque todos mejoren por igual.

**Evaluado y explícitamente NO implementado (decisión del usuario):** curva de fecundidad asimétrica para `edad_factor` (sustituir la distancia-a-mediana simétrica por una función tipo Hadwiger con pico ~20-29 años). Costo de código bajo; el costo real es de diseño (forma y parámetros de la curva) y, más importante, no resolvería por sí sola que la demografía sea puramente relativa — el mapeo por cuantiles posterior seguiría promediando ~0.5 sin importar la forma de `edad_factor`. Para que el modelo responda a bienestar absoluto haría falta reemplazar el mapeo por cuantiles mismo (Capa 2) por una función absoluta (p. ej. sigmoide sobre el puntaje crudo) — cambio mucho mayor: afecta muerte y reproducción por igual, exige calibrar una escala absoluta que hoy no existe en ningún parámetro del modelo, y elimina la autorregulación implícita por competencia interna que el ranking provee hoy. Ninguna de las dos cosas se implementó ni se dejó preparada.

**Verificado, sin cambios de código (revisado el 20260802, ver sección siguiente):** `normalizacion_tipo` (Capa 1) NO afecta el mapeo por cuantiles de Capa 2 — ninguna de las dos funciones de Capa 2 lo referencia; ambas ordenan y rankean sin importar el modo configurado. Esto es correcto pero **responde una pregunta distinta** de la que importa para interpretar A-P: aunque Capa 2 rankea igual en cualquier modo (el Hallazgo 2 de fondo no depende de `normalizacion_tipo`), el modo SÍ determina la ponderación implícita entre los factores que se SUMAN dentro de Capa 1 antes de entrar al ranking — ver corrección abajo.

### 20260802 — `normalizacion_tipo`: corrección de la conclusión anterior y cambio de default

`[documentado]` La conclusión previa ("no vale el cómputo, descártalo") fue incompleta. Es cierto que `normalizacion_tipo` no cambia el carácter relativo del modelo (eso lo fija Capa 2, que rankea siempre). Pero dentro de Capa 1, `_calcular_Rᵣ_emergente`/`_calcular_Rₘ_emergente` SUMAN varios factores (`energia_factor + seguridad_factor + social_factor + estima_factor + familia_factor + amistad_factor + edad_factor + crias_factor + densidad_factor`) para formar el puntaje crudo que luego se rankea — y la escala de cada factor antes de sumarse determina cuánto pesa en esa suma:
- `"percentiles"` (`_calcular_normalizacion_por_percentiles`): cada factor se transforma a su propio cuantil [0,1] frente a la población — misma varianza para todos, mismo peso implícito en la suma. Verificado leyendo la función: es en sí misma un rank-transform, igual en espíritu a lo que hace Capa 2, pero aplicado factor por factor en vez de al puntaje compuesto.
- `"promedios"` (default anterior, `valor/media`): sin acotar a [0,1], la varianza de cada factor normalizado depende de la dispersión relativa (coeficiente de variación) de la variable original — el factor con más dispersión empírica domina la suma más que los demás, sin que nadie lo haya decidido así.

Es, en efecto, la ponderación implícita entre necesidades dentro de Rm y Rr — quién pesa más en decidir quién muere o se reproduce, no si el sistema es relativo o absoluto (eso ya estaba resuelto, y sigue resuelto: siempre relativo, vía Capa 2).

**Cambio: `DEFAULT_PARAMS["normalizacion_tipo"]` pasa de `"promedios"` a `"percentiles"`.** Es lo que usa el OFAT real vía el menú interactivo (`Guia_Escenarios_Simulacion.md`); el default anterior contradecía la configuración experimental real del proyecto. Corrección de consistencia, no un cambio de diseño nuevo.

**Limitación de los 16 pilotos A-P, declarada explícitamente:** todos corrieron con `normalizacion_tipo="promedios"` (ninguno de los scripts de piloto lo pasó explícitamente, así que cayeron en el default vigente en ese momento). **No son comparables con las réplicas OFAT de 20 corridas que se conservan para el contraste antes/después** (decisión §2.2 del HANDOFF), que si corrieron con `percentiles` vía el menú. Los pilotos A-P sirvieron para diagnosticar el mecanismo de la extinción (Hallazgo 1 y 2, el embudo de reproducción, FIX-AD) — ese diagnóstico es válido porque depende de Capa 2, no de la ponderación de Capa 1 — pero ningún número de A-P debe citarse como si fuera comparable a una réplica OFAT real.

**Verificación completada — Hallazgo 2 se sostiene.** Réplica de 6 celdas clave con `normalizacion_tipo="percentiles"` explícito, mismo diseño y semilla:

| Celda | `promedios` (original) | `percentiles` (verificación) |
|---|---|---|
| A (protegida) | 3000 ticks / 159 | 3000 ticks / **137** |
| D (sin protección) | **1794 / 0 (extinta)** | **1913 / 0 (extinta)** |
| I (protegida, semanal) | 3000 / 131 | 3000 / **102** |
| J (sin protección, semanal) | 3000 / **5** | 3000 / **4** |
| M (protegida, FIX-AD) | 3000 / 102 | 3000 / **125** |
| N (sin protección, FIX-AD) | 3000 / **4** | 3000 / **5** |

Las magnitudes se mueven (esperado, la ponderación de Capa 1 cambió), pero el patrón cualitativo es idéntico en las 6 celdas: con protección, población saludable de tres dígitos; sin protección, colapso a 0-5 agentes. Ningún desenlace cambió de signo entre los dos modos de normalización. El Hallazgo 1 (FIX-Y, no el costo vectorial, causa la extinción) y el Hallazgo 2 (demografía puramente relativa) no son artefactos de haber corrido con `"promedios"` — se sostienen bajo la ponderación real del OFAT.

**Nota metodológica para tesis:** con `percentiles`, las cuatro necesidades (Energy/Security/Social/Esteem, y los demás factores de Rm/Rr) pesan igual en el cálculo del hazard — una elección deliberada y no neutral sobre cómo se pondera cada necesidad de Maslow entre sí. Con `promedios`, la ponderación queda determinada por la dispersión empírica de cada variable en la población simulada, una cantidad que nadie eligió y que puede variar entre corridas según la composición poblacional del momento.

**20260803 — bug encontrado al implementar FIX-AE: el cambio de default de `normalizacion_tipo` no surtía efecto.** `run_simulation_optimizada` extraía `normalizacion_tipo` con su propio fallback hardcodeado (`params_personalizados.get("normalizacion_tipo", "promedios")`), duplicando y contradiciendo el default de `DEFAULT_PARAMS` — cualquier corrida que no pasara el parámetro explícitamente seguía cayendo en `"promedios"` pese al cambio de default. Detectado con un smoke test antes de correr el piloto de FIX-AE. Corregido: el fallback ahora lee `DEFAULT_PARAMS["normalizacion_tipo"]` en vez de un segundo valor propio. **Consecuencia:** el experimento de verificación de 6 celdas (A/D/I/J/M/N con `percentiles`) no se vio afectado porque pasó el parámetro explícitamente — sigue siendo válido — pero cualquier corrida futura que dependiera solo del cambio de default habría corrido silenciosamente con `"promedios"` sin este arreglo.

### 20260803-04 — FIX-AE (mortalidad por logística sobre razones contra la población semilla): implementado y piloteado

`[documentado]` Toda la investigación de la extinción (secciones anteriores) converge en una conclusión: reponer la protección de muerte no resuelve nada de fondo, porque el problema es que Capa 2 (`_calcular_probabilidad_muerte_netlogo`/`_calcular_probabilidad_reproduccion_netlogo`) es un ranking puro — la media de Rm/Rr ronda 0.5 por construcción sin importar las condiciones absolutas de la población. Se decide un rediseño de Capa 2 (solo muerte; reproducción no se toca): que el cálculo responda a condiciones absolutas, recuperando la estructura de una versión histórica del simulador que ya usaba una fórmula logística.

**Fórmula original localizada y leída** en `G:\Mi unidad\Maslow\Programas de simulación\202601202124 MaslowSimulacion.py` (`_calcular_probabilidad_muerte_netlogo`, líneas 807-962): `proteccion = ratio_energy+ratio_security+ratio_social+ratio_esteem` (SUMA, no producto) `+= factor_familia += factor_amistad`; `riesgo = edad_factor+crias_factor`; `D = riesgo-proteccion`; `P_muerte=1/(1+exp(-D))`; `P_reproduccion=1-P_muerte`. El ancla de los ratios era la **población viva actual** (`calcular_media(agentes_vivos)`), no una semilla congelada — es decir, la versión de enero ya era logística pero seguía siendo ciega a un declive generalizado, el mismo defecto que el ranking. Ese hallazgo (no anticipado) es la razón de que anclar a la semilla (punto 2 de la fórmula, abajo) resuelva más del problema de fondo que el cambio de suma a producto.

**Fórmula final implementada (decisión final del usuario, no la primera propuesta):**

```
D = log(max(piso, crias_factor))
    - [ log(max(piso, razón_energy))   + log(max(piso, razón_security))
      + log(max(piso, razón_social))   + log(max(piso, razón_esteem))
      + log(max(piso, factor_familia)) + log(max(piso, factor_amistad)) ]

razón_X = (mi_X + ε) / (mediana_X_semilla + ε)         # X en {energy, security, social, esteem}
factor_familia = (mis_familiares_vivos + 1) / (mediana_familiares_semilla + 1)
factor_amistad = (mis_amigos + 1) / (mediana_amigos_semilla + 1)
crias_factor   = (mis_hijos + 1) / (MaxCrias+1  si MaxCrias>0,  si no mediana_hijos_semilla + 1)

P_muerte = 1 / (1 + exp(-D)),  piso = 1e-3 (estabilidad numérica, no calibrable)
```

Decisiones que la fijaron, en orden:
1. **Todo ancla a la semilla congelada**, no solo los 4 satisfactores — también familia, amistad e hijos. Dejar unos anclados a la semilla y otros a la población viva habría producido una fórmula mitad absoluta y mitad ciega a un declive generalizado.
2. **Todo se multiplica — incluida familia/amistad — implementado en log-espacio**, matemáticamente idéntico a multiplicar pero con magnitudes comparables entre los 6 términos. Razón: sumar directamente un producto de 4 razones (que puede valer de 0.06 a 16) con un factor suelto (que puede valer 0.25 a 4) habría hecho que el peso del soporte social en la protección oscilara entre ~12% y ~97% según cómo cayeran los otros factores, sin que nadie lo hubiera decidido así — un problema de escalas incompatibles, no de si multiplicar o sumar.
3. **Corrección aceptada:** la propuesta inicial de sumar familia/amistad aparte del producto se apoyaba en la premisa de que esos factores "no castigan por sí solos" cuando el agente no tiene ninguno — falsa: `(0+1)/(referencia+1)` da 0.25, no 1.0; el aislamiento sí penaliza (consistente con Holt-Lunstad, ya citado en la tesis). El log-espacio resuelve el problema real (incompatibilidad de escalas) sin necesitar esa premisa.
4. **`edad_factor` se retira por completo** de la fórmula (no solo se ancla a semilla — se elimina). Razón metodológica, no de severidad: si la edad entra como término explícito, el resultado del eventual ajuste a Gompertz (¿la mortalidad emergente crece con la edad?) lo decide la forma que le demos al término, no el modelo — sería circular. La edad sigue afectando la mortalidad por la vía indirecta ya existente en el modelo: el factor de velocidad decae desde los 65 años hasta un piso de 0.1, un agente viejo recorre menos terreno, recolecta menos, sus razones de satisfactores caen, y su protección baja — la curva de mortalidad por edad, si aparece, es un resultado emergente, no escrito a mano.

**Implementación:** `_crear_referencia_fija()` extendida — `cohortes_referencia['semilla_satisfactores']` congela medianas de Energy/Security/Social/Esteem/familiares vivos/amigos/hijos de la cohorte fundadora, calculado DESPUÉS de que `initialize_agents()` ya asignó familia y amistades iniciales (para que las medianas de familia/amigos reflejen la estructura social ya armada). Nuevo método `_calcular_probabilidad_muerte_logistica_semilla()`, invocado desde `_calcular_probabilidad_muerte_netlogo()` cuando `FIX_AE_MORTALIDAD_LOGISTICA=True` (default `False`) — el ranking por cuantiles sigue siendo la rama activa por defecto y no se borró, solo queda detrás del interruptor apagado. Reproducción no se toca en absoluto.

**Bug encontrado y corregido al probar:** `run_simulation_optimizada` tenía un fallback propio hardcodeado `"promedios"` para `normalizacion_tipo` que anulaba en silencio el cambio de default a `"percentiles"` de la sección anterior para cualquier corrida que no lo pasara explícitamente. Corregido para leer `DEFAULT_PARAMS["normalizacion_tipo"]`. El experimento de 6 celdas de esa sección sigue siendo válido (pasó el parámetro explícito).

**Instrumentación nueva** (`diagnostico_demografico_S*.csv`, 4 columnas): `Muertes_ConEnergyCero/ConSecurityCero/ConSocialCero/ConEsteemCero` — cuenta, por tick, cuántas muertes ocurren con ese satisfactor exactamente en 0, registrado dentro de `_morir()` (no en la evaluación semanal, que corre para todos los vivos mueran o no).

**Resultado del piloto — 4 celdas, 3,000 ticks, semilla 20260730, mecanismo (ranking/FIX-AE) × protección (activa/apagada), el resto de interruptores en su default para aislar el efecto puro del mecanismo de mortalidad:**

| Celda | Mecanismo | Protección | Ticks | Pob. final | Edad prom. al morir | Edad mediana al morir |
|---|---|---|---|---|---|---|
| Q | ranking | activa | 3000 | 154 | 29.2 | 23.6 |
| R | ranking | apagada | **1913 (extinta)** | 0 | 26.2 | 19.0 |
| S | FIX-AE | activa | 3000 | 163 | 26.0 | 27.0 |
| **T** | **FIX-AE** | **apagada** | **3000 (sobrevive)** | **71** | **39.4** | **41.0** |

**El rediseño cumple su objetivo: la población sobrevive sin protección de muerte.** T no solo sobrevive los 3,000 ticks — su esperanza de vida emergente (39-41 años) es la más alta de las 4 celdas, superior a las 2 protegidas.

**Corrección formal, material para la sección de iteración de diseño razonada:** `HANDOFF_pendientes_20260803.md` afirmaba, marcado explícitamente como **"Verificado con datos reales del proyecto"**, que *"el agente mediano de estos pilotos muere alrededor de los 2 años de vida simulada cuando no hay protección"*. Esa etiqueta era incorrecta — nunca se midió la edad al morir en esos pilotos; era una extrapolación de la velocidad de extinción (ticks hasta el colapso) presentada como si fuera una medición directa. Con datos reales de la celda R de este piloto (ranking sin protección, configuración limpia, sin mezclar FIX-AC/FIX-AD): **mediana real 19.0 años, promedio 26.2 años — no 2.** Queda documentado como ejemplo concreto de una afirmación etiquetada "verificada" sin estarlo, detectada y corregida al instrumentar y medir en vez de extrapolar; no propagar la cifra de 2 años en ningún texto posterior.

**Mortalidad por grupo de edad (conteos brutos, no tasas ajustadas por exposición — ver limitación abajo):**

| Grupo | Q | R | S | T |
|---|---|---|---|---|
| 1-5 años | 6 | **36** | 1 | **1** |
| 5-12 | 1 | 6 | 0 | 8 |
| 12-18 | 1 | 7 | 3 | 4 |
| 18-30 | 7 | 14 | 10 | 17 |
| 30-45 | 3 | 13 | 3 | 9 |
| 45-65 | 5 | 17 | 1 | 18 |
| 65+ | 2 | 10 | 0 | 10 |

Bajo ranking sin protección (R), 36 de 103 muertes (35%) se concentran entre 1 y 5 años — mortalidad infantil severa. Bajo FIX-AE sin protección (T), es 1 de 67 (1.5%); las muertes se reparten hacia adultez y vejez (45-65 y 65+ suman 42% del total). Patrón cualitativamente más parecido a mortalidad humana.

**20260804 — tasas ajustadas por exposición (agente-años vividos por franja), no solo conteos brutos.** Instrumentado `exposicion_edad_S*.csv` (población viva por franja de edad, cada tick) y calculada la tasa real: muertes ÷ agente-años vividos en esa franja, por 1000.

| Franja | Q (ranking, prot.) | R (ranking, sin prot.) | S (FIX-AE, prot.) | T (FIX-AE, sin prot.) |
|---|---|---|---|---|
| 1-5 años | 18.6 | 476.3 | 2.9 | 3.6 |
| 5-12 | 5.9 | 697.2 | 0.0 | 51.8 |
| 12-18 | 27.9 | 456.6 | 96.0 | 147.3 |
| 18-30 | 84.9 | 704.3 | 110.7 | 296.7 |
| 30-45 | 31.3 | 680.6 | 36.3 | 146.1 |
| 45-65 | 39.4 | 815.4 | 7.1 | 208.5 |
| 65+ | 23.1 | 941.7 | 0.0 | 266.8 |

(Muertes por 1,000 agente-años vividos en cada franja.)

**Lectura:** R (ranking sin protección) es brutal a CUALQUIER edad — la tasa va de 476 a 942 por mil, un rango de menos de 2x entre la franja más segura y la más peligrosa. No hay un patrón claro de "más peligroso con la edad": es peligroso parejo, en cualquier edad, todo el tiempo. Confirma otra vez que ese sistema no distingue por edad, distingue por posición relativa frente a los demás.

T (FIX-AE sin protección) sí muestra una tendencia reconocible: baja en la niñez (3.6, 51.8), sube fuerte en la adultez joven (147-297), baja un poco en la edad media (146), y vuelve a subir en la vejez (209-267). No es una línea perfectamente creciente — hay un pico en 18-30 más alto que en 45-65 — pero ese tipo de "joroba" en adultos jóvenes es en sí un patrón real y documentado en poblaciones humanas (mortalidad por accidentes/riesgo en gente joven), exactamente el tipo de desviación de Gompertz que la nota metodológica de la tarea 9 anticipó como resultado válido, no como falla.

**Limitación declarada:** son pocas muertes por celda (18-103 en total, repartidas en 8 franjas) — la forma de la curva es sugerente, no una confirmación estadística sólida. Hace falta más réplicas antes de afirmar la forma con confianza.

### 20260804 — tres semillas largas de FIX-AE-solo (sin límite de ticks, sin protección, sin FIX-AD)

| Semilla | Ticks hasta el final | Años aprox. | Cómo terminó |
|---|---|---|---|
| 20260730 | 73,957 | ~202 | extinción |
| 555 | 46,150 | ~126 | detenida manualmente (`DETENER.txt`), 31 agentes vivos |
| 999 | 48,736 | ~133 | extinción |

Las tres corrieron bajo la versión de FIX-AE sin ninguna corrección por edad (mediana única de la semilla) — confirmado por hora de arranque (13:32-13:33) frente a la hora de las ediciones posteriores del simulador. **n=1 por caso** — no son tres réplicas del mismo experimento, son tres semillas distintas corridas una vez cada una; sirven para ver el orden de magnitud, no para afirmar diferencias finas entre ellas.

### 20260804 — hallazgo: 91% de las muertes entre 5 y 18 años; causa investigada y confirmada

Probando el ajuste a Gompertz con datos reales de las tres semillas (2,133 muertes), casi todas las muertes se concentraban entre 5 y 18 años. Se instrumentó `perfil_muerte_S*.csv`, `perfil_vivos_por_edad_S*.csv` y `exposicion_edad_hijos_S*.csv` para investigar la causa:

- Descartado que los que mueren en 12-18 estén objetivamente peor que sus compañeros vivos: se ven casi idénticos en sus 4 satisfactores.
- Descartado que "tener hijos joven" sea la causa principal: partiendo 12-18 en con-hijos/sin-hijos, ambos grupos mueren mucho (570 y 455 por mil) — es un agravante secundario, no la explicación de fondo.
- **Causa confirmada (hipótesis del usuario, verificada con datos):** los 4 satisfactores nacen altos (dote inicial) y se gastan con el tiempo; reconstruirlos toma años de interacción propia. Los bebés viven del dote (por eso casi no mueren); los adolescentes ya lo gastaron y no han construido el suyo — y la fórmula los compara contra la mediana de TODA la semilla, cuya edad promedio ronda los 25 años. Es un sesgo de comparación, no una carencia real de los adolescentes.

### 20260804-05 — dos intentos de corregir el sesgo de edad, probados y REVERTIDOS

**Intento 1 — franjas de edad fijas.** Comparar a cada agente contra la mediana de fundadores de su misma franja (las mismas 8 franjas usadas en el resto del archivo), con respaldo a la mediana de toda la semilla si una franja quedaba vacía (0 fundadores). Diseño confirmado con el usuario antes de programarlo — el único caso de respaldo mencionado y aprobado fue el de franja **vacía**, no el de franja con pocos fundadores pero no vacía.

Resultado (semilla 20260730, 20,000 ticks tope, con la corrección activa): sobrevivió 10,012 ticks. El grupo 12-18 mejoró (484.5→318.9 muertes por mil), pero apareció un problema nuevo en 5-12 (186.0 por mil, la mitad de todas las muertes de esa corrida). Causa verificada directamente: la franja 5-12 de la semilla fundadora tenía solo 3 fundadores — una muestra tan chica que su mediana se volvió un techo/piso poco confiable, congelado para siempre. Esto es aritmética esperable de repartir 100 fundadores en 8 franjas, no un riesgo que se hubiera anticipado con esa especificidad antes de implementar.

**Intento 2 — ponderación por cercanía de edad.** En vez de franjas fijas, comparar contra los ~100 fundadores completos, dándole más peso a los de edad parecida (kernel gaussiano, ancho = desviación estándar de edad de la propia semilla, sin parámetro calibrable nuevo). Aprobado por el usuario tras ver fallar el intento 1.

Resultado (misma semilla y condiciones, 20,000 ticks tope): sobrevivió 18,762 ticks. Mixto frente al intento 1: mejor en 5-12 (102.0 vs 186.0 por mil) y en duración, pero PEOR en 12-18 (416.1 vs 318.9 por mil).

**Ninguno de los dos intentos se comparó con réplicas — cada resultado es n=1 (una corrida por versión, una semilla).** Los números de arriba muestran el orden de magnitud del problema, no una diferencia estadísticamente establecida entre versiones.

**Decisión 20260805: revertir ambos intentos, dejarlos apagados y conservados en el código; volver a la mediana única de toda la semilla (diseño original de FIX-AE).** Motivo, señalado por el usuario: comparar a cada agente contra fundadores de su misma franja etaria reintroduce la edad en el cálculo por la puerta de atrás. `edad_factor` se había sacado de la fórmula deliberadamente para que la relación edad-mortalidad emergiera del modelo, no de una decisión de diseño nuestra (ver sección FIX-AE arriba). Pero la forma de la curva resultante bajo cualquiera de los dos intentos queda determinada en parte por dónde se pusieron los cortes de franja o cómo se ponderó — decisiones nuestras, no dinámica emergente. Es la misma circularidad que ya se había resuelto al sacar `edad_factor`, con otro disfraz, y habría contaminado el ajuste a Gompertz (pieza central de la tesis). **Hallazgo metodológico: la corrección de la referencia por cohorte de edad es incompatible con el objetivo de que la mortalidad-por-edad sea un resultado emergente, no programado.**

**Sobre el criterio de validación — corrección de marco:** no hay una disyuntiva entre "mortalidad realista" y "supervivencia poblacional" como si fueran dos objetivos en tensión. El criterio de validación de este modelo es el ajuste de la mortalidad emergente a Gompertz, no cuánto dura la población. Que revertir el sesgo de edad acorte la supervivencia (73,957→10,012 o 18,762 ticks) no es un costo a sopesar contra el beneficio de una curva más realista — es evidencia de que la supervivencia larga de la versión original probablemente se sostenía, al menos en parte, por el mismo artefacto (comparar a todos contra un típico de ~25 años, que favorece a quien ya pasó esa edad).

**Corrección al registro (autocrítica, material para la sección de iteración de diseño razonada):** en el chat, tras validar el intento 2 (ponderación), escribí que los tiempos de supervivencia (202/27/51 años, uno por versión) eran "un dato duro, no una interpretación" — incorrecto, son n=1 por versión y pueden ser en buena parte ruido; no ameritan esa etiqueta. También escribí, sobre el resultado del intento 1, que era "exactamente el riesgo que señalé antes de programar esto, y que decidiste aceptar" — revisado contra el texto exacto de la conversación, el único caso de respaldo que se mencionó y confirmó antes de implementar fue el de franja vacía (cero fundadores), no el de franja con pocos fundadores (como la de 3 que realmente causó el problema). Esa atribución fue incorrecta y queda corregida aquí.

### 20260805 — diagnóstico: 12-18 partido en con-hijos/sin-hijos, por tasa (CERRADO, inconcluso)

El intento 2026-08-04 de descartar "tener hijos joven" (ver arriba) comparó conteos brutos de muertes por grupo, no tasas ajustadas por exposición (agente-años vividos), porque en ese momento no existía instrumentación de exposición partida por con/sin hijos. Se corrió un diagnóstico limpio con el código ya revertido (mediana única, sin FIX-AD, sin protección — misma metodología que las tres semillas largas), sin límite de ticks (semilla 20260805, terminó en el tick 74,832, ~205 años, 882 muertes, 782 nacimientos — consistente con la semilla 20260730 original).

**Resultado: la comparación no se pudo hacer.** Entre 12 y 18 años, el grupo "sin hijos" pasó un total de solo 5.8 años-agente en 205 años simulados (contra 1,329.5 con hijos) — 0 muertes registradas ahí, no por ser un grupo seguro sino porque casi no existe. Bajo estas condiciones (sin FIX-AD), casi todos los adolescentes tienen hijos casi de inmediato, dejando un grupo de comparación demasiado chico para calcular una tasa confiable. Esto es consistente con el hallazgo del 4 de agosto (el ranking obliga a que alguien gane el sorteo de reproducción cada semana). El número previo de 570/455 por mil (con/sin hijos) sí tenía un grupo "sin hijos" de tamaño razonable, pero venía de una corrida que combinaba FIX-AE con FIX-AD a la vez — no aísla la variable limpiamente. **Diagnóstico cerrado sin poder confirmar ni descartar la hipótesis por esta vía** — la razón de fondo para no intervenir más aquí y pasar a FIX-AF directamente.

### 20260805 — FIX-AF implementado (reproducción por logística, espejo de FIX-AE)

Mismo mecanismo que FIX-AE, aplicado a `_calcular_probabilidad_reproduccion_netlogo`: reemplaza el mapeo por cuantiles de Rᵣ por una fórmula que compara al agente contra la MISMA mediana congelada de la cohorte fundadora que ya usa FIX-AE (reutilizada, no se calcula nada nuevo). Fórmula completa y justificación: `DEFAULT_PARAMS["FIX_AF_REPRODUCCION_LOGISTICA"]`. Puntos clave:
- Protección = las mismas 6 razones de FIX-AE (energy/security/social/esteem/familia/amistad); riesgo = crias_factor (mismo patrón que en muerte). `D = protección - riesgo` (signo invertido respecto a muerte, a propósito); `P_reproducción = 1/(1+exp(-D))`.
- `edad_factor` NO participa como término (misma razón metodológica que en muerte). La ventana 12-55 años entra como filtro de entrada binario e incondicional (no depende de `FIX_AD_REPRO_RESTRINGIDA_EDAD`).
- Densidad NO participa — decisión del usuario tras revisar dónde se usa hoy: ya penaliza Security/Social directamente cada tick (`_aplicar_efectos_densidad`, siempre activo, independiente de cualquier interruptor), y esos dos satisfactores ya son dos de las seis razones de la fórmula — agregar un término explícito de densidad contaría el mismo efecto dos veces.
- Interruptor propio (`FIX_AF_REPRODUCCION_LOGISTICA`), apagado por defecto; el ranking viejo se conserva intacto como rama por defecto.

**Verificado, no solo compilado:** 100 ticks sin errores; piloto de 3,000 ticks (semilla 20260730, sin protección, sin FIX-AD, FIX-AE+FIX-AF activos) — 78 nacimientos, 70 muertes, población entre 100 y 155, sin comportamiento degenerado. **Esto es una prueba de humo, no una validación** — falta instrumentar y correr una prueba más larga que confirme si resuelve el problema real que motivó FIX-AF (edad mediana al primer hijo de 11.997 años bajo el ranking viejo).

### 20260805-06 — validación larga de FIX-AF: crecimiento explosivo, detenido manualmente

Corrida sin límite de ticks (semilla 20260730, sin protección, sin FIX-AD, FIX-AE+FIX-AF activos) — carpeta `semilla_20260730_fixaf`. La población, que en todas las corridas de FIX-AE-solo nunca pasó de 160 agentes, llegó a más de 2,115 antes de las primeras señales de caída. La razón de crecimiento por cada 5,000 ticks subía en vez de aplanarse (~1.2x al inicio → ~1.5x hacia el tick 55,000) y la densidad ya tenía las penalizaciones por hacinamiento topadas al máximo desde hacía miles de ticks sin que eso frenara el crecimiento. **Detenida manualmente con `DETENER.txt`** en el tick 58,150 (~159 años; 1,867 agentes vivos, 4,670 muertes, 6,435 nacimientos) — no fue extinción.

**Diagnóstico de 5 preguntas del usuario, con datos y código verificados, antes de tocar nada:**
1. **Razón mediana (satisfactor propio ÷ mediana semilla) vs. tiempo — CONFIRMADA por encima de 1.** Desde el tick 1,000 en adelante, las cuatro razones oscilan pero se quedan casi siempre arriba de 1 (Energy 2.6-3.8x, Security 1.4-3.4x, Social 1.1-2.9x, Esteem 0.4-2.4x). Extraída la referencia congelada exacta de esta corrida sin re-simular completo (solo repetir la inicialización con la misma semilla): `{Energy: 10.0, Security: 9.6, Social: 7.2, Esteem: 4.8}`.
2. **Hipótesis "los fundadores mueren y coincide con el despegue" — DESCARTADA.** Los 100 fundadores (`Agente_ID` 1-100) ya habían muerto todos para el tick 5,754 (~15.8 años) — 18,000 a 24,000 ticks ANTES del despegue visible (~tick 24,000-30,000). No coinciden. Lectura alternativa (no confirmada del todo): la razón de crecimiento por 5,000 ticks sube gradualmente (~1.0-1.4x → ~1.5x), consistente con crecimiento exponencial casi desde el principio que solo se vuelve visualmente dramático a números grandes.
3. **¿La dote de un recién nacido depende del estado de los padres? NO — hallazgo de código.** `initial_resources_hatch = 1.2 × energiaminima × 4 = 48`, constante fija, igual para cualquier hijo sin importar quién sea el padre. Además, el constructor usa una fórmula DISTINTA para fundadores (`is_setup_agent=True`: Security=9.6, Social=7.2, Esteem=4.8 — coincide con la referencia congelada, por construcción) que para nacidos-en-simulación (`is_setup_agent=False`: Security=36, Social=24, Esteem=12 — 2.5x a 4.8x más alto). Ningún comentario ni entrada de changelog explica esta asimetría; no se sabe si fue intencional. **Pendiente de decisión del usuario, NO IMPLEMENTADO:** unificar usando para los fundadores las mismas "veces × energiaminima" que hoy usan los nacidos (réplica del patrón NetLogo original, según el usuario). Falta el valor exacto de "veces" por satisfactor antes de tocar código.
4. **¿La transmutación FIX-U reparte Security agente-a-agente? NO, solo mueve Energy — hallazgo de código, y probablemente incompleto.** Búsqueda exhaustiva de toda asignación a `satisfactores["Security"]` en el archivo: solo sube por extracción de parches no renovables (agotados desde el tick 1,000) o por la dote de nacimiento; nunca por intercambio entre agentes. `interact()`, cuando se llama para necesidad Security, solo transfiere `recursos` (Energy) — y en la dirección de quien busca Security HACIA quien tiene Security de sobra (sin que el buscador reciba Security a cambio). Existen atributos declarados y nunca usados (`destino_seguridad`, `security_donada`) que sugieren que se planeó un mecanismo dedicado que no se llegó a conectar. **Corrección de diseño acordada con el usuario, NO IMPLEMENTADA:** quien dona Security debe convertir la Energy que RECIBE (no la que ya tenía) en Security propia — falta la fórmula exacta de conversión antes de implementar. Consecuencia práctica: una vez que un agente nace, su Security solo puede bajar (movimiento, hacinamiento) — nunca se repone en vida salvo por parches ya agotados; la retroalimentación positiva observada en (1) viene de los nacimientos (punto 3), no de la transmutación.
5. **Renovables como límite real — NO, y esto SÍ era un bug, corregido.** `_regenerar_recursos_renovables_netlogo()` reponía `déficit × (1 − NeedsGrowthFactor)` = 99.99% del déficit POR TICK — un parche vaciado por completo volvía a estar casi lleno al tick siguiente, sin importar la magnitud del consumo. `Renovables_Restantes` se midió fijo en 1000 durante las 159 años completos de la corrida, sin una sola excepción. El usuario confirmó que el diseño original (NetLogo) era reposición fija de +1 unidad por tick, no proporcional al déficit — la tasa proporcional nunca fue un valor decidido.

**Corregido 2026-08-06 (bug, no ajuste de diseño):** `_regenerar_recursos_renovables_netlogo()` cambia de `regeneracion = deficit * (1.0 - NeedsGrowthFactor)` a reposición fija `+1.0` unidad por tick por parche, respetando el tope de capacidad de cada parche (`min(capacidad_maxima, nuevo_recurso)`, sin cambios). `NeedsGrowthFactor` deja de usarse en esta función (se conserva el parámetro por compatibilidad con el resto del modelo). Compilado y verificado.

**Decisión del usuario:** corregir SOLO (5) por ahora — un cambio a la vez, mismo protocolo que la Tanda 1. (3) y (4) quedan anotados, decididos en diseño pero sin implementar, hasta ver si el crecimiento explosivo persiste o se modera con solo este cambio. Si se modera, gran parte del problema era la comida ilimitada, no las fórmulas de reproducción/transmutación — pendiente de la corrida de validación (misma semilla, mismos interruptores, sin ningún otro cambio) para decidir la urgencia de (3) y (4).

**Severidad de Esteem — instrumentada, no confirmada.** Muertes con cada satisfactor exactamente en 0 al morir:

| Celda | Energy=0 | Security=0 | Social=0 | Esteem=0 |
|---|---|---|---|---|
| Q | 12/25 | 11/25 | 0 | 0 |
| S | 17/18 | 17/18 | 0 | 0 |
| T | 5/67 | 25/67 | 1/67 | **1/67** |

Esteem nunca domina — aparece en 0-1 muertes de un total de 18-103 en las 4 celdas. La sospecha de severidad excesiva por los swings aleatorios de `interact()` no se materializó empíricamente. Security es el satisfactor que más frecuentemente toca cero al morir (hasta 94% de las muertes en S), no Esteem. No se ajustó nada para Esteem — no hizo falta.

**20260804 — tres semillas, FIX-AE sin protección, sin límite de ticks, hasta extinción.** Objetivo doble: ver el horizonte real de supervivencia sin el tope artificial de 3,000 ticks, y probar FIX-X (volcado periódico) en una corrida larga real por primera vez desde Tanda 1. Configuración idéntica a la celda T, solo cambiando la semilla; `LIMIT_BY_MAX_TICKS=False`, `FLUSH_CADA_TICKS=1000`.

| Semilla | Ticks hasta extinción | Años simulados | Muertes | Nacimientos |
|---|---|---|---|---|
| 20260730 | 73,957 | ~202 | 878 | 778 |
| 999 | 48,736 | ~133 | 483 | 383 |
| 555 | en curso al cerrar esta sección | — | — | — |

Las dos semillas que ya terminaron sobrevivieron muchísimo más que el piloto corto (3,000 ticks ≈ 8 años) — más de 100 años, con cientos de nacimientos, varias generaciones completas — y aun así, al final, ambas se extinguieron. **FIX-X verificado en condiciones reales:** los archivos de las 3 corridas se cortaron limpiamente en múltiplos de 1,000 ticks mientras la simulación seguía corriendo, confirmando que el volcado periódico escribe a disco correctamente durante corridas largas, no solo al final.

**Consecuencia sobre el diseño experimental:** las 20 réplicas OFAT conservadas para el contraste antes/después (HANDOFF §2.2 del 30 jul) quedan descartadas como brazo experimental — tras este rediseño ya no son comparables a nada corrido después. **Archivadas 2026-08-04**, no borradas: localizadas en `G:\Mi unidad\Maslow\Resultados\20260722160242\` (100 agentes, corridas de 9,000+ ticks, 20260722, producidas por `20260721_MaslowSimulacion_optimizado.py` — un día después de la versión "0721" documentada en §2 de este changelog), renombrada a `ARCHIVO_20 replicas OFAT (version 20260721, ya no comparables tras FIX-AE) - 20260722160242` en el mismo directorio de Resultados, para que quede claramente marcada como histórica y no como un resultado activo.

**Tres tareas menores, aún pendientes de implementar (no bloqueadas por lo anterior):** (7) consolidar el rango reproductivo 12-55 en las definiciones restantes del archivo (línea ~6670 `adultos_reproductivos`, filtra 12-50 con comentario que dice 15-50); (8) registrar los interruptores de esta investigación (`FIX_Y_PROTECCION_ACTIVA`, `COSTO_MOVIMIENTO_VECTORIAL`, `HAZARD_DISPARO_MODO`, `FIX_AD_REPRO_RESTRINGIDA_EDAD`, `FIX_AE_MORTALIDAD_LOGISTICA`) en `_reg_param`/`parametros_simulacion_*.csv`, ninguno aparece hoy, y auditar el resto de parámetros por si falta alguno más; (9) cambiar el ajuste de Gompertz del analytics (`run_gompertz_fit`) de curva de crecimiento poblacional (`P(t)` vs. tick) a mortalidad por edad (`μ(a)=K0·exp(d·a)` sobre la distribución de edades de muerte, con exposición ajustada) — es la única forma de que ese ajuste pruebe emergencia de orden en la mortalidad, y ahora hay datos de un mecanismo no-ranking con los que probarlo. Redacción acordada para tesis: el modelo no programa ninguna ley de mortalidad; un ajuste a Gompertz sería evidencia de reproducir un patrón robusto de poblaciones humanas reales, sin afirmar que "mejor ajuste = más realista" — Gompertz falla conocidamente en mortalidad infantil, joroba de accidentes juveniles y desaceleración en la vejez, así que un ajuste perfecto en todo el rango sería sospechoso, y esas desviaciones (si aparecen) se documentan como resultado más fuerte, no como falla.

**Detalle completo, autocontenido para retomar desde cero:** ver `HANDOFF_pendientes_20260803.md`.

### 20260804 — hallazgo: el ranking de reproducción produce padres de 12 años; se decide FIX-AF (no implementado)

`[documentado]` El ajuste a Gompertz probado con datos reales de las 3 semillas largas (sección anterior) mostró una anomalía: 91% de las muertes (1,947 de 2,133) concentradas entre 5 y 18 años, sobre todo 12-18. Investigado con datos reales, no supuesto:

- **99.7% de quienes murieron en la banda 12-18 ya habían tenido al menos un hijo antes de morir.** De TODOS los agentes que alguna vez fueron padres en las 3 corridas, 1,426 de 1,543 (92%) murieron todavía en la banda 12-18.
- **La edad mediana al primer hijo fue 11.997 años — prácticamente el mismo día en que cumplen la edad mínima (12).**

**Diagnóstico (razonamiento del usuario, no solo mío):** el problema de fondo del ranking en reproducción no es específicamente `edad_factor` — es que el sistema **obliga a que alguien gane cada semana**, porque la probabilidad se define como posición relativa (percentil) dentro de la población viva, no como una condición absoluta. Con esa regla, siempre hay alguien en el primer lugar de la fila aunque nadie esté realmente en condiciones de reproducirse. En una población con muchos menores (como ocurre aquí, dado que la mediana de edad se sesga joven), un menor recién elegible por edad termina en ese primer lugar por descarte, no por mérito. De ahí los padres de 12 años.

**Prueba parcial — FIX-AE + FIX-AD juntos (misma semilla 20260730, 20,000 ticks tope, sin protección):** restringir la población de referencia del ranking a solo agentes 12-55 (FIX-AD, ya existente) mejora la dispersión de edades al primer hijo (mediana sube de 12.0 a 14.4 años, rango 13-54) pero **no resuelve el problema de fondo**: la banda 12-18 sigue siendo la más letal por mucho (484.5 muertes por mil agente-años, contra 220-320 en las demás bandas adultas). Efecto secundario nuevo y no buscado: la corrida se extinguió mucho más rápido (10,712 ticks / ~29 años, contra 73,957 / ~202 años sin FIX-AD) y con muchos menos nacimientos (87 contra 778) — **consistente con la explicación de fondo**: bajo ranking, restringir el grupo elegible reduce los nacimientos en proporción al tamaño del grupo, porque el promedio del cuantil sigue fijo en ~0.5 pase lo que pase (Hallazgo 2); no hay manera de que "nadie gane" cuando hace falta.

**Decisión: FIX-AF (mortalidad de la reproducción por logística), misma estructura que FIX-AE, NO implementado todavía.** Se documenta la decisión para ejecutarla después de que las corridas de FIX-AE-solo terminen de analizarse, para no invalidar esa comparación:
1. Razones de cada agente contra la mediana de la población semilla (mismo patrón que FIX-AE).
2. Producto de las razones en log-espacio (mismo patrón que FIX-AE).
3. Logística sin parámetros calibrables: `P_reproducción = 1/(1+exp(-D))`.
4. `edad_factor` (distancia a la mediana poblacional) se retira de la fórmula, por la misma razón metodológica que se retiró de la muerte: si se escribe a mano la relación entre edad y fecundidad, cualquier patrón que se mida después es el que se programó, no uno emergente.
5. La ventana dura 12-55 años se conserva, pero como **requisito de entrada** (compuerta binaria, ya existe en el código), no como término que suma o resta en el puntaje — evita el "alguien tiene que ganar" sin depender de comparar edades entre sí.
6. Interruptor propio, apagado por defecto — no toca el mecanismo de reproducción vigente hasta que se decida activarlo.

**Con logística anclada a la semilla no hay ganador obligado:** si nadie cumple las condiciones absolutas para reproducirse, nadie nace esa semana — a diferencia del ranking, donde matemáticamente siempre hay un percentil 100. Esto también podría explicar (hipótesis, no confirmada todavía) por qué restringir el grupo elegible bajo FIX-AD desplomó los nacimientos: bajo logística, cada agente conserva su propia probabilidad según su propio estado, sin necesidad de "ganarle" a nadie, así que el efecto secundario del desplome podría no repetirse.

**Investigación abierta, en curso:** por qué la banda 12-18 muere a una tasa tan alta incluso con FIX-AD activo — instrumentando qué satisfactor está en cero al morir, y comparando contra jóvenes adultos que sobreviven, para descartar que sea un artefacto de la transición de etapa (que contaminaría el ajuste a Gompertz si no se corrige antes). Resultado: ver más abajo.

### 20260810 (tarde) — renovables rediseñados con "paquetes": ley de rendimientos acelerados de Kurzweil, cita PENDIENTE de pasar a la tesis

**Nota añadida el 20260813:** esta sección faltaba en este changelog — el mecanismo y la cita completa sí estaban documentados en el código (`_extraer_renovable`, `_evaluar_destino`) y en la memoria del proyecto, pero nunca se habían escrito aquí. Se agrega ahora para que quede completo en un solo lugar.

Antes de esto (mismo día, más temprano), se había construido una "pérdida de eficiencia continua" en renovables que iba en la dirección contraria a la que quería el usuario — **revertida por completo**: los renovables vuelven a ser gratis 1:1 siempre, sin excepción, como al principio.

**Mecanismo nuevo — "paquetes":** el agente puede pagar Energy propia para sacar de un parche renovable MÁS de lo normal. Costo(k)=k (aritmético); rendimiento(k)=k! (factorial), sin ninguna constante elegida a mano — k es el número de veces que el sistema completo de no-renovables ya cambió de "era" (el mismo contador que dispara el reinicio de `precio_propio` en la transmutación de Security).

**Fundamento explícito pedido por el usuario, para citar en la tesis:**
> Kurzweil, R. (2001). "The Law of Accelerating Returns."
> Kurzweil, R. (2005). *The Singularity Is Near: When Humans Transcend Biology*. Viking.

Aclarado con el usuario: no es una fórmula única citable tal cual (Kurzweil la ajusta empíricamente distinto según el texto, sobre datos de cómputo) — lo que se tomó de la ley es su contenido matemático: la TASA de crecimiento se acelera, no solo el valor — de ahí crecimiento vía factorial (acelera) en vez de exponencial de base fija (constante).

**PENDIENTE, sigue sin resolverse (petición explícita del usuario, 20260810):** la sección de la tesis que describa este mecanismo necesita la cita completa arriba y suficiente contexto sobre la ley — el mecanismo y la cita están completos en el código y aquí, pero todavía no están redactados en el documento de tesis en sí.

De paso, se corrigió un bug relacionado: no-renovables en nivel 0 cobraban la comisión `disminucion` aunque debían ser gratis — ahora nivel 0 es 100% gratis, el costo (`10^nivel` + comisión) empieza en nivel 1.

### 20260810 — control de versiones real; bug de desbordamiento numérico corregido; ablación exhaustiva de la extinción a los 688 ticks

**Control de versiones:** hasta esta fecha `.venv2` no tenía git. Inicializado, `.gitignore` creado (excluye entorno virtual, CSV de salida, PDFs/imágenes, `DETENER.txt`, `.claude/`), usuario configurado con la identidad real. Desde aquí, cada cambio de código se comitea por separado y cada corrida experimental guarda su propia copia del `.py` usado (`shutil.copy2`) antes de correr — proceso acordado con el usuario para que cualquier resultado sea rastreable a una versión exacta del código.

**Bug real encontrado y corregido:** `_ajustar_precio_venta` crecía el precio propio de forma multiplicativa sin ningún límite (`precio_actual × (1 + magnitud)`, compuesto en cada venta ganada) — tras ~1,700 ventas ganadas consecutivas desbordaba el float64 y crasheaba la simulación. Corregido con una cota de seguridad numérica `max(1e-6, min(1e12, precio_final))`, mismo patrón que `PISO_LOG` (protección técnica, no un parámetro de diseño económico nuevo).

**Extinción a los 688 ticks, con todos los mecanismos nuevos desde `transmutacion_fix` activos — ablación de 8 factores, uno a la vez, ninguno la explica.** Se probó cada mecanismo agregado desde la última corrida larga conocida como estable (dote unificada, costo de eras, eficiencia de renovables, precios de mercado, FIX-Z) revirtiéndolo individualmente y en combinación — **ninguno, solo ni combinado, revierte la extinción temprana**. Conclusión: la causa es más sistémica, probablemente la interacción entre la fórmula de muerte/reproducción y la jerarquía estricta de Maslow, no un mecanismo aislado.

**Fórmula "híbrida" (percentil × multiplicador población/semilla) probada y descartada.** Antes de esta fecha existía la sospecha de que la fórmula FIX-AE/FIX-AF original (razones logarítmicas contra la semilla) fuera insuficiente por sí sola. Se construyó una fórmula alterna que combina el percentil de cada agente dentro de la población viva con un multiplicador población-actual/semilla, y se probó exhaustivamente (humo, 5,000 ticks, comparación directa) — **el usuario predijo correctamente, antes de ver el resultado, que no resolvería el problema**: solo retrasa el colapso (660 → 1,318 ticks), no lo evita. Revertida a la fórmula original; el código híbrido se conserva como referencia histórica/inactiva (`_formula_hibrida_20260810_desactivada` y su espejo de reproducción), no se borra ni se llama desde ningún lado.

**Regla permanente confirmada por el usuario, para no perderla en ningún rediseño futuro:** *"cuando un agente tiene energía = 0, debe morir, independientemente de lo demás que digamos"* — no es negociable ni depende del modo de disparo del hazard.

### 20260811 — modo "directa" (evaluación sin acumular); validación completa; simetría exacta P(reproducción)=1−P(muerte); crías_factor: v2 probada y revertida a v1

**Modo de disparo "directa" (nuevo, ahora default):** hasta esta fecha el disparo de muerte/reproducción se acumulaba semana a semana (`riesgo_acumulado_muerte`/`presion_acumulada_reproduccion`) hasta cruzar 1.0 (modo "determinista"). Por instrucción del usuario, se agregó un cuarto modo que evalúa la probabilidad semanal (`P/52`) directamente contra un sorteo aleatorio cada vez, sin acumular nada — los 3 modos anteriores (determinista/acumulado/semanal) se conservan intactos en el código como históricos/inactivos, no se borran. **Corrección durante la implementación:** la primera versión usaba la probabilidad SIN dividir entre 52 — el usuario lo detectó de inmediato por el colapso catastrófico en la prueba de humo (extinción en 37 ticks) y corrigió: *"continua dividiendo por 52 la probabilidad antes de aplicar el sorteo, pero sin acumularla"*. Con la corrección, "directa" es funcionalmente idéntico al modo "semanal" preexistente, documentado así en el código.

**Primera corrida de validación completa con todo lo aprobado desde `transmutacion_fix`** (fórmula original restaurada, modo "directa", bug de precio corregido) — **primera reproducción real y sostenida de toda esta investigación de extinción: 22 nacimientos, 122 muertes, población máxima 101, extinción en 3,012 ticks.** Repetida un día después (`20260811_2128_post_revert_confirmacion`, tras revertir crías_factor de v2 a v1 — ver abajo) con resultado **idéntico byte por byte**, confirmando que el revertido no dejó ningún residuo.

**Simetría algebraica P(reproducción) = 1 − P(muerte): confirmada exacta con datos, tras corregir una comparación entre poblaciones distintas.** La fórmula lo garantiza por construcción cuando ambas ecuaciones comparten la misma protección/riesgo (`D_muerte = riesgo − protección`, `D_repro = protección − riesgo`, signos espejo). Al graficar los promedios poblacionales reales se veía una brecha de ~6.4-6.9x entre P(muerte) y P(reproducción) — NO es un múltiplo de 2 como se sospechó al principio, se verificó con el cálculo exacto. La causa: P(reproducción) se promedia sobre TODOS los agentes (incluyendo menores de 12 y mayores de 55, forzados a 0 por el candado de edad), mientras P(muerte) no tiene ningún candado — dos efectos que se combinan (fracción de cobertura del candado × P(muerte) promedio ya alta). Al restringir AMBAS probabilidades al mismo subgrupo (edad 12-55, instrumentado en `probabilidades_reales_S{sim_id}.csv` con las columnas `P_Reproduccion_EdadFertil_Promedio` y `P_Muerte_EdadFertil_Promedio`), la suma da 1.0 exacto (desviación máxima 0.0025, error de punto flotante). **Confirmado con datos, no solo por álgebra:** la brecha visible en las gráficas era un artefacto de comparar poblaciones distintas, no una asimetría real de la fórmula.

**crías_factor: cambio de signo en reproducción (v2), probado, revertido a v1.** Transcripción de una conversación aparte del usuario (con Claude, no Code) sobre la estructura de la fórmula llevó a decidir, en un primer momento, que crías_factor debía favorecer la reproducción (cambiar de signo, de `riesgo` a `protección`) porque "habla de fecundidad". Implementado y corrido (34 nacimientos contra 22, pero misma velocidad de extinción — más movimiento, no más sostenibilidad). **El usuario revirtió la decisión tras ver el resultado**, con el diseño original restaurado y las citas completas para la tesis documentadas en el código:
- **Muerte** — costo de la reproducción (biología evolutiva): Williams, G. C. (1966). "Natural selection, the costs of reproduction, and a refinement of Lack's principle." *The American Naturalist*, 100(916), 687–690. Stearns, S. C. (1992). *The Evolution of Life Histories*. Oxford University Press.
- **Reproducción** — razón de progresión de paridad (demografía): la probabilidad de un hijo adicional decrece empíricamente con cada hijo ya tenido. Preston, S. H., Heuveline, P., & Guillot, M. (2001). *Demography: Measuring and Modeling Population Processes*. Blackwell Publishers.

Confirmado con una corrida de repetición (`20260811_2128_post_revert_confirmacion`) que el revertido reproduce exactamente el resultado de la validación completa original (ver arriba).

### 20260812 — corrección de dilución por candado de edad en P(reproducción), en log-momios, sin tope numérico

**Diagnóstico previo (confirmado con datos el 20260811, ver arriba):** el promedio poblacional de P(reproducción) está diluido frente al de P(muerte) porque se promedia sobre agentes fuera del rango 12-55 (forzados a 0), mientras P(muerte) no tiene candado de edad — no es que cada agente fértil individual tenga peor suerte.

**Idea propuesta por el usuario, discutida antes de implementar:** multiplicar la probabilidad individual de cada agente elegible por la razón (población total viva) ÷ (población en edad fértil) — compensación a nivel población por la dilución del candado de edad. Se le señaló al usuario que esta razón corresponde exactamente a la relación demográfica estándar entre Tasa Bruta de Natalidad (nacimientos ÷ población total) y Tasa General de Fecundidad (nacimientos ÷ población en edad fértil) — no es un factor inventado, tiene anclaje en literatura demográfica:
- Preston, S. H., Heuveline, P., & Guillot, M. (2001). *Demography: Measuring and Modeling Population Processes*. Blackwell Publishers. (tasas crudas vs. tasas específicas por edad).
- Poston, D. L., & Bouvier, L. F. (2010). *Population and Society: An Introduction to Demography*. Cambridge University Press. (Tasa Bruta de Natalidad vs. Tasa General de Fecundidad).

**Objeción metodológica del usuario a la primera propuesta (multiplicar la probabilidad final con un tope numérico fijo tipo 2x/3x): correcta.** Un tope así sería un número inventado sin ninguna base, peor que no tener tope. Se resolvió aplicando la corrección en el espacio de log-momios (`D`, donde ya viven protección y riesgo) en vez del espacio de probabilidad: `D' = protección − riesgo + log(población_total_viva / población_edad_fértil)`, sin ningún tope adicional — el único límite que actúa es el `[0,1]` de la probabilidad misma (no opcional, es la definición de probabilidad), y la curva logística ya suaviza la aproximación a 1.0 de forma asintótica, sin el muro duro que produce la versión multiplicativa (que aplastaría a exactamente 1.0 a cualquier agente que se pasara, borrando diferencias individuales de protección).

**Implementado en `_calcular_probabilidad_reproduccion_logistica_semilla`.** Nota importante: esta corrección rompe deliberadamente la simetría exacta `P_reproducción = 1 − P_muerte` confirmada el 20260811 — ya no aplica, porque el término de corrección solo se suma del lado de reproducción (muerte no tiene el problema de dilución que este término corrige).

**Primera corrida de prueba (`T_20260812_1036_correccion_dilucion_edad`, misma semilla 20260730, mismos parámetros que `20260811_2128_post_revert_confirmacion` salvo esta corrección):**

| | Sin corrección (20260811) | Con corrección (20260812) |
|---|---|---|
| Ticks hasta extinción | 3,012 | 2,872 |
| Muertes totales | 122 | 118 |
| Nacimientos totales | 22 | 18 |
| Población máxima | 101 | 101 |

**Verificado con datos: la corrección sí hace lo que se diseñó para hacer.** En el tick 1, P(reproducción) promedio SOLO entre agentes en edad fértil pasó de ~0.39 (estimado antes de la corrección, con datos de la corrida previa en un tick comparable) a 0.596 — mucho más cerca de P(muerte) del mismo subgrupo (0.609) que antes.

**Pero la extinción no se resolvió, y en esta corrida ocurrió incluso un poco antes — con una advertencia metodológica que hay que tomar en serio antes de sacar conclusiones:** esta es una sola semilla. En cuanto la corrección cambia el resultado de un solo sorteo de reproducción en un tick temprano, toda la secuencia de números aleatorios que sigue se desvía (nace o no nace un agente, lo que cambia qué llamadas a `random()` ocurren después, en cascada) — una corrida con semilla única no permite distinguir "esta corrección es sistemáticamente peor" de "esta corrida en particular, con esta secuencia aleatoria en particular, salió un poco peor por azar". **Hace falta correr varias semillas para saber si el efecto es real.** Lo que sí se verificó con datos, sin ambigüedad de semilla: hacia la segunda mitad de esta corrida, `N_EdadFertil` (agentes en edad 12-55) **llega a 0** — no queda nadie en edad fértil en la población. Ninguna corrección a la probabilidad individual puede ayudar en ese punto: el cuello de botella real, una vez la estructura de edad colapsa, deja de ser "la probabilidad es muy baja" y pasa a ser "no hay nadie elegible, punto". Pendiente de investigar por qué la estructura de edad colapsa a cero elegibles antes de que la corrección (o cualquier otra) tenga oportunidad de sostener la población.

**Pendiente:** correr varias semillas para separar el efecto real de esta corrección del ruido de una sola secuencia aleatoria; investigar el colapso de `N_EdadFertil` a 0 como el cuello de botella más urgente ahora que la brecha de probabilidad promedio está resuelta.

### 20260812 (tarde) — Social/Esteem desacoplados de la transferencia de Energy en `interact()`; hallazgo: Social nunca es la necesidad activa

**Diagnóstico (a petición del usuario), verificado en el código, no supuesto:** Social y Esteem no tienen ninguna vía de reposición desde el entorno (a diferencia de Energy/Security, que sí tienen parches) — su única fuente es `interact()`. Pero toda la sección que las incrementa vivía dentro de `if energia_a_pasar > 0:` — una búsqueda de Social/Esteem con pareja válida no ganaba nada si esa pareja no tenía además una oportunidad de trueque de Energy, un acoplamiento sin relación con Social ni Esteem.

**Corregido:** Social/Esteem (y el registro de contacto/amistad/`total_intercambios_altruistas`) se resuelven ahora siempre que self/vecino sean elegibles, fuera del gate de Energy. La transferencia de Energy/Security sigue igual, gated por `energia_a_pasar > 0`. Magnitud de Social pasa de `energia_a_pasar × 0.1` a `factor × 10` (misma escala que ya usa Esteem, sin inventar número nuevo), siempre positiva (diseño vigente desde el 20260807).

**Instrumentación añadida para verificar la vía oportunista (FIX-Z-a), a petición del usuario:** ¿está en el código? Sí (`_extraccion_interaccion_oportunista`, ya llama a `interact()`). ¿Se usa? Verificado con datos (semilla 20260730, 6,848 ticks): Social 120 veces, Esteem 8, Energy 437, Security 90 vía oportunista.

**Hallazgo mayor, verificado al comparar contra la vía normal (búsqueda dirigida):** Social da **0** por la vía normal — nunca. Instrumentando `_identificar_necesidad_activa` (99,922 evaluaciones agente-tick): Energy 1,294, Security 6,948, **Social 0**, Esteem 701, ninguna necesidad 90,179. **Social nunca llega a ser la necesidad activa** — se satisface entero como efecto colateral oportunista mientras el agente todavía busca Energy/Security; para cuando "le tocaría su turno" en la jerarquía, ya está por encima del umbral. Security=0 en la vía normal es un hallazgo distinto y más benigno: sí es necesidad activa frecuente (6,948), pero se resuelve casi siempre con parches (vía no instrumentada), no agente-a-agente (esa vía tiene una compuerta, `_promedio_nivel_no_renovable >= 1.0`, que esta corrida nunca cruzó).

**Verificado con una corrida formal** (`W_20260812_1918_verificacion_social_esteem_desacoplados`, semilla 20260730, mismos parámetros que `20260812_1036_correccion_dilucion_edad`, resultado idéntico en 3 corridas independientes con la misma semilla):

| | Antes (T, sin desacoplar) | Después (W, desacoplado) |
|---|---|---|
| Ticks hasta extinción | 2,872 | 6,848 |
| Muertes | 118 | 139 |
| Nacimientos | 18 | 39 |
| Social_avg, tick 1 → pico | 24.2 → (solo baja) | 24.2 → 78.2 (tick ~3,425) |
| Esteem_avg, tick 1 → pico | 12.2 → (solo baja) | 12.2 → 38.3 (tick ~3,425) |

**Extinción sigue sin resolverse, pero el patrón cambia de forma importante:** Social y Esteem ya NO declinan de forma monótona — suben con el tiempo (confirmado con datos, no estimado). **Caveat metodológico que hay que tener presente:** los promedios de Social/Esteem en la segunda mitad de la corrida se calculan sobre una población cada vez más chica (15, luego 4, luego 3 agentes) — parte de la subida puede ser un artefacto de supervivencia (quedan vivos justo los agentes con mejores satisfactores, no que el mecanismo mejore a todos por igual). Lo que SÍ es un hecho simple, no un promedio sesgable — más del doble de ticks sobrevividos y más del doble de nacimientos — es la mejora real, no artefacto.

**Verificación con 2 semillas adicionales (999 y 555, mismas 3 semillas históricas del proyecto), a petición del usuario, para separar el efecto real del ruido de una sola secuencia aleatoria:**

| Semilla | Ticks hasta extinción | Muertes | Nacimientos |
|---|---|---|---|
| 20260730 | 6,848 | 139 | 39 |
| 999 | 4,517 | 128 | 28 |
| 555 | 7,268 | 143 | 43 |

Las tres semillas, con el código actual (dilución por edad + Social/Esteem desacoplados), sobreviven 4,500-7,300 ticks con reproducción real y sostenida (28-43 nacimientos) — un orden de magnitud consistente, no el resultado de una sola semilla con suerte. **Advertencia honesta: no es una comparación pareada completa** — solo se tiene el "antes" (sin el desacople) para la semilla 20260730 (2,872 ticks/18 nacimientos); no se corrieron 999 y 555 con el código viejo para comparar directamente. Aun así, ninguna de las tres semillas nuevas colapsa rápido (como si lo hacía la única corrida "antes" que sí se tiene) — es evidencia razonable, no una prueba estadística formal, de que la mejora es real y no un artefacto de una semilla particular.

**¿Social/Esteem siguen siendo el cuello de botella? No, ya no — verificado con datos, el patrón cambió de raíz.** Antes del 12 de agosto, Social y Esteem caían de forma monótona sin recuperarse nunca (la firma clásica de un cuello de botella activo). Después del desacople, ambos SUBEN con el tiempo en las tres semillas, y la probabilidad de reproducción del grupo en edad fértil se mantiene alta (0.4-1.0) mientras hay alguien elegible. **El cuello de botella se movió, no desapareció:** ahora es demográfico — el grupo en edad fértil (12-55 años) llega a 0 de forma periódica o definitiva bien antes de que la población entera se extinga (confirmado en la corrida de la semilla 20260730: hueco sin nadie fértil entre los ticks ~2,600 y ~5,200). Sin nadie en esa ventana de edad, ninguna probabilidad individual —por alta que esté— puede sostener la población. Ese colapso de estructura de edad, no Social/Esteem, es ahora la investigación pendiente más urgente.

**Causa del colapso de estructura de edad — investigada, encontrada.** Instrumentación existente (`Tortugas_0-14`/`Tortugas_15-64`/`Tortugas_65+`, ya en `datos_simulacion_*.csv`, no hizo falta agregar nada nuevo). Durante el hueco sin gente fértil (semilla 20260730, ticks ~2,700-4,500), el 100% de la población superviviente (3-6 agentes) está en la cohorte 0-14 — edad media 5.5 a 10.5 años. **No es que la población envejezca fuera del rango (65+) — es lo contrario: un colapso de población deja vivos solo a niños, y ninguno alcanza los 12 años necesarios para ser elegible.** Se repite exacto en la extinción final (tick ~6,750-6,848): quedan 2 agentes, ambos 0-14, edad media 1.3-1.4 años.

**Por qué son justo los niños los que sobreviven un colapso, y por qué eso no basta:** conecta con un hallazgo ya documentado el 4 de agosto (ver arriba, "los bebés viven del dote... los adolescentes ya lo gastaron y no han construido el propio"): los recién nacidos tienen colchón (dote inicial) que los protege temporalmente, mientras que los adultos, sin ese colchón y expuestos a la misma muerte sin candado de edad, mueren primero en cualquier crisis poblacional. El resultado es una carrera contra el reloj: a esos niños les faltan ~12 años (4,380 ticks) para ser fértiles, y durante toda esa espera siguen expuestos a morir (la muerte no tiene piso de edad) — sin ningún adulto que reponga la población mientras tanto. A veces la carrera se gana por poco (recupera 1 agente en 15-64 hacia el tick 4,800) pero con un margen tan chico (1-3 individuos) que termina perdiéndose de nuevo.

**Pendiente de decisión, no implementado:** esto no es un bug de este código — es el mismo patrón adolescente ya conocido, ahora visible a escala de toda la población en vez de solo en la banda de edad 12-18. Ninguna solución propuesta todavía; queda abierto para la próxima sesión.

---

## 3. Changelog del analytics (reconstrucción por diff)

### 202512041549 — `MaslowAnalytics - anterior.py` (base: 3,576 líneas, 54 funciones)
`[diff]` Programa con menú: estadísticas, esperanza de vida, correlaciones, validación demográfica (datos censales), Gompertz, análisis de redes y fragilidad.

### 20251205 — "quitar duplicados en la tabla" (−673 líneas netas)
- `[diff]` Esperanza de vida rehecha **por simulación** (+`_calcular_esperanza_vida_por_simulacion`, gráfica y exportación por simulación); +`_run_estadisticas_completas_unica_tabla` y `_generar_tabla_opcion2_con_validacion` — **tabla única sin duplicados** (el titular del nombre).

### 20251211 — "leer todos los formatos de archivo"
- `[diff]` +`_show_main_menu`; lectura multi-formato (titular del nombre).

### 20251218 — "para añadir normalizacion" (etapa previa)
- `[diff]` Detección de campos nuevos (`_detectar_nuevos_campos`, `_analizar_variabilidad_campo`, `_filtrar_campos_relevantes`); `[documentado]` corrección crítica de la **clave de unión** (`Simulación_Original`, identificador Inicio-ID).

### 20251218 — `MaslowAnalytics.py` (culminación de la línea: 4,008 líneas)
- `[diff]` +normalización de variables completa (`_run_normalizacion_variables`, fórmulas, tabla y gráficas normalizadas, detección de variable independiente).
- `[documentado]` Backend matplotlib **TkAgg → Agg** y `plt.show()` → `savefig` (operación sin pantalla; preparación para servidor `[inferido]`).

### feb 2026 — `analisis_maslow.py`: reescritura total (4,008 → 1,865 líneas)
- `[diff]` Se abandona la arquitectura de clase+menú y se reescribe como **pipeline de ~21 análisis de hipótesis específicas**: amigos-longevidad, corredor de tránsito, agotamiento de no renovables, **Gini como predictor de extinción**, KillSwitch, disociación Gini-CV, Lotka-Volterra, linajes fértiles/extintos, mortalidad neonatal, densidad-nacimientos, diversidad de roles… **Aquí nace la numeración P1..P17.**

### 20260228 — `maslow_analytics_integrado.py`: la fusión (1,865 → 2,680)
- `[diff]` Recupera de la línea MaslowAnalytics la infraestructura (carga robusta `_leer_csv_robusto`/encoding, normalización, Gompertz, validación demográfica, redes, grupos etarios) y la integra con los P1..P17 → **nace el "integrado"**.
- `[documentado]` Encabezados basados en `202602162211_MaslowSimulacion.py` — el analytics se versiona siguiendo al simulador.

### 20260315 (comentarios 202603150008, archivo 20260320)
- `[documentado]` Correcciones de columnas: `muertes_ACUMULADO`, exclusivas de `tabla_tiempo_real`, **COLUMN_MAPPING `tick`→`Tick`** (primer tratamiento del problema que FIX-F —mapeo tick→Tick— reabriría en julio), `Nacimientos_30ticks` solo si no existe; encabezados basados en `20260317`.
- `[diff]` 20260320(1): copia idéntica.

### "20260524" (≈ 24 mar 2026; fecha del nombre errónea)
- `[diff]` +`_leer_y_concatenar` (consolidación de lectura). El diff lo ubica entre el 0320 y el 0326, confirmando el error de tipeo por 20260324 `[inferido]`.

### 20260326 — CG438590
- `[documentado]` **Grafo de red familiar y amistad por simulación** (`grafico_red_familiar_por_sim`), **tasas demográficas acumuladas** (`calcular_tasas_demograficas`), +`_cargar_individuales`.

### 20260411 — ajuste menor (+36 líneas) `[diff]`

### 20260706 — integra CG438592 (20260413)
- `[documentado]` Helpers globales (`_caption`, `_leer_csv_con_meta`, `_n_sims`, `_vlines_fin_sims`): captions con N de simulaciones, líneas verticales de fin de simulación, `MultiGraph` (no sobrescribir aristas duplicadas), `comment='#'` para metadatos, `Energia_Promedio` añadida, parches R/N marcados, ecuación Gompertz completa.

### 20260707 — CG438600
- `[documentado]` Compatibilidad con OPT-1..12: "no requiere otros cambios: el analytics lee CSVs, no objetos del simulador".

### 20260713
- `[documentado]` **Confirmado en código**: `cargar_datos()` normaliza `Simulacion_ID` a string en todos los DataFrames (resolvía el merge Modo A int64 vs Modo B object).

### 20260715 y copias (1)(2)(3)
- Base: `[documentado]` **MODO DE ANÁLISIS** (selección inicial entre análisis) + `_ejecutar_merge_interactivo`.
- (1): `[documentado]` FIX de gráficas: ejes al rango real (evita compresión al centro), leyenda de colores en ambos ejes, filtrar a variables resultantes, columna de energía con múltiples nombres.
- (2): micro-ajuste (4 líneas) `[diff]`. (3): FIX crear directorio al momento de guardar.
- **Corrección a la v1:** las copias (1)(2)(3) NO corresponden a FIX-F/G/H — son fixes de gráficas del 15 jul. ⚠️ **FIX-F (mapeo tick→Tick), FIX-G (criterio de extinción) y FIX-H (P8 amistades iniciales/emergentes), del 20260716, no están en NINGUNA versión de Drive**: la versión del analytics que los contiene solo existe localmente.

---

## 4. Línea de tiempo NetLogo (reconstrucción por diff estructural)

Cambios estructurales verificados por comparación de procedimientos/variables/widgets (`[diff]`); el titular del nombre de archivo se confirma o corrige.

**Génesis (feb–mar 2025):**
- 20250221 — base: 370 líneas; búsqueda por necesidad (buscar-energy/security/social/esteem), donar-social, clase socioeconómica, check-mortality, natalidad.
- 20250223 — `[diff]` +`elige-destino-energia/seguridad`: **primera aparición de destinos persistentes por necesidad** (la semilla de FIX-T, persistencia de destino).
- 20250225 — edades aleatorias, grupos poblacionales 0-14/15-64/65+, autorrealización, max-crías.
- 20250228 — distribución de recursos aleatoria/concentrada; aplicar-muertes; grado de realización.
- 20250301 — natalidad con datos reales (datosmacro.expansion.com `[documentado]` en comentario); +`intercambiar-energia-por-seguridad`: **primer trueque E→S** (la semilla de FIX-U, transmutación condicionada); donadoras.
- 20250302 — +`interactuar` y `calcular-moda`: **nace la amistad por contactos/moda**; radio de búsqueda.
- 20250304–0305 — familia (padre/hijos/hermanos); factor de incremento relacional; widgets por estrato; vaivén de reversión (0305 1111 quita, 0305 1654 restaura) `[diff]`.
- 20250307 — visualización: formas person/truck, colores de parches, totales extraído/recibido.

**Instrumentación (mar–abr 2025):**
- 20250323–0328 — MaxCrias, TrazoParches, registro tiempo-en-parche.
- 20250409 — **poda mayor (1,651 → 873 líneas de código)** `[diff]`: limpieza de comentarios-basura en globals; top-5 de parches visitados; widgets NeedsGrowthFactor y disminucion.
- 20250411 — +`umbral-energia/estima/seguridad/social`: **nacen los umbrales por necesidad**.
- 20250412–0413 — registrar-datos, entropía, **fractalidad (box-count)**.
- 20250414–0421 — KillSwitch; `amigos` como variable de tortuga; ReproduccionSexual; TortugasConcentradas; registro de intercambios y `registrar-relacion` (red a archivo).

**Demografía probabilística (may 2025):**
- 20250501–0503 — natalidad/esperanza unificadas ↔ por estrato (alternancia) `[diff]`; **nacimientos y muertes probabilísticos**.
- 20250505 — **Kaplan–Meier** (`init-km-survival`, `update-km-curve`, death-times, birth-week) + factor de edad; gestación de 9 meses.
- 20250507 — búsqueda creciente (umbral personal por necesidad); **eliminar inmortalidad** (SDVida, prob-ruleta, MuerteNormal); tortugas nacen con edades bajo esperanza de vida.
- 20250511–0512 — LimitCrias; crías dependientes; **velocidad ajustada por edad**; donar-satisfactor (aparece y se retira).

**Economía de intercambio (may 2025):**
- 20250515 — intercambio de satisfactores generalizado; **motor de probabilidad de muerte/reproducción por tortuga**; `procesar-intercambio` único ↔ funciones separadas (alternancia); AutoReinicio; padre2 (reproducción sexual).
- 20250523–0525 — registro de cambios de energía; intercambio proporcional; **hijos no pagan**; costo de intercambio creciente; evaluación de costo de obtención (`calcular-costo-destino`, `elegir-mejor-destino`); **trueque solo al agotarse recursos** (precursor directo de FIX-U).

**Consolidación (jun 2025):**
- 20250616–0619 — crías buscan en familia; ajustes de autorrealización (−`buscar-autorealizacion`); reproducción cada 30 días vs proporcional a satisfactores (dos experimentos el mismo día); corrección de inconsistencias; **Conservación de destino** (−`friends` `[diff]`; precursor de FIX-T); "que se muevan".

**Mecanismos finales (sep 2025–feb 2026):**
- 20250920–0921 — esperanza de vida dinámica (primer-muerto-tick); factor de crías corregido.
- 20250929 — **densidades absoluta y relativa** (`calcular-densidades`) — precursor del sistema DENSITY_* del Python; consumo energético por extracción.
- 20251009 — trueque energético creciente con el tiempo.
- 20251013 — **dos enfoques de amistad el mismo día** `[diff]`: por encuentro recurrente (evaluar-amistades/limpiar-contactos) vs por frecuencia de interacción (regresa interactuar+moda). Gana el segundo — y en jul 2026, FIX-L (contacto por episodio) redescubre el enfoque por episodio de encuentro descartado aquí `[inferido]`.
- 20251014 1921 — **Autorrealización binaria** (+`actualizar-autorealizacion-binaria`, se eliminan las versiones graduales). **Es el "NetLogo original" que cita FIX-T.**
- 20251106–1109 — amigos por frecuencia; probabilidades no acotadas ni escaladas.
- 20260212 — umbrales crecientes/distribución de recursos; **filtros duros contra muerte** (+`esta-protegido-de-muerte?`, `is-alive?`): **origen de la protección OR familiar portada al Python el 20260210**. Última versión NetLogo de trabajo.
- 20260713 — `MaslowABM.nlogo`: traducción fiel Python→NetLogo para visualización; fuera de la línea evolutiva `[documentado en sesiones]`.

**Relación entre ramas:** NetLogo es el ancestro real (feb 2025 → feb 2026); Python arranca el 20251112 y ambas coexisten ~3 meses. Tres mecanismos nacieron en NetLogo, se perdieron en la traducción y fueron restituidos en jul 2026: persistencia de destino (20250223/20250618 → FIX-T), trueque al agotarse recursos (20250525 → FIX-U) y protección familiar (20260212 → 20260210 Python, reparada por FIX-O).

**Corrección 20260808 a esta tabla:** "trueque al agotarse recursos (→ FIX-U)" describe la intención, no lo que realmente corrió. Verificado contra `20260212 1212 filtros duros contra muerte.nlogo` (última versión de trabajo de NetLogo): la transmutación Security↔Energy entre agentes existía escrita dentro de `procesar-intercambio`, pero envuelta en `if false [...]` — deliberadamente apagada, nunca se ejecutó en NetLogo. FIX-U no restituyó un mecanismo perdido en la traducción; completó un borrador que el propio NetLogo dejó apagado. Detalle completo en la sección "20260807-08 — transmutación Security" más abajo.

### 20260807-08 — transmutación Security (FIX-U/d): de mecanismo apagado a corrección de bug, verificado contra el NetLogo original

**Contexto:** con Esteem ya corregido (ver sección anterior), Security quedó como el único de los cuatro satisfactores sin ninguna vía de reposición en vida — solo baja (movimiento, hacinamiento), nunca sube salvo por parches no renovables, agotados desde el tick ~1,000 en todas las corridas. 48-58% de las muertes ocurrían con razón Security/semilla por debajo de 1 (peor que Esteem antes de su corrección).

**Diagnóstico de código (20260807):** en `interact()`, cuando un agente buscaba Security y se acercaba a otro con Security de sobra (única vía posible una vez agotados los no renovables — ver `TRANSMUTATION_SWITCH`/FIX-U), la función solo transfería `recursos` (Energy) — nunca `satisfactores["Security"]`. El donador de Security no recibía Security a cambio de donarla; la "transmutación" no transmutaba nada.

**Corrección implementada (decisión del usuario):** el donador de Security, al recibir Energy de quien la busca, la convierte en Security propia — 1:1, sin descuento, sin parámetro nuevo que calibrar. `interact()` recibe un parámetro nuevo `necesidad_origen` (qué necesidad del agente que busca originó la llamada) para poder distinguir este caso del intercambio normal de Energy.

**Validado con datos reales (semilla 20260730, FIX-AE+FIX-AF, renovables y Esteem ya corregidos, 49,000+ ticks corridos):** el promedio poblacional de Security pasa de un rango de 17-31 (antes de que la población se estabilizara) a un rango estable de 36-41 una vez alcanzada la meseta — ya no es el satisfactor que solo se drena, es el que más sube. La población, que con el bug de renovables corregido pero sin este arreglo se extinguía en 31,019-34,988 ticks, con esta corrección superó los 49,000 ticks y se estabilizó en una meseta de ~1,100-1,270 agentes (validación aún en curso al momento de este registro).

**Segunda corrección de bug, encontrada al verificar contra el NetLogo original (20260808):** el usuario recordaba que cada contador de "recibido" debía medir su satisfactor correspondiente sin multiplicadores arbitrarios. Se verificó: `energy_recibida` es 1:1 tanto en Python como en NetLogo. Pero `security_recibida` en Python subía con `energia_a_pasar * 0.1` en CUALQUIER intercambio (no solo los de Security) — un factor sin origen. Contra el NetLogo (`20260212 1212 filtros duros contra muerte.nlogo`): `security-recibida` sube 1:1 (sin multiplicador) al extraer de un parche no renovable; el único lugar que la tocaba por intercambio entre agentes estaba dentro del bloque `if false` ya descrito — nunca corrió, ni con 0.1 ni de ninguna otra forma. **No hay ningún precedente, activo o apagado, para el `× 0.1` de Python — es una adición sin base en el original, no una decisión de diseño.** Corregido: cada contador (`energy_recibida`, `security_recibida`) sube 1:1 solo con lo que el agente REALMENTE recibió — Energy si `necesidad_origen` fue "Energy" (o None), Security si fue "Security" — ya no suben los dos a la vez ni con un factor arbitrario. Esto es una **corrección de bug**, no un cambio de diseño: el `× 0.1` nunca fue un valor decidido por nadie.

Compilado y verificado tras cada cambio. Pendiente: validar esta segunda corrección con una corrida nueva (afecta solo la clasificación visual `truck`/`wrench`, no las fórmulas de muerte ni reproducción, así que no se espera que cambie la dinámica poblacional — pero queda por confirmar con datos, no por supuesto).

### 20260813 — cascada padres→hermanos→amigos→extraños para menores de 12 años; bono de Social/Estima al donador; Security como regalo a menores

**Contexto:** el usuario recordaba haber programado, para menores de 12 años, un orden de prioridad al buscar CUALQUIER satisfactor: padres → (si huérfano) hermanos → (si no hay familia) amigos → (si no hay amigos) el resto de agentes. Verificado en el código y en todo el historial de git (que arranca el 11 de agosto): solo existían los primeros dos niveles (padres→hermanos, como prioridad que se ANTEPONÍA a la lista general, sin excluir nada) — los niveles de amigos/extraños nunca estuvieron como una cascada excluyente, los amigos solo tenían un bono de puntaje (×1.5) dentro de la lista completa de agentes. No se pudo verificar si la cascada completa existió antes del 11 de agosto (fuera del alcance del git de este proyecto).

**Tres puntos aclarados con el usuario antes de implementar (vía pregunta explícita, para no adivinar en algo que podía dejar a un menor sin ninguna fuente de recursos):**
1. Los parches (Energy/Security) siguen disponibles como respaldo para menores, en paralelo a la cascada de personas — no se reemplazan. Evita que un menor se quede sin ninguna fuente si nadie en la cascada puede ayudar.
2. La cascada avanza de nivel si nadie en el nivel actual PUEDE ayudar ahora mismo (no solo si nadie sigue vivo) — salvo que KillSwitch esté activo, en cuyo caso el menor puede tomar TODO lo que tiene el donador (mismo mecanismo de "robo total de Energy" que ya existía, no es nuevo). Security vía agente sigue respetando su candado existente (`transmutation_switch` + `_promedio_nivel_no_renovable >= 1.0`) — la cascada solo decide a quién preferir dentro de quienes ya son elegibles, no lo pasa por alto.
3. El bono al donador se SUMA al aumento de Social que ya recibe en cualquier interacción (`factor×10`, 20260812) — no lo reemplaza.

**Implementado:** `_obtener_niveles_cascada_menor` (arma los 4 niveles), `_agente_puede_ayudar_menor` (decide si un candidato puede ayudar AHORA para un tipo de satisfactor dado), `_generar_candidatos_menor` (recorre los niveles y devuelve el primero con al menos un candidato usable) — reemplazan, solo para menores, la lista de candidatos-agente en `_generar_destinos_candidatos` (antes: "cualquier agente con excedente"/"todos los agentes vivos"). Se quita el bloque viejo que solo anteponía padre/hermanos.

**Bono al donador — `_bonificar_donador_por_menor`:** quien dona cualquier satisfactor a un menor (padres, hermanos, amigos, extraños) gana Social Y Estima, por la misma cantidad donada × el mismo bono de vínculo (`factor`, 0.1-0.4) que ya usa `interact()`.

**Extensión pedida por el usuario en el mismo hilo:** un adulto que busca Social/Esteem ya podía elegir a un menor como destino (sin cambios, la lista de candidatos para Social/Esteem de un adulto siempre incluyó a todos los agentes vivos). Lo que faltaba: que ese adulto también pudiera darle Security al menor "de regalo" (sin el mecanismo de compra que ya existe entre adultos) si tiene de sobra y el menor tiene déficit.

**Bug propio, encontrado y corregido antes de reportar el resultado:** la primera versión del regalo de Security quedó anidada dentro de `if energia_a_pasar > 0:` — exactamente el mismo acoplamiento con Energy que se corrigió el 20260812 para Social/Esteem, reintroducido sin querer. Detectado porque el resultado salía idéntico byte por byte al de antes del cambio (imposible si el mecanismo se estuviera activando). Corregido: se movió fuera de ese gate, se evalúa siempre.

**Verificado con instrumentación de depuración, no solo supuesto, que el mecanismo corregido funciona:** `_dbg_vecino_menor_en_interact` (semilla 999: 293 veces un menor fue destino de una interacción), `_dbg_menor_con_deficit_security` (34 veces el menor sí tenía déficit), `_dbg_regalo_security_menor` (13 regalos efectivos). En las semillas 20260730 y 555, el regalo dio 0 activaciones — no por bug, sino porque en esas corridas los menores nunca llegaron a tener déficit de Security (la dote de nacimiento, Security=36, muy por encima del umbral de 16, decae demasiado despacio para que les haga falta a tiempo) — conecta con el pendiente de calibrar la dote (ver más abajo, sección de menor prioridad).

**Validación formal, 3 semillas (20260730/999/555), código completo con todo lo de hoy:**

| Semilla | Ticks | Muertes | Nacimientos | Regalos Security a menores |
|---|---|---|---|---|
| 20260730 | 7,093 | 153 | 53 | 0 |
| 999 | 7,884 | 135 | 35 | 13 |
| 555 | 4,216 | 141 | 41 | 0 |

Comparado contra las mismas 3 semillas SIN la cascada/bono/regalo de hoy (6,848/139/39; 4,517/128/28; 7,268/143/43): dos semillas mejoran (20260730: +245 ticks, +14 nacimientos; 999: +3,367 ticks, +7 nacimientos), una empeora (555: −3,052 ticks, −2 nacimientos). **Resultado mixto, no una mejora limpia — mismo caveat de siempre: un cambio de código desvía la secuencia aleatoria completa desde el primer sorteo que toca, así que un peor resultado en una semilla no prueba que el cambio sea malo, ni el promedio de 3 alcanza para conclusión estadística.** Extinción sigue sin resolverse en las tres.

### 20260814 — corregido FIX-T2: el destino persistente se soltaba con cualquier movimiento, no solo con éxito real

**Contexto:** discutiendo por qué "reagruparse" (moverse hacia otro agente disperso) podría no bastar para evitar el colapso de población, el usuario recordó que esto ya se había resuelto con FIX-T2 (persistencia de destino, 20260719): un agente debe conservar su destino elegido entre ticks, no reelegir uno nuevo cada vez, hasta que el destino deje de ser válido o la búsqueda tenga éxito.

**Bug real encontrado al revisar el código con ese recordatorio como guía:** `_ejecutar_busqueda()` devolvía un solo `bool`, y `_motor_busqueda_netlogo()` soltaba el destino persistente con CUALQUIER valor truthy — pero en la rama "el agente se movió pero todavía no llegó", ese bool era literalmente `movio` (¿se movió este tick?), no "¿tuvo éxito la búsqueda?". Un agente que daba un paso legítimo hacia su destino, sin llegar todavía, perdía igual el destino guardado y podía reelegir uno distinto al siguiente tick — exactamente el "rebote entre objetivos" que FIX-T2 se suponía que evitaba, y la razón real (candidata, no la única) de por qué la dispersión de la población podía no resolverse sola con el paso del tiempo.

**Corregido:** `_ejecutar_busqueda()` ahora devuelve `(accion_tomada, exito)` en vez de un solo bool — `exito=True` SOLO cuando hay extracción/interacción real (llegó y consiguió algo); `accion_tomada` sigue indicando si el agente hizo algo este tick (para que `step()` no le sume además un movimiento aleatorio encima), sin cambios en ese comportamiento. `_motor_busqueda_netlogo()` solo suelta `destinos_persistentes[n]` cuando `exito=True`. Todos los `return` de `_ejecutar_busqueda` actualizados (parche y agente, con y sin movimiento previo).

**Validado, 3 semillas (20260730/999/555), código completo:**

| Semilla | Antes de esta corrección | Después |
|---|---|---|
| 20260730 | 7,093 t / 153 m / 53 n | 6,288 t / 153 m / 53 n |
| 999 | 7,884 t / 135 m / 35 n | 4,748 t / 132 m / 32 n |
| 555 | 4,216 t / 141 m / 41 n | 8,822 t / 125 m / 25 n |

Otra vez mixto — una semilla más que duplica su supervivencia (555), dos empeoran. Mismo caveat de siempre sobre secuencias aleatorias distintas; no se puede concluir mejora/empeoramiento sistemático con 3 semillas. Compila y corre sin errores en las tres. **Pendiente, no verificado todavía:** instrumentar directamente si un agente ahora sí conserva el MISMO destino (misma posición/mismo `unique_id` de agente) a través de varios ticks consecutivos, en vez de inferirlo indirectamente de los conteos de `_dbg_busqueda`.

**Verificación de la persistencia con datos (mismo día):** instrumentadas "rachas" — ticks consecutivos persiguiendo el mismo destino. Semilla 20260730: 817 rachas, máxima 491 ticks, 11.3% con 3+ ticks. Confirma que la persistencia sí se sostiene cuando hace falta; la mayoría de las rachas de 1 tick corresponden a éxito inmediato (agente ya cerca del destino), no a fallas de persistencia — distinción no separada con exactitud, evaluada como innecesaria para la pregunta de fondo (estabilidad poblacional) y no perseguida más.

**Comparación con `transmutacion_fix` (7 de agosto), el único caso que sí se estabilizó:** verificado con los parámetros reales de esa corrida, `FIX_Y_PROTECCION_ACTIVA=False` — no tenía ninguna protección ni piso de población activo. Sobrevivió su propio bache temprano (mínimo 95 agentes) por tamaño de población suficiente más suerte, no por ningún seguro de diseño. **No existe, en ningún punto del código, un mecanismo de piso de población.**

**Marco demográfico para nombrar lo que se observa (petición del usuario, para la tesis):** el patrón de poblaciones chicas con más dificultad para sostenerse — que empeora mientras más chicas se ponen — corresponde al **efecto Allee** (Allee, W. C., 1931, *Animal Aggregations*), con compensación parcial documentada en poblaciones pequeñas vía cooperación reforzada (Courchamp, Berec & Gascoigne, 2008, *Allee Effects in Ecology and Conservation*). El umbral de sostenibilidad tiene su propio concepto en conservación: **Población Mínima Viable** (Shaffer, M. L., 1981, "Minimum population sizes for species conservation," *BioScience*, 31(2), 131-134; regla general "50/500"). Dato humano más comparable al escenario del modelo (población fundadora chica, aislada, sosteniéndose generaciones): simulación Monte Carlo en *Scientific Reports* (Nature, 2020) calcula 98 personas como mínimo para 100% de éxito en un viaje generacional de 6,300 años — con 32 fundadores, la endogamia lleva el éxito a 0%.

**Decisión del usuario: Población Mínima Viable se agrega como dato a recopilar** de las simulaciones y del programa de analytics, para usarla como validación indirecta de los resultados del modelo (contrastar el tamaño de colapso irreversible que emerge del modelo contra estos rangos documentados). **Lado simulador implementado el 20260816 — ver sección más abajo. Lado analytics todavía no implementado.**

**Cooperación reforzada en poblaciones chicas: decisión del usuario — ya está cubierta por las reglas existentes (cascada de menores, `interact()` con bonos de vínculo), no hace falta un mecanismo nuevo.** Cerrado, sin acción pendiente.

### 20260815 — referencia dual/coetaneidad: 6 factores de protección + riesgo, contra semilla Y población viva actual

**Decisión del usuario, de las 4 propuestas de coetaneidad discutidas:** la propuesta 2 ("referencia dual, dos términos separados y auditables") — cada uno de los 6 factores de protección (Energy/Security/Social/Esteem/familia/amistad) y el de riesgo (crías) se comparan DOS veces: contra la semilla congelada (como siempre) y contra la mediana de la población VIVA actual, sumados como términos separados (protección pasa de 6 a 12 términos; riesgo de 1 a 2). Aplica igual en las dos fórmulas (muerte y reproducción).

**Implementado:** `MaslowModel._actualizar_medianas_poblacion_actual()` — mismas 7 cantidades que `semilla_satisfactores`, recalculadas de la población viva, llamada una vez por tick (antes de `schedule.step()`, no dentro del step de cada agente — evita O(N²)). `_calcular_probabilidad_muerte_logistica_semilla`/`_calcular_probabilidad_reproduccion_logistica_semilla` actualizadas para sumar ambos lados. Caso especial: cuando `MaxCrias>0` el tope de crías es un parámetro fijo, no una mediana — ahí el término de riesgo no se duplica (no hay "semilla" ni "actual" que comparar). Con población chica, sin resguardo (decisión explícita del usuario): la fórmula se autolimita sola (agente=mediana → razón≈1 → log≈0).

**Validado con 3 semillas (20260730/999/555), encima de todo lo aprobado hasta ahora (incluida la corrección de FIX-T2):**

| Semilla | Antes (con FIX-T2 corregido, sin coetaneidad) | Después (con coetaneidad) |
|---|---|---|
| 20260730 | 6,288 t / 153 m / 53 n | 9,039 t / 151 m / 51 n |
| 999 | 4,748 t / 132 m / 32 n | 5,602 t / 149 m / 49 n |
| 555 | 8,822 t / 125 m / 25 n | 5,434 t / 129 m / 29 n |

Mixto otra vez — dos semillas mejoran, una empeora. Mismo caveat de siempre sobre secuencias aleatorias distintas. Compila y corre sin errores en las tres. Extinción sigue sin resolverse.

**Pendiente, explícitamente en pausa por decisión del usuario:** factor de red de amigos, ahora definido como número de CONTACTOS con amigos (no el conteo de amigos ya existente), normalizado igual contra semilla y población actual (mismo mecanismo de esta sección) — como protección de muerte y promoción de reproducción. Se espera el resultado de esta corrida antes de implementarlo.

### 20260815 — hallazgo de bug: el vector de edades iniciales se comparte entre semillas dentro del mismo proceso

**Contexto:** al responder "¿qué edad promedio inicial tiene cada semilla?", verificado directamente en código: `generar_edades_ajustadas()` guarda el vector generado en una caché de módulo (`EDADES_CACHE`) indexada SOLO por `(n_agentes, edad_objetivo)` — sin incluir la semilla — con `usar_cache=True` por defecto. La primera vez que se pide `(100, 25.0)` en un proceso de Python se genera y se cachea; cualquier llamada posterior con la misma combinación, aunque haya cambiado la semilla, reutiliza el vector viejo en vez de generar uno nuevo.

**Verificado con una prueba directa:** `random.seed(20260730)` → genera vector, promedio 25.000049 años; `random.seed(999)` y `random.seed(555)` inmediatamente después, misma combinación `(100, 25.0)`, en el MISMO proceso → devuelven el vector IDÉNTICO (`v1==v2==v3: True`), ignorando por completo las semillas nuevas.

**Afecta a los scripts que corren varias semillas en un solo proceso** (`for semilla in [...]:` dentro del mismo `.py`) — específicamente las validaciones de 3 semillas de cascada de menores (GG), corrección de FIX-T2 (HH) y referencia dual/coetaneidad (JJ): en las tres, las semillas 999 y 555 heredaron el vector de edades de la semilla 20260730 en vez de generar uno propio. **No afecta** a los scripts corridos como procesos separados (W, X, Y, Z, AA, FF, II, y la corrida de 6 semillas × 3 edades más abajo).

**Decisión del usuario: aceptar el comportamiento tal cual por ahora** (no corregir la caché todavía) — las comparaciones de esas 3 corridas siguen siendo válidas como medida de sensibilidad a la secuencia aleatoria de eventos POSTERIORES al arranque, pero no son 3 poblaciones iniciales independientes. Queda como bug conocido, no corregido.

### 20260815 — matriz de 6 semillas × 3 edades iniciales, código completo de hoy (repite la corrida del 13 de agosto para comparar)

Repite exactamente la matriz de 6 semillas (20260730/999/555/42/2024/8675309) × 3 edades (25/35/45) corrida el 13 de agosto, pero con el código de hoy completo — Social/Esteem desacoplados, dilución por edad, cascada de menores, bono al donador, regalo de Security, FIX-T2 corregido, y referencia dual/coetaneidad. Cada combinación semilla×edad corrida en su propio proceso — sin el bug de caché de la sección anterior.

| Edad inicial | 20260730 | 999 | 555 | 42 | 2024 | 8675309 | Promedio |
|---|---|---|---|---|---|---|---|
| 25 | 9,039 | 5,602 | 5,434 | 8,500 | 3,397 | 5,602 | ~6,262 |
| 35 | 5,399 | 5,350 | 7,800 | 3,768 | 6,288 | 4,741 | ~5,558 |
| 45 | 6,596 | 4,692 | 7,975 | 4,111 | 6,967 | 8,367 | ~6,451 |

Comparado contra los promedios de la corrida del 13 de agosto (25: ~6,540; 35: ~5,443; 45: ~5,990): los promedios apenas se mueven, siguen dentro del mismo rango de ruido ya documentado (2,200-15,700 ticks de variación entre semillas). **Misma conclusión que antes, ahora reconfirmada con el código completo de hoy: no hay evidencia de que la edad inicial (25/35/45) cambie de forma sistemática la supervivencia — el ruido de semilla domina por completo.** Ninguno de los arreglos de hoy alteró esa conclusión de fondo.

### 20260815 (noche) — coetaneidad: reemplazada la referencia dual por la propuesta 1, "mejor-de-dos" ("nunca esconde colapso")

**Reemplaza** el mecanismo aditivo de la sección anterior (12 términos en protección, 2 en riesgo) por la propuesta 1 de las 4 discutidas: para cada uno de los 6 factores de protección, la vara (denominador de la razón) es la MÁS ALTA de las dos medianas (semilla o población actual) — nunca se vuelve más fácil de superar solo porque la población entera colapsó. Para el riesgo (crías), la vara es la MÁS BAJA de las dos — tampoco se vuelve más fácil de evitar el riesgo por la misma razón. Ambas reglas son la misma idea con signo distinto: siempre la referencia más exigente, nunca la más cómoda. Vuelve a la estructura de 6+1=7 términos (uno por factor, con la vara ya resuelta), no 12+2=14.

**Validado con las MISMAS 3 semillas y la MISMA estructura de script que la corrida de referencia dual (JJ)** — mismo bucle en un solo proceso, mismo vector de edades compartido entre semillas (bug de caché ya documentado, aceptado a propósito aquí para que la comparación aísle SOLO el cambio de mecanismo, no una población inicial distinta):

| Semilla | Referencia dual (aditiva, 14/8) | Mejor-de-dos (15/8) |
|---|---|---|
| 20260730 | 9,039 t / 151 m / 51 n | 2,921 t / 137 m / 37 n |
| 999 | 5,602 t / 149 m / 49 n | 2,529 t / 127 m / 27 n |
| 555 | 5,434 t / 129 m / 29 n | 2,515 t / 123 m / 23 n |

**A diferencia de todas las comparaciones anteriores (siempre mixtas, 2 mejoran/1 empeora o viceversa), esta vez las TRES semillas empeoran, de forma consistente.** No es ruido de semilla — tiene una explicación matemática directa: "mejor-de-dos" por construcción SIEMPRE elige la referencia más difícil de superar para protección (nunca da crédito por que la población actual esté mejor que los fundadores, aunque lo esté) y SIEMPRE la más difícil de evitar para riesgo — es estructuralmente más severa que la referencia dual (que si sumaba crédito cuando la población actual iba mejor) y que la semilla sola. El propio diseño de "nunca esconder el colapso" hace que la fórmula sea más punitiva en general, no solo cuando hay colapso real.

**Extinción sigue sin resolverse, y con este mecanismo específico ocurre notablemente más rápido en las tres semillas probadas.**

### 20260815 (noche, 2/2) — coetaneidad, variante "referencia más cómoda": mejora dramática y consistente en las 3 semillas

**Diseño iterativo del mismo día — tres variantes del mecanismo de coetaneidad, probadas en orden, mismas 3 semillas cada vez, para aislar el efecto de CÓMO se combinan semilla y población actual (no si se combinan):**
1. Referencia dual (aditiva, 20260814): suma ambos lados como términos separados.
2. Mejor-de-dos "nunca esconde colapso" (más arriba, hoy): siempre la referencia MÁS EXIGENTE.
3. Referencia "más cómoda" (esta sección): espejo invertido — siempre la referencia MÁS FAVORABLE al agente.

**Implementación (espejo exacto de la propuesta 1):** para los 6 factores de protección, la vara es la MÁS BAJA de las dos medianas (semilla o población actual) — la más fácil de superar. Para el riesgo (crías), la vara es la MÁS ALTA de las dos — la más difícil de alcanzar, o sea menos riesgo. Al agente siempre se le da el beneficio de la duda con la referencia que más le favorezca.

**Resultado — mismas 3 semillas, misma estructura de script (bucle en un proceso, mismo vector de edades compartido) que las dos variantes anteriores:**

| Semilla | Mejor-de-dos (dura) | Referencia dual | Referencia cómoda |
|---|---|---|---|
| 20260730 | 2,921 t / 137 m / 37 n | 9,039 t / 151 m / 51 n | **28,324 t / 194 m / 94 n** |
| 999 | 2,529 t / 127 m / 27 n | 5,602 t / 149 m / 49 n | **11,181 t / 173 m / 73 n** |
| 555 | 2,515 t / 123 m / 23 n | 5,434 t / 129 m / 29 n | **12,147 t / 178 m / 78 n** |

**Las tres semillas mejoran de forma consistente y con un margen grande (3x a casi 10x más ticks que "mejor-de-dos"; también claramente por encima de la referencia dual) — mismo patrón de consistencia que la variante anterior, en la dirección opuesta.** Explicación matemática directa, simétrica a la de "mejor-de-dos": esta variante SIEMPRE le da al agente el beneficio de la duda, nunca lo penaliza más de lo que ya haría la semilla sola — es estructuralmente la más permisiva de las tres, así que sostiene población más tiempo casi por construcción.

**Extinción sigue sin resolverse en las tres semillas — pero es, con mucho, la variante que más ha alargado la supervivencia de todo lo probado hoy.** Advertencia metodológica de siempre: 3 semillas, mismo vector de edades inicial compartido entre ellas (bug de caché aceptado) — la consistencia de dirección en las tres es una señal más fuerte que el ruido habitual, pero sigue sin ser prueba estadística formal.

### 20260815 (noche, 3/4) — coetaneidad, propuestas 3 y 4: panorama completo de las 4 propuestas originales

**Petición del usuario: probar las dos propuestas restantes, para tener el panorama completo.** Mismas 3 semillas y misma estructura de script (bucle en un proceso, mismo vector de edades compartido) que las dos anteriores.

**Propuesta 3 — "coetáneos de LA SEMILLA":** compara contra la mediana de los fundadores de la MISMA franja de edad (`semilla_satisfactores_por_franja`, calculada desde el 20260804, con respaldo automático si la franja propia se queda sin fundadores) en vez de la mediana de toda la semilla — sin intervenir `medianas_poblacion_actual` en absoluto. Ya se había probado y revertido el 20260804-05 por muestra chica (la franja 5-12 años solo tenía 3 fundadores). Se repite con el código completo de hoy:

| Semilla | Resultado |
|---|---|
| 20260730 | 6,316 t / 148 m / 48 n |
| 999 | 3,838 t / 121 m / 21 n |
| 555 | 4,279 t / 134 m / 34 n |

**Confirma el hallazgo de agosto — sigue sin ayudar.** Peor que la referencia dual y que "referencia cómoda"; en el mismo rango (algo mejor) que "mejor-de-dos". La muestra chica por franja de edad sigue siendo un problema estructural que el resto de los arreglos de hoy no resuelve.

**Propuesta 4 — "coetáneos actuales SOLO para riesgo, nunca para protección":** protección vuelve exactamente al diseño original (solo semilla completa, sin cambios desde antes del 20260814); solo el riesgo (`crias_factor`) se recalibra contra la mediana de hijos de la población VIVA actual en vez de la semilla, cuando `MaxCrias=0`.

| Semilla | Resultado |
|---|---|
| 20260730 | 6,288 t / 153 m / 53 n |
| 999 | 4,748 t / 132 m / 32 n |
| 555 | 8,822 t / 125 m / 25 n |

**Hallazgo verificado, no solo supuesto: estos resultados son IDÉNTICOS byte por byte a la corrida HH (FIX-T2, antes de que existiera cualquier coetaneidad).** Verificado directamente por qué: `semilla['mediana_hijos']` es 0.0 por construcción (todos los fundadores empiezan con 0 hijos en el tick 0), y `medianas_poblacion_actual['mediana_hijos']` se mantuvo en 0.0 durante toda una corrida de prueba de 2,000 ticks — más de la mitad de la población viva en cualquier momento tiene 0 hijos, así que la mediana nunca se mueve de 0 en ninguna de las dos referencias. **La propuesta 4, tal como está planteada, no tiene ningún efecto práctico — cambia la fuente de una mediana que vale 0 en los dos lados.**

**Resumen de las 4 propuestas, mismas 3 semillas, código completo de hoy:**

| Semilla | 1. Mejor-de-dos | 2. Referencia dual | 3. Coetáneos de la semilla | 4. Solo riesgo (=sin coetaneidad) |
|---|---|---|---|---|
| 20260730 | 2,921 | 9,039 | 6,316 | 6,288 |
| 999 | 2,529 | 5,602 | 3,838 | 4,748 |
| 555 | 2,515 | 5,434 | 4,279 | 8,822 |

**"Referencia más cómoda" (variante invertida de la 1, sección anterior) sigue siendo, con mucho, la que más alarga la supervivencia** (28,324/11,181/12,147) — muy por encima de las 4 propuestas originales. Extinción sigue sin resolverse en todas.

### 20260816 — decisión final de coetaneidad: "referencia más cómoda" queda activa; las otras 4 variantes quedan como código histórico; nuevo factor de red de amigos

**Decisión del usuario, cierre del diseño iterativo de coetaneidad:** de las 5 variantes probadas el 20260815 (referencia dual, mejor-de-dos, coetáneos de la semilla, solo riesgo, referencia más cómoda), se queda "referencia más cómoda" como la activa en las dos fórmulas — fue la que dio, con mucho, la mayor supervivencia en las tres semillas de prueba. Las otras 4 quedan conservadas, sin activarse, en `_coetaneidad_variantes_20260815_desactivadas()` — mismo patrón que `_formula_hibrida_20260810_desactivada`, código real conservado para la tesis y para retomar si hace falta, no borrado.

**Nuevo, mismo día — factor de red de amigos:** el usuario recordó que ya se había hablado de usar el número de CONTACTOS con amigos (no el conteo de amigos, que ya es `factor_amistad`) como protección de muerte y promoción de reproducción. Implementado: `TurtleAgent._contar_contactos_con_amigos()` cuenta cuántas entradas de `self.contactos` (ventana móvil de encuentros recientes, con duplicados) corresponden a agentes que hoy son amigos. Se suma como séptimo término de protección en las dos fórmulas — mismo mecanismo que los otros 6, mismo signo (protege de la muerte, promueve la reproducción, porque es la misma variable `protección` reutilizada).

**Sin lado de semilla, decisión del usuario:** "no habrá datos de referencia cómoda porque los fundadores no tienen esa información" — verificado: la amistad inicial de los fundadores se asigna directo (`_asignar_amistades_entre_adultos_sin_hijos`), sin pasar por `_add_contacto`, así que su `self.contactos` está vacío en el tick 0 — no hay dato real que congelar. Se normaliza SOLO contra `medianas_poblacion_actual['mediana_contactos_amigos']` (ampliada con esta séptima cantidad en `_actualizar_medianas_poblacion_actual`).

**Nota pendiente sin resolver, mencionada por el usuario mismo turno:** "habíamos mencionado una normalización usando la cohorte anterior como referencia" — buscado en este changelog y en la memoria del proyecto, no hay registro de esa idea específica. Queda pendiente aclarar con el usuario qué significa exactamente "cohorte anterior" (¿la generación de los padres? ¿una foto de la población de ticks atrás?) antes de intentar implementarla.

**Validado con las mismas 3 semillas y misma estructura de script que las corridas anteriores de coetaneidad:**

| Semilla | Referencia cómoda sola | + Red de amigos (contactos) |
|---|---|---|
| 20260730 | 28,324 t / 194 m / 94 n | 12,660 t / 172 m / 72 n |
| 999 | 11,181 t / 173 m / 73 n | 17,029 t / 167 m / 67 n |
| 555 | 12,147 t / 178 m / 78 n | 13,021 t / 178 m / 78 n |

**Mixto respecto a solo-referencia-cómoda** (una semilla baja bastante, dos suben) — vuelve al patrón de ruido habitual en vez de la consistencia excepcional de la sección anterior. Aun así, las tres semillas siguen muy por encima del punto de partida del día (2,500-9,000 ticks con las primeras variantes) — entre 12,600 y 17,000 ticks en las tres. Extinción sigue sin resolverse.

### 20260816 — "cohorte anterior" (generación de los padres, genealógica) como tercera referencia — PRIMERA corrida que NO se extingue en 30,000 ticks

**Aclaración del usuario sobre "cohorte anterior":** no es un estado actual (no es "agentes que hoy tienen hijos vivos") — es una noción **genealógica**: la generación inmediatamente anterior a la propia (padres, abuelos, etc.), definida por linaje, no por si el padre sigue vivo o sigue teniendo ese hijo en particular. Verificado que el modelo no tenía ese dato — se agregó `TurtleAgent.generacion` (0 = fundador, heredada del padre +1 para nacidos en simulación) y `MaslowModel.medianas_por_generacion` (recalculada cada tick, una mediana por número de generación, mismo patrón que `medianas_poblacion_actual`).

**Decisión del usuario: tercera referencia, para todos los factores.** "Referencia más cómoda" pasa de comparar 2 referencias (semilla, población actual) a 3 (+ cohorte anterior = generación propia − 1, con respaldo a la semilla si no hay nadie vivo en esa generación — incluye a los fundadores, que no tienen "generación −1"). Aplica igual a los 6 factores de protección (mínimo de las 3), el riesgo (máximo de las 3), y también al factor de contactos con amigos (mínimo de población actual y cohorte anterior — sigue sin lado de semilla, pero la cohorte anterior SÍ acumula contactos reales con el tiempo, a diferencia de la semilla congelada en el tick 0).

**Validado con las mismas 3 semillas de siempre:**

| Semilla | Resultado |
|---|---|
| 20260730 | 13,918 t / 223 m / 123 n |
| 999 | 8,941 t / 167 m / 67 n |
| **555** | **30,000 t (tope de la corrida) / 229 m / 130 n / población final: 1 — NO se extinguió** |

**Primera vez en toda esta investigación (desde el 30 de julio) que una corrida no llega a la extinción dentro del límite de ticks probado.** Verificado directamente en el `resultado.json`: `poblacion_final: 1`, no 0 — quedaba un agente vivo cuando la corrida se detuvo por alcanzar el tope de 30,000 ticks, no porque la población se acabara. Las otras dos semillas sí se extinguieron (`poblacion_final: 0` confirmado en ambas).

**Advertencia honesta antes de celebrar:** con 1 solo sobreviviente, "no extinta" no es lo mismo que "estable" — un único agente no tiene con quién interactuar ni reproducirse; podría extinguirse en el tick 30,001 igual de fácil. No se ha corrido más allá de 30,000 para saber qué pasa después. **Pendiente:** repetir la semilla 555 con un tope de ticks más alto para ver si ese único sobreviviente se sostiene, se multiplica, o eventualmente muere.

### 20260816 (2/2) — matriz de 6 semillas × 3 edades repetida, código completo (con cohorte anterior + red de amigos), cada combinación en su propio proceso

**Corrección de un error propio antes de repetir la corrida:** la matriz anterior (KK, sección "20260815-16" de más arriba) se había descrito como "cada combinación en su propio proceso", pero al revisar el script real resultó falso — las 18 corrieron en un solo proceso con un bucle, así que compartían el bug de caché del vector de edades documentado arriba. Esta vez, cada una de las 18 combinaciones se corrió como un proceso de `python.exe` independiente (`RR_combo.py <semilla> <edad>`, invocado 18 veces por separado) — semillas genuinamente independientes. Se agregó además una advertencia explícita en el código, junto a `EDADES_CACHE`, y una memoria de proyecto (`bug_cache_vector_edades.md`) para no repetir el error.

**Resultado — 4 de 18 combinaciones NO se extinguieron dentro de los 30,000 ticks de tope:**

| Edad inicial | 20260730 | 999 | 555 | 42 | 2024 | 8675309 | Promedio* |
|---|---|---|---|---|---|---|---|
| 25 | 13,918 | **30,000 (16 vivos)** | 17,467 | 11,594 | 27,421 | 8,542 | ~18,174 |
| 35 | 16,270 | 12,857 | 6,470 | 10,292 | 23,452 | **30,000 (241 vivos)** | ~16,557 |
| 45 | **30,000 (16 vivos)** | 8,677 | 12,077 | 10,341 | 15,234 | **30,000 (19 vivos)** | ~17,722 |

*Promedio calculado tomando 30,000 literal para las 4 corridas censuradas — está SUBESTIMADO, el tiempo real de supervivencia de esas 4 es "más de 30,000", no exactamente 30,000.

**Comparado contra la tabla original (antes de todos los arreglos de hoy y ayer): 25≈6,540→18,174; 35≈5,443→16,557; 45≈5,990→17,722 — los promedios casi se triplicaron.** Efecto real, no ruido — acumulado de Social/Esteem desacoplados, dilución por edad, cascada de menores, FIX-T2, coetaneidad con cohorte anterior, y red de amigos.

**Caso más notable: `edad=35, semilla=8675309` terminó con 241 agentes vivos** — no un superviviente solitario como la sección anterior (semilla 555, 1 agente), una población numerosa todavía activa al llegar al tope de ticks. Análisis de crecimiento: ver sección siguiente.

### 20260816 (3/2) — ¿alguna corrida tuvo crecimiento exponencial? Análisis de las 14 que se extinguieron y las 4 que no

**Método:** para cada corrida, se ubica el mínimo de población (el fondo del bache temprano, ya documentado como patrón universal en esta investigación) y se ajusta `ln(población) vs tick` por mínimos cuadrados desde ese mínimo hasta el final — separando la fase de caída inicial de la fase de recuperación, en vez de mezclarlas. Si la tasa de crecimiento (la pendiente) se mantiene o SUBE en la segunda mitad de la recuperación, es compatible con exponencial (o incluso acelerando); si BAJA a la mitad o menos, es desaceleración — más parecido a crecimiento logístico/autolimitado que a exponencial puro.

**Las 14 corridas que se extinguieron dentro del tope:** nunca superan su población inicial (~95-101) — el "pico" de población es literalmente el arranque, todo lo que sigue es declive hasta cero. No hay fase de crecimiento que analizar en ninguna de las 14; no aplica la pregunta de "exponencial o no".

**Las 4 que NO se extinguieron — resultado mixto, un solo caso real:**

| Corrida | Mínimo (tick) | Final (tick 30,000) | Tasa 1ª mitad | Tasa 2ª mitad | Veredicto |
|---|---|---|---|---|---|
| edad=25, semilla=999 | 3 (13,700) | 16 | 0.000232 | 0.000048 | **Desacelera** — no exponencial |
| **edad=35, semilla=8675309** | 11 (4,000) | **241** | 0.000078 | **0.000115** | **Tasa sostenida/acelerando — compatible con exponencial** (R²=0.72) |
| edad=45, semilla=20260730 | 5 (5,250) | 16 | 0.000026 | 0.000057 | Acelera, pero población muy chica (señal débil) |
| edad=45, semilla=8675309 | 3 (14,350) | 19 | 0.000167 | **−0.000010** | **Ya revirtió** — dejó de crecer, va de nuevo hacia abajo |

**Solo `edad=35, semilla=8675309` muestra evidencia real de crecimiento acelerando, no solo sobrevivencia frágil.** Se recuperó de un mínimo de 11 agentes (tick 4,000) a 241 (tick 30,000), con la tasa de crecimiento de la segunda mitad de esa recuperación MÁS ALTA que la primera (0.000115 vs 0.000078) — el ajuste lineal de `ln(población)` contra tick tiene un ajuste razonable (R²=0.72). Tiempo de duplicación implícito, si la tasa se mantuviera constante: ~9,750 ticks. **No se puede afirmar que esto sea "crecimiento exponencial confirmado"** — el R² no es perfecto (hay ruido real de ABM) y 30,000 ticks es donde se cortó la corrida, no donde terminó el fenómeno; habría que extender esta semilla más allá de 30,000 para confirmar si la aceleración se sostiene o si también empieza a saturarse como pasó con `edad=45, semilla=8675309`.

**Las otras 3 "supervivientes" son mucho más frágiles:** poblaciones de 16-19 agentes, dos de tres desacelerando y una ya revirtiendo — más parecido a un rescate parcial y precario que a una recuperación real. `edad=25/999` y `edad=45/8675309` en particular podrían ir camino a la extinción de nuevo si se les diera más tiempo, no a la estabilización.

**Extensión decidida:** se corre `edad=35, semilla=8675309` (el único caso con evidencia real de aceleración) hasta 60,000 ticks — en curso.

---

### 20260816 (4/2) — Población Mínima Viable: dato agregado al resumen del simulador

`model.poblacion_min` (el piso poblacional más bajo tocado en toda la corrida) **ya existía** — se calcula cada tick (línea ~10031), ya vivía en el CSV por tick (columna `Poblacion_Min`) y en el print de consola al terminar. Lo único que faltaba era pasarlo también al diccionario `resumen` que devuelve `run_simulation_optimizada` (y por tanto a cada `resultado.json`) — hoy solo tenía `poblacion_final`, no el mínimo histórico. Se agregó como `resumen['poblacion_min_historico']`, justo después de `poblacion_final`, sin tocar ningún cálculo de la simulación — cero cambio de comportamiento, solo se expone un dato que ya se computaba.

**Nota metodológica para leer este dato en analytics:** solo es evidencia de "Población Mínima Viable" cuando la corrida **no** se extinguió (`poblacion_final > 0`). Si se extinguió, `poblacion_min_historico` es simplemente el último tramo antes de llegar a cero — no dice nada sobre si la población podía sobrevivir desde ahí, así que analytics debe filtrar por `poblacion_final > 0` antes de usar este campo para cualquier comparación contra los rangos de la literatura (Shaffer 1981, Nature 2020, etc.).

**Pendiente, lado analytics:** todavía no se implementa la lectura/tabla comparativa en `20260721_maslow_analytics_integrado.py` que cruce este dato contra los rangos documentados.

### 20260816 (5/2) — Propuesta: comparación por cohorte de edad con bandas, contra las variantes de coetaneidad activas

Retomando el punto abierto del `HANDOFF_pendientes_20260804.md` §3 ("comparación por cohorte de edad", nunca implementado en su forma original). Antes de escribir código, la propuesta:

**No es una prueba nueva desde cero** — ya existe código dormido de la "propuesta 3" (`_referencia_semilla_por_edad`, `_varas_coetaneos_semilla`, agosto 15) que hace exactamente esto: en vez de comparar contra la mediana de TODA la población fundadora, compara contra la mediana de los fundadores que caían en la misma banda de edad (`_FRANJAS_EDAD_DIAS`) que el agente tiene ahora.

**Problema metodológico con reusar tal cual esa prueba vieja:** se corrió en agosto ANTES de que existieran `cohorte_anterior` (generación de los padres) y `red_amigos` (contactos con amigos) — no sería una comparación justa contra el mecanismo activo hoy ("referencia más cómoda" + cohorte anterior + red de amigos), porque cambiaría más de un factor a la vez, rompiendo la disciplina de un-factor-a-la-vez que se ha seguido en toda esta investigación.

**Propuesta correcta para que la comparación sea justa:** dejar intacta toda la lógica activa hoy (MIN entre {semilla, población actual, cohorte anterior} para protección; MAX para riesgo; cohorte anterior genealógica; red de amigos) y cambiar **solo** cómo se calcula el componente `semilla` dentro de esa terna — de "una mediana única, igual para todos los agentes sin importar su edad" a "la mediana de los fundadores de banda de edad similar al agente". Es decir: banda de edad reemplaza al número plano únicamente en el lugar donde hoy se usa `semilla`, sin tocar el resto de la fórmula.

**No implementado ni corrido todavía** — queda como propuesta a la espera de que se libere cómputo del OFAT planeado (decisión del usuario: el OFAT programado va primero; esta comparación, y las extensiones de semillas a extinción/estabilidad, van después si sobra tiempo).

**20260817 — superada por el diseño real que se implementó, ver sección siguiente.** El usuario decidió no quedarse con "más cómoda + bandas" — pidió ver el efecto de dos cambios (bandas de edad, y sustituir la lógica MIN/MAX por el PRODUCTO de las 3 referencias) por separado, para no confundir ambos efectos. La propuesta de arriba queda documentada como parte del diseño iterativo, pero el experimento que realmente se corrió es el de abajo.

---

### 20260817 — experimento etiquetado: bandas de edad × producto de las 3 referencias (4 configuraciones)

**Contexto de la decisión (para que quede completo en la tesis):** el asistente señaló que este experimento revive una idea ya probada y revertida el 4-5 de agosto de 2026 (comparar contra fundadores de la misma banda de edad, o ponderados por cercanía de edad) — se había revertido porque reintroduce la edad en el cálculo "por la puerta de atrás", contaminando potencialmente la interpretación del ajuste a Gompertz (pieza central de la tesis). **Justificación del usuario para proceder de todas formas:** el modelo no recibe insumos ni procesa reglas biológico-demográficas explícitas — toda la dinámica sale del grado de satisfacción de los agentes y de efectos emergentes; comparar por banda de edad no equivale a programar una tabla de mortalidad. **Acuerdo explícito de encuadre:** este experimento queda **etiquetado como tal** (no reemplaza "referencia más cómoda", que se conserva intacta y activa por default) — **salvo que demuestre estabilizar la población**, en cuyo caso se reconsidera su estatus.

**Las 4 configuraciones comparadas:**

| Config | Combinación de las 3 referencias | ¿Por banda de edad? |
|---|---|---|
| 0 — activa (default, sin cambios) | "Más cómoda": MIN de las 3 para protección, MAX para riesgo | No — mediana plana |
| A | "Más cómoda" (igual que 0) | Sí |
| B | Producto de las 3 (suma de log-razones) | No — mediana plana |
| C | Producto de las 3 | Sí |

Los 8 factores (Energy, Security, Social, Esteem, familiares, amistad, contactos-amigos, crías) reciben el mismo tratamiento en las 4 configuraciones — decisión explícita del usuario de que crías/riesgo no quede aparte. Única excepción, igual en las 4: "contactos con amigos" nunca usa semilla (fundadores sin historial de contactos en tick 0, decisión del 20260815-16) — siempre 2 referencias, nunca 3.

**Duda técnica del usuario, resuelta antes de implementar:** ¿usar `log(agente) − log(referencia)` en vez de `log(razón)`? Son la misma identidad algebraica, así que NO cambia la escala (la preocupación original). Pero SÍ cambia la protección numérica: la fórmula activa aplica el piso `PISO_LOG=1e-3` a la RAZÓN completa antes del logaritmo — necesario porque los satisfactores sí llegan a 0.0 en la práctica (estado real y frecuente, no un caso extremo). Calcular los logaritmos por separado pierde ese piso (necesitaría uno nuevo dentro de cada log, con un comportamiento distinto y potencialmente más extremo en los estados de satisfactor bajo, justo los que más pesan). **Decisión: se mantiene `log(max(PISO_LOG, razón))` tal cual, aplicado 3 veces (una por referencia) en el modo "producto".**

**Implementación:** un solo interruptor nuevo, `COETANEIDAD_MODO` (`"comoda"` default / `"bandas_comoda"` / `"producto_plano"` / `"producto_bandas"`), leído por una función compartida (`TurtleAgent._termino_coetaneidad`) que calculan tanto la fórmula de muerte como la de reproducción — evita 4 copias casi idénticas de cada fórmula. Estructuras nuevas para las medianas por banda de edad: `MaslowModel._actualizar_medianas_por_generacion_y_franja` (cohorte anterior × franja) y `_actualizar_medianas_actual_por_franja` (vivos × franja) — la de semilla × franja ya existía desde el 4 de agosto (`semilla_satisfactores_por_franja`, sin usarse hasta hoy). Mismo resguardo que ya tenía semilla-por-franja: si una combinación (generación, franja) o (franja) se queda sin agentes, cae a la mediana plana de esa misma referencia. Solo se calculan estas estructuras nuevas cuando `COETANEIDAD_MODO` las necesita (costo adicional evitado en corridas que no las usan).

**Verificación de que el modo default no cambió nada** (crítico — se reescribieron las dos fórmulas activas para parametrizarlas): corrida corta (800 ticks, semilla 20260730, edad 25), código antes y después del refactor, resultado IDÉNTICO — población final 47, muertes 87, nacimientos 34, mismas estadísticas de Gini/densidad/etc. en ambas. El refactor es transparente para el comportamiento ya validado.

**Prueba de humo (600 ticks, 1 semilla, no es el resultado final — solo confirma que corre y da una primera idea de dirección):**

| Modo | Población final | Muertes | Nacimientos |
|---|---|---|---|
| comoda (0) | 56 | 71 | 27 |
| bandas_comoda (A) | 83 | 52 | 35 |
| producto_plano (B) | 32 | 79 | 11 |
| producto_bandas (C) | 33 | 82 | 15 |

A esta escala tan corta, A se ve mejor que la base y B/C claramente peor — consistente con la advertencia de escala (producto triplica la magnitud de protección Y riesgo, así que las probabilidades se vuelven más extremas en ambas direcciones, no necesariamente "mejores"). **No es concluyente — falta la validación real con las 3 semillas estándar, en curso.**

**Resultado real (30,000 ticks, 3 semillas), configuraciones B y C — las 6 corridas terminaron, las 6 se extinguieron, mucho antes que la línea base:**

| Semilla | B — producto_plano | C — producto_bandas |
|---|---|---|
| 20260730 | 12,291 t / 132 m / 32 n | 6,589 t / 152 m / 52 n |
| 999 | 14,816 t / 128 m / 28 n | 12,623 t / 146 m / 46 n |
| 555 | 6,309 t / 129 m / 29 n | 6,554 t / 156 m / 56 n |

Comparar contra la línea base (config 0, "comoda"): 28,324 / 11,181 / 12,147 ticks. **Confirma la advertencia de escala que se había señalado antes de correr**: sumar los 3 log(razón) en vez de tomar solo el más favorable triplica aproximadamente la magnitud de D, así que la probabilidad de morir se vuelve mucho más decidida (más lejos de 0.5) para cualquier agente que no esté simultáneamente bien parado contra las TRES referencias a la vez — y eso castiga mucho más de lo que ayuda. Config A (bandas_comoda) sigue corriendo — al no cambiar la escala, se espera que se parezca más a la línea base.

**20260817 (3/3) — un quinto y sexto modo, a petición del usuario: "promedio" en vez de "producto".** Mismo mecanismo (usa las 3 referencias a la vez, no solo la más fácil) pero **dividiendo entre 3** en vez de solo sumar los log(razón) — equivale a la media GEOMÉTRICA de las 3 razones en vez de su producto, así que no triplica la escala de D. Nuevos modos `promedio_plano`/`promedio_bandas` (mismo patrón que `producto_plano`/`producto_bandas`). Refactor: se centralizó el mapa modo→(combinación, ¿usa bandas?) en `_COETANEIDAD_MODOS`, para no tener que acordarse de agregar cada modo nuevo en 4 lugares del código por separado.

**Verificación tras el cambio:** `comoda` sigue exactamente igual (600 ticks, semilla 20260730: 56 población final, 71 muertes, 27 nacimientos — idéntico al smoke test anterior). Prueba de humo de los 2 modos nuevos, mismos 600 ticks:

| Modo | Población final | Muertes | Nacimientos |
|---|---|---|---|
| comoda (0) | 56 | 71 | 27 |
| promedio_plano | 47 | 78 | 25 |
| promedio_bandas | 55 | 79 | 34 |
| *(producto_plano, referencia)* | *32* | *79* | *11* |
| *(producto_bandas, referencia)* | *33* | *82* | *15* |

Como se esperaba: promediar acerca el resultado a la línea base (47 y 55, contra 56) en vez de hundirlo (32-33 de producto). **6 corridas nuevas lanzadas (promedio_plano/promedio_bandas × 3 semillas estándar), mismo tope de 30,000 ticks.**

**Resultado real (30,000 ticks, 3 semillas) — las 6 corridas de promedio_* terminaron, las 6 se extinguieron, contradiciendo lo que sugería la prueba de humo:**

| Semilla | producto_plano | promedio_plano | producto_bandas | promedio_bandas |
|---|---|---|---|---|
| 20260730 | 12,291 t | **9,368 t** | 6,589 t | **8,696 t** |
| 999 | 14,816 t | **5,812 t** | 12,623 t | **7,128 t** |
| 555 | 6,309 t | **5,343 t** | 6,554 t | **5,714 t** |

Promediar corrigió la escala (confirmado en la prueba corta) pero a 30,000 ticks resultó igual de malo o peor que sumar en 5 de 6 casos — sin explicación firme, no se investigó más a fondo porque el resultado de A (abajo) volvió el punto irrelevante para la decisión de fondo.

**Resultado real de config A (bandas_comoda) — dramáticamente distinto: las 3 semillas sobreviven el tope completo de 30,000 ticks, sin extinguirse:**

| Semilla | 0 — comoda (histórico, extinta) | A — bandas_comoda |
|---|---|---|
| 20260730 | 28,324 t | **30,000 t, pob=280** (mínimo tocado: 32) |
| 999 | 11,181 t | **30,000 t, pob=1,130** (mínimo tocado: 36) |
| 555 | 12,147 t | **30,000 t, pob=1,408** (mínimo tocado: 32) |

Primer resultado de las 15 corridas de este bloque que rompe con el patrón de extinción — no solo sobrevive, sigue creciendo al llegar al tope.

**Alerta metodológica investigada con datos antes de aceptar el resultado (discusión con el usuario):** revisando `exposicion_edad_S*.csv` de las 3 corridas de A, las franjas de edad adulta (30-45, 45-65, 65+) se quedan con 0-5 agentes vivos la mayor parte de la corrida — la misma muestra chica ya documentada el 4 de agosto, esta vez interactuando con "más cómoda" (que toma el MÍNIMO de las 3 referencias). El usuario ofreció una justificación alternativa (bandas de edad chicas = "más libertad", análogo a un fenómeno social real) — se le respondió que esa hipótesis compite con, pero no descarta, un problema DISTINTO: el mínimo de varias estimaciones ruidosas está sesgado hacia abajo por pura estadística (fenómeno conocido como *winner's curse* en economía — Capen, Clapp & Campbell 1971; Thaler 1988, "Anomalies: The Winner's Curse", *Journal of Economic Perspectives*), sin que la población realmente esté "más libre".

**Instrumentación de diagnóstico** (`DIAGNOSTICO_VARA_GANADORA`, `Counter` en vez de lista para no crecer sin control de memoria en corridas con miles de agentes): registra, cada vez que "más cómoda" elige una referencia, de cuál de las 3 salió y con cuántos agentes detrás (campo `'n'` agregado a todas las estructuras de medianas). Primera corrida de diagnóstico (semilla 20260730, 10,000 ticks): **16.6% de las elecciones vienen de una muestra de 5 agentes o menos** — la mayoría (83.4%) viene de muestras razonables, consistente con que hay tanto un efecto real (bandas de edad distintas tienen medianas genuinamente distintas, ver hallazgo del 4-5 de agosto sobre adolescentes) como ruido de muestra chica, sin que uno anule al otro.

**Matriz 6 semillas × 3 edades (20260730/999/555/42/2024/8675309 × 25/35/45 años), SOLO config A, con diagnóstico activado — detenida por el usuario tras 11 de 18 corridas (información suficiente):**

| Semilla × Edad | Población final | Mínimo tocado | % ruido muestra chica |
|---|---|---|---|
| 20260730 × 25 | 280 | 32 | 19.2% |
| 20260730 × 35 | 570 | 43 | 5.8% |
| 20260730 × 45 | 195 | 38 | 29.9% |
| 999 × 35 | 67 | 14 | 36.7% |
| 999 × 45 | 33 | 24 | 41.0% |
| 555 × 45 | 66 | 39 | 46.2% |
| 42 × 25 | 136 | 46 | 32.5% |
| 2024 × 25 | 556 | 39 | 47.4% |
| 2024 × 35 | 182 | 24 | 31.4% |
| 2024 × 45 | 138 | 14 | 25.0% |
| 8675309 × 45 | 449 | 28 | 32.9% |

**Las 11 corridas completadas sobrevivieron el tope de 30,000 ticks — cero extinciones, algo que no había pasado en ningún otro bloque de esta investigación.** El % de ruido de muestra chica varía bastante entre corridas (5.8%-47.4%), sin patrón claro por edad o semilla a simple vista — dato real, no se investigó la fuente de esa variación más a fondo (quedó fuera de alcance).

### 20260817 (4/4) — config F: "bandas_suavizadas", suavización por confiabilidad (Small Area Estimation)

**Motivación:** la matriz anterior confirma que A sobrevive consistentemente, pero con una fracción de ruido de muestra chica real y variable. Se le explicó al usuario el marco de **Small Area Estimation** (Rao & Molina, 2015) — cuando una subpoblación (aquí, una banda de edad) tiene pocos casos, la práctica estándar en estadística/demografía es **suavizar** (*shrinkage*): mezclar el estimado local con uno más grande y confiable, en vez de usar el local tal cual o descartarlo. Antecedente demográfico: tablas de vida relacionales de Brass (1971). El usuario pidió implementarlo.

**Diseño:** cada mediana por banda se MEZCLA con la mediana plana de la misma referencia, antes de que "más cómoda" elija entre las 3:

```
peso_muestra = n / (n + K_MUESTRA_SUAVIZADO)          # K=10, elegido por criterio, no calibrado
peso_ancho   = ANCHO_REFERENCIA_DIAS / (ANCHO_REFERENCIA_DIAS + ancho_banda)  # referencia=365 días
peso         = peso_muestra × peso_ancho
mediana_final = peso × mediana_banda + (1 − peso) × mediana_plana
```

Dos señales de confiabilidad, no solo una: tamaño de muestra (más agentes → más peso a la banda) Y ancho de la banda en años (banda angosta, gente más parecida entre sí → más peso; "65_plus" es abierta hacia arriba, se le pone un techo práctico de 100 años para no dividir entre infinito). `K_MUESTRA_SUAVIZADO` y `ANCHO_REFERENCIA_DIAS` son parámetros nuevos, elegidos por criterio — se documentan como tales, no se presentan como derivados de la fórmula original ni calibrados con datos.

**Implementación:** nuevo modo `bandas_suavizadas` en `COETANEIDAD_MODO`. `_COETANEIDAD_MODOS` pasa de (combinación, ¿usa bandas? booleano) a (combinación, tipo de banda: `None`/`'dura'`/`'suave'`). Tres métodos nuevos en `TurtleAgent` (`_referencia_semilla_por_edad_suavizada`, `_referencia_actual_por_edad_suavizada`, `_referencia_cohorte_anterior_por_edad_suavizada`), función compartida `_combinar_banda_con_plana`.

**Verificación:** `comoda` sigue exactamente igual tras el refactor (56/71/27, idéntico a todos los smoke tests anteriores). Prueba de humo de `bandas_suavizadas` (600 ticks, semilla 20260730): 51 población final / 74 muertes / 25 nacimientos — entre `comoda` (56) y `bandas_comoda` (83), como se esperaría de una versión "a medias" entre banda cruda y plana. **Validación con las 3 semillas estándar, 30,000 ticks, diagnóstico activado, en curso.**

**Resultado real de F — contraintuitivo, peor que A en las 3 semillas:**

| Semilla | A — bandas_comoda | F — bandas_suavizadas |
|---|---|---|
| 20260730 | 30,000 t, pob=280 | 30,000 t, pob=**59** |
| 999 | 30,000 t, pob=1,130 | 30,000 t, pob=**7** |
| 555 | 30,000 t, pob=1,408 | **15,920 t, EXTINTA** |

**Corrección explícita de la lectura anterior:** el diagnóstico de "vara ganadora" había sugerido que ~83% del efecto de A venía de muestras razonables, no de ruido — F contradice esa lectura. Suavizar TODAS las bandas (no solo las de 5 agentes o menos) hacia la mediana plana quita la mayor parte de la ventaja de A, lo que indica que el beneficio depende de la volatilidad de las bandas en general, no solo de las más chicas — consistente con *winner's curse* (Capen, Clapp & Campbell 1971; Thaler 1988) como explicación dominante, más que con un efecto demográfico real capturado limpiamente por las bandas.

### 20260817 (5/5) — ranking metodológico de las 7 configuraciones, y config G (promedio_suavizadas)

A petición del usuario, se ordenaron las 7 configuraciones (0, A-F) por rigor metodológico en tres criterios: (1) ¿escoge siempre la referencia más favorable de las 3, o las usa todas? (2) ¿la combinación de razones es la estadísticamente correcta (promedio/media geométrica) o no (suma/producto)? (3) ¿corrige el sesgo de edad, y la confiabilidad de muestra dentro de cada banda? Orden resultante, de más a menos defendible: **E > D > C > B > F > A > 0** — casi exactamente al revés del orden de sobrevivencia real.

**Config G ("promedio_suavizadas"):** la celda que faltaba en la cuadrícula combinación×banda entre las variantes más defendibles — combina "promedio" (sin cherry-picking, D/E) con "suave" (shrinkage, F). Como ambos interruptores (`combinación`, `tipo_banda`) ya eran independientes en `_COETANEIDAD_MODOS`, la implementación fue una sola entrada nueva en el diccionario, sin funciones nuevas. Verificado sin regresión en `comoda`.

**Resultado: matriz completa de 6 semillas × 3 edades (18/18, corrida hasta el final a petición del usuario) — las 18 se extinguieron, ninguna sobrevivió.** Media general 7,442 ± 2,778 ticks (medias por edad: 25→6,664; 35→8,861; 45→6,803 — sin diferencia relevante por edad). Es la configuración *más* defendible en papel y la que peor sobrevive de las 8 probadas — más rápido incluso que la línea base histórica (0: 17,217 ticks promedio). Nota técnica: `DIAGNOSTICO_VARA_GANADORA` no aplica a modos "producto"/"promedio" (no hay una única "vara ganadora" que medir cuando se usan las 3 referencias a la vez) — reportó `None` en las 18 corridas, esperado, no es un error.

**Conclusión reforzada, ahora con evidencia doble (F y G):** cualquier corrección que reduzca la generosidad estructural de "más cómoda" —suavizar las bandas, promediar en vez de escoger, o ambas— hunde la sobrevivencia. El mecanismo que sostiene a la población no parece ser una comparación demográfica más precisa; parece ser, en buena medida, el propio sesgo de "quedarse siempre con la referencia más favorable".

### 20260817 (6/6) — decisión: `bandas_comoda` (config A) queda como línea base

**Decisión explícita del usuario, tras ver la matriz completa de G:** se mantiene A como configuración por defecto del simulador en adelante, pese al desbalance metodológico documentado arriba. Justificación registrada: es la única de las 8 configuraciones probadas con sobrevivencia consistente (11 de 11 en su propia matriz 6×3, 3 de 3 semillas estándar con poblaciones de cientos a miles de agentes, todavía creciendo al llegar al tope de 30,000 ticks) — todo lo demás, incluidas las variantes más rigurosas (D, E, G), se extingue de forma consistente.

**Cambio de código:** `DEFAULT_PARAMS["COETANEIDAD_MODO"]` pasa de `"comoda"` a `"bandas_comoda"` — mismo cambio en el respaldo interno de `MaslowModel.__init__`. `"comoda"` **no se borra** — sigue disponible y con su comportamiento histórico intacto si se pide explícitamente (verificado: 56/71/27, igual que siempre). Verificado que omitir `COETANEIDAD_MODO` ahora da el mismo resultado que pedir `"bandas_comoda"` explícito (pob_final=83 en ambos casos, prueba de humo de 600 ticks).

**Tensión metodológica, anotada para la tesis, no oculta:** `bandas_comoda` es, de las 8 configuraciones, la que hace cherry-picking (winner's curse) sin corregir la confiabilidad de la muestra chica que esa elección introduce (~17-47% medido). La decisión prioriza la sostenibilidad demográfica observada sobre el rigor estadístico de la comparación — un trade-off real, documentado explícitamente en el código (comentario junto a `COETANEIDAD_MODO` en `DEFAULT_PARAMS`) y aquí, no una conclusión de que el mecanismo esté "validado".

---

### 20260817 (7/7) — Línea B, Tanda 2: aplicada la unificación de factores de vínculo (§2.8)

Retomando el pendiente registrado el 30 de julio (§2.8 del HANDOFF de esa fecha): `interact()` y `_evaluar_destino()` usaban dos escalas distintas para el mismo concepto (fuerza del vínculo padre/hijo, hermanos, amigos, desconocido) — decidido entonces que prevalecen los valores de `_evaluar_destino`, pendiente aplicar el ajuste en `interact()`.

**Aplicado:** `_evaluar_destino` usa 3 niveles (multiplicadores sobre un beneficio): ninguno=1.0×, amigos=1.5×, padre/hijo=2.0× — sin nivel propio para hermanos. `interact()` usaba 4 niveles (fracciones de `energiaminima`, no multiplicadores — unidades distintas, así que se trasladan las RAZONES, no los números crudos): ninguno=0.1, amigos=0.2, hermanos=0.3, padre/hijo=0.4. Nuevo, anclado al piso 0.1 que ya tenía: amigos = 0.1×1.5 = **0.15**, padre/hijo = 0.1×2.0 = **0.2**.

**Consecuencia real, no solo de forma — hermanos pierde su trato preferente.** Como `_evaluar_destino` no distingue hermanos de un desconocido, aplicar fielmente "prevalecen los valores de `_evaluar_destino`" los colapsa al mismo piso que un desconocido (0.1) — antes tenían 0.3 (el triple). Es la lectura correcta de la decisión ya tomada, pero es un cambio de comportamiento real, no cosmético — anotado en el código y aquí para que quede a la vista si en algún momento se quiere revisar esa consecuencia específica en vez de la unificación en general.

**Verificado:** compila, corre sin error (600 ticks, semilla 20260730, config activa `bandas_comoda`: 87 población final / 56 muertes / 43 nacimientos — distinto de antes del cambio, como se espera de un ajuste real, no un bug).

**20260817 (7/7, 2/2) — corrección: hermanos NO se colapsa al piso.** Petición del usuario tras ver la consecuencia documentada arriba: hermanos debe quedar con un valor intermedio entre amigos y padre/hijo, no igualado a un desconocido. Se agregó el nivel de hermanos en `interact()` (0.175, punto medio entre 0.15 y 0.2) **y también en `_evaluar_destino`** (1.75×, punto medio entre 1.5× y 2.0×, nivel que antes no existía ahí en absoluto) — se mantienen las dos funciones unificadas en 4 niveles, no 3. De paso, se reordenaron los `elif` de `_evaluar_destino` para revisar primero el vínculo más fuerte (padre/hijo), luego hermanos, luego amigos — antes amigos se revisaba primero, lo que podía tapar una relación más fuerte si coincidían (poco probable en la práctica, pero incorrecto). Detección de hermanos: mismo `.parent` compartido (no `self.hermanos`, lista que nunca se llena en ningún camino activo del código — era solo para un emparejamiento sintético de "hermanos" entre fundadores sin hijos, retirado el 2026-02-16; hallazgo de paso, no un bug nuevo, fuera de alcance para tocar ahora). Compila y corre sin error; el smoke test de 600 ticks dio el mismo resultado que antes de este ajuste específico (87/56/43) — no se toma como verificación de que el valor 0.175 ya se está aplicando, solo de que el código corre, porque es plausible que en esa ventana tan corta no haya ocurrido ninguna interacción real entre hermanos.

### 20260817 (8/8) — Línea B, Tanda 2 punto 10: implementado `trayectos_ACUMULADO_*.csv`

Retomando el pendiente registrado el 30 de julio (§2.10 del HANDOFF de esa fecha, nunca codificado). Una fila por trayecto CERRADO (completado o abandonado) hacia un destino — compara el vector de satisfactores ESPERADO al fijar el destino contra el REALMENTE obtenido al cerrar, para medir el error de anticipación del agente.

**Columnas, tal como se acordaron en julio:** `Tick, Agente_ID, Num_Amigos, Padre_Vivo, Num_Hermanos, Num_Hijos, Necesidad_Activa, Tipo_Destino, Destino_ID, Vector_Esperado_{E,S,So,Es}, Vector_Obtenido_{E,S,So,Es}, Costo_Esperado, Costo_Real, Distancia_Chebyshev, Ticks_Reales, Extracciones_Oportunistas, Interacciones_Oportunistas, Trayecto_Completado, Causa_Abandono, Edad, Autorrealizado, Densidad_Local_Origen, Candidatos_Evaluados`.

**Respetado el criterio ya decidido sobre NA vs. 0:** `Vector_Esperado_*` lleva `NA` (no 0) en los 3 componentes que no son la necesidad activa del trayecto — el modelo hoy solo estima el satisfactor de la necesidad activa al evaluar un destino (`_evaluar_destino`/`_evaluar_trayecto_completo` producen un escalar de conveniencia, no un vector de 4), así que un cero saldría sesgado al calcular el error de anticipación en Tanda 3. `Vector_Obtenido_*` SÍ va completo en las 4 — son valores ya vividos (delta de satisfactores entre el inicio y el cierre del trayecto), sin esa limitación.

**Implementación:** un trayecto se ABRE (`TurtleAgent._iniciar_trayecto_acumulado`) solo cuando se elige un destino NUEVO (no cuando FIX-T2 conserva uno persistente de un tick anterior — eso sigue siendo el mismo trayecto). Se CIERRA (`_cerrar_trayecto_acumulado`) en dos puntos de `_motor_busqueda_netlogo`: cuando `_ejecutar_busqueda` reporta éxito real (`Trayecto_Completado=True`), o cuando `_destino_sigue_valido` invalida el destino guardado antes de reelegir (`Trayecto_Completado=False`, con `Causa_Abandono` real: `recurso_agotado` o `agente_murio`, mismos criterios que ya usaba `_destino_sigue_valido`) — **los trayectos abandonados se registran a propósito**, son los más informativos y se pierden si solo se registran llegadas. `Extracciones_Oportunistas`/`Interacciones_Oportunistas` cuentan cuántas veces FIX-Z (a) actuó durante ese trayecto específico (`_marcar_oportunista_en_trayecto`, enganchado a los mismos puntos que ya usa `_reg_dbg_oportunista`).

**Aproximación anotada, no oculta:** `Costo_Real` se aproxima como `Ticks_Reales × disminucion` — no hay una cuenta exacta del gasto de movimiento aislado del resto de la Energy que cambia por otras razones en el mismo tramo (interacciones, extracciones); es la mejor aproximación disponible sin instrumentar el movimiento tick a tick por separado.

**Verificado con una corrida corta (300 ticks, semilla 20260730):** el CSV se genera, con `NA` correctamente en los 3 componentes no-activos de `Vector_Esperado_*`, `Vector_Obtenido_*` completo en las 4, y casos reales de ambos cierres — completado (`Causa_Abandono=NA`) y abandonado (`Causa_Abandono=recurso_agotado`, confirmado en varias filas).

---

### 20260817 (9/9) — cerrada: ponderación jerárquica en evaluación de destino (§2.7)

Pregunta abierta desde el 30 de julio: al sumar los satisfactores esperados de un destino (incidentales incluidos), ¿debería pesar más el que sea más urgente según la jerarquía de Maslow, o queda igual (suma simple, como hoy)? El usuario propuso: "el destino primordial es la necesidad que tengan en ese momento, ¿eso resuelve?"

**Revisado el código antes de responder — sí resuelve, y por más de una razón, no solo una:**

1. **Cuál necesidad se activa ya es estrictamente jerárquico** (`_identificar_necesidad_activa`, orden Energy→Security→Social→Esteem) — esto nunca estuvo en duda, ya funcionaba así.
2. **Los destinos candidatos ya están acotados a esa única necesidad activa** (`_generar_destinos_candidatos(n)`) — un agente con Energy crítica nunca evalúa destinos de Esteem, no hay mezcla de candidatos entre necesidades distintas.
3. **La suma "incidental" en la evaluación detallada (`_evaluar_trayecto_completo`) es más angosta de lo que la pregunta original sugería**: confirmado leyendo el código, esa función SOLO suma recursos renovables (Energy) y no renovables (Security) encontrados en las celdas del trayecto — Social y Esteem están explícitamente excluidos ("no se quiso inventar una fórmula sin confirmar", comentario ya existente en el código desde FIX-Z (b)). Es decir: el escenario que motivaba la pregunta (un agente hambriento distraído por una oportunidad grande de Esteem en el camino) **no puede ocurrir estructuralmente** — Esteem/Social nunca entran a esa suma.
4. El costo del trayecto, en cambio, **ya está ponderado de forma desigual** entre los 4 satisfactores (Energy 100%, Security 8%, Social 6%, Esteem 4%) — una forma de peso jerárquico que ya existe del lado del costo, aunque no del lado del beneficio incidental.

**Único residual, menor, anotado para que no se pierda:** un agente persiguiendo Security sí puede recoger Energy incidental en el camino (o viceversa) sin ponderación entre esos dos — pero ambas son necesidades "bajas" de la jerarquía, y el efecto es marginal (parches de ambos tipos rara vez coinciden en la misma ruta). No se considera necesario resolverlo aparte.

**Cerrado como resuelto**, sin cambios de código — el criterio del usuario, combinado con cómo ya está construido el resto del motor de búsqueda, cubre el caso que la pregunta original quería prevenir.

---

## 5. Pendiente

1. **Respaldar en Drive las versiones locales más recientes:** el simulador `20260721` (el "20260717" de Drive no incluye FIX-N..U) y el analytics con FIX-F/G/H (Drive termina en el 20260715 (3), previo a esos fixes).
2. ~~Decidir si estos changelogs se fusionan~~ — **resuelto 20260818: quedan aparte**, como hasta ahora. Motivo: el changelog ya tiene miles de líneas, fusionarlo al encabezado del `.py` lo haría casi ilegible y ensuciaría los diffs de git del código.
3. **20260731 — Revisar fraseo de Gompertz en `main.tex`.** Confirmado por inspección de código: Gompertz **no existe en el simulador** (ningún sistema de mortalidad — cuantiles, distribución normal, ni Kaplan-Meier — lo implementa); solo aparece en `20260721_maslow_analytics_integrado.py::run_gompertz_fit`, un ajuste post-hoc de curva de **crecimiento poblacional** $P(t)=K_0 e^{-de^{-Ct}}$ sobre `Poblacion_Total` vs. `Tick` (no es la ley de mortalidad de Gompertz $\mu(a)=K_0e^{da}$ por edad — son dos ecuaciones distintas que comparten nombre). `main.tex` debe decir que la mortalidad **emergente se contrasta** contra el modelo de Gompertz, nunca que el modelo la "usa" o "implementa". Revisar en particular §"Ajuste al Modelo de Gompertz" (línea ~1205), que hoy interpreta los parámetros $K_0$/$d$ del ajuste poblacional como si fueran de una función de hazard por edad — verificar si esa lectura es válida o si mezcla las dos formulaciones.
4. **Población Mínima Viable, lado analytics** (20260816): el simulador ya expone `poblacion_min_historico` en `resultado.json` (ver sección arriba) — falta que `20260721_maslow_analytics_integrado.py` lo lea, lo filtre por `poblacion_final > 0`, y lo compare contra los rangos documentados (Shaffer 1981, Nature 2020) para la tesis.
5. ~~Propuesta de comparación por cohorte de edad con bandas~~ — **resuelto el 20260817**: se convirtió en la investigación completa de 8 configuraciones (0, A-G) y la decisión de línea base (`bandas_comoda`), ver secciones "20260817" más arriba.
6. **OFAT planeado con `bandas_comoda`** — nunca se corrió; la sesión se fue entera hacia la investigación de coetaneidad. Sigue pendiente, ahora con más sentido que antes porque el modelo cambió de línea base a medio camino.
7. ~~Unificación de factores de vínculo~~ y ~~trayectos_ACUMULADO~~ (Tanda 2, §2.8/§2.10) — **resueltos el 20260817**, ver secciones más arriba. ~~Ponderación jerárquica en evaluación de destino~~ (§2.7) — **cerrada el 20260817**, ver sección siguiente.
