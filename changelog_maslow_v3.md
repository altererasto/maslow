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
| 20260815-16 | Vara cómoda | Se adopta la comparación más favorable de tres varas: primera sin extinción a 30 años (por viabilidad, no por teoría) |
| 20261206 | Vara cómoda congelada | Decisión del usuario; archivo en `docs/rama_vara_comoda_archivo.md`, etiqueta `rama-vara-comoda-2026-12-06` |
| 20261206 | Nace la rama sin motor de muerte | Solo muerte por hambre (Sugarscape); `EDAD_MAXIMA_UNIFORME` disponible pero no se usará (decisión 7 dic) |
| 20261207 | Vara suma descartada | Rondas 18-19: peor que la vara promedio; se conserva la vara promedio |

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

### 20261002-04 — compraventa de seguridad entre agentes: error de programación corregido y mercado con vendedor-guardaespaldas (`20261002_MaslowSimulacion_optimizado.py`)

**Versión nueva de archivo:** `programas/20261002_MaslowSimulacion_optimizado.py` (parte de `20260729`, con el que se hicieron las 180 corridas del OFAT del 19 ago). Control de cambios también en el encabezado del `.py`.

**Hallazgo (2 oct 2026).** En 118 de las 180 corridas la seguridad promedio final superó un millón (máximo 5.8e11). **Comprobado con corridas de control** (misma escenario/edad/semilla, `TRANSMUTATION_SWITCH=False`): la seguridad promedio bajó de 5e8–2.6e10 a ~22 y la supervivencia casi no cambió (E1 s20260730: 2.59e10→21.7, Gini 0.98→0.37, población 58→59). Los parches no son la causa.

**Causa (leída en el código de `interact()` y `_ajustar_precio_venta`):** (1) seguridad = energía × precio, cuando el precio es energía por unidad de seguridad (debía dividirse); (2) el vendedor perdía `max(0, S − comprada)` mientras el comprador recibía la cantidad completa (seguridad creada de la nada); (3) el precio subía ×(1+≤0.5) por cada venta ganada, con tope de 1e12; (4) el piso del precio estaba invertido (seguridad ÷ energía).

**Segundo hallazgo (4 oct 2026, leído en el código):** la cantidad de energía de la compra se calculaba con el tope de la *donación de energía*: `min(factor×energiaminima, superávit del comprador, déficit de energía del VENDEDOR)`. Un vendedor sin déficit de energía nunca cobraba; el trato quedaba en ~0. Con la regla corregida pero sin este arreglo, una corrida completa (E1, edad 12, s20260730, 3650 ticks) tuvo **cero** compras entre agentes y resultó idéntica a la de transmutación apagada.

**Diseño acordado con el usuario (2–4 oct 2026):**
1. Términos: **comprador** (busca seguridad, paga con energía = la moneda) y **vendedor** (entrega seguridad, cobra energía). Precio *p* = energía por unidad de seguridad. Transacción de *q* unidades: *E = p·q*.
2. **Transmutación del vendedor ("guardaespaldas")**: de la energía *E* que cobra, la fracción *f* = `TRANSMUTACION_FRACCION_VENDEDOR` = **0.5** se transmuta en seguridad propia (1:1) y el resto queda como energía. Razón del 0.5 (inferencia del usuario): una persona promedio dedica ~la mitad de su día al trabajo (jornada + traslado); el vendedor dedica esa mitad a proporcionar seguridad en vez de recolectar energía. Declarado como parámetro; **sin barrido de sensibilidad** (decisión del usuario). Efecto neto del vendedor: *q(f·p − 1)* de seguridad; seguridad creada = energía que desaparece = *f·E*.
3. **Sin comisión** entre agentes (el ×0.1 se declaró error el 8 ago, sin origen en el NetLogo). Precedente de comisión solo en `disminucion` (0.05): costo de movimiento y comisión fija por extracción de no renovables desde nivel 1.
4. **Seguridad vendible** (una sola medida de excedente): con KillSwitch activo, toda; con KillSwitch apagado, la que excede el `umbral_seguridad_personal` (`_security_vendible()`; sustituye tres criterios: el 2×energiaminima fijo, el límite vendible y el umbral del piso del precio).
5. Cuando cambia la era, **todos** los agentes ponen su seguridad a la venta al precio promedio de los parches ponderado por lo que les queda. El precio de cada vendedor se ajusta cuando los compradores lo evalúan (sube si es elegido, baja si no; máx. 50% por evaluación; piso = excedente de energía ÷ excedente de seguridad). El comprador usa el precio para elegir.
6. El comprador evalúa los **parches no renovables con el costo de la era actual de cada parche** (`_unidades_security_parche`): nivel 0 gratis (se prefiere); nivel *k* ≥ 1: 10^k de energía por unidad + comisión `disminucion`. La **extracción puede ser parcial**. Presupuesto de compra (a parche o a vendedor): el excedente de energía sobre el umbral personal (`_presupuesto_energia_compra()`), **sin tope fijo** (el usuario, 4 oct: "el agente puede usar tanta de su energía como seguridad requiera y haya disponible en el mercado"). La cantidad comprada se topa por lo que el agente **requiere** (`_security_requerida()`: lo que le falta para su umbral personal de seguridad) y por la seguridad vendible del vendedor; en parches de nivel >= 1 también por la necesidad (nivel 0 sigue gratis y sin tope de necesidad).
   - *Prueba del 4 oct sin el tope de `energiaminima` (4 corridas, `resultados_simulacion/02_pruebas_2_al_9_oct_mercado_seguridad/20261004_prueba_sin_tope_energia/`):* **no hay extinción**; muertes por falta de energía 29–40 (contra 71 y extinción cuando se pagaba con TODA la energía). Lo que evitó la extinción fue limitar el gasto al *excedente* sobre el umbral personal, no el tope fijo. Hay muchas más compraventas (865–12,437) pero diminutas (q de 0.05 a 0.21 por venta, porque cada comprador compra solo lo que le falta). Seguridad creada = 0.5×E en las cuatro. Seguridad promedio final 23–25, Gini 0.08–0.24. Población final: E1 78 (s20260730; antes 38, rango original 28–64) y 37 (s999); E9 194 y 161 (rango original 169–209). Precio mínimo ~1e-6 y precio realizado 1.5–1.9 (sin piso, igual que antes).
   - *Prueba que motivó el tope por excedente:* con la extracción parcial pagada con TODA la energía del agente, las muertes por falta de energía pasaron de 27 a 71 en la misma semilla (E1 s20260730) y la población se extinguió en el tick 3314.
7. **Compuerta sin cambios** (`_promedio_nivel_no_renovable >= 1.0`, nivel *promedio*). Registro: el 7–10 ago se reemplazó la condición original (no renovables agotados por completo) por la de "en promedio, una vuelta completa de agotamiento-relleno"; en ningún lado consta que se eligiera por facilidad de cómputo. El usuario decidió dejarla como está (4 oct).
8. **Rellenado de no renovables con costo exponencial**: ya existía (20260810): al agotarse, el parche se rellena y sube de nivel; costo 10^nivel desde el nivel 1.

**Nuevo registro** `mercado_seguridad_S*.csv` (cada 10 ticks): distribución de niveles de los parches (min/prom/max, parches en nivel 0/1/2/≥3), compuerta, vendedores activos, estadísticas del precio (min/prom/max/desv) y acumulados (ventas, q, E, seguridad creada). `cambios_energia` registra la energía transmutada (destino `transmutacion_a_seguridad`). `resultado.json` suma `mercado_*_total` y `nivel_parches_promedio_final`. Se agregó 'mercado_seguridad' al merge de ACUMULADO.

**Prueba (4 oct 2026, 5 corridas de 3650 ticks, edad 12: E1 s20260730, E1 s999, E2 s20260730, E9 s20260730, E9 s999; `resultados_simulacion/02_pruebas_2_al_9_oct_mercado_seguridad/20261004_prueba_mercado_guardaespaldas/`). Comprobado en las corridas:**
- El mercado opera: 53, 74, 59, 232 y 170 ventas; la compuerta se abre entre el tick 1300 y el 2260.
- La seguridad creada es exactamente 0.5×E en las cinco y coincide con el libro `cambios_energia` (transmutacion_a_seguridad).
- Sin explosión: seguridad promedio final 24.1–29.4 (antes 5e8–4.5e9 en las mismas semillas) y Gini 0.05–0.09 (antes 0.98).
- El precio se dispersa mucho: mínimos de 0.0002–0.5 y máximos de 244 a 314,613, contra 10–100 en los parches; el precio realizado promedio (E/q) es ~1.0–2.1 de energía por unidad. Con precio menor que 2 el vendedor pierde seguridad neta al vender (0.5·p − 1 < 0).
- Población final: E1 38, 43 y E2 34 (dentro del rango 28–64 de las 10 semillas originales de E1). E9: 167 y 148, por debajo de (o en el borde de) el rango original 169–209; nacimientos 107 y 89 contra 105–154. Con dos corridas no se concluye que haya un efecto; causa no identificada. Hay que mirarlo en las 180.
- Primera versión de la prueba (extracción parcial pagada con toda la energía): extinción en el tick 3314 (muertes por falta de energía 71 contra 27); se corrigió con el presupuesto por excedente.

**Cambios del 4 oct (noche), a petición del usuario:** (a) sin el tope de `energiaminima` (ver punto 6); (b) compraventas en unidades **enteras** (`_q_entera_compra`); (c) el precio de venta **nunca baja del precio inicial de la era vigente** (`_precio_inicio_era`). Prueba con (b) y (c) (4 corridas, `resultados_simulacion/02_pruebas_2_al_9_oct_mercado_seguridad/20261004_prueba_enteros_piso/`): 144–403 ventas de 1 unidad, precio realizado 12.5–13.9 (piso 10), seguridad promedio final 35–42, Gini 0.20–0.23, población E1 42 y 39, E9 173 y 149. **Hallazgo:** con la regla A (transmuta la mitad de la energía pagada, 1:1) y precio >= 10, cada unidad entregada crea ~6 de seguridad (el parche cuesta 10 de energía por unidad; aquí se produce a 1); la regla de la transmutación depende de la tasa de conversión y queda pendiente de decisión (opciones A–D en el HANDOFF del 4 oct).

**Cambios del 6 oct (noche), decididos con el usuario (detalle en el encabezado del `.py`):** (a) el vendedor PRODUCE lo que entrega gastando el costo del sistema por unidad (costo promedio de los parches, ponderado por lo que les queda a los parches); se queda con el resto de lo cobrado; su seguridad no baja; se ELIMINA el parámetro `TRANSMUTACION_FRACCION_VENDEDOR` (el 0.5 se omite); (b) el piso del precio es el costo del sistema vigente (se mueve con él); se quitan el piso por excedente del agente y el del primer cambio de era; (c) el precio se ajusta de nuevo para todos los candidatos-agente (se revierte "solo los 3 finalistas"), solo cuando quien evalúa tiene 12 años o más; (d) CORRECCIÓN de `_destino_sigue_valido`: un destino-agente era tratado como parche y se invalidaba al siguiente tick; (e) menores: regalo de ENERGÍA al llegar a un familiar y Social/Estima ya no se pierden por el filtro de `interact()` (comprobado: 5,292 viajes de estima de menores con padre vivo, 3 con ganancia, en una corrida original; 462 viajes de huérfanos, 290 con ganancia); (f) parámetro de prueba `ESCALA_CONSUMO_PIRAMIDE`.
**Prueba de cuatro corridas de 10 años con todo lo anterior (`resultados_simulacion/02_pruebas_2_al_9_oct_mercado_seguridad/20261006_prueba_noche/`):** sin extinción; población final 43, 33, 162 y 152; ventas 16, 0, 14 y 0; precio pagado 11.0 y 13.3; el precio pedido SIGUE al costo de los parches (E9 s20260730: mínimo 66.4, medio 73.6, parches 74.5); regalos de energía a menores 124–2,725 por corrida (cantidad 22–282). El mercado casi no opera en la era 1.
**Prueba de la proporción de la pirámide (`resultados_simulacion/02_pruebas_2_al_9_oct_mercado_seguridad/20261006_prueba_piramide_x10/`, seguridad/social/estima consumen 10 veces más: 0.04/0.03/0.02 por día, con la energía en 0.05):** sin extinción; población final 138, 74, 184 y 163 (contra 43, 33, 162 y 152); el nivel promedio de los parches llega a ~2.1 en 10 años (contra ~1.0-1.7); seguridad promedio final 0.5-1.7 (contra 17-25); Gini 0.23-0.35; ventas 15-44. Deducido, no probado: el consumo mayor agota los parches más rápido, las eras avanzan y los "paquetes" renovables (k! de rendimiento por k de costo) dan más energía, lo que explica la mayor población.
**Decisiones posteriores del 6 oct (noche):** (g) proporción de la pirámide: `ESCALA_CONSUMO_PIRAMIDE` = 10 por defecto (consumo y costo de movimiento de seguridad/social/estima ×10: 0.04/0.03/0.02 por día con la energía en 0.05; recursos de parches y dotes NO escalados); (h) la meta del ahorro dirigido cubre TODAS las unidades que el agente requiere; (i) el COSTO DEL SISTEMA es el costo por unidad del parche con recurso de costo MÁS BAJO en ese momento (`_costo_sistema`), no el promedio ponderado (que queda solo como registro `Precio_parches`; nueva columna `Costo_sistema` en `mercado_seguridad`).
**Efecto de (i), comprobado con 4 corridas pareadas de 10 años (misma semilla, con (g) y (h) en ambas):** con el costo promedio ponderado las ventas fueron 4, 5, 14 y 6 (`02_pruebas_2_al_9_oct_mercado_seguridad/20261006_prueba_noche2`); con el costo del parche más barato, 122, 68, 62 y 110 (`02_pruebas_2_al_9_oct_mercado_seguridad/20261006_prueba_noche3`). Población final 155, 117, 222 y 205; seguridad promedio final 0.5-1.2; Gini 0.28-0.44; sin extinción; el nivel promedio de los parches llega a ~2.1 (era 2); precio pagado 8.8-10.0.
**Corridas largas (20,000 días, 4 corridas: E1 s20260730 y s999, E9 s20260730 y s999, edad 12; `resultados_simulacion/02_pruebas_2_al_9_oct_mercado_seguridad/20261006_corrida_larga_20000/`, con copia del código usado):** lanzadas la noche del 6 oct para ver el mercado en las eras 2 y 3.

**Decisiones del 7 oct (noche), autorizadas por el usuario (detalle en el encabezado del `.py`):**
- **(j) Bono de estima por cruce de umbral: de 1 día a 30 días ("un buen mes").** `ESTIMA_DIAS_POR_CRUCE_UMBRAL` pasa de 1.0 (0.02 por cruce) a **30.0 (0.6 por cruce)**. Base: se midió con dos corridas de 10 años (E1 y E9, semilla 20260730, ~280 agentes cada una, `resultados_simulacion/02_pruebas_2_al_9_oct_mercado_seguridad/20261007_diag_red/`) cuánto cruza un agente un umbral: 1,341 y 1,611 cruces; un cruce cada ~400 días por agente (menores cada 570-700, adultos cada 91-108); mediana de 0.16-0.21 cruces por año por agente y 42-47% de los agentes sin ningún cruce; entre dos cruces seguidos del MISMO agente, mediana de 18-29 días (media 63-84). Cruces de Social: 0 y 3 (la regla actúa casi solo con energía y seguridad). Hay agentes con 56-60 cruces en su vida (vaivén alrededor del umbral); decisión del usuario (8 oct): NO se agrega salvaguarda, que unos agentes tengan más logros que otros debe emerger de la simulación.
- **(k) Regla "solo donan a menores los de 12 años o más": DESCARTADA definitivamente.** El filtro de donantes sigue sin límite de edad (87-92% de las donaciones a menores las dan otros menores).
- **(l) Registros de SOLO ESCRITURA para vigilar la estructura social en las simulaciones definitivas** (no usan números aleatorios ni alteran el estado): `regalos_menores_S*.csv` (una fila por donación recibida por un menor: donante, receptor, tipo E/S y camino, cantidad, factor de vínculo, si eran amigos, edades, si el receptor es huérfano; se escribe desde `_bonificar_donador_por_menor`), `cruces_umbral_S*.csv` (una fila por cruce con bono: agente, edad, necesidad, bono) y `censo_final_S*.csv` (al terminar, una fila por agente vivo con su edad; con `muertes_S*.csv` permite reconstruir los días vividos de todos). Entran en `merge_sim_files`. Las amistades ya se reconstruyen de `relaciones_S*.csv`. **Verificado (`resultados_simulacion/02_pruebas_2_al_9_oct_mercado_seguridad/20261007_verif_registros/`):** la misma semilla (E1 y E9, 20260730) con bono x1 en el código nuevo da archivos IDÉNTICOS byte a byte a los de la corrida previa sin registros (16 de 16 archivos de datos en cada escenario; solo cambia el texto descriptivo del parámetro en `parametros_simulacion`). Los registros cuadran con las mediciones previas: 1,341 cruces, 1,220 regalos de energía y 1,980 de seguridad por el camino de búsqueda, censo = población final.
- **Hallazgo al medir con el registro completo:** el diagnóstico anterior de la red de ayuda (7 oct, copias instrumentadas) solo contaba las donaciones del camino de búsqueda (`_recibir_regalo_*`). El registro completo suma las del camino de interacción (`E_interact`, `S_interact`): E1 s20260730 con bono x1 tiene 4,921 donaciones (E_busca 1,220; E_interact 1,437; S_busca 1,980; S_interact 284); donantes menores 87% (E9: 92%), receptores huérfanos 64% (E9: 80%). Las cifras de red de la sección 7 oct (noche) del handoff y de la tesis deben tomarse del registro completo, no del diagnóstico parcial.
- **Corrida con el valor nuevo (E1, s20260730, 3650 días, bono x30):** población final 155 (con x1: 171); 1,293 cruces (cada uno 0.6, unos 776 puntos de estima en total); **18,778 donaciones a menores (con x1: 4,921)**; receptores huérfanos 93%. Es UNA corrida: la diferencia puede ser efecto del bono o divergencia de la secuencia aleatoria; no se atribuye.
- **(m) 8 oct: PRIMERA VERSIÓN DEL BONO ADAPTATIVO, con ventana de 365 días (DESCARTADA el mismo día; véase (p)).** `ESTIMA_BONO_ADAPTATIVO` = True; `ESTIMA_DIAS_POR_CRUCE_UMBRAL` pasa a ser el valor INICIAL (400); ventana de 365 días (`ESTIMA_VENTANA_DIAS`), recálculo cada 30 días (`ESTIMA_RECALCULO_CADA_DIAS`), mínimo de 30 cruces en la ventana (`ESTIMA_MIN_CRUCES_VENTANA`, si no se alcanza se conserva el valor vigente); registro `estima_bono_S*.csv`. Se descartó la mediana de intervalos entre cruces seguidos de un mismo agente porque solo observa a quienes cruzan 2 o más veces. **Prueba (`resultados_simulacion/02_pruebas_2_al_9_oct_mercado_seguridad/20261008_prueba_bono_adaptativo/`, E1 y E9, semilla 20260730, 3650 días; UNA corrida cada una): la frecuencia de cruces NO es estacionaria.** Cruces por año en E1: 533, 612, 95, 59, 22, 17, 16, 14, 20, 15 (E9: 532, 612, 153, 84, 10, 17, 17, 18, 27, 22): más de la mitad ocurren en los dos primeros años (transitorio de la población fundadora); después, ~15 por año. El "1 cruce cada ~400 agente-días" medido el 7 oct era un promedio de 10 años dominado por ese transitorio. Consecuencia: el bono por cruce pasa de ~1.5 (años 0-1) a 9-16 (años 2-3) y a 30 (E1) y 39-54 (E9) después, y total de bono repartido en 10 años = 6,277 (E1) y 7,938 (E9) puntos, contra 776 con el 30 fijo. Defecto de diseño: con el mínimo de 30 cruces, desde el año 4 la ventana casi nunca lo alcanza y el valor queda CONGELADO (E1: 29.94 hasta el final; E9: 38.68). Estima promedio final: E1 37.5 (con x30 fijo 35.3; con x1 23.1); E9 30.5 (con x1 19.8). Población final E1 125 (x30: 155; x1: 171); una sola semilla, no atribuible. Esta versión no era lo que pidió el usuario (la ventana, el recálculo cada 30 días y el mínimo los agregué yo); se sustituyó por (p).
- **(p) 8 oct: BONO DE ESTIMA ADAPTATIVO POR GRUPO (decidido con el usuario).** En el instante de cada cruce de umbral: d = agente-días acumulados del grupo del agente / cruces acumulados del grupo (incluido el actual); bono = d × 0.02. Dos grupos: menores de 12 años y adultos (según la edad en el cruce); mientras el grupo no tiene cruce previo se usa la cuenta conjunta. Sin ventana ni mínimo. `ESTIMA_BONO_ADAPTATIVO` (True) y `ESTIMA_DIAS_POR_CRUCE_UMBRAL` (30, valor fijo si se apaga lo adaptativo). Los agente-días se cuentan al inicio de cada tick (`_estima_contar_agente_dias`). `cruces_umbral_S*.csv` trae ahora Base y Dias_por_cruce; se eliminó `estima_bono_S*.csv`; el resumen trae `estima_dias_por_cruce_final_*`, `estima_agente_dias_*` y `estima_cruces_*` por grupo. Motivo de los grupos: ritmos medidos muy distintos (menores 1 cruce cada 570-705 agente-días, adultos cada 91-108; la cuenta conjunta está dominada por los menores, 88% de los agente-días). Simulación previa sobre las corridas existentes (fotos cada 10 días): ningún bono llegaba a 50. **Prueba (`02_pruebas_2_al_9_oct_mercado_seguridad/20261008_prueba_bono_grupo/`, E1 y E9, semilla 20260730, 3650 días, UNA corrida cada una):** E1: 1,252 cruces, bono total 3,115, bono máximo 10.1, bono medio 3.1 en menores y 1.7 en adultos, estima promedio final 29.3, población final 123; E9: 1,234 cruces, bono total 3,189, máximo 21.1, medio 3.8 en menores y 1.4 en adultos, estima final 22.7, población final 266. El bono medio por año sube de ~2 (años 0-1) a ~9 (E1) y ~20 (E9) en el año 9, porque los cruces se vuelven raros (d final: menores 503 y 1,051 días, adultos 106 y 95). La población final de E1 (123) es parecida a la de la versión con ventana (125) y menor que con x30 fijo (155) y con x1 (171): una semilla, no atribuible; se revisará en las réplicas del diseño definitivo.
- **(q) 8 oct: EXTRACCIÓN COOPERATIVA (decidida con el usuario).** Lo que cada agente extrae de un parche (renovable o no renovable) se multiplica por el número de agentes que extraen de ESE parche el MISMO día, sin aumentar el costo. Se liquida al final del día (`_liquidar_extraccion_cooperativa`): cada agente extrae su base como antes y, en cada parche con n >= 2 extractores, recibe (n-1) veces su base adicional, limitado a lo que queda en el parche (si no alcanza, en proporción; en no renovables, unidades enteras); el parche pierde lo que ganan los agentes (se conserva); un no renovable que llega a 0 se rellena y sube de nivel. Se descartó contar los extractores en el momento de extraer porque dependería del orden en que actúan los agentes (el primero recibiría menos). `EXTRACCION_COOPERATIVA` (True) la apaga; registro `extraccion_cooperativa_S*.csv`; campos `coop_*` en el resumen. Sin números aleatorios. **Pruebas (`02_pruebas_2_al_9_oct_mercado_seguridad/20261008_prueba_cooperativa/`, semilla 20260730, 3650 días, UNA corrida cada una):** (1) control: E1 con la cooperación apagada es IDÉNTICA byte a byte a la corrida previa del bono por grupo (solo cambia el archivo de parámetros); (2) E1 con cooperación: 6,603 parche-días con n >= 2 (6,572 en renovables y 31 en no renovables), n medio 2.4 y máximo 7, adicional aplicado de 250,358 de energía contra 156,540 de base, 37 parche-días (1%) en que el parche no alcanzó; población final 171 (sin cooperación 123), estima promedio 38.7 (29.3), muertes de menores 78 (103); (3) E9: 9,612 parche-días (9,566 renovables, 46 no renovables), máximo 9 extractores, 69 (1%) sin alcanzar; población final 236 (sin cooperación 266 en la prueba anterior). Una semilla por escenario: no se atribuye el cambio de población.
- **(s) 8 oct: UNIDADES ENTERAS EN RENOVABLES (decidido con el usuario).** Toda extracción de un parche (renovable o no renovable, base o adicional de la cooperación) es en unidades enteras: `_extraer_renovable` trunca a entero lo que extrae (nivel 0 y paquetes) y el adicional cooperativo se trunca en renovables también. Las extracciones base ya salían enteras (los stocks son enteros); lo que cambió son los repartos adicionales de la cooperación cuando el parche no alcanzaba (antes fraccionarios). **Mi suposición de que el cambio no alteraría los resultados fue incorrecta:** la misma semilla ya NO da lo mismo (E1: población final 171 -> 140; E9: 236 -> 276). La primera diferencia entre las corridas aparece exactamente en uno de esos repartos (E1, parche (19,5), día 580: 50 unidades repartidas antes, 48 ahora) y de ahí en adelante divergen. Es un ejemplo limpio de la sensibilidad de la semilla: un cambio que toca menos del 1% de los eventos cambia la población final en 18%. Cifras finales de la cooperación (`02_pruebas_2_al_9_oct_mercado_seguridad/20261008_prueba_enteros/`, semilla 20260730, una corrida por escenario): E1: 5,755 parche-días con n >= 2 (5,719 renovables, 36 no renovables), n medio 2.3, máximo 7, adicional 193,684 contra base 131,742 en renovables, 39 (0.7%) sin alcanzar, población final 140, estima 29.8, muertes de menores 73; E9: 10,064 parche-días (10,022 y 42), máximo 8, adicional 465,491 contra base 254,399, 55 (0.5%) sin alcanzar, población final 276, estima 16.7. Las cifras de (q) corresponden a la versión previa (extras fraccionarios).
- **(v) 9 oct: BLOQUE "QUITAR EL BONO AL DONADOR" (+60 simulaciones) RETIRADO DEL DISEÑO (decisión del usuario).** Motivo: el donador no decide donar, así que el experimento no prueba un incentivo (ver (u)). El interruptor `BONO_DONADOR_MENORES` queda en el código, disponible. Diseño definitivo: 945 principales + 42 de reproducibilidad + 20 corridas largas = **1,007** simulaciones (antes 1,067). Tiempo estimado de las ~987 corridas de 10 años: ~24 h con 3 en paralelo (estimación).
- **(aj) 15 oct: PENALIZACIÓN POR HACINAMIENTO QUE POR FIN ACTÚA, UMBRAL RELATIVO, LOTE INTERRUMPIDO Y LOTE NUEVO DE 1,547 (petición del usuario; archivo nuevo `programas/20261015_MaslowSimulacion_optimizado.py`, parte de 20261002).** (1) HALLAZGO [comprobado leyendo todos los usos en el código y las versiones de dic 2025 a mar 2026]: la penalización por hacinamiento sobre Seguridad y Social, que la tesis y el changelog declaran, se escribía siempre en el diccionario `necesidades`, que solo leen los reportes; nunca llegó a `satisfactores`. Los parámetros `DENSITY_PENALTY_SECURITY_MAX/_SOCIAL_MAX` estaban inertes; la velocidad sí actuaba [medido en 20 corridas E1: 74 % de los viajes arrancaba sobre el umbral de 0.25; factor típico ≈ 0.6]. (2) CORRECCIÓN: `DENSIDAD_PENALIZA_SATISFACTORES` (True): resta cada día de Security y Social exceso × `DENSIDAD_PENALIZACION_MULT` (2.0) × consumo diario del satisfactor. Cantidad AJUSTADA: en el diseño original (dic 2025) los máximos eran 30 y 20 sobre un crecimiento diario de la carencia de 15 y 10, es decir el doble; se conservó esa proporción (no se eligió para evitar una extinción). (3) UMBRAL: el 0.25 fijo NO se deduce del Sphere Handbook (3.5 m² cubiertos por persona; 45 m² por persona en campamentos según fuentes secundarias; con celdas de 4 m² serían 0.9 y 0.09 agentes/celda). Ahora `DENSIDAD_UMBRAL_DINAMICO` (True): umbral = media + 1 desviación estándar de la densidad local de las 900 celdas, recalculado cada día; rige para la penalización y el frenado. Registro nuevo `densidad_umbral_S*.csv` (30 archivos por corrida). (4) VERIFICACIÓN [comprobado]: con ambos interruptores apagados la versión nueva reproduce archivo por archivo (7 de 7) la anterior (E1, s20260730, 800 días); la densidad por celda coincide con la que mide cada agente (diferencia máxima 0.0). (5) PILOTOS (E1, edad 12, 4 semillas, 3,650 días; promedios): sin efecto: pob 125.8, seguridad 20.4, energía 73; penaliza con umbral fijo 0.25: 132.5, 19.0, 195; penaliza con umbral relativo: 139.0, 20.4, 132 (umbral medio 0.38; ~36 % de los agentes por encima). Con n = 4 las diferencias de población no son concluyentes; la energía media sube en las 4 semillas (hipótesis NO comprobada: más días con la seguridad como necesidad activa y ahorro dirigido). Piloto de 11 escenarios (44 corridas, 0 errores, E1 idéntico al otro piloto en los 4 archivos comparados): sin extinciones; con penalización la población cae mucho donde el hacinamiento es alto (E3 64.8→37.5, E10 87.8→58.8; 78 % y 50 % de agentes sobre el umbral) y sube un poco en los demás. Alertas del analizador: 15 de 44 corridas con colapso de seguridad (antes 11 de 40), en los mismos escenarios E2, E3, E5 y E10 (E10 pasa de 1 a 4); sin ningún tipo nuevo de fallo. (6) LOTE INTERRUMPIDO ~22:10: 859 corridas completas (E1 a E6 con 45 réplicas en cada edad, E7 edad 12 y 4 de E7 edad 33.5) más 16 a medias, movidas a `resultados_simulacion/05_OFAT_1412_sin_penalizacion_hacinamiento_INTERRUMPIDO/` (con LEEME); sirven como referencia SIN penalización, no se mezclan con el nuevo. (7) LOTE NUEVO: `programas/utilidades_ofat/OFAT_lanzador_1547.py`, carpeta `06_OFAT_definitivo_con_penalizacion_hacinamiento/`, lanzado a las 22:16 con `--trabajadores 16 --largas 7`: los mismos bloques más el bloque F (escenario E11 = sin penalización sobre Seguridad y Social, 45 réplicas × 3 edades = 135) = 1,547; semillas de E1 a E10 iguales a las del lote interrumpido. Tesis (Sección de espacio físico, pasos del día, tabla del diseño, E11, tiempos) y glosario actualizados. SUPUESTOS MÍOS a confirmar: (a) E11 como forma de añadir la penalización al OFAT; (b) la densidad 'del parche actual' = la vecindad de radio 3 que ya se medía; (c) el mismo umbral relativo rige el frenado de velocidad; (d) la fórmula del exceso relativo (relativa al umbral) no se tocó. PENDIENTE: la tesis dice 45 m² por persona citando solo fuentes secundarias: verificar la página en el Sphere Handbook; el Capítulo 5 (H3) se reescribe con el lote nuevo.
- **(ai) 15 oct: `resultados_simulacion/` REORGANIZADA EN CONJUNTOS Y DOS NARRATIVAS NUEVAS (petición del usuario).** Carpetas movidas (237 elementos) a `01_OFAT_agosto_codigo_congelado/` (180 simulaciones en `simulaciones/`, más consolidados, análisis y el CSV total), `02_pruebas_2_al_9_oct_mercado_seguridad/`, `03_diseno_tecnologia_10_al_14_oct/` y `04_piloto_15_oct/`; `20261015_OFAT_1412/` NO se movió porque el lote está corriendo (al terminar pasará a `05_OFAT_definitivo_1412`; hay que actualizar entonces `OFAT_lanzador_1412.py`, `OFAT_posproceso.py`, `limpia_y_relanza.py` y `vigila_ofat.sh`). Mapa antiguo→nuevo en `resultados_simulacion/MAPA_rutas_antiguas_a_nuevas.csv`; índice reescrito en `LEEME_indice.md`; rutas actualizadas en este changelog, el handoff, la Guía de análisis y la memoria; `OFAT_consolidar_por_escenario.py` apunta ahora a `01_.../simulaciones`. Documentos nuevos: `docs/Narrativa_Dia_de_un_Agente_20261015.md` (el paso diario, leído del código, con cuatro hallazgos por revisar: altruismo que ignora la meta de ahorro, densidad (sus penalizaciones de seguridad y social no actúan; el frenado de velocidad sí, en ~74 % de los viajes de 20 corridas E1), contribución de la cooperación al vaciado y envejecimiento motriz casi nulo con f = 0.0001; todos DEDUCIDOS, ninguno medido) y `docs/Narrativa_Cambios_del_Simulador_20261015.md` (historia por etapas, nov 2025–oct 2026).
- **(ah) 15 oct: LANZADOR DEL OFAT, PILOTO DE LOS DIEZ ESCENARIOS Y LANZAMIENTO DE LAS 1,412 SIMULACIONES.** (1) Revisión del analizador sobre las 8 corridas de línea base: cuatro inconsistencias, todas del ANALIZADOR y no de las simulaciones, corregidas: la mortalidad bruta se sobreestimaba 1.67 veces (`Muertos_30ticks` acumula todo el intervalo de registro de 50 ticks, que coincide con `muertes`, mientras que `Nacimientos_30ticks` es una ventana muestreada de 30 ticks; se trataban igual) y el crecimiento natural salía negativo con población creciente (ahora 58.6 muertes por mil por año, igual al dato real); P13 y P15 concluían con un grupo de comparación vacío ('colapso más rápido, 0 contra 3,650'): ahora 'sin comparación'; P20 informaba 'r = nan' en E7: ahora 'indefinida'. (2) Lanzador `programas/utilidades_ofat/OFAT_lanzador_1412.py` (modos --plan, --piloto, --lanzar, --verificar): 1,412 = 945 (A, E1-E7) + 270 (B, E8-E9) + 135 (C, E10) + 42 (D, reproducibilidad) + 20 (E, 20,000 días), semillas únicas 1,000,000 + 10,000·e + 1,000·a + k, un proceso por simulación, reanudable, dos grupos de trabajadores (largas y cortas). Numeración de la tesis: E7 = muerte solo por energía (en carpetas de prueba del 11 al 15 oct se llamó E9), E8 = f 0, E9 = f 0.001, E10 = extracción por unidad. (3) PILOTO (`resultados_simulacion/04_piloto_15_oct/20261015_piloto_escenarios/`, 10 escenarios x 4 semillas, edad 12, 3,650 días, 14 procesos a la vez): 40 de 40 corridas válidas en 23 minutos; analizador completo sin errores ni avisos nuevos en las 40; diagnóstico ligero con 12 alertas, todas consecuencias de los escenarios (colapso de seguridad en E3, E5 y E10; un caso de renovables agotados). Población final media por escenario: E1 126, E2 102, E3 65, E4 134, E5 33, E6 108, E7 173, E8 128, E9 198, E10 88; seguridad final media: E1 20.4, E2 5.7, E3 1.3, E4 20.4, E5 7.6, E6 20.7, E7 20.5, E8 16.3 (≈ umbral fijo de 16), E9 57.7, E10 8.8. Mercado casi inactivo (≤ 6 ventas) en E3, E5 y E10. (4) Piloto de E10 con el código vigente (pendiente derivado): energía media 26 contra umbral 25 (E1: 73 contra 27), 6 ventas por corrida contra unas 1,010, 2 vendedores contra 75; la tesis se actualizó (88 contra 126). (5) Rendimiento medido: 14 procesos a la vez dan ~8 minutos-proceso por corrida de 3,650 días. Estimación (no medida) del lote completo: ~19 h para las cortas con 10 trabajadores y ~23 h para las 20 largas con 6 a la vez.
- **(ag) 14 oct: LÍNEA BASE VIGENTE (código con la corrección del destino) Y PUERTA DE VERIFICACIÓN PASADA (`resultados_simulacion/03_diseno_tecnologia_10_al_14_oct/20261014_linea_base_vigente/`; salidas del analizador en `03_diseno_tecnologia_10_al_14_oct/20261014_analisis_pruebas/linea_base_vigente/`).** E1 y E9, edad 12, semillas 20260730, 42, 999 y 13, 3,650 días. Población final: E1 134, 128, 119, 122 (media 125.8; antes de la corrección 163, 132, 131, 137: media 140.8); E9 184, 189, 146, 172 (media 172.8; antes 182, 180, 156, 171: media 172.2). La corrección baja E1 un 11% en promedio (−3% a −18% por semilla) y deja E9 igual (−6% a +5%). PUERTA (regla acordada con el usuario: el analizador se corre sobre las pruebas antes de lanzar el OFAT): las 8 corridas pasan 9 de 9 chequeos (29 archivos, 3,650 ticks, sin ticks duplicados, ticks crecientes, muertes registradas = resumen, sin explosión de seguridad, mercado activo, sin colapso, analizador sin avisos) y el diagnóstico ligero no emite alertas; el analizador completo termina sin errores en las 8 (29 gráficas cada una). Con la línea base vigente la seguridad final es ~20.3-20.8, ventas 606-1,371, stock de renovables 0.79-0.87 de K y N ÷ N*ef 0.17-0.25 (lejos del techo a 10 años). Nota: el párrafo de la tesis sobre E10 cita las cifras piloto previas a la corrección (89 contra 141); actualizar al repetir ese piloto. El CSV de alertas del diagnóstico ligero ahora lleva encabezados aunque no haya alertas.
- **(af) 14 oct: ANALIZADOR CORREGIDO Y MODO DE DIAGNÓSTICO LIGERO (`programas/20260721_maslow_analytics_integrado.py`).** Fallos corregidos (comprobados sobre una prueba de 10 años): (1) el archivo `parametros_simulacion_S*.csv` no se leía (descripciones con comas sin comillas): ahora 73 filas; (2) la densidad de la red daba 1.0000 porque usaba solo los eventos del último tick: ahora se arma la red vigente (padre/hermano fijos; amigo agrega; examigo_* quita) y da 0.031; (3) el dibujo de redes pintaba todo el historial de eventos con kamada-kawai (4+ horas y 6.8 GB en 20,000 días): ahora solo vínculos vigentes, muestra de 300 agentes si hay más de 400 y spring con 40 iteraciones; (4) Gompertz no reconocía las columnas de exposición por mayúsculas ('pob_0_1' contra 'Pob_0_1'): ahora ajusta por exposición y d pasa de −0.010 a +0.026; (5) la esperanza de vida ahora se marca como TRUNCADA cuando la corrida dura menos de 60 años; (6) P9 usa el nuevo registro `parches_tipo_S*.csv` del simulador (Parche_X, Parche_Y, Tipo, Capacidad; solo lectura): con recursos dispersos ya no da 'Desconocido' al 100% (top-5: sin recurso 44%, no renovable 29%, renovable 27%). MODO NUEVO `--diagnostico --path <carpeta>` (ligero, 3 segundos sobre cuatro corridas de 20,000 días; acepta una corrida o una carpeta con varias): lee `datos_simulacion`, `muertes`, `factor_tecnologico`, `capacidad_carga`, `mercado_seguridad`, `adopciones_tecnologia` y `diagnostico_cosecha`; produce `diagnostico_resumen_*.csv` (colapso de seguridad, población, N ÷ N*ef, τ, progreso real, ventas, stock de renovables, cosecha ÷ reposición teórica), `diagnostico_alertas_*.csv` (ticks duplicados, precisión numérica, tope de precio, renovables agotados, colapso, mercado inactivo) y cuatro gráficas `DIAG_*`; también se ejecuta al final del modo completo (hallazgos T1-T6). Reproduce lo medido a mano (colapsos 10,750, 11,000, 7,950 y 8,050; cosecha ÷ reposición 0.95-0.98). REGRESIÓN del registro `parches_tipo` con DESTINO_RENOVABLE_EXTRAIBLE = False: población 163 y 26 de 26 archivos idénticos. HALLAZGO: con la corrección del destino ACTIVA (valor por defecto) E1 s20260730 a 3,650 días da población 134 (contra 163 sin ella, −18%): la línea base de 10 años cambia con la corrección; las corridas base_* del 13 oct son anteriores a ella y hay que repetirlas con el código vigente.
- **(ae) 14 oct: CORRECCIÓN DEL DESTINO DE LOS RENOVABLES (`DESTINO_RENOVABLE_EXTRAIBLE`, default True).** Error propio del 10 oct: con el piso de 1 unidad el stock de un renovable nunca llegaba a 0 y `_destino_sigue_valido` (stock > 0) no soltaba un parche sin unidades extraíbles. Ahora el destino vale solo con (stock − piso) >= 1 (stock >= 2 con extracción entera); mismo criterio en `_causa_invalidacion_destino`, `_actualizar_parches_activos` y `Renovables_Count`. `diagnostico_cosecha` separa intentos oportunistas y deliberados. REGRESIÓN con el interruptor apagado: población 163 y 26 de 26 archivos idénticos. EFECTO (E9 s20260730 y s999, 10,000 días, `resultados_simulacion/03_diseno_tecnologia_10_al_14_oct/20261014_diagnostico_destino_corregido/`): colapso en los días 7,700 y 8,250 (antes 7,950 y 8,050); población final 905 y 850 (antes 933 y 879); stock medio 0.14-0.17; extracciones por día 35-41, igual que sin corregir. HALLAZGO: los ~540-720 'intentos fallidos' por día son casi todos OPORTUNISTAS (al pasar por una celda renovable); los fallos deliberados son ~0 con la corrección; y 28-55% de las extracciones exitosas son oportunistas. Conclusión: el error no explicaba el colapso; las conclusiones del agotamiento (ad) se mantienen, salvo la lectura del 96% de 'fallidos'.
- **(ad) 14 oct: EL COLAPSO DE SEGURIDAD SE EXPLICA POR EL AGOTAMIENTO DE LOS PARCHES RENOVABLES (contraste E8 y diagnóstico de cosecha; registros nuevos de solo lectura `diagnostico_cosecha` y umbrales en `capacidad_carga`).** CONTRASTE E8 (f = 0, 20,000 días, semillas 20260730 y 999; `resultados_simulacion/03_diseno_tecnologia_10_al_14_oct/20261014_corrida_larga_contraste_f/`): umbral de energía medio fijo en 20.0; colapso igual (días 11,350 y 11,800, unos 600-800 días después que E1); población final 1,178 y 1,060; ventas 25 y 35 en los últimos 5,000 días; sin recuperación. La hipótesis de la rueda hedónica queda descartada como causa (los umbrales crecientes solo adelantan el colapso). DIAGNÓSTICO (`resultados_simulacion/03_diseno_tecnologia_10_al_14_oct/20261014_diagnostico_cosecha/`; E9 s20260730 y s999 a 10,000 días; E1 s20260730 y s999 a 13,000 días; integridad comprobada, 28 archivos, sin ticks duplicados): al crecer la población de ~200 a ~950, el stock medio de los parches renovables cae de 77-83% a 15% de su capacidad, los parches con menos de 1 unidad extraíble pasan de 7-9% a 85-97%, las unidades por extracción de 5.3-5.7 a 1.1-1.2 (los paquetes de 10 dejan de serlo), las extracciones por día suben de 5 a 39-40 y la cosecha total sube hasta ~58 unidades/día (hacia el día 6,500 en E9 y 9,000-9,500 en E1) y luego baja a ~45-47; el 90-96% de los intentos de extracción fallan; la fracción de agentes con la energía como necesidad activa sube de 2-7% a 77-93% y la de seguridad baja de 33-46% a 7-18%; los pasos por agente por día se mantienen en 0.4-0.6. Con el stock estabilizado (últimos 1,500 días) la cosecha medida coincide con la reposición logística teórica 360·s·(1−s) (razón 0.95-0.98 en las cuatro). Las extracciones por día son iguales a los parches distintos usados por día (nadie extrae dos veces del mismo parche el mismo día), lo que explica los solo 5 eventos de extracción cooperativa en renovables de 20,000 días. INTERPRETACIÓN (deducida de lo medido): los renovables funcionan como recurso de acceso libre; sin freno, la extracción llega hasta el piso de 1 unidad, el sistema sobreexplota por debajo del nivel de máximo rendimiento sostenible (stock = K/2), la cosecha por persona cae, la energía media llega al umbral, el presupuesto de compra (energía − umbral) se agota y la seguridad ya no se compra. El OFAT de 3,650 días no se ve afectado (el colapso ocurre después del día ~7,950); sí las corridas largas.
- **(ac) 13 oct: CORRIDAS LARGAS (20,000 días) CON LA LÍNEA BASE NUEVA, TERMINADAS (`resultados_simulacion/03_diseno_tecnologia_10_al_14_oct/20261013_corrida_larga_20000/`; E1 y E9, edad 12, semillas 20260730 y 999; con copia del código usado).** INTEGRIDAD COMPROBADA: 27 archivos por corrida, sin ticks duplicados, series monótonas, filas de `muertes` iguales al resumen, ticks_totales = 20000 en las cuatro (el defecto de clonación de procesos no apareció). POBLACIÓN FINAL: E1 1,119 (s20260730) y 859 (s999); E9 919 y 939. Medias de los últimos 5,000 días: 1,034 ± 53; 677 ± 115; 874 ± 33; 881 ± 50. Hasta el día ~4,500 la población casi no crece (100 a 130-170) y despega a la vez en las cuatro (causa no identificada); llega a ~950-1,050 hacia el día 10,500-11,000 y después oscila sin estabilizarse. N ÷ N* efectiva ≈ 0.52-0.55 en las cuatro (N* efectiva 1,300-1,900; uso de renovables u ≈ 0.5): la población no llega al techo calculado. COLAPSO DE SEGURIDAD (comprobado): la seguridad media baja de ~18-19 a 1-3 hacia el día 7,950-8,050 (E9) y 10,750-11,000 (E1), en las cuatro. En el mismo tramo la energía media baja de ~85 (día 4,000) a ~21-25 (umbral de energía ≈ 20-29). Hipótesis (deducida de la coincidencia de fechas, no verificada): cuando la energía media llega al umbral, el presupuesto de compra (energía − umbral) se agota, la seguridad deja de comprarse y decae. Después del colapso hubo solo 21-27 ventas en 5,000 días en tres corridas (6-8 vendedores); E1 s999 recuperó la seguridad (media 18 hacia el día 18,000) y tuvo 7,061 ventas. TECNOLOGÍA (comprobado): τ medio final 1.37-2.28, τ máximo 1.54-2.62, con niveles medios de parche de 170-326 vaciados; T ÷ costo pagado 1.1-1.3 (progreso real modesto); sin números enormes ni pérdida de precisión. Mercado: ventas totales 8,792-22,227; recargo medio 1.006-1.25; utilidad económica total de 1e3 a 2.9e3 (despreciable frente a lo cobrado).
- **(ab) 13 oct: LA EXTRACCIÓN DE RENOVABLES POR PAQUETES VUELVE A SER LA LÍNEA BASE; LA EXTRACCIÓN POR UNIDAD ES UN ESCENARIO NUEVO DEL OFAT (E10), decidido con el usuario.** `RENOVABLE_POR_UNIDAD` queda en False por defecto (True = E10). Diseño: 1,277 → 1,412 simulaciones (+135: 45 réplicas × 3 edades); tiempo estimado ≈ 34 horas para 1,392 corridas de 10 años. `OFAT_combo.py` incluye ahora los escenarios E8 (NeedsGrowthFactor = 0), E9 (= 0.001) y E10. Tesis: tabla de diseño, párrafo nuevo y tiempo actualizados; la frase «sin excedente de energía no hay seguridad que vender» se incluyó (con las cifras piloto: población media 89 por unidad contra 141 por paquetes en 4 semillas de E1; 2 vendedores contra 92 en la semilla 20260730). El costo de moverse y el metabolismo crecen con m de cada agente (×(1+f) por umbral cruzado, f = NeedsGrowthFactor), no con γ.
- **(aa) 11 oct: TECNOLOGÍA POR PARCHE (τ), MOVIMIENTO CON m, ELECCIÓN POR COSTO TOTAL, RECARGO DE DEMANDA Y COSTO DE OPORTUNIDAD, RENOVABLES POR UNIDAD (cinco interruptores; decididos con el usuario).** τ_p ← τ_p·(1+γ) al rellenar el parche, γ = X_nr ÷ Σ umbral de seguridad de los vivos (día anterior); costo = C0·τ_p; T = mayor τ adoptado. Costo de moverse con el m de cada agente. Seguridad: se elige por unidades ÷ energía total (el trayecto ya no suma recursos en esa elección). Vendedor cobra μ·(costo marginal + CO), μ = 1 + victorias/evaluaciones; CO = 0.05 + máx(última extracción de renovable, umbral − energía, si positivo); el techo del comprador suma su propio CO. Renovables: solo las unidades que cubren el déficit hasta el umbral de energía. COMPROBADO (E1, semilla 20260730, 10 años): todo apagado = control anterior (población 140); modo F con los interruptores nuevos apagados = corrida del 10 oct en población en cada corte (equivalente salvo redondeo: 15 de 25 archivos idénticos). τ medio final 1.08 (E1) y 1.09 (E9) (previsto ×1.13); T ÷ costo pagado 1.1-1.2; oferta÷demanda ≈ 1.03. RESULTADO MALO (4 semillas, E1): población final F del 10 oct 314, 272, 366, 337 (media 322); diseño nuevo 101, 89, 97, 69 (media 89); nuevo sin 'por unidad' 163, 137, 132, 131 (media 141). Mercado del diseño nuevo: 2 ventas (vendedores activos, mediana 2, contra 141; compuerta abre en el día 770 contra 330). CAUSAS (comprobado/deducido): con F el término de energía de la fórmula de muerte/reproducción vale 31.8 contra 0.44 en el diseño plano (comprobado); nacimientos por día 3.8 contra 0.46 (comprobado): el crecimiento de población con F era un artefacto de la energía inflada (atribución causal deducida de la fórmula). En el diseño plano con extracción por unidad la energía queda en el umbral (25.6), la seguridad media en 11.5 (< 16 = umbral de venta) y casi no hay vendedores (comprobado); muertes por falta de energía 38 contra 9 (comprobado).
- **(z) 10 oct: MERCADO CON PISO MARGINAL Y TECHO DEL COMPRADOR (`MERCADO_COSTO_LOCAL`, decidido con el usuario).** El vendedor produce las q unidades al costo MARGINAL del sistema (las más baratas primero; si el parche más barato no tiene stock, el siguiente); no viaja. El comprador no paga más de lo que le costaría extraerlas él mismo desde donde está (u·k + 0.05·(distancia al parche + 1) por parche usado), más 0.05·(distancia al vendedor + 1) por comprarle; si lo supera, no hay trato. CORRECCIÓN DE MI RECOMENDACIÓN: el piso 'local al vendedor' (con su viaje al parche) hacía imposible todo trato (desigualdad triangular: comprar siempre cuesta más que ir al mismo parche), así que el piso quedó global y marginal; solo el techo es local. El tope numérico del precio sube de 1e12 a 1e300 cuando está el factor F. Columnas nuevas en `mercado_seguridad`: Utilidad_vendedores_acum y Rechazos_techo_acum. COMPROBADO (E1 y E9, semilla 20260730, 10 años): con todo apagado el resultado es idéntico al control (población 140; solo cambian las columnas nuevas y el archivo de parámetros). Con el diseño nuevo: E1 1,773 ventas y 543 tratos rechazados por el techo (antes 1,593 ventas); E9 1,930 y 792 (antes 2,157); población final 314 y 417 (antes 294 y 397; una semilla, no atribuible). La utilidad de los vendedores sigue siendo prácticamente cero (E1: 1.0e6 sobre 2.4e17 de energía cobrada, ruido de redondeo); el precio sigue pegado al piso: no cambia mientras no exista un recargo que sube con las victorias (pendiente de decisión).
- **(y) 10 oct: DISEÑO DE PARCHES Y TECNOLOGÍA IMPLEMENTADO en `20261002_MaslowSimulacion_optimizado.py` (interruptores FACTOR_EMERGENTE, REPOSICION_LOGISTICA, PAQUETES_RENOVABLES, METABOLISMO_CRECE; g = REPOSICION_RENOVABLE_G).** Registros nuevos: `factor_tecnologico`, `adopciones_tecnologia`, `agentes_por_nivel`, `agentes_foto`, `capacidad_carga`; campos nuevos en el resumen. COMPROBADO (E1 y E9, semilla 20260730, 10 años): (1) con los cuatro interruptores apagados y ESCALA_RENOVABLES_POR_ERA=10 todos los archivos previos salen idénticos byte a byte (población 140); solo cambia `parametros_simulacion` (lista los parámetros nuevos). (2) F crece como exp(C/S0): ln F ≈ 36.2 con C/S0 = 36.4, o sea ~e por cada 1,000 unidades extraídas de los no renovables. (3) Los renovables no se agotan: la fracción de parches con stock>1 nunca baja de 0.956. (4) Hay 3,295 adopciones en E1 (66% extracción, 21% regalo, 7% descendencia, 6% comercio) y 4,103 en E9. HALLAZGOS QUE EXIGEN DECISIÓN: (a) las eras duran ~100 días y F llega a ~5e15 en 10 años (antes: 360, 350 y 1,660 días); el nivel promedio de parche llega a 36, no a 3; (b) la extracción se concentra en pocos parches (en el último año solo 7 de 90, con niveles 58 a 108), así que el nivel de un agente (hasta 108) no es comparable con el nivel promedio; (c) la capacidad de carga teórica N* (7,000 a 120,000) es 25 a 400 veces la población simulada (100 a 294 en E1; 102 a 397 en E9, todavía creciendo): la población no ha llegado al techo, así que N* no se puede validar ni refutar con 10 años; la oferta de energía de los renovables es ~2 veces la demanda en todo el recorrido. Pendiente: corridas largas (20,000 días), documentación (glosario, guía de análisis, tesis), indicadores en resultado.json y análisis.
- **(x) 10 oct: DISEÑO DE PARCHES Y TECNOLOGÍA CERRADO (sin código todavía; documento `docs/Diseno_Parches_Naturaleza_Tecnologia_20261009.md`, versión 9).** Decisiones del usuario: reposición logística de los renovables con r0 = 4g/K y piso de 1 unidad; capacidad y reposición constantes (se retira el x10^k); la tecnología mejora cuánta energía da cada unidad de renovable, con nivel tecnológico individual por agente (propia extracción, herencia, regalos y comercio después de la adopción); un solo factor emergente F para el costo de la seguridad y la tecnología, calculado con una ecuación en diferencias de un tick, F[t+1] = F[t]·(1 + X_nr[t]/S0), que da un factor e por era (a comprobar); el metabolismo crece con el mismo factor f de los umbrales (`NeedsGrowthFactor`) en cada cruce hacia arriba de cualquier umbral; OFAT de f con dos escenarios nuevos, E8 (f = 0) y E9 (f = 0.001), 45 réplicas por edad cada uno; diseño total 1,277 simulaciones (tesis actualizada). Pendiente: implementar (orden: factor F, nivel tecnológico y su transmisión, logística con piso, crecimiento del metabolismo, registros nuevos).
- **(w) 9 oct: INTERRUPTOR DEL BONO AL DONADOR RETIRADO (decisión del usuario): el bono queda como se diseñó el 13 ago 2026.** Razón del usuario: el bono (Social y Estima por donar a un menor) es un incentivo diseñado el 13 de agosto y debe quedar sin interruptor. Se quitó el parámetro `BONO_DONADOR_MENORES` del código, del registro de parámetros, de la tesis, la Guía y el Glosario; se conservan los totales `donador_bono_eventos_total` y `donador_bono_cantidad_total` en el resumen (solo escritura). **Verificado:** el código sin el interruptor da, con la misma semilla (E1, 20260730), resultados idénticos a la versión con el interruptor activo (20 de 20 archivos de datos; solo cambia el de parámetros). El bloque de +60 simulaciones ya estaba retirado ((v)).
- **(u) 9 oct: INTERRUPTOR DEL BONO AL DONADOR (programado y RETIRADO el mismo día; véase (w)).** Parámetro `BONO_DONADOR_MENORES` (True por defecto): con False, quien dona energía o seguridad a un menor de 12 años no gana Social ni Estima (`_bonificar_donador_por_menor`); la donación se hace y se registra igual en `regalos_menores_S*.csv`. Resumen: `donador_bono_eventos_total` y `donador_bono_cantidad_total`. **Verificado:** con el interruptor activo (True), la misma semilla da resultados idénticos a la corrida anterior (E1, 20 de 20 archivos de datos; solo cambia el de parámetros). **Prueba (`02_pruebas_2_al_9_oct_mercado_seguridad/20261009_prueba_interruptor_bono/`, semilla 20260730, 3650 días, UNA corrida cada una):** E1 con bono: población 140, 11,054 donaciones (9,496 de energía, 1,558 de seguridad), 89% a huérfanos, energía de amigos 7,857 de 9,496 (83%), estima 29.8, muertes de menores 73; E1 sin bono: población 158, 12,602 donaciones (11,040 y 1,562), 92% a huérfanos, energía de amigos 9,339 de 11,040 (85%), estima 37.9, muertes de menores 55; E9 sin bono: población 252, 15,968 donaciones, 90% a huérfanos. **Hallazgo de método (leído en el código):** el donador no decide donar -- el regalo ocurre cuando el menor llega a su destino y el donador tiene excedente --, así que el bono no es un motivo sino un efecto sobre el estado del donador; apagarlo solo puede alterar la ayuda de forma indirecta. El experimento "con y sin bono" no prueba un incentivo; prueba si ese efecto indirecto importa. En esta prueba la ayuda no disminuye al apagarlo (una semilla: no concluyente).
- **(t) 8 oct: CITA DE KURZWEIL EN LA TESIS Y PRUEBA DEL FACTORIAL EN LA REPOSICIÓN.** (1) Se verificaron y agregaron a `referencias.bib` Kurzweil (2005), *The Singularity Is Near* (Viking, ISBN 978-0-670-03384-3) y Kurzweil (2001), "The Law of Accelerating Returns" (ensayo; la página de sus escritos dice "la tasa de crecimiento exponencial crece a su vez exponencialmente" y describe cada paradigma como una curva en S). Se redactó en la tesis el párrafo "Extracción de renovables: nivel 0 y paquetes de nivel k" (cierra el pendiente del 10 ago). (2) Prueba pedida por el usuario (¿aplicar el factorial a la reposición?; `02_pruebas_2_al_9_oct_mercado_seguridad/20261008_prueba_factorial/`, E1, semilla 20260730, 3650 días, UNA corrida cada una; copias instrumentadas del simulador): con 10^k (actual) población final 140, era 3 alcanzada en el día 2370, 345 ventas, 29 muertes por falta de energía; con k! en capacidad y reposición: 109, solo era 2 (nunca llega a la 3), 194 ventas, 36 muertes por energía, estima 74.2; con k! solo en la reposición diaria: 112, solo era 2, 377 ventas, 33 muertes por energía, estima 53.3. A 10 años no hay colapso, pero la era avanza más despacio y la población es menor; las diferencias grandes (10^k / k! = 167 en la era 3, 833 en la era 5) aparecen en eras altas que este horizonte no alcanza: haría falta correr 20,000 días. Una sola semilla: no atribuible. NO se cambió el código del simulador (la reposición sigue ×10^k).
- **(r) 8 oct: NUMERACIÓN DE ESCENARIOS RECORRIDA (decidida con el usuario): E8 pasa a ser E6 y E9 pasa a ser E7** (los E6 y E7 originales eran del diseño anterior y se descartaron en agosto). Aplicado en la tesis, la Guía vigente, `OFAT_combo.py` y `OFAT_topup.py`. NO se aplicó a este changelog, a los handoffs ni a los anexos y archivos históricos: ahí "E7" puede significar el escenario de edad 40 del diseño anterior. Equivalencia para leer estos registros: E8 = E6 nuevo, E9 = E7 nuevo. Los resultados de las 180 corridas viejas (`01_OFAT_agosto_codigo_congelado/resultados_totales_OFAT_20260819.csv`) conservan E8/E9.
- **(n) 8 oct: "Extracción competitiva" renombrada "robo de energía entre agentes"** en la tesis, la Guía y el Glosario (el KillSwitch es un robo total de energía entre agentes, no una competencia por parches; leído en `interact()`). Los registros históricos (changelog, handoff) conservan el nombre antiguo.
- **(o) 8 oct: tesis, Sección "Tamaño Muestral y Justificación de Réplicas" reescrita** de forma didáctica: ruido, tamaño del efecto, potencia, comparaciones múltiples, potencia simulada de Mann-Whitney (Tabla de potencia), tamaños de efecto observados en las 180 originales, diseño definitivo (945 principales + 42 de reproducibilidad + 60 de ablación + 20 corridas largas = 1,067), reproducibilidad por regla de tres, precisión de mortalidad infantil y de corridas largas, límites. El párrafo "Estima por logro" describe el bono adaptativo.
- Pendiente anotado (ver handoff): repetir una misma semilla con el mismo código ~10 veces por escenario para comprobar la reproducibilidad; revisar la mortalidad infantil al lanzar las corridas definitivas.

**Consecuencia:** las 180 corridas del OFAT (19 ago) tienen mal toda variable que dependa de la seguridad, el Gini o la transmutación y deben repetirse con esta versión.

---

## 5. Pendiente

1. **Respaldar en Drive las versiones locales más recientes:** el simulador `20260721` (el "20260717" de Drive no incluye FIX-N..U) y el analytics con FIX-F/G/H (Drive termina en el 20260715 (3), previo a esos fixes).
2. ~~Decidir si estos changelogs se fusionan~~ — **resuelto 20260818: quedan aparte**, como hasta ahora. Motivo: el changelog ya tiene miles de líneas, fusionarlo al encabezado del `.py` lo haría casi ilegible y ensuciaría los diffs de git del código.
3. **20260731 — Revisar fraseo de Gompertz en `main.tex`.** Confirmado por inspección de código: Gompertz **no existe en el simulador** (ningún sistema de mortalidad — cuantiles, distribución normal, ni Kaplan-Meier — lo implementa); solo aparece en `20260721_maslow_analytics_integrado.py::run_gompertz_fit`, un ajuste post-hoc de curva de **crecimiento poblacional** $P(t)=K_0 e^{-de^{-Ct}}$ sobre `Poblacion_Total` vs. `Tick` (no es la ley de mortalidad de Gompertz $\mu(a)=K_0e^{da}$ por edad — son dos ecuaciones distintas que comparten nombre). `main.tex` debe decir que la mortalidad **emergente se contrasta** contra el modelo de Gompertz, nunca que el modelo la "usa" o "implementa". Revisar en particular §"Ajuste al Modelo de Gompertz" (línea ~1205), que hoy interpreta los parámetros $K_0$/$d$ del ajuste poblacional como si fueran de una función de hazard por edad — verificar si esa lectura es válida o si mezcla las dos formulaciones.
4. **Población Mínima Viable, lado analytics** (20260816): el simulador ya expone `poblacion_min_historico` en `resultado.json` (ver sección arriba) — falta que `20260721_maslow_analytics_integrado.py` lo lea, lo filtre por `poblacion_final > 0`, y lo compare contra los rangos documentados (Shaffer 1981, Nature 2020) para la tesis.
5. ~~Propuesta de comparación por cohorte de edad con bandas~~ — **resuelto el 20260817**: se convirtió en la investigación completa de 8 configuraciones (0, A-G) y la decisión de línea base (`bandas_comoda`), ver secciones "20260817" más arriba.
6. **OFAT planeado con `bandas_comoda`** — nunca se corrió; la sesión se fue entera hacia la investigación de coetaneidad. Sigue pendiente, ahora con más sentido que antes porque el modelo cambió de línea base a medio camino.
7. ~~Unificación de factores de vínculo~~ y ~~trayectos_ACUMULADO~~ (Tanda 2, §2.8/§2.10) — **resueltos el 20260817**, ver secciones más arriba. ~~Ponderación jerárquica en evaluación de destino~~ (§2.7) — **cerrada el 20260817**, ver sección siguiente.
8. **20261004 — Repetir las 180 corridas del OFAT con `20261002_MaslowSimulacion_optimizado.py`** (mercado de seguridad corregido), actualizar `OFAT_combo.py` (archivo del simulador y carpeta del lote) y volver a analizar. Pendiente de luz verde del usuario. Antes: decidir el piso del precio cuando el vendedor no tiene excedente de energía (hoy no hay piso y el precio puede caer a ~0.02).
9. **20261007 — Antes/al lanzar las corridas definitivas:** (a) repetir una misma semilla con el mismo código ~10 veces por escenario (E1, E9, uno con KillSwitch), cada una en su propio proceso, y comparar los CSV completos por huella para comprobar la reproducibilidad (hoy solo hay una reproducción comprobada); (b) revisar la mortalidad infantil (menores de 12) por escenario con réplicas, comparando contra la dispersión entre semillas; (c) ya están los registros `regalos_menores`, `cruces_umbral` y `censo_final` para vigilar la red de ayuda y los cruces.
10. **CORREGIDO 20261120:** el simulador escribe ahora el destino de parche como `21_24`. Probado con una corrida de 120 ticks: 181 filas de trayectos, 29 columnas en todas, cero filas desalineadas. El lote definitivo conserva el formato viejo y el Analytics lee ambos. Texto original del pendiente: **20261119 — PENDIENTE POR CORREGIR en el simulador: `Destino_ID` sin comillas en `trayectos_ACUMULADO_S*.csv`.** Cuando el destino es un parche, la tupla `(x, y)` se escribe como `(21, 24)` sin comillas y la coma interna agrega una columna a esa fila; leído de forma normal, el CSV queda desalineado (comprobado el 18 nov). No se corrige todavía para no cambiar el formato del lote OFAT definitivo. Comentario en `20261015_MaslowSimulacion_optimizado.py` (donde se arma la fila del trayecto). Mientras tanto, el Analytics (`_p39_trayectos_por_anio`) repara la lectura por posición, verificado contra una lectura independiente (1,175 combinaciones agente-año idénticas).

### 20261118-19 — LapGrande: P39 por patrón con control de edad, bloques renombrados y salidas que se reemplazan (`20261027_maslow_analytics_integrado.py`)

- **P39 (homofilia, ¿los agentes parecidos terminan conectados entre sí?)** generalizada a 9 patrones de vida (recursos, tecnología, extracción, necesidad dominante, parte del tiempo buscando seguridad, autorrealización, donación, reproducción y cohorte), con red anual de amistad y de parentesco por separado, azar por permutación y Wilcoxon + Holm entre corridas.
- **Control de edad (19 nov):** segundo azar que revuelve etiquetas solo dentro de la misma cohorte de nacimiento. Probado con datos sintéticos: si la amistad depende solo de la edad, el exceso cae a 0.000; con homofilia real se conserva (0.322 contra 0.320).
- **Reparto del tiempo de viaje entre necesidades por año** (`P39_necesidades_*.csv`).
- **Carpetas de bloque renombradas:** `main_ofat`, la consolidación, la reproducibilidad y el verificador de `OFAT_lanzador_1547.py` toman el bloque de `resultado.json`. El lanzador deduce la ruta del proyecto de su propia ubicación (antes, fija en LapChica).
- **Copias:** `_analisis_preguntas_1_20` traía copias idénticas de 539 corridas de E12-E15 (verificado por hash); se vaciaron el 18 nov (15.9 GB) y el Analytics ya no entra a carpetas que empiezan con `_`.
- **Salidas que se reemplazan:** `_analisis/<bloque>` se limpia antes de regenerarse y P39 borra sus `P39_*` anteriores.

### 20261123 — Analytics: P6, P11, P17 y P20 corregidas (`--corregidas`, también en `--ofat`)

P6: Cox con entrada tardía (antes tick del primer hijo, solo muertos). P11: cambios en vez de niveles. P17: periodograma contra AR1 (antes autocorrelación > 0.2). P20: muerte en el primer año, por nacido (por linaje daba r = 0.20 en datos sin efecto). Probadas con datos sintéticos. 2,045 corridas, sin errores. Reportes y gráficas viejos de esas cuatro sobrescritos en 21 carpetas. P1-P20 restantes no se rehicieron: su código no cambió desde el 27 oct.

### 20261123 — Muertes adultas (Analytics `--muertes-adultas`)

PENDIENTE DE DECISIÓN (simulador): `_ejecutar_reproduccion` cobra hijos x energiaminima con max(0, ...) sin verificar el pago; el progenitor queda en 0 y muere al tick siguiente. En E1 (10 años) es el 96.7 % de las muertes adultas por falta de energía. El hijo nace con 48 unidades aunque el progenitor no las pague. Simulador sin cambios.

### 20261124 — Revisión completa del simulador (REV-1 a REV-7) y piloto de coetaneidad

Simulador `20261015_MaslowSimulacion_optimizado.py`. REV-1: fundador = argumento `es_fundador`, ya no `age > 0` (los de edad 0 contaban como nacidos). REV-2: `create_new_agent` registra hermanos (antes 0 de 35 nacidos vivos los tenían, 29 tenían hermano real). REV-3: el muerto sale de la agenda, la cuadrícula y la lista de vivos (37 celdas ocupadas solo por muertos al día 365). REV-4: `mediana_contactos_amigos` ausente en la semilla ya no entra como 0.0 (88 % de las evaluaciones del primer año). REV-5: `_identificar_necesidad_activa(contar=False)` al cerrar trayectos. REV-6: retardo de crecimiento de umbrales en los cuatro satisfactores (docstring y tesis). REV-7: se respeta `GridSize`.

Comprobado: los 100 fundadores reciben la misma dote (48 / 144 / 15.84), balance de población 0, 0 muertos en agenda, 0 nacidos con hermanos incompletos. Las corridas previas (2,087 y 270) NO son comparables con el código corregido.

Sin corregir, requieren decisión: adulto que busca Energía en otro agente no recibe nada (594 de 594 en E1 y 488 de 488 en E2 el primer año; con KillSwitch la fórmula haría dar al que busca); mundo toroidal solo en movimiento al azar y densidad; término de coetaneidad acotado por abajo (1e-3) y no por arriba; trayecto suma magnitudes de distinta unidad; `_report_velocidad_ajustada` casi no reduce la velocidad; progenitores iniciales 12-55 (tesis dice 15-50) sin diferencia mínima de edad.

Piloto: `programas/utilidades_ofat/piloto_coetaneidad.py` (18 cortas + 18 largas), resultados en `resultados_simulacion/08_piloto_coetaneidad_codigo_corregido/`. Zips: `programas/utilidades_ofat/zippear_resultados.py`.

### 20261125 — Interruptor TAU_PARCHES_FIJO y piloto 08 en el Analytics

`TAU_PARCHES_FIJO` (False por omisión): True deja tau = 1 en todos los parches no renovables; como T de un agente es el mayor tau adoptado, implica T = 1. Analytics: `--piloto-coetaneidad CARPETA_08 CARPETA_07`.

### 20261125 (2) — Modos de coetaneidad probados, causa de las muertes y seis interruptores nuevos

**Modos de coetaneidad** (con quién se compara cada persona para calcular su riesgo de morir y de reproducirse). En los tres se usan ocho grupos de edad y tres referencias: los fundadores, la población actual y la generación de los padres.

| Modo | Grupo de edad | Cómo combina las tres referencias |
|---|---|---|
| bandas_comoda | tal cual, aunque tenga 1 persona | elige la más fácil de superar |
| bandas_suavizadas | mezclado con toda la población; pesa menos si el grupo es chico o ancho (K=10 y 365 días, elegidos por criterio) | elige la más fácil de superar |
| promedio_suavizadas | igual que el anterior | promedia las tres (media geométrica) |

Prueba del 24-25 nov (piloto 08, E1, edad 12, 10,000 días, 3 semillas por celda, código REV-1 a REV-7). Población final por semilla: bandas_comoda 831/951/710 (regla original) y 857/1090/643 (dote); bandas_suavizadas 743/734/727 y 711/586/683; promedio_suavizadas 25/13/37 y 4/5/17. Historial de agosto (sección 20260817, código de entonces, 30,000 días): bandas_suavizadas quedó en 59, 7 y una extinción; promedio_suavizadas se extinguió en 18 de 18. Nada prueba la viabilidad de bandas_suavizadas a 20,000 o 30,000 días con el código actual. bandas_suavizadas corrige el ruido de los grupos chicos, no la elección de la referencia más fácil; la más rigurosa en eso es promedio_suavizadas, que casi extingue la población.

**Causa de las muertes adultas:** 84 corridas (12 semillas x 7 variantes, 5 años, bandas_comoda, REV deshechas una a la vez). Muertes adultas por probabilidad: 30.9 con todo corregido, 18.1 con todo deshecho, 19.2 deshaciendo solo REV-4 (12 de 12 pares bajan). REV-1 no cambia nada en E1; REV-2, REV-3 y REV-6 no tienen dirección clara. REV-4 no es un error: antes, a los fundadores se les comparaba con un 0 inexistente y ese término nunca podía perjudicarlos.

**Interruptores:** VELOCIDAD_MODO (infancia por omisión: la velocidad baja desde los 12 años; vejez = anterior), RULETA_RUSA_ACTIVA, REGALOS_MENORES_ACTIVOS, VINCULO_ACTIVO, TRANSMISION_TECNOLOGIA y TAU_PARCHES_FIJO. Con VELOCIDAD_MODO=vejez y el resto por omisión: 28 archivos idénticos al código anterior.

**Lanzador:** línea base bandas_suavizadas, escenarios E16 a E26, 3,572 corridas (docs/OFAT_tabla_escenarios.md). **Analytics:** --estructura-social RAIZ. **Borrado:** 14 carpetas de 06 y 07, verificadas contra su zip (nombres, tamaños y CRC).

### 20261125 (3) — La dote pasa a la línea base y la edad de inicio de la baja de velocidad es configurable

**Dote como regla base** (decisión del usuario: "la mayor parte de las simulaciones deben tener activa la dote, solo para probar su efecto una debe tenerla inactiva"). En el lanzador, la línea base lleva `REGLA_PARTO="dote"` y E16 pasa a ser la regla original (sin dote). Consecuencia conocida: todos los escenarios heredan la baja de Estima que trae la dote (piloto 07: de 80-85 a 29 en E1 de 10 años).

**VELOCIDAD_EDAD_INICIO** (años, 12 por omisión): en `VELOCIDAD_MODO="infancia"`, la velocidad vale max(0.1, (1+NeedsGrowthFactor)^-(días desde esa edad)). Es la misma ley compuesta con que crecen los umbrales de las necesidades (estos se multiplican por 1+f cada día que están cubiertos). Con f=0.0001: un año la reduce a 96.4 %; desde los 12 años da 74.7 % a los 20 y llega al piso a los 75; desde los 33.5 llega al piso a los 96.6. La versión lineal 1 − f × días llegaría al piso en 24.7 años. E8 y E9 (necesidades fijas y 10 veces más rápidas) también cambian el envejecimiento: decisión del usuario, para no añadir un factor nuevo.

Piloto del 25 nov (E1 con dote y bandas_suavizadas, 10 años, 2 semillas por celda, scratchpad de la sesión). Población final media, inicio 12 / inicio 33.5 / vejez: edad 12: 63 / 82 / 84; edad 33.5: 64 / 91 / 102; edad 55: 73 / 59 / 94. Ventas de Seguridad: 241 / 606 / 609 (edad 12) y 654 / 854 / 2,004 (edad 55). Muertes adultas por hambre: 0 en las 18. Con 2 semillas no hay prueba estadística. **Sin ruleta** (fundadores de 85 años, 4 corridas): las 116 muertes de mayores de 100 fueron por probabilidad, ninguna por hambre. La edad máxima al morir fue 109 años, que es lo que permite el horizonte de 10 años, no un límite natural.

### 20261125 (4) — Decisiones del usuario: velocidad desde los 33.5 sin piso, vínculo emergente en la base y modo ponderado

**Decisiones (palabras del usuario):**
- Velocidad: "me interesa que la disminución de velocidad a partir de los 33.5 sea la linea base". Razón: "es el término de la juventud, a partir de esa edad biológicamente el individuo se desgasta más rápido de lo que se recupera". Y: "No uses piso, debe llegar a cero eventualmente" y "debemos medir el comportamiento y situación de quienes llegan a cero". Nota: con la ley compuesta (dividir entre 1+f cada día) la velocidad se acerca a cero sin tocarlo (desde los 33.5: 0.32 a los 65, 0.09 a los 100). Solo la ley lineal llega a cero, a los 60.9 años.
- Vínculo: "la línea base debiera ser el factor del vínculo emergente". La regla por parentesco queda como E27.
- Coetaneidad: sobre ponderar las tres referencias, "plantéalo como una nueva modalidad" y, para probarla a 20,000 días, "adelante".
- Edad fuera de las fórmulas: "asegúrate de que quede en la tesis". Se agregó a main.tex el párrafo "Por qué la edad no es un término de la fórmula" (Sección de la fórmula vigente).

**Simulador:** `VELOCIDAD_EDAD_INICIO` = 33.5 y `VELOCIDAD_PISO` = 0.0 por omisión. `VINCULO_MODO` = "emergente" por omisión: factor = 0.1 + 0.1 × (veces que esa persona aparece en los últimos MAX_CONTACTOS encuentros ÷ veces que aparece el contacto más frecuente). Al elegir destino el multiplicador es 10 × factor (1.0 a 2.0) y ahora también se aplica a desconocidos. "parentesco" = regla anterior; VINCULO_ACTIVO=False = "ninguno". Modo nuevo `ponderado_suavizadas`: promedio de los logaritmos de las tres razones, cada una pesada por el tamaño del grupo completo que la respalda (fundadores, población viva, generación de los padres). `muertes_S*.csv` y `agentes_foto_S*.csv` tienen la columna Velocidad.

**Equivalencia comprobada:** con VINCULO_MODO=parentesco, VELOCIDAD_EDAD_INICIO=12 y VELOCIDAD_PISO=0.1, el código nuevo da 27 de 27 archivos idénticos al anterior (4 corridas de 2 años, edades 12 y 55).

**Prueba corta del modo nuevo (2 años, 2 semillas, edades 12 y 55; sin valor estadístico):** población final base nueva 56/67/51/69, con parentesco 58/63/53/59, con ponderado 44/38/23/48. Factor de vínculo medio en los regalos a menores: 0.166-0.170 emergente contra 0.135-0.152 parentesco.

**Lanzador:** E1 = dote + velocidad desde 33.5 sin piso + vínculo emergente; E27 = parentesco. 3,707 corridas. **Analytics** (`--estructura-social`): grupos lentos (velocidad < 0.25) y casi inmóviles (< 0.1): porcentaje de fotos anuales de adultos, medianas de satisfactores, amigos, familia, energía extraída y recibida, muertes por causa y edad media al morir; factor de vínculo medio a menores y a huérfanos.

**Piloto 09** (`programas/utilidades_ofat/piloto_20000_coetaneidad_ponderada.py`, `resultados_simulacion/09_piloto_20000_linea_base_nueva`): E1 nuevo, edad 12, 20,000 días, 3 semillas × {bandas_suavizadas, ponderado_suavizadas}. Lanzado el 25 nov.

### 20261126 — Se quita E27, regalos por parentesco, comportamiento por grupo de edad y premisas del usuario

**Comentarios y premisas del usuario (textuales):**
- Vínculo con factores fijos: "Me parece que la regla con factores fijos no añade valor. Quitémosla de la tabla ofat y de los escenarios, no es necesario modificar el código".
- Consistencia: "Añade al Listado de Cambios la necesidad de revisar la consistencia entre los códigos y la tesis".
- Regalos: "Entonces, la regla es de búsqueda de satisfactores por parte de los hijos en los padres (en primer lugar), ¿correcto? Por otra parte, al estar activo killswitch se puede regalar más de lo que hay de sobra en el donador." Ambas premisas son correctas en el código (ver abajo).
- Regalos por relación: "Hay que medirlo".
- Grupos de edad: "¿tenemos información para medir el comportamiento por grupo de edad?"
- Velocidad compuesta: "esta es la línea base, la elijo porque en realidad nunca llegamos a ser completamente inmóviles por edad, salvo enfermedad". Con esto queda sin efecto el pedido anterior de que la velocidad llegue a cero: se acerca a cero sin tocarlo (desde los 33.5: 0.32 a los 65, 0.09 a los 100).
- Registro: "mis comentarios y premisas deben quedar registradas".
- Ecuaciones: "Todas las ecuaciones que se han planteado, que se encuentran ya en el código y que estén al final en el código congelado deben estar en la tesis, de forma organizada, quizá en paralelo con la narrativa del día de un agente".

**Lectura del código sobre los regalos (comprobado):** desde el 13 ago 2026, un menor de 12 años que busca cualquier satisfactor en otra persona recorre una cascada padre → hermanos → amigos → el resto (`_obtener_niveles_cascada_menor`, `_generar_candidatos_menor`) y solo baja de nivel si nadie del nivel puede ayudar en ese momento. La cascada no depende de `VINCULO_MODO`. Con KillSwitch activo (solo E2), el donador puede regalar toda su Energía, no solo lo que tiene sobre su umbral (`_recibir_regalo_energy`, `_agente_puede_ayudar_menor`); el tope es factor × energiaminima y lo que le falta al menor. Corrección a lo dicho el 25 nov en la conversación: sí existe prioridad de los padres en la búsqueda.

**Lanzador y tabla:** se quita E27. 26 escenarios, 3,572 corridas (comprobado con `--plan`). Encabezado del lanzador actualizado (decía 1,547).

**Analytics (`es_corrida`, `--estructura-social`):**
- Regalos a menores por relación reconstruida (padre según `relaciones_S*.csv`, hermano = mismo padre, amigo = `Es_amigo`, otro), para Energía y Seguridad, en número y en cantidad, para todos los menores, para los que tienen padre vivo y para huérfanos, más el factor de vínculo medio por relación. Reemplaza la clasificación por valor del factor, que con el vínculo emergente ya no sirve.
- Comportamiento por grupo de edad (0-12, 12-33.5, 33.5-55, 55-71.5, 71.5-96.6, 96.6 o más): porcentaje de fotos anuales, medianas de satisfactores, amigos, familia, Energía y Seguridad extraídas y recibidas, contactos distintos, y muertes por causa. Advertencia metodológica: en la base la velocidad depende solo de la edad, así que "lentos" (< 0.25) son exactamente los mayores de 71.5 años y "casi inmóviles" (< 0.1) los mayores de 96.6. El efecto de la velocidad separado del de la edad sale de comparar el mismo grupo de edad entre E1 y E25.

**Primera lectura del piloto 09, modo ponderado_suavizadas (3 corridas de 20,000 días terminadas; las de bandas_suavizadas siguen corriendo):** población final 195, 159 y 87, ninguna extinción (mínimos de 36, 27 y 25). Edad media final de 9 a 11 años. De 60 a 64 % de las fotos anuales son menores de 12 y de 83 a 90 % de las muertes son de menores de 12, todas por probabilidad. Regalos de Energía a menores: del padre 14 a 25 %, de hermanos 1 a 2 %, de amigos 13 a 19 %, de otros 58 a 67 %. De Seguridad: del padre 25 a 29 %, de hermanos 18 a 30 %, de amigos 32 a 40 %, de otros 11 a 13 %. La mayor parte de los regalos de Energía ocurre al encontrarse (`E_interact`, 4,642) y no al buscar (`E_busca`, 747), por eso la cascada pesa poco en la Energía.

### 20261126 (2) — Mortalidad de menores en el piloto 09 y pregunta sobre el vínculo emergente

**Comentarios del usuario (textuales):**
- Sobre la nota del vínculo emergente sin contraste en la tabla OFAT: "quitemoslo, probablemente debamos añadir una pregunta de investigación sobre el destino de ese vínculo emergente". Se quitó la nota de `docs/OFAT_tabla_escenarios.md`. La pregunta queda propuesta en el Listado.
- "para los otros satisfactores, social y estima ¿también medimos los intercambios?" Respuesta del código: no son intercambios. En cada encuentro los dos ganan Social (factor × 10) y nadie pierde. La Estima sube para los dos si son familia o amigos, y con desconocidos sube o baja al azar para cada uno. Quien regala a un menor gana Social y Estima. Nada de esto se registra por pareja.
- Sobre ajustar las bandas lentas por edad: "De acuerdo, lo consideraremos en las comparaciones".
- Mortalidad infantil: "De acuerdo, es crítico" y "No, no es aceptable". "¿Tenemos forma de conocer los valores de sus satisfactores?" Sí: `perfil_muerte_S*.csv` guarda los satisfactores al morir.
- Criterios para elegir el modo base: "De acuerdo" con no extinción, estructura de edades plausible y población estable, en ese orden.

**Analytics:** `--muertes-menores RAIZ` (`mm_corrida`, `mm_lote`): muertes de menores de fundadores y de nacidos, nacidos muertos antes de 7 días, 30 días y un año, y satisfactores, amigos y familiares al morir contra los menores vivos de la misma edad. Lee corridas sin terminar. Salida en `RAIZ/_posproceso/Muertes_menores/`.

**Resultado (piloto 09; bandas_suavizadas con datos parciales de 11,459 a 14,994 días):**
- Nacidos muertos antes del primer año: bandas_suavizadas 6.5, 11.3 y 11.3 %; ponderado_suavizadas 51.6, 55.4 y 57.4 %.
- El indicador "porcentaje de muertes que son de menores" engaña: da 83 a 91 % en los dos modos, pero en bandas es porque casi no mueren adultos.
- En ponderado, los bebés que mueren tienen satisfactores casi iguales a los de los bebés vivos (Seguridad 16.2 contra 16.2, Social 33 a 39 contra 33 a 44). La muerte no la explica que estén peor que sus coetáneos: la explica la vara de comparación, que en ponderado pesa más a la población completa.
- bandas_suavizadas no se extingue pero crece sin freno: unas 1,000 personas a los 12,500 a 15,000 días (por eso tarda tanto). ponderado_suavizadas termina con 87 a 195.
- Edad media de la población en los dos modos: 9 a 15 años.
- Fundadores: con edad media 12, el generador sortea edades de 0 a 99 y las desplaza hacia abajo cortando en 0, así que unos 57 de 100 fundadores empiezan con edad 0 y sin padre (punto 8 y 16 del Listado). **Corregido el mismo día (3):** sí tienen padre en su mayoría, ver abajo.

### 20261126 (3) — Registro de Social y Estima por relación, orden padre-hijo en relaciones y bandas_comoda

**Comentarios del usuario (textuales):**
- Sobre registrar Social y Estima por pareja: "sí, también es importante, quizá nos permita identificar la emergencia (de existir) de liderazgos".
- "necesito que confirmes si está activa la regla que obliga a los menores de 12 a buscar satisfactores con la cascada padres-hermanos-familiares-desconocidos".
- "Con "bandas_comoda" se cumplian los tres criterios?"
- "Pero tenemos una rutina en el código para asignarles padre, según recuerdo. Revísalo y confirma."

**Cascada (comprobado en el código):** activa en la línea base (`REGALOS_MENORES_ACTIVOS=True`). Un menor de 12 que busca cualquier satisfactor en otra persona solo considera el primer escalón con alguien que pueda ayudarle: padre, hermanos, amigos, resto. No hay escalón de "otros familiares". Dos límites: (1) para Energía y Seguridad el menor también considera los parches del mundo y va al destino con mejor puntaje, así que la cascada elige a qué persona ir, no obliga a ir a una persona; (2) la mayor parte de los regalos de Energía ocurre en encuentros casuales, fuera de la cascada.

**Rutina de padres de los fundadores (comprobado en el código y en el piloto 09):** existe (inicio del modelo, "ASIGNACIÓN SISTEMÁTICA DE HIJOS Y HERMANOS"): cada fundador de 12 a 55 años recibe 1 o 2 hijos al azar entre los fundadores menores de 12. En el piloto 09 quedaron con padre 51 de 64, 54 de 60 y 59 de 59 menores fundadores. No exige diferencia mínima de edad (punto 8 del Listado).

**Error de registro encontrado y corregido:** `registrar_relacion_acumulativo` escribía cada par ordenado por número de agente. En los nacidos durante la corrida da igual (el hijo siempre tiene número mayor), pero en las familias del día 0 casi la mitad de los pares quedaba con el hijo como "padre". Simulador: en "padre" se respeta el orden (source = padre). Analytics: `_pc_padres` corrige por edad inicial los pares del día 0 de corridas viejas. Afecta a todo lo que leía padres del día 0 en el lote anterior (P6, muertes adultas por orden de hijo, regalos por relación del 26 nov). Hay que revisar si cambia algo publicado en el Capítulo 5.

**Detalle encontrado de paso (no corregido):** los hermanos fundadores nunca se escriben en `relaciones` (la condición `if hermano_id not in hijo.hermanos` siempre es falsa justo después de asignarlos). La lista en memoria sí existe, así que la dinámica no cambia. Y en la Estima de un encuentro, los hermanos cuentan como desconocidos (sube o baja al azar), porque la "red" solo incluye amigos, padre e hijos.

**Simulador, registro nuevo (solo escritura, no usa azar):** `social_estima_relacion_S*.csv`, una fila por año, relación (padre_hijo, hermano, amigo, otro) y si quien gana es menor: encuentros, Social ganado, Estima ganada y perdida. En `agentes_foto_S*.csv`, tres columnas nuevas por persona y año: `Social_dado_anio` y `Estima_dada_anio` (lo que sus encuentros provocaron en otros) y `Receptores_distintos_anio` (a cuántas personas distintas). Son la base para buscar liderazgos.

**Equivalencia comprobada:** contra la copia congelada del piloto 09 (base nueva, 2 años, edades 12 y 55, 2 semillas): 29 de 29 archivos iguales en las 4 corridas (la foto sin las 3 columnas nuevas y relaciones como pares sin orden), más el archivo nuevo. Los 58 pares padre-hijo del día 0 de una corrida tienen ahora al padre mayor que el hijo.

**bandas_comoda (piloto 08, 10,000 días, con el código de entonces: velocidad desde los 65 y vínculo por parentesco):**
- Con dote: nacidos muertos antes del año 7 a 8 %, población 643 a 1,090 y subiendo, edad media 10. No se extingue, mortalidad infantil plausible, pero no es estable.
- bandas_suavizadas con dote: 12 a 16 %, población 586 a 711 y subiendo.
- promedio_suavizadas con dote: 59 a 72 %, población final 4 a 17.
- Patrón en los dos pilotos: los modos que comparan con el grupo de edad dejan crecer la población sin freno, y los que promedian con la población entera matan a los bebés. Ninguno cumple los tres criterios.

### 20261126 (4) — Padres fundadores factibles, otros familiares en la cascada y revisión del agotamiento de recursos

**Comentarios del usuario (textuales):**
- Sobre los hermanos en la Estima: "deben tratarse distinto a los desconocidos, ¿qué opciones tenemos?"
- Sobre la cascada: "REvisa la tesis, según recuerdo la idea original era que los menores buscaran los satisfactores en la cascada y luego en los parches".
- "Revisa en el resto del código si se hace del mismo modo (otros familaires excluidos) me encantaría que fueran incluidos entre hermanos y amigos".
- "la asignación de hijos debe considerar la diferencia de edad, de modo que sea numericamente factible que exista la relación padre - hijo, aunque cada padre tenga más de 2 hijos".
- Sobre la corrección del orden padre-hijo en el Analytics: "si ya está corregido en el simulador y generaremos un lote nuevo con el código corregido, está demás la corrección del analytics, no la elimines, solo es un comentario mío". "Quedará corregido para los nuevos lotes, ¿verdad?"
- "me parece que la más justificable es "bandas_suavizadas", qué piensas?"
- "Coincido, debieran morir de hambre, eso debiera aparecer en el escenario en que apagamos la tecnología. Primero revisa si el código considera y aplica correctamente el agotamiento de recursos".

**Cascada contra parches (comprobado en la tesis y en este changelog):** la tesis (párrafo "Quién compra y quién recibe") dice que el menor sigue buscando "como cualquier otro agente, recorriendo la cascada padres, hermanos, amigos y extraños", sin decir qué pasa con los parches. La decisión del 13 de agosto (sección 20260813 de este changelog) dice que los parches siguen disponibles "como respaldo, en paralelo a la cascada". El código hace lo segundo: el menor compara en una sola lista a las personas del primer escalón útil y a los parches, y va al de mejor puntaje. No se cambió: queda como decisión del usuario.

**Parentesco en el resto del código (comprobado):** el modelo solo conoce padre, hijos y hermanos. Ningún mecanismo considera abuelos, tíos, primos, nietos ni sobrinos: ni la cascada, ni la "red" de la Estima (amigos, padre, hijos; sin hermanos), ni el término de familia del riesgo de muerte y de reproducción (padre, hijos y hermanos vivos), ni el multiplicador de vínculo en modo parentesco. En la línea base (vínculo emergente) el multiplicador no mira el parentesco, solo la frecuencia de encuentros.

**Simulador, dos interruptores nuevos (encendidos en la línea base):**
- `PADRES_INICIALES_REGLA="factible"` (con `PADRES_INICIALES_EDAD=(15, 50)` y `PADRES_INICIALES_DIF_MIN=15`, punto 8 del Listado): cada fundador menor de 12, en orden aleatorio, recibe como padre al fundador de 15 a 50 años, al menos 15 años mayor que él, que lleve menos hijos asignados (empates al azar). Un padre puede tener más de 2 hijos. Los hermanos de cada familia se escriben ahora en `relaciones`. `"original"` reproduce la regla anterior (fundadores de 12 a 55, 1 o 2 hijos al azar, sin mirar la edad). La tesis ya decía "adultos de 15 a 50 años"; el código decía 12 a 55: ahora coinciden, falta agregar a la tesis la diferencia mínima de 15 años.
- `CASCADA_OTROS_FAMILIARES=True`: escalón nuevo entre hermanos y amigos con los otros familiares vivos: abuelo (padre del padre), tíos (otros hijos del abuelo y hermanos registrados del padre), primos (hijos de los tíos), nietos y sobrinos. Nadie aparece en dos escalones. `False` reproduce la cascada anterior.

**Equivalencia comprobada:** con los dos interruptores en su valor anterior (`"original"`, `False`), el código de hoy da 30 de 30 archivos idénticos al código de esta mañana (2 años, edades 12 y 55, semillas 4201 y 4202, incluidas las columnas nuevas de la foto).

**Prueba de la regla nueva (2 años, edad 12, semillas 4201 y 4202):** los 61 y 64 menores fundadores tienen padre, de 15.2 a 49.3 años, con diferencia mínima de 15.0 años. Familias de 1 a 3 hijos. En 2 años el escalón de otros familiares no se usa todavía: los fundadores no tienen padre ni hermanos adultos con hijos, así que ningún menor tiene abuelo ni tíos.

**Agotamiento de recursos (comprobado en el código y en las corridas de bandas_suavizadas y ponderado_suavizadas del piloto 09):**
- El código sí agota los renovables: cada extracción baja el parche, la reposición es logística (como mucho 1 unidad por día por parche, a la mitad de su capacidad) y la última unidad no se extrae. En bandas_suavizadas el stock medio de los parches renovables baja de 89 % a 15 a 23 % de su capacidad, y los intentos fallidos de extraer pasan de 20 a 500 a 620 por día.
- Muerte por hambre: existe solo cuando la Energía de una persona llega exactamente a 0 (`_check_death_resource_exhaustion`). En las 6 corridas del piloto 09 no hubo ninguna: todas las muertes son del riesgo semanal. En el lote anterior sí las había, casi todas en el parto; la dote quitó esa vía.
- Por qué no frena: (1) la tecnología multiplica la Energía que da cada unidad de renovable (T). En bandas_suavizadas, T sube de 1 a 7.8, 16 y 25.7, porque extraer no renovables hace crecer el factor y más gente extrae más: es un círculo que se alimenta solo. La capacidad teórica del mundo sube con T de unas 1,000 a 2,600 a 13,000 personas, siempre por encima de la población. (2) El riesgo de muerte compara la Energía de cada quien con la de su grupo de edad. Si todos pasan hambre a la vez, nadie está peor que su grupo y el riesgo no sube: la escasez colectiva es invisible para esa fórmula. (3) El metabolismo medio es 0.05 por día: una persona con 20 unidades aguanta unos 400 días sin comer.
- Señal de techo: en la semilla 2090003 la población se estancó en 1,019 a 1,021 entre los días 15,000 y 15,500, con el stock en 15 % y la parte de adultos con Energía sobre su umbral bajando de 99 a 57 %.

**Piloto 10 lanzado (`programas/utilidades_ofat/piloto_20000_sin_tecnologia.py`):** las mismas 3 corridas de bandas_suavizadas del piloto 09 (mismas semillas y mismo código congelado), con E17 (T fijo en 1). Salida en `resultados_simulacion/10_piloto_20000_sin_tecnologia/`. Pregunta: sin tecnología, ¿aparece la muerte por hambre y se frena la población?

**Prueba larga del escalón de otros familiares (6,000 días, edad 12, semilla 4201):** la cascada devolvió el escalón de otros familiares 2,273 veces, todas en búsquedas de Seguridad. Las demás búsquedas de Seguridad se repartieron así: padre 16,119, hermanos 14,441, amigos 15,196 y resto 1,885. En Energía, Social y Estima casi siempre basta con el padre o los hermanos, así que el escalón nuevo no llega a usarse. Funciona y no rompe nada.

### 20261126 (5) — Hermanos en la Estima, parches junto a los extraños, edades 12 a 55, hambre y piloto sin tecnología

**Comentarios del usuario (textuales):**
- Hermanos en la Estima: "De acuerdo" y "1" (opción 1: cuentan como red).
- Cascada: "familia, amigos y en el mismo nivel (lo que le convenga más) parches y extraños". "ya lo comenté antes".
- Otros familiares en la cascada: "de acuerdo".
- "Los grupos de edad van entre los 12, 33.5 y 55, eso debe quedar en la tesis y en el código donde aplique".
- Fundadores de edad 0 (punto 16): "De acuerdo".
- "También aumenta el costo de extracción de los renovables?"
- "A apagar la tecnología debiera entonces haber muertes por hambre, ¿correcto?"
- "y si añadimos un factor que evalue el hambre individual respecto del hambre de todos los que no sean de su grupo?"
- "Búscate referencias serias que nos indiquen cuánto vive un humano sin comer, vienen a mi mente datos (sin referencia) que indican unos 3 meses. Con base en la información que obtengas (que debe ser elegida para luego incluirse en la tesis donde corresponda), decidamos si ampliamos el tamaño del consumo metabólico o algún otro cambio".

**Simulador, dos interruptores nuevos (encendidos en la línea base):**
- `HERMANOS_RED_ESTIMA=True`: en un encuentro, los hermanos (mismo padre o registrados como hermanos) cuentan como red para la Estima: les sube a los dos, igual que con padre, hijos y amigos.
- `CASCADA_PARCHES_AL_FINAL=True`: un menor que busca Energía o Seguridad va solo con su familia (padre, hermanos, otros familiares) o sus amigos mientras alguno pueda ayudarle. Si nadie de ellos puede, compara en una sola lista los parches y los extraños y va al que más le conviene. `False` = regla del 13 de agosto.
- `PADRES_INICIALES_EDAD` pasa de (15, 50) a (12, 55), la ventana reproductiva del resto del modelo. Con la diferencia mínima de 15 años, el padre más joven posible tiene 15.

**Tesis (con indicación del usuario):** el paso de las familias iniciales dice ahora que el progenitor sale de los agentes de 12 a 55 años que le lleven al menos 15 años al menor, el de menos hijos asignados, y que un progenitor puede tener más de dos.

**Equivalencia comprobada:** con los cuatro interruptores nuevos del día en su valor anterior, 30 de 30 archivos idénticos al código de esta mañana (2 años, edades 12 y 55, semillas 4201 y 4202). Con la línea base nueva (2 años, edad 12): todos los menores fundadores tienen padre (de 15.2 a 52.2 años, diferencia mínima 15.0), y las búsquedas de Energía de los menores que terminan en una persona pasan de 83 y 106 a 1,480 y 641, porque los parches ya no compiten con la familia.

**Costo de extraer renovables (comprobado en `_extraer_renovable`):** no sube nunca. Extraer un renovable no cobra Energía (solo se gasta en moverse), y con tecnología cada unidad rinde T de Energía, así que hace falta extraer menos unidades. Lo que sube con el factor F es el costo de la Seguridad en los no renovables.

**Hambre en el modelo (medido en las 3 corridas de bandas_suavizadas del piloto 09):** gasto diario medio por persona (metabolismo más movimiento) 0.095 a 0.097. Energía mediana: menores 68 a 156, de 12 a 55 años 62 a 97, mayores de 55 156 a 229. Con eso un adulto mediano aguanta de 650 a 1,000 días sin comer, y el 10 % con menos Energía, unos 380 días.

**Referencias sobre supervivencia sin comer (con agua):** Kottusch, Tillmann y Püschel (2009, Archiv für Kriminologie, PMID 20069776): sin comida pero con agua, hasta unos dos meses; sin comida ni agua, de 8 a 21 días. Huelga de hambre de 1981 en Irlanda del Norte: los diez muertos fallecieron entre 46 y 73 días (CAIN, Universidad de Ulster). Leiter y Marliss (1982, JAMA 248: 2306-2307): la muerte llega cuando se acaba la grasa, así que la reserva corporal manda. Caso extremo: Stewart y Fleming (1973, Postgraduate Medical Journal 49: 203-209), ayuno supervisado de 382 días en un hombre con obesidad, con vitaminas. Los niños aguantan mucho menos por tener menos reserva, pero no hay una cifra medida.

**Piloto 10 (E17, T fijo en 1, mismas semillas que el piloto 09; 2 de 3 corridas terminadas, la tercera va en el día 14,500):** ninguna muerte por hambre. La población se estabiliza: 145 y 133 personas al día 20,000, con un máximo de 156 y 131 (la tercera llegó a 228 y bajó a 174). Edad media final 29.6, 28.9 y 25.1 años. El stock de renovables queda en 61 a 71 % y la parte de adultos con Energía sobre su umbral baja a 48 a 81 %. Sin tecnología, bandas_suavizadas cumple en estas corridas los tres criterios (no extinción, edades plausibles, población estable). No está comprobado por qué vía llega el freno (menos nacimientos o más riesgo semanal).

**Piloto 10 completo (las 3 corridas validadas):** la semilla 2090002 terminó con 133 personas (185 en el día 14,000 y 153 en el 17,000), edad media final 31.9 años y 342 muertes, ninguna por hambre. Las tres corridas sin tecnología quedan entre 133 y 145 personas al final, con edad media de 28.9 a 31.9 años.

### 20261126 (6) — Escenarios E28-E30 (renovables sin tecnología y consumo 0.1); repaso de eras y costo

**Comentarios del usuario (textuales):**
- "me parece que necesitamo añadir al ofat un escenario en que varie la cantidad inicial de renovables que se distribuyen entre los parches, que debe cruzarse con la tecnología apagada."
- "Recuerdame, ¿la era tecnológica en un parche cambia cada vez que se agotan los recursos no renovables de ese parche? ¿el costo de extracción aumenta exponencialmente con base 10, correcto?"
- "Fijate que en algún momento lo probé, creo que aún estaba en Netlogo. Quizá necesitamos añadir al OFAT variando el valor de consumo a 0.1, ¿qué piensas?"

**Eras y costo (comprobado en `_extraer_no_renovable_con_costo`, `costo_unidad_parche`, `_adoptar_tec` y `_T`):**
- Sí: cuando un parche no renovable llega a 0 se rellena a su capacidad inicial y su nivel (era) sube en 1. Cada parche lleva su propia era.
- La base 10 (costo 10^nivel) era la regla anterior al 10 de octubre y solo rige con `FACTOR_EMERGENTE=False`. En la línea base el costo por unidad es C0·F, con F el factor del día en que el parche llegó a su era. F crece cada día en la fracción del stock inicial total de no renovables que se extrajo ese día: F[t+1] = F[t]·(1 + γ[t]), γ = X_nr/S0. Así F se multiplica por unas 2.7 veces (el número e) cada vez que el sistema extrae el equivalente a todo su stock inicial, sin importar cuántas eras pasen en cada parche.
- El mismo F es la tecnología: quien extrae de un parche adopta su F como T (la Energía que le da cada unidad de renovable) y lo transmite a hijos, por regalo y por comercio. Con `FACTOR_EMERGENTE=False`, T vale 1 siempre.

**Simulador, parámetro nuevo `RENOVABLES_FACTOR` (1.0 en la línea base):** multiplica el total de renovables que se reparte entre los 90 parches y la reposición máxima diaria g. Razón: con la reposición logística (r0 = 4·g/K), lo más que se repone al día por parche es g, sea cual sea la capacidad K. Cambiar solo la cantidad inicial cambiaría el colchón de arranque y no la comida que el mundo produce cada día. Escalar los dos mantiene la misma velocidad relativa de reposición.

**Lanzador y tabla (`OFAT_lanzador_1547.py`, `docs/OFAT_tabla_escenarios.md`), bloque nuevo J (405 corridas):**
- E28: `RENOVABLES_FACTOR=0.5`, `TECNOLOGIA_AGENTE_FIJA=True` (mitad de renovables, sin tecnología).
- E29: `RENOVABLES_FACTOR=2.0`, `TECNOLOGIA_AGENTE_FIJA=True` (doble, sin tecnología).
- E30: `disminucion=0.1` (consumo diario: metabolismo, cada paso y gasto por recepción).
- E28 y E29 se comparan contra E17 (renovables normales, sin tecnología). El número E27 queda retirado. Total del lote: 3,977 (comprobado con `--plan`, semillas únicas).

**Comprobado:** con `RENOVABLES_FACTOR=1` el código da 30 de 30 archivos idénticos al de antes del cambio (4 corridas de 2 años). En un año de prueba (edad 12, semilla 4201): E28 reparte 500 unidades con g = 0.5, E29 2,000 con g = 2, los dos con T fijo en 1. E30 tiene metabolismo 0.1 y el gasto diario por persona pasa de 0.096 a 0.185.

**Sobre el consumo de 0.1 (estimado con las reservas medidas en el piloto 09):** con un gasto de 0.185 al día, un adulto mediano aguantaría todavía unos 335 a 525 días sin comer, de 5 a 9 veces lo real (unos 60 días). E30 mide la sensibilidad al consumo; no vuelve realista el hambre. No se encontró en este changelog el resultado de la prueba que el usuario recuerda haber hecho en NetLogo.

### 20261126 (7) — Semillas legibles, equilibrio de renovables sin tecnología y valor sugerido para el consumo

**Comentarios del usuario (textuales):**
- "esperaría yo que se alcanzara un punto de equilibrio entre consumo y reposición que reduzca la cantidad disponible en los parches, lo que resultaría en mayores probabilidades de muerte por hambre"
- "da igual que indiques un bloque, porque correremos todos en un solo lote"
- "muestrame la ecuación o el modelo, no recuerdo cómo quedó el asunto"
- "Sugiere un valor para disminución, y justifícalo"
- "Las semillas deben tener un nombre amigable y claro, las actuales no me dicen nada"

**Lanzador (`OFAT_lanzador_1547.py`), semillas legibles:** la semilla se lee por grupos T EE AA RR (duración 1 = 10 años o 2 = 20,000 días, número del escenario, edad inicial 12/33/55, réplica). Ejemplo: 1_17_33_08 = E17, edad 33.5, réplica 8. Antes el número de escenario en la semilla era su posición en la lista (E28 llevaba 27), no su nombre. El formato de las carpetas no cambia (el Analytics lo lee). Comprobado con `--plan`: 3,977 corridas, semillas únicas.

**Equilibrio de renovables en el piloto 10 (sin tecnología, 20,000 días, comprobado en `capacidad_carga_*.csv`):** el mundo nunca llegó al equilibrio que el usuario espera. Los 90 parches renovables siguieron con más de 1 unidad durante toda la corrida. Se extrajeron de 14 a 64 unidades al día, contra un máximo de reposición de 90. La población (133 a 219) la limitó la fórmula de muerte y reproducción, no la comida. La capacidad de carga teórica bajó de 1,000 a 540-650 personas porque el costo de la Seguridad sigue subiendo aunque T esté fijo (en E17 F llegó a 2.0-2.7).
Estimado: en E28 la reposición máxima baja a 45 al día, cerca de la demanda observada (unas 33-43 al día). E28 es el escenario donde el equilibrio puede apretar.

**Consumo (`disminucion`), prueba de un año (edad 12, semilla 4201, comprobado):**
- Con 0.18 el gasto diario por persona fue de 0.323 (E1), 0.324 (E17) y 0.326 (E28). Con un umbral de Energía de unos 20, una persona en su umbral sin comer muere en unos 62 días.
- Muertes por hambre en ese año: 0 con 0.05; 1 (E1), 4 (E17) y 10 (E28) con 0.18. Las 15 fueron bebés de 0.4 a 1 año, probablemente fundadores de edad 0.
- Sugerencia: 0.18, pendiente de un piloto de 10 años, porque `disminucion` también cobra cada paso y el gasto por recibir regalos, y el primer efecto cae sobre los bebés.

**Corrección de la entrada (6) sobre el costo (comprobado en el código y en `parametros_simulacion` del piloto 10):** la línea base usa `TECNOLOGIA_MODO="tau"`, no el factor global F. Cada parche no renovable p tiene su propio τ_p (empieza en 1). Una unidad de Seguridad en p cuesta C0·τ_p, con C0 = 1. Cuando p se vacía, se rellena a su capacidad inicial, su era sube en 1 y τ_p ← τ_p·(1 + γ), con γ = X_nr ÷ Σ umbrales de Seguridad de los vivos (X_nr = unidades de no renovables extraídas el día anterior). T de un agente es el mayor τ que adoptó. El F global se queda en 1 en este modo. Lo dicho en (6) ("F se multiplica por unas 2.7 veces por cada vuelta del stock") describe el modo "F", que no es la línea base. En el piloto 10 el τ medio llegó a 2.0-2.3 en 20,000 días.

### 20261126 (8) — Piloto 11 (consumo 0.18), por qué se dejó la base 10, calibración del hambre en la tesis y costo por usar tecnología

**Comentarios del usuario (textuales):**
- Sobre el freno a la tecnología por costo: "Me encanta! Adoptarla como tal no necesariamente debe costar, usarla sí. Tiene su equivalente en la realidad: el mismo pedazo de tierra producirá más si, de una forma u otra, se le mete energía para modificar la humedad, la temperatura o la cantidad de luz que recibe"
- Sobre τ: "eso resulta en un costo de extracción de no renovables mucho menor que el modelo con base 10, ¿verdad? ¿Por qué lo cambiamos?"
- Sobre 0.18: "esto, con todo y las referencias debe quedar documentado, también en la tesis"
- Piloto: "Sí, lánzalo"

**Piloto 11 (`programas/utilidades_ofat/piloto_consumo_018.py`, carpeta `resultados_simulacion/11_piloto_consumo_018`):** edad 12, 3,650 días, 2 semillas por brazo (réplicas 91 y 92, semillas legibles): E1 con 0.05 (control), E1, E17 y E28 con 0.18. 8 corridas, cada una en su proceso, código congelado en `_codigo/`.

**Por qué se dejó la base 10 (del documento `docs/Diseno_Parches_Naturaleza_Tecnologia_20261009.md` y del handoff del 17 ago, puntos 23-33):** (1) 10^k era una constante elegida a mano, sin relación con el ritmo de extracción; el usuario prefirió un factor que saliera de la propia simulación (Kurzweil: la tecnología crece más rápido cuanto más rápido se explota). (2) Al decidir que la tecnología multiplica la comida con el mismo factor del costo, con 10^k la energía se inflaba sin control: con el F global del 10 oct las eras duraban unos 100 días y F llegaba a 5·10^15 en 10 años, y la población de 322 era un artefacto de esa energía inflada (11 oct). τ por parche con γ = X_nr ÷ Σ umbrales (11 oct) crece despacio. Sí: el costo hoy es mucho menor (τ medio 2.0-2.3 en 20,000 días contra 10, 100 y 1,000 en las eras 1 a 3 con base 10).

**Hallazgo (comprobado en el código, `_run_contadores`):** `disminucion` (δ_m) fija también el consumo diario de Seguridad (0.8·δ_m), Social (0.6·δ_m) y Estima (0.4·δ_m), por la proporción 5:4:3:2 de la pirámide con κ = 10. Con 0.18, todo el consumo sube 3.6 veces, no solo la Energía. Esto vale también para E30.

**Tesis (`main.tex`, tras el párrafo "1. Metabolismo"):** párrafo nuevo "Calibración del metabolismo con la supervivencia sin alimento" con Kottusch 2009, CAIN (huelga de 1981), Leiter y Marliss 1982 y Stewart y Fleming 1973 (datos verificados en PubMed: PMID 20069776, 7131684, 4803438; la página de CAIN responde). Entradas nuevas en `referencias.bib`. Las otras menciones de δ_m = 0.05 en la tesis no se cambiaron todavía: se cambian si el piloto 11 confirma 0.18. No se compiló la tesis.

**Costo por usar tecnología (propuesta, sin código):** un costo proporcional (k Energía por cada unidad extra) no frena: la ganancia neta T(1−k) sigue creciendo sin límite con T. Para que frene, el costo de cada unidad extra debe crecer más que la anterior (rendimientos decrecientes). Ejemplo: usar intensidad t ≤ T cuesta c·t², la ganancia neta t − c·t² es máxima en t = 1/(2c), techo que sale de la decisión del agente.

**Resultado del piloto 11 (comprobado, 8 de 8 corridas válidas, edad 12, 10 años, 2 semillas por brazo):**

| Brazo | Población final | Nacimientos | Muertes por hambre (todas menores de 12) | Renovables sacados al día |
|---|---|---|---|---|
| E1, consumo 0.05 | 57, 78 | 16, 31 | 0, 0 | 12.8, 18.6 |
| E1, consumo 0.18 | 37, 34 | 14, 21 | 2, 0 | 31.9, 33.6 |
| E17, consumo 0.18 | 7, 12 | 1, 1 | 9, 4 | 19.4, 20.9 |
| E28, consumo 0.18 | 2, 4 | 0, 0 | 20, 22 | 11.0, 11.6 |

Ningún mayor de 12 años murió de hambre. Del 75 al 89 % de los adultos estuvo, en promedio, por encima de su umbral de Energía. La comida del mundo sobró: se sacaron de 11 a 34 unidades al día contra una reposición máxima de 90 (45 en E28). Sin tecnología, con 0.18, la población va a la extinción porque casi no nacen bebés y los pocos niños mueren de hambre, no porque falte comida. Deducido, sin verificar: la caída de nacimientos viene de que la Seguridad, el Social y la Estima también se gastan 3.6 veces más rápido. Conclusión: 0.18 aplicado a todo `disminucion` no sirve como línea base. Propuesta: separar el gasto de Energía (calibrado a 60 días) del consumo de los otros tres satisfactores (que se quedaría en 0.05).

### 20261126 (9) — Repaso del Listado, otros familiares como red, mundo plano, E31-E32 y la causa del colapso del piloto 11

**Comentarios del usuario (textuales, los que deciden algo):**
- Punto 7: "La pueden obtener de ambos: de parches y de otras personas."
- Punto 9: "Se queda como está actualmente, sin límite, es el equivalente a los ultrarricos de la realidad. Documéntalo (no necesariamente en la tesis)"
- Punto 12: "podemos modicarlo para que queden en lugares opuestos del toroide. Si no, mantenlo como cuadrícula plana en vez de que sea un "semi-toroide""
- Puntos 22 y 23: "añadelo como escenario y elimina este pendiente"
- Otros familiares en la Estima y en el término de familia: "Añadelo"
- Separar el gasto de Energía: "No, porque implica añadir más constantes." y "El 0.18 aplica solo para la energía, el resto de los satisfactores debe disminuir en la proporcion que ya teníamos definida antes (5:4:3:2, creo)"
- "Y si usamos gamma como exponente en vez de usarlo como producto?"

**Punto 9, decisión documentada:** la protección por estar por encima de la referencia de tu grupo de edad no tiene tope, a propósito. Representa a los muy ricos: quien acumula mucho más que sus pares queda casi a salvo del riesgo relativo de morir.

**Punto 7 (leído en el código):** un adulto que busca Energía ya evalúa juntos los parches renovables y a las personas con más de 20 de Energía, y va al que le conviene más. Lo que recibe de otra persona es una transferencia según el vínculo, no una compra (solo la Seguridad se compra). Sin cambio.

**Simulador, interruptores nuevos (los dos True en la línea base):**
- `OTROS_FAMILIARES_RED`: abuelo, tíos, primos, nietos y sobrinos (`_otros_familiares_vivos`) cuentan como red en la Estima de un encuentro y se suman en `_contar_familia_viva`, que alimenta el término de familia de muerte y reproducción y su referencia.
- `MUNDO_PLANO`: la cuadrícula de Mesa era un toro (bordes unidos) para la densidad local, el umbral de hacinamiento y el paso al azar, pero el movimiento hacia un destino y las distancias eran planos. Con True nada cruza los bordes. La densidad de una celda cerca del borde se divide solo entre la parte de su ventana que cae dentro del mundo (en una esquina, 16 de 49 celdas).

**Comprobado:** con los dos interruptores en False, 119 de 119 archivos idénticos a la copia del piloto 11 (4 corridas de 2 años, edades 12 y 55). Con todo encendido, un año de E1, E31 y E32 corre sin errores y los parámetros quedan registrados.

**Lanzador y tabla:** E31 `EXTRACCION_COOPERATIVA=False` (punto 22) y E32 `DENSITY_SPEED_REDUCTION_MAX=1.0` (punto 23: E11 ya apagaba la resta de Seguridad y Social por hacinamiento, faltaba el freno a la velocidad). Total 4,247 corridas (comprobado con `--plan`, semillas únicas). Nota: la extracción cooperativa casi no ocurre al principio (1 vez en el primer año de la prueba) y en 20,000 días ocurre unas 5,700-9,600 veces (piloto 10).

**Causa del colapso del piloto 11 (comprobado en `embudo_reproduccion` y en el código):** las personas sí ganan el sorteo de reproducción (186 veces en E17), pero el parto falla porque la dote no alcanza: el primer hijo necesita al menos 10 de Energía de dote, o sea 20 por encima del umbral. El excedente medio de los adultos fue 13.8-18.8 con 0.05, 11.5-14.8 en E1 con 0.18, 5.1-5.2 en E17 y 1.9-2.0 en E28. La comida del mundo sobraba, pero cada persona solo junta comida hasta poco más de su umbral. Corrige la explicación anterior (que culpaba al consumo de Seguridad, Social y Estima sin verificarlo).

**Exponente de γ (medido en el piloto 10):** cada parche no renovable se vació unas 185-267 veces en 20,000 días y τ medio llegó a 2.2-2.8, así que γ por vaciado vale en promedio unos 0.004. Con τ ← τ^(1+γ), como τ empieza en 1, se quedaría en 1 para siempre. Con la base 10 por era, el costo llegaría a 10^200.

**Punto 16 (comprobado en una semilla, edad 12):** al menos 52 de los 100 fundadores empiezan con edad 0. La reasignación de padres arregló las edades de los padres, no esta estructura de edades.

### 20261126 (10) — Consumo 0.18 en proporción 5:4:3:2, sin reproducibilidad, E17 en las largas y carpeta nueva del lote

**Comentarios del usuario (textuales):**
- Regla del hambre: "Deben disminuir en la proporción de la pirámide de maslow: las necesidades fisiológicas ocupan 5 unidades mientras que las de seguridad ocupan 4 unidades y así sucesivamente. En esa misma proporción debe disminuir por metabolismo los niveles de los satisfactores respecto del valor de "disminución""
- Corridas largas con E17: "De acuerdo"
- Elección de ruta: "la alternativa es multiplicar la cantidad de cada satisfactor utilizando las proporciones de la pirámide, así todo quedaría en unidades de energía"
- Toroide: "En la tesis dice "toroidal", considera su revisión en los pendientes"
- Interruptores: "no me parece neceario un interruptor, el mundo debe ser plano" y "esto es para todos los escenarios, no necesitamos un interruptor, dejalo para ya no moverle al código"
- Edades iniciales: "Acabo de pensar que quizá la mediana es más correcta que la media en éste punto. Qué piensas?"
- Reproducibilidad: "no, quita estos, cada vez que corres un piloto salen exactamente los mismos datos, no tiene sentido añadir las de reproducibilidad"
- P6: "Entonces, borra el pendiente de la correción del simulador y anota el pendiente de la reescritura"

**Lanzador (`OFAT_lanzador_1547.py`):**
- Línea base con `disminucion=0.18`. Energía baja 0.18 al día y, por la escala de la pirámide ya existente (κ = 10), Seguridad 0.144, Social 0.108 y Estima 0.072: proporción 5:4:3:2. Es la configuración del piloto 11.
- E30 pasa a `disminucion=0.05` (el consumo anterior).
- Corridas largas: E1, E7 y E17, 10 cada uno (30).
- Se quita el bloque D de reproducibilidad (42 corridas).
- Total 4,215 (comprobado con `--plan`, semillas únicas).
- Carpeta de salida nueva `resultados_simulacion/20_OFAT_lote_nuevo`. El lanzador apuntaba todavía a la carpeta 06 del lote anterior y, como la reanudación omite toda carpeta con `resultado.json`, se habría saltado corridas que existieran ahí.
- Los interruptores `OTROS_FAMILIARES_RED` y `MUNDO_PLANO` se quedan en el código (True en todos los escenarios) para no mover más el código.

**Por qué el paquete de renovables no da excedente para la dote (leído en el código):** una persona solo sale a buscar Energía cuando está por debajo de su umbral (o ahorra para comprar Seguridad). Cada extracción le da un paquete de hasta `energiaminima` = 10 unidades por T. Con T = 1 (E17), llega a lo mucho unos 10 por encima del umbral, menos lo que gasta caminando, y el primer hijo necesita 20. Con tecnología (T > 1) el paquete rinde 10·T y sí alcanza.

### 20261127 (1) — Cuatro cambios de la línea base: ahorro para el parto, edades simétricas, ruta en equivalentes de Energía y tecnología que gasta Seguridad

**Comentarios del usuario (textuales):**
- "1. La dote sin tecnología. Probemos, me parece que debe ser parte de la línea base, pues implicaría dos modificaciones para un solo escenario."
- "2. De acuerdo." (edades iniciales simétricas)
- "3. De acuerdo." (ruta en equivalentes de Energía)
- "4. (c) Recomendada: que usar tecnología gaste Seguridad."

**Simulador (`20261015_MaslowSimulacion_optimizado.py`), sin interruptores nuevos (son línea base en todos los escenarios):**
1. **Ahorro para el parto.** Si gana el sorteo de reproducción y la dote no alcanza, el agente enciende `_ahorro_parto`. Mientras esté encendido y su Energía sea menor que umbral + (hijos + 2) × `energiaminima` (lo que pide la dote del siguiente hijo), su necesidad activa es Energía (`_meta_energia_parto`, antes del bloque de Seguridad en `_identificar_necesidad_activa`), y en extracción por unidad el déficit se mide contra esa meta. Se apaga al poder pagar, al nacer el hijo o al salir de la edad reproductiva (55 años) o del cupo de crías. Misma lógica que el ahorro dirigido de Seguridad; sin constante nueva. Contador `model._ahorro_parto_ticks`.
2. **Edades iniciales.** `generar_edades_ajustadas` sortea de forma pareja entre objetivo − a y objetivo + a, con a = min(objetivo, 99 − objetivo): 0-24 (12), 0-67 (33.5), 11-99 (55). Media = mediana. Antes: 0-99 desplazado y recortado en 0, con unos 52 de 100 fundadores en edad 0 para el objetivo 12.
3. **Elección de ruta, etapa 2.** Ganancia neta en equivalentes de Energía: peso × beneficio absoluto del destino + recursos del trayecto (renovables × 1, no renovables × 0.08κ) − costo del camino (cada satisfactor gastado × su peso). Pesos de la pirámide: Energía 1, Seguridad 0.08κ, Social 0.06κ, Estima 0.04κ (con κ = 10, 5:4:3:2). La etapa 1 (cociente beneficio ÷ costo) solo preselecciona los 3 finalistas. La rama de Seguridad por costo total (`ELECCION_COSTO_TOTAL`) no cambia.
4. **Tecnología que gasta Seguridad.** `_T_usable()`: extraer renovable con tecnología t cuesta t − 1 unidades de Seguridad propia; quien no tiene esa Seguridad usa t = 1 + su Seguridad. La extracción cooperativa del mismo día usa la t ya pagada (`_t_ultimo`), sin cobrar otra vez. El beneficio de un parche renovable en la elección de destino descuenta ese costo (× 0.08κ). Contador `model._seguridad_por_tecnologia`. E17 (T = 1) no paga nada.

Copia del simulador anterior a estos cambios en el scratchpad de la sesión (`sim_antes_20261127.py`). Compila. Carpeta del lote renombrada a `20_OFAT_lote_nuevo` para no repetir el número del piloto 12 (`12_piloto_cambios_listado`).

**Piloto 12 (`resultados_simulacion/12_piloto_cambios_listado`, 8 de 8 corridas válidas, 10 años, consumo 0.18; mismas semillas que el piloto 11).** Comprobado:

| Brazo | Población final (P11 → P12) | Nacimientos (P11 → P12) | Muertes por hambre (P11 → P12) |
|---|---|---|---|
| E1 edad 12 | 37, 34 → 40, 26 | 14, 21 → 37, 32 | 2, 0 → 3, 5 |
| E17 edad 12 | 7, 12 → 25, 28 | 1, 1 → 9, 5 | 9, 4 → 9, 4 |
| E28 edad 12 | 2, 4 → 0, 4 | 0, 0 → 1, 2 | 20, 22 → 65, 60 |
| E1 edad 55 (nuevo) | 13, 14 | 24, 27 | 11, 16 |

- Los nacimientos suben en todos los brazos: el ahorro para el parto funciona.
- En E28 (mitad de renovables, sin tecnología) ahora mueren de hambre adultos jóvenes (34 por corrida, de 12 a 25 años) y la Seguridad mediana de los adultos es 0. En el piloto 11 morían solo bebés, porque la mitad de los fundadores empezaba en edad 0. Hay escasez real.
- En E1 con edad 55, los que mueren de hambre son sobre todo viejos (mediana de unos 85 años).
- Los cuatro cambios se probaron juntos: no se puede atribuir cada efecto a un cambio.
- T medio a los 10 años en E1: 3.6-3.8 (piloto 11: 2.6-2.8). En 10 años el costo en Seguridad no frenó a T.

**Piloto 13** (`13_piloto_20000_cambios_listado`): E1 y E17, edad 12, réplicas 91 y 92, 20,000 días, para ver el freno a la tecnología a largo plazo. Lanzado el 27 nov. Carpeta del lote renombrada a `20_OFAT_lote_nuevo`.

### 20261127 (2) — Pilotos 13 a 16: la línea base con 0.18 en proporción 5:4:3:2 se extingue en 30-45 años

**Piloto 13** (E1 y E17, edad 12, 20,000 días, réplicas 91 y 92). Comprobado: las 4 corridas se extinguen (población final 0). Población a los 10 años: 25-33. Casi sin muertes de hambre (1-5 por corrida); mueren por la probabilidad de muerte, adultos de 25 a 40 años. En 10 años solo 32-34 de unos 300 sorteos ganados terminaron en parto en E1 (8-9 en E17).

**Corrección del ahorro para el parto** (causa encontrada al leer el código): el ahorro se apagaba al alcanzar la meta y el excedente se gastaba antes del siguiente sorteo ganado. Ahora se apaga solo al nacer el hijo o al salir de la edad reproductiva.

**Piloto 14** (atribución, E1, 20,000 días). Código de antes de los cuatro cambios con 0.18: 25-28 personas a los 10 años y solo 5-9 nacimientos; al final 1 y 32. Código nuevo con 0.05: la población crece (86-103 hacia el año 13). Conclusión: lo que despuebla es el consumo 0.18 en proporción 5:4:3:2, no los cuatro cambios.

**Piloto 15** (piloto 13 repetido con el ahorro corregido). Los partos en 10 años suben (E1 71-80, E17 35-40), pero las 4 corridas se extinguen igual, entre los días 10,400 y 16,890 (28 a 46 años).

**Piloto 16** (diagnóstico, 10 años): Energía 0.18 y Seguridad, Social y Estima como antes (0.04, 0.03, 0.02, escala de la pirámide 2.78). A los 10 años E1 tiene 50 personas (contra 27-28 en el piloto 15) y E17 36-46 (contra 12-13), con menos muertes (104-118 contra 123-153) y más muertes de hambre en E17 (29-39). El desgaste rápido de Seguridad, Social y Estima explica buena parte de la despoblación. Ese desgaste no está calibrado con ningún dato: solo la Energía lo está.

Nota: en la ruta, los pesos de la pirámide salen hoy de la escala κ (0.08κ, 0.06κ, 0.04κ). Si κ cambia, habría que fijarlos en 0.8, 0.6 y 0.4 para que sigan siendo 5:4:3:2.

### 20261127 (3) — Trabajo futuro decidido, herencia de umbrales (E33) y la regla del consumo queda en 0.18 proporcional

**Comentarios del usuario (textuales):**
- "1. Cultivo de parches renovables. Recomendación aceptada." (trabajo futuro, con la justificación corregida)
- "2. Sustitución tecnológica de los recursos no renovables. De facto es lo que ya tenemos al rellenarse los parches con recursos no renovables de mayor costo. Quitemos este punto."
- "3. Herencia de umbrales de padres a hijos. Uffffffff! Sí. No le veo problema, simplemente se copia el umbral del padre al hijo sin variación y listo. El ahorro para parto, cuando aplique, debiera considerar esos nuevos umbrales. Esto sí debiera tener un interruptor que esté encendido para la línea base."
- "4. Se queda para trabajo futuro." (geografía) y "5. Se queda para trabajo futuro." (datos reales)
- "Supervivencia a largo plazo, la corremos al final de los lotes con el código congelado de la línea base mientras trabajo en la redacción de la tesis."
- "regla del consumo diario, el 0.18 de energía debe aplicarse al resto de los satisfactores en la proporción piramidal, cómo cambia ésto el comportamiento de la simulación?"

**Regla del consumo:** se queda como está (0.18 de Energía; 0.144, 0.108 y 0.072 de los otros tres, κ = 10). Los pesos de la ruta (0.8, 0.6, 0.4) siguen saliendo de κ = 10 sin cambio.

**Mecanismo medido (pilotos 15 y 16, E1, años 1 a 10):** con 0.18 en los cuatro, cada persona gasta 0.378 de Energía al día en conseguir Seguridad, contra 0.106 con 0.18 solo en Energía (3.6 veces más). El término de Seguridad de la fórmula de muerte (logaritmo de la Seguridad propia entre la de referencia) promedia −1.82 contra −0.68, y los de Social y Estima bajan de 1.33 a 0.65 y de 1.41 a 0.99. Resultado: más muertes por la probabilidad de muerte, menos Energía libre para la dote y extinción en 28 a 46 años sin hambre.

**Simulador:** `HERENCIA_UMBRALES` (True en la línea base). Al nacer, el hijo copia los cuatro umbrales actuales del progenitor que lo pare, sin variación, y se recalcula su estado de cruces de umbral. El ahorro para el parto usa el umbral de Energía propio de cada quien, así que el de un hijo ya es el heredado. E33 la apaga. Lanzador: bloque L, total 4,350 (comprobado con `--plan`, semillas únicas).

**Piloto 17** (`17_piloto_herencia_umbrales`, 10 años, edad 12, réplicas 91 y 92; 6 de 6 válidas). E1 (con herencia): población final 21 y 24, nacimientos 64 y 74, umbral de Energía medio final 26.6-27.0. E33 (sin herencia): 33 y 26, 85 y 82, 24.2. E17: 8 y 9. La herencia sube los umbrales y baja un poco los nacimientos y la población a 10 años.

**Piloto 14 terminado (brazo código nuevo con 0.05, sin herencia de umbrales, 20,000 días).** Comprobado: la población sobrevive los 55 años. Final 68 y 78, máximo 185 y 208, 471 y 499 nacimientos, 37 y 41 muertes de hambre. Población cada 10 años: 70, 92, 135, 130, 93 y 85, 120, 192, 135, 83 (sube unos 30 años y luego baja). T medio final 12.8 y 11.5: el costo en Seguridad no impidió que la tecnología creciera. Confirma que la extinción de los pilotos 13 y 15 viene del consumo 0.18 proporcional y no de los cuatro cambios.

### 20261127 (4) — Brazos de amistad E34 y E35, gracia fija de 365 días y piloto 18

**Comentarios del usuario (textuales):**
- "Abunda sobre 3. Amistad"
- "Los dos escenarios propuestos: sí a todo"

**Escenarios nuevos (bloque M del lanzador, 270 corridas; total 4,620, comprobado con `--plan`, semillas únicas):**
- E34: `AMISTAD_OLVIDO_TIPO="fijo"`. La amistad se pierde tras 365 días sin reencuentro, en vez de por el percentil 10 de la frecuencia de contacto de la población.
- E35: `CUPO_AMISTAD_ACTIVO=False`. Sin límite de amigos (Dunbar por deciles de contactos); las amistades solo se pierden por olvido.
Con E23 (formación con umbral fijo) quedan probados como brazos experimentales los tres criterios de la amistad que la tesis tenía como trabajo futuro.

**Simulador:** periodo de gracia de la amistad fijo en 365 días (`AMISTAD_GRACIA_TICKS=365`, `AMISTAD_GRACIA_FRAC=0.0`). Antes era max(90, 0.10 × MAX_TICKS): 365 días en las corridas de 10 años y 2,000 en las de 20,000 días, de modo que la misma regla actuaba distinto según la duración de la corrida. Los valores por omisión de `__init__` leen ahora `DEFAULT_PARAMS`.

**Piloto 18** (`18_piloto_amistad`, 10 años, edad 12, réplicas 91 y 92; 6 de 6 válidas):
- E1 sale idéntico byte a byte al E1 del piloto 17 (`datos_simulacion` igual en las dos semillas): el cambio de la gracia no mueve las corridas de 10 años, como se esperaba. Los parámetros registrados muestran gracia 365 y fracción 0.
- E1: población final 21 y 24, nacimientos 64 y 74; mediana de amigos de los adultos entre 8 y 12 a lo largo de la corrida.
- E34: población 28 y 26, nacimientos 75 y 72; mediana de amigos de los adultos sube hasta 20-24 entre los años 3 y 5 y baja a 7.5-11 al final.
- E35: población 17 y 23, nacimientos 61 y 71; mediana de amigos casi igual a E1 (8 a 12).
- Lectura provisional (2 semillas, y semillas distintas por escenario): el número de amigos lo frena sobre todo el olvido, no el límite. Coincide con la prueba anterior de 4 años en la que el límite "no cambió nada".

### 20261127 (5) — Revisión de congruencia del código; el lote de la carpeta 20 se detuvo

**Comentarios del usuario (textuales):**
- "Pero antes, revisa con detenimiento y meticulosidad la congruencia y consistencia del código"
- "1. En todos los demás lugares del código, Social y Estima tienen tope de 100:  ningún satisfactor debe tener límite en los agentes."
- "2. Propuesta aceptada" (recalcular el estado de umbrales del recién nacido después de la dote)
- "3. Propuesta aceptada" (valores por omisión iguales a la línea base)
- "4. Propuesta aceptada" (textos viejos)
- "5. De acuerdo" (la capacidad de carga reportada usa la tecnología completa; se aclara en la tesis)

**Revisión:** los 662 renglones del simulador cambiados desde el commit 212e413, los 30 parámetros del lanzador contra lo que lee el simulador y los datos del piloto 18. Lo nuevo (ahorro para el parto, herencia, tecnología que gasta Seguridad, ruta en equivalentes de Energía, edades simétricas, amistad) quedó congruente.

**Lote detenido:** `20_OFAT_lote_nuevo` con unas 113 corridas del código anterior; se conserva, no se borró. El lanzador apunta ahora a `21_OFAT_lote_nuevo`.

**Cambios en el simulador:**
1. Sin tope de 100 en Social ni en Estima (siete lugares: encuentro, Estima del encuentro, cruce de umbral y bono del donador). Quedan los pisos en 0. El diccionario `necesidades` (solo de reporte) conserva su tope.
2. El estado arriba/abajo de los umbrales del recién nacido se recalcula siempre después de la dote (antes solo con herencia).
3. Valores por omisión iguales a la línea base del lote: KillSwitch False, disminucion 0.18, REGLA_PARTO "dote", COETANEIDAD_MODO "bandas_suavizadas", FIX_AE y FIX_AF True, MAX_TICKS 3650, edad_objetivo 33.5; firma de MaslowModel con ConcentratedResources False y normalización por percentiles.
4. Textos viejos corregidos (comentario del consumo, de la velocidad, descripción registrada de la escala de consumo, comentario de E30 en el lanzador, E9 en la tabla).

**Piloto 19** (`19_piloto_congruencia`, E1, E33 y E15, edad 12, réplicas 91 y 92; 6 de 6 válidas). Sin el tope, Social y Estima crecen sin parar: la mediana de Social pasa de 156 al año 1 a 1,452 al año 10, y la de Estima de 80 a 954 (con tope: 66-99 y 97). Lo ganado en los encuentros (1 a 2 unidades por encuentro, varios al día) supera con mucho el consumo diario (0.108 y 0.072). El tope era el regulador de esas dos necesidades. E1: población final 36 y 28 (antes 21 y 24), nacimientos 79 y 61 (antes 64 y 74). Pendiente: decisión del usuario sobre el tope antes de relanzar.

### 20261128 (6) Social y Estima sin tope: rediseño del intercambio (en discusión, sin cambios en el código)

**Comentarios del usuario (textuales):**
- "Entiendo que, según Maslow, ninguna necesidad está topada. El problema está, probablemente, en la cantidad intercambiada, que debiera ser proporcional a la proporción de la pirámide."
- "Por otra parte, los signos en intercambios de familiares y amigos actualmente son siempre positivos y también debieran ser aleatorios para garantizar el balance. La construcción de amistad y la búsqueda de social y estima deben considerar una memoria de las veces que la contraparte tuvo intercambios positivos para el receptor (de todos los satisfactores) para definir el tamaño del siguiente intercambio de social o estima. Así, el agente que busca social o estima puede usar esa memoria y la historia que contiene para estimar la cantidad que probablemente intercambiará. Es decir, los agentes deben buscar intercambio de social y estima evaluando a los otros agentes tienen mayor probabilidad de entregar social o estima con signo positivo."
- "En las siguiente respuestas, tratemos solo este punto, hasta nuevo aviso"

**Medido en el piloto 19 (E1, réplicas 91 y 92, sin tope):** cada persona recibe de 0.25 a 0.68 encuentros al día; gana de 0.34 a 0.99 de Social al día (consumo 0.108) y de 0.15 a 0.47 de Estima neta al día (consumo 0.072). Cada encuentro da 1.42 a 1.44 de Social en promedio. Solo 399 y 499 de unos 74,000 y 66,000 viajes buscaban Social o Estima: casi todo lo ganado llega como efecto de los viajes por Energía y Seguridad.

**Propuesta en discusión:** tamaño proporcional a la pirámide (Social 0.6 y Estima 0.4 de lo que se mueve de Energía), signo aleatorio para todos (también familia y amigos, y también en Social), memoria por pareja de los intercambios positivos de los cuatro satisfactores, probabilidad de signo positivo por reciprocidad (Laplace: (positivos + 1) / (total + 2)), elección de pareja por valor esperado según la memoria y amistad contada solo con encuentros positivos. Pendiente: aprobación del usuario y piloto.

**Comentario del usuario (textual, 28 nov):** "Me parece que social y estima no deben intercambiarse solo por encontrarse en la ruta, deben intercambiarse cuando los agentes estén "haciéndolo algo" en exactamente el mismo parche, es decir, cuando estén teniendo "encuentros sociales" ya sea extrayendo de un parche o intercambiando intencionalmente un satisfactor. Que piensas?"

**Medido en el piloto 19 (E1, réplicas 91 y 92):** unas 15,600 interacciones de paso por réplica (encuentros en la ruta). De 49,509 y 42,649 viajes completados a otra persona por Energía o Seguridad, solo 22,143 y 19,528 movieron algo (los demás dieron Social y Estima sin intercambio). Extracción en grupo: 868 y 941 eventos con 13.4 y 14.9 personas en promedio (máximo 29); si cada pareja intercambiara serían 101,282 y 132,983 encuentros, más que todos los actuales. Hoy la interacción con el destino ocurre a distancia de 1.5 o menos (celda vecina), no en la misma celda.

**Comentario del usuario (textual, 28 nov):** "Además, aún con la memoria, debe continuar existiendo la posibilidad de que un encuentro entre amigos o con agentes de mayoría de intercambios positivos resulte en un encuentro con resultados negativos. Me explique?"

**Comentario del usuario (textual, 28 nov):** "- "solo los últimos 100 intercambios." se justifica también con Dunbar? Antes de proceder, presenta sintéticamente la propuesta"
Respuesta: Dunbar justifica que la memoria sea limitada (principio, como ya lo usa la tesis en la sección "El Número de Dunbar"), no el número 100 (Dunbar habla de personas, unas 150, no de intercambios). El 100 se justifica por ser la misma ventana MAX_CONTACTOS que ya usa el modelo.

**Comentario del usuario (textual, 28 nov):** "El 100 es un valor impuesto de forma arbitraria. Preferiría que esa arbitrariedad fuese sobre el ritmo de crecimiento de esa memoria con la edad del agente, es decir entre mayor es la edad del agente más memorias tiene para guardar. Quizá la memoria deba crecer con al ritmo del crecimiento de necesidades o al ritmo de disminución, comenzando en cero al nacer. Qué piensas?"
Respuesta propuesta: memoria sin límite que empieza vacía al nacer (crece con lo vivido) y en la que cada recuerdo pierde peso al ritmo NeedsGrowthFactor (0.0001 por día, el mismo con que crecen los umbrales y baja la velocidad desde los 33.5 años); vida media de un recuerdo de unos 19 años. Ningún número nuevo.

**Comentario del usuario (textual, 28 nov):** "Social debe resultar de interacciones (cómo ya las definimos) con cualquier agente. Estima solo de las interacciones (ya definidas) con los amigos, para estos efectos, un familiar también puede ser amigo. Está así?"
Respuesta: no del todo. Hoy la Estima también sale de encuentros con desconocidos (volado 50/50) y del bono por regalar a cualquier menor. Propuesta: Estima de encuentros solo con amigos y familiares (signo por reciprocidad); bono del donador en Estima solo si el menor es amigo o familiar; el bono por cruzar un umbral (logro) se queda.

**Comentario del usuario (textual, 28 nov):** "La memoria inicial del agente debe estar ocupada por su padre (o padres, hasta el momento toda la programación ha considerado un solo padre y debe estar considerada la opción de dos). Y sí crece con needsgrowthfactor y se desgasta con disminución? Muéstra la propuesta sintéticamente"
Respuesta: memoria inicial = la dote recibida de cada progenitor (y el progenitor recuerda el nacimiento), con una lista de progenitores que admite dos (hoy ReproduccionSexual=False en el lote; con True la pareja ya recibe al hijo en sus `children`, pero el hijo solo registra un `parent`). Desgaste a ritmo de disminución (0.18 por día) desaconsejado: vida media de 3.5 días, menor que el intervalo entre reencuentros con un amigo; capacidad que crece con NeedsGrowthFactor desde 1 recuerdo da 1.4 recuerdos a los 10 años y 3 a los 30. Se propone memoria sin tope que se desvanece a NeedsGrowthFactor (vida media de 19 años).

**Comentario del usuario (textual, 28 nov):** "1. El primer amigo siempre debe ser el padre, o los padres según el caso. Los demás familiares deben serlo si resultan como resultado de la regla. 2. De acuerdo. No me queda claro a qué ritmo crece la memoria. Muéstrame la propuesta de forma sintética"
Respuesta: el progenitor (o los dos) es amigo desde el nacimiento, en ambos sentidos, y después sigue las reglas de amistad como cualquiera; hermanos y otros familiares solo si la regla los vuelve amigos. La memoria crece un recuerdo por cada intercambio vivido (ritmo propio de cada agente, sin número impuesto); NeedsGrowthFactor solo desvanece.

**Comentarios del usuario (textuales, 28 nov):**
- "Huérfanos de nacimiento y fundadores: empiezan sin amigos. Creo que todos deben asignarse al inicio de la simulación, cómo se asignan padres. A qué te refieres con huérfanos de nacimiento?"
- ""el bono por regalar a un menor da Estima solo si el menor es amigo" regalar siempre debe dar estima al donador"
- "8. Reciprocidad da la probabilidad del signo del intercambio?"
- "Creo que necesitamos escenarios para medir el impacto de variar el tamaño de NeedsGrowthFactor"
Respuesta: "huérfano de nacimiento" no ocurre con la dote (el progenitor no muere por el parto); sí hay fundadores menores sin padre posible (regla "factible") y fundadores adultos sin padre. Propuesta: primer amigo de cada fundador sin padre = un fundador de su misma banda de edad, al azar y recíproco. Regalar a un menor da Estima siempre (como logro). Reciprocidad = probabilidad de signo positivo. Escenarios propuestos: E36 (memoria sin desgaste), E37 (desgaste de memoria 0.001), E38 (NeedsGrowthFactor 0.00001); E8 y E9 se quedan.

**Comentarios del usuario (textuales, 28 nov):**
- "quien regala cualquier cosa a cualquier persona (menor o mayor de edad) gana social y estima; esto debe considerarse en la evaluación de destinos para obtener estima."
- "mover solo el efecto en la memoria es asignarle un nuevo parámetro arbitrario. Hazlo como pido aunque el efecto se diluya."
- "revisa y ajusta lo necesario para que el código funcione correctamente y según las reglas en caso de que se active la reproducción sexual"

**Implementado en el simulador (28 nov):**
1. Memoria por agente (`memoria`: buenos, total y tick por persona), que se desgasta ×(1 + NeedsGrowthFactor)^-días. Recibir Energía o Seguridad (regalo, compra, venta cobrada) se anota como bueno; Social o Estima con signo − como malo; el despojo del KillSwitch como malo.
2. Reciprocidad: lo que A da a B sale bueno con probabilidad (buenos + 1) / (total + 2) según la memoria de A sobre B.
3. Encuentro social (`_encuentro_social`) solo si hubo intercambio real en la misma celda (o el viaje era por Social o Estima) y en la extracción del mismo parche el mismo día (uno por persona y día, con quien la memoria marca como mejor; también en E31). Social con cualquiera (0.06·κ × factor × energiaminima con signo); Estima solo entre amigos (0.04·κ × ...). Se quitan los encuentros sociales de paso en la ruta.
4. Intercambios con otra persona en la misma celda (antes la celda vecina).
5. Corrección de dirección: quien busca Energía la recibe de la otra persona (excedente sobre su umbral y su meta de ahorro, hasta lo que le falta). KillSwitch: toma todo lo que le falta y la otra persona puede quedar en cero (se marca a ella como drenada).
6. Quien busca Social o Estima regala lo que le sobra y la otra persona necesita (Energía y Seguridad, a lo más factor × energiaminima de cada una). El bono del donador (cantidad × factor en Social y Estima) vale para cualquier receptor, no solo menores.
7. Evaluación de destinos para Social y Estima: (2p − 1) × tamaño según la memoria propia, más el bono por regalar; sustituye los valores fijos 5 y 10, los multiplicadores por parentesco y el descuento a la mitad. Sin nada que esperar, desempata la cercanía.
8. Amistad: contactos solo de encuentros sociales en la misma celda, y cada quien anota el contacto solo si lo recibido fue bueno.
9. Primer amigo: el progenitor (o los dos) al nacer, con un recuerdo bueno en cada lado. Fundadores: el progenitor asignado; quienes quedan sin amigo se emparejan al azar (antes solo los adultos sin hijos). Luego, reglas normales de amistad.
10. Reproducción con pareja (ReproduccionSexual, apagada en el lote): pareja en la misma celda, de 12 a 55 años, sin pasar MaxCrias, que no sea progenitor, hijo ni hermano y que pueda pagar su dote; la elige la memoria. Cada progenitor paga su dote y recibe la recompensa; el hijo registra los dos progenitores (`padres`), umbrales heredados como promedio, generación máxima + 1, hermanos por los dos lados. Las 49 lecturas de `parent` pasan por `padres`. Valor por omisión unificado en False.
11. Lanzador: E36 (NeedsGrowthFactor 0.00001) en el bloque B; el lote suma 4,755.

**Piloto 20** (`20_piloto_memoria`, E1 réplicas 91 y 92, E2, E36 y E1 con reproducción sexual; 10 años; 5 de 5 válidas). La población se derrumba: E1 termina con 4 y 5 personas (piloto 17 con tope: 21 y 24; piloto 19 sin tope: 36 y 28); nacimientos 22 y 17 (antes 64 y 74). Social mediana casi siempre 0, amigos medianos 2 a 3 (antes 8 a 10). Muertes por hambre en dos años: 20 y 16 (antes 7 y 8). E1 con reproducción sexual: 0 nacimientos (19 fallos "sin_pareja": nunca hubo pareja en la misma celda con dote).
**Descomposición** (copias modificadas del código del piloto en el directorio temporal, mismas semillas): volver a la celda vecina baja el hambre a 1 muerte pero no los nacimientos (21 y 29); contar contactos como antes devuelve 7 a 10 amigos pero no la población; Social siempre positivo y quitar el costo de Social al moverse tampoco. Las tres relajaciones juntas (celda vecina, contactos de antes y Social positivo) dan 39 y 54 nacimientos y 5 y 10 personas al final: siguen debajo de los pilotos 17 y 19. La causa restante no está identificada. Después del piloto se corrigió además que un menor que recibe un regalo al llegar tenga su encuentro social.

**Comentarios del usuario (textuales, 28 nov):**
- "1. Perseguir a alguien, ¿para que? Si es para intercambiar estima, puede aplicar en el radio del esquema previo."
- "2. Y si usamos el valor total de social y estima para definir a los amigos, en vez de solo quien haya tenido contactos positivos?"
- "3. Caminar no debe consumir social ni estima ni seguridad, solo energía. El consumo metabólico sí disminuye los cuatro satisfactores. Está así? Revisa la causa que indicas."

**Cambios:** (1) viajes por Social o Estima intercambian en la celda propia o vecina (1.5); Energía y Seguridad siguen en la misma celda; los contactos de amistad vuelven a contar la celda vecina (con encuentro social ese día). (3) COSTO_MOVIMIENTO_VECTORIAL pasa a False por omisión (caminar solo gasta Energía; desde el 30 jul gastaba los cuatro) y la ruta se evalúa solo con la Energía del paso (antes 2.16 equivalentes por celda). El consumo metabólico sigue gastando los cuatro.

**Causa revisada (comprobado con terminos_formula, primeros 3 años, réplica 91):** la suma de los términos de protección de la fórmula de muerte (los mismos de la de reproducción) fue 2.47 con tope (piloto 17), 4.02 sin tope (piloto 19) y 0.46 con el diseño nuevo (piloto 20). Los términos de Social (0.91 / 1.76 / 0.57) y de amistad (1.97 / 1.98 / 0.30) explican casi toda la caída. Cada término es log(valor propio / referencia), con la referencia más fácil de tres medianas (fundadores al inicio, población actual y generación anterior, por banda de edad).

**Prueba (copias en el directorio temporal, E1 réplicas 91 y 92, 10 años):** A = cambios (1) y (3): población final 13 y 14, nacimientos 31 y 46, hambre 24 y 17, protección -0.21 y 0.18. B = A con radio 1.5 también para Energía y Seguridad: población final 27 y 26, nacimientos 57 y 47, hambre 8 y 6, protección 1.59 y 0.73. En B, Social mediana sube de unos 20 a 360-509 en 10 años y Estima de 80 a 520-680 (siguen creciendo, más despacio que sin tope); amigos medianos 1 a 3.

**Comentarios del usuario (textuales, 28 nov, después):**
- "1. El radio amerita  su propio OFAT!"
- "Olvida el asunto del tope. No usaremos tope para el nivel de satisfacción de cada agente."

**Cambios:** parámetro nuevo `RADIO_INTERCAMBIO` (línea base 1.5 = celda propia y las 8 vecinas). Un solo radio para todo intercambio entre dos personas (Energía, Seguridad, Social y Estima) y para decidir quiénes están "juntos" en el barrido de contactos de amistad. La extracción de un parche y la búsqueda de pareja (ReproduccionSexual) siguen en la misma celda. Escenarios nuevos en el bloque N del lanzador: E37 (`RADIO_INTERCAMBIO=0`, exactamente la misma celda) y E38 (`RADIO_INTERCAMBIO=3.0`, dos celdas a la redonda). El lote suma 37 × 135 + 30 = 5,025 (comprobado con `--plan`). Se corrigió además el valor por omisión mostrado de COSTO_MOVIMIENTO_VECTORIAL en los registros de parámetros (decía True). Tope de satisfacción: descartado por el usuario, no se vuelve a comparar contra él.

**Prueba del radio (copia del código actual en el directorio temporal, semillas de E1 réplicas 91 y 92, 10 años):**
| Radio | Población final | Nacimientos | Muertes por hambre | Protección (3 primeros años) | Amigos medianos al final |
|---|---|---|---|---|---|
| 0 (E37) | 11 y 9 | 29 y 25 | 9 y 12 | -0.14 y 0.52 | 1 y 1 |
| 1.5 (base) | 27 y 26 | 57 y 47 | 8 y 6 | 1.59 y 0.73 | 2 y 1 |
| 3 (E38) | 41 y 37 | 71 y 81 | 4 y 4 | 2.07 y 1.90 | 3 y 5 |
La base reproduce idéntica la variante B de la prueba anterior (mismas cifras), lo que confirma que el parámetro no cambió nada más.

**Comentario del usuario (textual, 28 nov):** "2. Se acepta" (sobre: "Y si usamos el valor total de social y estima para definir a los amigos, en vez de solo quien haya tenido contactos positivos?").

**Cambios (amistad por valor):** interruptor nuevo `AMISTAD_MEDIDA` ("valor" en la línea base; "contactos" conserva la regla anterior). La memoria de cada persona guarda, además de buenos y totales, el Social + Estima neto que ha recibido de cada otra persona en los encuentros sociales (el cambio real, con signo), con el mismo desgaste ×(1 + NeedsGrowthFactor)^-días. Con "valor":
- Candidatos a amigo: los 5 que más valor neto positivo le han dado.
- Umbral para hacerse amigos: percentil 90 (el mismo de antes) de todos los valores de todas las parejas de la población; piso = valor mayor que 0 (antes, piso de 2 contactos).
- Olvido (percentil 10, mismo de antes): sobre el valor neto, no sobre la frecuencia. El olvido a plazo fijo de E34 no cambia.
- Cupo (Dunbar por deciles): los grupos se forman por el valor positivo total recibido y el cupo es el promedio de personas que le han dado valor positivo; al recortar sale el amigo con menos valor.
- Ya no se usa la ventana de los últimos 100 contactos para la amistad. Sigue usándola el factor de vínculo emergente (tamaño de lo que se intercambia), que no se tocó.
- Lo que uno gana por regalar (bono del donador) no cuenta como valor recibido de la otra persona.

**Prueba (copia del código actual en el directorio temporal, semillas de E1 réplicas 91 y 92, 10 años; antes = amistad por contactos con el radio nuevo):**
| Radio | Población final (antes → valor) | Nacimientos | Muertes por hambre | Amigos promedio al final |
|---|---|---|---|---|
| 0 (E37) | 11 y 9 → 16 y 12 | 29 y 25 → 33 y 38 | 9 y 12 → 13 y 18 | |
| 1.5 (base) | 27 y 26 → 27 y 22 | 57 y 47 → 66 y 47 | 8 y 6 → 16 y 5 | 2.7 y 1.9 → 5.4 y 5.2 |
| 3 (E38) | 41 y 37 → 53 y 46 | 71 y 81 → 74 y 75 | 4 y 4 → 6 y 7 | |
En la base, las amistades perdidas por olvido bajan de 178 y 163 a 28 y 36, y el promedio de amigos crece de 2 al inicio a más de 5 al final (antes se quedaba en 2 a 3).

**Comentarios del usuario (textuales, 28 nov):**
- "¿programo la amistad por el valor de Social y Estima recibido? Sí"
- "Aplica esos radios a la formación de parejas"
- "Sobre el piloto, solo úsalo para prueba, lo recién definido sobre amistad es parte aplicable a todos los escenarios, es la base"

**Cambios:** (a) con ReproduccionSexual, la pareja puede estar a RADIO_INTERCAMBIO o menos (antes, la misma celda), así que E37 y E38 también mueven la búsqueda de pareja. (b) La amistad por valor es la línea base de todos los escenarios (ningún escenario cambia AMISTAD_MEDIDA). Para que E23 (umbral de amistad fijo) siga siendo comparable, su umbral fijo se traduce a valor: UMBRAL_INTERACCIONES (5) encuentros sociales buenos con un desconocido = 5 × 0.06·κ × 0.1 × energiaminima = 3.

**Prueba de funcionamiento (no es evidencia de resultados; semillas de E1 réplicas 91 y 92, 10 años):** E23 corre (población final 36 y 26, nacimientos 62 y 46). Reproducción con pareja, nacimientos: radio 0 → 0 y 0; radio 1.5 → 3 y 3; radio 3 → 18 y 10 (sin pareja, la reproducción asexual de la base da 66 y 47). Población final 2 y 2, 8 y 9, 22 y 24.

**Comentarios del usuario (textuales, 28 nov):**
- "Usemos las vecinas de moore, de con Newman y el que le siga en alcance en vez de los radios."
- "En trabajo futuro, mete el asunto de la reproducción sexual."
- "sigue teniendo sentido e23? Me parece que no, salvo tu mejor opinión."
- "2. Si" (factor de vínculo emergente medido por valor)
- "1. Si, al revisar por última vez la consistencia y congruencia del código, todo está bien, haz commit y lanza el lote"

**Cambios:**
- `RADIO_INTERCAMBIO` se sustituye por `VECINDAD_INTERCAMBIO`: "moore" (celda propia y las 8 que la rodean, línea base, igual al radio 1.5 anterior), "von_neumann" (celda propia y las 4 de los lados, E37) y "moore2" (celda propia y las 24 a dos pasos, E38). Rige el intercambio, quiénes están juntos para la amistad y la búsqueda de pareja.
- Factor de vínculo emergente (tamaño de lo que se intercambia con cada persona) por valor: 0.1 + 0.1 × valor neto recibido de esa persona / mayor valor neto propio (antes, contactos en la ventana de 100). Con AMISTAD_MEDIDA = "contactos" vuelve la regla anterior.
- E23 retirado del lote (de acuerdo con el usuario: con la amistad por valor, un umbral fijo es un número arbitrario). El lote queda en 36 escenarios × 135 + 30 largas = 4,890 (comprobado con `--plan`).
- Tesis: reproducción sexual agregada a Líneas de Investigación Futuras. Antes, commit aparte de los cambios pendientes de main.tex y referencias.bib (c6778b8).

**Revisión final (comprobado):** los 36 escenarios corren un año sin error y cada uno registra la vecindad y la medida de amistad que le tocan. E1 a 10 años (semillas 91 y 92): población final 29 y 26, nacimientos 51 y 53, muertes por hambre 1 y 2. E37: 23 y 27; E38: 38 y 47. Reproducción con pareja (semilla 91): von Neumann 2 nacimientos, Moore de alcance 2, 11. E3 y E5 (recursos concentrados) quedan en 8 y 9 personas al año; con el código anterior al rediseño de hoy, E3 quedaba en 10 (comportamiento previo, no introducido hoy). Sin restos de `.parent` fuera de la creación de agentes; el resto de las distancias fijas de 1.5 son de parches (extracción), no entre personas.

### 20261129 (1) — Analytics del lote 21: tamaños de efecto, canales, validación, P40 y liderazgos

**Comentarios del usuario (textuales):**
- "Considera tus propuestas de la respuesta previa"
- "Sí a todo"

**Analytics (`programas/20261027_maslow_analytics_integrado.py`), sección nueva "LOTE 21" y paso 8 de `main_ofat`:**
- Preguntas de E33 a E38 (P57 a P62). E23 (P48) quitado de las preguntas; P48 no se reutiliza.
- E28 y E29 contra E17 con Mann-Whitney y Holm (`P52_P53_E28_E29_vs_E17.csv`). Diagnóstico ligero extendido a los bloques I a N.
- `l21_efectos`: tamaño de efecto de cada escenario contra su línea base (diferencia de medias y delta de Cliff, intervalo de 95 % por remuestreo dentro de cada edad), ordenado de mayor a menor.
- `l21_canales`: cambio de cada término de la fórmula de muerte; canal principal por escenario.
- `l21_validacion`: supervivencia 0-15 y 15-45 con tasas por franja de edad, mediana de amigos de adultos e intervalo entre nacimientos, contra rangos de referencia escritos de memoria (por verificar).
- `l21_p40`: P40, de quién vienen los regalos a menores (padre, hermano, otro familiar, amigo, extraño) y el Social ganado por relación; correlación con la mortalidad de menores dentro de cada escenario, con Holm.
- `l21_liderazgos`: Gini de Social dado, parte del 10 % que más da y persistencia del 10 % que llega a más personas contra el azar.
- Salidas en `<lote>/_posproceso/lote21_efectos_canales_validacion/` con un `LEEME_lectura.txt`.

**Límites (comprobados en el código y en resultado.json):** los días de ahorro para el parto y la Seguridad gastada en tecnología no se guardan en las corridas. La fórmula de muerte suma 7 términos de protección y `terminos_formula` guarda 6: falta "contactos con amigos".

**Prueba (126 corridas, las 6 primeras en terminar de cada escenario y edad; NO es muestra al azar):** sin errores. Hallazgo que no depende de la muestra: en E1 la supervivencia de 0 a 15 años es de 0.3 % a 10 años y 5 % en las corridas largas, contra 40-70 % en cazadores-recolectores. En una corrida de E1 revisada a mano, la tasa anual de muerte es de 0.47 en menores de un año, 0.41 de 5 a 12 años y 0.18 de 18 a 30. El intervalo entre nacimientos es de 1.5 a 2 años, contra 3 a 4. La mediana de amigos de adultos (unos 10) cae entre las capas de Dunbar de 5 y 15.

### 20261129 (2) — Por qué casi ningún niño llega a los 15 años

**Comentario del usuario (textual):** "Adelante con 2 y 5" (2 = investigar la mortalidad de menores solo con datos; 5 = commit del Analytics, hecho en 42bdc33).

**Leído en el código:** P(muerte) = 1 / (1 + e^-D), con D = riesgo − protección. Se sortea cada 7 días con P/52, así que P funciona como probabilidad anual de morir. La fórmula no tiene un término de nivel base: una persona exactamente igual a su referencia (D = 0) tiene P = 0.5, unas 4 de cada 10 muertes al año. En la línea base las referencias son bandas de edad suavizadas, que mezclan la mediana de la edad con la de toda la población.

**Medido (45 corridas de E1, del año 2 al 10):** P promedio de quienes están en edad fértil 0.12 y de los demás (casi todos menores) 0.41. Coincide con las tasas observadas de muerte de menores (0.41 a 0.47 por año). Medianas por edad en las fotos anuales: los menores de 12 años tienen Seguridad de 1 a 3 (adultos de 18 a 30: 17), Social de 35 a 125 (adultos: 411) y 1 a 3 amigos (adultos: 7).

**Lectura:** la causa principal es de escala (falta un nivel base de mortalidad), no un error de programación. La desventaja de los niños en Seguridad, Social y amigos la agrava en la medida en que las bandas suavizadas los comparan con toda la población (deducido, no medido término por término). El lote 20, con el código anterior, da lo mismo. El código del lote no se cambia.

### 20261129 (3) — La mortalidad de menores ya existía antes y no se había medido así; corrección de la causa

**Comentario del usuario (textual):** "Explícame más de la mortalidad infantil. No recuerdo que tuvieramos reportado ese problema"

**Medido por cohorte (cada nacido seguido desde su parto; solo nacidos con el tiempo completo observado), E1 edad 12:**

| Fuente | Consumo | Mueren antes de 1 año | Antes de 5 | Antes de 15 | Población final |
|---|---|---|---|---|---|
| Piloto 09, bandas_suavizadas (26 nov) | 0.05 | 5 a 10 % | 9 a 16 % | 20 a 25 % | 815 a 2,263 |
| Piloto 14, código nuevo (27 nov) | 0.05 | 23 % | 65 % | 76 % | 68 y 78 |
| Piloto 14, código anterior | 0.18 | 58 a 60 % | 85 a 96 % | 89 a 98 % | 1 y 32 |
| Lote 21, largas (20,000 días, 10 corridas) | 0.18 | 38 a 50 % | 70 a 79 % | 85 a 92 % | 15 a 35 |
| Lote 21, principal (10 años, 135 corridas) | 0.18 | 39 a 47 % | 69 a 84 % | (no observable) | 17 a 24 de unos 94 |

**Corrección de la entrada (2):** la falta de nivel base en la fórmula existía también en el piloto 09, donde 1 de cada 4 nacidos moría antes de los 15. No es la causa del cambio: fija qué tan alto puede llegar el riesgo cuando los niños quedan por debajo de su referencia. Lo que los empujó ahí fueron los cambios del 26-27 nov (los cuatro cambios de la línea base y otros) y el consumo 0.18 proporcional, sin poder separar cada uno porque cambiaron varios a la vez. La supervivencia a 15 años en las largas del lote 21 es de 8 a 15 % por cohorte (la cifra de 5 % salía de tasas por franja).

**Por qué no se vio:** el 26 nov (2) la mortalidad infantil se juzgó "crítica" para ponderado_suavizadas (51-57 % antes del año) y bandas_suavizadas pasó con 6.5-11 %. Los pilotos 11 a 17 se evaluaron por población, nacimientos, hambre y extinción, no por supervivencia de menores. El "piloto 14 sobrevive" del 27 nov (3) ocultaba que 3 de cada 4 nacidos morían antes de los 15.

Análisis hecho en un guion del scratchpad (`cohorte.py`), pendiente de pasar al Analytics.

### 20261129 (4) — Lote 21 en pausa

**Comentario del usuario (textual):** "Pausa el lote"

Detenido el lanzador (`OFAT_lanzador_1547.py --lanzar --raiz resultados_simulacion/21_OFAT_lote_nuevo --trabajadores 8 --largas 2`) con todos sus procesos. Comprobado: 1,797 de 4,890 corridas con `resultado.json`; 9 carpetas a medias (G_OFAT_fundadores, E13 edad 12, semillas 1131213 a 1131221), que el lanzador aparta solo al reanudar. No se borró nada. Motivo: la mortalidad de menores de la línea base (entrada (3)); se reanuda con el mismo comando si la línea base no cambia.

### 20261129 (5) — Consumo diario según la edad (propuesta, sin cambios en el código)

**Comentario del usuario (textual):** "Me parece que el consumo energético diario fijo e independiente de la edad es incorrecto. Las calorías que consume un agente deben estar en función de su edad y su actividad física (está última ya está incluida en el consumo por caminar, por ejemplo)."

**Leído en el código (`20261015_MaslowSimulacion_optimizado.py`):** todo agente nace con `metabolismo = disminucion` (0.18), sin importar la edad. `_run_contadores` cobra ese metabolismo cada día en Energía y, en proporción 0.8/0.6/0.4, en Seguridad, Social y Estima. Con `MOVIMIENTO_CRECE=True`, cada casilla caminada cuesta también el metabolismo (`_paso`). Con `METABOLISMO_CRECE=True`, crece ×(1+NeedsGrowthFactor) en cada cruce de umbral. Un recién nacido gasta lo mismo que un adulto.

**Medido (E1, lote 21, principal y largas):** las muertes por falta de Energía son 1.4 % de las de 0-1 año, 7.7 % de 1-5 y 14.2 % de 5-12. El resto son por la probabilidad de muerte (fórmula). Un consumo por edad no quitaría muertes de hambre que casi no hay. Actuaría a través de los términos de la fórmula.

**Propuesta:** consumo = metabolismo individual × factor de edad, con el factor tomado del metabolismo basal por edad (Schofield 1985; FAO/WHO/UNU 2004) y no del gasto total, porque la actividad ya se cobra al caminar. Valores pendientes de verificar.

### 20261129 (6) — Factor de edad verificado en FAO/WHO/UNU 2004

**Comentario del usuario (textual):** "Verifica los datos de la tabla que muestras y gráfica los datos verificados. Muestrame esa gráfica"

**Verificado en la fuente** (FAO/WHO/UNU 2004, *Human energy requirements*, fao.org/3/y5686e): ecuaciones de Schofield 1985 (Tabla 5.2, kcal/día = a × peso + b, por sexo y franja <3, 3-10, 10-18, 18-30, 30-60, ≥60) y pesos medianos por mes (Tabla 3.2) y por año de 1 a 18 (Tablas 4.2 y 4.3). Control: el metabolismo basal calculado coincide con el publicado en las Tablas 4.2 y 4.3 con diferencia máxima de 1 kcal.

**Factor (metabolismo basal ÷ adulto de 18-30 del mismo sexo, promedio de los dos sexos):** 0.15 al primer mes, 0.29 a los 6 meses, 0.42 a 1.5 años, 0.60 a 5.5, 0.80 a 10.5, 0.99 a 14.5, 1.09 a 17.5, 1.00 de 18 a 30, 0.97 de 30 a 60, 0.85 desde 60. Supuesto: el adulto pesa lo de los 17-18 años. Los valores de memoria de la entrada (5) eran cercanos, pero los de 14 años y de las mujeres eran bajos. Gráfica y cálculo en el scratchpad (`bmr_edad/`).

### 20261129 (7) — Mortalidad de menores: referencias verificadas, comparación de niños con adultos, suavizado y tesis

**Comentarios del usuario (textuales):**
- Sobre el consumo de 0.18: "esto nos metió en un brete, si usamos un punto medio entre el valor anterior de disminución y este?"
- Sobre la gráfica del metabolismo basal: "Esperaba ver una curva de distribución normal, pero no importa, podemos usarla para fraccionar el consumo metabólico de energía,"
- Sobre aplicar el factor a los cuatro satisfactores: "A los cuatro."
- Sobre las fuentes FAO/Schofield: "esto va a la tesis y sus referencias"
- Sobre los saltos de la gráfica: "pero, si hay ecuaciones, podemos usarlas para encontrar la distribución de consumo de energía, es así?"
- Sobre el piloto 09: "esto es más razonable, ¿verdad? Qué cambios hicimos"
- Sobre el 40 % de cazadores-recolectores: "verifica el dato y regístralo en la tesis junto con sus referencias"
- "explícame "nivel base en la fórmula de muerte""
- Sobre pausar el lote: "Quizá estamos aplicando valores o comparaciones de menores con adultos"
- Sobre el costo de caminar: "De acuerdo"
- Sobre suavizar: "a mí se me ocurre usar una regresión polinomial (por ejemplo) para evitar los saltos, ¿qué propones?"
- Sobre el promedio de sexos: "De acuerdo"
- Sobre las críticas a Schofield: "En realidad lo que nos interesa es la proporción, no los valroes absolutos"
- "Suspendamos el esquema anterior de respuesta y abordemos únicamente el asunto de la mortalidad infantil, hasta resolverlo."

**Referencias verificadas en el texto de los artículos:**
- Gurven y Kaplan (2007, PDR 33(2): 321-365), p. 326 y Tabla 2: llega a los 15 años el 57 % en cazadores-recolectores (Hadza 0.57, Ache 0.66, Hiwi 0.53, !Kung 0.59, Agta 0.45), 64 % en forrajeros-horticultores y 67 % en aculturados. De quienes llegan a 15, el 64 % llega a 45. La memoria anterior (40 % muere antes de 15) era cercana: 43 %.
- Volk y Atkinson (2013, EHB 34(3): 182-192), p. 183 y Tabla 1: mortalidad infantil media 26.8 % (DE 6.9, N = 15), antes de los 15 años 48.8 % (DE 5.8, N = 17), definida como probabilidad acumulada de morir antes de los 15. Históricas (N = 43): 26.9 % y 46.2 %.
- Schofield (1985), Hum Nutr Clin Nutr 39 Suppl 1: 5-41, PMID 4044297 (PubMed).

**Comparación de menores con el resto (comprobado en el código y medido):** en `bandas_suavizadas`, la referencia de cada franja de edad es peso × mediana de la franja + (1 − peso) × mediana de toda la población, con peso = n/(n+10) × 365/(365 + ancho de la franja en días). Pesos medianos medidos (del año 2 en adelante): lote 21 E1 a 10 años, 0-1 año 0.115, 1-5 0.067, 5-12 0.029; largas 0.143, 0.086, 0.049; piloto 09, 0.344, 0.177, 0.114. En el lote 21 la vara de un niño es del 86 al 97 % la mediana de toda la población. En el piloto 09 la población era de unas 370 personas con 70 % de menores de 12, así que la mediana de toda la población era casi la de un niño. En el lote 21 la población es de 25 a 37 con 48 a 52 % de menores. La hipótesis del usuario se sostiene en el código y en los datos. Que sea la causa principal es deducido, no probado.

**Suavizado (scratchpad `bmr_edad/suavizado.py`):** regresión polinomial de grado 4 se aleja hasta 0.087 de los datos (a los 2 años 0.39 contra 0.46, a los 30 años 1.08 contra 0.99). Grado 8 oscila sin control (valores de −6 a 155). Interpolación monótona por tramos (PCHIP) pasa por todos los puntos verificados, no inventa picos y no tiene parámetro que elegir. Propuesta: PCHIP.

**Tesis:** `main.tex`, párrafo nuevo "Consumo según la edad" tras la calibración del metabolismo (con comentario de pendiente: falta programarlo y elegir el suavizado) y subsección nueva "Referencia humana para la mortalidad de menores" en la Estrategia de Validación Demográfica. `referencias.bib`: Gurven2007, Volk2013, FAO2004, Schofield1985.

**Analytics:** `REFERENCIAS_VALIDACION` con los rangos verificados: supervivencia 0-15 de 0.57 (0.45-0.66) y 15-45 de 0.64 (0.55-0.70). Compila.

### 20261129 (8) — Piloto 22: comparar a cada persona solo con su propia franja de edad

**Comentarios del usuario (textuales):**
- "Entonces, la fórmula actual de D da probabilidades altísimas!"
- "Que pasa si comparamos solo con la franja etaria propia? Creo que ya habíamos discutido esto antes"

**Antecedentes (este changelog):** sí se discutió. 20260804-05: franja pura con fundadores, revertida por muestra chica (franja 5-12 con 3 fundadores) y porque "reintroduce la edad por la puerta de atrás" (objeción del usuario sobre la mortalidad emergente y el ajuste a Gompertz). 20260817 (6/6): `bandas_comoda` (franja pura, elige la referencia más fácil de superar) quedó como línea base. 20261126 (3): el usuario eligió `bandas_suavizadas` como "la más justificable". El modo `bandas_comoda` existe en el código como E26, así que no hizo falta programar nada.

**Piloto 22** (`resultados_simulacion/22_piloto_franja_propia/`): código congelado del lote 21, E26 (`COETANEIDAD_MODO="bandas_comoda"`), edad 12, 3,650 días, las mismas 12 semillas que E1 edad 12 del lote 21 (1011201-1011212), cada una en su propio proceso.

**Resultado (medido):**

| | Base E1 (lote 21, 19 corridas) | Franja propia (12 corridas) | Referencia real |
|---|---|---|---|
| Nacidos muertos antes de 1 año (cohorte) | 47 % | 24 % | 27 % |
| Nacidos muertos antes de 5 años (cohorte) | 85 % | 58 % | ~35-40 % (estimado, no verificado) |
| Muerte anual 1-5 años | 32 % | 17 % | |
| Muerte anual 5-12 años | 28 % | 20 % | ~1 % hacia los 10 años (Gurven y Kaplan, p. 330) |
| Muerte anual 12-18 años | 29 % | 21 % | |
| Muerte anual 18-30 años | 13 % | 10 % | ~1-2 % (de memoria, no verificado) |
| Población final (mediana) | 22 | 44.5 | |

Población final mayor con franja propia en 12 de 12 pares. Tasas anuales = muertes ÷ años-persona vividos en la franja, sin el primer año.

**Lectura:** comparar con la propia franja corrige la muerte del primer año (queda en lo real), pero de 1 a 30 años las tasas siguen 10 a 20 veces arriba de lo real. Lo que queda es la escala de la fórmula: quien está justo en su vara tiene P=0.5, unas 39 % al año. Son dos problemas distintos: con quién se compara (franja) y el nivel de la fórmula (sin nivel base). Limitaciones: 10 años, solo edad 12, 12 semillas, franja pura con poblaciones de 30-50 personas (muestras chicas por franja).

### 20261129 (9) — Discusión: justificación del nivel base y peso de la franja propia

**Comentarios del usuario (textuales):**
- "De qué forma justificamos que se incluya un nivel base? No estoy convencido."
- "Pienso que quiza debamos afinar la ponderación para darle mayor peso a la franja etaria propia aún cuando haya pocos elementos en ella, ¿que tal un (1-fracción_de_poblacion_de_las_franjas_no_propias)? Discutamos solo esto"

**Respuesta (solo discusión, sin cambios de código):** (1 − fracción de la población en las otras franjas) = fracción de la población en la franja propia (n/N). Con poblaciones de 25-45 personas da pesos de 0.1 a 0.2 para cada franja de menores: algo más que hoy para 1-12 años (porque quita el castigo por ancho de franja), casi igual para 0-1, y la vara sigue siendo 80-90 % adulta. Propuestas en discusión: encoger hacia las franjas vecinas en vez de hacia toda la población, y el nivel base como término sin edad (no reintroduce la edad). Pendiente la decisión del usuario.

### 20261129 (10) — Modo `bandas_vecinas` y piloto 23: franjas chicas completadas con edades cercanas

**Comentario del usuario (textual):** "Prueba llenar las franjas chicas con agentes de edad cercana"

**Simulador (`programas/20261015_MaslowSimulacion_optimizado.py`, sin commit):** modo nuevo `COETANEIDAD_MODO="bandas_vecinas"` (combinación "comoda", tipo de franja 'vecina'). Función `_grupos_con_franjas_vecinas`: si la franja propia tiene menos de `N_MIN_FRANJA_VECINAS` personas (= `K_MUESTRA_SUAVIZADO` = 10, sin constante nueva), se le suman franjas vecinas completas, la de centro de edad más cercano primero (empate: la más joven), hasta llegar a 10. Las medianas se calculan sobre el grupo juntado (no es mezcla de medianas). Aplica a las tres referencias (fundadores, población viva, generación de los padres). La línea base no cambia (sigue `bandas_suavizadas`).

**Equivalencia comprobada:** E1 (`bandas_suavizadas`) y E26 (`bandas_comoda`), semilla 1011201, 730 días: `datos_simulacion`, `muertes` y `censo_final` idénticos byte a byte entre el código congelado del lote 21 y el código nuevo.

**Piloto 23** (`resultados_simulacion/23_piloto_franjas_vecinas/`): E1 con `bandas_vecinas`, edad 12, 3,650 días, semillas 1011201-1011212 (las mismas del lote 21 y del piloto 22), cada una en su propio proceso.

**Resultado (medido, mismas 12 semillas en los tres modos):**

| | Base (suavizada) | Franja propia (piloto 22) | Franjas vecinas (piloto 23) | Real |
|---|---|---|---|---|
| Nacidos muertos antes de 1 año | 49 % | 24 % | 32 % | 27 % (Volk y Atkinson) |
| Nacidos muertos antes de 5 años | 87 % | 58 % | 64 % | |
| Muerte anual 1-5 | 34 % | 17 % | 18 % | |
| Muerte anual 5-12 | 31 % | 20 % | 22 % | ~1 % hacia los 10 (Gurven y Kaplan) |
| Muerte anual 12-18 | 28 % | 21 % | 23 % | |
| Muerte anual 18-30 | 13 % | 10 % | 12 % | |
| Población final, mediana (mín-máx) | 21.5 (13-32) | 44.5 (31-51) | 40.5 (29-53) | |

Vecinas > base en 12 de 12 semillas; vecinas > franja propia en 2 de 12.

**Lectura:** completar con edades cercanas conserva casi toda la mejora de la franja propia, con varas de al menos 10 personas. Después del primer año las tasas siguen 10 a 20 veces arriba de lo real en los tres modos: eso no lo arregla ninguna vara, es la escala de la fórmula. Limitación del modo: si hay menos de 10 menores en total, la vara de un bebé incluye la franja adulta vecina completa (18-30).

### 20261130 (1) — Por qué la mortalidad de 1 a 30 años sigue alta con cualquier vara

**Comentario del usuario (textual), sobre "de 1 a 30 años las tasas siguen 10 a 20 veces por encima de lo real... el problema está en la escala de la fórmula": "A qué se debe?"**

**Leído en el código (`_calcular_probabilidad_muerte_logistica_semilla`):** D = riesgo − (suma de 7 términos de protección); cada término es log(propio/vara) con épsilon 1e-6 y piso 1e-3 (log = −6.9); P = 1/(1+e^−D); cada 7 días se sortea P/52 (modo "directa"), así que P funciona como tasa anual. Tres causas de escala:
1. Punto cero: quien está igual a su vara tiene D = 0, P = 0.5, unas 39 % al año. Herencia del diseño original por cuantiles (`_calcular_probabilidad_muerte_netlogo`: "MAPEA A PROBABILIDAD [0,1] usando cuantiles"), en el que la posición mediana valía 0.5. Una medida relativa se lee como probabilidad absoluta.
2. Sin tope por abajo salvo el piso: tener un satisfactor en cero da un término de −6.9, o sea +6.9 en D, P ≈ 1, unas 63 % al año por sí solo.
3. Los siete términos pesan 1 cada uno; nada los ancla a una escala real.

**Medido (piloto 23, 12 corridas, fotos anuales del año 2 en adelante):** porcentaje con Seguridad < 0.05: 0-1 año 49 %, 1-5 44 %, 5-12 41 %, 12-18 11 %, 18-30 11 %, 30-45 7 %. Mediana de Seguridad: 0.44, 1.66, 1.87, 16.4, 16.8, 18.1. En promedio, 17.7 % de los agentes tienen el término de Seguridad en el piso en cada evaluación (`terminos_formula`). P de muerte promedio de la población (año 2 en adelante): 0.18.

**Consecuencia:** el nivel base (−4.6) no resolvería a los menores con Seguridad en cero: D seguiría en +2.3, P = 0.91, unas 60 % al año. Por qué los menores se quedan sin Seguridad (consumo sin factor de edad, regalos insuficientes) es inferido, no medido.

### 20261130 (2) — Restar el 50 %, consumo proporcional y por qué los menores se quedan sin Seguridad

**Comentarios del usuario (textuales):**
- Sobre el punto cero en 50 %: "y si solo le restamos ese 50% de probabilidad?" (dos veces).
- Sobre "hoy un bebé gasta Seguridad al mismo ritmo que un adulto": "Según recuerdo, el resto de los satisfactores debía consumirse en la misma proporción en que se consume la energía, usando las tablas de consumo energético, ¿fue así?"
- Sobre la sospecha de por qué los niños se quedan sin Seguridad: "Verifica esto en el código y avísame"

**Restar 0.5 a la probabilidad (respuesta, sin cambios):** P' = max(0, P − 0.5) deja en cero a todos los que están en su vara o por encima (D ≤ 0) y topa la muerte en 0.5 (unas 39 % al año). Sin término de edad, los adultos por encima de su vara solo morirían de hambre. Un menor con Seguridad en el piso (D ≥ +6.9) quedaría en P' ≈ 0.5, unas 39 % al año. No se recomienda.

**Consumo proporcional (leído en el código):** sí. `_run_contadores`: Energía −m, Seguridad −0.08·10·m, Social −0.06·10·m, Estima −0.04·10·m (proporción 5:4:3:2 respecto de m, decisión del 26 nov). Las tablas por edad (Schofield/FAO) se aprobaron el 29 nov y NO están programadas: m empieza en 0.18 para todos y crece con los cruces de umbral. Medido (piloto 23): metabolismo mediano 0.181 de 1 a 12 años y 0.183 de 18 a 30.

**Salidas de Seguridad encendidas en la base (leído):** consumo diario; hacinamiento (`DENSIDAD_PENALIZA_SATISFACTORES=True`, hasta 2 × el consumo diario); usar tecnología al extraer renovables cuesta T − 1 de Seguridad (`_T_usable`, 27 nov), y quien tiene menos paga toda la que tiene; regalos que da. Caminar NO gasta Seguridad (`COSTO_MOVIMIENTO_VECTORIAL=False`). Entradas de un menor: parches no renovables (sin pagar en la era 0; desde la era 1 pagando con su energía sobrante), regalos al buscar Seguridad (tope: vínculo × 10, excedente del donador, lo que le falta para su umbral de 16 o más), regalos en encuentros de Social y Estima, dote al nacer. Los menores solo pueden ir con personas por Seguridad desde que el nivel medio de parches llega a 1 (días 170-200 en el piloto 23). La necesidad se atiende en orden Energía → Seguridad.

**Balance anual medido (piloto 23, por agente entre fotos anuales, del año 2 en adelante):**

| Edad | Entra de parches | Entra de regalos | Consumo diario | Otras salidas (tecnología, hacinamiento, regalos dados) |
|---|---|---|---|---|
| 1-5 | 45.7 | 18.2 | 52.8 | 11.2 |
| 5-12 | 45.4 | 18.0 | 53.0 | 11.3 |
| 12-18 | 118.1 | 3.7 | 53.2 | 67.4 |
| 18-30 | 125.8 | 2.2 | 53.4 | 74.3 |

**Lectura:** el menor gasta todo lo que recibe: entradas ~64 al año contra salidas ~64. Su Seguridad oscila cerca de cero y por eso 41-49 % está en cero en cada foto. La sospecha ("gastan como adultos y los regalos no alcanzan") queda confirmada en lo primero (mismo consumo que un adulto) y matizada en lo segundo: los regalos cubren un tercio del consumo; lo que no alcanza es la suma. Inferido, no medido: con el factor de edad (0.3 a 0.8) el consumo de un menor bajaría a 16-42 al año y le sobraría Seguridad, si sus entradas no bajan también (la extracción de parches está topada por lo que necesita).

### 20261130 (3) — Factor de edad del consumo programado (`FACTOR_EDAD_CONSUMO`) y piloto 24

**Comentario del usuario (textual):** "Sí, adelante" (a programar el factor de edad y probarlo con las mismas 12 semillas, con franjas vecinas).

**Simulador (sin commit):** interruptor `FACTOR_EDAD_CONSUMO` (por omisión False; la línea base no cambia). Función `factor_edad_consumo(edad_dias)`: interpolación monótona por tramos (PCHIP, scipy) sobre 33 puntos verificados (Schofield 1985 y FAO/WHO/UNU 2004, promedio de sexos; adultos en 24, 45 y 70 años y el valor de 60+ repetido a los 100), tabla de un valor por día de 0 a 100 años; antes de 2 semanas y después de 100 años, el valor del extremo. Multiplica: el consumo diario de los cuatro satisfactores (`_run_contadores`), el costo del paso (`_paso`) y el tope de la penalización por hacinamiento (definido como "el consumo diario que paga"). Valores: 0 años 0.155, 1 año 0.349, 5 años 0.59, 10 años 0.781, 15 años 1.017, 18 años 1.088, 24 años 1.0, 45 años 0.974, 70 o más 0.846. Registrado en `parametros_simulacion`.

**Equivalencia comprobada:** con el interruptor apagado, E1 (`bandas_suavizadas`) y E1 con `bandas_vecinas`, semilla 1011201, 730 días: `datos_simulacion`, `muertes`, `censo_final` y `agentes_foto` idénticos byte a byte al código del piloto 23.

**Piloto 24** (`resultados_simulacion/24_piloto_factor_edad/`): E1, `bandas_vecinas` + `FACTOR_EDAD_CONSUMO=True`, edad 12, 3,650 días, semillas 1011201-1011212.

**Resultado (medido, mismas 12 semillas):**

| | Base | Franja propia | Franjas vecinas | Vecinas + edad | Real |
|---|---|---|---|---|---|
| Nacidos muertos antes de 1 año | 49 % | 24 % | 32 % | 23 % | 27 % |
| Nacidos muertos antes de 5 años | 87 % | 58 % | 64 % | 39 % | |
| Muerte anual 1-5 | 34 % | 17 % | 18 % | 7 % | |
| Muerte anual 5-12 | 31 % | 20 % | 22 % | 16 % | ~1 % hacia los 10 |
| Muerte anual 12-18 | 28 % | 21 % | 23 % | 23 % | |
| Muerte anual 18-30 | 13 % | 10 % | 12 % | 15 % | |
| Población final, mediana | 21.5 | 44.5 | 40.5 | 43 | |
| Nacidos en 10 años (12 corridas) | | 583 obs. | 591 obs. | 481 obs. | |

Vecinas + edad > base en 12 de 12; > vecinas en 7 de 12.

Menores con Seguridad < 0.05 (fotos anuales, año 2 en adelante), vecinas → vecinas + edad: 0-1 año 49 → 7 %, 1-5 44 → 12 %, 5-12 41 → 29 %. Mediana de Seguridad: 0.4 → 15.7, 1.7 → 14.9, 1.9 → 8.6. Muertes por hambre: menores 6.6 → 2.8 % de sus muertes, mayores de 12 15.6 → 16.0 %.

**Lectura:** el factor de edad resuelve la falta de Seguridad de los más chicos y lleva la muerte antes del año a lo real. Quedan altas las tasas de 5 a 30 años (16-23 % al año contra ~1-2 % real): ahí el factor es 0.6 a 1.09 y el problema vuelve a ser la escala de la fórmula. Nacen menos (481 contra 591 en las mismas semillas); no se investigó por qué.

### 20261201 (1) — Nueva línea base: franjas vecinas + factor de edad; preocupación por un parámetro de escala

**Comentarios del usuario (textuales):**
- Sobre "Volvemos a la escala de la fórmula": "me preocupa que la escala implique meter un parámetro arbitrario adicional no fundamentado"
- "¿Adoptamos franjas vecinas más factor de edad como línea base? sí"

**Cambio (sin commit):** `DEFAULT_PARAMS["COETANEIDAD_MODO"] = "bandas_vecinas"` (antes `"bandas_suavizadas"`) y `DEFAULT_PARAMS["FACTOR_EDAD_CONSUMO"] = True` en el simulador; mismo cambio en `BASE` de `programas/utilidades_ofat/OFAT_lanzador_1547.py`. `bandas_suavizadas` y el factor apagado siguen disponibles si se piden.

**Verificado:** E1 con la base nueva (código actual, sin parámetros extra) da archivos idénticos byte a byte (`datos_simulacion`, `muertes`, `censo_final`, `agentes_foto`; semilla 1011201, 730 días) a la configuración del piloto 24 con su código congelado.

**Consecuencias:**
- El lote 21 (pausado, 1,797 de 4,890) ya no se puede reanudar: el lanzador se detiene si el simulador vigente no es el congelado en la carpeta del lote (comprobación de `ejecutar()`). Sus corridas quedan como registro de la base anterior.
- La tesis todavía describe `bandas_suavizadas` y el consumo igual para todas las edades: pendiente de actualizar (sin aprobación aún).

**Sobre el parámetro de escala (respuesta, sin cambios):** la fórmula ya tiene valores de escala elegidos sin fundamento: el nivel base implícito 0 (D = 0 da P = 0.5), los pesos implícitos 1 de los siete términos, el piso 1e-3 (−6.9) y el épsilon 1e-6. Antes de discutir un parámetro nuevo, se propone medir qué parte de las muertes de 5 a 30 años viene de tener un satisfactor en el piso (estimación gruesa, no medida: con 15-16 % de jóvenes con Seguridad en cero a ~63 % anual, eso solo explicaría unos 10 puntos de las tasas de 15-23 %).

### 20261201 (2) — Medición: qué parte de las muertes de 5 a 30 años viene de un término en el piso; tesis actualizada

**Comentarios del usuario (textuales):**
- Sobre "Ninguno de esos cuatro valores tiene fundamento empírico...": "Asegúrate que se declaren en la tesis (cuando tengamos lado a lado el día a día del agente, con los procedimientos en el código y las ecuaciones)"
- Sobre "Aun así, prefiero no llegar a eso si se puede evitar.": "Coincido."
- Sobre "Si se confirma, el problema principal vuelve a ser conducta...": "De acuerdo"
- Sobre "La tesis sigue describiendo la base anterior...": "Aprobado"
- "¿Mido qué parte de las muertes de 5 a 30 años viene de tener un satisfactor en cero? sí"

**Instrumentación (simulador, sin commit, no cambia la simulación):** `perfil_muerte` agrega al final D, P y los 8 términos de la última evaluación semanal, más `Terminos_En_Piso`. Archivo nuevo `exposicion_piso` (cada evaluación semanal por franja de edad, con y sin algún término en log(0.001) = −6.9, y la suma de P de cada grupo). Analytics: `pm_piso_muerte()`, opción `--piso-muerte CARPETA`.

**Piloto 25** (`resultados_simulacion/25_piloto_piso_muerte/`): base nueva por omisión, E1, edad 12, 3,650 días, semillas 1011201-1011212. **Verificado:** las 12 corridas dan los 28 archivos idénticos byte a byte al piloto 24 y las 12 columnas viejas de `perfil_muerte` iguales.

**Resultado (medido; tasas por año-agente; entre paréntesis la probabilidad anual equivalente):**

| Franja | Tiempo con algún término en el piso | Tasa con piso | Tasa sin piso | Tasa total | Muertes de más por el piso (% de todas) | Tasa total sin ese exceso |
|---|---|---|---|---|---|---|
| 0-1 | 4.7 % | 0.80 | 0.27 | 0.30 (26 %) | 8 % | 0.27 (24 %) |
| 1-5 | 9.8 % | 0.51 | 0.07 | 0.12 (11 %) | 37 % | 0.07 (7 %) |
| 5-12 | 20.5 % | 0.62 | 0.10 | 0.21 (19 %) | 50 % | 0.10 (10 %) |
| 12-18 | 20.8 % | 0.94 | 0.13 | 0.36 (30 %) | 46 % | 0.19 (18 %) |
| 18-30 | 17.2 % | 0.83 | 0.08 | 0.26 (23 %) | 50 % | 0.13 (12 %) |
| **5-30** | **19.5 %** | **0.76** | **0.10** | **0.26 (23 %)** | **49 %** | **0.13 (13 %)** |

- El término en el piso es casi siempre Seguridad (15.5 % del tiempo de 5 a 30 años) y a veces Social (6 %). Energía nunca llega al piso de la fórmula: quien se queda sin Energía muere por agotamiento (125 de 1,224 muertes, aparte del sorteo).
- Semilla por semilla, la parte de las muertes de 5-30 debida al piso va de 39 % a 62 %: se repite en las 12.
- Control: la P media calculada (0.70 con piso, 0.10 sin piso) coincide con la tasa observada (0.76 y 0.10), así que el sorteo hace lo que la fórmula dice.
- Al morir sin piso, D vale en promedio 0.06 (P ≈ 0.5): mueren agentes que están cerca de su vara, no agentes en mala situación.

**Lectura:** el piso explica la mitad de las muertes de 5 a 30 años, sobre todo por Seguridad en cero, y eso es conducta (por qué se quedan sin Seguridad), no escala. Pero aun quitando ese exceso, la tasa queda en 10-19 % al año contra ~1-2 % real. Esa otra mitad sí viene de la escala: quien está igual a su vara tiene P = 0.5 (≈ 39 % al año). **Límite:** comparar con piso contra sin piso no aísla el efecto del piso; quien tiene la Seguridad en cero también está peor en Social (término medio −2.4 contra −0.7).

**Tesis (aprobado):** el párrafo "Consumo según la edad" ya describe lo programado (PCHIP, pico de 1.09 a los 17.5 años, franjas adultas por su centro, también la pérdida por hacinamiento, activo desde el 1 dic, las 2,087 corridas sin él); se quitó el comentario PENDIENTE. Sección de coetaneidad: párrafo "Franjas completadas con edades vecinas" con la comparación de los pilotos 22-24 y fila nueva `bandas_vecinas` en la tabla de modos; en la descripción de la fórmula, frase de la base nueva. Se mantiene que los resultados del lote de 2,087 son con `bandas_comoda`.

**Pendiente pedido por el usuario:** declarar en la tesis el nivel base 0, los pesos 1, el piso 1e-3 y el épsilon cuando se haga el lado a lado día-código-ecuaciones.

### 20261201 (3) — Valores 0.05 corregidos en la tesis; por qué los de 5 a 30 años se quedan sin Seguridad

**Comentarios del usuario (textuales):**
- Sobre "el párrafo del metabolismo todavía dice que el consumo diario de Energía es 0.05...": "Corrige"
- "¿Investigo por qué los de 5 a 30 años se quedan sin Seguridad? sí"

**Tesis:** todos los valores con δm = 0.05 pasan a 0.18 (leído en el código: `disminucion` 0.18, `ESCALA_CONSUMO_PIRAMIDE` 10): metabolismo (ΔE −0.18, Seguridad −0.144, Social −0.108, Estima −0.072, de un adulto; los demás por el factor de edad), costo por casilla al moverse sin destino (el metabolismo del agente por su factor de edad), gasto fijo por extracción y por recepción (0.18), desgaste de Estima por día (0.072, bono 0.072·d), capacidad de carga teórica (m=0.18, d_s=0.144: unas 278 personas, igual que `N_estrella_teorica` del programa; antes unas 1,000) y d_s en la tabla de símbolos.

**Instrumentación (simulador, sin commit, no cambia la simulación):** cada salida de Seguridad se suma por canal (`Agent._anotar_salida_seg`: consumo, hacinamiento, tecnología, parto, regalo, movimiento) y se cuentan los días que el agente empieza con Seguridad < 0.05; columnas nuevas al final de `agentes_foto`. Analytics: `sg_salidas_seguridad()`, opción `--salidas-seguridad`.

**Piloto 26** (`resultados_simulacion/26_piloto_salidas_seguridad/`): mismas 12 semillas. **Verificado:** todos los archivos idénticos al piloto 25 y las 28 columnas viejas de la foto iguales.

**Resultado (medido, promedio por agente-año; "en cero" = 30 días o más del año con Seguridad en cero):**

| 12 a 30 años | En cero | Sin cero |
|---|---|---|
| Días del año en cero | 25-27 % | 1-2 % |
| Seguridad que entra (casi toda extraída de parches) | 108-110 | 142-153 |
| Sale por consumo diario | 40 | 52-54 |
| Sale por hacinamiento | 42-44 | 51-54 |
| Sale por tecnología | 8-10 | 13-17 |
| Sale en regalos | 15 | 24-27 |
| Sale en partos | 1-1.5 | 2 |
| Energía extraída | 247-284 | 317-371 |
| Energía recibida de otros | 32-33 | 19 |

- Las cuentas cuadran para los mayores de 12 (entra − sale = cambio de Seguridad, diferencia < 0.5). Para los menores faltan 13-25 unidades al año de entrada: algunos regalos de Seguridad a menores no se suman en `security_recibida` (fallo del contador, no de la simulación).
- El hacinamiento quita tanta Seguridad como el consumo diario (≈ 37 % de todo lo que sale, en todas las edades).
- En promedio 70.5 % de los agentes está sobre el umbral de hacinamiento, con solo ~40 agentes en 900 celdas. El umbral es la media más una desviación estándar de la densidad de TODAS las celdas, casi todas vacías, y los agentes se juntan donde están los recursos.
- Quien se queda en cero no pierde más: consigue menos (−25 % de Seguridad extraída, −22 % de Energía extraída) y recibe más Energía regalada.
- Leído en el código, sin medir su peso: quien tiene Seguridad en cero no puede usar su tecnología (`_T_usable` = min(T, 1 + Seguridad)), así que extrae menos Energía por unidad y tiene menos para comprar Seguridad. Es una trampa que se refuerza sola.

**Lectura:** el balance de Seguridad de toda la población está casi en cero (saldo anual ≈ 0) porque el hacinamiento duplica el costo de vivir, y ese hacinamiento lo paga la mayoría aunque el mundo esté casi vacío. Con ese margen, quien consigue un poco menos cae a cero. Estimación, sin medir: sin el hacinamiento, el grupo en cero tendría unas 43 unidades más al año, más que lo que consume en los días que pasa en cero.

### 20261201 (4) — Hacinamiento según Sphere, en la misma celda; contador de regalos a menores; piloto sin hacinamiento

**Comentarios del usuario (textuales):**
1. "Previa revisión del sphere handbook, afina el mecanismo y las penalizaciones por hacinamiento. Quizá deban aplicar exclusivamente a quienes se encuentran exactamente en el mismo parche."
2. "Corrige el fallo del registro"
3. "Corre el piloto que propones"

**Sphere Handbook 2018 (leído en el PDF del manual):** norma 2 de alojamiento y asentamiento (p. 249-251): 45 m² por persona en asentamientos tipo campamento, incluidos caminos, servicios y parcelas, o 30 m² si los servicios están fuera. Norma 3, espacio vital (p. 254-255): mínimo 3.5 m² de espacio vital por persona sin cocina ni baño, 4.5-5.5 m² en clima frío o urbano. El manual dice que el hacinamiento aumenta el riesgo de brotes de enfermedad y que el espacio reducido trae riesgos de protección y menos seguridad y privacidad. No da una relación cuantitativa entre el espacio que falta y el daño. Pide adaptar el mínimo al contexto. La tesis citaba estas cifras como "tomadas de fuentes secundarias"; quedan verificadas.

**1. Contador (sin cambiar la simulación):** los regalos de Seguridad a menores (`_intercambio` con vecino menor de 12 y `_recibir_regalo_security`) se suman en un contador aparte, `security_regalo_menor`, con su columna al final de `agentes_foto`. No se tocó `security_recibida` porque define el Rol (truck) de los reportes. **Verificado:** corrida de 730 días idéntica a la del código anterior (29 archivos y las 35 columnas viejas de la foto).

**2. Hacinamiento nuevo (`DENSIDAD_MODO`):** "relativo" = el de antes. "mismo_parche" = cuentan solo los agentes vivos de la misma celda. Con `AREA_CELDA_M2` = 4 m² por celda (el supuesto que ya estaba escrito en el código y en la tesis), cada uno tiene 4/n m². El exceso x es la fracción del mínimo de Sphere que le falta, max(0, 1 − (4/n)/3.5): 1 agente = 0, 2 = 0.43, 3 = 0.62, 4 = 0.71, y tiende a 1. Las penalizaciones (x·2·consumo diario de Seguridad y Social) y el frenado no cambian; se separaron en `_aplicar_penalizaciones_densidad` para que los dos modos usen la misma. Registro nuevo `hacinamiento_parche` (porcentaje de agentes que comparten celda, agentes por celda ocupada, máximo en una celda). Analytics: `hc_comparar_hacinamiento()`, opción `--comparar-hacinamiento`.

**Pilotos** (mismas 12 semillas, E1, edad 12, 3,650 días): 26 = base (hacinamiento relativo), 27 = el hacinamiento no quita Seguridad ni Social (`DENSIDAD_PENALIZA_SATISFACTORES=False`, el frenado sigue), 28 = Sphere en la misma celda. Comparación en `resultados_simulacion/_comparacion_hacinamiento_26_28/`.

| Medido | Base | Sin quitar | Sphere |
|---|---|---|---|
| Muerte anual 5-30 años | 23 % | 17 % | 17.5 % |
| Muerte anual 5-12 | 19 % | 11 % | 10 % |
| Muerte anual 12-18 | 30 % | 21 % | 23 % |
| Muerte anual 18-30 | 23 % | 22 % | 23 % |
| Muerte anual 1-5 | 11 % | 7 % | 7 % |
| Muerte anual 0-1 | 26 % | 28 % | 26 % |
| Tiempo de 5-30 con algún término en el piso | 19.5 % | 8.8 % | 14.7 % |
| Seguridad que quita el hacinamiento, 18-30 (por año) | 49 | 0 | 17 |
| Población final (media; mín-máx) | 43 (33-52) | 55 (45-65) | 51 (43-58) |
| Nacimientos (media) | 45 | 46 | 43.5 |

- La muerte de 5 a 30 años baja en las 12 semillas en los dos pilotos.
- Con Sphere (piloto 28, del año 1 en adelante, registros cada 10 días): en promedio 33 % de los agentes comparte celda (15 a 51 % entre los percentiles 10 y 90), 1.28 agentes por celda ocupada, y hasta 26 en una sola celda (la mediana del máximo es 4): se amontonan en las celdas con recursos.
- De 18 a 30 años la muerte casi no cambia: baja la parte del piso, pero sube la muerte por falta de Energía (0.05 → 0.085-0.11 por año-agente). No se investigó por qué; la población es más grande.
- La muerte sin ningún término en el piso sigue en 7-9 % al año: esa es la parte de la escala de la fórmula (P = 0.5 en la vara), que el hacinamiento no toca. Además la fórmula compara contra medianas: si todos tienen más Seguridad, la vara sube también, y solo se gana al salir del piso.

**Decisión:** `DENSIDAD_MODO = "mismo_parche"` queda como línea base (simulador y `BASE` del lanzador), por pedido del usuario de afinar el mecanismo. "relativo" sigue disponible. **Verificado:** con la base nueva por omisión, una corrida de 730 días es idéntica (31 archivos) a la misma corrida con el código del piloto 28 y `DENSIDAD_MODO="mismo_parche"`.

**Supuesto sin fundamento que queda a la vista:** los 4 m² por celda. Lo que de verdad decide es "una persona por celda": cualquier área entre 3.5 y 7 m² da hacinamiento desde 2 agentes en la celda; el área solo cambia qué tan fuerte es. El multiplicador 2 de la penalización también es heredado (diseño de dic 2025), y Sphere no da una cifra para él.

**Tesis:** pendiente de aprobación (sección "Estándares Sphere y ONU-Hábitat" y "Penalizaciones por hacinamiento" describen el umbral relativo).

### 20261201 (5) — Celda de una persona, sin multiplicador 2, causa principal de muerte, más muertes por falta de Energía

**Comentarios del usuario (textuales):**
- "los avisos de "siguen en marcha" y similares no me agregan valor. Omitelos en lo sucesivo."
- "estoy dudando que asignar los 4m cuadrados por celda sea correcto. Hay antecedentes en la literatura o referencias?"
- "se eliminó el umbral de hacinamiento, correcto?"
- "no entiendo que intentas mostrar en la tabla de "medido", necesito unidades y contexto en los encabezados"
- "el descuento por hacinamiento debiera (y otros mecanismos similares que aumenten o disminuyan el rendimiento de la celda) debieran ser considerados en la evaluación de destino que hace el agente?"
- "investiga por qué hay más muertes por falta de energía."
- "en el Analytics y en la tesis debemos evaluar la principal causa de muerte"
- "quitemos el multiplicador 2 por falta de fundamento"
- "a qué te refieres con "piso" en este contexto?"
- "actualiza la tesis según lo anterior"

**Celda:** no se encontró ninguna fuente para 4 m² por celda. En los autómatas celulares de peatones la celda es el espacio de una persona (Burstedde et al. 2001, 40×40 cm a la densidad máxima). Se adopta la misma convención con el mínimo de Sphere: `AREA_CELDA_M2` = 3.5, una persona por celda, x = 1 − 1/n. Consecuencia (no calibrada): la cuadrícula equivale a ~3,150 m² (~70 personas con la norma de 45 m²/persona).

**Multiplicador:** `DENSIDAD_PENALIZACION_MULT` = 1.0 (antes 2.0): el hacinamiento resta x × consumo diario de Seguridad y de Social.

**Evaluación del destino (leído en el código, `_evaluar_destino`/conveniencia = beneficio ÷ energía total):** no incluye el hacinamiento ni la extracción cooperativa (que multiplica lo extraído por el número de agentes que extraen del mismo parche el mismo día). Los dos mecanismos cambian el rendimiento de la celda en sentidos opuestos y el agente no anticipa ninguno. Pendiente de decisión del usuario.

**Más muertes por falta de Energía (pilotos 26-28, medido):** las muertes por falta de Energía pasaron de 125 (base) a 271 (sin quitar) y 240 (Sphere) en 12 corridas. No vienen de partos (0 % con parto en los 90 días previos). Los que mueren así tienen la Seguridad en cero casi siempre y tecnología baja (T ≈ 1.05-1.1 contra un promedio de 1.3-1.5). Al quitar el drenaje de Seguridad por hacinamiento, los agentes extraen menos Seguridad de los parches no renovables (134 → 72-89 por año de 18 a 30), y como la tecnología avanza al agotar esos parches, avanza más lento: nivel promedio de los parches al año 10 de 29 → 19.5-23.6, T medio 1.76 → 1.39-1.45. Con menos tecnología cada unidad de renovable rinde menos: Energía por agente y día de 0.54 → 0.39-0.49. La población es mayor (41 → 51 en promedio). Los parches renovables no se agotan (99.7 % con más de 1 unidad), así que lo que falta no es oferta sino rendimiento y recolección; no se investigó por qué un agente cerca de morir de hambre no extrae más de renovables que sí tienen recurso. Riesgos en competencia: quien antes moría en el sorteo con la Seguridad en cero ahora vive lo suficiente para morir de hambre.

**Causa principal de muerte (Analytics `cm_causa_muerte`, opción `--causa-muerte`):** cada muerte se clasifica en falta de Energía, edad extrema, fórmula con un satisfactor en cero (qué satisfactor), o fórmula sin nada en cero (el término que más subió la probabilidad). Hallazgo nuevo (pilotos 26 y 28, medido): de 72 % a 77 % de las muertes antes del año son de bebés sin ningún satisfactor en cero cuyo término más negativo es "contactos con amigos": un bebé no tiene contactos con amigos y se le compara con niños mayores (su franja se completa con las vecinas). Es un problema de la fórmula, no de conducta.

**Piloto 29** (`resultados_simulacion/29_piloto_base_sphere_sin_mult/`): base nueva por omisión (franjas vecinas + factor de edad + hacinamiento de Sphere en la misma celda, celda de 3.5 m², sin multiplicador), mismas 12 semillas. Comparación en `resultados_simulacion/_comparacion_hacinamiento_26_29/`.

| Muerte anual (probabilidad equivalente, todas las causas) | Base anterior (piloto 26) | Sphere, 4 m², mult 2 (piloto 28) | Base nueva (piloto 29) |
|---|---|---|---|
| 0-1 años | 26 % | 26 % | 29 % |
| 1-5 | 11 % | 7 % | 7 % |
| 5-12 | 19 % | 10 % | 10 % |
| 12-18 | 30 % | 23 % | 23 % |
| 18-30 | 23 % | 23 % | 22 % |
| Seguridad que quita el hacinamiento, 18-30 (unidades/año por agente) | 49 | 17 | 10 |
| Población final, media de 12 corridas (empiezan con 100) | 43 | 51 | 53 |

Causa principal (piloto 29, % de las muertes de la franja): falta de Energía 0/2/11/34/39 % (0-1/1-5/5-12/12-18/18-30); fórmula con un satisfactor en cero 5/19/40/36/32 %; fórmula sin nada en cero por contactos con amigos 82/21/14/6/4 %; fórmula sin nada en cero por otro término 13/58/35/25/25 %. En total: falta de Energía 23 %, Seguridad en cero 21 %, contactos con amigos 19 %.

**Tesis (aprobado por el usuario: "actualiza la tesis según lo anterior"):** sección Sphere reescrita con las cifras verificadas y páginas (250, 254, 255), "Una persona por celda" (Burstedde 2001, nueva en referencias.bib) y "Versión anterior" (umbral relativo, 70.5 % sobre el umbral). Penalizaciones: Ecuación de x = 1 − 1/n, sin umbral aparte, sin multiplicador (se dice que se quitó), forma lineal como supuesto, y que el agente no anticipa el hacinamiento al elegir destino. Ciclo diario, efectos de densidad: actualizado. Fórmula de muerte: qué es el piso y su efecto (P ≈ 0.999, ~63 %/año), ε sin fundamento. Nueva subsección "Causa principal de muerte" con la tabla del piloto 29 y el problema de los bebés.

### 20261201 (6) — Anticipación del destino, vara de la franja propia con supresión, desigualdad tecnológica, mortalidad adulta de referencia

**Comentarios del usuario (textuales):**
- Sobre "¿Hago que el agente tome en cuenta el hacinamiento y la extracción cooperativa al elegir a dónde ir?": "sí, ¿hay en el código otro factor o mecanismo que deba ser considerado en la evaluación de destinos para extracción/intercambio de satisfactores?"
- Sobre la celda de 3.5 m²: "La aplicación de una celda una persona es incorrecta, porque simultáneamente estamos usando la celda como espacio para extraer recursos, lo que implicaría un área mucho mayor si fuera el espacio necesario para alimentar a muchas personas. Me parece que debemos encontrar una referencia que sea equivalente a nuestro diseño o bien, plantear un tamaño distinto de la celda. ¿Qué piensas?"
- Sobre "en poblaciones humanas de cazadores-recolectores muere cerca de 1-2 % al año a esas edades": "ASegurete de añadir este texto y su referencia a la tesis"
- Sobre "Hoy no se consideran...": "Ya respondí"
- Sobre "Los que mueren de hambre tienen una tecnología más baja que el promedio": "Necesitamos un gini y un cv para el nivel tecnológico"
- Sobre "Sorteo sin nada en cero: pocos contactos con amigos 82 21": "ESte está raro, no?"
- Sobre el hallazgo de los bebés: "sabes? quizá debieramos regresar a la vara individual y si no hay suficientes elementos para calcular esa vara, debieramos suprimir ese factor de las ecuaciones, ¿qué piensas?"
- "¿Hago que el agente anticipe el hacinamiento y la extracción cooperativa al elegir destino? ya respondí"

**Mortalidad adulta de referencia (verificado en el PDF de Gurven y Kaplan 2007):** p. 330, la tasa de muerte baja a 0.01 hacia los 10 años y se duplica a ~0.02 hacia los 40; p. 348, ~1 % anual estable desde la madurez hasta ~40 años, después Gompertz. Añadido a la tesis (subsección "Referencia humana para la mortalidad de menores", que ahora cubre también adultos jóvenes). El "1-2 %" que estaba marcado como no verificado en el changelog queda verificado.

**Celda (respuesta, sin cambio de código):** el antecedente equivalente a nuestro diseño es Sugarscape (Epstein y Axtell 1996, de donde viene el modelo): cada celda es a la vez fuente de recurso y lugar de a lo más un agente (regla de movimiento M: solo se consideran celdas desocupadas). Ahí la celda no tiene metros cuadrados. Propuesta: tratar "una persona por celda" como esa regla abstracta de Sugarscape (allá prohibición, aquí castigo), y usar Sphere solo para justificar que el hacinamiento daña la seguridad y la salud, sin darle metros a la celda. La fórmula x = 1 − 1/n no cambia. Pendiente de la respuesta del usuario antes de reescribir la tesis.

**Corrección de un análisis anterior (20261201 (5)):** "los que mueren de hambre tienen una tecnología más baja que el promedio (1.05-1.1 contra 1.3-1.5)" estaba mal: comparaba su última foto, casi siempre del año 1-2, con el promedio de toda la corrida. Contra el promedio del mismo día su T es igual (1.046 contra 1.045 en la base nueva). Además, el T casi no varía entre agentes vivos: Gini 0.000-0.006 y CV 0.001-0.013 por año (Analytics `tg_desigualdad_tecnologia`, opción `--desigualdad-tecnologia`, pilotos 26 y 29). El nivel tecnológico entero tiene Gini 0.10-0.13 el primer año y < 0.03 desde el segundo. La tecnología se iguala rápido (herencia, regalos, comercio).

**Muertes por falta de Energía, por año de la corrida (medido):** base anterior 64, 34, 7, 2, 7, 1, 5, 2, 3; base nueva 49, 96, 23, 12, 10, 8, 17, 3, 15, 23. El exceso está sobre todo en el segundo año, cuando la tecnología todavía es casi igual en las dos versiones (T ≈ 1.03-1.19). La cadena "menos Seguridad extraída → tecnología más lenta → menos Energía" explica a lo más la parte de los años siguientes. La causa del exceso del segundo año no está identificada.

**Otros mecanismos que cambian lo que rinde un destino y que el agente no anticipa (leído en el código):** encuentros sociales al extraer del mismo parche el mismo día (`_encuentros_extraccion`: dan Social), el frenado por hacinamiento (sube el costo del viaje), que otros agentes agoten el parche antes de que llegue, y la adopción de tecnología de otros (regalo y comercio). Ya incluidos: costo τ de cada parche, tecnología que puede pagar y su costo en Seguridad, gasto fijo de recepción, costo del viaje, recargo de oportunidad, vínculos con el vendedor.

**Código (sin commit):**
- `DESTINO_ANTICIPA_CELDA` (False por omisión), `Agent._anticipar_celda`: con los n agentes que hay hoy en la celda de destino, suma el bono cooperativo esperado (n veces su extracción base, hasta lo que quede en el parche; solo parches de Energía o Seguridad) y resta lo que le quitaría un día de hacinamiento (x·consumo de Seguridad o de Social; si busca Energía, ambas pasadas a Energía con los pesos 0.08·κ y 0.06·κ que ya usa el costo de la tecnología).
- `COETANEIDAD_MODO="bandas_propias_suprime"`: cada referencia usa solo la franja propia, sin completar ni caer a la mediana plana; una referencia con menos de 10 personas en la franja no cuenta; sin ninguna, el término vale 0.
- **Verificado:** con todo apagado, una corrida de 730 días es idéntica a la del código del piloto 29 (31 archivos; solo cambia la lista de parámetros, que tiene uno nuevo).

**Pilotos 30-32** (mismas 12 semillas, base del 1 dic: `resultados_simulacion/30_piloto_destino_anticipa/`, `31_piloto_vara_franja_propia/`, `32_piloto_anticipa_y_vara_propia/`; comparación en `_comparacion_29_32/`; se lanzaron juntos con `resultados_simulacion/lanzar_30_32.py`). Ninguno da error.

| Probabilidad anual de morir (todas las causas) | Base (29) | Anticipa destino (30) | Vara propia con supresión (31) | Ambos (32) |
|---|---|---|---|---|
| 0-1 años | 29 % | 22 % | 39 % | 35 % |
| 1-5 | 7 % | 9 % | 14 % | 17 % |
| 5-12 | 10 % | 15 % | 11 % | 17 % |
| 12-18 | 23 % | 23 % | 23 % | 22 % |
| 18-30 | 22 % | 19 % | 22 % | 20 % |
| Población final (media de 12; empiezan con 100) | 53 | 62 | 44 | 50 |
| Nacimientos (media) | 45 | 55 | 48 | 60 |

- Anticipar: bajan las muertes de bebés y de 18-30 y sube la población, pero empeoran los niños de 1 a 12 (días con Seguridad en cero de 5-12: 12 → 25 %). Los adultos consiguen más Seguridad (81 → 107 al año de 18-30); a los niños les llega menos. No se investigó por qué.
- Vara propia con supresión: el 96.5 % de las muertes de bebés ocurre con D = 0 y P = 0.5, porque su franja casi nunca tiene 10 personas y se suprimen todos los términos. Suprimir un término no es neutral en esta fórmula: equivale a ponerlo igual a su vara, y con todos en la vara la muerte es ~39 % al año (1 − e^−0.5). Lo mismo con 30-45 años (92 %, pocas personas).
- Analytics: categoría nueva "todos los términos en 0 (D = 0, P = 0.5)" en `cm_causa_muerte` (antes esos casos se rotulaban por error "debajo de la vara en Energía"). En el piloto 29 no hay ninguno, así que la tabla de la tesis no cambia.

**Ninguno de los dos cambios queda en la línea base** hasta que el usuario decida. La tesis solo recibió la mortalidad adulta de referencia.

### 20261201 (7) — Celda como regla de Sugarscape, se quita la vara con supresión, hambre del segundo año, punto cero

**Comentarios del usuario (textuales):**
1. "Probemos con tu propuesta basada en sugarscape, considera el impacto en la tesis y en analytica."
2. "Según recuerdo, para encontrar el satisfactor, el agente enlista qué agentes/parches en el mundo tienen el satisfactor que necesita, para los n más cercanos evalúa detalladamente la relación costo beneficio. ¿Es así? De ser así, el agente debiera anticipar y considerar en esa evaluación el total de factores que aplique a la relación costo beneficio (que mencionaste, encuentros sociales, frenado por hacinamiento, el rendimiento por tecnología -si se agota el parche no porque sucede en el futuro-). Me extraña que anticipar (yo le llamo, evaluar costo beneficio) aumente sus probabilidades de morir, esperaría que fuera al contrario porque puede prever el el total de satisfactores y obtener el mejor rendimiento."
3. "Revisemos primero el asunto del punto cero. Me gusta que haya una subsección de referencias humanas, quizá debieran ir esas referencias en la tabla de la tesis que tiene lado a lado el día del agente, los procedimientos del código, las ecuaciones que intervienen. Investiguemos las concentración de muertes por hambre en el segundo año. Quitemos la vara con supresión de factores. Razonando, me parece que los menores de 12 años, por biología y psicología, únicamente debieran tener evaluación por energía y seguridad, pues social y estima sin factores que surgen con la personalidad formada. Corrígeme y revisa referencias. Explícame didácticamente el asunto del piso, no me queda claro como funciona con los logaritmos, por eso antes propuse que "restaramos .5 o 50% a la probabilidad". Necesito entenderlo para decidir"

**Celda (código, tesis y Analytics):** `DENSIDAD_MODO="mismo_parche"` ahora calcula x = 1 − 1/n directamente (regla de Sugarscape, Epstein y Axtell 1996: un agente por celda; allá prohibido compartir, aquí se paga). Se quitaron `AREA_CELDA_M2` y la constante de 3.5 m² del simulador y del lanzador. Nota: 1 − (3.5/n)/3.5 y 1 − 1/n difieren en el último decimal para n = 3 y 6, así que las corridas nuevas ya no son idénticas byte a byte a las del piloto 29 aunque la regla sea la misma. Tesis: el párrafo "Una persona por celda" pasa a "Un agente por celda" (Sugarscape; Sphere solo justifica el daño; la regla de 3.5 m² se descartó por mezclar escalas); la ecuación de x queda x = 1 − 1/n. Analytics: sin cambios de cálculo (solo un texto de ayuda).

**Vara con supresión:** quitada del código (`bandas_propias_suprime`, `_refs_franja_propia` y sus ramas). Los pilotos 31 y 32 se conservan como registro.

**Evaluación de destino (leído en el código, `_seleccionar_mejor_destino`):** etapa 1, TODOS los candidatos que el agente ve (parches y agentes con el satisfactor, dentro de su visión) se califican con beneficio ÷ costo; etapa 2, solo los 3 mejores de la etapa 1 (`RUTAS_A_EVALUAR`; los mejores calificados, no los más cercanos) se evalúan en detalle con lo que hay en el trayecto, todo en equivalentes de Energía.

**Por qué anticipar empeoró a los niños (piloto 30 contra 29, medido):** más agentes comparten celda (32.5 → 44.3 %), y la Seguridad que se va en tecnología se dispara: 1-5 años 3.3 → 10.1, 5-12 años 3.6 → 8.9, 18-30 años 6.3 → 27.1 unidades por año. Deducido: el bono cooperativo atrae a varios al mismo parche renovable; cada extracción cobra (T − 1) de Seguridad sin importar cuánto se extraiga, y en un parche compartido se extrae más veces. El agente no anticipa ese costo repetido ni que los demás también se mueven. Lo que es mejor para cada uno no tiene por qué serlo para todos.

**Muertes por falta de Energía en el segundo año (medido, pilotos 26 y 29):** las de los años 0 a 2 son 100 % fundadores, de mediana 18 años, sin familia viva. Fundadores muertos por año (base anterior / base nueva): año 0, 491 / 407; año 1, 240 / 253; año 2, 99 / 84. En el año 1 el total casi no cambia, pero en la base nueva 96 son por hambre y 157 por la fórmula, contra 34 y 206 antes. Son riesgos en competencia dentro de la cohorte fundadora: quien antes moría en el sorteo ahora vive lo suficiente para agotar su Energía inicial. Además, un tercio o más de los fundadores muere en el primer año en las dos versiones: es un problema de arranque, no de la base nueva.

**Menores sin Social ni Estima (referencias):** Spitz (1945, hospitalismo): bebés en instituciones con comida, higiene y atención médica adecuadas, pero sin cuidado afectivo, tenían más infecciones y más muertes que los criados en familia (verificado solo en fuentes secundarias). El apego al cuidador es una necesidad desde el nacimiento (Bowlby; no verificado en esta sesión). La autoestima global aparece en la niñez media (Harter; Orth et al. 2021 reporta un descenso de las autoevaluaciones de ~5 a 8 años). Propuesta: para menores de 12, conservar Energía, Seguridad y la parte de Social que viene de la familia; quitar Estima, amigos y contactos con amigos. Pendiente de la decisión del usuario, y depende del punto cero (quitar un término no es neutral).

**Registro nuevo (simulador):** `distribucion_D` (una vez al año): cuántas evaluaciones semanales de muerte cayeron en cada intervalo de D de 0.25, por franja. Analytics: `pz_punto_cero`, opción `--punto-cero`.

**Piloto 33** (`resultados_simulacion/33_piloto_base_sugarscape/`, base con la regla de Sugarscape, sin la vara con supresión, con `distribucion_D`): mismas 12 semillas. **Verificado:** nacimientos, muertes, perfil de cada muerte y población idénticos al piloto 29 en las 12 corridas; 60 de 360 archivos difieren solo en los últimos decimales (el redondeo de 1 − 1/n contra 1 − (3.5/n)/3.5).

**Punto cero (medido con todas las evaluaciones semanales del piloto 33; cálculo estático, `pz_punto_cero`):**

| Franja | D mediana | Evaluaciones con D > 0 | Muerte anual por la fórmula, actual | Restando 0.5 a P | Nivel base de 1 % (P = 0.01 en D = 0) |
|---|---|---|---|---|---|
| 0-1 | −1.6 | 27 % | 27 % | 7.9 % | 3.7 % |
| 1-5 | −5.9 | 6 % | 7.5 % | 1.0 % | 0.3 % |
| 5-12 | −6.4 | 7 % | 8.8 % | 1.5 % | 0.6 % |
| 12-18 | −5.9 | 17 % | 16 % | 5.0 % | 5.7 % |
| 18-30 | −6.6 | 14 % | 14 % | 4.1 % | 4.3 % |

- Corrección de lo dicho antes: el agente típico NO está en P = 0.5. La mediana de D es de −6 en casi todas las edades (P ≈ 0.002). La mortalidad la produce la minoría con D > 0 (6 a 27 % de las evaluaciones), donde P pasa de 0.5 y llega a ~1 en el piso.
- "Restar 0.5" no agrega ningún parámetro (0.5 es el punto medio de la logística): quien está en su vara o mejor no muere por la fórmula; el máximo es P = 0.5 (~39 %/año) en el piso. El nivel base de 1 % sí agrega uno (ln 99), calibrado con Gurven y Kaplan.
- Límite: es un cálculo con las mismas trayectorias; con otra fórmula los agentes vivirían otras. No incluye las muertes por falta de Energía (de 12 a 30 años, ~9 % al año).

### 20261201 (8) — Arranque, costo de tecnología en celdas compartidas, fórmula de menores, restar 0.5

**Comentarios del usuario (textuales):**
- Sobre "+6.9 (un satisfactor en cero)": "El valor de D puede ser 6.9 con solo un satisfactor en cero? Responde brevemente"
- Sobre "Es un problema de arranque de la simulación.": "investiguemos para corregirlo."
- Sobre la fórmula de menores: "Adelante"
- Sobre por qué anticipar empeoró a los niños: "No me queda claro, primero, porqué aumenta la seguridad que se va en tecnología si hay varios agentes en la misma celda extrayendo y segundo, porqué eso hace que "les vaya peor" y aumenten sus probabilidades de morir"
- Sobre "¿Pruebo en un piloto la idea de restarle 0.5...?": "Sí, ¿cómo justificaríamos esa resta? Yo pensé que es el punto medio de la curva de probabilidad y que, de no restarlo, el agente estaría cada día teniendo una probabilidad de morir de al menos 50%, y su vida no es un "volado" diario"
- Sobre Spitz y Bowlby: "esto va en la tesis como justificación de la formula modificada y en las referencias"

**Arranque (medido, piloto 33):** 407 de 1,200 fundadores mueren el primer año, repartidos en todo el año (54 el primer mes, 24-45 los siguientes). Los fundadores de 0 a 12 años mueren con D ≈ 0 y P ≈ 0.5, con Seguridad de 23-28 y Energía de 26-33: no les falta nada. Al empezar, todos los fundadores tienen casi los mismos satisfactores, así que la mediana de la semilla es casi su propio valor y todos los términos valen ~0 (promedios de los términos en el día 1: −0.004 a −0.006, ya visto en `terminos_formula` del piloto 24). Con la logística actual eso es P = 0.5, ~39 % al año para todos. El problema de arranque es el punto cero de la fórmula aplicado a una población homogénea. "Restar 0.5" lo corregiría de raíz (D = 0 → P = 0); se prueba en el piloto 35.

**Costo de tecnología en celdas compartidas (piloto 30 contra 29, medido):** con la anticipación hubo el doble de extracciones cooperativas (17,499 contra 8,866) y la tecnología avanzó mucho más rápido: el factor T de los niños de 5 a 12 años promedió 2.12 contra 1.26. Cada extracción de un renovable cobra T − 1 de Seguridad (1.12 contra 0.26 por extracción); los niños extrajeron menos veces (~8 contra ~14 al año, estimado) pero pagaron más. Leído en el código (`_T_usable`): quien no tiene esa Seguridad usa T = 1 + su Seguridad y paga toda la que tiene, así que una extracción lo deja en cero. Con la Seguridad en cero entra el piso de la fórmula (P ≈ 1). Deducido: la extracción cooperativa en los no renovables los agota más rápido, sube su nivel y con él la tecnología de todos.

**Código (sin commit):**
- `FORMULA_MENORES_BASICA = True` (por omisión y en el lanzador): menores de 12 sin términos de Estima, amigos ni contactos con amigos.
- `MUERTE_PUNTO_CERO = "logistica"` (por omisión) o `"restar_mitad"`: P = max(0, logística − 0.5).
- **Verificado:** con las dos opciones apagadas, 730 días idénticos al código del piloto 33 (32 archivos; solo cambia la lista de parámetros).

**Tesis:** párrafo nuevo "La fórmula para los menores de 12 años" (Spitz 1945, Bowlby 1969, Harter 2012; los tres nuevos en referencias.bib). Spitz verificado solo en fuentes secundarias; Bowlby y Harter, datos bibliográficos de memoria, sin verificar en esta sesión.

**Pilotos 34-36** (mismas 12 semillas; base = piloto 33; comparación en `resultados_simulacion/_comparacion_33_36/`): 34 = fórmula básica de menores; 36 = restar 0.5 sin la fórmula de menores; 35 = las dos. Sin errores.

| Probabilidad anual de morir, todas las causas | Base (33) | Menores (34) | Restar 0.5 (36) | Ambas (35) | Referencia humana |
|---|---|---|---|---|---|
| 0-1 años | 29 % | 19 % | 6 % | 2 % | ~27 % |
| 1-5 | 7 % | 17 % | 1.3 % | 4 % | — |
| 5-12 | 10 % | 26 % | 4 % | 9 % | ~1 % |
| 12-18 | 23 % | 26 % | 17 % | 16 % | ~1 % |
| 18-30 | 22 % | 22 % | 21 % | 18 % | ~1 % |
| Población final (media de 12; empiezan con 100) | 53 | 39 | 79 | 74 | |
| Fundadores muertos el primer año (de 1,200) | 407 | 488 | 197 | 195 | |

Con restar 0.5 (piloto 36), muertes por año-agente según la causa: por la fórmula sin nada en cero, 0.006-0.017 de 1 a 30 años (0.057 de 0 a 1); por la fórmula con un satisfactor en cero, 0.005-0.045; por falta de Energía, 0.13 de 12 a 18 y 0.19 de 18 a 30.

**Lectura:**
- Restar 0.5 lleva la muerte "por estar debajo de la vara" a ~1 % anual, como la referencia humana, sin parámetros nuevos, y reduce a la mitad las muertes de fundadores del primer año (el problema de arranque). Lo que queda alto de 12 a 30 años es la falta de Energía (13-19 % anual) y, menos, la Seguridad en cero.
- La fórmula básica de menores EMPEORA a los niños de 1 a 12 años en las dos versiones. Medido: entre los niños de 1 a 12 que murieron en la base, el término de Estima valía en promedio +1.65 (protector). Quitarlo los deja sin esa protección. Es otra vez que un término en 0 no es neutral. Sigue activa por omisión (aprobada por el usuario) hasta que decida.

### 20261202 (1) — Motor de probabilidades: punto cero, división entre 52, vara compuesta (discusión, sin código)

**Comentarios del usuario (textuales), primera ronda:**
- "Los agentes que tienen sus niveles justo en la vara de medición, tienen como resultado una razón = 1, por tanto, el ln(1) es cero, entonces D=0. La logística convierte en probabilidad de p=0.5 el valor de D=0. Si esa probabilidad fuera usada en cada sorteo, implicaría un 50% de probabilidad de morir, pero dado que se divide entre 52 (en su momento, arbitrariamente elegí el 52 para suavizarla y, si no recuerdo mal, porque el sorteo es semanal, quizá debamos eliminar esa división) la probabilidad acumulada de morir, acumulada anualmente, resulta ser de 39.3%, muestrame la forma en que llegas a ese valor de 39.3%"
- "Lo que necesito es que el mapeo de D a la logística tenga valores tales que, cuando D=0, la probabilidad esté por debajo de p=0.5, pues los agentes con D=0 están relativamente protegidos y por tanto no debieran tener probabilidad de 0.5.  De ahí mi propuesta restar 0.5, pero sigue siendo arbitraria. La logística debiera desplazarse a la derecha (justificada numéricamente) de modo que un D=0 no implique una probabilidad de 0.5. Creo que eso implicaría "rankear" de algún modo a los agentes para conocer quienes están en los valores extremos de D para que sean los límites superior e inferior de la logística, aunque ya probamos algo similar en algún momento y eso garantizaría que uno de los extremos muera, debiendo ser que únicamente aumenten su probabilidad de muerte. Discutamos este punto, que es el núcleo de la simulación (motor de muerte) junto con el de la reproducción."
- "Con "los hijos/riesgo" te refieres a que esos factores no se están considerando en este ejercicio? Porqué?"

**Respuesta (resumen):** 39.5 % exacto = 1 − (1 − 0.5/52)^52 (el 39.3 % era la aproximación 1 − e^−0.5). Leído en el código: modo "directa", sorteo cada 7 días con P/52, sin acumular. Ranking descartado (mortalidad relativa: el último siempre tendría la P máxima; es el mapeo por cuantiles que sustituyó FIX-AE). Propuesta: P = σ(b·D − c) con c anclado a un dato humano (Gurven y Kaplan 2007, ~1 % anual adulto) y b calibrada. Contrafactual estático con las D del piloto 33 (archivo `33_piloto_base_sugarscape/_posproceso/punto_cero_mortalidad_formula.csv`): base 1 % da 3.7 % (0-1 años), 0.3 % (1-5), 0.6 % (5-12), 5.7 % (12-18), 4.3 % (18-30) de muerte anual por la fórmula. El término de hijos (riesgo) sí está en el modelo; solo se fijó en 0 en la gráfica.

**Comentarios del usuario (textuales), segunda ronda:**
- Sobre "el /52 no es arbitrario y no conviene quitarlo": "Discutamos esto. Yo añadí intencionalmente el 52 para disminuir el tamaño de la probabilidad. El propio cálculo de p resulta de la evaluación _instantánea_ de la situación del agente y por tanto, de su probabilidad de morir en ese momento. ¿Tienes alguna justificación documentada en contrario, para mantener la división por 52?"
- Sobre la conversión exacta: "Considerando lo que mencioné antes sobre dividir por 52, con más razón necesitamos el desplazamiento justificado de la curva logística"
- Sobre "P = σ(b·D − c)": "es una ecuación desarrollada ex profeso para este caso? o está documentada en alguna referencia? De estar documentada, debe añadirse a la tesis junto con su referencia. Explícame brevísimamente el contexto de uso de la ecuación y el resto de las variables que incluye."
- Sobre "la mortalidad de la categoría de referencia": "entonces, debieramos tener otro valor de c para la categoría de menores y de adultos mayores, ¿es así?"
- Sobre "b es la pendiente": "entonces, la ecuación es lineal? si su valor actual es uno, la pendiente es 45grados, correcto? expresa la ecuación en forma de ecuación de una recta o de la curva que corresponda"
- Sobre calibrar b y c con Gurven y Kaplan: "Creo que en alguna parte ya generamos una curva de kaplan-meyer para algo, ¿recuerdas? Explicame brevísiamente la curva de mortalidad de Gurven y Kaplan."
- Ídem: "si la curva de kaplan meyer que actualmente usamos (si no me equivoco) es un insumo para el simulador, ¿debiera ser sustituído por esta curva? Si la curva de kaplan meyer es un resultado ex post del simulador o del analytics como mecanismo de comprobación de algo, debiera cambiarse por esta curva?"
- Sobre "2 números ajustados a unos 6 puntos de edad": "No entendí, inclúyelo en tu explicación brevísima que solicité antes"
- Sobre "contrafactual estático": "No comprendo qué signfica esto"
- Sobre "sin hambre ni otras causas": "no me preocupa el asunto del hambre u otras causas, son resultado de la naturaleza y del modelo"
- Ídem: "Posiblemente, el hambre y otras causas puedan contribuir al ajuste a la curva"
- Sobre asignar el 1 % al agente en su vara (D = 0): "De acuerdo"
- Ídem: "dado que estamos cambiando nuevamente el motor de probabilidades, podríamos probar la comparativa con todas las varas disponibles de forma compuesta (comparativa que me parece más saludable y menos arbitraria que la "comoda")"
- Sobre la simetría reproducción = 1 − muerte: "Probemos qué resultado arroja la reproducción manteniendo su simetría con la de muerte. Según el resultado, probamos un nivel base para la reproducción o no."
- Sobre el riesgo de circularidad: "De acuerdo, lo comenté en un punto anterior. Me parece que estabamos usando como forma de validación indirecta el grado de ajuste a un modelo de Gompertz. Revisemos qué otros mecanismos de validación directa o indirecta pueden aplicarse rápidamente al modelo (aparte del uso de referencias como los lobos en no sé que isla)"
- Sobre "su vara es la más alta de las tres medianas": "pues quizá debamos usar las tres varas juntas, para todos los factores, en ésta nueva prueba"
- Cierre: "Son varias propuestas las que estamos abordando, realicemos las pruebas aplicando una a la vez para tener evidencia de su efecto. Delinea el plan de acción para el ajuste del motor de probabilidades, indícame qué necesitas de mí para resolverlo en la siguiente ronda y para que al terminarla, puedas correr todas las pruebas necesarias. Recuerda mantener registro (y comitearlo de ser el caso) de la discusión hasta el momento"

**Respuesta (resumen):**
- División entre 52: el usuario tiene razón en lo esencial. Una probabilidad solo tiene sentido referida a un intervalo de tiempo; la logística no lo trae. El modelo documentado es el de riesgo en tiempo discreto (Allison 1982; Singer y Willett 2003): logit h = α + Σβ·X, donde h es la probabilidad del evento en UN periodo (aquí, la semana del sorteo). Con c calibrado para la semana, el /52 sobra: queda absorbido en c (≈ ln 52 de diferencia para P chicas). Sin calibrar c, quitar el /52 mata a casi todos.
- La ecuación P = σ(b·D − c) es la regresión logística / modelo de riesgo en tiempo discreto con una sola pendiente común; c es el intercepto (log-momios del periodo para la categoría de referencia). En forma de recta: ln(P/(1−P)) = b·D − c; en probabilidades es una S. Para 1 % anual con sorteo semanal: h = 1 − 0.99^(1/52) = 0.000193, c = ln((1 − h)/h) ≈ 8.55.
- c por edad: técnicamente posible (edad como covariable), pero impondría la curva de edad en lugar de dejarla emerger (misma razón por la que se quitó la edad de la fórmula). Recomendación: un solo c.
- Kaplan-Meier: está en el simulador como motor alternativo de muerte (SISTEMA 3, dic 2025, solo si MuerteProb = False); hoy está apagado. No se sustituye por Gurven como insumo (impondría la mortalidad). En el Analytics la validación ex post es el ajuste a Gompertz; se propone añadir la comparación con la curva Siler de Gurven y Kaplan (h(x) = a1·e^(−b1·x) + a2 + a3·e^(b3·x), Tabla 2, p. 327), que cubre también la infancia.
- Vara compuesta: existen los modos "producto" (suma de los 3 logaritmos, triplica la escala de D) y "promedio" (media de los 3, misma escala); ninguno combinado con franjas vecinas. Se propone "promedio_vecinas".
- Plan de pruebas una a una: ver respuesta del 2 dic 2026; pendiente de decisiones del usuario.

### 20261202 (2) — Plan del motor de probabilidades: vara con todas las varas, logística calibrada sin /52, validación demográfica; pilotos 37-39

**Comentarios del usuario (textuales) que faltaban en la bitácora (1 dic 2026):**
- "no veo respuestas a mis últimas preguntas y comentarios" (se reenvió la respuesta completa).
- "Necesito que gráficamente me expliques el asunto del cálculo de D, luego el cálculo logarítmico y luego el calculo de logístico, necesito ver como se mueven las diferentes posibilidades de situación de los agentes entre una y otra gráfica" (se mostró un gráfico interactivo con cinco situaciones: agente típico, justo en su vara, Seguridad en cero, bebé sin contactos, un poco abajo en todo).

**Comentarios del usuario (textuales), 2 dic 2026:**
- Sobre "Promedio (media de las tres)...": "espero explicarme, con un ejemplo: en lugar de tener una razón de energía para sumar a D, tendríamos tantas razones de energía como varas haya disponibles. Todas esas razones para cada factor se consideran para el cálculo"
- Sobre el registro: "Revisa si faltan comentarios y discusiones y añádelos a la bitácora"
- Sobre quitar el /52: "estoy aceptando la calibración de c, por lo que el 52 se quita"
- Sobre "P es la probabilidad del evento en el intervalo, aquí morir en la semana": "de acuerdo, solo puntualicemos que es semanal porque el sorteo es semanal, no por dividirlo entre 52"
- Sobre "forrajeros": "qué es esto?"
- Sobre los mecanismos de validación independientes: "consideremos usar esos mecanismos, tanto en el analytics como en la tesis, hay que adaptar lo necesario en el simulador para tener los datos suficientes"
- "Adapta el plan considerando mis comentarios anteriores y ejecútalo, salvo que tengas alguna duda que yo deba responder o requieras información de mi parte"

**Decisiones tomadas con las recomendaciones del 2 dic (el usuario pidió ejecutar sin más preguntas):** fórmula básica de menores apagada en estas pruebas (igual que el piloto 33); un solo c para todas las edades; c anclado al 1 % anual en D = 0; calibración contra la curva de Siler del promedio de cazadores-recolectores (Gurven y Kaplan 2007), todas las causas; referencia de fecundidad buscada y verificada (Kaplan et al. 2000).

**Código (simulador):**
- Modo de vara `producto_vecinas`: un log(razón) por cada vara disponible (semilla, población actual, generación de los padres; 2 en contactos con amigos) para los 8 términos, incluido el de hijos, con las franjas de edad completadas con vecinas.
- `MUERTE_PUNTO_CERO = "calibrada"`: P_semana = 1/(1+e^−(b·D − c)), sin dividir entre 52 (semanal porque el sorteo es semanal). c = ln((1−h)/h), h = 1 − (1 − MUERTE_BASE_ANUAL)^(1/52); con 0.01, c = 8.5513. b = `MUERTE_PENDIENTE_B` (1). Reproducción simétrica: logit P_repro_semana = b·(protección − riesgo) + c + corrección por dilución, o con nivel base propio si `REPRO_BASE_ANUAL` > 0.
- Registro nuevo `nacimientos_S*.csv` (tick, progenitor, edad del progenitor, hijos previos, último parto, pareja, hijo).
- **Verificado:** con las opciones nuevas apagadas, 730 días idénticos al código anterior (33 de 33 archivos; solo cambia la lista de parámetros y aparece el registro de nacimientos).

**Analytics:** `vd_validacion_demografica` (`--validacion-demografica nombre=carpeta ... --salida`): mortalidad anual por franja desde el día 365 contra Siler (h(x) = 0.422·e^−1.131x + 0.013 + 1.47e−4·e^0.086x, promedio de cazadores-recolectores, Gurven y Kaplan 2007, Tabla 2, p. 327; parámetros leídos en el PDF) con un puntaje de ajuste (raíz del promedio de (ln q_modelo − ln q_ref)²), supervivencia a 15 años (ref. 0.60), intervalo entre nacimientos (ref. 41.3 meses), edad al primer hijo (ref. 19.7) y al parir (ref. último hijo 39.0) de Kaplan, Hill, Lancaster y Hurtado (2000), Tabla 1, p. 158, crecimiento anual de la población y coeficiente de variación entre semillas. Las causas de muerte NO se usan: en Gurven y Kaplan (Tabla 5) más de la mitad son enfermedades, que el modelo no tiene.

**Medido, pilotos 33 y 36 (12 semillas, desde el día 365):** puntaje de ajuste a Siler 1.68 (33) y 1.81 (36) (≈ 5-6 veces la referencia en promedio, por exceso de 12 a 30 años); supervivencia a 15 años 0.21 y 0.41 (ref. 0.60); intervalo entre nacimientos, mediana 25 y 24 meses (ref. 41.3); crecimiento anual −3.0 % y −1.2 %.

**Pilotos 37-39** (lanzados el 2 dic; mismas 12 semillas, base = piloto 33): 37 = solo vara con todas las varas; 38 = solo logística calibrada (c = 8.55, b = 1, reproducción simétrica); 39 = los dos.

**Resultados, pilotos 37-39 (medido; 12 semillas; desde el día 365; comparación en `resultados_simulacion/_validacion_33_39/`):**

| Probabilidad anual de morir, todas las causas | Base (33) | Todas las varas (37) | Calibrada (38) | Las dos (39) | Siler, cazadores-recolectores |
|---|---|---|---|---|---|
| 0-1 años | 29 % | 58 % | 7.7 % | 100 % | 23 % |
| 1-5 | 2.8 % | 24 % | 7.1 % | 20 % | 4.2 % |
| 5-12 | 7.1 % | 10 % | 11 % | 29 % | 1.3 % |
| 12-18 | 18 % | 19 % | 24 % | 18 % | 1.3 % |
| 18-30 | 18 % | 18 % | 40 % | 10 % | 1.4 % |
| Puntaje de ajuste a Siler (0 = igual) | 1.68 | 1.98 | 2.24 | 2.21 | |
| Población final (media; empiezan con 100) | 53 | 24 | 206 | 14 | |
| Nacimientos (12 corridas) | 530 | 491 | 3,920 | 7,517 | |
| Intervalo entre nacimientos, mediana (meses) | 25 | 19 | 1.4 | 0.5 | 41.3 (Kaplan et al. 2000) |

**Lectura:**
- 37: con la logística sin desplazar, sumar tres logaritmos por factor triplica D y castiga más a quien está por debajo de sus varas: empeora todas las edades. No juzga la vara en sí: la escala cambió junto con ella.
- 38: la fórmula calibrada casi deja de matar adultos (12-30 años: 24 muertes por la fórmula contra 204 en la base), pero la reproducción simétrica se dispara: un nacimiento cada 1.4 meses por progenitor. Los adultos mueren de hambre (356 muertes por falta de Energía contra 178 en la base) porque cada parto les cobra la dote de Energía y Seguridad. Con eso se cumple la condición que el usuario fijó: la reproducción necesita su propio nivel base.
- 39: las dos cosas juntas son catastróficas (mueren todos los bebés): D triplicado con b = 1 y reproducción desbocada.
- Hallazgo lateral (leído en el código): no hay gestación; un agente puede parir cada pocas semanas. El intervalo humano mínimo incluye ~9 meses de embarazo.

**Paso siguiente decidido (según el plan, sin nueva consulta):** pilotos 40 y 41.
- 40 = 38 con nivel base propio de la reproducción: 25 % anual con D = 0, deducido del intervalo de Kaplan et al. (2000): 12/41.3 = 0.29 nacimientos por año, 1 − e^−0.29 = 0.25. Con nivel base propio NO se suma la corrección por dilución (la probabilidad ya está anclada por agente en edad fértil; sumarla contaría dos veces).
- 41 = 40 con todas las varas y b = 1/3, para comparar solo la vara a la misma escala de D.

**Comentario del usuario (textual), 2 dic 2026, durante las corridas:** "Recuerdo que tenemos un apéndice o sección en la tesis en que se incluyen las metodologías y técnicas usadas, deben añadirse las de reciente inclusión"

**Tesis, Apéndice "Glosario de Técnicas Analíticas":** entradas nuevas: riesgo en tiempo discreto (regresión logística por periodo), conversión entre tasa y probabilidad, modelo de Siler, tabla de vida del periodo, riesgos competitivos, contrafactual estático, modelado orientado a patrones y calibración. Corregida la entrada "Hazard acumulado" (el hazard es una tasa, no una probabilidad). Gini y CV mencionan ahora la tecnología. referencias.bib: Allison1982, SingerWillett2003, Hosmer2013, Siler1979, Kaplan2000 (verificado en el PDF, Tabla 1, p. 158), Grimm2005, Putter2007 (los demás, datos de memoria sin verificar). Tesis sin compilar.

**Piloto 40 (medido con 10 de 12 semillas; el 41 sigue corriendo):** el nivel base propio de la reproducción NO frenó los nacimientos: intervalo mediano 1.2 meses, 3,489 nacimientos, crecimiento +8 % anual; muertes de 12 a 30 años: 341 por falta de Energía, 103 por la fórmula. Causa (medida en `distribucion_D`): el agente fértil típico NO está en D = 0 sino en D ≈ −6 a −7 (piloto 33) o hasta ≈ −10 (piloto 38). Con b = 1, cada punto de D por debajo de cero multiplica los momios de reproducirse por e (2.7): con D = −7 el 25 % anual de la vara se vuelve ~70 % SEMANAL. Anclar en D = 0 funciona para la muerte (el típico casi no muere por la fórmula) pero no para la reproducción, porque ahí el típico es justo quien más se reproduce. Hallazgo lateral: no hay gestación (leído en el código). Decisión pendiente del usuario: cómo anclar la reproducción.

**Pilotos 40 (12 semillas completas) y 41 (medido, 2 dic 2026; salida en `resultados_simulacion/_validacion_33_41`):**

| Medida (desde el día 365, 12 semillas) | 33 base | 38 calibrada | 40 calibrada + repro propia | 41 = 40 + todas las varas, b = 1/3 | Referencia |
|---|---|---|---|---|---|
| Prob. anual de morir 0-1 años | 29 % | 7.7 % | 6.1 % | 93 % | 23 % (Siler) |
| Prob. anual de morir 18-30 años | 18 % | 40 % | 35 % | 24 % | 1.4 % (Siler) |
| Supervivencia a 15 años | 0.21 | 0.14 | 0.09 | 0.006 | 0.60 (Kaplan et al. 2000) |
| Nacimientos (12 corridas) | 530 | 3,920 | 4,391 | 7,873 | |
| Intervalo entre nacimientos, mediana (meses) | 25 | 1.4 | 1.2 | 0.7 | 41.3 |
| Población final media (empiezan con 100) | 53 | 206 | 216 | 91 | |

Muertes por causa desde el día 365 (12 corridas): en 41 la fórmula mata 5,933 bebés de menos de un año (en 40: 242) y el hambre casi desaparece en 1-12 años (117 contra 1,673 en 40). De 12 a 30 años: 41 tiene 166 por hambre y 305 por la fórmula (40: 345 y 103).
Lectura: con todas las varas y b = 1/3, el recién nacido queda muy por debajo de alguna vara y muere por la fórmula casi de inmediato. Deducido, sin verificar cuál vara lo causa (probable: la vara de vecinas, que compara al bebé con agentes de su vecindad). La reproducción sigue desbocada en todas las variantes calibradas. Sigue pendiente la decisión del usuario sobre cómo anclar la reproducción.

### 20261202 (3) — Comentarios del usuario a los pilotos 37-41 y respuestas (sin código)

**Comentarios del usuario (textuales), 2 dic 2026:**
- (sobre "Gestación de 9 meses y nivel base calibrado") "pero sí tenemos un periodo de nueve meses programado, revisalo y confirma."
- (sobre "Hoy el modelo no tiene embarazo") "recuerdo que metimos un periodo relacionado con la reproducción"
- (sobre "producto_vecinas") "pero no es un producto"
- (sobre "El término de hijos va incluido") "todos los terminos de las ecuaciones originales pero con sus respectivas varas, correcto?"
- (sobre usar "cazadores-recolectores") "no, no, está bien, solo quería aclararlo"
- (sobre el tablero de validación demográfica) "quiero esas tablas y contextos en la tesis"
- (sobre "las causas de muerte no sirven para comparar") "Entiendo, pero podemos determinar cuál(es) fue(ron) los factores de mayor impacto en el sorteo de muerte, además de si resultó de falta de energía"
- (sobre el Glosario de Técnicas Analíticas) "este glosario debe tener la profundidad y detalle suficientes para servirme como guía de estudio"
- (sobre "mueren de hambre por pagar la dote") "Con killswitch activado?"
- (sobre "La logística calibrada (38) sí funciona para la muerte") "Pero veo que las probabilidades de muerte que resultan de ella son mucho mayores a la de forrajeros"
- (sobre "anclar en D = 0") "a qué te refieres con \"anclar\"?"
- (sobre el nivel base propio que no frenó los nacimientos) "Me parece que debemos primero ajustar la curva/ecuación de probabilidad de muerte y luego hacerlo con la de reproducción, ¿eso se puede o deben ser ajustes simultáneos?"
- (sobre la verificación de identidad del código) "continua haciendo las pruebas de este tipo en los pilotos subsecuentes, pero en lo sucesivo infórmame únicamente cuando _no_ de exactamente lo mismo que antes"
- (sobre la tabla 0-1 y 18-30 años) "yo veo estos valores extremadamente diferentes respecto a los de forrajeros y tengo la impresión de que no lo percibes así"
- (sobre la sospecha de la vara de vecinas) "¿se puede apagar vecinas solo para probar qué sucede con todas las varas?"
- (sobre "su efecto se mezcla con la reproducción desbocada") "no me queda claro porqué dices que se mezcla, porque estamos midiendo la probablidad de muerte resultante del motor de probabilidades respecto de forrajeros"
- "responde primero"

**Verificado en el código:**
- Gestación: el simulador en Python NO tiene espera entre partos. Las únicas compuertas son la edad (12-55 años) y el sorteo semanal (`_check_reproduction_hazard_acumulado`, `_ejecutar_reproduccion`). La memoria del usuario es correcta para versiones anteriores: la historia del archivo registra "gestación de 9 meses" en la versión NetLogo del 5 may 2025, y la fórmula de reproducción tuvo un factor "cooldown reproductivo" que se quitó el 10 feb 2026 por "no estar en la especificación". Medido: intervalos medianos de 0.7 a 1.4 meses en 38-41, imposibles con gestación.
- KillSwitch: apagado (False) en todos los pilotos (parametros_simulacion de 33, 40 y 41). Las muertes por hambre no vienen del robo total.
- "producto": cada vara aporta su propio log(razón) y se suman. La suma de logaritmos es el logaritmo del producto de las razones, de ahí el nombre que el código usa desde ago 2026. Es lo que el usuario describió.
- Términos con todas las varas: Energía, Seguridad, Social, Estima, familiares, amigos, contactos con amigos (2 varas) e hijos (3 varas porque MaxCrias = 0).
- CORRECCIÓN: en "producto_vecinas", "vecinas" son las FRANJAS DE EDAD vecinas que completan una franja con poca gente, no los vecinos del mapa. La sospecha anterior ("compara al bebé con los agentes de su vecindad") estaba mal planteada.

**Medido: probabilidad anual de morir por causa (%, desde el día 365, 12 semillas; tasas sobre los años-agente de cada franja):**

| Franja | 33 fórmula | 33 hambre | 38 fórmula | 38 hambre | 40 fórmula | 40 hambre | 41 fórmula | 41 hambre | Siler (todas las causas) |
|---|---|---|---|---|---|---|---|---|---|
| 0-1 | 29.3 | 0 | 7.7 | 0 | 6.1 | 0 | 93.2 | 0 | 23.3 |
| 1-5 | 2.7 | 0.2 | 1.7 | 5.5 | 2.1 | 9.2 | 17.7 | 0.8 | 4.2 |
| 5-12 | 5.8 | 1.4 | 1.1 | 9.6 | 1.3 | 13.4 | 8.8 | 2.8 | 1.3 |
| 12-18 | 11.0 | 8.0 | 2.0 | 22.2 | 6.8 | 18.1 | 17.0 | 8.0 | 1.3 |
| 18-30 | 9.3 | 9.7 | 2.4 | 38.1 | 7.9 | 29.1 | 15.3 | 10.5 | 1.4 |

Lectura: en 38 la fórmula sola queda del mismo orden que Siler (2.4 % contra 1.4 % de 18 a 30 años); el exceso enorme (40 % total) es hambre. Por eso "se mezcla": la tabla de validación mide todas las causas, y el hambre depende de cuántos hijos hay que pagar. Además, con riesgos competitivos la tasa por fórmula está subestimada (quien muere de hambre ya no puede morir por la fórmula).

### 20261202 (4) — Autorización para la noche: calibrar los motores de probabilidad

**Comentario del usuario (textual), 2 dic 2026:** "Me voy a dormir. Guarda lo que tenemos hasta el momento. Tienes autorizado haber todo aquello que simultáneamente cumpla las siguientes condiciones: a) lo que consideres necesario, b) que esté justificado en referencias serias, c) que sean congruente con el modelo, d) que sea congruente con los criterios aplicados hasta ahora. Lo anterior para alcanzar el objetivo de que los motores de probabilidad den resultados razonables y congruentes con el modelo programado. Dudas? Una última ronda"

**Respuestas del usuario a las tres preguntas (alcance, un solo c o uno por edad, juicio por todas las causas o solo fórmula), textuales:**
1. "Revisa toda la información disponible y modifica todo lo que necesites tocar, incluyendo los valores por omisión que usan las corridas oficiales. TODO LO QUE NECESITES REVISAR Y TODO LO QUE NECESITES TOCAR."
2. y 3. "Considera la respuesta 1 y \" Tienes autorizado haber todo aquello que simultáneamente cumpla las siguientes condiciones: a) lo que consideres necesario, b) que esté justificado en referencias serias, c) que sean congruente con el modelo, d) que sea congruente con los criterios aplicados hasta ahora. Lo anterior para alcanzar el objetivo de que los motores de probabilidad den resultados razonables congrventes con el modelo programado.\""

**Decisiones tomadas por Claude bajo esa autorización (justificación):**
- Un solo c para todas las edades: la forma por edad de la curva debe emerger del modelo para que Siler siga sirviendo de validación (Grimm et al. 2005: un patrón usado para calibrar no valida).
- Juicio por todas las causas (fórmula + hambre) contra Siler; la separación por causa solo diagnostica (criterio ya expresado por el usuario: "Posiblemente, el hambre y otras causas puedan contribuir al ajuste a la curva").

### 20261202 (5) — Noche: hallazgos, cambios al simulador y ronda 1 de calibración

**Medido (perfil_muerte, pilotos 38 y 41, muertes por el sorteo desde el día 365):** casi todas las muertes por la fórmula ocurren con la Seguridad en cero. En el 38, 193 de 211 bebés (0-1) y 22 de 24 agentes de 12-30 murieron con el término de Seguridad en el piso (log(0.001) = −6.91; −20.7 con todas las varas). La fórmula funciona en la práctica como un detector de "Seguridad en cero".

**Medido (41, todas las varas):** los bebés que mueren tienen los términos de Social (−3.1), Estima (−4.3) y contactos con amigos (−4.8) muy negativos, contra ~0 en el 38. Con todas las varas el bebé se compara también con varas que vienen de adultos (fundadores y generación de los padres); el modo de la línea base ("comoda") se quedaba con la vara más benévola y lo esquivaba. Decisión (bajo la autorización): la vara se queda en "bandas_vecinas"; la vara con todas las varas se descarta por medición (93 % de mortalidad infantil) y porque compara a los bebés con adultos, lo que contradice el criterio de coetaneidad (compararse con los de su edad) aplicado hasta ahora.

**Meta de fecundidad (Gurven y Kaplan 2007, p. 347, verificado en el PDF):** forrajeros, TFR = 5.7 hijos por mujer, supervivencia a 15 = 0.55, crecimiento observado ~1 % anual. Cada agente se reproduce solo y representa a una persona: la meta por agente es 5.7 / 2 = 2.85 hijos (fecundidad total por agente). El intervalo de 41.3 meses de Kaplan et al. (2000) es por mujer: por agente equivale a ~83 meses. Medido: pilotos 38 y 40 dan 47 y 74 hijos por agente (16-26 veces la meta).

**Simulador:**
- `GESTACION_DIAS = 273` (por omisión, nuevo): nadie pare dos veces en menos de 273 días (embarazo humano ~268-280 días, Jukic et al. 2013). No modela la concepción.
- `REPRO_C` (None por omisión): ordenada al origen de la recta de reproducción dada directamente; sin corrección por dilución.
- `distribucion_D` registra ahora de −40 a +40 (antes ±10: se amontonaban en el borde).
- Verificado: con GESTACION_DIAS = 0, 33 de 36 archivos idénticos en 730 días; difieren solo distribucion_D (intervalo más ancho), parametros_simulacion y resultado.json.

**Analytics (`--validacion-demografica`):** probabilidad de morir separada en fórmula y otras causas; fecundidad total por agente (meta 2.85); crecimiento (meta 0.01); términos de la fórmula al morir por franja (`validacion_terminos_muerte_formula.csv`).

**Ronda 1 (pilotos 42-44, 8 semillas, 3,650 días):** muerte calibrada (b = 1, 1 % anual en D = 0), fórmula de menores apagada, bandas_vecinas, gestación 273 días, REPRO_C = −9, −12 y −15. Por qué esos valores: corrigiendo el piloto 40 por la razón de momios sale −9; con la distribución de D del piloto 33 sale −15 (con agentes que saturan, la corrección por momios se queda corta).

**Aclaración del usuario (textual), 2 dic 2026, noche:** "Creo que no me expliqué adecuadamente. Usa esto para optimizar el modelo en general: 1. Revisa toda la información disponible y modifica todo lo que necesites tocar, incluyendo los valores por omisión que usan las corridas oficiales. TODO LO QUE NECESITES REVISAR Y TODO LO QUE NECESITES TOCAR. 2. Considera la respuesta 1 y \" Tienes autorizado haber todo aquello que simultáneamente cumpla las siguientes condiciones: a) lo que consideres necesario, b) que esté justificado en referencias serias, c) que sean congruente con el modelo, d) que sea congruente con los criterios aplicados hasta ahora. Lo anterior para alcanzar el objetivo de que los motores de probabilidad den resultados razonables congrventes con el modelo programado.\" 3. (igual que 2)"

Interpretación: el alcance no se limita a los motores de probabilidad (intercepto, pendiente, vara, gestación). Incluye cualquier regla del modelo (energía, dote, Seguridad, tecnología, valores por omisión) cuyo cambio cumpla las cuatro condiciones y ayude a que los motores den resultados razonables.

**Ronda 1, resultados medidos (8 semillas, desde el día 365; muerte b = 1, 1 % anual en D = 0):**

| Medida | 42 (REPRO_C = −9) | 43 (−12) | 44 (−15) | Referencia |
|---|---|---|---|---|
| Fecundidad total por agente | 26.3 | 17.8 | 1.8 | 2.85 |
| Intervalo entre nacimientos, mediana (meses) | 10.6 | 12.0 | 20.5 | ~83 por agente |
| Edad media al primer hijo | 14.1 | 13.8 | 13.5 | 19.7 |
| Crecimiento anual | +11.7 % | +5.5 % | −3.3 % | ~1 % |
| Población final media | 257 | 156 | 70 | |
| Supervivencia a 15 años | 0.26 | 0.51 | 0.65 | 0.55-0.60 |
| Muerte anual 0-1 (todas / fórmula) | 6.6 / 6.6 % | 4.5 / 4.5 % | 10.5 / 10.5 % | 23 % |
| Muerte anual 5-12 | 11.3 % | 3.4 % | 1.4 % | 1.3 % |
| Muerte anual 12-18 (todas / fórmula) | 9.7 / 7.3 % | 11.3 / 8.8 % | 6.3 / 4.9 % | 1.3 % |
| Muerte anual 18-30 (todas / fórmula) | 7.4 / 4.1 % | 9.7 / 6.1 % | 6.2 / 5.7 % | 1.4 % |
| Puntaje contra Siler | 1.47 | 1.69 | 1.31 | 0 |

Lectura:
- Con la reproducción cerca de la meta (44), el hambre de los niños desaparece (5-12 años: 1.4 %, igual que Siler) y la supervivencia a 15 años queda en el rango humano. Confirma que la sobrepoblación por reproducción desbocada causaba el hambre.
- Medido: en corridas de 10 años con fundadores de 12 años, TODAS las muertes de 12 a 30 años son de fundadores (ningún nacido llega a 12). Esa franja mide un artefacto de arranque (fundadores sin familia), no a los adultos nacidos en la simulación. La validación adulta requiere corridas más largas.
- Los de 12-30 que mueren por la fórmula tienen la Seguridad Y el Social en el piso (mediana de ambos términos −6.91, piloto 44). El piso ε = 10⁻³ (parámetro escondido) domina la mortalidad adulta.
- Muertes infantiles por debajo de Siler (5-10 % contra 23 %): entre los cazadores-recolectores la mayoría de esas muertes son por enfermedad, que el modelo no tiene.
- Edad al primer hijo 13.5-14 contra 19.7: el modelo permite reproducirse desde los 12 años; no hay subfecundidad adolescente.

**Ronda 2 (pilotos 45-48):** REPRO_C recalculado por contrafactual estático para cada pendiente (misma fecundidad que 44 × 2.85/1.81). (b, nivel base, REPRO_C): 45 = (1, 1 %, −14.4); 46 = (0.5, 4 %, −9.5); 47 = (0.6, 4 %, −10.4); 48 = (0.75, 2 %, −11.8). Elegidas con el contrafactual de la muerte sobre el piloto 44 (mejor puntaje con b = 0.5 y 4 %).

**Ronda 2, resultados medidos (8 semillas, desde el día 365; carpeta `_validacion_ronda2`):**

| Medida | 45 (b=1, 1 %) | 46 (b=0.5, 4 %) | 47 (b=0.6, 4 %) | 48 (b=0.75, 2 %) | Referencia |
|---|---|---|---|---|---|
| Puntaje contra Siler | 1.32 | 1.62 | 1.59 | 1.52 | 0 |
| Supervivencia a 15 años | 0.67 | 0.56 | 0.47 | 0.63 | 0.55-0.60 |
| Muerte anual 0-1 / 5-12 | 5.6 / 1.8 % | 3.6 / 1.7 % | 6.6 / 3.0 % | 7.2 / 1.3 % | 23 / 1.3 % |
| Muerte anual 12-18 / 18-30 | 5.9 / 7.3 % | 11.3 / 9.8 % | 12.1 / 9.7 % | 8.8 / 7.8 % | 1.3 / 1.4 % |
| Fecundidad total por agente | 3.4 | 4.4 | 4.0 | 3.9 | 2.85 |
| Crecimiento anual | −2.6 % | −3.7 % | −4.5 % | −2.7 % | ~1 % |
| Edad media al primer hijo | 15.3 | 16.9 | 17.0 | 16.0 | 19.7 |

Lectura: el contrafactual estático se equivocó (como se advirtió): bajar la pendiente aumentó el hambre de 12 a 45 años y empeoró el ajuste. Se queda b = 1 y el nivel base de 1 % de Gurven y Kaplan: así la fórmula de muerte no tiene parámetros calibrados (b = 1 es el peso que ya tenían todos los términos y c sale de un dato publicado), y solo REPRO_C se calibra. REPRO_C siguiente = −14.4 + ln(2.85/3.45) = −14.6.

**Ronda 3 (piloto 49):** la configuración elegida a 30 años (10,950 días, 8 semillas), para medir la mortalidad de los adultos NACIDOS en la simulación, que en 10 años no existen.

**Ronda 3, resultados medidos (piloto 49, 8 semillas, 30 años, desde el día 365; carpeta `_validacion_ronda3`):**

| Medida | 49 | Referencia |
|---|---|---|
| Fecundidad total por agente | 13.9 | 2.85 |
| Intervalo entre nacimientos, mediana (meses) | 12.7 | 41.3 por mujer |
| Crecimiento anual | +2.4 % | ~1 % |
| Población final media (CV entre semillas) | 190 (0.08) | |
| Supervivencia a 15 años | 0.17 | 0.55-0.60 |
| Muerte anual 5-12, solo nacidos | 21.6 % (casi todo hambre) | 1.3 % |
| Muerte anual 12-18 / 18-30, solo nacidos | 1.0 / 3.2 % (496 y 187 años-agente) | 1.3 / 1.4 % |
| Puntaje contra Siler (todos / solo nacidos) | 1.35 / 1.37 | 0 |

Deriva medida año por año (nuevo `validacion_deriva_anual.csv`, función `vd_deriva_anual` del Analytics):

| Año | Población | Prob. SEMANAL de reproducirse (fértiles) | Nacimientos por agente fértil y año | Seguridad media | Social media |
|---|---|---|---|---|---|
| 5 | 85 | 0.001 | 0.02 | 12.9 | 227 |
| 10 | 70 | 0.017 | 0.15 | 13.4 | 400 |
| 15 | 100 | 0.040 | 0.30 | 13.6 | 480 |
| 20 | 165 | 0.242 | 0.68 | 7.6 | 626 |
| 25 | 195 | 0.458 | 0.62 | 2.0 | 694 |

Lectura:
- REPRO_C calibrado en 10 años NO sirve a 30: la probabilidad de reproducirse sube sola con los años (de 0.1 % a 55 % semanal). El motor no es estacionario.
- Leído en el código: con la vara "más cómoda" (la menor de tres referencias: semilla, población actual, cohorte anterior), los satisfactores que se acumulan (Social pasa de 23 a 800) se comparan contra la semilla del día 0, y los que se desploman (Seguridad baja a 0.85) se comparan contra una población actual igual de pobre. Las dos cosas suben D con el tiempo. Deducido: es la privación relativa del diseño (coetaneidad), no un error de programación.
- Con la reproducción al tope biológico (un parto cada 12.7 meses, solo limitado por la gestación), la población crece hasta que el hambre de los niños la frena (21.6 % anual a los 5-12). Es regulación malthusiana por hambre infantil, no el patrón de los cazadores-recolectores.
- El freno biológico que falta es la infertilidad de la lactancia. Verificado en las fuentes: marco de Bongaarts (Rodríguez, notas de demografía de Princeton, 2017): intervalo entre nacimientos = i + 7.5 (espera a la concepción) + 2 (pérdidas) + 9 (gestación) meses, con i (infecundidad posparto) entre 1.5 meses y dos años según la lactancia; Konner y Worthman (1980, Science 207): amenorrea de 10 a 18 meses en madres que amamantan, destete !Kung hacia los 3.5 años, intervalos de más de 3 años donde se desteta tarde. Con 41.3 meses (Gurven y Kaplan 2007): i = 41.3 − 18.5 = 22.8 meses = 694 días.

**20261203 (madrugada) — nuevo parámetro INFECUNDIDAD_POSPARTO_DIAS** (simulador): días que se suman a GESTACION_DIAS antes de que el agente vuelva al sorteo de reproducción. Por omisión 0 mientras se prueba (con 0 todo queda igual que antes). La espera a la concepción y las pérdidas no se suman: las produce el sorteo semanal.

**Ronda 4 (pilotos 50-51, 4 semillas cada uno, 30 años):** configuración de la ronda 3 + INFECUNDIDAD_POSPARTO_DIAS = 694. 50: REPRO_C = −14.6; 51: REPRO_C = −16.0.

**Ronda 4, resultados medidos (4 semillas por piloto, 30 años, desde el día 365; carpeta `_validacion_ronda4`):**

| Medida | 49 (sin infertilidad, −14.6) | 50 (694 días, −14.6) | 51 (694 días, −16.0) | Referencia |
|---|---|---|---|---|
| Puntaje contra Siler (todos / solo nacidos) | 1.35 / 1.37 | 1.24 / 1.23 | 0.97 / 1.00 | 0 |
| Supervivencia a 15 años | 0.17 | 0.40 | 0.59 | 0.55-0.60 |
| Muerte anual 5-12 / 18-30 | 16.8 / 5.3 % | 7.9 / 4.8 % | 4.4 / 3.8 % | 1.3 / 1.4 % |
| Fecundidad total por agente | 13.9 | 7.1 | 4.24 | 2.85 |
| Intervalo entre nacimientos, mediana (meses) | 12.7 | 38.2 | 44.1 | 41.3 por mujer |
| Edad media al primer hijo | 16.7 | 16.4 | 22.1 | 19.7 |
| Crecimiento anual | +2.4 % | +1.6 % | +1.2 % | ~1 % |
| Población final (CV) | 190 (0.08) | 147 (0.09) | 132 (0.07) | |
| Nacimientos en los primeros 10 años, por semilla | 16 | 13 | 4 | |

Lectura:
- 51 es el mejor ajuste conjunto. La infertilidad de la lactancia (valor de la literatura, no ajustado) acercó a la vez intervalo, primer hijo, supervivencia a 15 años y crecimiento, que no se usaron para calibrar.
- La fecundidad total (4.24) sigue arriba de 2.85, pero esa cifra suma tasas por edad como si todos vivieran hasta los 55, y los adultos del modelo mueren 2-3 veces más que en Siler; el crecimiento (1.2 %) es la medida más fiel del balance. No se baja más REPRO_C.
- La deriva persiste (probabilidad semanal de reproducirse 0.2 % en el año 10, 13-22 % en los años 20-25), pero frenada: el tope biológico de un parto cada ~32 meses impide la explosión.
- En 10 años casi no hay nacimientos (4 por semilla): las corridas oficiales de 10 años miden sobre todo el arranque de los fundadores. La población al día 3,650 es casi igual en todas las configuraciones (72-78).

**20261203 (madrugada) — valores por omisión cambiados (simulador y lanzador OFAT), con la autorización nocturna del usuario:**
- `MUERTE_PUNTO_CERO`: "logistica" → "calibrada" (b = 1, MUERTE_BASE_ANUAL = 0.01, ya eran los valores por omisión).
- `REPRO_C`: None → −16.0.
- `INFECUNDIDAD_POSPARTO_DIAS`: 0 → 694 (nuevo). `GESTACION_DIAS` = 273 ya estaba.
- `FORMULA_MENORES_BASICA`: True → False, en el simulador y en `BASE` del lanzador OFAT. Motivo medido: con la fórmula calibrada, quitar Estima, amigos y contactos a los menores les subía la mortalidad (pilotos 33 y 34); las rondas 42-51 se hicieron con False. El usuario había aprobado True el 1 dic: queda a su revisión.
- Prueba de identidad (730 días, semilla 1011201): código anterior contra nuevo con INFECUNDIDAD = 0 → 32 de 33 archivos idénticos (solo cambia parametros_simulacion, que ahora registra el parámetro nuevo); configuración del piloto 51 explícita contra los nuevos valores por omisión sin nada extra → 33 de 33 idénticos.
- Tesis: párrafo del motor calibrado con la infertilidad posterior al parto, el párrafo de menores de 12 actualizado, tabla nueva `tab:rondas_calibracion` en el tablero de validación; 13 filas de `tab:referencias_validacion` terminaban con una sola barra y se corrigieron. Compila: 179 páginas.
- Bibliografía: KonnerWorthman1980 (verificado en el PDF), Rodriguez2017 (verificado), Bongaarts1978 (datos de memoria, sin verificar).

### 20261203 (2) — Las tres formas de combinar las varas: ronda 5

**Comentarios del usuario (textuales), 3 dic 2026:**
- "Explícame brevemente y en lenguaje ciudadano los cambios aplicados."
- "habíamos acordado que se usarán simultáneamente las tres varas, qué pasó?" (Respuesta: el modo `producto_vecinas` se programó el 2 dic y se probó en los pilotos 37 y 41, pero nunca fue la línea base; la noche del 2 al 3 dic Claude lo descartó con el piloto 41, que se corrió con el motor sin calibrar, y no lo dijo con claridad en el resumen. Esa prueba no basta para descartarlo.)
- "Tiene sentido medir con las tres varas simultáneamente?" (Respuesta: sí, promediadas. La suma cuenta varias veces la misma desventaja porque la población actual y la generación de los padres son casi la misma gente. La más cómoda escoge siempre la comparación favorable y es fuente de la deriva.)
- "Prueba las tres opciones (suma, promedio y la más cómoda) y veamos sus resultados. Recuérdame cuáles son las tres varas. Me parece que el peso de los fundadores debiera disminuir al avanzar el tiempo, tanto en la suma como en el promedio. Qué piensas?"

**Código (simulador):**
- Modo nuevo `COETANEIDAD_MODO="promedio_vecinas"`: las tres varas, cada una con un tercio (media de los log(razón)), con franjas completadas con vecinas. Faltaba para comparar las tres combinaciones con el mismo tipo de franja.
- Parámetro nuevo `PESO_FUNDADORES` ("fijo" por omisión, "memoria_viva"). Con "memoria_viva", en suma y promedio la vara de los fundadores pesa la fracción de fundadores (generación 0) entre los vivos de ese día: 1 el día 0, 0 cuando ya no queda ninguno. Las otras dos varas pesan 1. Suma: Σ w·log. Promedio: Σ w·log / Σ w. Sin constante nueva. No afecta a "comoda".
- Prueba de identidad (730 días, semilla 1011201): código anterior contra nuevo, con la línea base y con `producto_vecinas`: solo cambia `parametros_simulacion` (registra el parámetro nuevo).

**Ronda 5 (pilotos 52-55, 4 semillas, 30 años; resto igual al piloto 51; la más cómoda es el piloto 51):** 52 suma, 53 promedio, 54 suma con memoria viva, 55 promedio con memoria viva. REPRO_C = −16 y b = 1 en todos: se compara la vara a motor fijo, sin recalibrar.

**Ronda 5, resultados medidos (4 semillas, 30 años, desde el día 365; carpeta `resultados_simulacion/_validacion_ronda5`):**

| Medida | Más cómoda (51) | Suma (52) | Promedio (53) | Suma + memoria viva (54) | Promedio + memoria viva (55) | Referencia |
|---|---|---|---|---|---|---|
| Nacimientos (4 semillas, 30 años) | 546 | 661 | 3 | 653 | 3 | |
| Muerte en el primer año | 9 % | 100 % | 100 % (3 bebés) | 100 % | 100 % (3 bebés) | 23 % (Siler) |
| Supervivencia a 15 años | 0.59 | 0 | 0 | 0 | 0 | 0.55-0.60 |
| Muerte anual 5-12 años | 4.4 % | 14.3 % | 6.1 % | 14.3 % | 6.1 % | 1.3 % |
| Muerte anual 18-30 años | 3.8 % | 1.5 % | 1.4 % | 1.6 % | 1.4 % | 1.4 % |
| Muerte anual 30-45 años | 3.4 % | 0.3 % | 2.4 % | 0.5 % | 2.4 % | 1.7 % |
| Población final (empiezan 100) | 132 | 30 | 39 | 29 | 39 | |
| Crecimiento anual | +1.2 % | −2.1 % | −2.7 % | −2.1 % | −2.7 % | ~1 % |

Lectura:
- Suma: todos los recién nacidos mueren por la fórmula (D mediano de los bebés que mueren ≈ 26, probabilidad semanal 1). Los términos de Estima (−7.7), contactos con amigos (−6.0) y Social (−4.6) son los más negativos: el bebé queda muy por debajo de alguna vara. Queda descartada, ahora con el motor calibrado.
- Promedio: los adultos de 18 a 30 años mueren al ritmo de Siler (1.38 % contra 1.41 %), el mejor ajuste adulto medido hasta hoy. Pero casi no hay nacimientos (3 en 120 años-semilla): REPRO_C = −16 se calibró con la vara más cómoda, que infla la protección del agente al compararlo con la vara más fácil (y con la deriva). Con el promedio el agente típico queda cerca de D = 0 y −16 deja la reproducción en casi cero. Los 3 bebés murieron (D ≈ 8.7, probabilidad semanal 0.54).
- Memoria viva: no se pudo probar. La vara de fundadores solo pierde peso si sobreviven agentes nuevos; en suma mueren todos los bebés y en promedio casi no nacen, así que los vivos siguen siendo casi solo fundadores y el peso queda cerca de 1. En promedio los resultados son idénticos; en suma, diferencias mínimas.
- Deducido, sin verificar: cuando los bebés son pocos, su franja se completa con niños mayores (que ya tienen Estima, contactos y Social), y todas las varas menos la más cómoda los comparan con ellos.

### 20261203 (3) — Varas de los bebés y reproducción con el promedio: ronda 6

**Comentario del usuario (textual):** "Sí, sigue" (a: seguir con el promedio, recalibrar la reproducción y revisar las varas de los bebés).

**Medido (diagnóstico, 1 semilla, 2,000 días, promedio con REPRO_C = −8; medianas de lo que ve cada bebé de generación ≥ 1):**

| Factor | Bebé | Fundadores (día 0, su edad) | Población actual (su franja) | Generación de los padres (antes) | Generación de los padres (histórica) |
|---|---|---|---|---|---|
| Contactos con amigos | 5 | no aplica | 61 | 63 | 4 |
| Estima | 49 | 12 | 192 | 192 | 23 |
| Social | 51 | 24 | 110 | 110 | 21 |
| Energía | 22 | 48 | 23 | 23 | 24 |
| Seguridad | 16 | 36 | 16 | 16 | 18 |

- Causa (leído en el código): la vara "generación de los padres" por franja usaba a los miembros VIVOS de esa generación que hoy tienen la edad del agente. Para un bebé no hay ninguno, y la franja se completaba con niños mayores y adultos. En "la más cómoda" no se notaba porque esa vara casi nunca era la más fácil.
- La población actual también se completa con niños mayores cuando hay pocos bebés (menos de 10 en la franja; regla de franjas vecinas del 29 nov). No se cambió.
- Los fundadores de 0-1 años el día 0 tenían el doble de Energía y Seguridad que un recién nacido (dote de fundador). Con PESO_FUNDADORES = "memoria_viva" esa vara pierde peso con el tiempo.

**Código:** parámetro nuevo `COHORTE_ANTERIOR_HISTORICA` (False por omisión). Con True, la vara de la generación de los padres es lo que esa generación tenía cuando tenía la edad del agente: se guarda la vara de cada franja mientras la generación tiene miembros propios en ella y queda congelada al salir. Es la comparación de la movilidad absoluta entre generaciones (¿estoy mejor que mis padres a mi edad?). Prueba de identidad con la opción apagada: solo cambia la lista de parámetros.

**Medido (mismo diagnóstico):** muertes antes del año: 17 de 18 nacidos (sin histórica) contra 6 de 19 (con histórica). Una semilla: indicio, no prueba.

**Medido, protección menos riesgo implícita del agente fértil típico** (logit de la probabilidad semanal media + 16; 4 semillas): más cómoda (51) sube de 4.4 (año 1) a 9.5 (año 10) y 14.7 (año 25), que es la deriva. Promedio (53) sube de 2.1 a 5.6 (año 10) y luego se queda entre 5.4 y 6.5. El promedio frena la deriva, pero no la elimina en los primeros años (la vara de fundadores sigue pesando completa mientras casi no nacen agentes).

**Ronda 6 (4 semillas, 30 años; promedio, memoria viva; resto igual al piloto 51):**
- 56: REPRO_C = −3.7, ancla de la literatura. Con D = 0, probabilidad semanal 0.024 = una concepción esperada cada ~41 semanas, que con 273 + 694 días de gestación e infertilidad da el intervalo de 41.3 meses (Kaplan et al. 2000). Es el análogo del 1 % anual de la muerte.
- 57, 58, 59: REPRO_C = −6, −8, −10 (con histórica).
- 60: REPRO_C = −8 sin histórica (para separar el efecto de la corrección de la vara).

**Ronda 6, resultados medidos (4 semillas, 30 años, desde el día 365; carpeta `resultados_simulacion/_validacion_ronda6`):**

| Medida | Más cómoda (51) | Promedio −16 (53) | 56 (−3.7, ancla) | 57 (−6) | 58 (−8) | 59 (−10) | 60 (−8 sin histórica) | Referencia |
|---|---|---|---|---|---|---|---|---|
| Puntaje contra Siler | 0.97 | 1.03 | 1.43 | 1.41 | 1.25 | 1.33 | 1.32 | 0 |
| Supervivencia a 15 años | 0.59 | 0 | 0.05 | 0.05 | 0.10 | 0.18 | 0 | 0.55-0.60 |
| Muerte en el primer año | 9 % | 100 % | 63 % | 64 % | 56 % | 51 % | 100 % | 23 % |
| Muerte anual 5-12 años | 4.4 % | 6.1 % | 19.6 % | 17.0 % | 11.4 % | 7.2 % | 3.0 % | 1.3 % |
| Nacimientos (4 semillas) | 546 | 3 | 1,566 | 1,407 | 952 | 439 | 929 | |
| Intervalo entre nacimientos, mediana (meses) | 44 | | 33 | 34 | 37 | 43 | 39 | 41.3 |
| Edad media al primer hijo | 22.1 | 36.1 | 13.0 | 13.6 | 14.6 | 17.3 | 14.1 | 19.7 |
| Población final (empiezan 100) | 132 | 39 | 24 | 37 | 58 | 56 | 37 | |
| Crecimiento anual | +1.2 % | −2.7 % | −4.1 % | −3.1 % | −1.5 % | −1.4 % | −3.0 % | ~1 % |

Lectura:
- La vara histórica de la generación de los padres sí ayuda: con REPRO_C = −8, la muerte en el primer año baja de 100 % (60) a 56 % (58). Sigue muy por encima de Siler (23 %).
- De los 449 bebés muertos en 58, 317 murieron en su primer mes. Términos medianos al morir: Seguridad −2.4, contactos con amigos −2.1, Estima −1.2. Deducido: el recién nacido, con cero contactos y la Estima de la dote, se compara con bebés de varios meses y con niños mayores (la franja 0-1 se completa con vecinas porque en una población de ~100 casi nunca hay 10 bebés). Solo la vara más cómoda lo esquiva.
- El ancla de la literatura (−3.7) da un parto casi en cuanto termina la infertilidad (intervalo de 33 meses, primer hijo a los 13 años): el agente fértil típico no está en D = 0 sino arriba, así que no sirve como ancla todavía.
- La deriva también aparece con el promedio, aunque menor: con −8, la probabilidad semanal de reproducirse entre fértiles sube de 0.5 % (año 1) a 11 % (años 20-29).
- Ninguna configuración con promedio supera todavía a la más cómoda (51) en los indicadores demográficos.

**Ronda 7 (lanzada; 4 semillas, 30 años; promedio, memoria viva, histórica + FORMULA_MENORES_BASICA = True; REPRO_C = −8, −10, −12; pilotos 61-63).** Motivo: los términos que hunden al recién nacido con el promedio (Estima, amigos, contactos) son justo los que la fórmula básica de menores quita. Con la vara más cómoda quitarlos subía la mortalidad (pilotos 33-34), porque ahí protegían. Con el promedio el efecto puede ser el contrario. El usuario había aprobado esa fórmula el 1 dic.

**Ronda 7, resultados medidos (4 semillas, 30 años, desde el día 365; carpeta `resultados_simulacion/_validacion_ronda7`):**

| Medida | Más cómoda (51) | Promedio −8 (58) | + menores básica −8 (61) | −10 (62) | −12 (63) | Referencia |
|---|---|---|---|---|---|---|
| Puntaje contra Siler | 0.97 | 1.25 | 1.52 | 1.37 | 1.08 | 0 |
| Supervivencia a 15 años | 0.59 | 0.10 | 0.10 | 0.19 | 0.20 | 0.55-0.60 |
| Muerte en el primer año | 9 % | 56 % | 22 % | 13 % | 18 % | 23 % |
| Muerte anual 1-5 años | 1.2 % | 9.9 % | 4.9 % | 4.8 % | 3.7 % | 4.2 % |
| Muerte anual 5-12 años | 4.4 % | 11.4 % | 19.9 % | 14.5 % | 14.4 % | 1.3 % |
| Muerte anual 18-30 años | 3.8 % | 5.0 % | 5.4 % | 6.2 % | 3.0 % | 1.4 % |
| Nacimientos (4 semillas) | 546 | 952 | 658 | 308 | 154 | |
| Intervalo, mediana (meses) | 44 | 37 | 35 | 41 | 45 | 41.3 |
| Edad media al primer hijo | 22.1 | 14.6 | 16.3 | 19.0 | 20.4 | 19.7 |
| Crecimiento anual | +1.2 % | −1.5 % | −0.8 % | −1.5 % | −1.9 % | ~1 % |

Lectura:
- La fórmula básica de menores resuelve la muerte de bebés con el promedio: de 56 % a 13-22 %, cerca de Siler (23 %). De 1 a 5 años también queda cerca (3.7-4.9 % contra 4.2 %).
- El problema se mueve a los 5-12 años: 14-20 % anual contra 1.3 %. Medido en 63: de 135 niños de 5 a 12 años que mueren, 134 mueren por la fórmula y 83 % tienen la Seguridad en cero, con Energía mediana de 21 (no tienen hambre). En la más cómoda (51) los niños de esa edad también tienen la Seguridad en cero (95 %), pero mueren de hambre (82 de 93) y la fórmula casi no los toca.
- Deducido: la Seguridad en cero, con su término en el piso (log 0.001 = −6.91), es el principal asesino de niños en todas las variantes. Es el problema del piso ε ya anotado. No depende de qué vara se use.
- Con el promedio la población baja en todas las variantes (−0.8 a −1.9 % anual). Ninguna supera aún a la más cómoda en el conjunto de indicadores. La línea base no cambia.

## 20261203 (4) Por qué los niños de 5 a 12 años se quedan con la Seguridad en cero (pregunta del usuario; investigación autorizada)

**Analytics:** nueva función `vd_seguridad_cero` (`--seguridad-cero nombre=carpeta ... --salida`). Por franja de edad: riesgo semanal de muerte de la fórmula con y sin algún término en el piso log(PISO_LOG), parte de las muertes esperadas que cae en semanas con piso (desde `exposicion_piso_S*.csv`), y flujos anuales de Seguridad por agente (desde `agentes_foto_S*.csv`). Salida en `resultados_simulacion/_validacion_ronda8`.

**Medido en el piloto 63 (promedio, 4 semillas, 30 años):**
- Los niños VIVOS de 5 a 12 años casi nunca están en cero: Seguridad mediana 16.5. Solo 5.6 % de sus semanas tienen la Seguridad en cero, pero en esas semanas el riesgo semanal de morir es 4.5 % contra 0.03 % en las demás (150 veces). El 90 % de las muertes esperadas de esa edad cae en esas semanas.
- Diagnóstico semanal (2 semillas, solo lectura, scratchpad): el 97 % de las caídas a cero ocurre después de una racha (mediana 7 semanas) con la Energía apenas abajo del umbral personal (le faltan unos 0.4). Con la jerarquía estricta, en esas semanas la necesidad activa es Energía y el niño no busca Seguridad: las entradas de Seguridad caen a una décima parte (extraída 0.25 contra 2.5 por cada 4 semanas) mientras el consumo sigue. La caída dura en mediana 4 semanas y 80 % termina con el niño vivo y con Seguridad de nuevo.
- Leído en el código: el umbral de Energía crece cada día que está satisfecho (`_actualizar_necesidades_y_umbrales`), y el hijo hereda el del progenitor (HERENCIA_UMBRALES). Medido: el bebé nace con Energía mediana 12.6 y umbral heredado 37.
- La extracción de Seguridad de un parche cuesta 1.1 a 1.6 de Energía por unidad en el piloto 66: el precio no es el freno.

**Ronda 8: contrafactuales de diagnóstico (4 semillas, 30 años, configuración del piloto 63). Los marcados CF no son opciones del simulador: van en el `correr_una.py` o en la copia del código de su carpeta.**

| Medida | Cómoda 51 | Promedio 63 | 64 sin herencia | 65 CF umbral E fijo <12 | 66 ambos | 67 CF ahorro dirigido <12 | 68 CF piso 0.05 | Ref. |
|---|---|---|---|---|---|---|---|---|
| Muerte 1er año | 9 % | 18 % | 11 % | 11 % | 11 % | 17 % | 3.7 % | 23 % |
| Muerte anual 5-12 | 4.4 % | 14.4 % | 14.6 % | 13.6 % | 14.0 % | 19.4 % | 7.8 % | 1.3 % |
| Muerte anual 45-65 | 7.6 % | 2.9 % | 3.0 % | 4.0 % | 4.8 % | 2.9 % | 10.5 % | 3.1 % |
| Semanas 5-12 con Seguridad en cero | 9.4 % | 5.6 % | 5.7 % | 5.9 % | 5.7 % | 10.7 % | 14.2 % | |
| Supervivencia a 15 | 0.59 | 0.20 | 0.21 | 0.23 | 0.21 | 0.11 | 0.44 | 0.55-0.60 |
| Puntaje Siler | 0.97 | 1.08 | 1.13 | 1.08 | 1.13 | 1.25 | 1.18 | 0 |
| Crecimiento anual | +1.2 % | −1.9 % | −2.2 % | −1.0 % | −2.1 % | −1.9 % | −0.5 % | ~1 % |

Lectura:
- Cambiar el umbral de Energía de los niños (64, 65, 66) no cambia cuántas semanas pasan en cero: el niño junta Energía solo hasta su umbral, sea cual sea, y sigue viviendo al filo. Hipótesis descartada como palanca.
- Dar a los niños el ahorro dirigido de los adultos (67) lo empeora: más semanas en modo Energía, más semanas en cero.
- El piso (68) es la palanca: la muerte de 5 a 12 baja a la mitad aunque haya MÁS semanas en cero, porque una caída de 4 semanas deja de ser catastrófica. Pero mueve la mortalidad: bebés muy por debajo de Siler y 45-65 años muy por arriba. El piso 0.05 no está calibrado; solo muestra el mecanismo.
- Deducido: el problema no es que los niños vivan sin Seguridad, sino que la fórmula logarítmica con piso 0.001 convierte una caída breve a cero en un riesgo semanal de 4.5 %. Con la vara más cómoda no pasa porque el niño se compara con otros igual de pobres. Esto confirma que el piso es un parámetro escondido que decide resultados (ver "Declarar parámetros escondidos").
- Nada cambia en la línea base ni en el simulador principal.

## 20261204 (1) Herencia gradual de umbrales, anclaje como interruptor y respuestas (comentarios del usuario)

**Comentarios del usuario (textuales), 4 dic 2026:**
- Sobre el piso log(0.001): "Y los demás factores no alcanzan a compensarlo en el motor de probabilidades?"
- Herencia gradual de umbrales: "Adelante". Calibrar el piso contra Siler: "adelante".
- Vara más cómoda: "entiendo que usaríamos promedios, ¿ya regresamos a la más cómoda?"
- Fórmula básica de menores: "explícala, no la recuerdo".
- Extensión de la tesis: "Olvida esto, yo me encargo de la extensión".
- "no me encanta 'forzar' el modelo a las curvas de reproducción y muerte propuestas, quizá su uso debiera estar sujeto a un interruptor de encendido/apagado, solo el asunto del anclaje. Al estar inactivo el anclaje a las curvas de reproducción y muerte, debieramos trabajar solo con el motor de probabilidades. Entiendo que eso implicaría trabajar las dos calibraciones por separado. Honestamente, prefiero el mecanismo anterior, es más 'emergente'. Qué debieramos hacer para continuar con el anterior". El mensaje termina en "También considero que" (cortado).

**Código (simulador):** `HERENCIA_UMBRALES` acepta ahora "gradual" además de True y False. El hijo nace con los umbrales básicos (2 × energiaminima × 1, 0.8, 0.6, 0.4), que crecen con su propia experiencia (regla de siempre). Se congela al nacer una copia de los umbrales del progenitor (o el promedio de los dos). Cada día: umbral efectivo = propio + w × max(0, heredado − propio), w = edad / 12 años. A los 12 años queda max(propio, heredado) y sigue la regla normal. Método nuevo `Agent._mezclar_umbrales_heredados`. La línea base sigue en True.

**Calibración del piso contra Siler:** NO se lanzó. Ajustar el piso hasta que la curva coincida con Siler es justo el anclaje que el usuario pide no forzar en el mismo mensaje. Queda en espera de su decisión.

## 20261204 (2) Interruptor de anclaje y nueva línea base (decisiones del usuario)

**Comentarios del usuario (textuales):** interruptor: "Ponlo". Vara: "De acuerdo con el promedio, de todos modos, manten como interruptor la vara más comoda". Fórmula básica de menores: "De acuedo". Anclaje: "prefiero que el ajuste resulte de la mezcla de factores"; "con el anclaje apagado hay un ejercicio de prueba y error para balancear el tamaño de las probabilidades, eso puede considerarse un ajuste. En el caso del mecanismo con el anclaje encendido, tenemos que terminar de encontrar un anclaje para la reproducción y la muerte". c = 8.55 y REPRO_C: "va con anclaje encendido". Infertilidad posparto y gestación: "es para todas las simulaciones, es linea base". Mortalidad 5-30 alta: "Se puede corregir modificando los factores de protección y riesgo en el motor, así como las varas de cada factor". Optimización de simulador, Analytics y tesis: tarea para cuando el usuario lo indique. Pregunta abierta: "la curva logarítmica no es la más adecuada, ¿qué alternativas hay?"

**Código:** `ANCLAJE_DEMOGRAFICO` (False en la línea base). False = motor anterior (logística, /52 en el sorteo semanal, reproducción simétrica). True = "calibrada" (c del 1 % anual, REPRO_C). `MUERTE_PUNTO_CERO` = None se deriva del anclaje; un valor explícito manda. Línea base nueva: COETANEIDAD_MODO "promedio_vecinas" (la más cómoda, "bandas_vecinas", queda como opción), PESO_FUNDADORES "memoria_viva", COHORTE_ANTERIOR_HISTORICA True, FORMULA_MENORES_BASICA True, HERENCIA_UMBRALES "gradual"; gestación 273 e infertilidad 694 sin cambio. Lanzador OFAT: BASE con promedio y fórmula de menores.

**Ronda 10 (lanzada; 4 semillas, 30 años):** 72 base nueva; 73 base nueva con la vara más cómoda; 74 base nueva con herencia al nacer.

**Ronda 9, resultados medidos (motor anclado, 4 semillas, 30 años, desde el día 365; `resultados_simulacion/_validacion_ronda9`):**

| Medida | Cómoda, herencia al nacer (51) | Cómoda gradual (69) | Cómoda sin herencia (70) | Promedio al nacer (63) | Promedio gradual (71) | Promedio sin herencia (64) | Siler |
|---|---|---|---|---|---|---|---|
| Puntaje Siler (0 = perfecto) | 0.97 | 0.81 | 1.10 | 1.08 | 1.15 | 1.13 | 0 |
| Muerte 1er año | 9 % | 12 % | 8 % | 18 % | 10 % | 11 % | 23 % |
| Muerte anual 5-12 | 4.4 % | 3.8 % | 7.6 % | 14.4 % | 14.0 % | 14.6 % | 1.3 % |
| Muerte anual 45-65 | 7.6 % | 5.8 % | 14.6 % | 2.9 % | 2.3 % | 3.0 % | 3.1 % |
| Supervivencia a 15 | 0.59 | 0.52 | 0.41 | 0.20 | 0.23 | 0.21 | 0.55-0.60 |
| Crecimiento anual | +1.2 % | +0.6 % | +0.2 % | −1.9 % | −1.9 % | −2.2 % | ~1 % |

Lectura: con la vara más cómoda la herencia gradual da el mejor ajuste a Siler medido hasta hoy (0.81). Con el promedio no cambia la muerte de 5 a 12 años (14 %): ahí manda el piso de la fórmula, como en la ronda 8. Cuatro semillas: diferencias chicas no son concluyentes.

**Ronda 10, resultados medidos (línea base nueva SIN anclaje, 4 semillas, 30 años; `resultados_simulacion/_validacion_ronda10`):**

| Medida | Base nueva (72) | Base con vara cómoda (73) | Base con herencia al nacer (74) | Siler |
|---|---|---|---|---|
| Puntaje Siler | 1.91 | 1.39 | 2.00 | 0 |
| Muerte 1er año | 46 % | 24 % | 38 % | 23 % |
| Muerte anual 1-5 / 5-12 / 12-18 | 26 / 17 / 17 % | 9 / 15 / 11 % | 28 / 25 / 27 % | 4 / 1.3 / 1.3 % |
| Muerte anual 18-30 | 14 % | 7 % | 16 % | 1.4 % |
| Supervivencia a 15 | 0.03 | 0.12 | 0.01 | 0.55-0.60 |
| Población final (empiezan 100) | 16 | 46 | 11 | |
| Crecimiento anual | −4.6 % | −1.1 % | −5.7 % | ~1 % |

Lectura: sin anclaje la población cae en las tres. El piso explica poco (6 % de las muertes esperadas de 5-12 en la base nueva): manda la escala, un agente en su vara (D = 0) tiene P = 0.5/52 por semana, 39.5 % al año. Con el anclaje apagado el balance tiene que venir de los factores y las varas (decisión del usuario). La herencia gradual sigue siendo mejor que la herencia al nacer (16 contra 11 de población final).

**Analytics:** `vd_seguridad_cero` divide entre 52 el riesgo semanal cuando el modo no es "calibrada" (lee MUERTE_PUNTO_CERO del archivo de parámetros). Antes reportaba P sin dividir en el motor sin anclaje.

## 20261204 (3): interruptor de la división entre 52 y vara cómoda para el motor anclado

Comentarios del usuario (textuales): "añade un interruptor para la division por 52"; "sea cómoda gradual entonces para el motor anclado"; "Entenderé en adelante que el simulador tiene dos brazos (adicionales) que se están afinando ahora: brazo del motor anclado y brazos del motor desanclado."

Cambios en `programas/20261015_MaslowSimulacion_optimizado.py`:
- `DIVISION_SEMANAL_52` (nuevo, None por omisión). True divide la probabilidad mapeada entre 52 en el sorteo semanal de muerte y de reproducción. False la usa tal cual. None la deriva del modo: False en "calibrada", True en los demás. Registrado en `parametros_simulacion_*.csv`.
- `COETANEIDAD_MODO` pasa de "promedio_vecinas" fijo a None: "bandas_vecinas" (cómoda) con `ANCLAJE_DEMOGRAFICO=True` y "promedio_vecinas" con False. Un valor explícito manda. Ahora también se registra en el CSV de parámetros (antes no aparecía).
- Herencia gradual sigue por omisión en ambos brazos.

Prueba de identidad (semilla 1011201, 1,500 días): código anterior y nuevo dan archivos idénticos en el brazo desanclado por omisión y en el anclado (anterior con vara cómoda explícita, nuevo con la vara derivada).

Medido (una corrida, solo humo): desanclado sin dividir entre 52 se extingue en 99 días. Esperado, P = 0.5 por semana con D = 0.

## 20261205 (1): punto neutro del motor desanclado, caminos (i) y (ii), ronda 11

Comentarios del usuario (textuales): "el punto neutro es la probabilidad de morir cuando eres un agente promedio respecto a todas las varas de todos los factores ... Identificando esos extremos buscamos su punto medio y lo usamos como punto neutro"; "El camino (i), exacto! Tenemos que pensar qué factores resultan de Maslow directa ... o indirectamente"; "trabajemos ambos brazos con la división por 52 desactivada, también para ambas opciones del desanclado"; "cómoda en ambos"; "el punto neutro debe recalcularse periódicamente. El estado del entorno tiene influencia en el motor de probabilidad".

Extremos de D, leído en el código: cada término es log(max(1e-3, valor/vara)), de −6.9 a +infinito (con vara cero y épsilon 1e-6 la razón no tiene tope). D = riesgo − Σ7 términos tiene tope por arriba (unos 48 más el riesgo) pero no por abajo. Medido (ronda 10, distribucion_D): vara cómoda de −30 a +29, mediana −5; promedio de −9.5 a +20, mediana −2.5. Deducido: con términos simétricos el punto medio de los extremos cae en D = 0, el mismo punto neutro de antes.

Cambios en `programas/20261015_MaslowSimulacion_optimizado.py` (todos apagados por omisión, salvo la vara):
- `COETANEIDAD_MODO` = "bandas_vecinas" (cómoda) en ambos brazos, también en el lanzador OFAT.
- `TERMINO_MODO` (camino ii): "log_piso" (histórico) o "acotado" = (r−1)/(r+1) = tanh(log(r)/2), de −1 a +1 por construcción, 0 en la vara, sin piso.
- `PROTECCION_UMBRAL_PROPIO` (camino i): suma 4 términos de protección, cada satisfactor contra el umbral PERSONAL del agente (Maslow directo), en muerte y reproducción. Menores con fórmula básica sin Estima.
- `DIVISION_SEMANAL_52` acepta "exacta": 1 − (1 − P)^(1/52), P leída como anual.
- Registrados en `parametros_simulacion_*.csv`. Prueba de identidad superada (base desanclada y anclada).

**Ronda 11, medido (4 semillas, 30 años, desde el día 365, `resultados_simulacion/_validacion_ronda11`):**

| Medida | 73 cómoda (ronda 10) | 75 acotado sin /52 | 76 acotado exacta | 77 umbral sin /52 | 78 umbral /52 | 79 acotado + umbral exacta | Siler |
|---|---|---|---|---|---|---|---|
| Puntaje Siler | 1.39 | extinta (43-92 días) | 1.91 | 1.48 | 1.35 | **1.31** | 0 |
| Muerte 1er año | 23 % | | 38 % | 99.98 % | 17 % | 31 % | 23 % |
| Muerte anual 1-5 / 5-12 | 9 / 15 % | | 21 / 23 % | 3 / 3 % | 6 / 14 % | 14 / 15 % | 4 / 1.3 % |
| Muerte anual 12-18 / 18-30 | 11 / 7 % | | 18 / 13 % | 7 / 5 % | 8 / 7 % | 4 / 4 % | 1.3 / 1.4 % |
| Supervivencia a 15 | 0.12 | | 0.02 | 0.0001 | 0.18 | 0.11 | 0.55-0.60 |
| Población final (empiezan 100) | 46 | 0 | 13 | 24 | 63 | **88** | |
| Crecimiento anual | −1.1 % | | −5.1 % | −0.7 % | −0.7 % | **+0.8 %** | ~1 % |
| Intervalo entre nacimientos (meses) | 55 | | 39 | 33 | 59 | 37 | 41.3 |
| Fecundidad total por agente | 8.2 | | 13.4 | 14.7 | 7.9 | 13.9 | 2.85 |

Lectura: sin conversión semanal el camino (ii) se extingue en días y el (i) mata a casi todos los bebés (la población de 77 son fundadores que envejecen). La conversión a semana es necesaria en el brazo desanclado: no es un ajuste, es pasar de probabilidad anual a semanal. 79 es la única configuración que crece. Sigue alta la muerte de 1 a 12 años (13-15 %/año contra 1.3-4 %) y la fecundidad (13.9 contra 2.85).

## 20261205 (2): sin división entre 52 en las líneas base

Comentario del usuario (textual): "las líneas base no debe dividir por 52 salvo que se justifica con absoluta claridad y firmeza"; y "¿en qué te basas para afirmar 'la división entre 52 no es un ajuste, es un cambio de unidad'?".

Corrección: la afirmación de la entrada anterior ("es pasar de probabilidad anual a semanal") no tiene sustento firme. σ(D) no trae unidad de tiempo. Leerla como anual fue una decisión del código original ("DIVIDIR POR 52 PARA PROBABILIDAD SEMANAL"), no una propiedad de la fórmula. `DIVISION_SEMANAL_52` pasa a False por omisión en ambos brazos (el anclado ya era False). Consecuencia medida en la ronda 11: el brazo desanclado sin opciones nuevas se extingue en días; la escala tiene que salir de los factores (camino i).

## 20261205 (3): factor del entorno ABUNDANCIA_LOCAL y ronda 12 por brazos, sin división entre 52

Comentarios del usuario (textuales): "Y si usamos la 'otra salida' para todos los factores y lo probamos sin ancla?"; "en las siguientes rondas, separa por brazos claramente identificados"; "en adelante, considera que debemos dejar de lado la división por 52, el foco debe ser adecuar el modelo para la viabilidad poblacional sin el 52."; "Adelante".

Código: `ABUNDANCIA_LOCAL` (apagado por omisión). Término de protección en muerte y de promoción en reproducción: Energía renovable en la celda del agente y sus 8 vecinas / suma de umbrales de Energía de quienes viven en esas 9 celdas. Misma transformación f (log con piso o acotada). Prueba de identidad superada. Sonda (una semilla, 60 días): razón mediana 0.55, al menos 25 % de los casos en 0 (sin renovables alrededor). Tal como está definido, funciona como riesgo, no como protección.

**Ronda 12, medido (4 semillas, 30 años, sin anclaje, sin división entre 52, vara cómoda, herencia gradual; `resultados_simulacion/_validacion_ronda12`):**

| Brazo | En qué consiste | Resultado |
|---|---|---|
| A (ronda 11, piloto 75) | Todos los términos acotados (r−1)/(r+1) | Extinta a los 22-92 días |
| LU (ronda 11, piloto 77) | Términos log con piso + umbral propio | Sobrevive (24 agentes), pero muere el 99.98 % de los bebés en el 1er año |
| AU (80) | Términos acotados + umbral propio | Extinta a los 393-540 días |
| LUE (81) | Términos log + umbral propio + abundancia local | Extinta a los 120-267 días |
| AUE (82) | Términos acotados + umbral propio + abundancia local | Extinta a los 141-463 días |
| AE (83) | Términos acotados + abundancia local | Extinta a los 22-50 días |

Lectura (deducida): con sorteo semanal y sin dividir, un agente necesita D cerca de −9 para morir ~1 % al año. Con términos acotados, cada término aporta como máximo 1; llegar a −9 exige casi todos los términos al máximo. La forma acotada es incompatible con el sorteo semanal sin división. La abundancia local tal como se definió resta en vez de proteger. El único brazo viable sin división es LU; su falla son los bebés, que están justo en su vara (comparados con sus vecinos de edad) y en su umbral propio, así que D ≈ 0 y P ≈ 0.5 por semana (medido en `validacion_terminos_muerte_formula.csv`, ronda 11: D mediana al morir 0.0007, P 0.70).

## 20261205 (4): CUIDADO_PADRES, PUNTO_NEUTRO_EDAD, rondas 13 y 14 por brazos

**Código nuevo (apagado por omisión, identidad comprobada):**
- `CUIDADO_PADRES`: un menor de 12 años con padres vivos usa, en los términos de umbral propio, el promedio de los términos de sus padres (el bebé está protegido si sus padres cubren sus necesidades).
- `PUNTO_NEUTRO_EDAD`: P = 2·max(0, σ(D − m) − 0.5), con m = mediana del último D de los agentes de ±2 años de edad; se recalcula cada tick.

**Ronda 13 (piloto 84, brazo anclado, configuración vigente: menores básica, memoria viva, vara histórica).**
**Ronda 14 (4 semillas, 30 años, sin /52):**
- Brazo anclado, 69 + un ingrediente: 85 (menores básica), 86 (memoria viva), 87 (vara histórica).
- Brazo desanclado: 88 (umbral propio + cuidado), 89 (punto neutro por edad), 90 (umbral propio + punto neutro), 91 (umbral propio + cuidado + punto neutro).

**Resultados medidos (`_validacion_ronda14`):**
- Anclado: puntaje Siler 69 = 0.81, 87 = 0.81, 84 = 0.98, 85 = 1.15. Población final 110, 110, 106, 103. La fórmula de menores empeora el ajuste. 69 sigue siendo el mejor.
- 86 da exactamente lo mismo que 69: `PESO_FUNDADORES` solo actúa con combinación producto o promedio, no con la vara cómoda (leído en el código, línea ~4824).
- Desanclado: 88 sube la población final de 24 a 70 y baja la muerte de bebés de 100 % a 30 %/año, pero la de 1 a 12 años sube a 14-16 %/año y la población decrece 0.9 %/año. Fecundidad 13 hijos (ref 2.85).
- 89, 90 y 91 colapsan a 1 agente durante el primer año: el punto neutro relativo pone a la mitad de cada edad con probabilidad semanal positiva.

## 20261205 (5): LAPLACE_SATISFACTORES, RAZON_LOCAL_ABSOLUTA y ronda 15

**Comentarios del usuario (textuales, resumen):** el hacinamiento ya entra por la Seguridad; los recursos cercanos y los recursos por persona son lo mismo en distinta escala; probar RAZON_LOCAL_ABSOLUTA (global, luego global más local), que sustituye a ABUNDANCIA_LOCAL; la tecnología del agente es interesante para bajar el riesgo; probar las razones con la Q de Yule, (r − 1)/(r + 1); probar Laplace; la memoria viva no se probó en las condiciones correctas.

**Código (apagado por omisión, identidad comprobada en 730 días con las configuraciones de los pilotos 69 y 88: todos los CSV iguales salvo la lista de parámetros):**
- `LAPLACE_SATISFACTORES`: épsilon 1 en vez de 1e-6 en las razones de los cuatro satisfactores (vara de población y umbral propio).
- `RAZON_LOCAL_ABSOLUTA`: "global" = Energía renovable del mundo / umbrales de Energía de todos los vivos (una vez por tick); "propio" = Energía renovable en 3x3 / umbral de Energía del propio agente. Término de protección en muerte y reproducción.
- No se programó la versión global más local de la propuesta: con términos logarítmicos de igual peso, log(global) + log(local/global) = log(local), que es exactamente ABUNDANCIA_LOCAL (pilotos 81-83).
- La forma (r − 1)/(r + 1) ya existe (`TERMINO_MODO = "acotado"`, pilotos 75, 79-83). No se repitió.

**Glosario:** `docs/Glosario_Parametros_Hiperparametros.md`, sección 7 nueva (motor de probabilidades).

**Ronda 15 (lanzada, 4 semillas, 30 años, sin /52):** anclado: 92 (71 con peso de fundadores fijo, prueba justa de la memoria viva), 93 (69 + Laplace), 94 (71 + Laplace), 96 (69 + razón global), 97 (69 + razón propia). Desanclado: 95 (88 + Laplace), 98 (88 + razón global), 99 (88 + razón propia).

**Corrección del usuario (textual):** "Dije Laplace y debí decir Forma acotada". Los pilotos de Laplace (93-95) siguen: atacan el piso, que es otro problema medido (ronda 8). **Ronda 16 (lanzada, 2 procesos en paralelo a la 15):** forma acotada (r − 1)/(r + 1) en las bases de cada brazo: 100 (69 + acotada), 101 (71 + acotada), 102 (88 + acotada). En el brazo anclado nunca se había probado.

**Resultados rondas 15 y 16 (medidos, 4 semillas, 30 años; validación en `resultados_simulacion/_validacion_ronda15`; referencias: puntaje contra Siler, crecimiento ~1 %/año y supervivencia a 15 años 0.55-0.60 de Gurven y Kaplan 2007, fecundidad 2.85 y edad al primer hijo 19.7 de Kaplan et al. 2000):**

| Piloto | Puntaje Siler (menor = mejor) | Supervivencia a 15 | Población final (inicio 100) | Crecimiento %/año | Fecundidad |
|---|---|---|---|---|---|
| 69 (control anclado) | 0.81 | 0.52 | 110 | +0.56 | 4.18 |
| 71 (control anclado) | 1.15 | 0.23 | 49 | −1.95 | 1.79 |
| 88 (control desanclado) | 1.20 | 0.11 | 70 | −0.93 | 13.1 |
| 92 = 71 sin memoria viva | 1.10 | 0.23 | 58 | −1.36 | 2.68 |
| 93 = 69 + Laplace | 1.02 | 0.58 | 72 | −1.08 | 1.40 |
| 94 = 71 + Laplace | 1.35 | 0.48 | 56 | −1.76 | 1.33 |
| 95 = 88 + Laplace | 1.60 | 0.17 | 145 | +1.99 | 12.3 |
| 96 = 69 + razón global | **0.77** | 0.49 | 81 | −0.50 | 3.17 |
| 97 = 69 + razón propia | 1.60 | 0 | 3.5 | −6.6 | 0.04 |
| 98 = 88 + razón global | 1.21 | 0.10 | 50 | −0.75 | 12.9 |
| 99 = 88 + razón propia | extinto | | 0 | | |
| 100 = 69 + acotada | 1.38 | 0.90 | 68 | −1.31 | 0 nacimientos |
| 101 = 71 + acotada | 0.93 | 0.82 | 66 | −1.38 | 0 nacimientos |
| 102 = 88 + acotada | extinto (días 358-589) | | 0 | | |

**Diagnóstico de la razón local absoluta (medido, 400 días, semilla 1011201, base 69):** el término "global" vale entre −0.7 y −1.0 todo el año (la Energía renovable en pie en el mundo es ~37 % de la suma de umbrales). El término "propio" tiene media −3 y mínimo −6.9 (piso): muchos agentes están en celdas que ellos mismos acaban de cosechar. Mide el inventario en pie después del consumo, no el flujo que se regenera, y por eso castiga a quien come. Ese es el motivo del colapso de 97 y 99.

**Forma acotada en el brazo anclado (deducido de la fórmula, línea `_x = b*(proteccion - riesgo) + repro_c`):** con términos de −1 a +1 la protección de un adulto ronda +1, contra ~+10 con logaritmo. REPRO_C = −16 deja la probabilidad semanal en ~1e-7: cero nacimientos. No es un fallo de la forma sino de la ancla. **Ronda 17 (lanzada):** 103-105 = 100 con REPRO_C −6, −7.5 y −9 (meta de fecundidad 2.85: ~0.0022 por semana, logit ≈ −6.1).

**Hueco del Analytics:** `validacion_terminos_muerte_formula.csv` no reporta los términos de umbral propio, cuidado de los padres ni razón local absoluta.

**Resultados ronda 17 (medidos, 4 semillas, 30 años, `_validacion_ronda17`):** 69 con forma acotada y REPRO_C recalibrada.

| Piloto | REPRO_C | Puntaje Siler | Supervivencia a 15 | Población final | Crecimiento %/año | Fecundidad (ref. 2.85, Kaplan et al. 2000) | Muerte 0-1 año, nacidos (ref. 0.23, Siler) |
|---|---|---|---|---|---|---|---|
| 69 (control) | −16 | 0.81 | 0.52 | 110 | +0.56 | 4.18 | 0.12 |
| 103 | −6 | 2.07 | 0.23 | 140 | +1.23 | 9.75 | 0.005 |
| 104 | −7.5 | 1.95 | 0.48 | 121 | +0.64 | 4.60 | 0.004 |
| 105 | −9 | 1.40 | 0.67 | 61 | −1.74 | 1.36 | 0.02 |

Lectura: la ancla recalibrada devuelve los nacimientos (104 crece como 69), pero la forma acotada borra la mortalidad infantil (0.4 % contra 23 % de Siler). Deducido: en 69 la muerte de bebés sale sobre todo del piso −6.9 en Seguridad (90 % de los bebés muertos tenían Seguridad en el piso). Al quitar el piso (acotada o Laplace), la mortalidad infantil desaparece. Parte del buen ajuste de 69 en bebés es un efecto del piso, no un mecanismo.

## 20261206 (1): decisiones de ramas, EDAD_MAXIMA_UNIFORME, pizarra de pilotos, ronda 18

**Decisiones del usuario (6 dic, "diálogo interno", se toma la última y de mayor alcance):**
- La vara cómoda queda archivada. Archivo en `docs/rama_vara_comoda_archivo.md`, etiqueta git `rama-vara-comoda-2026-12-06`.
- Trabajo en paralelo: (a) varas combinadas (promedio o suma) en las ramas anclada y desanclada; (b) rama sin motor de probabilidad de muerte (solo hambre) como versión entregable.
- Se quita la memoria viva (PESO_FUNDADORES "fijo"). Se descarta Laplace.
- Vocabulario: "rama" en vez de brazo; "umbral propio" y "acotada" en vez de camino i y camino ii.

**Código:**
- `EDAD_MAXIMA_UNIFORME` (None por omisión). Con [a, b], cada agente recibe una edad máxima uniforme entre a y b años y muere al cumplirla. Es la regla de Sugarscape, Epstein y Axtell 1996: 60-100. Actúa también con `MUERTE_SOLO_ENERGIA`. Identidad comprobada (365 días, acotada + promedio): todos los CSV iguales salvo la lista de parámetros.
- Analytics: `--pizarra RAIZ` → `figuras/pizarra_pilotos.html` y `resultados_simulacion/_pizarra/pizarra_pilotos.csv`. Filas = pilotos por rama; columnas = puntaje Siler, supervivencia a 15, crecimiento, fecundidad y muerte antes del año, con la referencia en el primer renglón. El color es la distancia a la referencia. Hay una columna "distancia" (promedio de las desviaciones en unidades de la referencia). La configuración de cada piloto se lee de su `parametros_simulacion_*.csv` (lo que el simulador registró al correr).

**Ronda 18 (lanzada, 4 semillas, 30 años, 7 procesos):**
- Anclada acotada con vara promedio: REPRO_C −5, −6.5 y −8 (106-108).
- Anclada acotada con vara suma: REPRO_C −6, −8 y −10 (109-111).
- Desanclada 88 con vara promedio (112) y con vara suma (113).
- Sin motor de muerte, solo hambre: con edad máxima 60-100 (114) y sin ella (115). La reproducción sigue con la fórmula anclada de 92.

**Por qué la acotada sirve en la anclada y no en la desanclada (deducido de la fórmula):**
- En la desanclada, P semanal = σ(D) sin corrimiento. Con log, los términos de protección no tienen tope arriba, y eso empujaba D muy abajo. Ese "sin tope" era la escala escondida.
- La acotada pone cada término entre −1 y +1. Con ~8 términos, D no baja de ~−8: un agente en su vara (D ≈ 0) muere con P = 0.5 por semana.
- En la anclada, c = 8.55 corre la curva, así que D = 0 da 1 %/año y la compresión no mata.

### 20261207 (1): ronda 18 validada, ronda 19 lanzada

**Medido (4 semillas, 30 años, `_validacion_ronda18`).** Referencias: Siler 0, supervivencia a 15 de 0.55-0.60 y crecimiento ~+1 %/año (Gurven y Kaplan 2007), fecundidad 2.85 (Kaplan et al. 2000), muerte 0-1 de 0.23 (Siler).

| Piloto | Rama | Puntaje Siler | Superv. 15 | Pobl. final | Crec. %/año | Fecundidad | Muerte 0-1 | Distancia pizarra |
|---|---|---|---|---|---|---|---|---|
| 106 | anclada, acotada, promedio, REPRO_C −5 | 1.70 | 0.30 | 96 | +0.20 | 6.64 | 0.015 | 1.05 |
| 107 | anclada, acotada, promedio, REPRO_C −6.5 | 1.42 | 0.52 | 89 | −0.37 | 3.60 | 0.016 | 0.82 |
| 108 | anclada, acotada, promedio, REPRO_C −8 | 1.66 | 0.69 | 63 | −1.57 | 1.16 | 0.008 | 1.20 |
| 109-111 | anclada, acotada, suma, REPRO_C −6/−8/−10 | 1.45-1.55 | 0.15-0.40 | 67-110 | +0.64 a −1.10 | 2.4-10.4 | 0.01-0.03 | 0.99-1.22 |
| 112 | desanclada (88), promedio | 1.49 | 0.24 | 68 | (+3.4, ver nota) | 15.1 | 0.09 | 1.61 |
| 113 | desanclada (88), suma | 0.93 | 0.05 | 21 | (+1.9, ver nota) | 15.1 | 0.92 | 1.74 |
| 114 | sin motor de muerte, hambre + edad máxima | 1.06 | 0.55 | 81 | −0.74 | 2.19 | 0 | 0.82 |
| 115 | sin motor de muerte, solo hambre | 1.16 | 0.55 | 75 | −1.04 | 1.67 | 0 | 0.93 |

- 114 y 115: el 100 % de las muertes fue por falta de energía. Edad al morir: 0 % antes del año, ~38 % antes de los 15, ~58 % entre 15 y 45. La edad máxima no se disparó (la mayor edad al morir fue 49.5 años).
- Nota: en 112-113 el "crecimiento" medio sale positivo con población final baja. Es la media de tasas por tramo y no coincide con el balance; no usarlo para esas dos.
- Vara suma peor que promedio en la anclada; en la desanclada empeora (113: 92 % de bebés mueren).

**Lectura.** La acotada en la anclada corrige el artefacto del piso, pero deja a los bebés casi sin muerte (1-2 % contra 23 %). Eso es un hueco de mecanismo, no algo que se arregle afinando REPRO_C. La rama sin motor de muerte empata en distancia con el 107 sin ningún parámetro de muerte calibrado.

**Ronda 19 (lanzada):** 116 = 107 con REPRO_C −6; 117 = 116 + razón global; 118 = 116 + razón propia; 119 = 114 con REPRO_C −10.

### 20261207 (2): ronda 19 validada

Medido (4 semillas, 30 años, `_validacion_ronda19`). Las referencias son las mismas que en la ronda 18.

| Piloto | Qué lleva | Puntaje Siler | Superv. 15 | Pobl. final | Crec. %/año | Fecundidad | Muerte 0-1 | Distancia |
|---|---|---|---|---|---|---|---|---|
| 116 | anclada, acotada, promedio, REPRO_C −6 | 1.44 | 0.49 | 98 | −0.03 | 4.44 | 0.019 | 0.82 |
| 117 | 116 + razón global | 1.40 | 0.49 | 87 | −0.43 | 3.48 | 0.018 | 0.83 |
| 118 | 116 + razón propia | 1.40 | 0.50 | 69 | −1.18 | 3.04 | 0.020 | 0.94 |
| 119 | sin motor de muerte, REPRO_C −10 | 1.32 | 0.34 | 107 | +0.21 | 5.14 | 0 | 0.86 |

**Lectura:**
- La razón global no mejora nada: con forma acotada solo baja la fecundidad.
- La razón propia ya no colapsa con la acotada, pero la población decrece.
- En la rama sin motor de muerte, subir la reproducción hace crecer la población, aunque la supervivencia a 15 cae a 0.34. Sin muerte de bebés, quien muere de hambre son los niños mayores.
- Las cuatro quedan en ~0.82-0.94. Mover REPRO_C ya no acerca a la referencia. El hueco es la muerte de bebés (1-2 % contra 23 %).

### 20261207 (3): decisiones del usuario y ronda 20 lanzada

**Decisiones (textuales del usuario, 7 dic):**
- Descartar la vara suma: "Descartemos la suma de varas y conservemos la vara promedio".
- No usar la edad máxima (114): "Evitemos usar esta".
- Las constantes de la rama anclada se pueden mover: "tanto la ordenada al origen como la pendiente de esta curva para ajuste pueden moverse tantas veces como sea necesario".
- Rama sin motor de muerte: "no requiero una curva que sea calibrada, deben salir las muertes que resulten naturalmente".
- No cerrar la desanclada sin detalle por piloto. Probar ambas razones con desanclada acotada.

**Pizarra:** el encabezado y la fila de referencias quedan fijos al desplazarse (`thead` pegajoso). Verificado en el navegador.

**Medido, desglose de 112 y 113 (desanclada, umbral propio + cuidado de los padres, forma log):**
- Todas las muertes son por la fórmula de probabilidad.
- 112 (promedio): 25 % antes del año, 57 % de 1 a 15, 18 % después de 15.
- 113 (suma): 51 % antes del año.
- En ambas, el término de Seguridad de quienes mueren está en el piso (−6.9 en promedio, −20.7 en la suma, que junta 3 pisos). Es el mismo artefacto del piso visto en la vara cómoda.

**Ronda 20 (lanzada):**
- 120: desanclada acotada con vara promedio;
- 121: 120 + razón global;
- 122: 120 + razón propia;
- 123: anclada acotada promedio con pendiente b = 2 y REPRO_C −12;
- 124: lo mismo con b = 3 y REPRO_C −18.
- REPRO_C escala con b para conservar el centro, porque la reproducción usa la misma pendiente.

### 20261207 (4): ronda 20 validada, ronda 21 lanzada

**Medido (`_validacion_ronda20`):**
- 120, 121 y 122 (desanclada acotada con vara promedio; sin razón, con razón global, con razón propia): extintas en las 4 semillas. Hubo 143, 111 y 113 nacimientos en total y ningún bebé sobrevivió al primer año. Confirma la explicación de la acotada en la desanclada: en su vara, un agente muere con probabilidad 0.5 por semana.
- 123 (anclada acotada promedio, b = 2, REPRO_C −12): 10 nacimientos, población 52, −2.1 %/año. Siler 0.63.
- 124 (b = 3, REPRO_C −18): 0 nacimientos, población 56, −1.6 %/año. Siler 0.56.
- El buen puntaje de Siler en 123 y 124 no vale: sin nacimientos solo envejecen los fundadores.
- Error mío: escalé REPRO_C con b suponiendo que (protección − riesgo) rondaba 6. Medido en 116, D está entre −0.5 y +0.5, así que REPRO_C casi no debe moverse al subir b.

**Ronda 21 (lanzada):** 125 b2 c−6, 126 b2 c−7, 127 b3 c−6, 128 b3 c−7.5.

### 20261207 (5): ronda 21 validada

Medido (`_validacion_ronda21`). Las referencias son las mismas de siempre.

| Piloto | Pendiente b | REPRO_C | Puntaje Siler | Superv. 15 | Pobl. final | Crec. %/año | Fecundidad | Muerte 0-1 | Distancia |
|---|---|---|---|---|---|---|---|---|---|
| 116 | 1 | −6 | 1.44 | 0.49 | 98 | −0.03 | 4.44 | 0.019 | 0.82 |
| 125 | 2 | −6 | 1.79 | 0.25 | 101 | +0.08 | 7.34 | 0.012 | 1.16 |
| 126 | 2 | −7 | 1.82 | 0.35 | 85 | −0.33 | 4.92 | 0.009 | 1.05 |
| 127 | 3 | −6 | 1.50 | 0.18 | 110 | +0.71 | 9.76 | 0.032 | 1.15 |
| 128 | 3 | −7.5 | 1.58 | 0.24 | 89 | +0.07 | 6.66 | 0.022 | 1.07 |

**Lectura:**
- Subir la pendiente no hace morir a los bebés (siguen en 1-3 %). Lo que sube es la muerte de los niños de 1 a 15 años, y para compensarla hacen falta más hijos.
- La pendiente 1 sigue siendo la mejor.
- El hueco de muerte infantil no se cierra con las constantes de la anclada.

### 20261207 (6): costo real del parto, exigencia en cascada, destete y rama monoanclada (interruptores apagados)

Son propuestas del usuario (7 dic). Todo está apagado por omisión.

**Leído en el código antes de implementar:**
- La reproducción calibrada es `b*(protección − riesgo) + REPRO_C + dilución`, con dilución = log(vivos / vivos en edad fértil). Se omite si hay nivel base propio.
- La desanclada es σ(protección − riesgo + dilución).
- El parto es instantáneo al ganar el sorteo. La gestación y la infertilidad posparto se cuentan después del parto, como tiempo de espera para el siguiente.

**Implementado:**
- `COSTO_PARTO_REAL`. Con la regla "dote", lo que pasa en el parto:
  - quien da a luz gasta además, como costo, el excedente de Energía que no fue a la dote;
  - gasta también la Seguridad que le queda sobre su umbral después de la dote;
  - el costo se cobra en partes iguales cada día durante GESTACION_DIAS + INFECUNDIDAD_POSPARTO_DIAS (967 días);
  - la Energía puede llegar a cero, y entonces muere de hambre;
  - la pareja sigue pagando solo su dote.
- Interpretación mía: "la Seguridad, igual" se leyó como "excedente sobre el umbral de Seguridad", en espejo de la Energía. Leerlo como "toda la Seguridad" dejaría al progenitor en cero.
- `EXIGENCIA_CASCADA_MENORES`. Un menor de 12 años que busca Energía o Seguridad le pide a la cascada: padres, hermanos, otros familiares, amigos y extraños.
  - Un escalón "puede ayudar" si alguien tiene algo mayor que cero.
  - El donador da lo que tenga, hasta lo que le falta al menor para su umbral, sin el tope del vínculo y sin el candado del mercado de Seguridad.
  - El menor camina hasta el donador y paga el paso, igual que antes.
- `DEPENDENCIA_INFANTIL_ANIOS` (destete; se probará con 2.5 años, Sellen 2001, por verificar).
  - Antes de esa edad, el menor no usa parches de Energía ni de Seguridad.
  - Después, los parches siguen al final de la cascada, como hoy.
- `MONOANCLA_K`. Con la misma k para los dos motores:
  - muerte: σ(D − k);
  - reproducción: σ(D_repro − k).
  - Solo actúa fuera de "calibrada".
- Rejilla de k, fijada antes de correr y expresada como muerte anual en la vara:

  | Muerte anual en la vara | k |
  |---|---|
  | 0.5 % | 9.247 |
  | 1 % | 8.551 |
  | 2 % | 7.853 |
  | 5 % | 6.921 |
  | 10 % | 6.201 |

**Identidad:** con todo apagado da lo mismo que el código anterior, y k = 0 da lo mismo que la desanclada acotada. Probado a 365 días con una semilla; solo difiere el CSV de parámetros.

**Ronda 22 (lanzada):**
- 129-133: monoanclada acotada con vara promedio, base 120, una k por renglón de la rejilla;
- 134: el 115 (sin motor de muerte) + costo del parto + exigencia + destete 2.5;
- 135: el 116 (anclada) + lo mismo;
- 136: el 115 + solo costo del parto.

### 20261207 (7): sin destete

- Decisión del usuario: "Sin destete". `DEPENDENCIA_INFANTIL_ANIOS` queda en el código, apagado (None), y no se usará en los pilotos.
- La ronda 22 ya estaba corriendo y las corridas están en cola, así que los pilotos 134 y 135 se quedan con destete de 2.5 años. Solo sirven de comparación.
- Ronda 23 (2 pilotos, se lanza sola al terminar la 22):
  - 137: 115 + costo del parto + exigencia, sin destete;
  - 138: 116 + costo del parto + exigencia, sin destete.

### 20261208 (1): REPRODUCCION_SIN_SORTEO (rama sin motor de muerte sin ninguna constante)

- Usuario: "La rama sin motor de muerte todavía tiene una constante: la de reproducción. Quítala".
- Interruptor `REPRODUCCION_SIN_SORTEO` (apagado por omisión). Es reproducción al estilo Sugarscape. Cada semana tiene un hijo quien cumple todo esto:
  - está en edad fértil (12-55);
  - ya pasó la gestación y la infertilidad posparto (967 días);
  - encuentra pareja en su vecindad;
  - puede pagar la dote (excedente de Energía ÷ (n + 1) ≥ energiaminima).
- No se usan el sorteo, REPRO_C ni la pendiente.
- La cadencia semanal es la que ya usaba el sorteo, y la declaro como parámetro de diseño.
- Identidad: apagado, da lo mismo que el código anterior (365 días, una semilla; solo difiere el CSV de parámetros).
- Prueba rápida, medida (1 semilla, 4 años, base 137): 121 nacimientos y población de 100 a 142. Crece rápido. Solo lo frena la escasez de recursos (capacidad de carga).
- Ronda 24 (se lanza sola al terminar la 23):
  - 139: 115 + sin sorteo;
  - 140: 137 (115 + costo del parto + exigencia, sin destete) + sin sorteo.

### 20261208 (2): ronda 22 validada

Medido (`_validacion_ronda22`, 4 semillas, 30 años, ninguna extinta).

| Piloto | Qué lleva | Puntaje Siler | Superv. 15 | Pobl. final | Crec. %/año | Fecundidad | Muerte 0-1 |
|---|---|---|---|---|---|---|---|
| 129 | monoanclada k 9.25 (0.5 %/año en la vara) | 1.93 | 0.56 | 79 | −0.89 | 2.55 | 0.003 |
| 130 | monoanclada k 8.55 (1 %) | 2.00 | 0.37 | 94 | −0.17 | 4.29 | 0.003 |
| 131 | monoanclada k 7.85 (2 %) | 2.10 | 0.26 | 82 | −0.62 | 5.33 | 0.004 |
| 132 | monoanclada k 6.92 (5 %) | 1.86 | 0.19 | 104 | +0.48 | 9.48 | 0.008 |
| 133 | monoanclada k 6.20 (10 %) | 1.70 | 0.18 | 111 | +1.01 | 11.6 | 0.018 |
| 134 | 115 + costo del parto + exigencia + destete | 1.26 | 0.53 | 65 | −1.44 | 1.90 | 0.021 |
| 135 | 116 + costo del parto + exigencia + destete | 1.64 | 0.50 | 60 | −1.21 | 4.48 | 0.022 |
| 136 | 115 + solo costo del parto | 1.21 | 0.56 | 79 | −0.85 | 1.93 | 0 |

**Lectura:**
- La monoanclada sobrevive en toda la rejilla. Mi aviso de extinción fue incorrecto: quienes están en edad fértil están lo bastante sobre su vara para reproducirse.
- Al bajar k suben juntos la fecundidad y la muerte de niños. Los bebés casi no mueren (0.3-2 %).
- El destete (134-135) sube la muerte de bebés a ~2 %, todavía lejos de 23 %. El usuario lo descartó.
- El costo del parto solo (136) no mata bebés.

### 20261208 (3): ronda 23 validada

Medido (`_validacion_ronda23`, sin destete, 4 semillas, 30 años, ninguna extinta).

| Piloto | Qué lleva | Puntaje Siler | Superv. 15 | Pobl. final | Crec. %/año | Fecundidad | Muerte 0-1 |
|---|---|---|---|---|---|---|---|
| 137 | 115 + costo del parto + exigencia | 1.56 | 0.53 | 63 | −1.55 | 1.75 | 0.009 |
| 138 | 116 + costo del parto + exigencia | 1.71 | 0.46 | 60 | −1.20 | 4.28 | 0.015 |

**Lectura:** sin destete la muerte de bebés queda en 1-1.5 %. Las dos poblaciones decrecen: el costo del parto reduce los nacimientos.

### 20261208 (4): ronda 24 validada y muerte de madres

Medido (`_validacion_ronda24`, 4 semillas, 30 años, ninguna extinta).

| Piloto | Qué lleva | Puntaje Siler | Superv. 15 | Pobl. final | Crec. %/año | Fecundidad | Muerte 0-1 |
|---|---|---|---|---|---|---|---|
| 139 | 115 + sin sorteo | 1.65 | 0.17 | 159 (CV 0.06) | −0.40 | 12.0 | 0 |
| 140 | 115 + sin sorteo + costo del parto + exigencia | 2.12 | 0.25 | 130 (CV 0.10) | −0.56 | 11.5 | 0.029 |

**Edad al morir y muertes de madres** (madre = quien dio a luz y murió en los 967 días siguientes al parto). Medido con los CSV de muertes y nacimientos:

| Piloto | <1 año | 1-5 | 5-15 | 15+ | Partos | Madres muertas | % por parto |
|---|---|---|---|---|---|---|---|
| 137 (costo + exigencia) | 1 % | 10 % | 24 % | 66 % | 225 | 95 | 42 % |
| 138 (anclada + costo + exigencia) | 1 % | 9 % | 32 % | 58 % | 278 | 66 | 24 % |
| 139 (sin sorteo) | 0 % | 14 % | 73 % | 13 % | 2342 | 169 | 7 % |
| 140 (sin sorteo + costo + exigencia) | 4 % | 26 % | 41 % | 29 % | 1945 | 538 | 28 % |

**Lectura:**
- Sin sorteo (139), la población sube y se queda alrededor de 159, con poca variación entre semillas. Es la capacidad de carga del terreno, como en Sugarscape, y sale sin ninguna constante.
- El precio son 12 hijos por mujer, y el 73 % de las muertes ocurre entre los 5 y los 15 años, por hambre.
- El costo del parto con exigencia mata a las madres: 24-42 % por parto. La referencia en cazadores-recolectores es del orden de 1-2 % (estimado, por verificar). Leído en el código: la madre se queda sin colchón de reservas porque el costo se lleva su excedente y luego los hijos le exigen lo que tenga. Es un defecto del diseño que hay que corregir, no algo que se arregle afinando.

### 20261208 (5): exigencia y costo del parto sujetos a KillSwitch; ronda 25 lanzada

**Corrección del usuario** (fue un error de redacción en su propuesta): con el KillSwitch apagado, el donador da solo lo que tiene sobre su umbral; con el KillSwitch encendido, da todo, aunque quede por debajo. En los dos casos da hasta cubrir lo que le falta al menor.
- Aplica a la Energía y a la Seguridad de la exigencia en cascada.
- Aplica también a la Seguridad del costo del parto: con COSTO_PARTO_REAL, la dote de Seguridad es lo disponible ÷ (n + 1), y el costo es lo disponible menos la dote.
- Identidad con la configuración del 115: idéntico, incluido el CSV de parámetros.

**Medido en los controles, y corrijo mi lectura del 20261208 (4):**
- "Madres muertas" no es mortalidad materna: es cualquier muerte en los 967 días posteriores a un parto, y eso incluye la muerte de fondo de los adultos.
- En los controles da 15.1 % (115) y 8.1 % (116). Solo con el costo del parto (136) da 15.7 %, igual que el control.
- El exceso del 137 (42 %) lo causó la exigencia, que obligaba a los padres a dar todo lo que tenían. No lo causó el costo del parto.

**Ronda 25 (lanzada):**
- 141 y 142: rama sin motor, con sorteo pero sin constante. La reproducción usa σ(protección − riesgo + dilución), con ANCLAJE_DEMOGRAFICO False y MUERTE_PUNTO_CERO "logistica", sin REPRO_C. 141 en forma log, 142 en forma acotada.
  - Leído en el código: MUERTE_SOLO_ENERGIA sale de la evaluación de muerte antes de la fórmula, así que la muerte sigue siendo solo por hambre. REPRO_C solo se usa en la rama "calibrada".
- 143 = 137, 144 = 140 y 145 = 138, ya con la corrección del KillSwitch (apagado).
- 146-149: monoanclada con k para 0.1 %, 0.25 %, 20 % y 30 % de muerte anual en la vara (k 10.858, 9.941, 5.449 y 4.979).

### 20261208 (6): PIB per cápita (indicador de reporte)

- Pedido del usuario: "El PIB percapita lo puedes meter ya, es un indicador para reporte".
- Se calcula en `_registrar_pib_per_capita`, cada día y sin números aleatorios. No cambia la dinámica.
- Producto del día = Energía obtenida de los renovables (con tecnología y extracción cooperativa) + Seguridad extraída de los no renovables. Por persona = ÷ vivos.
- Se guardan tres valores:
  - el valor diario;
  - el de los 365 días previos (total ÷ promedio de vivos);
  - la tasa anual, que compara los últimos 365 días con los 365 anteriores.
- La tasa existe desde el día 730 y cambia cada día. Queda guardada en `model.pib_tasa_anual` para usarla en D1.
- Archivo: `pib_per_capita_S*.csv`.
- Identidad: 800 días con la configuración del 116. Todos los CSV anteriores salen iguales; solo aparece el nuevo.

### 20261208 (7): PIB en unidades de energía y D1 (UMBRAL_CRECE_PIB)

**PIB en energía.** La Seguridad se convierte con su peso en la pirámide: 0.08 × ESCALA_CONSUMO_PIRAMIDE = 0.8 unidades de energía por unidad de Seguridad. Es la conversión que el usuario decidió el 27 nov 2026 para la evaluación de destinos ("así todo quedaría en unidades de energía"). El CSV agrega la columna `Seguridad_en_energia_dia`.

**D1 (`UMBRAL_CRECE_PIB`, apagado por omisión):**
- Cuando un umbral crece (necesidad cubierta ayer y hoy), ahora se multiplica por 1 + NeedsGrowthFactor + r.
- r es la tasa diaria equivalente a la tasa anual del PIB per cápita: (1 + tasa)^(1/365) − 1.
- r solo cuenta si es positiva, y vale 0 antes del día 730.
- Se aplica a todos los agentes, también al umbral propio de los menores dentro de la herencia gradual.
- Decisiones mías, reversibles:
  - "solo positiva": así una recesión no reduce las aspiraciones, en línea con la adaptación hedónica asimétrica;
  - "todos los agentes": el usuario habló de "los umbrales" sin restringir.
- Identidad: apagado, solo difieren el CSV de parámetros y el de PIB (por la columna nueva). Prueba rápida encendido: corre 900 días sin error.

**Ronda 26 (encolada tras la 25):**
- 150: 116 (bianclada) + D1, sin herencia (sustituto);
- 151: 116 + D1 con herencia gradual (complemento);
- 152: 139 (sin motor, sin sorteo) + D1, sin herencia;
- 153: 139 + D1 con herencia gradual.

### 20261208 (8): ronda 25 validada

Medido (`_validacion_ronda25`, 4 semillas, 30 años, ninguna extinta). "Madres" = muertes en los 967 días posteriores a un parto. Los controles dan 15.1 % (115), 8.1 % (116) y 7.2 % (139).

| Piloto | Qué lleva | Siler | Superv. 15 | Pobl. final | Crec. %/año | Fecundidad | Muerte 0-1 | Madres |
|---|---|---|---|---|---|---|---|---|
| 141 | sin motor, sorteo sin constante, log | 1.47 | 0.18 | 161 | +0.06 | 12.8 | 0 | 8.5 % |
| 142 | sin motor, sorteo sin constante, acotada | 1.53 | 0.17 | 154 | −0.21 | 12.4 | 0 | 7.5 % |
| 143 | 115 + costo + exigencia (KillSwitch) | 1.27 | 0.92 | 85 | −0.58 | 1.27 | 0 | 25.2 % |
| 144 | 139 + costo + exigencia (KillSwitch) | 2.54 | 0.35 | 233 | +0.90 | 9.32 | 0 | 40.2 % |
| 145 | 116 + costo + exigencia (KillSwitch) | 2.03 | 0.71 | 100 | +0.20 | 3.31 | 0.004 | 16.0 % |
| 146 | monoanclada 0.1 % | 1.31 | 0.76 | 57 | −1.97 | 0.40 | 0 | — |
| 147 | monoanclada 0.25 % | 1.15 | 0.61 | 58 | −1.90 | 0.77 | 0 | — |
| 148 | monoanclada 20 % | 1.37 | 0.15 | 105 | +0.93 | 12.5 | 0.055 | — |
| 149 | monoanclada 30 % | 1.36 | 0.16 | 99 | +1.10 | 14.0 | 0.068 | — |

**Lectura:**
- **Sorteo sin constante (141, 142) ≈ sin sorteo (139).** Sin constante, la probabilidad es casi 1 para quien puede pagar la dote, así que el sorteo no frena nada. La forma (log o acotada) casi no cambia el resultado.
- **La exigencia con KillSwitch salva a los niños.** En el 143 la supervivencia a 15 sube de 0.55 a 0.92, y en el 145 de 0.49 a 0.71. El 145 da 3.3 hijos por mujer (referencia 2.85) con la población estable.
- **Las madres siguen muriendo de más:** 25 % contra 15 % en el control (143) y 40 % contra 7 % (144). Leído en el código: el costo del parto se cobra cada día aunque la madre ya no tenga excedente, y la puede llevar a cero. Corrección propuesta, en la misma lógica del KillSwitch: con el KillSwitch apagado, el costo diario se cobra solo de lo que tenga sobre su umbral.
- **Monoanclada:** en 30 años no se extingue en ninguna k de 0.1 % a 30 %. Bajo 0.25 % decrece ~2 %/año, con muy pocos nacimientos, y va hacia la extinción a más largo plazo. Desde 20 % crece ~1 %/año con 12-14 hijos por mujer.

### 20261209 (1): decisiones, PIB a precio de mercado, costo del parto sobre el umbral

**Decisiones del usuario (9 dic):**
- Tasa del PIB con los 365 días previos: "sí".
- Social y Estima no entran al PIB: "De acuerdo, no entran".
- Registrar las dos conversiones de la Seguridad (pirámide y precio de mercado): "Este es un enfoque económico que muestra la influencia del comportamiento según maslow en factores económicos".
- Rama sin motor: "eliminemos la constante, ahí termina esa rama". La línea base de la rama sin motor queda sin constante de reproducción (139, sin sorteo). El sorteo sin constante (141, 142) se cierra porque equivale a no tener sorteo.
- Bianclada: el 145 (116 + costo del parto + exigencia con KillSwitch) "se queda entonces en la línea base de su rama".
- Costo del parto: con KillSwitch apagado se cobra solo de lo que la madre tenga sobre su umbral. El usuario lo aceptó: "es congruente con la exigencia en cascada del menor".

**Implementado:**
- PIB a precio de mercado (nominal): la Seguridad se valora al precio promedio del mercado (energía por unidad de Seguridad; el costo del sistema si no hay vendedores). Columnas nuevas: `Precio_seguridad`, `PIB_pc_dia_mercado`, `PIB_pc_365d_mercado`, `Tasa_anual_365d_mercado`. D1 sigue usando la versión de pirámide (real).
- Costo del parto con KillSwitch apagado: el cargo diario es el menor entre el costo y lo que tenga sobre su umbral. Lo que no alcanza se condona, no se acumula.
- Identidad: con todo apagado solo cambia el CSV de PIB (por las columnas nuevas).

**Interrupción:** la sesión se reinició el 9 dic y cortó la ronda 26.
- Siete corridas habían terminado.
- Nueve quedaron incompletas: 151 semilla 4, 152 y 153 completas. Se movieron, sin borrar, a `_incompletas_interrupcion_20261209/` dentro de cada piloto, y se relanzaron con el mismo código de la ronda.

**Ronda 27 (lanzada):**
- 154: 145 con el costo sobre el umbral;
- 155: 144 (sin motor, sin sorteo, costo + exigencia) con el costo sobre el umbral.

### 20261209 (2): PIB real a precios de t = 0, umbral que sigue al PIB, costo del parto en el umbral de la madre

**Decisiones del usuario:**
- PIB real "a precios nominales de t=0".
- "Si el 0.01% por día resulta de una constante arbitraria mía, debe ser sustituido en las líneas base por la tasa de crecimiento del PIB percápita".
- Monoanclada: "según yo no la hemos matado" (correcto). Su línea base es el 129 (k para 0.5 %/año en la vara), con la menor distancia de su rama (0.99).
- Costo del parto en el umbral de la madre, cobrado sobre el umbral original: "adelante, ambas".

**PIB, tres valoraciones de la Seguridad** (columnas `_real`, `_nominal`, `_piramide`):
- real: al precio de mercado del primer día (precios constantes). La usa D1.
- nominal: al precio de ese día.
- pirámide: con el peso fijo 0.8.

Medido en una prueba de 365 días con el 145: el precio vale 1 durante los primeros ~100 días (costo de extracción con los parches llenos) y sube a 6-9 conforme se agotan. El PIB real y el de pirámide quedan casi iguales (precio 1 contra 0.8). El nominal es casi el triple.

**`UMBRAL_CRECE_PIB = "sustituye"`:**
- El umbral crece por 1 + r, sin NeedsGrowthFactor.
- r es la tasa diaria del PIB per cápita real, positiva o negativa: el umbral puede bajar, por la regresión que Maslow admite ante la privación.
- Antes del día 730 r = 0, así que los umbrales no crecen en los primeros dos años.
- Se aplica en el mismo evento de siempre: necesidad cubierta ayer y hoy.
- `True` o `"complemento"` conservan lo de la ronda 26 (1 + NGF + r positiva).

**`COSTO_PARTO_EN_UMBRAL`** (requiere COSTO_PARTO_REAL, apagado por omisión):
- Mientras paga el costo del parto, los umbrales de Energía y Seguridad de la madre suben en el costo diario.
- La subida no participa del crecimiento de umbrales y se retira al terminar el periodo de 967 días.
- Sin KillSwitch, el cobro se hace sobre el umbral original.

**Identidad:** con todo apagado solo cambian el CSV de parámetros (fila nueva) y el de PIB (columnas nuevas). La prueba rápida encendida (145 + costo en umbral + sustituye) corre 1,100 días sin error.

**Ronda 28 (encolada tras la 27, 6 pilotos):**
- 156: 145 + costo en umbral;
- 157: 156 + PIB sustituye;
- 158: 144 + costo en umbral;
- 159: 158 + PIB sustituye;
- 160: 129 (monoanclada) + costo + exigencia + costo en umbral;
- 161: 160 + PIB sustituye.

### 20261209 (3): inflación y crecimiento del PIB real en la pizarra (Analytics)

Petición del usuario: "También podemos medir inflación!". Se agregó `pz_economia` en el Analytics, que pone en la pizarra dos columnas de reporte. No entran a la distancia.

**Cómo se calcula.** Se reconstruye todo de las columnas diarias del CSV de PIB, así que sirve para las dos versiones del archivo (rondas 27 y 28 en adelante):
- PIB real del día = Energía + Seguridad × precio del día 1.
- PIB nominal del día = Energía + Seguridad × precio del día.
- Se compara el primer año con el último. Crecimiento real %/año = (PIB real per cápita último ÷ primero)^(1/años) − 1.
- Inflación %/año = lo mismo con el deflactor implícito (nominal ÷ real).

**Límite.** La energía es la moneda del modelo, así que la inflación mide solo el encarecimiento de la Seguridad, pesado por su parte en el producto.

**Prueba (provisional).** Con las corridas de la ronda 27 aún sin terminar (unos 23-25 años), da:
- 154: PIB real +4.7 %/año e inflación +4.5 %/año;
- 155: +1.3 % y +5.4 %.

Solo aparecen en la pizarra los pilotos validados con el archivo nuevo, desde el 154.

### 20261209 (4): precios en días de trabajo (trabajo comandado)

El usuario señaló que "con el avance tecnológico, el valor de esa moneda [la energía] cambia porque hay mayor disponibilidad del recurso". Pidió agregar una vara que no dependa de la energía: "Sí, agrégalo".

**Simulador** (solo reporte). El archivo de PIB agrega tres columnas: `Dias_trabajo_energia`, `Dias_trabajo_seguridad` y `Dias_trabajo_total`. Cuentan los agentes distintos que ese día extrajeron energía, Seguridad o cualquiera de las dos. Solo cuenta la extracción propia; la parte cooperativa extra no suma días.

**Identidad.** Las columnas viejas del PIB son idénticas y el resto de los archivos no cambia.

**Analytics (`pz_economia`).** Añade tres columnas a la pizarra, del primer año al último:
- precio del producto en días = días totales ÷ PIB real;
- precio de la energía en días = días en energía ÷ energía obtenida;
- precio de la Seguridad en días = días en Seguridad ÷ unidades extraídas.

Negativo = cuesta menos esfuerzo. Aparecen desde la ronda 28, que se lanza con este código.

**Prueba de 800 días con el 145** (medido, solo para verificar el cálculo; tasas de arranque, no representativas):
- PIB real +55 %/año e inflación +57 %/año;
- producto en días +21 %/año, energía +6 %/año, Seguridad +28 %/año.

**Límite.** El modelo no tiene horas. Un "día de trabajo" es que el agente extrajo ese día, sin importar cuánto ni cuánto caminó. Solo 5-9 de cada 100 agentes extraen en un día típico.

### 20261209 (5): ronda 27 validada (costo del parto cobrado solo sobre el umbral)

Medido (`_validacion_ronda27`, 4 semillas, 30 años, ninguna extinta). Madres = muertes en los 967 días tras un parto.

| Piloto | Qué lleva | Siler | Superv. 15 | Pobl. final | Fecundidad | Muerte 0-1 | Madres | PIB real %/año | Inflación %/año |
|---|---|---|---|---|---|---|---|---|---|
| 145 (antes) | bianclada + costo + exigencia | 2.03 | 0.71 | 100 | 3.31 | 0.004 | 16.0 % | — | — |
| 154 | 145 con cobro sobre el umbral | 1.80 | 0.69 | 94 | 3.25 | 0.013 | 10.9 % | +3.85 | +2.06 |
| 144 (antes) | sin motor, sin sorteo + costo + exigencia | 2.54 | 0.35 | 233 | 9.32 | 0 | 40.2 % | — | — |
| 155 | 144 con cobro sobre el umbral | 2.49 | 0.36 | 234 | 9.18 | 0 | 35.4 % | +0.58 | +2.51 |

**Lectura:**
- En la bianclada, la corrección baja las muertes de madres de 16 % a 11 %, cerca del control sin costo (116: 8 %), y mejora el Siler (2.03 → 1.80).
- En la sin motor sin sorteo casi no cambia (40 % → 35 %, control 139: 7 %). Ahí las madres paren cada vez que pueden pagar la dote (9 hijos), así que el exceso viene de la frecuencia de partos, no del cobro.

### 20261209 (6): error en el segundo parto con COSTO_PARTO_EN_UMBRAL; ronda 28 relanzada

**El error.** Las 24 corridas de la ronda 28 fallaron en el segundo parto de una misma madre. Al terminar el primer periodo, la subida del umbral queda en None, y el código intentaba desempacarla como pareja (`TypeError`).
- Causa: la prueba rápida (1,100 días) tuvo un solo nacimiento, así que nunca pasó por un segundo parto.
- Corrección: si no hay subida vigente se usa (0, 0). No cambia nada con el interruptor apagado.
- Las corridas fallidas y la copia del código con el error se movieron, sin borrar, a `_fallidas_error_20261209/` en cada piloto. La consola vieja quedó como `ronda28_consola_error_20261209.log`.

**Ronda 28 relanzada con el código corregido.** Ya hay madres con un segundo parto en el 156, y ninguna corrida ha fallado.

### 20261209 (7): ronda 26 validada (D1 como complemento)

Medido (`_validacion_ronda26`, 4 semillas, 30 años, ninguna extinta). D1 aquí = umbral crece 1 + NGF + tasa del PIB (solo positiva), con el PIB en su versión de pirámide (código del 8 dic).

| Piloto | Qué lleva | Siler | Superv. 15 | Pobl. final | Fecundidad | Muerte 0-1 | Distancia |
|---|---|---|---|---|---|---|---|
| 116 (control) | bianclada, herencia gradual | 1.44 | 0.49 | 98 | 4.44 | 0.019 | 0.82 |
| 150 | 116 + D1, sin herencia | 1.88 | 0.38 | 106 | 5.41 | 0.006 | 0.96 |
| 151 | 116 + D1, con herencia | 1.66 | 0.45 | 103 | 5.30 | 0.014 | 0.90 |
| 139 (control) | sin motor, sin sorteo | 1.65 | 0.17 | 159 | 12.0 | 0 | 1.55 |
| 152 | 139 + D1, sin herencia | 1.35 | 0.11 | 140 | 12.0 | 0 | 1.60 |
| 153 | 139 + D1, con herencia | 1.26 | 0.12 | 163 | 12.1 | 0 | 1.47 |

**Lectura:**
- En la bianclada, D1 empeora la distancia (0.82 → 0.90 con herencia), con menos supervivencia infantil y más hijos.
- En la sin motor casi no cambia la distancia.
- Con D1, quitar la herencia empeora en las dos ramas (150 contra 151 y 152 contra 153).

**Límite.** El 150 y el 152 cambian dos cosas a la vez (D1 encendido y herencia apagada), y no hay un control "116 sin herencia". Su efecto no se puede atribuir solo a D1.

**Vigencia.** D1 como complemento quedó superado por la decisión del 9 dic: el PIB sustituye a la constante (ronda 28, 157/159/161).

### 20261209 (8): ronda 28 validada (costo en el umbral de la madre, PIB en lugar de la constante)

Medido (`_validacion_ronda28`, 4 semillas, 30 años, ninguna extinta). Madres = muertes en los 967 días tras un parto. Las columnas en días de trabajo son %/año del primer al último año; negativo = cuesta menos esfuerzo.

| Piloto | Qué lleva | Siler | Superv. 15 | Pobl. | Fecund. | Muerte 0-1 | Madres | Dist. | PIB real | Inflación | Producto en días | Energía en días | Seguridad en días |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 154 | bianclada, costo sobre umbral | 1.80 | 0.69 | 94 | 3.25 | 0.013 | 10.9 % | 0.80 | +3.85 | +2.06 | — | — | — |
| 156 | 154 + costo en umbral de la madre | 1.73 | 0.69 | 100 | 3.67 | 0.016 | 11.4 % | 0.77 | +3.96 | +1.47 | −2.24 | −2.28 | −0.66 |
| 157 | 156 + PIB sustituye a la constante | 1.71 | 0.67 | 104 | 3.70 | 0.014 | 10.2 % | 0.79 | +4.03 | +2.42 | −2.54 | −2.58 | −1.12 |
| 155 | sin motor sin sorteo, costo sobre umbral | 2.49 | 0.36 | 234 | 9.18 | 0 | 35.4 % | 1.23 | +0.58 | +2.51 | — | — | — |
| 158 | 155 + costo en umbral | 2.52 | 0.36 | 231 | 9.51 | 0 | 36.6 % | 1.26 | +0.04 | −0.14 | −0.46 | +0.05 | −0.64 |
| 159 | 158 + PIB sustituye | 2.50 | 0.36 | 230 | 9.01 | 0 | 34.9 % | 1.23 | −0.06 | −0.16 | −0.34 | +0.17 | −0.42 |
| 129 | monoanclada 0.5 % (control) | 1.93 | 0.56 | 78 | 2.55 | 0 | — | 0.99 | — | — | — | — | — |
| 160 | 129 + costo + exigencia + costo en umbral | 2.10 | 0.81 | 71 | 1.67 | 0.004 | 4.6 % | 1.24 | +5.17 | +1.58 | −2.57 | −2.81 | −0.52 |
| 161 | 160 + PIB sustituye | 2.12 | 0.81 | 89 | 1.61 | 0.004 | 6.0 % | 1.06 | +3.52 | +0.32 | −1.87 | −1.81 | −0.35 |

**Lectura:**
- **Sustituir la constante por el PIB casi no cuesta.** La distancia va de 0.77 a 0.79 en la bianclada, de 1.26 a 1.23 en la sin motor y de 1.24 a 1.06 en la monoanclada. Se puede quitar NeedsGrowthFactor sin perder ajuste.
- **Subir el umbral de la madre no baja sus muertes** (bianclada 10.9 → 11.4 %, sin motor 35 → 37 %). Es neutral.
- **En la sin motor, el exceso de muertes de madres viene de la frecuencia de partos** (9 hijos), no del cobro.
- **Monoanclada con el paquete:** salvan a casi todos los niños (0.81), pero nacen muy pocos (1.6 hijos), la población decrece y la distancia empeora respecto al 129.
- **Economía:** en la bianclada la energía cuesta 2.3-2.6 % menos esfuerzo cada año (tecnología) y la Seguridad solo 0.7-1.1 % menos. Por eso la Seguridad se encarece frente a la energía (inflación +1.5 a +2.4 %). Es el efecto que señaló el usuario: la "moneda" pierde valor con la tecnología. En la sin motor, la población se duplica y la energía ya no se abarata en esfuerzo (+0.05 a +0.17 %), y el PIB real per cápita no crece.

### 20261210 (1): nombres de los precios del PIB
- Petición del usuario ("De acuerdo con la sugerencia de nombres para los precios"): "real" pasa a llamarse **a precios constantes** (Seguridad al precio del día 1) y "nominal" **a precios corrientes** (al precio del día). La inflación se rotula "deflactor del producto".
- Simulador: las columnas de `pib_per_capita_*.csv` terminan ahora en `_constantes` y `_corrientes` (antes `_real` y `_nominal`). Los números no cambian. Las corridas anteriores conservan sus nombres viejos y el Analytics las sigue leyendo, porque reconstruye todo de las columnas diarias (Energia_dia, Seguridad_dia, precio, Vivos).
- Analytics (`pz_economia`, `pz_pizarra`): encabezados y explicación con los nombres nuevos. Glosario y variantes_en_prueba actualizados.

### 20261210 (2): NeedsGrowthFactor separado, GESTACION_REAL, productividad laboral, pizarra sin economía
Peticiones del usuario del 10 dic.
- **Líneas base** (decisión del usuario): las tres ramas vigentes llevan costo del parto + exigencia + costo sobre el umbral + subida del umbral de la madre + UMBRALES+PIB "sustituye". Bianclada 157, sin motor 159, monoanclada 161. **D1 se llama ahora UMBRALES+PIB.**
- **NeedsGrowthFactor separado según lo que representa** (simulador):
  - `METABOLISMO_CRECE_PIB` (False): el metabolismo crece ×(1 + r) por cruce de umbral, con r la tasa diaria del PIB per cápita a precios constantes.
  - `VELOCIDAD_TASA` (1e-4): reemplaza a NeedsGrowthFactor en la baja de velocidad del modo "infancia". Constante arbitraria.
  - `VELOCIDAD_MODO = "marcha"`: velocidad relativa por edad de Bohannon y Andrews (2011), verificada en la tabla de la guía iWalk (U. de Toronto). Vale 1 hasta los 45 años y baja a 0.68 a los 89.5.
  - `TASA_OLVIDO` (1e-4): reemplaza a NeedsGrowthFactor en el desgaste de la memoria. Calibrado propuesto 4.1e-4 (Roberts y Dunbar 2015, verificado en el texto completo de Europe PMC). Burt (2000) no se pudo leer. Para los hadza no hay tabla de velocidad por edad (Sayre et al. 2020, 2023: bajan con la edad pero siguen muy activos).
  - NeedsGrowthFactor queda solo en los umbrales y el metabolismo cuando sus interruptores PIB están apagados, en el modo de velocidad "vejez" (sin uso) y en atributos `needs_growth_*` que nadie lee.
- **`GESTACION_REAL`** (False; `GESTACION_REAL_COLA` = 0.01, constante arbitraria), propuesta del usuario:
  - el sorteo es la concepción;
  - durante 273 días la madre no paga, y con COSTO_PARTO_EN_UMBRAL su umbral sube en el costo diario de siempre;
  - si muere en ese periodo, el hijo no nace;
  - al parir, la dote y el costo se calculan sobre el umbral original;
  - el costo se cobra en los 694 días de la lactancia, de forma exponencial decreciente;
  - la pareja paga su dote al nacer el hijo, si sigue viva;
  - registro nuevo: `gestaciones_S*.csv` (concepción, parto, fin del cobro, muerte en gestación o lactancia; reserva al parto, costo y pagado).
- **Productividad laboral**: nueva columna diaria `Productividad_laboral_dia` en pib_per_capita (producto a precios constantes ÷ días de trabajo).
- **Prueba de identidad** (medida): 157 con el código anterior y con el nuevo, semilla 1011201, 4000 días y 33 nacimientos.
  - Los 36 archivos de salida son idénticos byte a byte, salvo el de parámetros (tiene renglones nuevos) y el del PIB (tiene la columna nueva).
  - En el del PIB, las columnas comunes son idénticas.
  - Prueba de humo de los cuatro interruptores juntos, 4000 días: sin errores, con 31 concepciones, 27 partos, 1 muerte en gestación y 5 en lactancia.
- **Analytics**:
  - `pz_economia` agrega productividad laboral y comercio de Seguridad (sector servicios, fuera del PIB).
  - La pizarra ya no muestra la economía, que va a `_pizarra/economia_pilotos.csv`.
  - La pizarra muestra arriba las líneas base vigentes y abajo la bitácora de solicitudes (`docs/bitacora_solicitudes.md`).
  - `--madres` mide muertes maternas por orden de parto, por intervalo y contra un testigo de la misma edad.
- **Muertes maternas en la rama sin motor** (medido en 155, 158 y 159; `_madres_sin_motor/`):
  - no hay gradiente por intervalo entre partos (40-46 % en todos);
  - el primer parto ya tiene 31-32 %;
  - las personas de la misma edad que no parieron mueren más (65-75 %);
  - en el 157, 13 % contra 10 %;
  - **conclusión:** la métrica "madres" (toda muerte en los 967 días tras un parto) no mide la mortalidad por parto, así que no es comparable con el 1-2 % de la literatura.
- Ronda 29 (162-168) lanzada: 157 + metabolismo+PIB, + velocidad "marcha", + olvido 4.1e-4, + gestación real, los cuatro juntos; 161 con k para 1 % y 2 %.

### 20261211 Resultados de la ronda 29 (sin cambios de código)

Medido en `_validacion_ronda29` (4 semillas, 30 años, ninguna extinta) y `_madres_gestacion`. Distancia del 157 = 0.785.
- 162 metabolismo+PIB 0.803, 163 velocidad "marcha" 0.791, 164 olvido 4.1e-4 0.813: no se distinguen del 157 con 4 semillas.
- 165 GESTACION_REAL 0.545, 168 los cuatro 0.601. Mismo ritmo de nacimientos (504 contra 498). Muertes en gestación 8 de 517 concepciones (1.5 %).
- **Artefacto en GESTACION_REAL:** la dote se calcula al parir y el parto gestado no se cancela, así que la dote mediana cae de 14.3 a 1.6 (25 % en cero). La muerte antes del año sube de 1.4 % a 27 %, y 109 de 120 de esas muertes ocurren en los primeros 2 días por falta de energía. La mejora de distancia viene de ahí y no se debe leer como ajuste real. Propuesta pendiente del usuario: apartar la dote al concebir.
- 166 (161 con k para 1 %/año) 0.895 y 2.93 hijos por mujer (referencia 2.85). 167 (k para 2 %) 0.960 y 5.38 hijos por mujer.

### 20261211 (2) GESTACION_DOTE_APARTADA (decisión del usuario: "Sí, apártala")

- Simulador: interruptor nuevo `GESTACION_DOTE_APARTADA` (False por omisión, solo actúa con GESTACION_REAL). En `_concebir` se guardan la dote (Energía, Seguridad) y el costo del parto calculados ese día, y la dote se descuenta de la madre. En `_ejecutar_reproduccion`, al parir, se usan esos valores y no se vuelve a descontar la dote. Si la madre muere gestando, el renglón `muerte_gestante` de gestaciones_S*.csv lleva la dote perdida. Respaldo del código previo en el scratchpad de la sesión (sim_antes_dote_apartada.py).
- Prueba de identidad (157 + GESTACION_REAL, semilla 1011201, 4000 días): código viejo contra nuevo con el interruptor apagado, 37 archivos, todos iguales byte a byte salvo parametros_simulacion (renglón nuevo).
- Prueba de humo encendido (misma semilla, 4000 días): dote mediana 13.5 (apagado 2.1), 0 % de dotes en cero (apagado 22 %), 0 bebés muertos en sus 2 primeros días (apagado 2).
- Ronda 30 (`ronda30.json`): 169 = 165 + dote apartada, 170 = 168 + dote apartada.

### 20261211 (3) Resultados de la ronda 30 (sin cambios de código)

Medido en `_validacion_ronda30` y `_madres_gestacion_dote` (4 semillas, 30 años, ninguna extinta). Con la dote apartada desaparece el artefacto de la ronda 29: dote mediana de 13.7 a 14.0, 0 dotes en cero y 0 bebés muertos en sus 2 primeros días. Distancias: 157 0.785, 169 0.818, 170 0.716. Muerte antes del año 0.7 % y 2.6 %. Muertes en gestación 2.1 % y 1.6 % de las concepciones. Costo medio 31 a 32 de energía, pagado 58 a 63 %. Nacimientos 458 y 473 contra 498, con la misma fecundidad por mujer y el mismo crecimiento, así que no se recalibró.

### 20261212 MEMORIA_SIN_MUERTOS (decisión del usuario: "los muertos deben quitarse de la lista")

- Hallazgo (leído en el código): la memoria de intercambios no tiene tope y nunca borra renglones, ni siquiera de los muertos. El olvido solo encoge los valores, (1 + TASA_OLVIDO)^(−días sin verse). Los muertos pesaban en tres lugares: (1) entre los 5 candidatos a amigo (se descartan por no estar vivos, pero ocupan lugar y pueden dejar a alguien sin amistad nueva); (2) en la muestra del percentil 90 que fija el umbral de amistad; (3) en la del percentil 10 que fija el umbral de olvido.
- Simulador: interruptor nuevo `MEMORIA_SIN_MUERTOS` (False por omisión). En `_morir`, si está encendido, el renglón del muerto se borra de la memoria de cada vivo y se invalida su caché del vínculo. Respaldo del código previo en el scratchpad de la sesión (sim_antes_memoria_sin_muertos.py).
- El usuario pidió no agregar un contador del tamaño de la memoria.
- Prueba de identidad (170, semilla 1011201, 3000 días): código viejo contra nuevo con el interruptor apagado, 37 archivos iguales byte a byte salvo parametros_simulacion. Encendido corre sin error; con 1 semilla las diferencias (635 contra 652 amistades formadas, 7.96 contra 7.40 amigos por persona al final) no son concluyentes.

### 20261213 Ronda 31: olvido 0 contra 0.00041 en bianclada y sin motor (sin cambios al simulador)

- Pilotos (`ronda31.json`, 4 semillas, 10950 días, todos con MEMORIA_SIN_MUERTOS): 171/172 = 170 + umbral propio + cuidado de los padres, olvido 0 / 0.00041; 173/174 = 159 + gestación real + dote apartada + metabolismo+PIB + velocidad por edad, olvido 0 / 0.00041.
- Distancias: 171 1.178, 172 1.212 (157 0.785, 170 0.716); 173 1.440, 174 1.393 (159 1.234). Fecundidad 9.1 y 8.9 en la bianclada (umbral propio y cuidado suben la protección del sorteo; REPRO_C −6 queda descalibrado), 12.3 y 11.7 en sin motor.
- Hallazgo: parpadeo de amistades. 97-98 % de los registros examigo_olvido duran 7 días o menos y el par se vuelve a formar; en el 100 % de los parpadeos revisados (171, semilla 1011201) los deshace el mismo agente que formó la amistad. Pérdidas con más de 30 días de duración: 157 10.2, 164 8.0, 171 17.5, 172 28.2, 173 61.8, 174 100.0 (promedio por semilla). Causa probable (deducida del código, no verificada con instrumento): al hacerse amigos se abre la Estima con signo al azar y el tamaño del intercambio sube con el factor de vínculo; un intercambio malo deja el valor neto bajo el percentil 10 y la depuración semanal deshace la amistad.
- Analytics: la columna "Otras opciones" de la pizarra ahora nombra dote apartada, muertos fuera de la memoria y "sin olvido".

### 20261214 Ajustes a la amistad y la memoria (decisión del usuario, puntos 1 a 8)

**Pedido del usuario (resumen):** que los ajustes queden en todas las líneas base vivas (157, 159, 161, 166, 170 y sus derivadas) y en los pilotos que salgan de ellas, cada uno con su interruptor apagado por omisión y su prueba de identidad, y encendidos después en los extra de las líneas base.

**Criterio de diseño (punto 3), justificación:** dejar de verse no cuenta, cuenta el valor intercambiado. Por eso se quita el desgaste de la memoria (punto 2) y el olvido deja de ser un parámetro de entrada. Pasa a ser un resultado que se mide: amistades desplazadas por otras con más valor al llenarse el cupo, o que quedaron abajo del corte del 10 % porque el valor de los demás creció, o cuyo valor neto se volvió negativo. Ese resultado se compara con Roberts y Dunbar (2015).

**Reciprocidad (punto 4), sin cambio de código:** la probabilidad (buenas + 1) / (total + 2) conserva la historia completa del par. Con TASA_OLVIDO = 0 ya no hay nada que la encoja.

**Interruptores nuevos (simulador, todos False por omisión):**
1. `VALOR_DANO_COMPLETO` (punto 1): en el valor neto se anota el monto completo de un intercambio negativo de Social o Estima. El satisfactor de quien recibe sigue con piso 0. Ejemplo: con 2 de Social y un intercambio de −5, el Social queda en 0 y la memoria anota −5. Los conteos de reciprocidad no cambian.
2. `VALOR_EN_ENERGIA` (punto 5): Social × 0.06·κ y Estima × 0.04·κ antes de sumarse al valor neto. Es la conversión que el usuario definió el 27 nov 2026 para la ruta y que usa el PIB (multiplicar por el peso de la pirámide). El usuario confirmó multiplicar el 14 dic (dividir contradecía la ruta y el PIB). Con κ = 10 un intercambio de Estima pesa 0.44 de uno de Social (antes 0.67).
3. `AMISTAD_CIERRE_POR_MUERTE` (punto 6): la muerte cierra las amistades del muerto ese día (`examigo_muerte`) y lo quita de la lista de amigos de los vivos. Además registra el inicio de la amistad progenitor-hijo como `amigo_primero` en relaciones_*.csv, que antes no tenía fila de inicio. Hallazgo que lo justifica (medido en la ronda 31 con el Analytics nuevo): sin él, los amigos muertos se quedaban en la lista y aparecían como amistades de más de 5 años "que siguen al final", con lo que los años-amistad salían inflados.
4. `AMISTAD_SALE_VALOR_NEGATIVO` (punto 7): en la revisión semanal, un amigo con valor neto menor que 0 deja de serlo (`examigo_valor_negativo`). Se revisa antes del corte del 10 %, para que la causa quede bien puesta. Choque con el primer amigo: se revisó. La gracia de 365 días es global (el primer año de la corrida) y solo protege a las amistades iniciales del día 0, tanto en el corte del 10 % como en esta regla. La amistad progenitor-hijo de los nacidos después no tiene gracia, igual que antes con el corte del 10 %. Decisión tomada: la regla respeta exactamente la misma protección que el corte del 10 %.
5. `REGISTRO_CUPO_SEMANAL` (punto 8): `cupo_semanal_S*.csv`, una fila por semana con el cupo de cada decil, amigos vivos por persona, cuántos llegaron a su cupo, pérdidas por cupo en la semana (al formar y en la revisión) y personas con valor positivo en la memoria. Solo registro.

**Punto 2:** `TASA_OLVIDO` = 0 en los extra de las líneas base. La regla del 90 % / 10 % y el cupo no cambian.

**Punto 6, registro:** se reutiliza relaciones_*.csv (inicio = `amigo` o `amigo_primero`, fin = `examigo_*`), sin archivo duplicado. El Analytics arma la tabla de duraciones.

**Líneas base:** nuevo archivo `programas/utilidades_ofat/lineas_base.json` con el extra original de 157, 159, 161, 166 y 170 y el extra con el paquete (los cinco interruptores, TASA_OLVIDO 0 y MEMORIA_SIN_MUERTOS del 12 dic). Los pilotos nuevos parten de ahí.

**Analytics:** etiquetas de la pizarra (`ajustes de amistad (los cinco)` o cada uno por nombre) y modo nuevo `--amistades NOMBRE=CARPETA ...`. Escribe:
- duraciones de cada amistad;
- distribución por tramo (0-7 días = parpadeo, el análogo a un encuentro de una noche según el usuario; 8-30 días; 1-12 meses; 1-5 años; más de 5) y por causa;
- olvido emergente (tasa anual de pérdida sin muertes, con y sin parpadeos, y vida media);
- cupo de los primeros 5 años contra los últimos 5;
- gráficas de supervivencia (Kaplan-Meier), de duración por causa y de evolución del cupo.

**Tesis:** párrafo (e) del paso 10 (valor intercambiado, reciprocidad y olvido emergente) y referencia RobertsDunbar2015 en referencias.bib. Los incisos (a) a (d) todavía describen la medida vieja por contactos (reescritura pendiente de la sección de amistad).

**Prueba de identidad (aprobada):** código viejo contra nuevo con los cinco interruptores apagados (172, semilla 1011201, 3000 días): 37 archivos iguales salvo parametros_simulacion.

**Prueba corta encendida (170 con el paquete, 600 días, 1 semilla):** corre sin error. 113 salidas por valor negativo, 25 por muerte, 0 por corte del 10 %. Ya a los 1.6 años el cupo de los deciles va de 15 a 26 y la gente tiene 3.4 amigos: nadie llega a su cupo. Es lo que el punto 8 pide vigilar.

### 20261214 Cupo solo sobre el corte del 90 % (interruptor, decisión del usuario)

**Pedido del usuario:** "si el cupo se afloja, que el cupo de cada grupo deje de contar a todas las personas con valor positivo y cuente solo a las que pasan el corte del 90 %, el mismo que se usa para hacerse amigo. Va con interruptor apagado por omisión y prueba de identidad."

**Motivo:** sin olvido por desgaste, la lista de personas con valor positivo en la memoria solo crece, y con ella el cupo. En la prueba corta del paquete de amistad (170, 600 días) el cupo ya era de 15 a 26 por decil contra 3.4 amigos por persona, y nadie llegaba a su cupo.

**Cambio:** interruptor `CUPO_SOLO_SOBRE_CORTE` (False por omisión). En `_tamano_social`, con la medida por valor, el segundo número (personas que cuentan para el cupo) pasa a ser el de quienes tienen valor neto mayor que `umbral_amistad_actual`. El decil se sigue ordenando por el valor positivo total recibido. El umbral se recalcula antes que el cupo en el mismo paso semanal, así que ambos usan el corte de la misma semana. Con el interruptor encendido, la columna `socios_valor_positivo_promedio` de `cupo_semanal_S*.csv` reporta a los que pasan el corte.

**Lectura metodológica:** con el interruptor encendido el cupo de un decil es el número promedio de candidatos elegibles para amistad de sus integrantes. Acota sobre todo a quienes tienen más candidatos que el promedio de su grupo.

**Etiqueta en la pizarra:** 'cupo solo sobre el corte del 90 %'. Glosario actualizado. Respaldo: `scratchpad/sim_antes_cupo_p90.py`.

**Decisión posterior del usuario (14 dic):** "esto es linea base para todas las ramas vivas". `CUPO_SOLO_SOBRE_CORTE = True` se agregó al paquete y al extra de las cinco líneas base en `lineas_base.json`. La ronda 32 ya corría sin él, así que mide el paquete sin este cambio. La ronda 33 repite las líneas base con él.

### 20261214 Con el cupo lleno, la amistad nueva entra solo si vale más (interruptor)

**Problema medido** (170 con el paquete y CUPO_SOLO_SOBRE_CORTE, semilla 1011201, 1,500 días): el cupo sí acota (3 a 6 por decil contra 3.3 amigos por persona), pero hubo 54,758 amistades formadas y 54,463 perdidas por cupo, contra 363 y 0 sin el cupo nuevo. Son unos 0.6 intercambios por persona al día. Causa (leída en el código, FIX-R8 de `_formar_amistades_netlogo`): A forma la amistad con B porque B está entre lo más valioso de la memoria de A. Si B está en su cupo, suelta a su amigo de menor valor C, aunque A le valga menos que C (A queda excluido de la salida). Al día siguiente C vuelve a formar con B y B suelta a otro.

**Cambio:** interruptor `CUPO_DESPLAZA_SI_VALE_MAS` (False por omisión) y método `_nuevo_amigo_cabe`. Con el cupo vigente (fuera de la gracia), un candidato solo entra si, para cada uno de los dos que ya está en su cupo, el nuevo vale más (valor neto en su propia memoria) que su amigo de menor valor. Si no, se prueba el siguiente de los cinco candidatos.

**Identidad:** con el interruptor apagado, salida igual a la del código anterior con el cupo sobre el corte encendido (38 archivos iguales salvo parametros_simulacion).

**Encendido (misma semilla, 1,500 días, una sola corrida, no concluyente):** 929 amistades formadas, 639 perdidas por cupo, cupo de 4 a 8 por decil contra 4.4 amigos, 39 de 77 personas en su cupo. Población final 77, igual que sin el cupo nuevo, contra 59 con el intercambio sin fin.

**Decisión:** va en la línea base junto con el cupo sobre el corte (autorización general del usuario para el simulador), porque sin él el cupo pedido produce un artefacto. Etiqueta en la pizarra: 'con cupo lleno entra solo si vale más'. Respaldo: `scratchpad/sim_antes_cupo_vale_mas.py`.

### 20261214 Ronda 32 validada; arreglo en la pizarra del Analytics

**Ronda 32 (medida, ninguna extinta, sin clones: 220 filas por corrida de 30 años y 401 en las de 20,000 días):** distancias 175 = 0.82, 176 = 1.19, 177 = 1.08, 178 = 0.85, 179 = 0.81, 180 = 0.96, 181 = 1.31. Cupo flojo (de unos 30 a unos 50 contra 4.5 amigos, nadie llega). Olvido emergente sin parpadeos de 0.4 a 1.4 % por año. En la rama sin motor, miles de parpadeos por valor negativo (176: 13,591 pérdidas por semilla).

**Analytics (`pz_pizarra`):** la validación con nombres solo numéricos (175=...) guarda el piloto como 175.0 y la expresión `\D*(\d+)` no lo reconocía, así que la ronda no entraba a la pizarra. Ahora acepta `.0` al final.

### 20261214 Amistad mutua en positivo (interruptor, decisión del usuario)

**Problema (ronda 32, medido):** en la rama sin motor de muerte, miles de amistades se forman y se deshacen en 7 días o menos por valor negativo (176: 13,591 pérdidas por semilla en 30 años). Causa (leída en el código): A forma la amistad con su propia memoria aunque B tenga a A en negativo, y la revisión semanal de B la deshace.

**Cambio:** interruptor `AMISTAD_MUTUA_POSITIVA` (False por omisión) y método `_valor_de`. En `_formar_amistades_netlogo`, un candidato solo entra si además tiene a quien forma la amistad con valor neto mayor que 0 en su memoria. Respaldo: `scratchpad/sim_antes_mutua.py`.

**Identidad:** apagado, 38 archivos iguales salvo parametros_simulacion (159 con su extra de línea base, semilla 1011201, 1,500 días).

**Encendido (una semilla, 1,500 días, no concluyente):** 159: amistades formadas 3,086 → 1,510, pérdidas por valor negativo 1,069 → 52, por cupo 1,532 → 999, población 196 → 198. 170: formadas 929 → 768, valor negativo 110 → 22, cupo 639 → 588, población 77 → 64.

**Decisión del usuario:** va en la línea base de todas las ramas vivas. La ronda 33 (182-187) se detuvo a medias porque no lo llevaba; la ronda 34 (188-194) repite las líneas base con todos los ajustes. Etiqueta: 'amistad mutua en positivo'. Desde hoy el cierre de ronda solo actualiza el Claude Sheet (la pizarra HTML se deja de lado).

### 20261214 Líneas base por rama, limpieza de corridas y tesis

**Decisiones del usuario:** la bianclada es el 170 con los ajustes de amistad, la monoanclada el 166 con los ajustes y la sin motor el 159 con los ajustes. 157 y 161 se retiran, 163 y 164 se cierran. `lineas_base.json` marca cada línea con `vigente`. La ronda 34 se redujo a 189, 191 y 192 (los 188 y 190 se detuvieron y se borraron a medias), más 193 y 194 a 20,000 días.

**Analytics:** `pz_describir` escribe "no aplica" en la forma de la rama sin motor cuando no hay sorteo (REPRODUCCION_SIN_SORTEO).

**Borrado (autorizado por el usuario):** carpetas de la ronda 33 (182-187) y 62 corridas sin `resultado.json` (interrumpidas o fallidas): 20_OFAT_lote_nuevo (19), 21_OFAT_lote_nuevo (9), 09_piloto_20000 (2) y las subcarpetas `_incompletas_interrupcion_20261209` y `_fallidas_error_20261209` de los pilotos 151-161.

**Tesis (main.tex):** sección nueva "Ramas del motor demográfico y líneas base" antes del plan de análisis: las tres ramas, el punto neutro (D = 0 con términos acotados, justificado con "la suerte conspira para vivir"), cuadro de parámetros de diseño declarados y árbol simplificado del diseño en TikZ (se agregó `\usepackage{tikz}` y `\usetikzlibrary{babel}`). Texto del usuario guardado en `docs/ideas_del_autor_para_tesis.md`.


### 20261214 Ronda 34 validada (líneas base vigentes con todos los ajustes)

**Corridas:** 189 (159), 191 (166), 192 (170) con semillas 1011201-04 y 10,950 días; 193 (170) y 194 (159) con 20,000 días. Sin extinción. Registro semanal del cupo con 1,565 o 2,858 filas y sin filas repetidas: sin clones.

**Medido:** población final media 233 / 93 / 102 / 44 / 215. Puntaje Siler 2.62 / 1.53 / 1.69 / 1.46 / 2.66. Fecundidad total 9.1 / 2.7 / 3.8 / 3.0 / 9.7. Olvido emergente sin parpadeos 33 / 24 / 26 / 26 / 34 % al año, casi todo por cupo (mediana 14 días). Cupo final 5.5 / 6.1 / 6.7 / 3.4 / 4.6 contra 3.9 / 3.9 / 3.9 / 2.6 / 3.2 amigos.

**Lectura (deducida):** el cupo que cuenta solo a quienes pasan el corte del 90 % queda pegado al número de amigos y el último lugar rota. Se sugirió al usuario quitar el desplazamiento al formar. Salidas en `_validacion_ronda34` y `_amistades_ronda34`.

### 20261214 Sin desplazamiento al formar (interruptor, en prueba)

**Problema (ronda 34, medido):** con el cupo sobre el corte del 90 %, se pierde del 23 al 34 % de las amistades al año sin contar parpadeos, casi todo por cupo (mediana 14 días).

**Cambio:** interruptor `CUPO_SIN_DESPLAZAR_AL_FORMAR` (False por omisión) y método `_ambos_con_lugar`. En `_formar_amistades_netlogo`, si alguno de los dos ya está en su cupo (cupo activo y fuera de la gracia), el candidato no entra y se prueba el siguiente. El desplazamiento de FIX-R8 queda sin efecto porque nadie pasa el cupo al formar.

**Identidad:** apagado, 38 archivos iguales salvo parametros_simulacion (170 con su extra de línea base, semilla 1011201, 1,500 días).

**Encendido (una semilla, 1,500 días, no concluyente):** amistades formadas 768 → 547, pérdidas por cupo 588 → 369, mediana de duración de las desplazadas 10 → 25 días, de 7 días o menos 289 → 112, población 64 → 70. De las 588 pérdidas por cupo sin el cambio, 459 caen en día de recorte semanal: la mayoría venía del recorte cuando el cupo baja.

**Ronda 35:** 195-197 (159, 166, 170; 4 semillas, 10,950 días) y 198-199 (170 y 159, 20,000 días), con el interruptor encendido sobre el extra de la línea base.

### 20261215 Ronda 35 validada (sin desplazamiento al formar)

**Corridas:** 195 (159), 196 (166), 197 (170) con semillas 1011201-04 y 10,950 días; 198 (170) y 199 (159) con 20,000 días; todas con `CUPO_SIN_DESPLAZAR_AL_FORMAR`. Sin extinción; registro semanal del cupo con 1,565 o 2,858 filas sin repetidas: sin clones.

**Medido (contra la ronda 34):** olvido emergente sin parpadeos 22 / 18 / 21 / 19 / 25 % al año (antes 33 / 24 / 26 / 26 / 34). Pérdidas por cupo por semilla 4,132 / 1,748 / 1,574 / 1,890 / 8,126 (antes 8,455 / 2,770 / 2,436 / 3,371 / 14,518). Mediana de la desplazada 28 días (antes 14). Población final media 233 / 93 / 107 / 45 / 221. Puntaje Siler 2.51 / 2.28 / 1.79 / 1.83 / 2.67.

**Lectura (deducida):** lo que queda de pérdidas por cupo viene del recorte semanal cuando el cupo de alguien baja. Se sugirió al usuario que el cupo solo impida entrar. Salidas en `_validacion_ronda35` y `_amistades_ronda35`.

### 20261215 Ronda 36: líneas base sin cupo (en curso)

**Usuario:** "Me parece que el cupo está demás". **Evidencia previa (ronda 32, medido):** el cupo nunca se alcanzó y los amigos se quedaron en 3.7 a 5.4 por persona hasta 54 años. **Ronda 36:** extra de cada línea base con `CUPO_AMISTAD_ACTIVO=False` (sin cambio de código): 200-202 (159, 166, 170; 4 semillas, 10,950 días) y 203-204 (170 y 159, 20,000 días).

### 20261215 Ronda 36 validada (líneas base sin cupo)

**Corridas:** 200 (159), 201 (166), 202 (170) con semillas 1011201-04 y 10,950 días; 203 (170) y 204 (159) con 20,000 días; `CUPO_AMISTAD_ACTIVO=False`. Sin extinción ni clones.

**Medido:** amigos por persona 5.3→4.4 / 4.7→4.5 / 4.6→4.7 / 4.4→3.5 / 5.5→3.8 (primeros contra últimos 5 años), sin crecimiento. Olvido sin parpadeos 1.0 / 0.4 / 0.7 / 0.6 / 1.1 % al año. Pérdidas por valor negativo 345 / 66 / 71 / 93 / 653 por semilla. Población final media 232 / 97 / 99 / 50 / 219. Puntaje Siler 2.44 / 2.50 / 1.53 / 1.56 / 2.60.

**Lectura:** el cupo no hace falta; el corte del 90 % limita el número de amigos.

### 20261215 Amistad de un solo lado (interruptor) y ronda 37

**Usuario:** "yo puedo considerar a una persona amiga pero no necesariamente es mutuo"; después: "probemos ambos". Antes de este cambio la amistad era siempre de los dos lados (quien la forma se agrega en ambas listas).

**Cambio:** `AMISTAD_UNILATERAL` (False por omisión). Formación: solo quien elige agrega al otro. `_disolver_amistad`: solo sale de la lista de quien disuelve. Muerte (con `AMISTAD_CIERRE_POR_MUERTE`): también sale de la lista de quienes lo tenían. Estima en el encuentro y en el beneficio esperado: la da quien considera amigo al otro. Primer amigo: se registra en las dos direcciones. `registrar_relacion_acumulativo` guarda la dirección de amigo/examigo (antes ordenaba los números).

**Identidad:** apagado, 35 archivos iguales salvo parametros_simulacion (159 con su extra y sin cupo, semilla 1011201, 1,500 días), repetida después del cambio en el registro.

**Analytics (`--amistades`):** pares con dirección cuando la corrida tiene AMISTAD_UNILATERAL (leído de parametros_simulacion por renglón); archivo nuevo `amistades_reciprocidad.csv` (fracción de amistades al final que son correspondidas; referencia Almaatouq et al. 2016, cerca de la mitad).

**Prueba (una semilla, 1,500 días, 159 sin cupo, no concluyente):** de dos lados sin regla mutua: 2,308 formadas, 1,747 pérdidas por valor negativo (1,720 en 7 días o menos). De un solo lado: 43 pérdidas por valor negativo, 1,135 amistades dirigidas al final, 83.5 % correspondidas, 5.4 amigos por persona.

**Ronda 37:** 205-207 (159, 166, 170) de dos lados sin regla mutua y 208-210 de un solo lado, todas sin cupo, semillas 1011201-04, 10,950 días.

### 20261215 Ronda 37 detenida y comparada con datos parciales

A pedido del usuario se detuvo la ronda 37 (30 años era demasiado para una pregunta de amistades). Las corridas incompletas (208 x4, 209 semillas 1011203-04, 210 semilla 1011201) recibieron un resultado.json reconstruido con el último día escrito y la marca "parcial": true. 210 semillas 1011202-04 no alcanzaron a escribir datos y quedan fuera. Sin extinción ni filas duplicadas.

Medido: correspondidas 0.87/0.85/0.83 (un lado) contra 1.0 (dos lados); amigos por persona 4.0 a 5.4 en ambas; pérdida sin parpadeos 0.3 a 1.1 % al año en ambas; la 159 de dos lados con 14,009 pérdidas por semilla (parpadeos) contra 228 de un lado. Salidas `_amistades_ronda37` y `_validacion_ronda37`.

### 20261215 Líneas base con amistad de un solo lado y sin cupo

Decisión del usuario ("De un solo lado"). En `programas/utilidades_ofat/lineas_base.json` las líneas vigentes 159, 166 y 170 llevan AMISTAD_UNILATERAL=True, CUPO_AMISTAD_ACTIVO=False y AMISTAD_MUTUA_POSITIVA=False; su extra coincide exactamente con el de 208/209/210 (ronda 37). El paquete de amistad y memoria se actualizó igual. Tesis: paso 10 del Cap. 4 (incisos a-e y cierre), Dunbar en el Marco Teórico, resumen del modelo, cierre del día y tabla de parámetros (se quitan las filas del cupo). Referencia nueva Almaatouq2016 en referencias.bib. No se recompiló la tesis (MiKTeX no funciona en esta máquina).

### 20261215 Analytics: edad al formar y al romper las amistades

`am_nacimientos_corrida` reconstruye el día de nacimiento de cada agente (muertes, censo final, nacimientos y última foto de agentes, en ese orden de confianza inverso). `am_duraciones_corrida` agrega edad_a_inicio, edad_b_inicio, edad_a_fin y edad_b_fin; `am_amistades` escribe amistades_edades.csv. Sin cambios en el simulador. Comprobado en ronda 37: los otros cinco archivos de salida son idénticos byte a byte y ninguna amistad queda sin edad.

### 20261215 Causa de cada nacimiento fallido (registro) y hoja Configuración

- Simulador: interruptor REGISTRO_CAUSA_FALLO_REPRO (False por omisión). True agrega al embudo de reproducción las columnas Fallo_Dote_Insuficiente, Fallo_Sin_Pareja y Fallo_Otra (el simulador ya contaba las causas pero solo escribía el total). Se registra también MUERTE_SOLO_ENERGIA en parametros_simulacion. Respaldo: scratchpad/sim_antes_causa_fallo.py.
- Identidad (1,000 días, 170 y 159, semilla 1011201): apagado, los 37 archivos idénticos al código anterior; encendido, todos idénticos salvo el embudo, que coincide en sus 7 columnas originales. En esa prueba todos los fallos fueron por dote insuficiente.
- Líneas base vigentes: REGISTRO_CAUSA_FALLO_REPRO=True (solo registro).
- Analytics: vd_fallos_reproduccion escribe validacion_fallos_reproduccion.csv con --validacion-demografica. pz_hoja_configuracion agrega la hoja Configuración (valor de cada parámetro en cada línea base, leído del parametros_simulacion de una corrida con el mismo extra, sin contar los interruptores de solo registro).


### 20261215 AHORRO_PARTO_ANTICIPADO (cierra el hueco del ahorro para el parto)

- Hueco encontrado (código): la marca de ahorro para el parto (`_ahorro_parto`) solo se encendía después del primer sorteo ganado sin dote suficiente. Medido en la 193 (170, una semilla, 20,000 días): de lo que costaba el parto solo se cobró el 50 %. En 130 de 155 partos la madre tenía menos que el costo.
- Diseño del usuario, interruptor `AHORRO_PARTO_ANTICIPADO` (False por omisión, solo con GESTACION_REAL):
  - de los 12 a los 55 años el agente ahorra hasta que (sobrante sobre su umbral)/(hijos + 2) ≥ energiaminima;
  - esa es la condición para entrar al sorteo, o para reproducirse en la rama sin motor (+2 verificado en el código: `nuevas_crias + 1` con `nuevas_crias = hijos + 1`);
  - al concebir se aparta una dote fija de energiaminima (Seguridad: hasta energiaminima sin bajar de su umbral) y sigue ahorrando;
  - al parir se entrega la dote, el ahorro se detiene y el sobrante sobre los umbrales se transfiere al hijo en los 694 días de lactancia (ritmo exponencial de GESTACION_REAL_COLA), aparte de lo que el hijo pida;
  - el ahorro vuelve al terminar la lactancia.
- Decisión propia, a revisar con el usuario: el sobrante del parto NO se aparta. Cada día se paga de lo que tenga sobre el umbral y lo que falte se acumula. Primer piloto apartándolo (159, 5 años): las madres quedaban en su umbral y morían en días.
- Identidad (1,000 días, semilla 1011201, 159, 166 y 170 apagado contra el código anterior): todos los archivos idénticos salvo el renglón nuevo de parametros_simulacion. Repetida en la 170 tras el último cambio: idéntica.
- Piloto encendido (5 años, una semilla):
  - transferencia de lactancia pagada al 100 % en las tres ramas;
  - 166: 11 nacimientos y 76 vivos;
  - 170: 6 nacimientos y 69 vivos;
  - 159: 85 nacimientos, 153 vivos y 32 muertes por energía, contra 11 muertes con solo gestación real; 19 madres murieron en la lactancia y 7 gestando. Una madre trazada día a día perdió energía durante toda la gestación con Energía como necesidad activa y la Seguridad en 0, con renovables de sobra en el mundo. Causa sin identificar.
- Líneas base vigentes 159, 166 y 170: GESTACION_REAL, GESTACION_DOTE_APARTADA y AHORRO_PARTO_ANTICIPADO en True.
- docs/otras_opciones.md: lista de "otras opciones" por rama, en uso o no y por qué.


### 20261216 Ciclo reproductivo, herencia y muertos fuera de las cuentas (diseño del usuario)

- Simulador, interruptores nuevos (False por omisión):
  - `CICLO_MENSTRUAL` (con AHORRO_PARTO_ANTICIPADO) y `CICLO_MENSTRUAL_DIAS` 28: la meta de ahorro (umbral de Energía + (hijos + 2) × energiaminima) se fija al empezar el ciclo y se recalcula cada 28 días sin concepción. No se pierde nada. Queda fija en la gestación; ciclo nuevo al destete. Entra al sorteo (o se reproduce sin motor) solo con energía ≥ esa meta. Decisión propia: en la gestación la meta no se recalcula.
  - `HIJOS_SOLO_VIVOS`: los hijos muertos dejan de contar en el término de riesgo y su mediana de referencia (muerte y reproducción), MaxCrias, la meta de ahorro, la dote y la elección de pareja. Método nuevo `_n_hijos()`. El premio de Social y Estima del parto y los registros siguen contando todos los nacimientos.
  - `HERENCIA_AL_MORIR`: lo que el muerto tiene sobre su último umbral (Energía, Seguridad, Social, Estima, más la dote apartada si gestaba) va en partes iguales a sus hijos vivos. Sin hijos vivos, Energía al parche de renovables más cercano y Seguridad al de no renovables más cercano (aunque pase de su máximo), y Social y Estima se pierden. Registro herencias_S*.csv.
  - `CONTACTOS_SIN_MUERTOS`: el muerto sale de la lista de contactos de los vivos.
- AHORRO_PARTO_ANTICIPADO (ajuste del diseño): primera dote de Seguridad = energiaminima × 4/5 (pirámide 5:4:3:2), sin bajar de su umbral. Lo transferido en la lactancia (dote final) = (satisfactor − umbral)/(hijos vivos antes del que nace + 1), supuesto de diseño no calibrado (Becker).
- Identidad (1,000 días, semilla 1011201, 159, 166 y 170 con AHORRO_PARTO_ANTICIPADO y los interruptores nuevos apagados, contra el código anterior): todos los archivos idénticos salvo los cinco renglones nuevos de parametros_simulacion. Respaldo: scratchpad/sim_antes_ciclo.py.
- Líneas base 159, 166 y 170: los cuatro interruptores en True. 159 y 166: METABOLISMO_CRECE_PIB y VELOCIDAD_MODO marcha. 170: PROTECCION_UMBRAL_PROPIO y CUIDADO_PADRES.
- Piloto con todo encendido (5 años, una semilla; varios cambios a la vez, así que no se puede atribuir el efecto a uno solo):
  - 159: 93 nacimientos, 28 muertes (todas por energía), 165 vivos; 16 madres murieron en la lactancia y 3 gestando.
  - 166: 14 nacimientos, 50 muertes (36 por energía), 64 vivos.
  - 170: 32 nacimientos, 36 muertes (23 por energía), 96 vivos.
  - Transferencia de lactancia pagada al 100 % en las tres.
- Analytics: pz_describir nombra las opciones nuevas. Hojas nuevas "Otras opciones" (de docs/otras_opciones.md, con columna "Qué hace") y "Pendientes" (de docs/pendientes.md), con resumen arriba.
- Tesis: párrafo del ciclo reproductivo y la herencia en main.tex, con la dote final como supuesto de diseño (Becker y Lewis 1973) y la cita de Mixcoha (2026) como comunicación personal.


### 20261216 ENERGIA_AGENTE_ESPERADA_REAL (causa de las madres muertas de hambre en la 159)

- Investigación (piloto de 5 años de la 159 con todo encendido): de 28 muertes, 19 eran madres en lactancia o gestación, todas por energía y con Seguridad en 0. Traza día a día de la madre 4: con Energía como necesidad activa (meta de ahorro 50) elegía cada día ir con el agente 18 en vez de a un parche renovable a 1 o 2 casillas. No extrajo energía de parches entre los días 148 y 300 y murió en el 325.
- Causa (código): al evaluar a otra persona como fuente de Energía, el adulto esperaba recibir min(energiaminima, 0.5 × lo que el otro tiene sobre su umbral), hasta 10. interact() en realidad pasa a lo más el factor del vínculo × energiaminima (1 a 2), sin bajar al otro de su umbral NI de su meta de ahorro. Con el ahorro anticipado casi todos los adultos tienen meta, así que casi nadie puede dar. La sobreestimación ya existía antes, pero el ahorro la volvió mortal: la necesidad de Energía no se apaga y la Seguridad se agota porque nunca la busca.
- Interruptor `ENERGIA_AGENTE_ESPERADA_REAL` (False por omisión): el adulto espera exactamente lo que interact() le daría (factor del vínculo × energiaminima, el excedente regalable del otro y lo que le falta; con KillSwitch, lo que le falta hasta lo que el otro tiene). El factor del vínculo se extrajo a `_factor_intercambio()` sin cambios.
- Identidad (1,000 días, semilla 1011201, 159, 166 y 170 apagado contra el código anterior): idénticos salvo el renglón nuevo de parametros_simulacion. Respaldo: scratchpad/sim_antes_eval_agente.py.
- Contraste (5 años, una semilla, líneas base con el interruptor encendido contra apagado):
  - 159: muertes 28 → 1, madres muertas 19 → 0, nacimientos 93 → 123, vivos 165 → 222;
  - 166: muertes 50 → 7, nacimientos 14 → 29, vivos 64 → 122;
  - 170: muertes 36 → 3, nacimientos 32 → 78, vivos 96 → 175.
- Líneas base 159, 166 y 170: ENERGIA_AGENTE_ESPERADA_REAL en True. La población ahora crece mucho más rápido, así que la recalibración de REPRO_C es lo siguiente.
- Tesis: los 28 días se declaran como la convención de los libros de texto, usada como supuesto, y se declara que todos los agentes tienen el mismo ciclo, gestación y lactancia (sin diferencia de fertilidad entre personas).

## 20261216 Cierre de huecos de las líneas base (usuario: "Primero cierra los huecos como recomiendas")

- **Cupo:** en 159, 166 y 170 se apagan REGISTRO_CUPO_SEMANAL, CUPO_SOLO_SOBRE_CORTE y CUPO_DESPLAZA_SI_VALE_MAS (encendidos sin efecto desde que el cupo se apagó el 15 dic). Identidad verificada (1,000 días, semilla 1011201, 100 agentes): todos los archivos iguales salvo parametros y la ausencia de cupo_semanal_S*.csv. Solo cambia lineas_base.json.
- **Deuda de lactancia:** no era hueco (leído en el código). El pago de la lactancia sale cada día de lo que la madre tiene sobre su umbral, sin apartarse, así que lo no pagado se queda con ella si el hijo muere. Sin cambio de código.
- **Círculo PIB → umbrales, olvido (B1) y parpadeos (B2):** se reportan como resultado, sin ajustar.

## 20261216 Ronda 38: recalibración de REPRO_C en la 170 (usuario: "Sí, recalibra REPRO_C en la 170")

Solo la 170 (bianclada). La 159 (sin motor) no tiene sorteo y la 166 (monoanclada) se corre en los lotes con varios valores de MONOANCLA_K, sin calibrar. Motivo: desde el 16 dic la 170 lleva umbral propio, cuidado de los padres, ciclo reproductivo, herencia y la energía esperada real, y en el piloto de 5 años la población crecía mucho más rápido.

**Ronda 38 (lanzada):** 211-215 = extra vigente de la 170 con REPRO_C −6 (control), −7, −8, −9 y −10. Semillas 1011201-04, 10,950 días, 7 procesos, cada corrida en su propio proceso (`resultados_simulacion/ronda38.json`). Criterio fijado antes de ver los resultados: la menor distancia de la pizarra (la misma de todas las rondas), sin extinción. **Corregido el mismo día, antes de tener resultados:** la distancia incluye crecimiento, supervivencia a 15, Siler y muerte antes del año, que la tesis reserva como validación. El criterio pasa a ser solo la fecundidad por agente más cercana a 2.85, sin extinción, como dice la tesis (Grimm et al. 2005). Método completo en docs/metodo_calibracion.md y en el apéndice "Método de calibración paso a paso" de main.tex.

**Ronda 38 detenida (usuario: "Detén las simulaciones").** Se detuvieron el lanzador y sus 7 procesos; no quedó ningún proceso de la ronda. Ninguna corrida terminó (0 resultado.json). Siete corridas habían arrancado (211 x4, 212 x3) y 213-215 no empezaron. Las carpetas 211-215 se borraron el 17 dic con autorización del usuario ("Sí, bórralas"). El plan ronda38.json se conserva para relanzar. Al relanzar se pueden reusar los números 211-215.

### 20261217 Limpieza de corridas incompletas no usadas

Usuario: "Borra las corridas incompletas, no solo las más recientes, todas las incompletas que no usemos". Revisión de las 3,196 carpetas de corrida de `resultados_simulacion`. Ninguna tenía `resultado.json` truncado sin marca (corridas con población viva y menos días de los pedidos: 0).

**Borrado:**
- `21_OFAT_lote_nuevo/G_OFAT_fundadores/E13_edad12.0_semilla1131221`: carpeta a medias que quedó fuera de la limpieza del 14 dic (solo `.lock` y la tabla de tiempo real).
- `210_ronda37_170_un_lado/E1r210_edad12.0_semilla1011202` y las consolas de las semillas 1011202 a 1011204, que nunca escribieron datos (el registro de la ronda 37 ya las dejaba fuera).
- Carpetas 211-215 de la ronda 38 (anotado arriba).

**Se conserva:** las siete corridas parciales de la ronda 37 (208 x4, 209 semillas 1011203-04, 210 semilla 1011201), marcadas con "parcial": true. Se usaron para decidir la amistad de un solo lado. Los lotes detenidos `20_OFAT_lote_nuevo` y `21_OFAT_lote_nuevo` también se conservan: cada corrida de ellos está completa, aunque el lote no lo esté.

**Lotes OFAT detenidos borrados (usuario: "Bórralos", 17 dic).** `20_OFAT_lote_nuevo` (unas 113 corridas, 2.4 GB, código anterior a la revisión de congruencia del 27 nov) y `21_OFAT_lote_nuevo` (1,797 de 4,890 corridas, detenido el 29 nov). Las dos usaban líneas base anteriores a la calibración de motores del 3 dic y ni la tesis ni el Analytics los leen. `OFAT_lanzador_1547.py` todavía apunta a la carpeta 21 como salida por omisión; los lotes nuevos (C2) deben usar una carpeta nueva.

### 20261217 Analytics: edad media al último hijo, intervalo por agente y distancia de calibración

Usuario: "Faltan dos métricas en el Analytics, añádelos". Solo cambia el Analytics, el simulador no se toca.
- `VD_KAPLAN2000` suma `intervalo_meses_agente=82.6` (41.3 meses por mujer x 2, porque cada agente tiene la mitad de hijos que una mujer).
- `vd_validacion_demografica` agrega `edad_ultimo_hijo_media` y `edad_ultimo_hijo_n`. Se cuentan solo progenitores con la carrera reproductiva completa: murieron con `VD_EDAD_FIN_FERTIL` años o más, o seguían vivos con esa edad al final de la corrida. Se fijó en 45. Con 55 nadie calificaba en corridas de 30 años (medido en el piloto 207: el progenitor mayor llega a 53). La definición exacta de Kaplan 2000 está por verificar.
- `edad_primer_hijo_media` ya existía como media.
- `PZ_METRICAS` suma tres cifras: intervalo (82.6), edad al primer hijo (19.7) y edad al último hijo (39.0). Cada una se escala por su referencia, igual que las demás.
- La columna `distancia` sigue con las 5 cifras históricas (`PZ_N_HISTORICAS`), para no reescribir la historia de la pizarra. La nueva `distancia_calibracion` usa las 8 y queda vacía si falta alguna, como en los pilotos anteriores al 17 dic. La hoja de la pizarra muestra las dos.
- Prueba en el piloto 207 (4 semillas): intervalo medio de 73.0 meses, edad media al primer hijo de 17.8, al último de 42.9 (n = 27) y fecundidad de 3.84.
- No se regeneró la pizarra. Las cifras nuevas aparecen al validar de nuevo cada piloto.

### 20261217 Literatura descargada; intervalo tras hijo vivo (Kaplan 2000, Tabla 1)

- `docs/literatura/`: 11 PDF de acceso abierto o publicados por los propios autores (entre ellos Kaplan et al. 2000 y Gurven y Kaplan 2007). Los PDF no van a git (.gitignore). `docs/literatura/INDICE.md` dice dónde está cada una de las 95 referencias: descargada, en Drive (carpeta Maslow/Artículos), libro o página web, o no encontrada en acceso abierto (con su DOI). Siler 1979 no descargó, porque el servidor de Berkeley no respondió.
- Kaplan et al. 2000, Tabla 1 (p. 158), leída en el PDF. Nota a: el intervalo es el que sigue a un hijo que sobrevive. Nota b: solo define la edad al último hijo de los chimpancés. Para los humanos no da definición. La media de forrajeros (19.7, 39.0 y 41.3) pondera igual a Ache, Hiwi y !Kung (nota c).
- Analytics: `intervalo_sobrevive_media_meses` y `intervalo_sobrevive_n`, con los intervalos en que el hijo anterior seguía vivo cuando nació el siguiente. Esa cifra reemplaza al intervalo simple en `PZ_METRICAS`. Piloto 207: 72.6 meses (201 intervalos), contra 73.0 del intervalo simple.

### 20261217 Edad al último hijo: corte en 55 y fuera de la distancia de calibración

Usuario: "usemos solo 55 que es la edad fertil definida en el modelo". Acepta corridas largas de unos 60 años para medirla.
- `VD_EDAD_FIN_FERTIL = 55.0`.
- Nuevo `PZ_SOLO_VALIDACION = {'edad_ultimo_hijo_media'}`. Esa cifra sigue en la pizarra, pero la distancia de calibración usa las otras 7. El motivo es que en 30 años casi nadie llega a 55: en el piloto 207 el progenitor mayor llega a 53. La edad al último hijo se mide en las corridas largas de las finalistas y se usa para validar.
- Se detuvo la revisión de claude.ai en el navegador. El usuario exportará los datos de la aplicación de escritorio.

### 20261217 Borrador de factores del OFAT con referencias

`docs/ofat_factores.md`: revisión de los escenarios E2-E38 contra las líneas base vigentes (170, 166 y 159). El borrador separa cuatro grupos:
- factores que siguen igual;
- factores que hay que redefinir, porque la base cambió (comparación por edad, crecimiento de necesidades separado en cuatro parámetros, velocidad de marcha, gestación real, amistad unilateral);
- escenarios que dejan de ser factor: E7, porque ya es la rama sin motor de muerte, y E24, porque nadie llega a los 100 años;
- candidatos nuevos, como la infertilidad posparto con niveles tomados del rango de Kaplan 2000, Tabla 1.

Lo decide el usuario. Todavía no se corre nada.

### 20261217 Bitácora del proyecto por día (de nov 2024 a mar 2026)

`docs/bitacora_proyecto.md` reúne por día lo que se trabajó en el proyecto. Las fuentes son:
- las preguntas del usuario en ChatGPT (49 conversaciones), DeepSeek (319) y Gemini (1), leídas en el navegador de la app;
- el changelog y git.

Falta Claude.ai: el usuario exportó sus datos y el enlace de descarga es suyo.

### 20261217 Conversaciones en disco, bitácora completa y cálculo de la infertilidad posparto

- `docs/conversaciones/` guarda en texto las conversaciones del proyecto, sin las de la UACM ni las personales. No va a git, porque pesa y es privado.
  - **Claude.ai:** 20 conversaciones, de la exportación del 17 dic.
  - **ChatGPT:** 43 conversaciones. Los saltos de línea se perdieron al leerlas del navegador, así que el código aparece en un solo renglón.
  - **Gemini:** 1 conversación. Los primeros turnos salieron vacíos.
  - **DeepSeek:** pendiente. El navegador pide confirmar dónde guardar el archivo.
- `docs/bitacora_proyecto.md` queda completa de nov 2024 a dic 2026, con la exportación de Claude.ai, el changelog, git y las notas de memoria. Ahí también queda el estado de la literatura que estaba en `docs/literatura/INDICE.md`.
- **Tesis (`main.tex`, motor de reproducción):** se agregan los niveles del OFAT de la infertilidad posparto y su cálculo, con Kaplan 2000, Tabla 1, y Bongaarts 1978. Ache: 37.6 − 18.5 = 19.1 meses, 581 días. Hiwi: 45.1 − 18.5 = 26.6 meses, 810 días. El primer borrador decía 594 y 822: era una conversión equivocada y se corrigió en `docs/ofat_factores.md`.

### 20261217 Bitácora y pendientes en un solo archivo; un solo Claude Docs

- **Decisión del usuario:** "Bitácora y Pendientes deben estar en un solo archivo, en Bitácora", y la menor cantidad posible de documentos: un solo Claude Docs y un solo Claude Sheets.
- **Archivos:** `docs/bitacora_proyecto.md` ahora tiene tres partes: pendientes, bitácora por día y fuentes. Se quitaron `docs/pendientes.md` y `docs/bitacora_fuentes.md`, cuyo contenido pasó completo a la bitácora, y `docs/literatura/INDICE.md`, con permiso del usuario (su contenido ya estaba en la bitácora).
- **Analytics:** `pz_hoja_pendientes` lee la sección "## Pendientes" de la bitácora, con los grupos en "###". Si esa sección no existe, lee el `docs/pendientes.md` anterior. Probado: salen las mismas claves (A1 a G3) con su estado.
- **Pendientes:** C0 nuevo, la optimización acotada (solo el simulador) va antes de calibrar.
- **Literatura:** se agregan Volk y Atkinson 2013 y el manual Sphere 2018, tomados de descargas anteriores de la sesión. Siler 1979 lo subió el usuario y quedó como Siler1979.pdf.
- **Conversaciones:** DeepSeek queda en `docs/conversaciones/deepseek/`, con 304 conversaciones y 53 MB. Sin versionar. Se dejaron fuera 5 temas de cursos que no son del proyecto.
- **Claude Docs:** queda un solo documento, "Proyecto Maslow", con cuatro pestañas. Se borraron los seis documentos sueltos de la tarde.

### 20261217 Optimización acotada del simulador (sin cambio de resultados)

**Pedido del usuario:** "adelante mientras reviso OFAT". El alcance lo definió el usuario: etiqueta de git, no quitar ramas de experimentos descartados y comentar junto a cada interruptor por qué está apagado o encendido, fijar el valor de las líneas base y juntar las cuentas repetidas. El Analytics va después de los lotes y la tesis al final.

- **Etiqueta de git:** `pre-optimizacion-acotada-20261217`.
- **Valores por omisión:** `DEFAULT_PARAMS` toma los 26 valores que usan las tres líneas base vigentes (159, 166 y 170). Por ejemplo, gestación real, ciclo menstrual, herencia al morir, amistad de un solo lado, cupo apagado, `COETANEIDAD_MODO` "promedio_vecinas", `UMBRAL_CRECE_PIB` "sustituye", `VELOCIDAD_MODO` "marcha" y `TASA_OLVIDO` 0. Cada uno lleva un comentario con el valor anterior.
- **Comentarios:** 59 interruptores tienen un renglón "20261217 (optimización acotada)":
  - 26 son los valores que cambiaron;
  - 24 están apagados en las tres líneas base, y el comentario dice por qué. Algunos son escenarios del OFAT, otros diseños descartados con el piloto que los descartó, y otros quedan sin efecto con el cupo apagado. De `PAQUETES_RENOVABLES` el changelog no registra el motivo.
  - 9 son distintos por rama, con el valor que usa cada una.
- **Cuentas repetidas:** las medianas de Energía, Seguridad, Social, Estima, familiares, amigos e hijos se escribían cinco veces: la población actual, la semilla, la semilla por franja, la semilla por franjas vecinas y la función común. Ahora todas usan `_medianas_de_grupo`. La semilla no lleva contactos con amigos (`con_contactos=False`), como antes.
- **No se tocó:** `perfil_vivos_por_edad` cuenta todos los hijos (`len(children)`) y la fórmula cuenta solo los vivos (`_n_hijos`, con HIJOS_SOLO_VIVOS). Unificarlo cambiaría ese archivo de salida, así que queda anotado para decidir.
- **Prueba de identidad (medida):** las tres ramas a 1,000 días con la semilla 7001, en procesos separados, con el código anterior y con el nuevo.
  - Con la configuración completa de cada línea base: 34 archivos iguales en la 159 y 39 en la 166 y la 170.
  - Con solo las claves propias de cada rama (lo demás sale de los nuevos valores por omisión, sin la base del lanzador): también idénticos. Las claves propias son 159 `ANCLAJE_DEMOGRAFICO`, `MUERTE_PUNTO_CERO`, `MUERTE_SOLO_ENERGIA`, `REPRODUCCION_SIN_SORTEO` y `REPRO_C`; 166 `CUIDADO_PADRES`, `MONOANCLA_K`, `PROTECCION_UMBRAL_PROPIO` y `TERMINO_MODO`; 170 `ANCLAJE_DEMOGRAFICO`, `CUIDADO_PADRES`, `MUERTE_PUNTO_CERO`, `PROTECCION_UMBRAL_PROPIO`, `REPRO_C` y `TERMINO_MODO`.
- **Pendiente:** `BASE` del lanzador OFAT (`OFAT_lanzador_1547.py`) todavía tiene `COETANEIDAD_MODO="bandas_vecinas"`. Las líneas base lo sobrescriben, pero el lanzador del OFAT nuevo debe partir de los valores por omisión.

**Literatura (17 dic):** en `docs/ofat_factores.md` va la página de cada dato en su PDF. Hallazgos:
- `docs/literatura/RobertsDunbar2015.pdf` es otro artículo (Gray, Parkinson y Dunbar, sobre la risa).
- Burstedde 2001 no respalda el 40 % de frenado.
- Jukic 2013 da 268 días de gestación y el modelo usa 273.

### 20261217 (tarde) Documentos: textos del autor en la bitácora, decisiones del OFAT y semillas

- **Textos del autor** (pedido del usuario): `docs/ideas_del_autor_para_tesis.md` se juntó con la bitácora (`docs/bitacora_proyecto.md`, Dic 2026), cada texto bajo su día con ✍. En el Claude Docs van a la derecha y en morado. Tachados los que ya están en main.tex: diseño como evolución, analogía del laboratorio, la suerte conspira para vivir y el costo de la leche. Se quitaron el archivo y su pestaña.
- **Factores del OFAT:** las marcas Sí/No del usuario pasaron a `docs/ofat_factores.md`. Se agregó la propuesta de semillas (32 por nivel; margen de 0.18 puntos con el ruido de 0.37 medido; mismas semillas en todos los niveles; confirmación con semillas nuevas) y el tamaño: 27 configuraciones × 3 ramas × 32 = 2,592 corridas.
- **Literatura:** Roberts y Dunbar 2015 correcto en `docs/literatura`. El 10.7 % en 9 meses que justificaba TASA_OLVIDO 4.1e-4 no aparece escrito en el artículo. Jukic 2013 ya estaba en disco.
- **Origen del 0.4 de `DENSITY_SPEED_REDUCTION_MAX`:** lo propuso DeepSeek el 18 dic 2025 al programar la densidad como estrés. El documento del usuario de ese día no traía el valor. No tiene fuente.

### 20261217 Hijos vivos y muertos por edad; sin frenado por hacinamiento; bitácora reordenada
- **Simulador, `registrar_perfil_vivos_por_edad_acumulativo`:** dos columnas nuevas al final, `Mediana_Hijos_Vivos` y `Mediana_Hijos_Muertos` (pedido del usuario). `Mediana_Hijos` no cambia: sigue contando todos los nacidos, que es lo que se compara con las 2.85 de la literatura. Van las dos columnas porque las medianas no se restan. Identidad verificada en 159, 166 y 170 (semilla 7001, 1,000 días): 34/39/39 archivos idénticos salvo el perfil por edad, cuyas primeras 9 columnas coinciden renglón por renglón.
- **Simulador, `DENSITY_SPEED_REDUCTION_MAX` 0.4 → 1.0 (cambio de modelo, sin prueba de identidad porque cambia resultados):** se quita el frenado por hacinamiento de las tres bases. El 0.4 no tenía fuente (DeepSeek, 18 dic 2025). Weidmann 1993 relaciona la velocidad con personas por m² y el modelo no le da m² a la celda, así que no hay número traducible (decisión del usuario: si no hay dato, se elimina). El PDF de Weidmann no se pudo consultar (ETH bloquea el acceso automatizado). La penalización sobre Seguridad y Social sigue. main.tex y referencias.bib actualizados.
- **Semillas del OFAT:** 32 por configuración, iguales en todos los niveles, sin confirmación; cada diferencia con ± su margen. Justificación en main.tex (sección de tamaño muestral).
- **Bitácora:** lo más nuevo arriba; anotación "Ramas vivas y en diseño" antes de la entrada más reciente; hashtags por entrada; `docs/ofat_factores.md` y `docs/variantes_en_prueba.md` fusionados en su fecha y quitados de git.
- **Analytics:** `_md_variantes` lee las líneas base y lo "en diseño" desde la bitácora (antes desde `docs/variantes_en_prueba.md`). Probado: lee las tres bases y D3, D4.

### 20261217 Gestación de 268 días; Bongaarts 1978 comprobado
- **Simulador, `GESTACION_DIAS` 273 → 268 (decisión del usuario; cambio de modelo, sin prueba de identidad):** con GESTACION_REAL el sorteo es la concepción, y de la concepción u ovulación al parto son 266 a 268 días, unos 8.8 meses (Jukic 2013 da 268). Los 280 días se cuentan desde la última menstruación. `lineas_base.json`: 159 y 170 pasan a 268 en "extra"; 166 la toma del valor por omisión. main.tex actualizado (4 lugares).
- **Bongaarts 1978** en `docs/literatura` (lo subió el usuario). Comprobado, pp. 115-116: intervalo con lactancia = infecundidad posparto + 18.5 meses (7.5 de espera a la concepción, 2 por pérdidas intrauterinas, 9 de gestación). Con 268 días la parte fija sería 18.3 meses y la infertilidad 700 días; se conserva 694 porque sale de la descomposición del propio Bongaarts (diferencia de 6 días).

### 20261217 UMBRAL_SUMA_REGALOS (cierra D3 y D4; en prueba)
- **Simulador:** interruptor `UMBRAL_SUMA_REGALOS` (False por omisión): umbral_nuevo = umbral × (1 + r) [si cubierta ayer y hoy] + regalos puros del día, 1 a 1. Regalos contados: `_regalar_a` (E, S), dote al nacer (E, S), transferencia de lactancia (E, S) y herencia al morir (los cuatro). Contador `_regalos_dia` por agente; `_anotar_regalo`. Registro aparte `REGISTRO_UMBRALES_EDAD` (umbrales_por_edad, regalos_fuente, saltos_umbral).
- **Comprobado en el código:** no existen donadoras de Social y Estima (eran del NetLogo) ni una cascada que dé más de lo que el menor pide.
- **Identidad:** verificada el 17 dic. Con el interruptor apagado, 159, 166 y 170 (semilla 7001, 1,000 días) dan lo mismo que el código anterior; solo cambia `parametros_simulacion` por los renglones nuevos.
- **Analytics:** `rg_regalos` y la opción `--regalos` (umbrales medianos por franja y necesidad, cruces por agente y año, saltos por dote y herencia, regalos por fuente).
- **Piloto (ronda 39, 212-217, 4 semillas, 10,950 días, terminado el 18 dic):** ninguna semilla se extinguió. Base contra regalos: supervivencia a 15 años 0.35→0.51 (159), 0.65→0.67 (166), 0.47→0.57 (170); hijos por agente 6.6→4.3, 1.6→2.4, 3.3→3.7; crecimiento anual de -0.1 a 0.4 % en todos. La herencia de Social y Estima domina: cada evento sube el umbral del heredero entre 20 y 75 veces su valor (mediana), y la franja de 18 a 30 años termina con umbrales de Estima de 245 a 464 contra 7 a 30 en la base. La dote sube el umbral de Energía del recién nacido 50 %. Salidas: `resultados_simulacion/_validacion_ronda39`.

### 20261218 HERENCIA_UMBRALES descartada y HERENCIA_SOLO_ENERGIA_SEGURIDAD (decisión del usuario)
- **Decisión:** la herencia de umbrales (`HERENCIA_UMBRALES`), gradual o no, queda descartada y apagada en todas las líneas base. La herencia al morir es solo de la Energía y la Seguridad que deja el difunto (Social y Estima se excluyen de forma explícita), solo cuando muere un progenitor, en partes iguales entre sus hijos vivos sin importar su edad.
- **Simulador:** `HERENCIA_UMBRALES` pasa a False por omisión (antes "gradual"), con comentario de descarte; el código se conserva para reproducir los pilotos anteriores. Interruptor nuevo `HERENCIA_SOLO_ENERGIA_SEGURIDAD` (False por omisión): en `_repartir_herencia`, Social y Estima no se reparten y se pierden. Sin hijos vivos sigue la regla de los parches (Energía al renovable más cercano, Seguridad al no renovable más cercano). Con `UMBRAL_SUMA_REGALOS`, la herencia suma al umbral solo en Energía y Seguridad.
- **Líneas base (`lineas_base.json`):** en todas, `HERENCIA_UMBRALES` False y `HERENCIA_SOLO_ENERGIA_SEGURIDAD` True. La 166 dependía del valor por omisión ("gradual"); ahora lo dice explícito.
- **Pendiente que no se había atendido:** el 18 dic (madrugada) el usuario pidió apagar `HERENCIA_UMBRALES` en las líneas base al cerrar D4; solo se apagó en los pilotos con la regla de los regalos. Consecuencia: en la ronda 39 los pilotos base (212, 214, 216) llevaban la herencia de umbrales y los de regalos (213, 215, 217) no, así que esa comparación mezcla dos cambios.
- **Identidad:** verificada el 18 dic. Con el interruptor nuevo apagado y `HERENCIA_UMBRALES` "gradual" explícita, 159, 166 y 170 (semilla 7001, 1,000 días) dan los mismos archivos que el código anterior (34, 39 y 39); solo cambia `parametros_simulacion` por el renglón nuevo. Con la configuración nueva corren sin error; en 1,000 días hubo muy pocas herencias (0 a 2 por rama), así que la exclusión de Social y Estima se comprobó leyendo el código, no en datos.
- **Ronda 40 (218-223), lanzada el 18 dic:** las tres ramas con la línea base nueva, con y sin `UMBRAL_SUMA_REGALOS`, 4 semillas (las mismas de la ronda 39), 10,950 días.

### 20261218 (tarde) NO_RENOVABLES_SIN_REPOSICION, vecindad "misma_celda", edad de inicio 33.5 y OFAT revisado
- **Revisión pedida por el usuario de τ fijo (`TAU_PARCHES_FIJO`), leída en el código:** un parche no renovable que llega a 0 se rellena SIEMPRE a su capacidad inicial y sube de nivel (`_extraer_no_renovable_con_costo` y `_liquidar_extraccion_cooperativa`), con τ fijo o sin él. τ fijo solo hace que `_factor_al_rellenar` devuelva 1: el costo por unidad se queda en C0 y, como T es el mayor τ adoptado, T = 1. Con τ fijo el no renovable se comporta como renovable de costo constante (objeción del usuario, confirmada).
- **Simulador, interruptor nuevo `NO_RENOVABLES_SIN_REPOSICION` (False por omisión). No es una idea nueva: hasta el 10 ago 2026 los no renovables se quedaban en 0 al agotarse (diseño original, del NetLogo); ese día, al crear las eras, se cambió al relleno sin dejar interruptor. Este interruptor recupera aquel comportamiento sobre la base actual.** el parche que llega a 0 se queda en 0, su τ no cambia y su nivel pasa a 1 una sola vez como marca de agotado (así el candado del mercado de Seguridad entre personas, promedio de nivel >= 1, abre cuando todos los parches se agotaron). Con la opción, T = 1 y el costo se queda en C0. Los parches vacíos ya quedaban fuera de la búsqueda (`recurso > 0`) y del cálculo de precios (`_parches_nr_activos`, stock >= 1). La herencia sin herederos puede devolver unidades a un parche agotado. Registro en `parametros_simulacion`.
- **Simulador, `VECINDAD_INTERCAMBIO` acepta "misma_celda"** (petición del usuario: "SIN VECINDADES, sucediendo las interacciones e intercambios en exactamente la misma celda"): `_en_vecindad` devuelve True solo con la misma celda. Afecta intercambio, pareja y "estar juntos" para la amistad, como las otras vecindades.
- **`resultados_simulacion/lanzar_ronda.py`:** acepta "edad" en la ronda o en cada piloto (antes fija en 12; sin "edad" da lo mismo que antes).
- **Edad de inicio de la base: 33.5 años** (decisión del usuario: con 12 la extinción es casi segura). La calibración de la bianclada se hace con 33.5 (`resultados_simulacion/calibracion_etapa1.json`, pilotos 224-243).
- **OFAT revisado (decisión del usuario):** salen extracción solo de lo que falta, hacinamiento que resta Seguridad y Social, extracción individual y herencia al morir; entran no renovables ×0.5 y ×2 (`RecursosNoRenovables` 500 y 2,000), misma celda (en lugar de vecindades de 4 y 24) y sin reposición (aparte de τ fijo); edad de inicio 3, 12 y 55; necesidades sin crecimiento como un solo nivel. Plan en la bitácora (C3).
- **Tesis:** párrafo nuevo "Tecnología, encarecimiento y agotamiento van ligados por diseño" después de "Extracción de renovables y nivel tecnológico".
- **Identidad (verificada el 18 dic):** con las dos opciones nuevas en su valor por omisión, 159, 166 y 170 (semilla 7001, 1,000 días, edad 33.5) dan los mismos archivos que el código anterior (34, 39 y 39); solo cambia `parametros_simulacion` por los renglones nuevos. **Medido con la opción encendida (170, semilla 7001):** sin reposición, a 3,000 días se extrajeron las 1,000 unidades de no renovables, todos los parches quedaron en nivel 1, la tecnología se quedó en 1 y la población terminó en 112 (la base a 1,000 días ya había extraído 12,286 unidades). Misma celda corre sin errores (121 personas a 1,000 días, contra 127 de la base).
- **Ronda 40 terminada (18 dic, 24 de 24 corridas con 220 filas cada una, 4 semillas, edad 12, 30 años).** Medido, base contra regla de los regalos: supervivencia a 15 años 0.31→0.43 (159), 0.59→0.66 (166), 0.42→0.56 (170); crecimiento anual 0.5→0.4 %, −0.3→0.3 %, 0.3→1.0 %; población final 177→170, 93→110, 113→138; distancia a Siler (menor es mejor) 1.48→1.94, 1.77→2.11, 1.88→2.20; ninguna semilla se extinguió. Sin herencia de Social y Estima desaparece la explosión de umbrales de la ronda 39: Estima de 18 a 30 años 6 a 12 con o sin regla (antes 245 a 464 con la regla). Con la regla, el umbral de Energía de 18 a 30 sube en la 159 (69→193; 46→112 en la 170): la lactancia es el regalo más grande. Validación en `resultados_simulacion/_validacion_ronda40/`; pizarra y Claude Sheets actualizados. Calibración etapa 1 (224-243) lanzada al terminar.

### 20261219 Calibración etapa 1 detenida; UMBRAL_SUMA_REGALOS entra a las líneas base (decisión del usuario)

- **Calibración etapa 1 detenida** (usuario: "Detén la calibración"), para revisar primero el diseño de la escasez entre eras y el mercado de Seguridad (bitácora, 19 dic: tabla lado a lado y narrativa). Terminadas 87 de 160 corridas: pilotos 224 a 233 completos y 7 de 8 en el 234. Quedan 7 corridas a medias en el 234 y el 235, sin `resultado.json`; del 236 al 243 no se empezó nada. No se borró nada. Esas corridas no sirven para elegir REPRO_C, porque son sin la regla de los regalos.
- **UMBRAL_SUMA_REGALOS entra a las tres líneas vigentes** (159, 166 y 170), con REGISTRO_UMBRALES_EDAD (solo registro). Usuario, en el Claude Docs: "la regla entra a las líneas base. Consideralo decisión y actualiza la bitácora"; confirmado en el chat: "sí, es mi decisión". Comprobado: el `extra` de cada línea en `programas/utilidades_ofat/lineas_base.json` queda idéntico al de los pilotos 219, 221 y 223 de la ronda 40, así que esas corridas ya son la nueva base (con edad 12). Sin cambio de código; el valor por omisión del simulador sigue en False para que los pilotos viejos se reproduzcan igual.
- Hay que regenerar `resultados_simulacion/calibracion_etapa1.json` con la base nueva antes de relanzar la calibración. Ojo (medido en la ronda 40): con la regla sube la muerte de 30 a 45 años (0.02→0.11 en la 170) y empeora la distancia a Siler; la calibración debe vigilarlo.

### 20261219 (noche) Diseño de la escasez entre eras: decisiones del usuario, sin código todavía

- En comentarios del Claude Docs (tabla del 19 dic) el usuario decidió que el nuevo diseño de los no renovables "debe estar en todas las líneas base vigentes": el parche agotado se queda vacío hasta que los agentes juntan un pago único de apertura; ese pago lo reactiva, sube su era (τ empieza en 0, era 0 gratis, costo exponencial) y entrega a quienes pagaron la Seguridad pagada al costo nuevo. Cambio de era local por parche y global (parte entera del promedio) solo para registro. T multiplica la energía de los renovables (n·T, ya existe).
- Mercado de Seguridad: abre cuando se agotan todos los no renovables y cierra cuando alguno sube de nivel. Transmutación solo durante esa escasez, con costo por unidad = la apertura más baja vigente ÷ la Seguridad de ese parche. Venta de existencias restándolas (KillSwitch apagado: solo sobre el umbral; encendido: también debajo, como hoy). Vendedor compara con el parche de energía más cercano descontado el viaje. Precio de oferta local. Regalos a menores activos en todas las bases y fuera del OFAT (23 niveles). No se programa la extracción para revender.
- Por decidir (respuestas de Claude en los hilos, ver bitácora): monto de la apertura (Claude recomienda contenido del parche × costo nuevo), alcancía para juntarla (la extracción cooperativa actual no junta energía entre agentes, leído en el código), base del costo (10, con e como nivel del OFAT), ritmo de T (regla γ de hoy), cobro de T−1 de Seguridad, punto medio en el precio, PIB con la Seguridad transmutada, quitar "vendedor por distancia" (ELECCION_COSTO_TOTAL=False), relleno instantáneo como nivel del OFAT.
- La calibración se relanza cuando el diseño esté programado (interruptor, identidad con él apagado) y probado en pilotos.
- **Más tarde, el mismo 19 dic (comentarios del usuario):** costo por unidad 10^τ con τ = número de era (base e como nivel del OFAT); T = τ + 1 (la era define la tecnología), T de un agente = máx(τ + 1 del último parche extraído, T previa); se conserva el cobro de T − 1 de Seguridad por extracción. Apertura: el agente que encuentra todo agotado sigue extrayendo energía hasta poder pagar solo la apertura = contenido del parche × 10^τ nuevo, y recibe el parche entero; se rechazan la alcancía y la cooperación coordinada (la extracción cooperativa queda como está). Se conserva la formación del precio del código actual (se rechaza el costo local por visión). Por aclarar: el usuario aceptó costo 0 en la era 0, pero su ejemplo usa 10^0 = 1. Ojo de método: la meta de ahorro (hoy, el costo de una unidad) debe subir a la apertura entera, y con 10^τ una sola persona puede no alcanzarla nunca.
- **19 dic (noche, segunda vuelta), decisiones del usuario, sin código todavía:** (1) reabrir un parche agotado cuesta UNA unidad al costo de la era nueva (10^τ), no el contenido entero; la meta de ahorro actual (`_meta_energia_ahorro`, costo de una unidad) ya sirve; queda por decidir si el parche reabierto es para todos (recomendado) o solo para quien lo abrió. (2) Transmutar cuesta lo mismo por unidad (10^τ de la era más barata por reabrir); el agente elige por cercanía; los pilotos deben comprobar que las eras avanzan. (3) Era 0 = 10^0 = 1, como hoy. (4) El PIB suma la Seguridad transmutada y no la reventa. (5) Revisión de los paquetes de Kurzweil (leído en el código, sin correr): existen bajo `PAQUETES_RENOVABLES` (False en las tres líneas base; diseño del 10 ago, apagado el 10 oct). El ramal `nivel_paquete > 0` de `_ejecutar_busqueda` quedó como estaba el 10 oct: no multiplica por T, no respeta `_piso_renovable` y no anota `_trab_dia`, `_flujo`, `_X_ren_tick` ni `_diag`. Duplicaría el premio de T = τ + 1; recomendación: fuera de las líneas base, a lo sumo nivel del OFAT tras ponerlo al día con prueba de identidad. Bitácora reordenada: PENDIENTES breve, ENTRADAS cronológicas (lo más reciente primero), ANEXOS al final.
- **20 dic, decisión del usuario, sin código todavía:** la base del costo por era pasa a e en las líneas base (costo por unidad e^τ, era 0 = 1) y 10^τ queda como nivel del OFAT (antes al revés). Justificación para la tesis, por verificar en el artículo: Cook (1971), energía total por persona ×2.6 por etapa (la comida solo ×1.4). Criterio: la demanda adicional de energía entra por el precio de los no renovables, sin subir los umbrales metabólicos. Ojo: METABOLISMO_CRECE_PIB está encendido en 159, 166 y 170 (el metabolismo crece ×(1 + r) por cruce de umbral, r = tasa diaria del PIB per cápita); por decidir si se mantiene.
- **20 dic, literatura:** se agregaron Cook (1971), Kemp (1971) y Rappaport (1971), Scientific American 225(3), a `docs/literatura` (PDF fuera de git) y a `referencias.bib`. Verificado: la tabla de consumo por etapa de Cook (figura, p. 136) coincide con la usada para justificar la base e; pasos ×2.5, 2.4, 2.2, 3.0, 3.0, media geométrica 2.58. Rappaport: retorno del huerto 16.5 y 15.9 kcal por kcal de trabajo (20.1 y 18.4 con la distancia habitual a las casas); posible referencia para el rendimiento de los renovables, por decidir.
- **20 dic, escasez entre eras programada (interruptor `ESCASEZ_ERAS`, encendido por omisión; los pilotos viejos se reproducen con `ESCASEZ_ERAS=False`).** Usuario: "Programar el diseño y pilotear que las eras avancen: Adelante"; "Debe estar encendido por omisión". Con el interruptor: era entera por parche (empieza en 0); al agotarse, relleno instantáneo con τ + 1 y costo `BASE_ERA`**τ por unidad (`BASE_ERA` = e; 10 como nivel del OFAT); T = τ + 1 del último parche del que extrajo (nunca baja); `_mejor_T`: la persona elige la T entera, de 1 a la que puede pagar con Seguridad, con mayor beneficio neto (energía útil hasta lo que le falta menos (T − 1)·0.08·κ); cobro T − 1 por extracción; mercado de Seguridad que abre con cada cambio de era global y cierra según `MERCADO_CIERRE_MODO` ("primera": primera extracción al precio nuevo de un parche rellenado; "todos_al_abrir" con `MERCADO_CIERRE_FRACCION`: cuando se reactiva esa fracción de los parches que esperaban al abrir; si llega otra era global con el mercado abierto, la cuenta se renueva); el vendedor vende primero de sus existencias (se le restan) y transmuta el resto; quien busca Energía puede vender su sobrante de Seguridad a la otra persona si la necesita; PIB con el valor agregado de la parte transmutada; diario `transacciones_seguridad_S*.csv` y registro `seguridad_diaria_S*.csv`; paquetes de Kurzweil al día (piso, T, cobro T − 1 y registros). `lineas_base.json`: `ESCASEZ_ERAS` True en 159, 166 y 170. Respaldos en el scratchpad de la sesión (sim_antes_escasez_eras.py, sim_antes_eras_parte2.py).
- Identidad (1,000 días, semilla 1011201, edad 33.5, 159, 166 y 170 con `ESCASEZ_ERAS=False` contra el código anterior): archivos idénticos salvo los renglones nuevos de parametros_simulacion. Leído: la evaluación de destinos de energía ya usaba n·T con la T del agente. Vecindad del piloto (parametros_simulacion): intercambio Moore (8 + la propia), hacinamiento mismo_parche, visión 30.
- Pilotos cortos (1,000 días, una semilla): las eras avanzan (cambios globales cada 70-90 días hasta la era 3, la 4 unos 500 días después). Muertes, código anterior → "primera" → "todos_al_abrir" 0.5: 166: 6 → 43 → 34; 170: 4 → 23 → 34; 159 sin cambio. "todos_al_abrir" con fracción 1 dejó el mercado abierto 830 días seguidos; con 0.5, de 171 a 222 días en 3-4 aperturas. Ninguna venta del sobrante por energía. Ronda 41 (244-249) lanzada: tres líneas × dos reglas de cierre, 4 semillas, 10,950 días, edad 33.5.
- Bitácora: renglones de la tabla del 19 dic pasados a la narrativa y a "Renglones cerrados"; tabla borrada; 12 hilos de comentarios resueltos con autorización en el chat.
- **20 dic (noche), cierre del mercado.** Usuario: rechaza `MERCADO_CIERRE_FRACCION = 0.5` ("el 50 % es arbitrario"); las corridas 245, 247 y 249 quedan solo como comparación. Nuevo registro `REGISTRO_MERCADO_ERAS` (False por omisión, solo anota): `mercado_eras_diario_S*.csv` y `mercado_eras_pendientes_S*.csv` (era, costo, stock, distancia mínima y media a los vivos, llegadas y fallos por parche). Diagnóstico (1,000 días, una semilla, regla "todos_al_abrir"): en las eras 1 y 2 la era global siguiente renueva la lista antes de vaciarse; en la era 3 (460-640 días) quedan 5-8 parches de era 4 (costo e^4) sin reactivar, con 85-90 % de llegadas fallidas. Nuevo modo `MERCADO_CIERRE_MODO = "hasta_era_global"`: solo cuentan los parches pendientes cuya era no pasa de la era global; sin parámetros. Medido: periodos abiertos de 164-202 y 391-579 días, crecientes con las eras. Causa de las muertes (medido): Seguridad media de los vivos 20 → 0.1 al día 730; Seguridad al morir 18-20 → 0.1-0.9; tecnología se lleva 40-60 % de la Seguridad extraída (antes ~5 %). Deducido: al elegir T la Seguridad se valora con 0.08·κ, no con su costo de reposición; por decidir. Identidad con `ESCASEZ_ERAS=False`: idéntica salvo parametros. Ronda 42 (250-255) lanzada: "hasta_era_global" y, aparte, `RENOVABLE_POR_UNIDAD` con "primera". Respaldo: sim_antes_registro_mercado.py.
- **20 dic (noche), valoración de la Seguridad y destino que se puede pagar.** Usuario: "Al elegir su T, que la persona valore la Seguridad con lo que le cuesta reponerla desde donde está (costo_extraccion_desde), no con el peso fijo 0.08·κ". Nuevo interruptor `TECNOLOGIA_VALOR_REPOSICION` (False por omisión): `_costo_seg_tecnologia(k)` usa `costo_extraccion_desde(pos, ceil(k), paso)`; se aplica en `_mejor_T` y en la evaluación del parche renovable. Diagnóstico de llegadas fallidas por motivo (`nr_llegadas_fallidas_por_motivo` en resultado.json, con REGISTRO_MERCADO_ERAS): casi todas son "no alcanza a pagar", 9,300-10,200 en el destino y 5,000-11,000 de paso (estas últimas no cuestan nada). Causa leída en el código: `_destino_sigue_valido` soltaba un destino no renovable solo si el parche se vaciaba; con ESCASEZ_ERAS se rellena al instante y el destino no se soltaba nunca. Corrección con interruptor `DESTINO_NR_PAGABLE` (False por omisión): el destino se suelta si la persona ya no puede pagar una unidad. Medido (1,000 días, una semilla, con hasta_era_global): las llegadas fallidas al destino bajan de 9,300-10,200 a 39-50; la parte de la Seguridad que se va en tecnología baja de 72-77 % a 35-40 %; muertes 166: 34 → 18 (valor) → 17 (más destino); 170: 27 → 26 → 19. La Seguridad media de los vivos sigue cerca de 0 (0.05-0.23). Identidad de ambos interruptores apagados contra el código anterior: idéntica salvo parametros. Glosario sección 8 nueva (eras, T, reglas de cierre). Ronda 43 (256-258, valor de reposición) y ronda 44 (259-261, más destino pagable) lanzadas. Respaldos: sim_antes_valor_reposicion.py, sim_antes_destino_pagable.py.

### 20261223 (noche) Documentos puestos al día y lista de pendientes revisada
Usuario: "Actualiza la bitácora y el resto de los documentos. Revisa nuestro historial y el resto de documentos y fuentes para identificar que otros cambios [...] faltan". Sin cambios de código.
- **Tesis:** la cuadrícula es plana desde el 26 nov (decía toroidal, cierto solo para el lote de 2,087); Kemp (1971) y Rappaport (1971) entran a la justificación del cobro de la tecnología (pedido el 20 dic, no se había hecho); cambios de las líneas base del 15 al 23 dic en la sección de ramas; dinámica de opiniones como trabajo futuro (pedido el 17 dic).
- **OFAT_tabla_escenarios.md:** aviso de que la tabla y el lanzador siguen el diseño de noviembre.
- **Glosario:** paso al azar. **Bitácora:** líneas base vigentes y PENDIENTES reescritos.

### 20261223 (tarde, segunda vuelta) Líneas base con meta de Energía extendida y rendimiento T; sin pasos al azar con destino
Usuario: "en las líneas base debe conservarse la meta extendida únicamente. Se descarta La previsión de Seguridad para la tecnología"; "No debiera dar pasos aleatorios si tiene un destino"; "Aprobada tu propuesta de usar T en vez de k! para las líneas base y k! únicamente en el OFAT".
- **Líneas base 159, 166 y 170:** `META_ENERGIA_MODO = completa_tras_primera` y `EXTRACCION_TECNOLOGIA_MODO = Extraccion_Multiplicacion_T` (antes Extraccion_Paquetes_Kurzweil). El valor por omisión del código no cambia.
- **`PREVISION_SEGURIDAD_TECNOLOGIA`:** descartada. El interruptor sigue en el código, apagado.
- **Corrección sin interruptor en `step()`:** `_move_randomly()` solo si la persona no busca nada o no tiene destino. Antes también daba el paso quien no avanzó por su velocidad y quien llegó y no obtuvo nada.
- **Medido (1,000 días, semilla 1011201, líneas base nuevas; antes -> después de la corrección; 159, 166, 170):** pasos al azar tras no avanzar: 0 en 3,310 casos. Muertes 3 -> 2, 27 -> 28, 32 -> 35. Vivos 163 -> 164, 76 -> 73, 88 -> 75. Llegadas sin poder pagar 63 -> 34, 12 -> 13, 11 -> 15.
- **Medido, líneas base nuevas, tolerancia a todas las edades -> desde los 12:** muertes 2 -> 1, 28 -> 35, 35 -> 43. Nacimientos 66 -> 65, 1 -> 8, 10 -> 19. Social promedio final 1.3 -> 151.4, 0.4 -> 144.4, 1.7 -> 213.6 unidades. Vivos con Seguridad mayor que cero, días 901 a 1,000: 1.4 -> 2.0, 5.2 -> 4.4, 9.5 -> 7.0 %.
- **OFAT:** k! y Fibonacci anotados en `docs/OFAT_tabla_escenarios.md` como decididos y sin agregar al lanzador.
- **Ronda 51:** no se ha corrido; falta la aprobación del usuario.

### 20261223 (tarde) Meta de Energía nueva y previsión para la tecnología (interruptores); el ahorro del parto deja de protegerse
Usuario: "Esto debe suceder primero con estas condiciones [...] Si no cubre su necesidad aplica 'hasta alcanzar esa meta'"; "Dejémoslo desde la era 0, de modo que solo tengamos un mecanismo"; "Aceptado sin protección"; "Programa ambos y compara"; "[tiene destino, pero no se mueve] eso no debiera suceder".
- **Líneas base 159, 166 y 170:** `PROTEGER_AHORRO_PARTO` True -> False.
- **`META_ENERGIA_MODO`** ("anterior" por omisión, "completa_tras_primera", "completa_sin_esperar"). Con los modos nuevos: viaje = casillas × (paso + metabolismo del día / velocidad por edad); el viaje se descuenta también al elegir parche o vendedor; la Seguridad se decide antes que el ahorro del parto; la meta completa solo decide cuánto extrae y cuándo vuelve a salir. Los regalos siguen con `_meta_energia_total` (regla anterior).
- **`PREVISION_SEGURIDAD_TECNOLOGIA`** (False por omisión): `_previene_tecnologia()`.
- **Registros nuevos en resultado.json:** `caminar_por_edad_y_hacinamiento` (intentos, no avanzó, esperado por velocidad, paso al azar después), `prevision_tecnologia`, `encuentros_por_extraer_juntos`.
- **Identidad:** interruptores apagados contra el código anterior, 1,000 días, 159, 166 y 170: idéntico salvo los dos renglones nuevos de parametros_simulacion.
- **Medido (1,000 días, semilla 1011201, 1,000 unidades de Seguridad en los parches; orden 159, 166, 170; anterior -> completa_tras_primera, con k!):** llegadas sin poder pagar 219 -> 58, 99 -> 29, 108 -> 26; por gasto del trayecto 146 -> 9, 55 -> 4, 65 -> 7. Muertes 9 -> 0, 20 -> 3, 28 -> 10. Mediana de Energía de los adultos al día 730: 25, 48 y 42 -> 1,430, 200 y 397 millones de unidades. Era global al día 1,000: 3, 4 y 4 -> 20, 16 y 17. NO es una mejora: es crecimiento sin freno, porque k! supera a e^k desde k = 6.
- **Lo mismo con rendimiento T (`Extraccion_Multiplicacion_T`):** llegadas sin pagar 207 -> 63, 96 -> 12, 103 -> 11; por trayecto 151 -> 7, 54 -> 2, 69 -> 1. Muertes 10 -> 3, 23 -> 27, 28 -> 32. Energía mediana 24, 44 y 31 -> 45, 50 y 56 unidades. Era global final 3, 4 y 3 -> 3, 4 y 4. Sin crecimiento sin freno.
- **completa_sin_esperar (k!):** también se dispara en 159 y 166 (era global 12); en 170 no llegó a la era 6 y hubo 39 muertes.
- **Previsión sola (k!):** 340, 475 y 476 días-persona activa, 23, 35 y 39 extracciones de Seguridad; tecnología 6.8 -> 7.2, 10.7 -> 11.1 y 10.9 -> 11.4 % de las extracciones de Energía. Efecto pequeño. Junto con la meta no se puede separar del crecimiento sin freno.
- **Personas con destino que no se mueven:** la única causa es el sorteo de velocidad por edad. 45-64 años: 2,903 de 73,049 intentos (esperados 2,880). 65 o más: 222 de 2,396 (esperados 234). Menores de 45: 0 de 120,083. El hacinamiento no reduce la velocidad (`DENSITY_SPEED_REDUCTION_MAX = 1`). Defecto hallado, SIN corregir: 94 % de esas veces la persona da después un paso al azar y lo paga.
- **Social por extraer juntos:** confirmado en `_encuentros_extraccion` y medido: 1,960, 1,842 y 2,261 encuentros en 1,000 días.
- **Tesis:** Seguridad transmutada como servicio, parto sin protección, velocidad por edad (Bohannon y Andrews 2011) y las dos reglas en prueba. No se corrió la ronda 51.

### 20261223 (mediodía) Tolerancia desde los 12 años (interruptor), causas de los días sin extraer y Gini según la abundancia
Usuario: "Conservar la tolerancia, pero solo desde los 12 años [...] Adelante"; "Mide también por qué hay días de búsqueda sin extracción"; "la abundancia de recursos en el medio hace que el gini varie, debe ser algo que reporte el analitycs y que vaya a la tesis".
- **`TOLERANCIA_EDAD_MINIMA` (0 por omisión):** edad en años desde la que aplica `TOLERANCIA_NECESIDADES`. Con 12, los menores de 12 años buscan cada necesidad en cuanto baja de su umbral. Una sola función, `_tolerancia()`, la usan `_busca_necesidad` y la regla del umbral congelado. NO está en las líneas base: falta la ronda 51.
- **Registro (solo lectura) `dias_busqueda_sin_extraer`** en resultado.json: días de búsqueda de Energía sin extracción por año, grupo, motivo y causa.
- **Medido (1,000 días, semilla 1011201, PROTEGER_AHORRO_PARTO False; tolerancia a todas las edades -> desde los 12; 159, 166, 170):** regalos de Energía buscados por menores 1,246 -> 15,652, 414 -> 7,907 y 380 -> 10,569. Social promedio final 0.7 -> 98.5, 0.7 -> 150.1 y 1.0 -> 161.9 unidades. Vivos 156 -> 152, 82 -> 80 y 78 -> 101. Muertes 9 -> 13, 20 -> 26 y 28 -> 21. Extracciones con tecnología 6.8 -> 5.8, 10.7 -> 9.0 y 10.9 -> 8.0 %. Una semilla: los vivos no permiten concluir.
- **Medido, días de búsqueda de Energía de adultos sin extraer:** 64 a 71 %. De ellos, 84 a 85 % en camino, 13 a 14 % llegan y el parche no tiene unidad sobre el piso, 2 a 3 % con destino sin moverse.
- **Medido, llegadas a un parche sin poder pagar 1 unidad de Seguridad (10 años, 4 semillas):** gasto en el trayecto, 76 a 96 % en la ronda 49 y 60 a 90 % en la ronda 50, salvo 170 con 1,000 unidades de Seguridad (36 %; el precio, 64 %).
- **Analytics:** `--gini-abundancia NOMBRE=CARPETA`: los tres Gini del último año según la Seguridad inicial de los parches. El de Seguridad se promedia solo en los días en que alguien tiene.
- **Tesis:** precio por era e^τ con Cook (1971) y sus límites; precio por costo más recargo contra equilibrio de oferta y demanda; k! como supuesto; Gini de Seguridad y de Energía, con tabla preliminar de la ronda 49; edad mínima de la tolerancia. Corregido: la extracción de renovables por unidad es línea base desde el 21 dic.
- **Pendiente:** meta única de Energía y previsión de Seguridad para la tecnología. Dudas expuestas al usuario; sin programar.

### 20261223 (ronda 50, resultados) Pilotos 301-306, 24 corridas de 10 años: PROTEGER_AHORRO_PARTO apagado
Completa, sin errores. Igual a la ronda 49 salvo ese interruptor. Medias de 4 semillas, en orden 159, 166 y 170.
- **Población final con 1,000 unidades de Seguridad en los parches:** 235, 19 y 22 (ronda 49, con protección: 242, 8 y 21). **Con 10,000:** 240, 83 y 112 (ronda 49: 221, 30 y 58).
- **Extracciones de Energía hechas con tecnología:** 1.9, 4.5 y 4.4 % con 1,000 unidades. 4.3, 14.5 y 11.8 % con 10,000. Con la protección eran casi 0.
- **Corrección:** la protección del parto NO explica el desplome de 166 y 170 con 1,000 unidades de Seguridad.
- **Pista medida:** la mediana de lo Social en mayores de 12 años en el año 10 es 0.4 (166) y 2.8 (170) unidades. En la ronda 48 era 420 y 558. El término Social de la fórmula de muerte pasó de +0.20 y +0.17 a -0.54 y -0.30.
- **Origen medido con las pruebas de la tolerancia del 22 dic (1,000 días, una semilla, sin -> con tolerancia):** peticiones de Energía de menores que terminan en regalo 7,881 -> 440 (166) y 9,604 -> 500 (170), con casi la misma Energía regalada. Encuentros 19,412 -> 8,416 y 21,296 -> 9,078. Social ganado 8,888 -> 2,166 y 10,913 -> 2,410 unidades.
- **Deducido, falta probarlo a 10 años:** la tolerancia hace que los menores pidan Energía menos veces, hay menos encuentros, casi no se gana Social y eso sube la probabilidad de muerte y baja los nacimientos.

### 20261223 (ronda 49, resultados) Pilotos 292-300, 36 corridas de 10 años, código 7ee46cd
Completa: 3,650 días en las 36 corridas, sin errores. Todos los cambios del 22 y 23 dic, sin tope por necesidad y con el ahorro del parto protegido. Medias de 4 semillas, en orden 159, 166 y 170.
- **Población final (100 al inicio):** con 1,000 unidades de Seguridad en los parches 242, 8 y 21. Con 10,000: 221, 30 y 58. Con 1,540,000: 231, 115 y 186. Ronda 48 (1,000 unidades, código anterior): 269, 71 y 122.
- **Vivos con Seguridad mayor que cero en el año 10:** con 1,000 unidades 0.1, 0.7 y 0.5 %. Con 10,000: 4.4, 9.5 y 6.4 %. Con 1,540,000: 16.2, 89.1 y 59.0 %.
- **Cambios de era global en 10 años (media):** con 1,000 unidades 3.75, 2 y 2. Con 10,000: 1.5, 1 y 1. Con 1,540,000: ninguno.
- **Tecnología:** 0.01 % o menos de las extracciones de Energía en todos los pilotos.
- **Crecimiento anual (Analytics, referencia 1 %):** 166 con 1,540,000 unidades 1.9 %. 170 con 1,540,000 unidades 6.9 %. Con 1,000 y 10,000 unidades, 166 y 170 decrecen.
- **Aviso:** la comparación con la ronda 48 mezcla varios cambios. La causa más probable del desplome es PROTEGER_AHORRO_PARTO (pruebas de 1,000 días, una semilla).
- **Aviso sobre la hoja de pilotos:** `--pizarra` ya solo recupera 15 pilotos, porque las carpetas de los demás se limpiaron. No reimportar el xlsx al Claude Sheet: borraría la historia. Los pilotos nuevos se agregan como renglones.

### 20261223 (noche) Extracción de Seguridad sin tope, ahorro del parto protegido y destino reelegido
- **Interruptores nuevos** (apagados = conducta anterior): `TOPE_NECESIDAD_SEGURIDAD` (línea base False), `PROTEGER_AHORRO_PARTO` (línea base True) y `REELEGIR_DESTINO_SEGURIDAD` (línea base True), en 159, 166 y 170.
- **Qué hacen:** sin tope, la persona puede extraer de un parche más unidades de Seguridad que las que le faltan para su umbral, en cualquier era. La limitan su presupuesto de Energía, lo que queda en el parche y 10 unidades de Seguridad por extracción. Con el parto protegido solo gasta en Seguridad la Energía que pasa de su meta para el parto. Con el destino reelegido escoge parche o vendedor de nuevo cada vez que vuelve a buscar Seguridad después de otra necesidad.
- **Identidad (1,000 días, semilla 1011201):** apagados, los resultados son los mismos en las tres ramas. Solo cambian la lista de parámetros y los nombres de dos columnas de `llegadas_sin_pagar`.
- **Medido, cada cambio por separado (1,000 días, una semilla, muertes en 159, 166 y 170):** antes 3, 19 y 24. Solo sin tope 4, 24 y 24. Sin tope y con parto protegido 5, 53 y 50. Los tres cambios 12, 48 y 51. Los tres cambios pero con tope 13, 48 y 54.
- **Medido, extracciones de Energía hechas con tecnología:** antes 1.9, 5.6 y 5.4 %. Solo sin tope 6.9, 10.8 y 10.2 %. Con el parto protegido 0 % en las tres ramas.
- **Lectura:** quitar el tope casi duplica el uso de tecnología y no cambia de forma clara las muertes. Proteger el ahorro del parto sube las muertes en 166 y 170, porque queda menos Energía para comprar Seguridad. Es una sola semilla.
- **No se programó** el ahorro para la reserva de Seguridad de la tecnología (reglas 1 a 3 de la previsión). Sin tope, la reserva ya no interviene al extraer. Sigue interviniendo en la venta: el vendedor la conserva antes de vender sus existencias.
- **Ronda 49 lanzada:** pilotos 292-300, no renovables ×1, ×10 y ×1,540 en 159, 166 y 170, 4 semillas, 10 años.

### 20261223 Registro de llegadas sin poder pagar, Energía por día de búsqueda, reserva y NO_RENOVABLES_FACTOR
- **Parámetro nuevo** `NO_RENOVABLES_FACTOR` (1.0): multiplica solo el total de no renovables. `RecursosNoRenovables` fija también el total de renovables. Factor del OFAT (decisión de Edgar).
- **Registro nuevo, solo lectura, con `REGISTRO_LLEGADAS_FALLIDAS`:** `llegadas_sin_pagar_S*.csv` (precio esperado y encontrado, Energía y umbral al elegir y al llegar, causa), `dias_busqueda_energia` y `reserva_seguridad_por_T` en resultado.json.
- **Identidad (1,000 días, semilla 1011201):** todos los CSV de las tres líneas idénticos a los del código 65f76ba, salvo la lista de parámetros y el archivo nuevo.
- **Medido, causas de llegar sin poder pagar (159, 166, 170):** el precio subió 85, 81 y 87 % (con o sin gasto además). Solo gasto en el trayecto 15, 19 y 13 %. El destino se había elegido 31, 17 y 25 días antes (mediana).
- **Medido, reserva para la tecnología:** no se redondea a cero, `_reserva_seg_tecnologia` ya redondea hacia arriba. Con T = 4 solo 1.5, 5.5 y 4.6 % de las extracciones de Seguridad alcanzaban a pagar más de lo que la persona necesitaba, y todas esas sacaron reserva.
- **Medido, Energía extraída por día de búsqueda de un adulto que ahorra para Seguridad:** 0.82, 0.92 y 0.91. En los días con extracción, de 2.5 a 2.9 sin tecnología y de 12.5 a 19.0 con T de 3 o 4.
- **Medido, NO_RENOVABLES_FACTOR 1 contra 50 (1,000 días, una semilla):** 3 cambios de era contra ninguno. Vivos con Seguridad en los últimos 100 días 3.8, 5.4 y 6.0 contra 97.1, 100 y 100 %. Con 50 la era 0 dura toda la prueba y ahí no aplica el tope por necesidad, así que la gente acumula.
- **Documentación:** la Energía es comida, grasa corporal y riqueza juntas (tesis y glosario). Trabajo futuro: tasas de consumo en vez del umbral de Energía.

### 20261222 (noche) Tolerancia por necesidad (TOLERANCIA_NECESIDADES)
- **Interruptor nuevo** `TOLERANCIA_NECESIDADES` = (0.85, 0.70, 0.50, 0.40) para Energía, Seguridad, Social y Estima; None la apaga. La persona busca una necesidad hasta cubrir su umbral y no vuelve a buscarla hasta que baja de esa fracción. Método `_busca_necesidad(i)` con memoria en `_buscando`. Línea base en 159, 166 y 170; None en 157 y 161.
- **Fuente:** Maslow (1943, pp. 388-389), leído en el PDF. Las cifras son suyas y él las llama arbitrarias. La regla de esperar a bajar de la fracción es de este trabajo.
- **"Cubierta" = no la busca**, también para el umbral congelado: el umbral se rehabilita al volver a buscar la necesidad, no al bajar un poco del umbral.
- Campo nuevo `dias_por_necesidad_activa` en resultado.json.
- **Identidad (1,000 días, semilla 1011201):** apagada, todos los CSV de las tres líneas son idénticos a los del código 65324c5, salvo la lista de parámetros.
- **Medido, apagada contra encendida (1,000 días, una semilla):** días buscando Energía 70 -> 46 % (159), 63 -> 53 % (166), 64 -> 47 % (170). Días con todo cubierto 5 -> 11, 9 -> 19 y 9 -> 19 %. Vivos 156 -> 162, 78 -> 83 y 95 -> 86. Vivos con Seguridad en los últimos 100 días 4.7 -> 3.8, 7.0 -> 5.4 y 5.1 -> 6.0 %. Una semilla no permite leer diferencias de población.
- **Medido:** el umbral de Seguridad no cambió ni una vez por la regla en las seis pruebas. Llegadas a parche de Seguridad sin poder pagar: 24 a 43 %.

### 20261222 (tarde, 2) k = era, costo sin 4/5, umbral congelado y piso del metabolismo
- **k = era** (Edgar: «k es la era actual del agente»): `_rinde` = (t-1)!, es decir 1, 1, 2, 6, 24... En la era 1 no conviene pagar la tecnología (1! = 1). Sustituye al supuesto k = t de la entrada siguiente.
- **Costo** (Edgar: «quita el 4/5»): `_seg_tecnologia` = k × metabolismo × factor de edad, en Seguridad. Aplica a los dos modos de extracción.
- **Umbral congelado, corrección sin interruptor** (Edgar: «Mientras esté buscando seguridad (o necesidades superiores) no debe moverse el umbral de energía»): en las cuatro necesidades cambia una vez al quedar cubierta ayer y hoy; se rehabilita cuando cae bajo su umbral por el gasto, no por el propio aumento (`_umbral_habilitado`, `_umbral_por_aumento`). Antes cambiaba todos los días en que seguía cubierta. Campo nuevo `umbral_cambios_por_regla`.
- **Metabolismo:** cambia solo cuando esa regla cambia el umbral de Energía; los regalos no lo mueven. Interruptor METABOLISMO_PISO (True): nunca baja de `disminucion` (0.18).
- Respaldo: sim_antes_umbral_congelado.py.
**Prueba de código (1,000 días, semilla 1011201; multiplicación por T antes → multiplicación por T con las correcciones → Kurzweil con las correcciones):** vivos 166 → 158 → 156 (159), 78 → 78 → 78 (166), 100 → 103 → 95 (170). Muertes por falta de energía en la 159: 0 → 8 → 9. Era máxima 4 en todas: con k = era no se dispara en 1,000 días. El umbral de Energía cambia en 3-5 % de los días-persona después del día 730. Vivos con Seguridad en los últimos 100 días: 4-7 %. Extracciones sin Seguridad para toda su tecnología: 54-66 %. Sin probar a 10 años: k! rebasa al precio e^k desde la era 6 (720 contra 403).

### 20261222 (tarde) Extracción con paquetes de Kurzweil (EXTRACCION_TECNOLOGIA_MODO)
Edgar: «cada unidad extraída se multiplica por el factor k!, donde k es la era tecnológica que tiene el agente y que puede pagar [...] No agota más rápido el parche [...] Debe ser la línea base en las ramas vigentes». Un solo parámetro con dos valores sustitutos: "Extraccion_Paquetes_Kurzweil" (por omisión y en 159, 166 y 170: cada unidad de renovable da t!) y "Extraccion_Multiplicacion_T" (da t, lo de antes; 157 y 161). Función `_rinde(t)` en extracción, déficit a cubrir, elección de T, evaluación de destino, anticipación de celda y cooperativa. Se paga igual: (t-1) × metabolismo × factor de edad × 0.8 de Seguridad. PAQUETES_RENOVABLES (los viejos) no se puede combinar. Nuevo campo `extracciones_por_tecnologia_usada`. **Supuesto por confirmar: k = t (tecnología 1, 2, 3...), no k = era (0, 1, 2...).** Respaldos: sim_antes_kurzweil.py, main_antes_kurzweil.tex, lineas_base_antes_kurzweil.json.
**Identidad:** con Extraccion_Multiplicacion_T, resultados iguales a los de antes en las tres ramas (solo cambia la lista de parámetros).
**Prueba de código (1,000 días, semilla 1011201; T → Kurzweil):** se dispara. Era máxima 4 → 38 (159), 30 (166), 21 (170). Energía extraída total ~6e4 → 1e28, 2e27 y 4e17. Precio medio de la Seguridad ~22-55 → 1e15, 1e12 y 7e7. Vivos 166 → 87, 78 → 56, 100 → 86. Muertes por falta de energía en la 159: 0 → 78, todas después del día 800. Vivos con Seguridad en los últimos 100 días: 5-6 % → 7-8 %. DEDUCIDO: t! crece más rápido que el precio e^τ, la Seguridad se vuelve pagable para quien tiene tecnología, los parches (relleno constante) se agotan en días y las eras se encadenan; desde el día 730 el PIB disparado entra a los umbrales y al metabolismo. No lanzar pilotos con esta base hasta decidir el freno.

### 20261222 (ronda 48, resultados) Pilotos 286-291, 24 corridas de 10 años, código c88274c
Completa: 3,650 días por corrida, sin días duplicados. Lanzador corregido (`correr_una_base.py`; la carpeta del piloto 40 ya no existe). Población final media: 159 sin motor 269 (e) y 272 (Fibonacci); 166 monoanclada 71 y 61; 170 bianclada 122 y 123.
- **Seguridad:** se agota en el año 2 en las tres ramas (vivos con Seguridad positiva en el año 10: 0.9, 0 y 2.4 % con base e). Salidas: consumo diario 83-88 %, hacinamiento 6-7 %, tecnología 1-3 %. Precio medio en parches (base e): ~3 en el año 1, 50-71 desde el año 5; Energía obtenida por persona: 0.2-0.8 al día. Igual en la ronda 47.
- **Desplome de la economía en 166 y 170 (base e):** metabolismo mediano 0.18 → ~0.01 (ronda 47: 0.18 constante), Energía obtenida por persona ~0.7 → ~0.03 al día. DEDUCIDO: lo causa la regla nueva del metabolismo (× factor del PIB cada día que cambia el umbral de Energía), que cierra un círculo PIB-metabolismo-extracción. No se ha aislado con una prueba.
- Leído con scripts del scratchpad (r48*.py), falta el paso por el Analytics.

### 20261222 (mediodía) Costo de la tecnología en Seguridad (corrige la versión en Energía de la mañana) y reserva reactivada
Edgar: «Yo me equivoqué. [...] El costo de uso de la tecnología debe ser una cantidad de seguridad igual al consumo metabólico diario de energía del agente, multiplicado por la era tecnológica del agente, multiplicado por la proporción de la pirámide (4/5?) [...] La reserva debe por tanto reactivarse». Con ESCASEZ_ERAS: `_seg_tecnologia(t)` = (t − 1) × metabolismo × factor de edad × 0.8 unidades de Seguridad por extracción (adulto con m = 0.18 y t = 5: 0.576; antes 4 unidades enteras). `_T_usable` = la T entera más alta cuyo costo alcanza a pagar con su Seguridad; `_mejor_T` y la evaluación de destinos valoran ese costo como antes (reposición o × 0.8); extracción y paquetes descuentan esa Seguridad; `_reserva_seg_tecnologia` = ceil(_seg_tecnologia(T)) (reactivada); el contador de tecnología no pagada compara la Seguridad con el costo de toda su T. Se quita el flujo `energia_tec`; nuevo campo `seguridad_tecnologia_total`. Respaldo: sim_antes_tec_seguridad.py.

### 20261222 (mañana, 2) Correcciones de la revisión línea por línea (todas sin interruptor)
Edgar: «Salvo el punto 6, que debes atender primero, corrige lo demás». Respaldos en el scratchpad: sim_antes_22dic_revision.py (antes de todo) y sim_antes_tec_energia.py (antes del costo de la tecnología); main_antes_22dic.tex.
- **Paso por edad (punto 2):** sin cambio. `_paso()` ya multiplica por `factor_edad_consumo` (un bebé gasta 0.15 del paso de un adulto). Edgar: «se puede asumir que lo están cargando».
- **Comisión quitada (punto 3):** no hay justificación en los textos del proyecto (solo la petición del 5 oct y «es un gasto, no una comisión»). Se quita `disminucion` como gasto fijo en: extracción no renovable (alcanzable y costo), gasto de recepción (`_pagar_gasto_recepcion` ya no cobra), presupuesto y techo del comprador, costo de oportunidad (`incluir_fee` ya no suma), meta de ahorro, conveniencia con costo total y `costo_extraccion_desde` (término por parche). `disminucion` queda solo como metabolismo.
- **Herencia completa (punto 4):** Energía y Seguridad completas (no solo lo que pasa del umbral) a partes iguales entre los hijos vivos; sin hijos vivos, a los parches; Social y Estima se pierden (HERENCIA_SOLO_ENERGIA_SEGURIDAD en las bases).
- **Punto 5:** sin cambio (Social y Estima al parir: valor emocional atado a la memoria).
- **Hacinamiento sin familia inmediata (punto 7):** función `_familia_inmediata`: padres, pareja (quien tiene un hijo con la persona), hijos menores de 12 y hermanos menores de 12 no cuentan en «mismo_parche», ni al anticipar la celda de destino.
- **Metabolismo (punto 8):** ya no crece por cruce de umbral. El día que cambia el umbral de Energía (regla de crecimiento o regalo) se multiplica una vez por `_g_metabolismo()` (PIB, puede bajar). Los otros tres satisfactores cambian en proporción porque usan 0.8, 0.6 y 0.4 del mismo metabolismo.
- **Herencia y umbral (punto 9):** con UMBRAL_SUMA_REGALOS la Energía heredada no sube el umbral; la Seguridad heredada lo sube en la fracción (edad del fallecido − edad del heredero) / edad del fallecido, mínimo 0.
- **[Sustituido al mediodía: ahora se paga con Seguridad, ver la entrada siguiente arriba] Costo de la tecnología (punto 6, Edgar: «Debe sustituirse por el consumo metabólico diario de energía del agente, multiplicado por la era tecnológica»):** con ESCASEZ_ERAS, usar la tecnología t cuesta (t − 1) × metabolismo × factor de edad, en Energía (`_costo_energia_tecnologia`). Ya no se paga con Seguridad: `_T_usable` = T entera; `_mejor_T` y la evaluación de destinos (nivel 0 y paquetes) restan el costo en Energía; `_reserva_seg_tecnologia` = 0 (la reserva ya no hace falta); nuevo flujo `energia_tec` y campo `energia_tecnologia_total`. El contador `sin_seguridad_para_toda_T` ahora cuenta las extracciones en que eligió una T menor que la suya.
- **Contador del paso:** `_flujo['energia_mov']` suma solo lo que de verdad gastó (antes el paso completo aunque tuviera menos).
**Prueba de código (1,000 días, semilla 1011201; antes = código de la mañana; todo junto = todos los cambios):** población final 159: 166 → 165; 166: 79 → 89; 170: 94 → 106. Muertes 0 → 1, 25 → 15, 27 → 16. Era máxima 3-4 → 5; T media de los vivos 3.9-4.0 → 4.9-5.7. Energía pagada por tecnología: 2,900 a 6,000 en 1,000 días. Extracciones con una T menor que la propia: 61-73 % (ahora por elección: la T más alta no le da Energía útil extra, porque solo saca lo que le falta). Seguridad media de los vivos al final: 0.00 a 0.05 en las tres, igual que antes: la falta de Seguridad no venía de la tecnología. Sin errores silenciados. Una sola semilla: las diferencias no se atribuyen.

### 20261222 (mañana) Corrección: la reserva T−1 también en la extracción real
Edgar («Sí»): `_extraer_no_renovable_con_costo` suma `_reserva_seg_tecnologia()` al tope por necesidad desde el nivel 1, igual que `_unidades_security_parche`. Corrección sin interruptor. Respaldo: scratchpad/sim_antes_reserva_extraccion.py.
Medido (prueba de código a 1,000 días, semilla 1011201, antes contra después): tecnología no pagada 159: 77 % → 77 %; 166: 68 % → 69 %; 170: 71 % → 69 %. Población final 165 → 166, 76 → 79, 86 → 94. La corrección casi no mueve la cifra: la Seguridad extraída en 1,000 días (3,000 a 4,000 unidades) es mucho menor que lo que cobra la tecnología (unas 18,000 a 25,000 extracciones de Energía con T > 1). El cuello de botella es que casi nadie sale a buscar Seguridad para la tecnología (la reserva no es necesidad), no el tope.

### 20261222 (madrugada) Revisión línea por línea: hallazgos y limpieza de comentarios de κ
Edgar pidió revisar todo el código línea por línea. Lista completa y ordenada por gravedad en la bitácora (entrada del 22 dic). Único cambio al simulador: nueve comentarios que decían «0.08·κ», «0.06·κ» o «0.04·κ» ahora dicen 0.8, 0.6 y 0.4 (líneas 1138, 1818, 7956, 8049, 8610, 8625, 9166, 9329, 14750) y la nota del costo vectorial explica el 0.64 (0.8 de Seguridad gastada por su peso 0.8). Sin cambio de comportamiento: solo comentarios (pyflakes sin errores nuevos). Respaldo en el scratchpad (sim_antes_comentarios_kappa.py).
Hallazgo principal sin programar (espera la decisión de Edgar): la reserva T−1 de Seguridad para la tecnología no entra al tope de `_extraer_no_renovable_con_costo`.

### 20261221 (noche, 5) Revisión nocturna: errores silenciados y una corrección

- **Corrección (error introducido al quitar κ):** en `_evaluar_trayecto_completo` el costo vectorial de caminar seguía usando la `k` local que se borró. Solo se ejecuta con `COSTO_MOVIMIENTO_VECTORIAL=True` (apagado en las tres líneas base y en el OFAT), por eso la prueba de identidad no lo vio; con el interruptor encendido habría tronado (NameError). Ahora usa 0.8, 0.6 y 0.4 directos. Lo detectó `pyflakes`.
- **Errores atrapados (medido):** copia del simulador que cuenta cada `except` al saltar; 1,000 días, semilla 1011201, ramas 159, 166 y 170 (misma población que la corrida normal: 165, 76 y 86). Ningún `except` de la dinámica saltó; el único fue el `ImportError` esperado de Mesa 3 al arrancar. Hoy no hay errores escondidos que cambien los resultados.
- **Hallazgos sin efecto en las líneas base (leídos en el código):** (1) nombres con subíndice Unicode en cadenas (`'factores_Rₘ'`, `'Rₘ_calculado'`): Python guarda el atributo como `factores_Rm`, así que esos `getattr/hasattr` nunca lo encuentran; solo afecta la ruta vieja por cuantiles (apagada con FIX_AE) y el reporte de factores. (2) En `_check_mortality_hazard_acumulado`, con MuerteProb encendido y ProbabilidadReproduccion apagado, `probabilidad_semanal` no existe (tronaría); ninguna rama usa esa combinación. (3) `UMBRAL_MUERTES_KAPLAN_MEIER` no se asigna al modelo; solo lo usaría la velocidad en modo vejez sin cohortes, que no ocurre. (4) Clave repetida `_resource_positions_precalculadas` en un diccionario (mismo valor, inofensiva).

### 20261221 (noche, 4) Días sin comer en el Analytics, consumo de Seguridad como interpretación, limpieza

- **Analytics:** nueva `vd_dias_sin_comer` (la llama `--validacion-demografica`; escribe `validacion_dias_sin_comer.csv`). Gasto de Energía por persona al día = (metabolismo + caminar) / días-persona, y días sin comer = 20 / gasto. Edgar: el 0.18 se confirma con un resultado del Analytics, sin pilotos especiales. Ronda 47 a 1,000 días: 80 días (159, sin motor de muerte, muchos niños), 64 (166, monoanclada) y 68 (170, bianclada); referencia unos 60.
- **main.tex:** el consumo de Seguridad, Social y Estima es interpretación propia de la pirámide porque la literatura no da con qué calcularlo (Edgar). Confirmado: 0.18 de Energía y 0.144 de Seguridad por día en un adulto.
- **lineas_base.json:** base e en las tres ramas; Fibonacci queda como E16 del OFAT (Edgar).
- **Limpieza** (Edgar: "conserva solo los resúmenes"; el OFAT definitivo "ya son inválidos"): pilotos 22 a 41 y calibraciones 235 a 243 con solo resultado.json y espec.json por corrida; OFAT definitivo con solo _analisis, _posproceso y LEEME. resultados_simulacion: de 8.9 GB a 1.4 GB.

### 20261221 (noche, 3) κ fuera del código, limpieza de resultados, Gini material fuera de la validación

- **κ quitado.** Edgar: "Quita κ y escribe directo las proporciones 0.8, 0.6 y 0.4". Se borró `ESCALA_CONSUMO_PIRAMIDE` (DEFAULT_PARAMS, init y registro de parámetros). Las 32 apariciones de 0.08·κ, 0.06·κ y 0.04·κ quedan como 0.8, 0.6 y 0.4 (metabolismo, movimiento, hacinamiento, pesos de la ruta, valor de Social y Estima, costo de la tecnología, PIB, umbral de amistad, desgaste de Estima). Respaldo: `sim_antes_21dic_e.py`. Prueba de identidad contra el código anterior (1,000 días, semilla 1011201, tres ramas): misma población (165, 76, 86) y mismos archivos salvo 2 o 3 registros con diferencias del orden de 1e-15 en el último decimal (redondeo de la computadora); ninguna decisión de los agentes cambió.
- **Origen de κ (historial).** 6 oct: Edgar fija la proporción 5:4:3:2; el código tenía 0.004/0.003/0.002 (una décima parte) y se agregó κ = 10 en vez de cambiar los coeficientes. Los parches y las dotes no se escalaron. 21 dic (Edgar): "Leer el área de cada nivel de la pirámide como ritmo de consumo es una decisión de diseño mía" y "No escales".
- **main.tex:** sin κ; las ecuaciones del metabolismo usan 0.8, 0.6 y 0.4·δ_m y el texto presenta el 5:4:3:2 como decisión de diseño.
- **Limpieza de `resultados_simulacion`** (Edgar: borrar las carpetas crudas de las rondas 1 a 45, los pilotos 07 a 20, las calibraciones 224 a 234 y los zip): 220 carpetas borradas; de 135 GB a 8 GB. Se conservan el OFAT definitivo (06), las carpetas de resumen (`_validacion_*`, `_pizarra`, `_calibracion_*`, `_comparacion_*`), los pilotos 22 a 41, las calibraciones 235 a 243 y la ronda 47.
- **Gini material fuera de la validación** (Edgar: "omitámos ese dato como mecanismo de validación").
- **Analytics:** `--validacion-demografica` ya no falla cuando una semilla no tiene archivo de muertes.

### 20261221 (noche, 2) Reserva de Seguridad para la tecnología y contador de tecnología no pagada

- **Reserva (corrección, sin interruptor).** Edgar: "cuando el agente esté extrayendo seguridad, debe extraer siempre el adicional necesario para pagar con seguridad el uso de tecnología cuando extraiga energía". Acordado: solo la próxima extracción de Energía. `_reserva_seg_tecnologia()` = T - 1 entero. `_unidades_security_parche`: desde el nivel 1, si ya va a extraer, el tope sube en esa reserva. `_security_vendible` descuenta la reserva (no la vende). Los regalos a menores no cambian. Respaldo: `sim_antes_21dic_d.py`.
- **Contador (solo registro).** `_contar_tec_no_pagada()` en cada extracción de renovable con T > 1; sale en resultado.json como `tecnologia_no_pagada` (con REGISTRO_LLEGADAS_FALLIDAS).
- **Medido (1,000 días, semilla 1011201, sin y con reserva):** extracciones con T > 1 sin Seguridad para toda su T: 159 78 % -> 77 %, 166 70 % -> 68 %, 170 68 % -> 71 %. La reserva casi no cambia nada, porque la mayoría no tiene Seguridad (solo 3 a 16 % de los vivos tiene más de 0) y extrae Seguridad pocas veces.
- **Ronda 47** (`ronda47.json`, pilotos 274-279): ronda 46 con las bases nuevas, a 1,000 días primero (usuario: "Antes de lanzar la de 10 años, lanza de 1000 días").

### 20261221 (noche) Destino válido como corrección permanente, información local en las bases, Isla Royale fuera, Hadza como sociedad de referencia

- **Destino válido (corrección, sin interruptor).** Edgar: "es corrección, va a todas las líneas base". Se quitó `DESTINO_VALIDO_COMO_EXTRACCION` de DEFAULT_PARAMS, del init y del registro de parámetros. `_destino_sigue_valido` aplica siempre las mismas condiciones que la extracción (parche de Energía) o el intercambio (persona, Energía y Seguridad). Respaldo: `sim_antes_21dic_c.py` en el scratchpad.
- **Información local en las bases.** Edgar: "La información local es la linea base, la información global va para el OFAT". `lineas_base.json`: 159, 166 y 170 con `INFORMACION_MERCADO="local"`. El valor por omisión del código sigue en "plena".
- **Ronda 46 detenida** (corría con las bases anteriores). Se relanza con las bases nuevas.
- **Isla Royale fuera de la tesis** (párrafo de validación, trabajo futuro, dos referencias y cuatro archivos de `docs/literatura`). El texto quitado está en la bitácora.
- **Sociedad de referencia: Hadza** (decisión de Edgar). Glosario: sociedad de referencia; ancla contra validación.

### 20261221 (tarde) Ahorro para Seguridad, extracción por unidad en las bases, lista única, llegada fallida redefinida, información local, tres Gini, E16 de Fibonacci

Decisiones del usuario (chat del 21 dic, tarde). Respaldo del código previo: `sim_antes_21dic_b.py` en el scratchpad de la sesión.

**Correcciones (sin interruptor):**
- **Ahorro para Seguridad.** El usuario pidió un mecanismo de ahorro. Ya existía desde el 5 oct (ahorro dirigido, `_meta_energia_ahorro`). Claude había dicho por error que el único ahorro era el del parto. Huecos corregidos: (1) la meta no incluía el camino; ahora es el costo de extraer una unidad desde donde está la persona (`costo_extraccion_desde`, costo por unidad + casillas × paso + comisión) o el precio medio del mercado más el gasto de recepción; (2) función nueva `_meta_energia_total` = la mayor entre la meta del parto y la del ahorro para Seguridad. La usan cuánto extraer (con extracción por unidad antes sacaba 1 unidad por viaje al ahorrar para Seguridad), cuánto puede regalar, lo que le falta al elegir T y lo que espera recibir de otra persona.
- **Extracción por unidad en las tres líneas base** (`RENOVABLE_POR_UNIDAD=True` en `lineas_base.json`, 159, 166 y 170). Términos del usuario: extracción por bloque y extracción por unidad.
- **Lista única de pendientes del mercado.** Con el mercado abierto, un nuevo cambio de era global agrega sus parches a la lista en vez de rehacerla. Deducido y comprobado: el conjunto es el mismo, cambia solo el conteo acumulado (`N_al_abrir`).
- **Llegada fallida** (definición del usuario): el intercambio no ocurrió o fue cero; un intercambio negativo no es fallido. Social y Estima se juzgan por el intercambio (`_ult_encuentro`, anotado en `_encuentro_social`), no por el cambio del satisfactor tras el piso. Motivos nuevos: `no_hubo_intercambio`, `no_lo_considera_amigo`. Solo se registran las fallidas, más el total de llegadas como denominador.

**Diseño con interruptor:** `INFORMACION_MERCADO` ("plena" por omisión, "local"). Local: desde lejos la persona solo sabe si su destino sigue vivo; revisa si sirve cuando entra en su vecindad de intercambio. No se usa la vecindad de búsqueda porque `vision` = 30 cubre el mapa de 30 × 30. No existía un parámetro de información plena o local (el más cercano es `vision`).

**Registros (solo lectura):** pasos caminados por satisfactor (`pasos_por_satisfactor`: útiles, de llegada fallida y de abandono). Tres Gini diarios en `seguridad_diaria` (Energía + Seguridad, Energía, Seguridad; función `_gini_lista`). Analytics: `--seguridad-diaria` reporta los tres.

**Comprobado (identidad, 1,000 días, semilla 1011201, las tres ramas, extracción por bloque):** con la definición nueva de llegada fallida, la lista única y los Gini, todo idéntico al código anterior salvo `seguridad_diaria` (columnas nuevas). Con `INFORMACION_MERCADO="plena"`, idéntico salvo `parametros_simulacion`. La corrección del ahorro sí cambia la corrida (es su efecto).

**Medido (1,000 días, una semilla, extracción por unidad, información plena contra local):**

| Rama | Llegadas fallidas a parche de Seguridad (plena → local) | A parche de Energía | Pasos desperdiciados en Energía | En Seguridad | Vivos |
|---|---|---|---|---|---|
| 159 sin motor de muerte | 11 % → 29 % | 0 % → 23 % | 37,864 → 29,151 | 6,056 → 6,703 | 163 → 160 |
| 166 monoanclada | 11 % → 30 % | 0 % → 13 % | 21,209 → 8,472 | 4,965 → 5,054 | 73 → 67 |
| 170 bianclada | 11 % → 32 % | 0 % → 19 % | 23,761 → 14,962 | 5,045 → 7,101 | 97 → 91 |

Con información local se abandonan muchos menos destinos, pero se llega más veces a un destino que ya no sirve. Social: 0 % de llegadas fallidas con la definición nueva. Estima: del 39 al 55 %, porque la otra persona no la considera amiga. Una semilla: los vivos son ruido.

**Tesis:** párrafo «Justificación del mercado de Seguridad» (Wittfogel 1957, Olson 1993, Tilly 1985 como analogía, no como mecanismo). Las tres referencias verificadas y agregadas a `referencias.bib`. Descargados en `docs/literatura`: `Tilly1985.pdf` (Warwick) y `Olson1993_traduccion_Apuntes1994.pdf` (traducción autorizada, Dialnet). Wittfogel es un libro y no se descargó.

**Corridas:** la ronda 45 con E16 = base 1 se detuvo (usuario: la base 1 no sirve ni para comparar, porque T − 1 sigue creciendo sin que crezca la capacidad de extraer). Sus carpetas incompletas se movieron a `resultados_simulacion/_detenidas_E16_base1`. Los pilotos 262 a 264 sí terminaron, pero quedan superados por la base nueva. Ronda 46 lanzada (268 a 273): base nueva de las tres ramas contra E16 = BASE_ERA de Fibonacci (φ ≈ 1.618), 4 semillas, 30 años.

### 20261221 Correcciones de la revisión del código, validez de los destinos, llegadas fallidas y causa del mercado que no cierra

Decisiones del usuario (chat del 21 dic) y lo que Claude programó. Respaldo del código previo: `sim_antes_21dic.py` en el scratchpad de la sesión.

- **Correcciones sin interruptor** (usuario: "No debe ser un interruptor porque es una corrección y no pretendo apagarlo"):
  - `DESTINO_NR_PAGABLE` se retira como interruptor: el destino no renovable se suelta siempre que la persona ya no pueda pagar una unidad ahí (`_unidades_security_parche`).
  - Venta de Seguridad solo con el mercado abierto (usuario: "La venta solo debe darse en el mercado abierto"): en `interact`, un destino-vendedor elegido con el mercado abierto ya no compra después del cierre. Medido en la ronda 43: pasaba de 0 a 2 veces por corrida.
  - Donación de Seguridad al menor independiente del mercado (usuario: la venta y "el embutido/donación de seguridad de los padres a los hijos [...] deben manejarse de manera independiente"). Leído: con `EXIGENCIA_CASCADA_MENORES` encendida (las líneas base) ya era independiente. La revisión del 20 dic se equivocó al decir que no. Ahora también lo es con la exigencia apagada (`_agente_puede_ayudar_menor`, `_generar_destinos_candidatos`).
  - Punto 8 de la revisión: `_cum_extraccion_pos` ordena los parches con el mismo paso con que `costo_extraccion_desde` cobra (el metabolismo), no con `disminucion`. Sin paso queda igual que antes.
  - Contador `seg_creada` (`mercado_security_creada_total`): solo lo transmutado, ya no lo vendido de existencias.
  - Error silenciado en la formación de amistades: ahora se cuenta (`errores_silenciados` en resultado.json) y la primera vez se imprime con su traza.
  - Notas actualizadas, sin borrar las anteriores, en `_extraer_no_renovable_con_costo` y `_unidades_security_parche` (el costo ya no es 10^nivel y el nivel 0 no es gratis) y en la descripción de `disminucion` (es una comisión fija, no una tasa por tick).
  - `MERCADO_CIERRE_MODO` por omisión pasa a "hasta_era_global". "primera" y "todos_al_abrir" quedan obsoletas (usuario).
- **Interruptor nuevo `DESTINO_VALIDO_COMO_EXTRACCION`** (apagado por omisión): un destino guardado vale solo si al llegar hoy la persona obtendría algo, con las mismas funciones que la extracción o el intercambio. Para no duplicar la lógica se separaron, sin cambiarlas, `_cantidad_regalo_security`, `_cantidad_regalo_energy` y `_energia_a_recibir_de` (antes dentro de `_recibir_regalo_*` e `interact`), y `_motivo_no_extrae_renovable` (las condiciones de `_extraer_renovable`, que ahora las toma de ahí). `_motivo_no_recibe_de` reúne las de una persona.
- **Registro `REGISTRO_LLEGADAS_FALLIDAS`** (solo registro): llegadas al destino por satisfactor, tipo (parche o persona) y resultado o motivo, en `llegadas_por_satisfactor` de resultado.json.
- **seguridad_diaria gana cuatro columnas** (solo lectura): Vivos, Vivos_seg_positiva (> 1e-6), Mediana_seg_positiva y Media_seg_vivos. Analytics: `--seguridad-diaria NOMBRE=CARPETA ...` (tasa de muerte por mil personas-año, Seguridad media, % de vivos con Seguridad > 0 y su mediana, parte a tecnología, Gini). Verificado en el código: el Gini material se calcula sobre Energía + Seguridad, no sobre la Seguridad sola.
- **Identidad (1,000 días, semilla 1011201, edad 33.5, las tres líneas con la configuración de la ronda 43):** código nuevo con el interruptor apagado y el punto 8 revertido en la prueba contra el código anterior con `DESTINO_NR_PAGABLE`. Los archivos salen idénticos salvo el contador corregido y los renglones de parámetros. El registro de llegadas tampoco cambia nada. Con el punto 8, la sin motor (159) y la monoanclada (166) no cambian. En la monoanclada solo cambia el beneficio esperado anotado en trayectos. La bianclada (170) diverge: 102 contra 101 vivos y 19 contra 18 muertes.
- **Medido, llegadas fallidas (1,000 días, una semilla):** Energía a parche 0 fallas. Seguridad a parche, 6 a 7 % (no alcanza a pagar o ya no necesita). Seguridad con otra persona, de 5 a 8 %. Energía con otra persona, de 6 a 8 %, casi todas de menores cuyo donador ya no tenía sobrante. Social, de 22 a 34 % sin ganancia, y Estima, de 50 a 63 %, por diseño: el signo sale de la memoria (reciprocidad) y la Estima solo la da quien te considera amigo. Con el interruptor encendido bajan sobre todo las de "techo" (de 17 a 4, de 45 a 7 y de 27 a 9). Las demás casi no cambian, porque nacen de destinos recién elegidos o de cambios entre la elección y la llegada.
- **Medido, por qué el mercado no cierra con "hasta_era_global" (rondas 42 a 44, 36 corridas de 30 años):** en 28 corridas quedó abierto tras su última apertura. En todas, los parches pendientes son de la misma era local que la era global (4, 5 o 6). Cuestan 55, 148 o 403 de Energía por unidad, y ese es también el costo del parche más barato del mapa. Tienen 0 extracciones desde la apertura y de cientos a 125,000 intentos fallidos. La persona más cercana está a 1 o 2 casillas. Causa: nadie puede pagarlos, no un error del código. Por indicación del usuario no se programa la lista acumulada hasta que él decida.
- **Ronda 45 lanzada (262 a 267):** base nueva de las tres ramas contra E16 (`BASE_ERA = 1`), 4 semillas, 30 años, con los dos registros.
- `lineas_base.json`: 159, 166 y 170 ganan `MERCADO_CIERRE_MODO = hasta_era_global` y `TECNOLOGIA_VALOR_REPOSICION` (usuario: la ronda 43 "es línea base para las tres ramas").
- Tesis: párrafo "Efecto postapocalipsis" después de la lista del mercado de Seguridad.


## 23 dic 2026 (noche, segunda vuelta): mercado y muertes por rama en el Analytics, tesis al día

- **Analytics, dos análisis nuevos** (el simulador no cambió, ya registraba los datos): `--mercado-aperturas` (episodios, por semilla, por piloto y línea de tiempo) y `--muertes-por-rama` (muertes por 1,000 personas-año desde el día 365, por causa y franja, cruda y estandarizada por edad). Pueden pedirse juntos.
- **Probados con la ronda 50** (pilotos 301 a 303, 10 años, 4 semillas, 1,000 unidades de Seguridad en los parches; reglas anteriores: k! y meta de Energía anterior). Orden sin motor de muerte (159) / monoanclada (166) / bianclada (170):
  - mercado: 3.25/3.5/3.5 aperturas, 2.25/2.5/2.5 cierres, abierto 93/81/83 % de los días, abierto al final en las 12 corridas. En los episodios que empiezan en la era global 4 o 5 no hubo ninguna venta.
  - muertes por 1,000 personas-año: cruda 17.9/188.9/184.1, estandarizada por edad 25.1/157.2/162.6. En 159 todas por falta de Energía; en 166 y 170 casi todas por sorteo (falta de Energía 1.7 y 0.6).
- **Ronda 51 lanzada** (pilotos 307 a 312, aprobada por el usuario), con REGISTRO_MERCADO_ERAS y REGISTRO_LLEGADAS_FALLIDAS encendidos.
- **Medido, k! y la falta de Seguridad** (pruebas de 1,000 días ya hechas, semilla 1011201, k! con meta extendida, antes de corregir los pasos al azar): 91.5/99.0/96.7 % de los vivos con Seguridad mayor que cero en los últimos 100 días, contra 1.4/5.2/9.5 % con T. Era global final 20/16/17 contra 3/4/4.
- **Tesis** (sin tocar resultados): cuadro de parámetros al 23 dic, medidas económicas, tabla día-código-ecuación-referencia, cuadro de lo probado y descartado, los dos análisis nuevos, OFAT de las tres ramas como diseño previsto, limitaciones y trabajo futuro al día, ovejas y gorilas como estrategia abandonada, frenado por hacinamiento retirado de las líneas base, y la rama sin motor sin pareja (el texto decía que la exigía).


## 23 dic 2026 (noche, tercera vuelta): resultados de la ronda 51

- **Pilotos 307 a 312**, 24 corridas de 10 años completas, sin extinciones. Líneas base del 23 dic; solo cambia `TOLERANCIA_EDAD_MINIMA` (0 -> 12). Medias de 4 semillas, orden sin motor de muerte (159) / monoanclada (166) / bianclada (170):
  - Población final (inicio 100): 250/14/26 -> 246/72/132. Crecimiento por año: 4.6/-22.0/-15.1 % -> 4.5/-3.5/2.9 %. Nacimientos (suma de 4 semillas): 732/7/69 -> 739/147/364.
  - Muertes por 1,000 personas-año, estandarizadas por edad: 22.3/181.4/156.5 -> 27.8/75.9/64.4. De menores de 12: 0/131.3/105.8 -> 0/3.1/2.5.
  - Mediana de lo Social en personas de 12 o más, año 10: 7.8/0/0 -> 1,748/1,244/2,394 unidades.
  - Vivos con Seguridad > 0, último año: 0.0/7.9/8.2 -> 0.1/2.8/1.5 %.
  - Mercado abierto: 96/76/61 -> 89/65/78 % de los días; abierto al final en 19 de 24 corridas. Cero ventas en los episodios que empiezan en era global 4 o 5.
  - Supervivencia a 15 años: 0.85/0.12/0.15 -> 0.75/0.73/0.80 (referencia 0.55-0.60). Fecundidad de la bianclada: 2.2 -> 10.3 (referencia 2.85); su distancia empeora, 1.404 -> 1.638.
- **Conclusión:** la tolerancia en menores de 12 explica el desplome de 166 y 170 (en ambas ramas las 4 semillas quedan separadas). Recomendado pasarla a las líneas base; falta la decisión del usuario. Pendiente: recalibrar REPRO_C y revisar la acumulación de lo Social. El simulador no cambió.


## 23 dic 2026 (noche, cuarta vuelta): tolerancia desde los 12 en las líneas base, piloto con k! y Social sin cascada ni parto

- **Líneas base 159, 166 y 170:** `TOLERANCIA_EDAD_MINIMA` = 12 (usuario: "aceptado"). La falta de Seguridad se reporta condicionada al supuesto del rendimiento de la tecnología (usuario: "Recomendación aceptada").
- **Ronda 52, k! (pilotos 313-315, igual a 310-312 salvo `Extraccion_Paquetes_Kurzweil`):** ninguna de las 12 corridas llegó a 3,650 días. `OverflowError` entre los días 1,298 y 1,506 (`_rinde`: factorial de una era mayor que 170, o Energía mayor que 1.8e308). No quedó `resultado.json`. Comparado en el día 1,000, T -> k! (159/166/170): vivos con Seguridad > 0 en los días 901-1,000, 1.8/5.9/5.5 -> 72.1/94.7/93.4 %; era global 3/4/4 -> 18.5/15.8/17.3; vivos 162/77/90 -> 168/115/138.
- **Decisión del usuario:** k! se queda en el OFAT "hasta donde corra". Pendiente: que la corrida guarde sus resultados y el día en que se detuvo; hoy termina con error y pierde lo no escrito en disco.
- **Interruptor nuevo `SOCIAL_SIN_CASCADA_NI_PARTO`** (False por omisión; usuario: "Los contactos de y con menores a causa de la cascada y del parto no cuentan para social"). Encendido: sin Social en el bono del donador (E_busca, S_busca, E_interact con receptor menor de 12), en el encuentro que sigue al pedido del menor y en el parto (los dos progenitores). Estima, memoria y contactos, igual. Identidad con el interruptor apagado: 1,000 días en 159, 166 y 170, semilla 1011201, idéntico.
- **Ronda 53 (pilotos 316-318, 1,000 días, 4 semillas), contra 310-312 en el día 1,000 (159/166/170):** Social por persona 158.9/147.7/164.4 -> 0.2/0.2/1.0 unidades; vivos 162/77/90 -> 165/71/83; nacimientos por corrida 68/8/22 -> 68/2/16; muertes por corrida 6.5/30.8/32.8 -> 3.5/31.0/32.3; término Social de la fórmula de muerte 0/-0.03/0.07 -> 0/-0.62/-0.55. No está en las líneas base.
- **Analytics:** sin cambios. La comparación de lo Social se hizo aparte (usuario: no la quiere en el Analytics).

- **Medición con el simulador instrumentado (una semilla, 1011201, 1,000 días; solo lectura, sin cambios en el código), con `SOCIAL_SIN_CASCADA_NI_PARTO` encendido (159/166/170):** días-persona dedicados a buscar Social 3.7/6.6/7.0 %, Energía 72/66/67 %. Encuentros por extraer juntos 1,587/1,344/1,491; de quienes extraen, 8.2/7.6/8.3 % lo hacen acompañados. Un encuentro mueve de 0.6 a 1.2 unidades de Social (0.6 × factor de vínculo × 10), con signo; el umbral personal es de 12. Regalos entre personas de 12 o más: 437/583/527. Origen de la Estima ganada, neta: cascada 56/45/45 %, cruces de umbral 39/49/48 %, el resto parto y demás encuentros.

## 23 dic 2026 (noche, quinta vuelta): se quita el factor de privilegio

- **Corrección sin interruptor** (usuario: "Eliminemos el factor de privilegio"): se quita el 1.2 que multiplicaba la dotación inicial de los cuatro satisfactores. Energía/Seguridad/Social/Estima pasan de 48/36/24/12 a 40/30/20/10 unidades. Aplica a fundadores y, en Social y Estima, a los nacidos (su Energía y su Seguridad vienen de la dote de sus progenitores).
- **Prueba de código, 1,000 días, una semilla (1011201), antes -> después (159/166/170):** vivos al final 164/73/76 -> 161/75/89; nacimientos 65/8/19 -> 66/5/26; muertes 1/35/43 -> 5/30/37. Con una semilla no se distingue el efecto del azar.
- **Consecuencia:** las líneas base cambian; los pilotos 310-318 se corrieron con el 1.2 y no son control válido de lo que siga.
- **Medido, balance de lo Social en 1,000 días (una semilla, con el 1.2), 159/166/170, unidades por persona al día en encuentros, neto:** con la cascada 0.212/0.151/0.204; sin cascada ni parto 0.011/0.023/0.023. Consumo diario inicial de un adulto: 0.108.
- **Estimado (dividir entre 0.6, suponiendo el mismo comportamiento), encuentros sin el peso más regalos:** con la cascada 0.361/0.257/0.346; sin cascada ni parto 0.020/0.039/0.039.
- **Corrección a lo informado antes:** en las líneas base caminar gasta solo Energía (`COSTO_MOVIMIENTO_VECTORIAL` = False); no gasta Social.
- **En diseño, sin programar (usuario: que el tamaño del intercambio sea el mismo para todos los satisfactores):** encuentro con peso 1 en Social y Estima en lugar de 0.6 y 0.4; dote de Seguridad al nacer de hasta 10 unidades por progenitor en lugar de 8; dotación inicial igual para los cuatro (propuesta: 25 unidades, el promedio actual). Consumo, umbrales y conversión a unidades de Energía conservarían 1, 0.8, 0.6 y 0.4.

## 23 dic 2026 (noche, sexta vuelta): dotación inicial pareja de 25 unidades

- **Interruptor nuevo `DOTACION_INICIAL_PAREJA`** (False por omisión; True en las líneas base 159, 166 y 170; usuario: "Estoy de acuerdo con la dotación de 25 pareja, que puede ser escalada por factor fundadores"). Encendido: 25 unidades (2.5 × energiaminima) de Energía, Seguridad, Social y Estima en lugar de 40/30/20/10. La escalan `STOCK_INICIAL_FUNDADORES` y `STOCK_INICIAL_NACIDOS`. Quien nace recibe 25 de Social y 25 de Estima; su Energía y su Seguridad siguen saliendo de la dote.
- **Identidad con el interruptor apagado:** 1,000 días, semilla 1011201, tres ramas, idéntico salvo el renglón nuevo del archivo de parámetros.
- **Prueba de código, 1,000 días, una semilla, 40/30/20/10 -> 25 pareja (159/166/170):** vivos al final 161/75/89 -> 160/79/98; nacimientos 66/5/26 -> 65/12/31; muertes 5/30/37 -> 5/33/33. Una semilla no distingue el efecto del azar.
- **En diseño, sin programar (usuario: usar las mismas 10 unidades en los intercambios).** Leído en el código: 10 es el máximo de unidades de renovable por extracción; en los intercambios de Energía entre adultos y en los regalos el máximo es factor de vínculo × 10 = 1 a 2 unidades; los pedidos de menores a la cascada y las compras de Seguridad no tienen ese tope.
- **Estimado con encuentros de 10 unidades de Social (se reescala lo medido, suponiendo el mismo comportamiento), 159/166/170, unidades netas por persona al día:** sin cascada ni parto 0.135/0.268/0.267; con ellos 1.93/1.39/1.82. Consumo inicial de un adulto: 0.108.

## 23 dic 2026 (noche, séptima vuelta): intercambios de 10 unidades y regla de la cascada (en prueba, ronda 54)

- **Interruptor nuevo `INTERCAMBIO_PAREJO`** (False por omisión, fuera de las líneas base). Encendido, un intercambio mueve 10 unidades (`energiaminima`), sin factor de vínculo ni pesos 0.6 y 0.4. Encuentro: 10 de Social y 10 de Estima, con signo. Energía entre adultos y regalos de Energía y Seguridad: máximo 10, nunca más de lo que sobra a quien da ni de lo que falta a quien recibe. Dote de Seguridad: hasta 10 en lugar de 8. No cambia el consumo, los umbrales ni la conversión a unidades de Energía.
- **Interruptor nuevo `ESTIMA_SIN_CASCADA`** (False por omisión). Con `SOCIAL_SIN_CASCADA_NI_PARTO`, deja la regla del usuario: lo que pide a la cascada un menor de 12 años no da Social ni Estima; lo que pide una persona de 12 años o más sí da ambos; el parto da Estima y no Social.
- **Identidad con los interruptores apagados:** 1,000 días, semilla 1011201, tres ramas, idéntico salvo los renglones nuevos del archivo de parámetros.
- **Prueba de código, 1,000 días, una semilla, apagados -> encendidos los tres (159/166/170):** Social medio por persona 170.4/173.5/215.6 -> 16.6/17.9/21.2 unidades; Estima 180.0/168.8/205.2 -> 53.7/43.1/52.1; vivos 160/79/98 -> 166/95/124.
- **Ronda 54** (4 semillas, 1,000 días): 319-321 control con las líneas base (dotación 25), 322-324 con los tres interruptores.
- **Documentos:** avisos de documento histórico en la narrativa del 15 oct y en el checklist; aviso de vigencia en `docs/metodo_calibracion.md`; glosario y tabla del OFAT al día; en `main.tex`, la regla de los umbrales con regalos deja de decir "en prueba" y se declara que la herencia de umbrales salió el 18 dic.
- **Resultado de la ronda 54 (promedio de 4 semillas, 1,000 días, control -> intercambios de 10, 159/166/170):** vivos 161/78/96 -> 168/97/127; muertes 6.5/32.5/31.3 -> 0/11.0/9.5; nacimientos 68/11/28 -> 68/8/37; Social medio por persona 168/183/200 -> 23/28/26 unidades; Estima 180/175/193 -> 57/46/54; Seguridad entre 0 y 0.1 en los seis. Los tres interruptores se encendieron juntos: no se sabe cuál causa cada efecto. Sin decidir si pasan a las líneas base.

## 23 dic 2026 (noche, octava vuelta): ronda 55 y revisión de la Seguridad

- **Ronda 55 (usuario: "2, adelante"):** 10 años, 4 semillas. 325-327 control (líneas base con dotación 25), 328-330 con `INTERCAMBIO_PAREJO`, `SOCIAL_SIN_CASCADA_NI_PARTO` y `ESTIMA_SIN_CASCADA`.
- **Estima por el parto:** leído en el código, solo la gana el progenitor (n × 10 unidades, con n = número de hijo). No requiere cambio.
- **Seguridad:** las decisiones registradas están aplicadas en las tres líneas base. Medido en la ronda 54: cero ventas entre personas después del día 500 en los seis pilotos.
- **OFAT:** no renovables ×1, ×10 y ×1,540, y combinaciones de renovables con no renovables (ver `docs/OFAT_tabla_escenarios.md`).
- **Descartado por el usuario:** precios con curvas de oferta y demanda, punto neutro con la mediana de edades vecinas y repetir 10 veces una misma semilla.

## 23 dic 2026 (noche, novena vuelta): desborde de k!, rendimiento igual que el precio, lanzador del OFAT y ronda 56

- **Desborde numérico (corrección, sin interruptor):** `run_simulation_optimizada` detiene la corrida ante `OverflowError` en `model.step()`, guarda lo que lleva y anota `detenida_por_desborde` y `dia_desborde` en el resumen. `ticks_totales` es el último día completo. El día del desborde puede quedar a medias en los archivos.
- **`EXTRACCION_TECNOLOGIA_MODO = "Extraccion_Igual_Que_Precio"` (diseño, apagado por omisión):** cada unidad de renovable da BASE_ERA^k unidades de Energía, con k = era del agente. Supone el equilibrio, no lo prueba.
- **Lanzador nuevo:** `programas/utilidades_ofat/OFAT_lanzador_tres_ramas.py`. 27 configuraciones × 3 ramas × 32 semillas = 2,592 corridas de 30 años. `OFAT_lanzador_1547.py` se conserva: las rondas de pilotos toman de él los parámetros comunes.
- **Combinaciones de recursos (corrige la octava vuelta):** son las 6 que definió el usuario, no una tabla de 3 × 3.
- **Ventas de Seguridad:** se detienen en la era 3 porque la Energía no alcanza para pagarla (ver la bitácora).
- **Ronda 56 (autorizada en general por el usuario para esta noche):** pilotos 331 a 354, 10 años, 4 semillas, contra 325-327. Rendimiento igual que el precio, Fibonacci, no renovables ×10 y ×0.5, renovables ×2 y ×0.5, ambos más y ambos menos.

- **Resultado de la ronda 55 (pilotos 325 a 330, 10 años, 4 semillas):** con los tres interruptores de los intercambios de 10, la población final pasa de 77 a 52 personas en la monoanclada y de 141 a 91 en la bianclada; sin motor de muerte no cambia (253 y 254). La distancia a las referencias mejora de 1.52 a 1.23 y de 1.63 a 1.31. El mercado de Seguridad se detiene igual en el primer año. Los interruptores siguen fuera de las líneas base hasta que decida Edgar.
- **Resultado de la ronda 56 (pilotos 331 a 354, 10 años, 4 semillas, contra 325 a 327):** ningún cambio sostiene el mercado de Seguridad 10 años. El rendimiento igual al precio lo aplaza de los días 298-368 a 464-822 y lleva la era a 10; no renovables ×10, a 1,278-1,951. Con renovables ×0.5 la población final baja a cerca de la mitad. `BASE_ERA = 1.618` (Fibonacci) cambia el costo y el precio de la Seguridad, no el rendimiento. Todo queda apagado en las líneas base.

## 24 dic 2026: intercambios de 10 a las líneas base, niveles del OFAT y deducción del equilibrio

- **Líneas base 159, 166 y 170:** `INTERCAMBIO_PAREJO`, `SOCIAL_SIN_CASCADA_NI_PARTO` y `ESTIMA_SIN_CASCADA` en True ("En principio, sí", con 10 como tope). Iguales a los pilotos 328, 329 y 330, salvo dos registros de diagnóstico. El código ya trataba las 10 unidades como tope en Energía y Seguridad, así que el simulador no cambió. `REPRO_C` de 170 sigue en -6 hasta recalibrar.
- **OFAT:** entra `sin_compraventa_seguridad`, sale `vendedor_por_distancia`, `no_renovables_menos` queda en ×0.5 y `renovables_mas` en ×2. `rinde_igual_precio` y `no_renovables_x1540` quedan "aparte" (`--incluir_aparte`). 28 configuraciones × 3 ramas × 32 semillas = 2,688 corridas, unos 32 días de máquina (estimado).
- **Equilibrio, deducido:** precio pagable P*(τ) = [y(τ)·G/N − m − v] ÷ (s + τ·m·f). Con y = τ + 1 tiende a G ÷ (N·m·f) = 28.1 unidades de Energía por unidad de Seguridad, así que ninguna base constante mayor que 1 se sostiene siempre. Con rendimiento ρ^τ, la base crítica es ρ.
- **Contraste con las rondas 55 y 56:** en 108 corridas con rendimiento T, la era calculada coincide con la observada en 73 y difiere en una era en 35 (corte: extrae menos de 25 % de la Seguridad que necesita, elegido después de ver los datos). Con un corte de 50 % solo coinciden 7. En las 12 corridas de rendimiento igual al precio falla: calcula 25 y se observan 8 a 11.
- **Punto neutro:** `MONOANCLA_K` = 8.551 es la probabilidad semanal en D = 0 escrita como logit. "Recalcular el punto neutro" y "familia de k" eran el mismo pendiente en la monoanclada y se fusionan.
- **Tesis:** secciones nuevas del equilibrio y del caso curioso ×1,540, párrafo del encuentro social, regalo a menores, cambios de las líneas base y cuadro de parámetros. Referencias nuevas: VandenBerghRietveld2004 (PDF leído) y CensusHistorical (página leída).
- **Calibración de la bianclada, etapa 1 (ronda 57, Edgar: "Empieza la calibración"):** pilotos 355 a 374 = línea base 170 vigente con `MUERTE_PENDIENTE_B` 0.5, 1, 1.5 y 2 × `REPRO_C` −8 a −4. Semillas 1 a 8, 10,950 días, edad promedio de inicio 33.5 años, 7 procesos: 160 corridas (`resultados_simulacion/ronda57_calibracion_30a.json`). Criterio fijado antes de correr: crecimiento entre 0.8 y 1.2 % al año, población final mayor que la inicial y, entre las que cumplan, la menor distancia de calibración. `lanzar_ronda.py` acepta `por_semilla`: corre primero la semilla 1 de los 20 pilotos, luego la 2, etc., y si se interrumpe retoma lo que falta.
- **Experimentos de equilibrio pospuestos por Edgar** hasta que estudie la deducción. Queda paso a paso en la bitácora (24 dic). Agregado de la cuenta: con rendimiento ρ^τ, ρ debe ser al menos 1.4 % mayor que la base del precio para que alcance en todas las eras (calculado hasta la 599, con los valores del Cuadro de la tesis).
- **Calibración automática en el simulador (Edgar: "el proceso debe ser automático en el simulador, cómo una opción del mismo"):** funciones `cal_*` antes del bloque principal, opciones 2 y 3 del menú y órdenes `--calibrar` y `--tabla-calibracion`. No toca reglas del modelo: una corrida de 60 días con la opción nueva y otra con `correr_una_base.py` (170 vigente, semilla 1) dan los mismos 30 CSV y los mismos resultados. Ojo: el menú ahora empieza con una pregunta más (Enter = correr simulaciones, como antes).
- **Tabla resumen en el Analytics:** `--calibracion CARPETA` (`cal_tabla`). La cuenta de la distancia salió de `pz_pizarra` a `pz_distancias` para que haya una sola definición. Comprobado: 114 distancias de la pizarra iguales.
- **Criterio:** se agrega "cero semillas extintas" (24 dic, antes de que terminara la primera corrida).
- **Tesis:** párrafo "Método de calibración", apéndice "Método de calibración paso a paso" y glosario reescritos con el método del 17 de diciembre. Antes describían el del 16 (una sola constante contra la fecundidad).
- **La era es un nivel de agotamiento, no una época histórica (Edgar: "de acuerdo"):** solo cambia cómo se presenta. El código no cambia. Párrafos nuevos en el Capítulo 4 de `main.tex` (la era y los precios reales), parámetros, limitaciones y glosario.
- **Tesis, OFAT nuevo:** la lista de factores decía cosas que `OFAT_lanzador_tres_ramas.py` no corre. Ahora coincide con sus 28 configuraciones (2,688 corridas).
- **Referencias nuevas en `referencias.bib`:** Wilkinson1973, Perez2004, Krausmann2011, Gaffney1967, Jacks2013 y SchwerhoffStuermer2019. PDF en `docs/literatura` (fuera de git).
- **Infecundidad después del parto fuera del OFAT (Edgar: "se mencionan en la tesis, pero no se aplica OFAT sobre ellos"):** 694 días en todas las configuraciones. 581 (Ache) y 810 (Hiwi) quedan en la tesis solo como rango observado. El cuadro de parámetros decía "calibrada en pilotos"; se corrigió: 694 = (41.3 − 18.5) × 30.44.

### 20261225 Registros corregidos y decisiones después de revisar la calibración

- **`perfil_muerte` y `distribucion_D` guardaban D incompleta (corregido, sin interruptor):** se rehacía sin los cuatro términos contra el umbral propio. Ahora guardan la D que usó el sorteo, y `perfil_muerte` suma la columna `Term_umbrales` al final. El sorteo siempre usó la D completa. Los archivos anteriores no se pueden comparar en D con los nuevos.
- **`resultado.json`:** `factor_tecnologico_final` es ahora la T media de los vivos de 12 años o más (antes daba siempre 1.0, porque leía el factor del mecanismo anterior, que queda en `factor_global_anterior_final`).
- **`datos_simulacion`:** columnas repetidas con nombre propio (`Disponible_1` a `Disponible_6`, `Poblacion_Total_repetida`).
- **Analytics:** «Fecundidad (hijos por mujer)» pasa a «Fecundidad (hijos por persona, no por mujer)». La referencia de 2.85 no cambia.
- **Comprobado:** 380 días, semilla 1, bianclada. Todos los archivos idénticos salvo los corregidos, y en `datos_simulacion` solo cambia el encabezado.
- **No se tocó:** `Muertes_KaplanMeier` sigue en 0 porque ese mecanismo está apagado.
- **Decisiones de Edgar:** la etapa 2 de la calibración espera. No se imponen curvas de mortalidad por edad. Se diseña un término de desgaste dentro de D, sin acotarlo a ±1. La enfermedad y la inmunidad pasan a trabajo futuro. Nada de esto está programado.

### 20261225 (noche) Términos de la fórmula por separado y de los vivos; decisiones sobre desgaste, dote, cascada y mercado

- **`perfil_muerte`:** columnas nuevas al final, `Term_umbral_energy`, `_security`, `_social` y `_esteem` (los cuatro términos contra el umbral propio; su suma sigue en `Term_umbrales`). En los menores de 12 años con `CUIDADO_PADRES` son el promedio de sus progenitores vivos.
- **`terminos_vivos_S*.csv` (nuevo):** cada 365 días, una fila por persona viva con D, P semanal, P de reproducción, los términos, los hijos (nacidos, vivos y menores de 12), los satisfactores y los cuatro umbrales. Los términos son los de la última evaluación semanal (`Tick_eval`).
- **Comprobado:** 740 días, semilla 1, bianclada: 43 de 44 archivos idénticos byte a byte, y en `perfil_muerte` las columnas anteriores son iguales. En `terminos_vivos`, D coincide con la suma de sus términos (error máximo 0.000007).
- **`NO_RENOVABLES_SIN_REPOSICION` con `ESCASEZ_ERAS` (prueba de código, 740 días, una semilla):** el mercado abre al agotarse todos los parches (día 122) y no cierra. Última venta el día 620, por falta de vendedores con Seguridad sobre su umbral. Fuga: la herencia sin herederos regresa Seguridad a un parche de nivel 1 y permite T = 2 (T media final 1.5). Por corregir.
- **Decisiones de Edgar, sin programar:** desgaste contra el umbral propio, con tolerancia y desde el segundo día seguido, nunca menor que 0; la lactancia deja de contar como regalo; la dote es lo menor entre 10 y sobrante / (hijos + 1) en el parto, con hijos vivos menores de 12 años; la meta de ahorro usa la misma cuenta; con KillSwitch solo los progenitores dan bajo su umbral; se calibra sin relleno y con el mercado abierto al agotarse los no renovables. Detalle en la bitácora, 25 dic.

### 20261226 Reglas de inicio, dote al parto, cascada con KillSwitch, transmutación y fuga de tecnología

**Correcciones sin interruptor**
- **Vender sin existencias (`_puede_vender_seguridad`):** con `ESCASEZ_ERAS` y el mercado abierto, toda persona de 12 años o más puede vender Seguridad transmutada de la Energía que cobra. Antes la lista de vendedores exigía existencias sobre el umbral y el mercado se apagaba. Efecto con las líneas base (740 días, semilla 1): de 162 a 326 ventas y última venta del día 296 al 494. Sin relleno, las ventas siguen hasta el día 1,824 en corridas de 1,825 días (antes paraban el 620).
- **Fuga de tecnología:** con `NO_RENOVABLES_SIN_REPOSICION`, extraer la Seguridad que dejó una herencia en un parche agotado ya no sube a T = 2. Comprobado: nivel tecnológico máximo 0 (T = 1).
- **Cascada con `KillSwitch` y `EXIGENCIA_CASCADA_MENORES`:** solo los progenitores dan Energía y Seguridad debajo de su umbral. Sin KillSwitch no cambia nada.

**Diseño con interruptor (apagados por omisión)**
- **`DOTACION_FUNDADORES_PIRAMIDE`:** 25, 20, 15 y 10 unidades de Energía, Seguridad, Social y Estima, y umbrales iguales. Menores de 12 años, × edad / 12.
- **`DOTE_AL_PARTO`:** nada se aparta al concebir. Dote = lo menor entre 10 y su parte. Hijos vivos menores de 12 años en la dote y en la meta de ahorro.
- **`PRIMER_UMBRAL_DOTE`:** `recibido` o `completa` (10, 8, 6 y 4). Quien nace ya no recibe 25 de Social y 25 de Estima. Falta que Edgar elija, por eso no está en las líneas base. Con cualquiera de las dos, los niveles `nacidos_x3` y `nacidos_x033` del OFAT dejan de tener efecto.
- **`LACTANCIA_TOPE_UMBRAL_PROGENITOR`:** la lactancia sube el umbral del hijo solo hasta el de su progenitor.
- **`TRANSMUTACION_MITAD_VENDEDOR`:** la mitad de lo que sobra de la parte transmutada se vuelve Seguridad de quien vende. Columnas nuevas al final de `transacciones_seguridad`: `Energia_transmutada_vendedor` y `Seguridad_vendedor`.

**Comprobado:** identidad con todo apagado y sin la corrección de vendedores (740 días, semilla 1; solo cambian los 5 renglones de parámetros y las 2 columnas nuevas). Dos corridas de 500 días, semilla 2, con KillSwitch apagado y encendido: 37 partos con la dote exacta, 0 entregas bajo el umbral de quien no es progenitor y 0 umbrales subidos por lactancia sobre el del progenitor.

**Líneas base 159, 166 y 170:** encendidos `DOTACION_FUNDADORES_PIRAMIDE`, `DOTE_AL_PARTO`, `LACTANCIA_TOPE_UMBRAL_PROGENITOR` y `TRANSMUTACION_MITAD_VENDEDOR`. No correr nada hasta fijar `PRIMER_UMBRAL_DOTE`. Los resultados anteriores no son comparables.

**Desgaste:** diseño cerrado, estimado con 40 corridas y sin programar (bitácora, 26 dic).

### 20261226 (tarde, segunda vuelta) Dote de los cuatro satisfactores, ahorro de Seguridad y menores fundadores

**Diseño con interruptor (apagados por omisión, encendidos en las líneas base 159, 166 y 170)**
- **`DOTE_CUATRO_SATISFACTORES`:** para concebir basta tener más de 0 unidades sobre el umbral en los cuatro satisfactores (más de 0 con KillSwitch). La meta de ahorro deja de ser requisito y suma Seguridad: umbral + 8 × (hijos vivos menores de 12 años + 2). En el parto, el progenitor entrega y pierde su sobrante (todo con KillSwitch) entre (menores de 12 años, incluido el que nace, + 1), con topes de 10, 8, 6 y 4. No vende la Seguridad que junta para el parto.
- **`PRIMER_UMBRAL_DOTE` = `recibido`:** elegido por Edgar. Los cuatro umbrales iniciales son lo recibido.
- **`LACTANCIA_SOLO_LACTANTES`:** el reparto de la lactancia cuenta solo a los hijos con menos de 694 días de edad.
- **`LACTANCIA_FUNDADORES`:** los fundadores con menos de 694 días la reciben desde el día que les toca: peso del día × sobrante de ese día. No hay total fijado, porque no hay día de parto y el progenitor empieza sin sobrante. El progenitor no concibe hasta que termina.
- **`UMBRAL_FUNDADORES_SIGUE_PROGENITOR`:** hasta los 12 años suma cada día el umbral del progenitor / 4,380 (25, 20, 15 y 10 si no hay progenitor vivo).
- `partos_dote`: columnas nuevas al final, `Umbral_S`, `Dote_Soc`, `Dote_Est` y `Menores_12`.

**Comprobado:** identidad con todo apagado (400 días, semilla 1; solo cambian los renglones de parámetros y las columnas nuevas). 255 partos en 5 corridas sin relleno (1,095 días; 730 con KillSwitch): error 0 en dote, primer umbral y pérdida del progenitor; 0 concepciones sin cumplir la condición. Los 2 nacidos con 0 de Energía murieron a más tardar al día siguiente.

**OFAT:** `nacidos_x3` y `nacidos_x033` quedan sin efecto. Se quitaron el mismo día (entrada siguiente).

### 20261226 (tarde, tercera vuelta) OFAT de 26 configuraciones y ronda 58

- **OFAT nuevo:** salen `nacidos_x3` y `nacidos_x033` (Edgar: «que se quiten»). Quedan 26 configuraciones × 3 ramas × 32 semillas = 2,496 corridas. Corregidos el lanzador, la tesis y la tabla de escenarios. En los niveles de fundadores, las descripciones dicen ahora 75, 60, 45 y 30 unidades (×3) y 8.25, 6.6, 4.95 y 3.3 (×0.33).
- **Ronda 58 lanzada (pilotos 375 a 377, aprobada por Edgar):** todas las reglas del 26 dic y `NO_RENOVABLES_SIN_REPOSICION`, en las ramas 159, 166 y 170. Semillas 1 a 4, 30 años, edad promedio inicial 33.5. La 170 va con b = 1 y REPRO_C = −6. Especificación: `resultados_simulacion/ronda58_reglas26dic_30a.json`.

### 20261226 (tarde, cuarta vuelta) Piloto 378 con relleno y tesis con las reglas del 26 dic
- **Ronda 59 en cola (piloto 378, pedido por Edgar):** igual al 377 (bianclada, b 1, `REPRO_C` −6) salvo `NO_RENOVABLES_SIN_REPOSICION=False`,
  semillas 1 a 4, 30 años. Usa la misma copia del código que el 377. Especificación: `resultados_simulacion/ronda59_con_relleno_30a.json`.
- **main.tex:** sección nueva `sec:reglas_26dic` (inicio, concepción, dote, primer umbral, lactancia, cascada y venta), parámetros declarados
  al día, limitación del primer año corregida y desgaste como trabajo futuro. `referencias.bib`: Timpka2014 y Ortega2012 (leídos solo en resumen).

### 20261226 (noche) Desgaste acumulado con interruptor y pilotos 379 y 380

- **Interruptor nuevo `DESGASTE_ACUMULADO`** (False por omisión y en las líneas base). Cuatro cuentas por persona, en años, contra el umbral propio y desde el segundo día seguido: daño bajo la tolerancia (0.85, 0.70, 0.50, 0.40), reparación sobre 2 − tolerancia, a lo más 1 día por día. Puede bajar de 0. Los fundadores empiezan en 0. Con umbral 0 el día no cuenta.
  - `"edad_promedio"`: desgaste / (edad promedio de los vivos + desgaste sin signo).
  - `"edad_mas_viejo"`: desgaste / edad de la persona más vieja viva.
  - La suma de tolerancia × desgaste acotado se suma al riesgo en la D de muerte y de reproducción. La edad de referencia se recalcula cada 7 días.
- **Funciones:** `_anotar_desgaste`, `_termino_desgaste`, `_actualizar_desgaste`, `_edad_ref_desgaste`. Registro: `desgaste_S*.csv` (semanal: edades de referencia, daño y reparación por satisfactor, en años-persona) y cinco columnas al final de `terminos_vivos` y `perfil_muerte`, solo con el interruptor encendido.
- **Comprobado:** 370 días, semilla 1. Apagado, idéntico al código anterior (solo cambia el renglón del parámetro nuevo). Encendido, el término y la D registrados coinciden con la fórmula en las 100 personas vivas.
- **Ronda 60 en cola (pilotos 379 y 380, aprobada por Edgar):** iguales al 377 salvo el desgaste. `resultados_simulacion/ronda60_desgaste_30a.json`, 8 corridas, después del 378.
- **Criterio de calibración (Edgar):** el 1 % de crecimiento es el promedio del periodo y de las semillas. El código ya lo medía así.
- **Tesis:** sección 4.4.3 del desgaste, pendiente del equilibrio en trabajo futuro, y corregido el signo de D en la descripción de la bianclada.

### 20261226 (noche, segunda vuelta) Desgaste inicial de los fundadores según su edad

- **Interruptor nuevo `DESGASTE_FUNDADORES`** (False por omisión y en las líneas base; pide `DESGASTE_ACUMULADO`). Nombre de un archivo JSON con el cambio anual de desgaste por año de edad. Cada fundador empieza con la suma de un cambio al azar por cada año vivido, y del año en curso solo la fracción vivida. Los cuatro satisfactores salen de la misma foto. Función `_dar_desgaste_fundadores`, registro `desgaste_inicial_S*.csv`.
- **El sorteo usa un generador propio** que lee el estado de la semilla sin gastarlo. Por eso 379 y 380 reciben los mismos valores.
- **Tabla:** `programas/desgaste_inicial_piloto377.json` (22,703 fotos anuales del 377), hecha con `programas/utilidades_ofat/tabla_desgaste_inicial.py`.
- **Comprobado:** 368 días, semilla 1. Apagado, idéntico al código anterior (solo cambia el renglón del parámetro nuevo). Encendido, los 100 fundadores tienen los mismos valores en las dos formas, ninguno pasa de su edad y la D registrada coincide con la fórmula.
- **Pilotos 379 y 380 detenidos** cerca del día 1,200 (iban con desgaste inicial 0). Datos parciales en `resultados_simulacion/_interrumpidas_379_380_desgaste_inicial_cero`. Sin relanzar: Edgar debe aprobar la tabla.
- **Tesis:** desgaste inicial en la sección 4.4.3 y el equilibrio entre precio y rendimiento pasa de trabajo futuro a una etapa posterior.

### 20261226 (noche, tercera vuelta) Tamaño del encuentro de Social y Estima con interruptor

- **Interruptores nuevos `ENCUENTRO_SOCIAL_UNIDADES` y `ENCUENTRO_ESTIMA_UNIDADES`** (False por omisión y en las líneas base). Unidades que da o quita un encuentro: Social con cualquiera, Estima solo entre amigos. Sustituyen a las 10 de `INTERCAMBIO_PAREJO` en el encuentro y en lo que se espera ganar al elegir destino. Energía y Seguridad no cambian.
- **Motivo (Edgar):** la acumulación viene del tamaño y del número de encuentros. La compraventa sí da Social, y Estima entre amigos.
- **Comprobado:** 368 días, semilla 1, apagado: 37 de 38 archivos idénticos, solo cambian los dos renglones nuevos de parámetros. Con 3 y 2, 4 años, semillas 1 y 2: entran 76 y 74 de Social por persona y año (gasto 38) y 29 de Estima (gasto 25).
- **El piloto 381 con solo 3 y 2 no se corrió:** lo sustituye el diseño de la entrada siguiente.

### 20261226 (noche, cuarta vuelta) Intercambios de 5, 4, 3 y 2, y piloto 381

- **Decisión (Edgar):** intercambios de 5 de Energía, 4 de Seguridad, 3 de Social y 2 de Estima, con los topes iguales a los tamaños.
- **Interruptores nuevos `INTERCAMBIO_ENERGIA_UNIDADES` e `INTERCAMBIO_SEGURIDAD_UNIDADES`** (False por omisión y en las líneas base): lo más que se regala entre personas. Valen también para lo que se espera recibir o regalar al elegir destino. No cambian compraventa, dote ni extracción.
- **Lo que exigen los menores a la cascada no tiene tope** (`EXIGENCIA_CASCADA_MENORES`, desde el 8 dic), así que el tope de 5 no los limita. Lo que un menor espera recibir al elegir destino sigue en 10.
- **Archivo nuevo `ayudas_tope_S*.csv`** (cada 365 días, acumulado): regalos por satisfactor y situación, cuántos llegan al tope y unidades. Solo lectura.
- **Comprobado:** 368 días, semilla 1, apagado: idéntico salvo los dos renglones nuevos de parámetros y el archivo nuevo. Encendido, 4 años, semillas 1 y 2: 67 y 68 nacimientos, 1 muerte por hambre en cada una, 30 % y 28 % de las ayudas de Energía a quien la busca llegan al tope.
- **Piloto 381 en curso:** `resultados_simulacion/ronda61_intercambios_5432_30a.json`, igual al 377 en lo demás, 30 años, 4 semillas.

### 20261228 Social y Estima se crean: signo único, dote y premio por cruce; intercambios de 5, 4, 3 y 2 en las líneas base

- **Líneas base 159, 166 y 170 (Edgar: "Sí, dejamos los intercambios de 5 de Energía, 4 de Seguridad, 3 de Social y 2 de Estima como base"):** `INTERCAMBIO_ENERGIA_UNIDADES` 5, `INTERCAMBIO_SEGURIDAD_UNIDADES` 4, `ENCUENTRO_SOCIAL_UNIDADES` 3 y `ENCUENTRO_ESTIMA_UNIDADES` 2.
- **Interruptores nuevos** (False por omisión, True en las tres líneas base):
  - `ENCUENTRO_SIGNO_UNICO`: en un encuentro cada persona tiene un solo signo. Entre amigos es el de la Estima y el Social lo sigue. Antes eran dos sorteos con la misma probabilidad. Que cambien las dos personas, cada una con su sorteo y la misma cantidad, ya era así.
  - `DOTE_SOCIAL_ESTIMA_SE_CREA`: el progenitor ya no pierde el Social y la Estima de la dote (lo hacía desde el 26 dic).
  - `PREMIO_CRUCE_PIRAMIDE`: premio de Estima por cruce = d × 0.072 × peso, con peso 1/4 Energía, 2/4 Seguridad, 3/4 Social y 4/4 Estima. d cuenta solo la fracción de umbrales vigentes que cada persona tiene cubiertos cada día. Cruzar el umbral de Estima ahora da premio y se registra en `cruces_umbral_S*.csv` (Necesidad = Esteem).
- **Comprobado:** 368 días, semilla 1, con la configuración del 381 y los tres apagados: 43 de 44 archivos idénticos, solo cambian los renglones nuevos de parámetros.
- **Prueba de 5 años, semillas 1 y 2, con los tres encendidos, contra el 381 hasta el año 5:** mediana de Estima de 12 años o más 95 y 102 (381: 178 y 200), de Social 229 y 198 (381: 175 y 196). Estima en cero de 1 a 11 años: 61 % y 56 % (381: 0 % y 0 %). Posibles bucles (cruce de Estima mientras dura el premio del anterior): 5 de 365 y 6 de 360.
- **Piloto 382 preparado, sin correr:** `resultados_simulacion/ronda62_premio_signo_dote_30a.json`.

### 20261229 Corrección del resto de Seguridad en los parches, cambios de Social y Estima, hacinamiento y bucles de Estima

- **CORRECCIÓN (sin interruptor): resto menor que 1 en los parches no renovables.** La herencia de quien muere sin hijos vuelve al parche con decimales y la extracción es de unidades enteras. El resto no se podía sacar. Antes de abrir el mercado, el parche no se agotaba y el mercado no abría nunca: 3 de 16 pruebas de 5 años se despoblaron (1, 38 y 32 personas; quedaban 0.8541 o 0.1348 unidades). Con el mercado abierto, el resto contaba como parche con recurso a costo 1 y bajaba la meta de Energía y el costo de reponer Seguridad. Ahora quien se lleva todas las unidades enteras se lleva también el resto, al mismo costo por unidad (`_con_resto_nr`).
  - **Medido:** en los tres casos el último parche se agota. Con la configuración del 382, 5 años, los nacimientos bajan de 100 a 76 (semilla 1) y de 104 a 95 (semilla 2).
  - **Pilotos afectados:** 375, 376, 377, 381 y 382 (sin relleno) pasaron la mayor parte de los días abiertos con un resto en algún parche (el 375, entre 35 % y 89 %; los demás, casi siempre más de 90 %). El mercado sí abrió en todas sus semillas. En los pilotos con relleno no se midió el daño.
- **Interruptores nuevos** (apagados por omisión y fuera de las líneas base): `ESTIMA_PARTO_UNIDADES` (unidades × número de hijo, vivos y muertos), `PREMIO_REGALO` (False quita el premio por regalar y su expectativa), `PADRES_CREAN_SOCIAL_MENOR` ("ambos" o "hijo": 3 de Social y 2 de Estima × edad/12, con signo), `ENCUENTRO_EXTRACCION_TODOS` (un encuentro por pareja y día), `HACINAMIENTO_FAMILIA_MENOR` y `HACINAMIENTO_ENERGIA` (factor 1). El freno de velocidad 1/n usa el parámetro existente `DENSITY_SPEED_REDUCTION_MAX` = 0.
- **Registro:** `cruces_umbral_S*.csv` trae Estima, umbral, resto del premio anterior, Estima sin premios y días autorrealizada. `hacinamiento_parche_S*.csv` trae cuántas personas comparten celda sin tener encuentros.
- **Analytics:** `--bucles-estima NOMBRE=CARPETA ...` escribe `bucles_estima_por_corrida.csv` y `bucles_estima_episodios.csv`.
- **Comprobado:** 200 días, semilla 1, interruptores apagados y antes de la corrección: idéntico salvo columnas y renglones nuevos.
- **"ambos" descartado para los pilotos:** en el año 5 la mediana de Social de 12 años o más subió de 143 y 147 a 311 y 329. Con "hijo" queda en 132 y 150, y casi ningún menor está en cero.
- **Pilotos:** 385 = 382 con la corrección (referencia). 383 = 385 + Social y Estima. 384 = 383 + hacinamiento y freno de velocidad. `resultados_simulacion/ronda63a_385_30a.json`, `ronda63b_383_30a.json` y `ronda63c_384_30a.json`.
- **Resultados (30 años, 4 semillas, 0 extintas):** distancia 385 = 1.055, 383 = 0.750, 384 = 0.773. La mejora de 383 y 384 viene sobre todo de que los menores acumulan Social y Estima (medianas de 12 a 18 años en el 383: 1,985 y 1,402 unidades): `PADRES_CREAN_SOCIAL_MENOR="hijo"` da lo mismo si el hijo recibe 0.1 o 5 unidades.
- **Arreglo probado en una copia, SIN programar aquí:** en `interact()`, `escala = edad/12 × _regalo_menor / INTERCAMBIO_ENERGIA_UNIDADES` (o `/ INTERCAMBIO_SEGURIDAD_UNIDADES`). 15 años, 4 semillas: la mediana de Social de 5 a 12 años baja de 1,002 a 1.4 unidades y las muertes por sorteo de 12 a 18 años vuelven a cerca de 11 por cada 100 personas al año. Propuesto como piloto 386.

### 20261229 (2) Social y Estima del hijo con proporción y tope, y factor de vínculo nuevo

- **`SOCIAL_MENOR_PROPORCIONAL`** (False por omisión; necesita `PADRES_CREAN_SOCIAL_MENOR`): el Social (3) y la Estima (2) × edad/12 del hijo se multiplican por min(1, recibido / 5 de Energía o / 4 de Seguridad). `_fraccion_regalo_menor`.
- **Líneas base 159, 166 y 170:** `PADRES_CREAN_SOCIAL_MENOR="hijo"` y `SOCIAL_MENOR_PROPORCIONAL=True`, por decisión de Edgar. `PREMIO_REGALO`, `ESTIMA_PARTO_UNIDADES`, `ENCUENTRO_EXTRACCION_TODOS` y el hacinamiento siguen como estaban.
- **`FACTOR_VINCULO_INTERCAMBIO`** (False, fuera de las líneas base): factor = max(0, 1 + v / v máximo); 1 si nadie le ha dado un valor positivo. Multiplica los topes de regalo de Energía y Seguridad, el Social y la Estima de los encuentros (cada persona con su propio factor, también en las pérdidas), el beneficio social esperado y la elección de destino. No multiplica compras, cascada de menores ni el encuentro del hijo con sus padres. Exige `VALOR_EN_ENERGIA`, `PREMIO_REGALO=False` y los cuatro tamaños fijos.
- **Usos del factor anterior, revisados en el código:** con tamaños fijos solo cambiaba el premio a quien regala y la elección de destino al buscar Seguridad (`_mult_vinculo`). Al buscar Energía no intervenía. La tesis decía que sí: corregido.
- **Comprobado:** 1,000 días, semilla 1, configuración del 383, interruptores apagados: idéntico salvo los dos renglones nuevos de parámetros. Las tres líneas base corren 60 días sin error.
- **Medido en el 383:** pasan de 5 unidades 0.09 % de las 1,530,569 entregas de Energía a menores, y de 4 unidades 11.0 % de las 61,450 de Seguridad.
- **Propuestos, sin aprobar:** 386 (383 + proporción y tope), 387 (386 + hacinamiento), 388 (386 + factor de vínculo nuevo).
- **Prueba de 15 años (4 semillas por configuración, 0 extintas):** con el factor nuevo, la mediana de Social en adultos (18 años o más) sube hasta 340 unidades en el año 7 y baja a 236 en el año 15 (sin factor: 143 y 90). Estima en el año 15: 128 contra 32. Cada encuentro con amigo da 3.81 de Social por persona en promedio, contra 2.10. No crece sin límite en 15 años, pero la reserva llega a más del doble.

### 20261230 Factor de vínculo acotado de 0 a 1

- **`FACTOR_VINCULO_INTERCAMBIO`** (sigue apagado, fuera de las líneas base): factor = max(0, 0.5 + v / (2 × v máximo)); 0.5 sin historia. Es la mitad del factor del 29 dic, que queda descartado. Los tamaños 5, 4, 3 y 2 pasan a ser máximos, en los cuatro satisfactores.
- **Leído en el código:** la mitad no reduce lo que un menor recibe al pedir Energía o Seguridad (con `EXIGENCIA_CASCADA_MENORES` recibe todo lo que le falta, si hay sobrante). Al comparar destinos para comprar Seguridad, un vendedor sin historia cuenta a la mitad, aunque la cantidad comprada no cambia.
- **Comprobado:** 300 días, semilla 1, configuración del 386, interruptor apagado: idéntico salvo el texto del renglón del parámetro.
- **Pilotos aprobados por Edgar:** 386 y 387 (en curso o en fila) y 388, que espera la prueba de 15 años del factor nuevo. Si Social o Estima se acumulan, el factor se aplica solo a Energía y Seguridad.
- **Prueba de 15 años (4 semillas, 0 extintas), adultos al final:** mediana de Social 13 unidades (90 sin el factor) y de Estima 69 (32). No se acumulan, así que el 388 corre con los cuatro satisfactores. Social baja desde el año 6. Muertes por sorteo por cada 100 personas al año: 4.1 de 5 a 12 años (2.5) y 14.4 de 12 a 18 (10.6).
- **Piloto 386 terminado (30 años, 4 semillas, 0 extintas):** distancia 1.102 (385: 1.055; 383: 0.750), supervivencia a 15 años 0.490 (0.483; 0.767), probabilidad anual de morir de 12 a 18 años 0.099 (0.135; 0.021). Mediana de Social de 12 a 18 años 23 unidades (32; 1,985). Social y Estima no se acumulan y el buen ajuste del 383 desaparece. Cruces de Estima en bucle: 1.2 % (385: 0.8 %).

### 20261230 (2) Todos los cambios probados pasan a las tres líneas base

- **Decisión de Edgar:** una prueba corta por cambio, y si se acepta entra de inmediato a las líneas base, con interruptor. Se detuvieron los pilotos 387 (año 26) y 388 (año 8 o 9).
- **`HIJOS_SEPARADOS_FAMILIA` (nuevo):** en las fórmulas de muerte y reproducción, y en las medianas de referencia, el factor familia ya no cuenta a los hijos. Quedan solo en su propio factor (`Term_riesgo`), que ya existía. Función `_familia_formula`.
- **`PREMIO_REGALO` con `FACTOR_VINCULO_INTERCAMBIO`:** ya se pueden usar juntos. El premio conserva su factor de 0.1 a 0.2 (`_factor_premio`: 0.1 + 0.1 × max(0, 2f − 1), con f el factor de 0 a 1).
- **Líneas base 159, 166 y 170:** `ESTIMA_PARTO_UNIDADES`=4, `PREMIO_REGALO`=True, `ENCUENTRO_EXTRACCION_TODOS`, `FACTOR_VINCULO_INTERCAMBIO`, `HACINAMIENTO_FAMILIA_MENOR`, `HACINAMIENTO_ENERGIA`, `DENSITY_SPEED_REDUCTION_MAX`=0, `HIJOS_SEPARADOS_FAMILIA`, `DESGASTE_ACUMULADO`="edad_promedio" (la otra forma, "edad_mas_viejo", es excluyente) y `DESGASTE_FUNDADORES`="desgaste_inicial_piloto386.json" (tabla nueva, 23,113 fotos anuales).
- **Comprobado:** 300 días, semilla 1, configuración del 386, interruptores nuevos apagados: idéntico salvo los renglones de parámetros. Las tres líneas base corren 100 días sin error.
- **En curso:** prueba conjunta de 15 años, 4 semillas, sin relleno: 159, 166, 170 y 170 con "edad_mas_viejo".

### 20261230 (3) Premio por regalar apagado, horizonte de calibración de 30 años

- **`PREMIO_REGALO`=False** en las líneas base 159 (sin motor de muerte), 166 (monoanclada) y 170 (bianclada), por decisión de Edgar. Sustituye el True de la entrada anterior. Sin cambios en el simulador.
- **Horizonte de la calibración:** 30 años (`dias=10950`, valor que la calibración automática ya usaba).
- **Hijos, familia y amigos:** cerrado. `HIJOS_SEPARADOS_FAMILIA`=True en las tres.
- **Prueba conjunta con premio:** detenida; 7 de 16 corridas terminadas.
- **Prueba sin premio, 170, 15 años, 4 semillas, todas las edades:** población 184; mediana de Social 0.9 y de Estima 3.5 unidades (años 10 a 15); 3.3 muertes por sorteo al año por cada 100 personas. Con premio (semillas 1 y 2): 178, 0.8, 3.4 y 3.5. Las pruebas de 166 y 159 sin premio se detuvieron por decisión de Edgar.
- **Premio por regalar: descartado** en las tres líneas base (queda el interruptor, apagado), porque en la 170 no mostró un efecto relevante.

### 20261230 (4) Factor de vínculo de 0 a 1 o de 0 a 2

- **`FACTOR_VINCULO_MAXIMO` (nuevo):** 1 (por omisión) = ½ + v / (2 × v máximo), de 0 a 1; 2 = 1 + v / v máximo, de 0 a 2. Aplica en destino, regalos y encuentros.
- **Comprobado:** 200 días, bianclada, semilla 1, valor 1: idéntico al programa anterior salvo el renglón del parámetro nuevo.
- **En curso:** prueba de 10 años, 3 ramas × 2 valores × 4 semillas (24 corridas), sin relleno.
- **Terminada (24 de 24, 0 extintas).** Distancia con 0 a 1 contra 0 a 2: bianclada (170) 1.62 y 1.80; monoanclada (166) 1.64 y 1.81; sin motor de muerte (159) 1.63 y 1.82. Menor con 0 a 1 en las 12 parejas de corridas con la misma semilla. Mediana de Social de todas las edades, años 5 a 10: 1.1 y 3.4; 2.0 y 5.4; 0.1 y 1.6 unidades. Tabla completa en la bitácora. Decisión de Edgar pendiente; las líneas base siguen en 0 a 1.

### 20261230 (5) Factor de vínculo de 0 a 1 en las tres líneas base; prueba del desgaste

- **Decisión de Edgar:** el factor de vínculo se queda de 0 a 1. `FACTOR_VINCULO_MAXIMO`=1.0 escrito en las líneas base 159 (sin motor de muerte), 166 (monoanclada) y 170 (bianclada). Es el valor por omisión, así que los resultados no cambian. Sin cambios en el simulador.
- **En curso:** prueba de 10 años del desgaste, `DESGASTE_ACUMULADO`="edad_mas_viejo", 3 ramas × 4 semillas (12 corridas), sin relleno. Se compara con las 12 corridas de "edad_promedio" ya terminadas en la prueba (4), mismo código y configuración.
- **Terminada (12 de 12, 0 extintas): empate.** Distancia con edad promedio contra persona más vieja: bianclada (170) 1.62 y 1.63; monoanclada (166) 1.64 y 1.66; sin motor de muerte (159) 1.63 y 1.63. Tabla completa en la bitácora. Decisión de Edgar pendiente; las líneas base siguen en "edad_promedio".

### 20261231 Desgaste con la edad promedio; recalibración de la bianclada, etapa 1

- **Decisión de Edgar:** `DESGASTE_ACUMULADO`="edad_promedio" se queda en las líneas base 159, 166 y 170. Ya era el valor vigente.
- **Calibración automática (no toca reglas del modelo):** `cal_nueva` agrega `NO_RENOVABLES_SIN_REPOSICION`=True (se calibra sin relleno). La rejilla inicial de la constante pasa de −8 a −4 a −8, −7 y −6, porque en la ronda 57 el crecimiento ya no subía por encima de −6; se amplía sola si no encierra la meta. Opción nueva `--solo-etapa1`: se detiene al proponer la etapa 2.
- **Comprobado:** corrida de 40 días con la calibración: termina y registra los parámetros esperados.
- **En curso:** etapa 1, pendiente 0.5, 1, 1.5 y 2 × constante −8, −7 y −6, 8 semillas, 10,950 días, 96 corridas, 7 a la vez. Carpeta `resultados_simulacion/calibracion_bianclada_20261231`. La etapa 2 espera la aprobación de Edgar.

### 20261231 (2) Pizarra de pilotos al día y "opciones" pasa a llamarse "reglas"

- **Decisión de Edgar:** llamar "reglas" a lo que decía "opciones". `docs/otras_opciones.md` pasa a `docs/reglas.md`, reescrito con las líneas base vigentes. Los valores que se ajustan (k, constante de reproducción, pendiente, muerte anual) y los registros van en grupos aparte. No cambia el simulador.
- **Analytics (respaldo antes del cambio):** `pz_hoja_reglas` sustituye a `pz_hoja_otras_opciones`; nuevas `pz_seccion` y `pz_hoja_lineas_base`; Pendientes y Líneas base se leen de la bitácora; Configuración acepta corridas fuera de `resultados_simulacion`; la columna de Pilotos se llama "Reglas y cambios".
- **Pizarra (Claude Sheet, revisión 68):** agrega las pruebas del factor de vínculo y del desgaste, la calibración en curso y los pilotos 274 a 291.

### 20261231 (3) Resultado parcial de la recalibración; resultado del desgaste en la tesis

- **Parcial, 76 de 96 corridas (18:42):** las 12 combinaciones crecen de 1.6 a 2.2 % al año en promedio de 30 años; la meta es 0.8 a 1.2. La población sube en los primeros 10 a 15 años y después casi no crece. Edgar decidió seguir con el plan: el programa amplía la constante a −9, −10 y −11 donde haga falta. Sin cambios en el simulador.
- **Tesis:** párrafo «Qué se eligió» en la sección «Desgaste acumulado».

### 20270101 Termina la etapa 1 de la recalibración de la bianclada

- **184 corridas (23 combinaciones × 8 semillas, 10,950 días, sin relleno), cero extintas.** El programa agregó las constantes −9, −10 y −11. Carpeta `resultados_simulacion/calibracion_bianclada_20261231`, tabla `calibracion_tabla.md`.
- **Cumple el criterio solo** pendiente 0.5 con constante −10: crecimiento 0.89 % al año desde el día 365 (0.80 desde el día 1), distancia 0.88. Menor distancia: pendiente 0.5 con constante −7 (0.54, crecimiento 2.00 %). Valores vigentes (pendiente 1, constante −6): distancia 0.96, crecimiento 2.58 %.
- **El crecimiento de la tabla se mide desde el día 365.** Las cifras parciales del 31 de diciembre se midieron desde las 100 personas iniciales, por eso son más bajas.
- **Etapa 2 propuesta por el programa:** pendiente 0.5 con constante −9.86, 32 corridas. Espera la decisión de Edgar. Sin cambios en el simulador ni en las líneas base.
