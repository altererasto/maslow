# ============================================================================
# CHANGELOG COMPLETO (reconstrucción v3 por diff, 21 jul 2026)
# ============================================================================
# Historial completo del proyecto reconstruido a partir de las versiones en
# Drive. El bloque HISTORIAL DE CAMBIOS de más abajo detalla FIX-A..W; este
# changelog cubre además toda la genealogía previa (NetLogo, base Python,
# optimizaciones GCP). Pegado por solicitud del autor.
# ----------------------------------------------------------------------------
# # Historial de cambios — Simulador Maslow ABM
# **Versión 3 (reconstrucción por diff completa) — 21 jul 2026**
# Elaborado según `HANDOFF_historial_de_cambios.md`. Sustituye a v1 y v2: incluye simulador Python, NetLogo y analytics reconstruidos por diff.
#
# **Etiquetas:**
# - `[documentado]` — consta en comentarios del código.
# - `[diff]` — reconstruido por comparación estructural entre archivos (funciones/parámetros añadidos o eliminados). Es evidencia directa del *qué*; el *porqué* solo si hay comentario.
# - `[inferido]` — deducción propia; tratar con cautela.
#
# ---
#
# ## 1. Tabla resumen (hitos del simulador Python)
#
# | Fecha | Hito | Titular |
# |---|---|---|
# | 20251112 | Base Python | 1,286 líneas; primera versión Mesa conservada |
# | 20251206 | Kaplan-Meier + amistad NetLogo | Nacen MAX_CONTACTOS y UMBRAL_AMISTAD_NETLOGO (inertes hasta FIX-J) |
# | 20251217 | Menú + diseño experimental | edad_objetivo, desigualdad, variable independiente, trucks/persons |
# | 20251218 | Densidad poblacional | 5 parámetros DENSITY_* |
# | 20260112 | Motor de búsqueda NetLogo | Reemplaza búsquedas simplificadas; regeneración como NetLogo |
# | 20260120-22 | Muerte/reproducción rediseñadas | Diferencia bruta + logística; presión/riesgo acumulados; periodicidad 7 ticks |
# | 20260127 | Arquitectura en cascada | step() jerárquico con _resolver_* (dura 2 días) |
# | 20260129 | Poda + nace Rₘ/Rᵣ | Se elimina la cascada; sistema emergente de riesgo/reproducción |
# | 20260201-06 | Estabilización Rₘ/Rᵣ | Factores, CSV, periodicidad, codificación |
# | 20260210-17 | Protección y amistades iniciales | Protección OR familiar; amistades entre adultos sin hijos; tabla en tiempo real |
# | 20260315-17 | Infraestructura GCP | Buffers de I/O, merge, compatibilidad Mesa 3.x → versión de referencia |
# | 20260706-11 | Optimización y fixes | CG438592/438600, OPT-1..12, BUG-FIX 1-3+B/C, reversión, DISPLAY-FIX, MAX_TICKS |
# | 20260716-19 | FIX-A..U | Refactorización de amistad/contactos, causa raíz "0 amistades", no renovables |
# | 20260721 | Archivo actual | Contiene FIX-N..U (el "20260717" de Drive llega solo hasta FIX-M) |
#
# ---
#
# ## 2. Changelog del simulador (rama Python)
#
# ### 20251112 — base (1,286 líneas, 45 funciones)
# `[diff]` Modelo Mesa con: búsqueda de recursos simplificada por necesidad, muerte por ruleta/probabilidad (MuerteProb), reproducción probabilística, recolección de datos por intervalos. Sin Kaplan-Meier, sin densidad, sin menú.
#
# ### 20251206 (202512062219) — Kaplan-Meier y amistad estilo NetLogo
# - `[diff]` +`_init_km_survival`, `_actualizar_esperanza_vida_dinamica`: supervivencia Kaplan-Meier con probabilidades iniciales para agentes jóvenes.
# - `[diff]` +`_formar_amistades_netlogo`, `_calcular_moda_contactos`; +params `MAX_CONTACTOS`, `UMBRAL_AMISTAD_NETLOGO` — **aquí nacen los dos parámetros que quedarían inertes hasta FIX-J (conexión de parámetros) del 20260716**.
# - `[documentado]` Se retiran `interaccion_frecuencia`/`social_boost`/`umbral_interacciones`: "los quito para modificar la forma de crear amigos".
#
# ### 20251207–20251209 — ajustes menores
# - `[diff]` 20251207: +51 líneas. 20251208: copia idéntica. 20251209: probabilidad de muerte **modificada con factores de familia y amistad** `[documentado]`.
#
# ### 20251210 — normalización por máximos
# - `[diff]` +param `normalizacion_tipo`, +`_safe_max`; método de normalización por máximos y cálculo de máximo de hijos `[documentado]`.
#
# ### 20251211 — dispersión de edad inicial
# - `[diff]` +`get_esperanza_vida_efectiva`, +param `UMBRAL_MUERTES_KAPLAN_MEIER`: esperanza de vida en **dos fases** (calibración inicial → dinámica) `[documentado]`.
#
# ### 20251217 — menú y diseño experimental (+1,023 líneas)
# - `[diff]` +`configurar_simulaciones`, `mostrar_descripcion_parametros`, `obtener_valores_variable_independiente`: **nace el menú interactivo y la variable independiente**.
# - `[diff]` +param `edad_objetivo` y `generar_edades_ajustadas`: edades con promedio exacto `[documentado]`.
# - `[diff]` +`_calcular_desigualdad` (Gini/CV), visitas de parches y top-5, formas trucks/persons.
#
# ### 20251218 — espacio y densidad
# - `[diff]` .py "para añadir espacio": +`registrar_parches_transito_acumulativo` (tránsito cada 30 ticks).
# - `[diff]` .txt (misma fecha): +5 params `DENSITY_*`, +`_aplicar_efectos_densidad`, `_calcular_densidad_local`, `_calcular_estadisticas_densidad`; +`registrar_muerte_detallada_acumulativo`. **Nace la penalización por densidad poblacional.**
#
# ### 20260106–07 — causa de muerte y contadores corregidos
# - `[diff]` +`_morir` con atributo causa de muerte; `registrar_muerte_acumulativo` `[documentado]`.
# - `[documentado]` 0107: vector de edades con cache; corrección de contadores: `*_extraida` solo de parches, `*_recibida` solo de agentes; sin cruzar energía/seguridad.
#
# ### 20260112 (202601121110) — motor de búsqueda NetLogo (+577)
# - `[diff]` −`_buscar_*_simplificado` / +`_motor_busqueda_netlogo`, `_identificar_necesidad_activa`, `_generar_destinos_candidatos`, `_evaluar_destino`, `_seleccionar_mejor_destino`, `_ejecutar_busqueda`.
# - `[documentado]` Regeneración de renovables "como NetLogo: en TODOS los parches cada tick"; inicialización de renovables/no renovables corregida.
#
# ### 20260112 tarde — extinción masiva
# - `[documentado]` Probabilidades tomadas directamente del modelo (reproducción = 1 − p_muerte) → el propio nombre registra el resultado: **extinción masiva**.
# - Variante 2: +`registrar_probabilidades_detalladas_acumulativo`; todos los jóvenes con padre; hermanos para adultos sin hijos; umbral 15 años (5,475 días). El nombre registra el diagnóstico: "no penaliza sin amigos-familia" — **precursor directo del hallazgo FIX-O** `[inferido]`.
#
# ### 20260117–20260122 — rediseño de mortalidad/reproducción
# - 0117: estandarización de factores (media/desviación poblacional) `[documentado]`.
# - 0118: +`_calcular_probabilidad_interaccion` (ritmos sociales, frecuencias individualizadas).
# - 0119: `[documentado]` "CAMBIO CRÍTICO NETLOGO": eliminar umbrales elevados y restricciones agregadas a reproducción; usar `energiaminima` directamente.
# - 0120 2124: `[documentado]` **fórmula de muerte por diferencia bruta + transformación logística** (6 factores protectores, 2 de riesgo) — reemplaza la fórmula multiplicativa.
# - 0121: nacimientos_30ticks; **reproducción con periodicidad fija cada 7 ticks (offset 3)** — primer uso del ciclo semanal.
# - 0121 2006: `[documentado]` **presión acumulada (reproducción) y riesgo acumulado (muerte)** reemplazan el sorteo Bernoulli puntual; probabilidad mínima 1%.
# - 0122 1600: `[documentado]` se eliminan las interacciones sociales artificiales; contactos con duplicados; **umbrales de amistad reducidos a 10 contactos / 5 interacciones "para formación realista"** — origen del 10/5 que FIX-M eliminaría en julio; prioridad familiar para <15 años.
# - 0122 1831: reproducción ANTES de mortalidad; asignación familiar bidireccional; jerarquía estricta de necesidades; crecimiento condicional de umbrales.
#
# ### 20260127–28 — arquitectura en cascada (vida corta)
# - 0127 0852 (+513): `[diff]` step() reestructurado: `_evaluar_necesidades_en_cascada` + `_resolver_energia/seguridad/social/estima` + `_acciones_secundarias`.
# - 0127 1903: `[documentado]` **hazard acumulado con evaluación cada 7 ticks** para muerte y reproducción; biología siempre se ejecuta.
# - 0128: extracción de renovables/no renovables "como NetLogo"; hazard acumulado solo cada 7 ticks; **dividir por 52 → probabilidad semanal**.
#
# ### 20260129 — poda mayor y nacimiento de Rₘ/Rᵣ
# - 1403: +normalización por percentiles (opción 3) y mapeo por cuantiles.
# - 1910 (−481): `[documentado]` comentarios "20260129 se elimina X": cae TODA la arquitectura en cascada (`_resolver_*`, `_acciones_secundarias`, `search_and_consume`, caches de destino, `_check_and_add_friend`…). **La eliminación de los caches de destino es donde se pierde la persistencia de destino del NetLogo — restituida 6 meses después por FIX-T (persistencia de destino)** `[inferido]`.
# - 2355 (+1,893): `[diff]` **nace el sistema emergente Rₘ/Rᵣ**: `_calcular_R`, `norm`, referencia fija (`_crear_referencia_fija`), `_verificar_sistema_amistades`; param `density_threshold` (minúsculas) reemplaza `DENSITY_THRESHOLD` — el origen del getattr fallido que DISPLAY-FIX (a) corregiría `[inferido]`.
# - `[documentado]` (citado por FIX-O): el 2026-01-30 queda registrado por primera vez el problema "Amigos_Count = 0".
#
# ### 20260201–20260206 — estabilización de Rₘ/Rᵣ
# - 0201 0917: contadores de intercambio; inicialización robusta de atributos.
# - 0201 1931: `[documentado]` "Amigos_Count: contar solo amigos vivos" (III.1) — primer intento sobre el "0 amistades"; columnas de factores Rₘ/Rᵣ (III.3/III.4); Rᵣ para toda la población; se eliminan checkpoints/referencias individuales, `_actualizar_esperanza_vida_dinamica`, `calcular_moda`, `_mapeo_cuantiles_probabilidad`.
# - 0201 2148: claves "Rm"/"Rr" sin subíndices Unicode (problemas de codificación); signos de factores corregidos.
# - 0202: periodicidad de registro 30 → 7 ticks; **agentes primero, reporte después**.
# - 0203: `norm()` con déficits de toda la población; Rₘ/Rᵣ sin recorte a 0 (negativos permitidos).
# - 0204–0206: tick correcto del cálculo (correcciones sucesivas hasta "current_tick % 7 == 0 DEFINITIVA"); `_calcular_probabilidad_reproduccion_netlogo`; `_registrar_factores_a_csv`; recálculo forzado si factores vacíos.
#
# ### 20260209–20260217 — protección, amistades iniciales, tabla en vivo
# - 0209: reespecificación de factores: 5 de riesgo / 5 protectores; edad óptima 25 años como distancia `[documentado]`.
# - 0210 (+982): `[diff]` +`_esta_protegido_de_muerte`, `_contar_familia_viva`, `_asignar_amistades_aleatorias` — **protección OR familiar/amistad portada del NetLogo "filtros duros contra muerte" (20260212)**; réplica exacta NetLogo `[documentado]`; autorrealización actualizada cada tick.
# - 0216 2211 (+1,182; editado hasta el 17 feb): `[diff]` −`_asignar_amistades_aleatorias` / +`_asignar_amistades_entre_adultos_sin_hijos`; `[documentado]` 202602170904 se desactiva `_update_satisfactores` (decaimiento de SelfAct); 202602171900 tabla en tiempo real a CSV (3 bloques); distribución equitativa de renovables; capacidad máxima de regeneración; −`_find_best_renewable_patch`.
#
# ### 20260315–17 — infraestructura para GCP
# - 0315: `[diff]` +buffers de I/O (`_buf_fila`, `flush_io_buffers`), `merge_sim_files`, `_ejecutar_una_simulacion`, registro de parámetros; `[documentado]` "NO modifica lógica medular".
# - 0317: `[documentado]` compatibilidad Mesa 2.x/3.x: clase `RandomActivation` propia con `_get_agent_by_id`, `_next_id`, `add`, `remove` (Mesa 3 eliminó `next_id` y `find_empty`). **Versión de referencia GCP.**
#
# ### jul 2026 — ya detallado en v1 (`[documentado]`), con precisiones del diff:
# - 0706: +`_escribir_metadatos_csv`; integra CG438592 (cache de posiciones por lote).
# - 0707: OPT-1..12 (+`_calcular_Rm_Rr_todos`, `_calcular_densidades_todos`, `norm_vec`).
# - 0708 y 0708(1): BUG-FIX (1); luego (2), (3) y **BUG-FIX-B** (vectores compartidos vía initializer del pool, +`_pool_initializer`) — B no estaba en el encabezado del 20260721.
# - 0709: **BUG-FIX-C** (alinear f_edad de OPT-1 con la fórmula original) — tampoco en el encabezado.
# - 0710 y 0710 1625: reversión OPT-1/6/8 escrita en código + DISPLAY-FIX a-c.
# - 0711: +param `MAX_TICKS`.
# - 0716 (4 archivos): base = FIX-A1..A4 (registro de amistades iniciales), B (top-5), C/D (MAX_TICKS efectivo), E (merge), I (co-presencia), J (conectar parámetros inertes); (1) = FIX-K1..K9 (contacto exige actividad); (2) = FIX-L1..L4 (episodio de encuentro); (3) = FIX-L5 (retirar `_add_contacto` residual).
# - 0717 (Drive): FIX-M (umbral emergente por percentil): +`_actualizar_umbral_amistad`, +params `UMBRAL_AMISTAD_TIPO/PERCENTIL/MINIMO`. **El archivo de Drive termina aquí.**
# - 0721 (actual, +794 vs 0717): `[diff]` contiene FIX-N (diagnóstico de rechazos) a FIX-U (transmutación condicionada): +`_actualizar_cupos_amistad`, `_cupo_de_agente`, `_decil_de_contactos`, `_depurar_amistades_inactivas`, `_disolver_amistad`, `_en_periodo_gracia` (FIX-Q/R: olvido y cupo Dunbar), `_destino_sigue_valido` (FIX-T: persistencia de destino); +8 params `AMISTAD_*`/`CUPO_*`. **Resuelto el misterio de los 47 KB: el "20260717" de Drive no incluye FIX-N..U; conviene respaldar el 20260721 en Drive.**
#
# ---
#
# ## 3. Changelog del analytics (reconstrucción por diff)
#
# ### 202512041549 — `MaslowAnalytics - anterior.py` (base: 3,576 líneas, 54 funciones)
# `[diff]` Programa con menú: estadísticas, esperanza de vida, correlaciones, validación demográfica (datos censales), Gompertz, análisis de redes y fragilidad.
#
# ### 20251205 — "quitar duplicados en la tabla" (−673 líneas netas)
# - `[diff]` Esperanza de vida rehecha **por simulación** (+`_calcular_esperanza_vida_por_simulacion`, gráfica y exportación por simulación); +`_run_estadisticas_completas_unica_tabla` y `_generar_tabla_opcion2_con_validacion` — **tabla única sin duplicados** (el titular del nombre).
#
# ### 20251211 — "leer todos los formatos de archivo"
# - `[diff]` +`_show_main_menu`; lectura multi-formato (titular del nombre).
#
# ### 20251218 — "para añadir normalizacion" (etapa previa)
# - `[diff]` Detección de campos nuevos (`_detectar_nuevos_campos`, `_analizar_variabilidad_campo`, `_filtrar_campos_relevantes`); `[documentado]` corrección crítica de la **clave de unión** (`Simulación_Original`, identificador Inicio-ID).
#
# ### 20251218 — `MaslowAnalytics.py` (culminación de la línea: 4,008 líneas)
# - `[diff]` +normalización de variables completa (`_run_normalizacion_variables`, fórmulas, tabla y gráficas normalizadas, detección de variable independiente).
# - `[documentado]` Backend matplotlib **TkAgg → Agg** y `plt.show()` → `savefig` (operación sin pantalla; preparación para servidor `[inferido]`).
#
# ### feb 2026 — `analisis_maslow.py`: reescritura total (4,008 → 1,865 líneas)
# - `[diff]` Se abandona la arquitectura de clase+menú y se reescribe como **pipeline de ~21 análisis de hipótesis específicas**: amigos-longevidad, corredor de tránsito, agotamiento de no renovables, **Gini como predictor de extinción**, KillSwitch, disociación Gini-CV, Lotka-Volterra, linajes fértiles/extintos, mortalidad neonatal, densidad-nacimientos, diversidad de roles… **Aquí nace la numeración P1..P17.**
#
# ### 20260228 — `maslow_analytics_integrado.py`: la fusión (1,865 → 2,680)
# - `[diff]` Recupera de la línea MaslowAnalytics la infraestructura (carga robusta `_leer_csv_robusto`/encoding, normalización, Gompertz, validación demográfica, redes, grupos etarios) y la integra con los P1..P17 → **nace el "integrado"**.
# - `[documentado]` Encabezados basados en `202602162211_MaslowSimulacion.py` — el analytics se versiona siguiendo al simulador.
#
# ### 20260315 (comentarios 202603150008, archivo 20260320)
# - `[documentado]` Correcciones de columnas: `muertes_ACUMULADO`, exclusivas de `tabla_tiempo_real`, **COLUMN_MAPPING `tick`→`Tick`** (primer tratamiento del problema que FIX-F —mapeo tick→Tick— reabriría en julio), `Nacimientos_30ticks` solo si no existe; encabezados basados en `20260317`.
# - `[diff]` 20260320(1): copia idéntica.
#
# ### "20260524" (≈ 24 mar 2026; fecha del nombre errónea)
# - `[diff]` +`_leer_y_concatenar` (consolidación de lectura). El diff lo ubica entre el 0320 y el 0326, confirmando el error de tipeo por 20260324 `[inferido]`.
#
# ### 20260326 — CG438590
# - `[documentado]` **Grafo de red familiar y amistad por simulación** (`grafico_red_familiar_por_sim`), **tasas demográficas acumuladas** (`calcular_tasas_demograficas`), +`_cargar_individuales`.
#
# ### 20260411 — ajuste menor (+36 líneas) `[diff]`
#
# ### 20260706 — integra CG438592 (20260413)
# - `[documentado]` Helpers globales (`_caption`, `_leer_csv_con_meta`, `_n_sims`, `_vlines_fin_sims`): captions con N de simulaciones, líneas verticales de fin de simulación, `MultiGraph` (no sobrescribir aristas duplicadas), `comment='#'` para metadatos, `Energia_Promedio` añadida, parches R/N marcados, ecuación Gompertz completa.
#
# ### 20260707 — CG438600
# - `[documentado]` Compatibilidad con OPT-1..12: "no requiere otros cambios: el analytics lee CSVs, no objetos del simulador".
#
# ### 20260713
# - `[documentado]` **Confirmado en código**: `cargar_datos()` normaliza `Simulacion_ID` a string en todos los DataFrames (resolvía el merge Modo A int64 vs Modo B object).
#
# ### 20260715 y copias (1)(2)(3)
# - Base: `[documentado]` **MODO DE ANÁLISIS** (selección inicial entre análisis) + `_ejecutar_merge_interactivo`.
# - (1): `[documentado]` FIX de gráficas: ejes al rango real (evita compresión al centro), leyenda de colores en ambos ejes, filtrar a variables resultantes, columna de energía con múltiples nombres.
# - (2): micro-ajuste (4 líneas) `[diff]`. (3): FIX crear directorio al momento de guardar.
# - **Corrección a la v1:** las copias (1)(2)(3) NO corresponden a FIX-F/G/H — son fixes de gráficas del 15 jul. ⚠️ **FIX-F (mapeo tick→Tick), FIX-G (criterio de extinción) y FIX-H (P8 amistades iniciales/emergentes), del 20260716, no están en NINGUNA versión de Drive**: la versión del analytics que los contiene solo existe localmente.
#
# ---
#
# ## 4. Línea de tiempo NetLogo (reconstrucción por diff estructural)
#
# Cambios estructurales verificados por comparación de procedimientos/variables/widgets (`[diff]`); el titular del nombre de archivo se confirma o corrige.
#
# **Génesis (feb–mar 2025):**
# - 20250221 — base: 370 líneas; búsqueda por necesidad (buscar-energy/security/social/esteem), donar-social, clase socioeconómica, check-mortality, natalidad.
# - 20250223 — `[diff]` +`elige-destino-energia/seguridad`: **primera aparición de destinos persistentes por necesidad** (la semilla de FIX-T, persistencia de destino).
# - 20250225 — edades aleatorias, grupos poblacionales 0-14/15-64/65+, autorrealización, max-crías.
# - 20250228 — distribución de recursos aleatoria/concentrada; aplicar-muertes; grado de realización.
# - 20250301 — natalidad con datos reales (datosmacro.expansion.com `[documentado]` en comentario); +`intercambiar-energia-por-seguridad`: **primer trueque E→S** (la semilla de FIX-U, transmutación condicionada); donadoras.
# - 20250302 — +`interactuar` y `calcular-moda`: **nace la amistad por contactos/moda**; radio de búsqueda.
# - 20250304–0305 — familia (padre/hijos/hermanos); factor de incremento relacional; widgets por estrato; vaivén de reversión (0305 1111 quita, 0305 1654 restaura) `[diff]`.
# - 20250307 — visualización: formas person/truck, colores de parches, totales extraído/recibido.
#
# **Instrumentación (mar–abr 2025):**
# - 20250323–0328 — MaxCrias, TrazoParches, registro tiempo-en-parche.
# - 20250409 — **poda mayor (1,651 → 873 líneas de código)** `[diff]`: limpieza de comentarios-basura en globals; top-5 de parches visitados; widgets NeedsGrowthFactor y disminucion.
# - 20250411 — +`umbral-energia/estima/seguridad/social`: **nacen los umbrales por necesidad**.
# - 20250412–0413 — registrar-datos, entropía, **fractalidad (box-count)**.
# - 20250414–0421 — KillSwitch; `amigos` como variable de tortuga; ReproduccionSexual; TortugasConcentradas; registro de intercambios y `registrar-relacion` (red a archivo).
#
# **Demografía probabilística (may 2025):**
# - 20250501–0503 — natalidad/esperanza unificadas ↔ por estrato (alternancia) `[diff]`; **nacimientos y muertes probabilísticos**.
# - 20250505 — **Kaplan–Meier** (`init-km-survival`, `update-km-curve`, death-times, birth-week) + factor de edad; gestación de 9 meses.
# - 20250507 — búsqueda creciente (umbral personal por necesidad); **eliminar inmortalidad** (SDVida, prob-ruleta, MuerteNormal); tortugas nacen con edades bajo esperanza de vida.
# - 20250511–0512 — LimitCrias; crías dependientes; **velocidad ajustada por edad**; donar-satisfactor (aparece y se retira).
#
# **Economía de intercambio (may 2025):**
# - 20250515 — intercambio de satisfactores generalizado; **motor de probabilidad de muerte/reproducción por tortuga**; `procesar-intercambio` único ↔ funciones separadas (alternancia); AutoReinicio; padre2 (reproducción sexual).
# - 20250523–0525 — registro de cambios de energía; intercambio proporcional; **hijos no pagan**; costo de intercambio creciente; evaluación de costo de obtención (`calcular-costo-destino`, `elegir-mejor-destino`); **trueque solo al agotarse recursos** (precursor directo de FIX-U).
#
# **Consolidación (jun 2025):**
# - 20250616–0619 — crías buscan en familia; ajustes de autorrealización (−`buscar-autorealizacion`); reproducción cada 30 días vs proporcional a satisfactores (dos experimentos el mismo día); corrección de inconsistencias; **Conservación de destino** (−`friends` `[diff]`; precursor de FIX-T); "que se muevan".
#
# **Mecanismos finales (sep 2025–feb 2026):**
# - 20250920–0921 — esperanza de vida dinámica (primer-muerto-tick); factor de crías corregido.
# - 20250929 — **densidades absoluta y relativa** (`calcular-densidades`) — precursor del sistema DENSITY_* del Python; consumo energético por extracción.
# - 20251009 — trueque energético creciente con el tiempo.
# - 20251013 — **dos enfoques de amistad el mismo día** `[diff]`: por encuentro recurrente (evaluar-amistades/limpiar-contactos) vs por frecuencia de interacción (regresa interactuar+moda). Gana el segundo — y en jul 2026, FIX-L (contacto por episodio) redescubre el enfoque por episodio de encuentro descartado aquí `[inferido]`.
# - 20251014 1921 — **Autorrealización binaria** (+`actualizar-autorealizacion-binaria`, se eliminan las versiones graduales). **Es el "NetLogo original" que cita FIX-T.**
# - 20251106–1109 — amigos por frecuencia; probabilidades no acotadas ni escaladas.
# - 20260212 — umbrales crecientes/distribución de recursos; **filtros duros contra muerte** (+`esta-protegido-de-muerte?`, `is-alive?`): **origen de la protección OR familiar portada al Python el 20260210**. Última versión NetLogo de trabajo.
# - 20260713 — `MaslowABM.nlogo`: traducción fiel Python→NetLogo para visualización; fuera de la línea evolutiva `[documentado en sesiones]`.
#
# **Relación entre ramas:** NetLogo es el ancestro real (feb 2025 → feb 2026); Python arranca el 20251112 y ambas coexisten ~3 meses. Tres mecanismos nacieron en NetLogo, se perdieron en la traducción y fueron restituidos en jul 2026: persistencia de destino (20250223/20250618 → FIX-T), trueque al agotarse recursos (20250525 → FIX-U) y protección familiar (20260212 → 20260210 Python, reparada por FIX-O).
#
# ---
#
# ## 5. Pendiente
#
# 1. **Respaldar en Drive las versiones locales más recientes:** el simulador `20260721` (el "20260717" de Drive no incluye FIX-N..U) y el analytics con FIX-F/G/H (Drive termina en el 20260715 (3), previo a esos fixes).
# 2. Decidir si estos changelogs se fusionan en el encabezado de cada programa o se mantienen como documento aparte.
#
# ============================================================================
# FIN DEL CHANGELOG v3
# ============================================================================

# ============================================================================
# CONTROL DE CAMBIOS 20261002 -- 20261004: MERCADO DE SEGURIDAD ENTRE AGENTES
# ----------------------------------------------------------------------------
# Esta versión (20261002) parte de 20260729_MaslowSimulacion_optimizado.py, con
# la que se hicieron las 180 corridas del OFAT del 19 ago 2026. Esas corridas
# tienen la seguridad entre agentes MAL programada (ver abajo) y deben
# repetirse con esta versión. Registro completo en changelog_maslow_v3.md
# (sección 20261002-04).
#
# DIAGNÓSTICO (2 oct 2026, verificado con corridas de control con
# TRANSMUTATION_SWITCH=False: la seguridad promedio pasa de 5e8-2.6e10 a ~22):
#   1. el precio se usaba al revés (seguridad = energía × precio; debía ser
#      energía ÷ precio): un precio alto daba MÁS seguridad por la misma
#      energía, al revés de la escasez;
#   2. el vendedor perdía max(0, S - comprada) mientras el comprador recibía
#      la cantidad completa: la diferencia se creaba de la nada;
#   3. el precio subía ×(1+≤0.5) por cada venta ganada (tope 1e12), lo que
#      realimentaba el error 1 hasta 1e9-1e11 (118 de 180 simulaciones);
#   4. el piso del precio estaba invertido (seguridad ÷ energía; debe ser
#      energía ÷ seguridad, precio en energía por unidad de seguridad).
#
# CAMBIOS (decididos con el usuario, 2-4 oct 2026):
#   - Términos: COMPRADOR (self en interact()) busca seguridad y paga con
#     ENERGÍA (la moneda); VENDEDOR (vecino) entrega seguridad y cobra.
#     Precio p = energía por unidad de seguridad. Transacción de q unidades:
#     E = p × q. El comprador paga E y recibe q; el vendedor entrega q.
#   - TRANSMUTACIÓN del vendedor ("guardaespaldas"): de la energía E que
#     cobra, la fracción f = TRANSMUTACION_FRACCION_VENDEDOR (0.5, nuevo
#     parámetro) se transmuta en seguridad propia 1:1 y el resto se queda como
#     energía. Razón de 0.5: una persona promedio dedica ~la mitad de su día al
#     trabajo (jornada + traslado); el vendedor dedica esa mitad a proporcionar
#     seguridad en vez de recolectar energía. Declarado como parámetro, sin
#     barrido de sensibilidad (decisión del usuario). Efecto neto del vendedor:
#     q×(f×p - 1) de seguridad; seguridad creada = f×E, energía que desaparece
#     = f×E (acotada por la energía que gastan los compradores).
#   - SIN comisión en el intercambio entre agentes (el ×0.1 que había se
#     declaró error el 8 ago 2026: no tenía origen en el NetLogo).
#   - Seguridad VENDIBLE (una sola medida de excedente): con KillSwitch
#     activo, toda la seguridad del agente; con KillSwitch apagado, solo la que
#     tiene por encima de su umbral personal de seguridad
#     (`_security_vendible()`; sustituye los tres criterios anteriores).
#   - La cantidad q ya no depende del déficit de energía del vendedor (antes
#     se reutilizaba el tope de la donación de energía, que dejaba el trato en
#     ~0). 20261004 (tarde, petición del usuario): SIN tope fijo de
#     `energiaminima` -- el comprador paga tanta energía como la seguridad que
#     requiere (`_security_requerida`: lo que le falta para su umbral personal
#     de seguridad) y haya disponible en el mercado (seguridad vendible del
#     vendedor), de su excedente de energía sobre su umbral personal.
#   - Al cambiar de era TODOS los agentes ponen a la venta su seguridad al
#     precio promedio de los parches (ponderado por lo que les queda).
#   - El comprador evalúa los parches no renovables con el costo de extracción
#     de la era ACTUAL de cada parche (`_unidades_security_parche`): nivel 0
#     gratis (se prefiere); nivel k>=1: 10**k de energía por unidad + comisión
#     `disminucion`. La extracción puede ser PARCIAL (antes todo o nada).
#   - 20261004 (tarde, petición del usuario): las compraventas entre agentes
#     son en unidades ENTERAS de seguridad (`_q_entera_compra`; antes
#     cantidades continuas, miles de ventas de 0.05-0.2) y el precio de venta
#     NUNCA baja del precio del PRIMER cambio de era (nivel 0 -> 1;
#     `_precio_inicio_era`: costo promedio de los parches, ponderado por lo
#     que les queda a los parches, fijado una sola vez); antes un vendedor sin
#     excedente de energía caía a ~1e-6. (4 oct: primera versión con el piso
#     de la era vigente; 5 oct: el usuario eligió el del primer cambio.)
#   - 20261005 (petición del usuario): el NIVEL 0 de los parches TAMBIÉN cuesta
#     (10**0 = 1 de energía por unidad + el gasto fijo `disminucion`); antes era
#     gratis (decisión del 10 ago 2026). El tope por necesidad solo aplica
#     desde el nivel 1. Lo que antes se llamaba "comisión fija" (`disminucion`,
#     0.05) es un GASTO, no una comisión: no se transfiere a nadie.
#   - 20261005 (hallazgo del diagnóstico): el precio de un vendedor solo se
#     ajusta (sube/baja) cuando quien lo evalúa PUEDE transar
#     (`_puede_transar`, la misma condición que interact()); antes también lo
#     movían los menores de 12 con padre vivo (92-99.8% de las selecciones),
#     que no compran, y esas "victorias" inflaban el precio de los padres.
#   - 20261005 (petición del usuario): (a) la extracción de parches también es en
#     unidades ENTERAS ("siempre enteros"); (b) al TRANSFERIR energía o seguridad
#     entre agentes, por cualquier modalidad (donación de energía, regalo de
#     seguridad a un menor, compraventa), el RECEPTOR paga el gasto fijo
#     `disminucion` (0.05 de energía; `_pagar_gasto_recepcion`; en la compraventa
#     pagan ambos). Es un gasto, no una comisión: no se transfiere a nadie y
#     queda registrado en `cambios_energia` (destino "gasto_recepcion").
#   - 20261005 (petición del usuario) AHORRO DIRIGIDO, regla individual
#     (`_meta_energia_ahorro`, en `_identificar_necesidad_activa`): un agente que
#     puede transar y cuya energía no alcanza para pagar ni UNA unidad de
#     seguridad en la fuente más barata (parche o vendedor) sigue con la
#     necesidad de ENERGÍA activa hasta poder pagarla. Además, si ningún
#     destino da una unidad de seguridad, no se elige ninguno (antes el agente
#     se quedaba persiguiendo para siempre un parche que no podía pagar: se
#     detectó al volver enteras las cantidades, las ventas cayeron de 128-396 a 0-5).
#   - 20261005 (petición del usuario) MENORES: un menor de 12 años NO compra (solo
#     compra quien tiene 12 o más: `_puede_transar`); recibe la seguridad como
#     REGALO al llegar a un familiar/conocido (`_recibir_regalo_security`) y la
#     sigue BUSCANDO (cascada de menores). Se detectó al comparar con las 180
#     corridas originales: con las cantidades enteras y el costo en energía, los
#     viajes de menores hacia vendedores cayeron de 2,376-16,867 a 12-348
#     (evaluaban a sus familiares como si fueran a COMPRARLES, con su propia
#     energía, y salían con beneficio 0). Además, el precio de venta se ajusta
#     solo para los 3 FINALISTAS de la evaluación, no para todos los candidatos.
#   - 20261006 (decisiones del usuario): (a) el vendedor PRODUCE lo que entrega,
#     gastando el COSTO DEL SISTEMA por unidad (costo promedio de los parches,
#     ponderado por lo que les queda a los parches); se queda con el resto de lo
#     cobrado; su seguridad no baja. Se ELIMINA el parámetro
#     TRANSMUTACION_FRACCION_VENDEDOR (el 0.5 de la "media jornada" se omite);
#     (b) el PISO del precio es el costo del sistema vigente (se mueve con él), en
#     lugar del piso por excedente del agente y del precio del primer cambio de era;
#     (c) el precio se ajusta de nuevo para TODOS los candidatos-agente (se revierte
#     "solo los 3 finalistas"); (d) CORRECCIÓN de los destinos-agente persistentes
#     (`_destino_sigue_valido`): válido mientras viva y tenga algo que dar; (e) los
#     menores reciben REGALO de energía al llegar a un familiar y ya no pierden
#     Social/Estima por el filtro de interact() (5,292 viajes de estima de menores
#     con padre vivo, 3 con ganancia); (f) parámetro de prueba
#     ESCALA_CONSUMO_PIRAMIDE (1.0 = vigente) para medir las consecuencias de escalar
#     el consumo de seguridad/social/estima 10 veces (proporción de la pirámide).
#   - 20261006 (noche, decisiones del usuario): (g) PROPORCIÓN DE LA PIRÁMIDE: el
#     parámetro ESCALA_CONSUMO_PIRAMIDE = 10 multiplica el consumo metabólico y el
#     costo de movimiento de seguridad/social/estima (0.04/0.03/0.02 por día con la
#     energía en 0.05); los recursos de los parches y las dotes NO se escalaron; (h) la
#     meta del ahorro dirigido cubre TODAS las unidades de seguridad que el agente
#     requiere (antes una).
#   - 20261006 (noche, decisión del usuario): el COSTO DEL SISTEMA es el costo por unidad del
#     parche con recurso de COSTO MÁS BAJO en ese momento (`_costo_sistema`, un tick de
#     rezago), no el promedio ponderado: lo usan la producción del vendedor, el piso del
#     precio, el precio de arranque en cada cambio de era y el precio efectivo. El promedio
#     ponderado (`_precio_promedio_parches`) queda solo como registro (Precio_parches).
#   - 20261007 (decisión del usuario): los RENOVABLES ESCALAN CON LA ERA: la capacidad de cada
#     parche renovable y su reposición diaria se multiplican por 10^k (k = era general =
#     `_ultimo_piso_nivel_no_renovable`; parámetro ESCALA_RENOVABLES_POR_ERA); el costo de
#     extraer renovables no cambia.
#   - 20261007 (decisión del usuario): la meta del ahorro dirigido vuelve a ser UNA unidad (el
#     6 oct era todas las que requiere): con "todas", 87-100% de los adultos quedaban con la energía
#     como necesidad activa desde el día 1,000 aunque tuvieran 360-800 de energía.
#   - 20261007 (decisiones del usuario): (a) LA ESTIMA SUBE AL CRUZAR UN UMBRAL: cuando un agente de
#     cualquier edad pasa de estar por debajo a estar por encima de su umbral personal de energía,
#     seguridad o social, su estima sube lo que baja por metabolismo en `ESTIMA_DIAS_POR_CRUCE_UMBRAL`
#     días (0.02 por día). Primero 1 día (0.02); la noche del 7 oct el usuario eligió 30 ("un buen
#     mes" = 0.6 por cruce) tras medir que la mediana entre cruces seguidos del mismo agente es de
#     18-29 días (`resultados_simulacion/20261007_diag_red`); antes, 0.1 × el umbral cruzado;
#     `_estima_por_cruce_umbral`). (Se probó y se REVIRTIÓ una regla de "solo los de 12 años o más
#     donan a menores": no la pidió el usuario -- su mensaje era una pregunta --; el usuario la DESCARTÓ
#     definitivamente el 7 oct (noche); el filtro de donantes sigue sin límite de edad. NOTA: las muertes de menores de E1 s20260730 pasaron de 23 a 77-94 con CUALQUIERA de los dos
#     cambios por separado, así que no se pueden atribuir a una regla: cualquier cambio altera la
#     secuencia aleatoria y esa semilla es muy sensible.)
#   - 20261007 (noche; decidido con el usuario) NUEVOS REGISTROS DE SOLO ESCRITURA (no usan números
#     aleatorios ni alteran el estado): `regalos_menores_S*.csv` (una fila por donación recibida por un
#     menor: donante, receptor, tipo E/S y camino, cantidad, factor de vínculo, si eran amigos, edades,
#     si el receptor es huérfano; se escribe desde `_bonificar_donador_por_menor`),
#     `cruces_umbral_S*.csv` (una fila por cruce de umbral que da bono de estima: agente, edad,
#     necesidad, bono) y `censo_final_S*.csv` (al terminar: una fila por agente vivo con su edad;
#     junto con `muertes_S*.csv` permite reconstruir los días vividos de todos los agentes). Los tres
#     entran en `merge_sim_files`. Las amistades se reconstruyen de `relaciones_S*.csv` (altas y
#     bajas con su tick). Objetivo: vigilar en las simulaciones definitivas la red de ayuda entre
#     menores, la frecuencia de cruces y la mortalidad infantil. Verificado: con la misma semilla y
#     el mismo parámetro, los resultados son idénticos con y sin los registros (ver changelog).
#   - 20261008 (decidido con el usuario) BONO DE ESTIMA ADAPTATIVO POR GRUPO: el bono por cruce de umbral
#     deja de ser una constante (30 días) y pasa a ser, en el instante de cada cruce, la frecuencia
#     acumulada de la corrida del GRUPO del agente: agente-días vividos por el grupo / cruces del grupo
#     (incluido el actual) = "cada cuántos días cruza un umbral, en promedio, un agente de su grupo", ×
#     0.02 de desgaste diario de estima. Dos grupos: menores de 12 años y adultos. Mientras el grupo no
#     tiene cruce previo se usa la cuenta conjunta. ESTIMA_BONO_ADAPTATIVO=False usa el valor fijo
#     ESTIMA_DIAS_POR_CRUCE_UMBRAL. Sin ventana ni mínimo (una primera versión con ventana de 365 días,
#     recálculo cada 30 y mínimo de 30 cruces se descartó: la frecuencia de cruces no es constante, más
#     de la mitad ocurren en los 2 primeros años, y el valor se disparaba a 30-54 y se congelaba). El
#     archivo `cruces_umbral_S*.csv` trae el bono, la base y d de cada cruce. Sin números aleatorios.
#     El bono nunca resta; el desgaste lo causa el metabolismo.
#   - 20261008 (decidido con el usuario) EXTRACCIÓN COOPERATIVA ("trabajo en equipo"): lo que cada agente
#     extrae de un parche (renovable o no renovable) se multiplica por el número de agentes que
#     extraen de ESE parche el MISMO día, sin aumentar el costo. Se liquida al final del día
#     (`_liquidar_extraccion_cooperativa`): cada agente extrae su base como antes y, en cada parche con
#     n >= 2 extractores, recibe (n-1) veces su base adicional, limitado a lo que queda en el parche
#     (si no alcanza se reparte en proporción; en no renovables, unidades enteras). El parche pierde lo
#     que ganan los agentes; un no renovable que llega a 0 se rellena y sube de nivel. Que el parche se
#     agote de golpe por sobreexplotación es una consecuencia, no un defecto (usuario). EXTRACCION_COOPERATIVA
#     =False la apaga. Registro `extraccion_cooperativa_S*.csv` y campos `coop_*` en el resumen. Sin
#     números aleatorios.
#   - 20261008 (decidido con el usuario) UNIDADES ENTERAS EN RENOVABLES: toda extracción de un parche
#     (renovable o no renovable, base o adicional de la cooperación) es en unidades enteras
#     (`_extraer_renovable` trunca a entero lo que extrae, nivel 0 y paquetes). En las corridas de prueba
#     las cantidades ya salían enteras (el stock de los parches es entero): el cambio solo lo
#     garantiza en lo que extrae cada agente. Lo que sí cambió son los repartos adicionales de la cooperación cuando el parche no alcanzaba (antes fraccionarios, ahora enteros): la primera diferencia entre la corrida previa y la nueva aparece justo en uno de esos repartos (E1 s20260730, día 580, 50 unidades repartidas contra 48) y desde ahí las corridas divergen (población final de E1: 171 -> 140).
#   - 20261009: el bono al donador (Social y Estima por donar a un menor de 12 años; incentivo diseñado el 13
#     ago 2026) queda TAL COMO ESTABA, sin interruptor (se programó un interruptor `BONO_DONADOR_MENORES` para
#     un experimento "con y sin bono" y el usuario lo retiró). Solo se agregaron al resumen los totales
#     `donador_bono_eventos_total` y `donador_bono_cantidad_total` (solo escritura).
#   - 20261010 (decidido con el usuario) DISEÑO DE PARCHES Y TECNOLOGÍA (documento
#     docs/Diseno_Parches_Naturaleza_Tecnologia_20261009.md): (a) `FACTOR_EMERGENTE`: un solo factor F para
#     el costo de la seguridad y la tecnología, con la ecuación en diferencias F[t+1] = F[t]·(1 + γ[t]),
#     γ[t] = X_nr[t]/S0; el costo de un parche vale C0·F(día en que llegó a su nivel); nivel tecnológico
#     individual por agente (propia extracción; herencia al hijo nacido después; regalo y comercio después
#     de la adopción) y T = energía por unidad de renovable; (b) `REPOSICION_LOGISTICA`: S[t+1] = S + r0·S·
#     (1 − S/K) − X con r0 = 4·g/K, piso de 1 unidad, capacidad y reposición CONSTANTES
#     (ESCALA_RENOVABLES_POR_ERA = 1); (c) `PAQUETES_RENOVABLES` = False (los paquetes k! se retiran);
#     (d) `METABOLISMO_CRECE`: m ×(1 + NeedsGrowthFactor) en cada cruce hacia arriba de cualquier umbral.
#     Registros nuevos: `factor_tecnologico`, `adopciones_tecnologia`, `agentes_por_nivel`, `agentes_foto`
#     y `capacidad_carga` (capacidad de carga teórica N* = P·g·T/(m + c·d_s) frente a lo observado). Con los
#     cuatro interruptores en False y ESCALA_RENOVABLES_POR_ERA = 10 se reproduce el código anterior.
#   - 20261015 (2/2, petición del usuario) DENSIDAD_UMBRAL_DINAMICO: el umbral fijo de 0.25 agentes/celda NO se deduce del Sphere
#     Handbook (3.5 m2 por persona de área cubierta; 45 m2 por persona en la planeación de un campamento; con celdas de 4 m2 serían
#     1.14 y 0.09 agentes/celda, no 0.25). Ahora, con el interruptor en True, el umbral es RELATIVO: media + 1 desviación estándar
#     de la densidad local de TODOS los parches (las 900 celdas, con el mismo radio y la misma área que usa cada agente), recalculado
#     cada día al empezar. Las penalizaciones (Security/Social) y el frenado de velocidad se activan cuando la densidad local del
#     agente (la de su parche actual y su vecindad de radio DENSITY_RADIUS) es mayor que ese umbral. Nuevo registro
#     `densidad_umbral_S*.csv` (cada 10 días). Con False se reproduce el umbral fijo `density_threshold`.
#   - 20261015 (petición del usuario; archivo nuevo `20261015_MaslowSimulacion_optimizado.py`, parte de 20261002) DENSIDAD_PENALIZA_
#     SATISFACTORES: la penalización por hacinamiento sobre SEGURIDAD y SOCIAL, que el diseño (tesis, Sección "Penalizaciones por
#     Hacinamiento"; changelog 31 jul-5 ago) declara aplicada a esos satisfactores, nunca llegó a ellos: `_aplicar_efectos_densidad`
#     la sumaba al diccionario `necesidades`, que solo leen los reportes (desde ene 2026 las decisiones usan `satisfactores` y
#     umbrales). Ahora, con el interruptor en True, el exceso relativo de densidad resta cada día de Security y de Social
#     exceso × DENSIDAD_PENALIZACION_MULT × (consumo diario de ese satisfactor del agente). Cantidad AJUSTADA a la escala
#     actual: el diseño original (dic 2025) tenía máximos de 30 y 20 sobre un crecimiento diario de la carencia de 15 y 10
#     (NeedsGrowthFactor × 150000 y × 100000), es decir el DOBLE del deterioro diario normal; por eso el multiplicador es 2.0
#     (no se eligió para evitar una extinción). Con False se reproduce el código 20261002 (penalización inerte). La velocidad
#     (DENSITY_SPEED_REDUCTION_MAX) y los reportes no cambian.
#   - 20261014 (corrección de un error propio del 10 oct, decidida con el usuario) DESTINO_RENOVABLE_EXTRAIBLE: con el
#     piso de 1 unidad el stock de un renovable nunca llegaba a 0 y el agente conservaba como destino (y rebotaba en) un
#     parche sin unidades extraíbles; ahora un parche renovable es destino válido solo con stock >= 2 (una unidad entera
#     sobre el piso). Cambia también `_destino_sigue_valido`, `_causa_invalidacion_destino`, `_actualizar_parches_activos` y
#     `Renovables_Count`. `diagnostico_cosecha` separa los intentos oportunistas (al pasar por una celda) de los
#     deliberados. Con el interruptor en False se reproducen las corridas anteriores.
#   - 20261013 (decidido con el usuario): RENOVABLE_POR_UNIDAD queda en False por defecto (la extracción por
#     paquetes de varias unidades es la línea base); la extracción por unidad es un escenario nuevo del OFAT (E10).
#   - 20261011 (decidido con el usuario) CINCO CAMBIOS, cada uno con su interruptor (ver DEFAULT_PARAMS):
#     TECNOLOGIA_MODO="tau" (factor τ por parche en vez del F global; γ = X_nr ÷ Σ umbral de seguridad),
#     MOVIMIENTO_CRECE (el costo de moverse usa el metabolismo del agente), ELECCION_COSTO_TOTAL (Security por
#     unidades por energía total; el trayecto ya no suma recursos en esa elección), MERCADO_RECARGO (recargo de
#     demanda μ = 1 + victorias/evaluaciones, costo de oportunidad del vendedor y del comprador),
#     RENOVABLE_POR_UNIDAD (solo las unidades necesarias para cubrir el déficit de energía). Registros nuevos:
#     Tau_* en `factor_tecnologico`; Costo_pagado_medio, T_ponderada, Progreso_real y N_estrella_efectiva en
#     `capacidad_carga`; Utilidad_economica_acum, Tasa_eleccion_prom y Recargo_prom en `mercado_seguridad`.
#   - 20261010 (decidido con el usuario) `MERCADO_COSTO_LOCAL`: el vendedor produce las q unidades al costo
#     MARGINAL del sistema (las más baratas primero; no viaja) y el comprador no paga más de lo que le costaría
#     extraerlas él mismo desde donde está (más el viaje al vendedor); si no, no hay trato. El tope numérico del
#     precio (1e12) se sube a 1e300 cuando está activo el factor F. Columnas nuevas en `mercado_seguridad`:
#     Utilidad_vendedores_acum (energía cobrada menos costo de producir) y Rechazos_techo_acum.
#   - Compuerta SIN cambios: `_promedio_nivel_no_renovable >= 1.0`.
#   - Nuevo registro `mercado_seguridad_S*.csv` (cada 10 ticks): distribución
#     de niveles ("eras") de los parches no renovables y estadísticas del
#     mercado (vendedores, precios, ventas, q, E, seguridad creada); el libro
#     `cambios_energia` registra la energía transmutada (destino
#     "transmutacion_a_seguridad"). `resultado.json` suma los totales del
#     mercado (mercado_*_total).
# ============================================================================

# ============================================================================
# HISTORIAL DE CAMBIOS DEL MECANISMO DE AMISTAD Y CONTACTOS (16-17 jul 2026)
# ----------------------------------------------------------------------------
# Resumen de la refactorización mayor de julio 2026. Detalle inline junto a
# cada FIX. Los pilotos citados se corrieron con edad=25, MAX_TICKS=3000.
#
# 20260716 FIX-A  Registro de amistades iniciales: el constructor generaba su
#                 propio timestamp y las amistades del tick 0 iban a archivos
#                 huérfanos que el merge no recogía. Se inyecta el timestamp del
#                 lote y el buffer de I/O se crea antes de initialize_agents.
# 20260716 FIX-B  Formación evalúa el top-5 de contactos, no sólo la moda
#                 (si la moda ya era amiga, el agente quedaba bloqueado).
# 20260716 FIX-C/D Registro y despliegue del MAX_TICKS efectivo (antes 10000000).
# 20260716 FIX-E  merge_sim_files recupera huérfanos y no borra sin fusionar.
#                 FIX-E2: faltaba 'import glob'.
# 20260716 FIX-F  Analytics: mapeo 'tick'->'Tick' (rompía P7). [en el analytics]
# 20260716 FIX-G  Analytics: criterio de extinción robusto al muestreo. [analytics]
# 20260716 FIX-H  Analytics: P8 separa amistades iniciales/emergentes. [analytics]
# 20260716 FIX-I  Contactos por CO-PRESENCIA (independiente de la necesidad),
#                 registro centralizado en _add_contacto y contactos_ticks.
# 20260716 FIX-J  Se conectan MAX_CONTACTOS y UMBRAL_AMISTAD_NETLOGO (inertes).
# 20260716 FIX-K  Contacto exige ACTIVIDAD (extraer/intercambiar), no el mero
#                 estar; registro a nivel de modelo (independiente del orden).
# 20260716 FIX-L  Contacto por EPISODIO de encuentro: se cuenta 1 al pasar de
#                 separados a juntos, no 1 por tick (evita que un vecino sature
#                 el buffer). Piloto: socios únicos 3 -> 8, Frec_max 55 -> 2.
# 20260716 FIX-M  Umbral de amistad EMERGENTE = percentil P de la distribución
#                 poblacional de frecuencias de contacto (antes constante 5).
#                 Se elimina la compuerta hardcodeada 'contactos < 10'.
# 20260717 FIX-N  Instrumento de diagnóstico de rechazos de amistad (contadores).
# 20260717 FIX-O  CAUSA RAÍZ del "0 amistades" (documentado desde 2026-01-30):
#                 OPT-4 creaba _agentes_dict vacío y NUNCA lo poblaba, así que
#                 _get_agent_by_id devolvía None siempre y el fallback lineal era
#                 código muerto. Se puebla al crear/nacer y el fallback se hace
#                 alcanzable. Afectaba también la protección OR familiar.
# 20260717 FIX-P  Pérdida de amistad por falta de reencuentro (primera versión,
#                 ventana temporal fija).
# 20260717 FIX-Q  El OLVIDO se vuelve emergente: se pierde la amistad si la
#                 frecuencia del par cae por debajo de un percentil bajo (P10).
# 20260717 FIX-R  CUPO tipo Dunbar EMERGENTE: la población se parte en deciles
#                 por nivel de contactos y cada agente hereda el promedio de
#                 amigos de su decil como tope. Modo suave (recorte de 1 amigo
#                 —el más frío— por ciclo de 7 ticks) + desplazamiento al formar.
#                 Periodo de gracia inicial = max(90, 10% de MAX_TICKS) durante
#                 el que no rige el cupo ni caducan las amistades iniciales.
#                 Disolución registrada por causa: examigo_olvido / examigo_cupo.
#                 FIX-R12/R13: diagnósticos apagados por defecto (interruptor
#                 único DIAG_CONTACTOS_INTERVAL; 0 = producción).
#                 FIX-R14: el cupo se deriva de SOCIOS ÚNICOS por decil, no de
#                 amigos ya formados (evita el círculo vicioso que colapsaba el
#                 cupo a 1). Prueba: cupo 1..28, amigos/agente media 2.5.
# 20260719 FIX-S  (no renovables / totales): S1 corrige la condición de
#                 agotamiento (comparaba contra el parámetro constante 1000,
#                 nunca True → ahora contra el stock REAL cacheado). S2 cachea
#                 el stock cada tick. S3/S4 añaden a la tabla (pantalla y CSV)
#                 los totales de Energy/Security/Social/Esteem de la población.
#                 S5/S5b instrumentan la extracción de no renovables (solo
#                 medición; se activan si el modelo trae contadores _dbg_*).
# 20260719 FIX-T  (persistencia de destino): se restituye del NetLogo original
#                 (20251014). Cada agente conserva su destino por necesidad y
#                 solo reelige si el destino dejó de ser válido (recurso agotado
#                 o agente muerto). Antes se recalculaba entero cada tick y un
#                 agente nunca alcanzaba un parche de Security lejano.
# 20260719 FIX-U  (transmutación condicionada): un agente sólo es fuente de
#                 Security (intercambio) cuando los no renovables se han
#                 AGOTADO. Mientras queden, la Security se extrae de los parches.
#                 Antes, el 97.6% de las necesidades de Security se satisfacían
#                 por intercambio con vecinos y los no renovables nunca se
#                 consumían (la simulación no llegaba a extinción). Prueba:
#                 no renovables 1000 → 42 en 800 ticks, población empieza a caer.
# ============================================================================
# 20260710 DISPLAY-FIX: Tres correcciones de visualización en pantalla:
#   (a) DENSITY_PENALTY_SECURITY_MAX y DENSITY_PENALTY_SOCIAL_MAX mostraban
#       valores por defecto (30.0 y 20.0) en el bloque de PARÁMETROS DE
#       CONFIGURACIÓN aunque el modelo usara los valores configurados por el
#       usuario. Causa: getattr buscaba el atributo en minúsculas
#       ('density_penalty_security_max') que no existe en el modelo; devolvía
#       el fallback. Fix: cambiar a mayúsculas ('DENSITY_PENALTY_SECURITY_MAX').
#   (b) LIMIT_BY_MAX_TICKS aparecía sin mostrar el valor del máximo programado.
#       Fix: cuando LIMIT_BY_MAX_TICKS=True se agrega en la misma línea
#       "| MAX_TICKS: N" usando model._max_steps_configurado.
#   (c) La tabla en tiempo real imprimía el encabezado "📊 TABLA DE REPORTE
#       EN TIEMPO REAL - SIMULACIÓN X" por cada proceso paralelo, mezclándose
#       en pantalla. Fix: se eliminó ese encabezado y se usa una sola fila de
#       columnas con "Sim" como primera columna para identificar cada fila.
# 20260413 CG438592 — Modificaciones de diseño experimental, vector recursos, encabezados CSV.
# 20260708 BUG-FIX (2): f_edad incorrecta para normalizacion_tipo="percentiles" en OPT-1.
#   _calcular_Rm_Rr_todos usaba dist_edad/mean (sin cota, resultado 3-7 para adultos en
#   poblaciones jovenes) en lugar del rango percentil [0,1] que usaba el codigo previo.
#   Esto causaba extincion prematura (~3000 ticks en lugar de ~10000+).
#   Fix: f_edad usa norm_vec(dist_edad) cuando tipo=="percentiles".
# 20260708 BUG-FIX (3): Vectores de edades y recursos no compartidos entre procesos.
#   multiprocessing genera procesos independientes con memoria separada; los caches
#   globales EDADES_CACHE y _RESOURCE_POS_CACHE se recalculaban en cada proceso hijo.
#   Fix: pre-generar vectores en el proceso principal y pasarlos como parametros a cada
#   simulacion via _vector_edades_precalculado y _resource_positions_precalculadas.
# 20260708 BUG-FIX (1): AttributeError 'MaslowModel' object has no attribute 'density_threshold'.
#   Los parámetros de densidad (density_threshold, DENSITY_RADIUS, DENSITY_PENALTY_SECURITY_MAX,
#   DENSITY_PENALTY_SOCIAL_MAX, DENSITY_SPEED_REDUCTION_MAX) eran leídos como self.X en los
#   métodos _calcular_Rm_Rr_todos() y _calcular_densidades_todos() añadidos en OPT-1/OPT-6,
#   pero nunca se asignaban en MaslowModel.__init__. Se añade su asignación explícita en __init__
#   leyendo de kwargs con fallback a DEFAULT_PARAMS.
# 20260707 CG438600 — OPTIMIZACIONES DE RENDIMIENTO (OPT-1..OPT-12):
#   OPT-1: _calcular_Rm_Rr_todos() en el modelo: calcula Rm, Rr y probabilidades de
#           muerte/reproduccion para TODOS los agentes en un solo pase O(N log N) cada 7 ticks,
#           eliminando el patron O(N^2) donde cada agente recalculaba las listas poblacionales.
#   OPT-2: Pre-sort + bisect.bisect_left en normalizacion por percentiles: O(N log N) en lugar
#           de O(N^2 log N) por ciclo de 7 ticks. bisect reemplaza el loop lineal O(N).
#   OPT-3: _generar_destinos_candidatos usa listas pre-calculadas del modelo en lugar de
#           get_neighborhood(radius=30) que escaneaba las 900 celdas de la cuadricula.
#   OPT-4: self._agentes_dict = {} en el modelo: lookup O(1) para _get_agent_by_id,
#           reemplazando la busqueda lineal O(N) en el schedule.
#   OPT-5: _calcular_desigualdad vectorizada con NumPy: Gini y CV en O(N) en lugar de loops Python.
#   OPT-6: _aplicar_efectos_densidad movido al modelo, calculado cada 7 ticks en lugar de
#           cada tick por cada agente.
#   OPT-7: self._parches_con_visitas set() mantiene solo parches con visitas > 0;
#           registrar_parches_transito_acumulativo itera solo ese subset.
#   OPT-8: _formar_amistades_netlogo() movido al modelo cada 7 ticks; no se llama
#           al final de cada step() de cada agente.
#   OPT-9: Atributos de factores Rm/Rr inicializados en __init__ eliminando hasattr() en step.
#  OPT-10: calcular_media reemplazada por np.mean() en rutas criticas.
#  OPT-11: Intervalo de Rm/Rr configurable via INTERVALO_RM_RR (default 7 ticks).
#  OPT-12: nacimientos_recientes cambiado a collections.deque(maxlen=2000).

"""""""""
    20260413 CG438592 MODIFICACIONES:
    1. _RESOURCE_POS_CACHE: vector compartido de posiciones de recursos por lote.
       Garantiza condiciones iniciales identicas entre replicas (analogo al vector edades).
    2. Archivo unico de relaciones por simulacion: registrar_relacion_acumulativo usa
       sim_start_time del lote raiz; no genera checkpoints intermedios.
    3. _escribir_metadatos_csv(): funcion que escribe encabezado de titulo, descripcion
       y diccionario de columnas como comentarios (#) al inicio de cada CSV.
    4. Los archivos CSV de salida incluyen encabezado de metadatos.


    202602192130 IMPRESIÓN DE PARÁMETROS
    Diagnóstico: Se requiere añadir un encabezado informativo en pantalla y archivos con todos los parámetros de 
    configuración y sus descripciones. Actualmente solo se muestran algunos parámetros en el reporte de inicio. Cambios 
    mínimos: Se modifica la función run_simulation_optimizada() para imprimir un bloque completo de parámetros al inicio
     de cada simulación. Se crea la función auxiliar _formatear_parametros_como_texto() para generar el texto formateado
      del encabezado.
    
    202602171130. Cuatro bugs: 
    motor busqueda ejecuta tras verificar muerte; parches en exactamente 0.0 no regeneran; MultiGrid rechaza celdas 
    ocupadas al moverse; parche vaciado en mismo tick devuelve éxito falso. Correcciones mínimas: reorden step(), 
    condición regeneración, remoción is_cell_empty, return False en consumo nulo.
    
    202602170901 REAJUSTE FACTOR EDAD
    El código actual calcula el factor edad usando percentiles poblacionales, pero el requerimiento exige usar la 
    distancia absoluta a la mediana poblacional dividida por un factor de normalización (promedio o máximo). 
    Se modificarán _calcular_Rₘ_emergente() y _calcular_Rᵣ_emergente() para implementar esta fórmula, manteniendo toda 
    la lógica circundante intacta.

    202602162250 RENOVABLES = NO RENOVABLES, DIVIDIDOS EN IGUAL CANTIDAD DE PARCHES.
    
    202602162230
    Se eliminó asignación de hermanos entre adultos sin hijos y amistades aleatorias. Se creó 
    _asignar_amistades_entre_adultos_sin_hijos(). Se modificó interact() para separar efectos Social/Estima. Se 
    actualizó _ejecutar_busqueda() y step(). Se corrigió regeneración con tope dinámico según capacidad inicial del 
    parche.
    
    202602162100 FACTOR EDAD CON RESPECTO A LA MEDIANA
    Se modificó el cálculo del factor edad en Rₘ y Rᵣ para usar percentil poblacional en lugar de edades óptimas fijas. 
    Ahora la edad se normaliza por su posición relativa en la distribución, eliminando parámetros arbitrarios (25/30 
    años) y manteniendo la lógica de riesgo en extremos y máxima aptitud en mediana.

    202602162030 BUSCARÁN ENERGIA Y SEGURIDAD ENTRE AGENTES Y PARCHES 
    Se modificó _generar_destinos_candidatos() para incluir agentes como fuentes de energía/seguridad junto a parches. 
    Se actualizó _evaluar_destino() para calcular beneficio de agentes y _ejecutar_busqueda() para llamar a interact() y
     registrar contactos en parches. Funcionalidad original intacta.

    202602132025 - ELIMINADOS REPORTES DETALLADOS: Se removieron completamente las funciones 
    registrar_probabilidades_detalladas_acumulativo() y _registrar_factores_a_csv() junto con todas sus llamadas. 
    También se eliminaron las líneas de registro en _calcular_Rₘ_emergente() y _calcular_Rᵣ_emergente().

    202602131649 - AÑADIDO SISTEMA ALEATORIO DE AMISTADES EN INICIALIZACIÓN: Se implementó nueva función 
    _asignar_amistades_aleatorias() que selecciona pares aleatorios de adultos (>12 años) y forma amistades con 
    probabilidad configurable. Se añadió llamada desde initialize_agents().
    
    202602131640 - MODIFICADO FILTRO PROTECCIÓN MUERTE: Cambiado de "Y" (autorrealizado Y red completa) a "O" 
    (autorrealizado O red completa) en _esta_protegido_de_muerte(). Solo se modificó una línea (and → or) para ampliar 
    protección y balancear muerte vs reproducción.
    
    202602121430 IMPLEMENTACIÓN FILTROS DUROS PROTECCIÓN MUERTE
    Agentes autorrealizados o con padre+hermano+amigo vivos excluidos de evaluación de muerte. 
    Activada actualización dinámica de autorrealización. Nuevas funciones: _esta_protegido_de_muerte(), 
    _contar_familia_viva(). Modificadas: _check_mortality_hazard_acumulado(), step(). Balanceo muerte vs. 
    reproducción ~40-60% población protegida.
    
    202602121254 DESCUENTO CRECIENTE DE SATISFACTORES EN REPRODUCCIÓN
    Reproducción ahora escala con experiencia parental. Costo energético y de seguridad = crías totales × energiaminima.
     Ganancia social y estima = mismas crías × energiaminima. Primera cría: 1×; segunda: 2×; tercera: 3×. 
     Réplica exacta de nueva lógica NetLogo.
    
    202602121217 CORRIJO LA ASIGNACIÓN, DISTRIBUCIÓN Y REGENERACIÓN DE RECURSOS EN PARCHES.
    Python: initialize_resources ahora asigna 10% parches renovables (100 uds) y 10% no renovables (distribución total usuario); 
    regeneración usa tasa = 1 - NeedsGrowthFactor. Distribución aleatoria/concentrada según parámetro.
    
    202602121200 MODIFIQUÉ LOS UMBRALES PARA QUE SE INCREMENTEN EN RAZÓN DE NEEDSGROWTH FACTOR, DE FORMA MUTIPLICATIVA
    Ahora replica exactamente NetLogo: crecimiento multiplicativo inmediato al satisfacer la necesidad, sin retardo ni tope artificial. 
    Eliminadas variables obsoletas de estado anterior.
    
    202602111143 YA NO SALEN LAS PROBABILIDADES Y SUS FACTORES
    TRABAJO EN LA CORRECCIÓN, ESTE ES LA ÚLTIMA VERSIÓN FUNCIONAL
    
    
    202602102023 REGRESO AL MOTOR ORIGINAL DE NETLOGO
    ✅ Rm: 3 factores positivos (edad, crías, densidad) + 6 factores negativos (energía, seguridad, social, estima, familia, amigos)
    ✅ Rr: 6 factores positivos (energía, seguridad, social, estima, familia, amigos) + 3 factores negativos (edad, crías, densidad)
    ✅ Eliminar de Rr: cooldown_factor, carga_energetica
    ✅ Ajustar signos en familia_factor (actualmente negativo en Rm, debe ser negativo = protector ✓)
    ✅ Mantener todas las normalizaciones actuales
    ✅ Usar cálculos de edad_factor existentes (distancia de óptimo)
    
    202602092320 YA SALEN, INTENTO BALANCEAR
    **Problema detectado**: Inconsistencia en los valores de factores normalizados (crias_factor, densidad_factor, energia_factor) entre Rm y Rr 
    debido a diferencias de timing en los cálculos y poblaciones de referencia no sincronizadas.
    
    **Cambios ejecutados**: 
    1. **Estandarización de normalización**: Ambos métodos (Rm y Rr) ahora usan la misma población de referencia y lógica de cálculo simultánea.
    2. **Corrección de retornos tempranos**: Se eliminó el vaciado de diccionarios en casos sin agentes vivos, preservando valores previos.
    3. **Sincronización de signos**: Factores con lógica opuesta (protección/riesgo) mantienen consistencia en magnitud con signos invertidos 
    apropiadamente.
    
    202502092134 YA SALEN
    Se trasladaron las columnas de atributos del agente desde probabilidades_detalladas_ACUMULADO_*.csv a factores_detallados_ACUMULADO_*.csv
    Se eliminó completamente la función que generaba probabilidades_detalladas_ACUMULADO_*.csv y sus llamadas
    
    202502091924 CONITNUAN SIN SALIR LOS VALORES EN EL CSV
    PROBLEMA: Factores Rₘ/Rᵣ aparecen como ceros en CSV aunque se calculan correctamente (visible en pantalla). Causa: Los objetos agente que 
    calculan factores no son los mismos que se leen durante el registro CSV.
    SOLUCIÓN: Crear método _registrar_factores_a_csv() en clase TurtleAgent y llamarlo inmediatamente al final de _calcular_Rₘ_emergente() y 
    _calcular_Rᵣ_emergente() cuando schedule.steps % 7 == 0, escribiendo factores directamente a CSV en el momento exacto del cálculo para 
    garantizar captura de valores correctos sin depender de referencias de objetos.
    
    202502061149 CONTINUAN SIN SALIR VALORES EN EL CSV
    PROBLEMA: Desfase de sincronización de 1 tick entre cálculo y registro de factores Rₘ/Rᵣ. Factores se calculaban en tick N-1 pero se 
    registraban en tick N, dejando diccionarios vacíos durante el registro, causando ceros en el CSV.
    CAMBIOS REALIZADOS: Cambiado (current_tick + 1) % 7 == 0 por current_tick % 7 == 0 en tres métodos del agente (step(), 
    _check_mortality_hazard_acumulado(), _check_reproduction_hazard_acumulado()). Eliminado recálculo forzado en 
    registrar_probabilidades_detalladas_acumulativo(). Ahora factores se calculan y registran en el MISMO tick.
    
    202506021017 CONTINUAN SIN SALIR VALORES EN EL CSV
    Diagnóstico: Factores Rm/Rr en cero por diccionarios vaciados en returns tempranos cuando no hay agentes vivos.
    Cambios: Eliminar vaciado de diccionarios y forzar recálculo en registro si factores están vacíos.
    
    202502051031 EN ESTA VERSIÓN PEGO LOS CAMBIOS EN
    1. Función step() del agente TurtleAgent
    2. Función _check_mortality_hazard_acumulado() del agente
    3. Función _check_reproduction_hazard_acumulado() del agente
    4. Función registrar_probabilidades_detalladas_acumulativo() (revertida)
    5. Función def _calcular_probabilidad_reproduccion_netlogo(self)
    
    
    202502051031 EN ESTA VERSIÓN ESTÁN LOS MÉTODOS COMPLETOS QUE QUITÓ CLAUDE. 
    YA SABEMOS QUE EL PROBLEMA ES QUE EL REGISTRO DE LOS FACTORES SE HACE ANTES DE QUE
    EMPIECEN A CONSUMIRSE PARA CALCULAR PROBABILIDADES
    PROBLEMA: Los factores Rₘ y Rᵣ mostraban ceros en el CSV porque se calculaban en el tick N 
    pero el registro CSV usaba schedule.steps que se incrementa AL FINAL del tick, causando desincronización.
    SOLUCIÓN: Cambiar todas las condiciones de current_tick % 7 == 0 por (current_tick + 1) % 7 == 0 
    para compensar el timing y calcular los factores en el tick correcto antes del registro.
    ESTA VERSIÓN ES PREVIA A METERLE LAS CORRECCIONES
"""""""""
    
    # ======================================================================
    # INICIO DEL MODELO (VERSIÓN OPTIMIZADA Y CORREGIDA) CON AJUSTE DE EDAD PROMEDIO
    # Y DENSIDAD POBLACIONAL COMO FACTOR DE ESTRÉS
    # Implementé regeneración NetLogo (+1/tick), costo por movimiento, probabilidad de muerte exacta y motor de búsqueda completo.
    # ======================================================================
# --- Importaciones de MESA ---
from mesa import Agent, Model
from mesa.space import MultiGrid
from mesa.datacollection import DataCollector

# CORRECCIÓN COMPATIBILIDAD MESA 3.x ─────────────────────────────────────────
# Mesa 3.x eliminó RandomActivation (mesa.time) y Model.next_id().
# Agent.__init__ ya no acepta (unique_id, model), solo (model).
# Se detecta la versión una sola vez y se instalan los shims necesarios.
import mesa as _mesa_module
_MESA_MAJOR = int(_mesa_module.__version__.split('.')[0])

if _MESA_MAJOR >= 3:
    # Mesa 3.x: RandomActivation desapareció; usar BaseScheduler o el scheduler nativo.
    try:
        from mesa.time import RandomActivation
    except ImportError:
        # Shim: RandomActivation compatible con Mesa 3.x
        import random as _random_mod
        class RandomActivation:
            def __init__(self, model):
                self.model = model
                self._agents = {}
                self.steps = 0
                self.time = 0
            def add(self, agent):
                self._agents[agent.unique_id] = agent
            def remove(self, agent):
                self._agents.pop(agent.unique_id, None)
            def step(self):
                agent_keys = list(self._agents.keys())
                _random_mod.shuffle(agent_keys)
                for key in agent_keys:
                    if key in self._agents:
                        self._agents[key].step()
                self.steps += 1
                self.time += 1
            @property
            def agents(self):
                return list(self._agents.values())
else:
    from mesa.time import RandomActivation
# ─────────────────────────────────────────────────────────────────────────────
    
# --- Importaciones Adicionales ---
import numpy as np
import random
import bisect
from collections import deque
import pandas as pd
from collections import Counter
import matplotlib
    
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from math import sqrt, ceil, atan2, degrees, radians, pi, exp, log, factorial
from math import dist as euclidean_distance


def chebyshev_distance(pos1, pos2):
    # 20260730 (HANDOFF §2.5): con movimiento diagonal, un tick avanza en ambos ejes
    # a la vez, así que esta es la métrica correcta de tiempo de viaje, no la euclidiana.
    return max(abs(pos1[0] - pos2[0]), abs(pos1[1] - pos2[1]))
import lifelines
import os
import glob  # 20260716 FIX-E2: requerido por merge_sim_files() para recuperar huérfanos
import importlib
import sys
from datetime import datetime
import io


# ======================================================================
# 20260413 CG438592: CACHE DE POSICIONES DE RECURSOS
# ======================================================================
_RESOURCE_POS_CACHE = {}

# ======================================================================
# 20260708 BUG-FIX-B: VECTORES COMPARTIDOS VIA INITIALIZER DE POOL
# En Windows, multiprocessing usa 'spawn' (no 'fork'), por lo que los
# globals del proceso principal NO se comparten con los hijos. El pool
# initializer es el mecanismo correcto para inyectar datos compartidos.
# ======================================================================
_WORKER_VEC_EDADES = None   # vector de edades compartido (inicializado por el pool)
_WORKER_POS_REN    = None   # set de posiciones de renovables
_WORKER_POS_NR     = None   # set de posiciones de no-renovables


def _pool_initializer(vec_edades, pos_ren, pos_nr):
    """
    Inicializador del worker pool: inyecta los vectores pre-calculados
    en el espacio de memoria de cada proceso hijo.
    Llamado automáticamente por multiprocessing.Pool(initializer=...).
    """
    global _WORKER_VEC_EDADES, _WORKER_POS_REN, _WORKER_POS_NR
    _WORKER_VEC_EDADES = vec_edades
    _WORKER_POS_REN    = pos_ren
    _WORKER_POS_NR     = pos_nr



def _escribir_metadatos_csv(archivo, titulo, descripcion, diccionario_columnas):
    """
    20260413 CG438592: Escribe encabezado de metadatos al inicio de un CSV.
    Titulo, descripcion y diccionario de columnas se escriben como comentarios (#).
    El analytics ignora estas lineas al leer con pandas (comment='#').
    """
    try:
        with open(archivo, 'r', encoding='utf-8') as f_r:
            contenido = f_r.read()
        encabezado = f"# TITULO: {titulo}\n"
        encabezado += f"# DESCRIPCION: {descripcion}\n"
        encabezado += "# DICCIONARIO:\n"
        for col, desc in diccionario_columnas.items():
            encabezado += f"#   {col}: {desc}\n"
        encabezado += "#\n"
        with open(archivo, 'w', encoding='utf-8') as f_w:
            f_w.write(encabezado + contenido)
    except Exception:
        pass  # No falla si el archivo no existe aun


# ======================================================================
## 🚨 SECCIÓN DE ENTRADA DE USUARIO (MODIFICADA CON NUEVO PARÁMETRO)
# ======================================================================
DEFAULT_PARAMS = {
    "N_AGENTS": 100,
    "EsperanzaVida": 0,
    "SDVida": 0,
    "Natalidad": 0,
    "MaxCrias": 0,
    "MuerteNormal": False,
    "MuerteProb": True,
    "ConcentratedStart": False,
    "ConcentratedResources": False,
    "GenerateGraphs": False,
    "NeedsGrowthFactor": 1.0E-4,
    "vision": 30,
    "GridSize": 30,
    "RecursosNoRenovables": 1000,
    "ProbabilidadReproduccion": True,
    "KillSwitch": False,  # 20261127: igual que la línea base del lote (revisión de congruencia)
    "UMBRAL_INTERACCIONES": 5,
    "SocialBoost": 20,
    "disminucion": 0.18,  # 20261127: igual que la línea base del lote (revisión de congruencia)
    "energiaminima": 10,
    "ReproduccionSexual": False,
    "prob_ruleta": 0.1,
    "LIMIT_BY_MAX_TICKS": True,
    "MAX_TICKS":          3650,          # límite de ticks cuando LIMIT_BY_MAX_TICKS=True
    # NUEVOS PARÁMETROS DE OPTIMIZACIÓN
    # OPTIMIZACIÓN FASE 1: Intervalos aumentados de 7 a 50 para reducir I/O
    "DATA_COLLECTION_INTERVAL": 50,
    "GLOBAL_AVERAGES_INTERVAL": 50,
    "PARTIAL_SAVE_INTERVAL": 2000,
    "MAX_CONTACTOS": 100,
    # ======================================================================
    # 20260716 FIX-M: umbral de amistad emergente.
    # ----------------------------------------------------------------------
    # UMBRAL_AMISTAD_TIPO: "percentil" (emergente) o "fijo" (usa
    #   UMBRAL_INTERACCIONES). Permite contrastar ambos como escenario OFAT.
    # UMBRAL_AMISTAD_PERCENTIL: percentil P de la distribución poblacional de
    #   frecuencias de contacto que define el umbral del momento.
    # UMBRAL_AMISTAD_MINIMO: piso del umbral emergente. Evita que, en una
    #   población colapsada donde casi nadie se encuentra, el percentil caiga
    #   a 1 y cualquier encuentro único produzca una amistad. Con 2, la regla
    #   mínima es "haberse reencontrado al menos una vez".
    # ======================================================================
    "UMBRAL_AMISTAD_TIPO": "percentil",
    "UMBRAL_AMISTAD_PERCENTIL": 90,
    "UMBRAL_AMISTAD_MINIMO": 2,
    # ======================================================================
    # 20260717 FIX-Q: pérdida de amistad, con umbral EMERGENTE.
    # ----------------------------------------------------------------------
    # AMISTAD_OLVIDO_TIPO: cómo se decide que una amistad se enfrió.
    #   "percentil" (default) -> se pierde si la frecuencia de reencuentro del
    #       par cae por debajo del percentil AMISTAD_OLVIDO_PERCENTIL de la
    #       distribución poblacional de frecuencias de contacto. Semántica:
    #       "dejamos de ser amigos si nos vemos menos que los que menos se ven".
    #   "promedio"  -> el umbral es la media de esa misma distribución.
    #   "fijo"      -> regla temporal: se pierde tras AMISTAD_OLVIDO_TICKS sin
    #       reencuentro. Brazo de contraste para el OFAT.
    #   "ninguno"   -> amistades permanentes (comportamiento previo al 20260717).
    # SIMETRÍA CON LA FORMACIÓN: se forma por encima del percentil alto
    #   (UMBRAL_AMISTAD_PERCENTIL, p. ej. 97) y se pierde por debajo del bajo
    #   (p. ej. 10). La banda entre ambos evita el parpadeo: una amistad recién
    #   formada no puede disolverse al tick siguiente.
    # ======================================================================
    # 20261128 (decisión del usuario: "Y si usamos el valor total de social y estima para definir a los amigos, en vez de
    # solo quien haya tenido contactos positivos?" ... "2. Se acepta"): lo que se mide para formar, olvidar y recortar
    # amistades. "valor" (línea base) = Social + Estima neto que cada quien ha recibido de la otra persona, con el mismo
    # desgaste de la memoria (NeedsGrowthFactor); no usa la ventana de MAX_CONTACTOS. "contactos" = regla anterior
    # (frecuencia en la ventana de los últimos MAX_CONTACTOS contactos). Interruptor, no escenario.
    "AMISTAD_MEDIDA": "valor",
    "AMISTAD_OLVIDO_TIPO": "percentil",
    "AMISTAD_OLVIDO_PERCENTIL": 10,
    "AMISTAD_OLVIDO_TICKS": 365,
    # ======================================================================
    # 20260717 FIX-R: cupo de amistades tipo Dunbar, emergente por deciles.
    # ----------------------------------------------------------------------
    # CUPO_AMISTAD_ACTIVO: True activa el tope de amigos por agente.
    # CUPO_AMISTAD_DECILES: en cuántos tramos por nivel de contactos se parte
    #   la población para derivar el cupo (10 = deciles). Cada agente hereda el
    #   promedio de SOCIOS DISTINTOS de su tramo (FIX-R14; con la amistad por valor,
    #   personas con valor positivo en la memoria): "la gente con tu nivel de vida
    #   social maneja, en promedio, tantas relaciones; ése es tu tope".
    # AMISTAD_GRACIA_TICKS / AMISTAD_GRACIA_FRAC: periodo de gracia inicial =
    #   max(AMISTAD_GRACIA_TICKS, AMISTAD_GRACIA_FRAC * MAX_TICKS). Durante la
    #   gracia (a) no se aplica el cupo —para no fijarlo con datos de la fase sin
    #   freno— y (b) las amistades iniciales del tick 0 no caducan por olvido.
    # CUPO_RECORTE_POR_CICLO: cuántos amigos se recortan por ciclo de
    #   mantenimiento cuando un agente supera su cupo (1 = recorte gradual, un
    #   amigo —el más frío— cada 7 ticks; evita podas abruptas al terminar la
    #   gracia).
    # ======================================================================
    "CUPO_AMISTAD_ACTIVO": True,
    "CUPO_AMISTAD_DECILES": 10,
    # 20261127 (decisión del usuario, "sí a todo"): gracia FIJA de 365 días en
    #   todas las corridas. Antes era max(90, 0.10 * MAX_TICKS): 365 días en las
    #   de 10 años pero 2,000 en las de 20,000 días, de modo que la misma regla
    #   actuaba distinto según la duración. Con FRAC = 0 la gracia es el piso.
    "AMISTAD_GRACIA_TICKS": 365,
    "AMISTAD_GRACIA_FRAC": 0.0,
    "CUPO_RECORTE_POR_CICLO": 1,
    # ======================================================================
    # 20260721 FIX-W (interruptor de transmutación):
    # TRANSMUTATION_SWITCH controla la vía "transmutación" (un agente obtiene
    # Security de otro agente en vez de extraerla de un parche no renovable).
    #   True  -> la transmutación se permite SOLO cuando los no renovables se
    #            han agotado (comportamiento de FIX-U, recomendado).
    #   False -> la transmutación queda DESHABILITADA por completo: la Security
    #            siempre debe extraerse de los parches, incluso agotados los no
    #            renovables (en cuyo caso la necesidad simplemente no se satisface
    #            por esa vía). Útil como brazo de contraste del OFAT.
    #
    # 🐛 CORRECCIÓN DE BUG 2026-08-07: hasta ahora, con el switch encendido,
    # la transmutación no transmutaba nada — cuando un agente (self) buscaba
    # Security y encontraba a otro (vecino) con Security de sobra, `interact()`
    # solo movía Energy de self a vecino (`vecino.recursos += ...`); vecino
    # nunca recibía Security a cambio de donarla. Confirmado con datos
    # (20260805-07): una vez agotados los no renovables (~tick 1,000 en todas
    # las corridas), Security no tenía NINGUNA vía de reposición — solo bajaba
    # por movimiento y hacinamiento, el resto de la vida del agente. 48-58%
    # de las muertes ocurrían con razón Security/semilla por debajo de 1 (ver
    # changelog, sección "sesgo de supervivencia").
    # Corregido: ahora, cuando `necesidad_origen == "Security"` en `interact()`,
    # la Energy que vecino recibe se convierte en Security propia, 1:1, sin
    # descuento (decisión del usuario — sin parámetro nuevo que calibrar), en
    # vez de sumarse a sus `recursos`. Ver docstring de `interact()`.
    # ======================================================================
    "TRANSMUTATION_SWITCH": True,
    # ======================================================================
    # 20261006 (decidido con el usuario) -- PROPORCIÓN DE LA PIRÁMIDE DE MASLOW EN EL
    # CONSUMO. En un triángulo de 5 niveles (base de 5 unidades, una menos por nivel
    # hasta 1 en la punta) lo que se consume cada día es proporcional a 5, 4, 3, 2:
    # energía 0.05, seguridad 0.04, social 0.03, estima 0.02 (con la energía en 0.05). 20261127: en la línea base del lote
    # la energía está en 0.18, así que son 0.18, 0.144, 0.108 y 0.072.
    # Hasta el 5 oct el código tenía 0.004, 0.003 y 0.002 (una décima parte de la
    # proporción de la pirámide respecto a la energía). Este parámetro MULTIPLICA el
    # consumo metabólico de seguridad, social y estima (0.08, 0.06 y 0.04 × la
    # energía) y sus costos de movimiento: 10.0 = proporción de la pirámide; 1.0 =
    # valores anteriores al 6 oct. NOTA: los recursos de los parches y las dotes NO
    # se escalaron con este cambio.
    # ======================================================================
    "ESCALA_CONSUMO_PIRAMIDE": 10.0,
    # ======================================================================
    # 20261007 (decidido con el usuario) -- LOS RENOVABLES ESCALAN CON LA ERA. Así como el costo de
    # la seguridad (no renovables) crece como 10^k con la era k, la CAPACIDAD de cada parche
    # renovable y su REPOSICIÓN diaria se multiplican por 10^k, con k la era general del sistema
    # (`_ultimo_piso_nivel_no_renovable`: parte entera del nivel promedio de los parches no
    # renovables). El costo de extraer renovables NO cambia (nivel 0 gratis; los paquetes siguen
    # costando k). 10.0 = base de 10 (igual que el costo); 1.0 = sin escalar (comportamiento
    # anterior). NOTA: escalar el flujo de energía escala también la capacidad de carga de la
    # población (×10 por era): las corridas se vuelven mucho más pesadas.
    # ======================================================================
    "ESCALA_RENOVABLES_POR_ERA": 1.0,
    # ======================================================================
    # 20261007/08 (decidido con el usuario) -- LA ESTIMA SUBE AL CRUZAR UN UMBRAL. Cuando un agente (de
    # cualquier edad) pasa de estar por DEBAJO a estar por ENCIMA del umbral personal de energía, de
    # seguridad o de social, su estima sube lo que baja por metabolismo en `d` días:
    # 0.04 × ESCALA_CONSUMO_PIRAMIDE × disminucion = 0.02 por día, es decir 0.02·d por cruce.
    # BONO ADAPTATIVO POR GRUPO (8 oct, decisión del usuario): `d` no es una constante elegida a mano;
    # en el instante (tick) de cada cruce el programa calcula la frecuencia acumulada de la corrida
    # DEL GRUPO del agente: d = agente-días vividos por el grupo hasta ese momento / cruces del grupo
    # hasta ese momento (incluido el actual) = "cada cuántos días cruza un umbral, en promedio, un agente
    # de su grupo". Dos grupos: menores de 12 años y adultos (12 años o más), según la edad del agente en
    # el instante del cruce. Mientras el grupo no tiene ningún cruce previo se usa la cuenta conjunta
    # (todos los agentes). Sin ventana ni mínimo. Los menores cruzan mucho menos seguido que los
    # adultos, así que cada grupo compensa su propio ritmo. ESTIMA_BONO_ADAPTATIVO=False usa el valor
    # fijo ESTIMA_DIAS_POR_CRUCE_UMBRAL (0 apaga la regla). Maslow (1943): la estima descansa en el
    # logro, la suficiencia y la competencia. Historia: 0.1 × umbral (1.2-2 por cruce); 1 día (0.02);
    # 30 días fijos (0.6); ventana de 365 días (descartada: el valor se disparaba y se congelaba porque
    # la frecuencia de cruces no es constante, más de la mitad ocurren en los 2 primeros años).
    # ======================================================================
    "ESTIMA_DIAS_POR_CRUCE_UMBRAL": 30.0,
    "ESTIMA_BONO_ADAPTATIVO": True,
    # ======================================================================
    # 20261008 (decidido con el usuario) -- EXTRACCIÓN COOPERATIVA ("trabajo en equipo"). Lo que cada
    # agente extrae de un parche (renovable o no renovable) se multiplica por el número de agentes que
    # extraen de ESE parche en el MISMO día (tick), sin aumentar el costo de extracción (cada agente
    # paga lo mismo que pagaría solo). Es consecuencia natural de la sobreexplotación que el parche
    # se agote de golpe cuando muchos lo explotan a la vez (no es un defecto). Implementación: cada
    # agente extrae su cantidad base como antes; al final del día, en cada parche con n >= 2 extractores,
    # cada uno recibe (n-1) veces su base adicional, limitado a lo que quede en el parche (si no alcanza,
    # se reparte en proporción a lo extraído). Así el resultado no depende de qué agente actuó primero.
    # El parche pierde exactamente lo que ganan los agentes (se conserva). False apaga la regla.
    # ======================================================================
    "EXTRACCION_COOPERATIVA": True,
    # ======================================================================
    # 20261010 (decidido con el usuario) -- DISEÑO DE PARCHES Y TECNOLOGÍA (ver
    # docs/Diseno_Parches_Naturaleza_Tecnologia_20261009.md). Cuatro interruptores; con los cuatro en
    # False (y ESCALA_RENOVABLES_POR_ERA = 10) se reproduce el comportamiento anterior:
    #  - FACTOR_EMERGENTE: un solo factor F para el costo de la seguridad y la tecnología, con una
    #    ecuación en diferencias de un tick, F[t+1] = F[t]·(1 + γ[t]), γ[t] = X_nr[t] / S0 (X_nr = unidades
    #    extraídas ese día de los no renovables; S0 = su stock inicial total). El costo de una unidad de
    #    seguridad en un parche vale C0·F(día en que ese parche llegó a su nivel). Cada agente tiene un nivel
    #    tecnológico individual (tec_factor, nivel_tec): lo adquiere al extraer de un parche no renovable, lo
    #    hereda el hijo nacido después, y lo adquiere quien recibe un regalo o compra a un adoptante. Una
    #    unidad de renovable le da T = tec_factor de energía.
    #  - REPOSICION_LOGISTICA: los renovables se reponen con S[t+1] = S + r0·S·(1 − S/K) − X, r0 = 4·g/K, con
    #    piso de 1 unidad (la última no se extrae); capacidad y reposición NO escalan con la era.
    #  - PAQUETES_RENOVABLES: los "paquetes" k! (cuestan k, rinden k!) quedan retirados (False).
    #  - METABOLISMO_CRECE: el metabolismo de cada agente crece ×(1 + NeedsGrowthFactor) cada vez que cruza
    #    hacia arriba CUALQUIER umbral (energía, seguridad, social o estima).
    # REPOSICION_RENOVABLE_G: g, reposición máxima por tick de un renovable (unidades por parche por día).
    # ======================================================================
    "FACTOR_EMERGENTE": True,
    "REPOSICION_LOGISTICA": True,
    "PAQUETES_RENOVABLES": False,
    "METABOLISMO_CRECE": True,
    "REPOSICION_RENOVABLE_G": 1.0,
    # 20261126 (usuario: "un escenario en que varie la cantidad inicial de renovables que se distribuyen entre los parches,
    # que debe cruzarse con la tecnología apagada"). Multiplica el total de renovables que se reparte entre los parches
    # (capacidad K de cada uno) Y la reposición máxima diaria g, para que la velocidad relativa de reposición (r0 = 4·g/K)
    # no cambie: con la reposición logística, cambiar solo K no cambia cuánto se repone al día como máximo (g), solo el
    # colchón inicial. 1.0 = sin cambio.
    "RENOVABLES_FACTOR": 1.0,
    # 20261010 (decidido con el usuario): MERCADO_COSTO_LOCAL -- piso y techo del precio de venta de seguridad.
    #  - PISO (costo de producir del vendedor): costo MARGINAL del sistema: las q unidades más baratas
    #    (primero las del parche más barato; si éste no tiene stock suficiente, las del siguiente). El vendedor
    #    transmuta energía en seguridad sin viajar, así que su piso no depende de dónde está.
    #  - TECHO (lo máximo que paga el comprador): su mejor alternativa, extraer él mismo las q unidades:
    #    sum(u·k + disminucion·(distancia al parche + 1)); comprar al vendedor le cuesta además
    #    disminucion·(distancia al vendedor + 1). Si p·q supera ese techo no hay trato.
    # Con False se conserva el cálculo anterior (q·costo_sistema, sin techo).
    "MERCADO_COSTO_LOCAL": True,
    # 20261011 (decidido con el usuario) -- CINCO INTERRUPTORES NUEVOS (con todos en False y TECNOLOGIA_MODO="F" se
    # reproduce el comportamiento del 10 oct):
    #  - TECNOLOGIA_MODO: "tau" (nuevo) = cada parche no renovable tiene su propio factor τ_p; al rellenarse,
    #    τ_p <- τ_p·(1+γ), con γ = X_nr / Σ umbral de seguridad de los vivos (del día anterior); el costo de una
    #    unidad en ese parche es C0·τ_p y T de un agente es el mayor τ que adoptó. "F" = factor global F del 10 oct.
    #  - MOVIMIENTO_CRECE: el costo de moverse (energía y los tres satisfactores) usa el metabolismo m de cada agente.
    #  - ELECCION_COSTO_TOTAL: para Security el agente elige por unidades por energía total gastada (parche:
    #    u·k + paso·d + comisión + costo de oportunidad; vendedor: E + paso·d + comisión), no solo por distancia.
    #  - MERCADO_RECARGO: el vendedor cobra μ·(costo marginal de producir + su costo de oportunidad), con
    #    μ = 1 + victorias/evaluaciones ("recargo de demanda"); el costo de oportunidad de un agente es
    #    0.05 + máx(energía de su última extracción de renovable, umbral de energía − energía actual);
    #    el techo del comprador suma su propio costo de oportunidad a su alternativa de extraer él mismo.
    #  - RENOVABLE_POR_UNIDAD (default False desde el 13 oct; True = escenario E10 del OFAT): se extraen solo las unidades de renovable necesarias para cubrir el déficit de energía
    #    (hasta energiaminima), no un bloque fijo de 10.
    "TECNOLOGIA_MODO": "tau",
    "MOVIMIENTO_CRECE": True,
    "ELECCION_COSTO_TOTAL": True,
    "MERCADO_RECARGO": True,
    # 20261014 (corrección de un error del 10 oct, decidida con el usuario): DESTINO_RENOVABLE_EXTRAIBLE. Con el piso de 1
    # unidad el stock de un renovable nunca llega a 0, y el agente conservaba como destino un parche sin unidades
    # extraíbles. True: un parche renovable solo es destino válido si (stock − piso) >= 1 (con extracción entera:
    # stock >= 2); False reproduce el comportamiento anterior (stock > 0).
    "DESTINO_RENOVABLE_EXTRAIBLE": True,
    # 20261015 (petición del usuario): la penalización por hacinamiento SÍ se aplica a Security y Social (ver encabezado).
    # MULT = máximo de la penalización diaria, en veces el consumo diario del satisfactor (2.0 = proporción del diseño de dic 2025).
    "DENSIDAD_PENALIZA_SATISFACTORES": True,
    "DENSIDAD_PENALIZACION_MULT": 1.0,  # 1 dic 2026 (usuario: "quitemos el multiplicador 2 por falta de fundamento"); antes 2.0
    # 20261015 (2/2): umbral de hacinamiento relativo = media + 1 desviación estándar de la densidad local de todos los parches.
    "DENSIDAD_UMBRAL_DINAMICO": True,
    # 20261201 (petición del usuario, "previa revisión del Sphere Handbook ... Quizá deban aplicar exclusivamente a quienes se
    # encuentran exactamente en el mismo parche"). Cómo se decide el hacinamiento:
    #   "relativo"     = como hasta hoy: densidad en un radio de 3 celdas contra media + 1 DE de todas las celdas.
    #   "mismo_parche" = regla de Sugarscape (Epstein y Axtell 1996): cada celda es a la vez fuente de recurso y lugar de UN
    #                    agente; allá no se puede entrar a una celda ocupada, aquí se puede pero se paga. La celda no tiene
    #                    metros cuadrados (1 dic 2026, decisión del usuario: darle 3.5 m² era incoherente con que la misma
    #                    celda alimenta a varias personas). Cuentan solo los agentes vivos de la misma celda (n) y a cada uno le
    #                    falta la fracción x = 1 - 1/n de "su" lugar: 1 -> 0, 2 -> 0.5, 3 -> 0.67, 4 -> 0.75. Sphere (2018,
    #                    p. 255) se usa solo para justificar que el hacinamiento daña la seguridad y la salud, no para el número.
    #                    Historia: 1 dic, 4 m² por celda con x = max(0, 1 - (4/n)/3.5); luego 3.5 m² (= 1 - 1/n salvo redondeo).
    #   Las penalizaciones (Seguridad y Social, x·MULT·consumo diario) y el frenado son los mismos en los dos modos.
    "DENSIDAD_MODO": "mismo_parche",  # 1 dic 2026 (petición del usuario, pilotos 27-28): línea base; antes "relativo"
    # 20261201 (petición del usuario: el descuento por hacinamiento y la extracción cooperativa "debieran ser considerados
    # en la evaluación de destino"): con True, al evaluar un destino el agente cuenta cuántos agentes hay HOY en esa celda
    # (lo único que puede ver) y anticipa (a) el bono de la extracción cooperativa si es un parche de Energía o Seguridad
    # y (b) lo que el hacinamiento le quitaría en un día. Ver Agent._anticipar_celda.
    "DESTINO_ANTICIPA_CELDA": False,
    # 20261201 (decisión del usuario, "Adelante"): en la fórmula de muerte, los menores de 12 años solo se evalúan por
    # Energía, Seguridad, Social y familiares vivos; los términos de Estima, amigos y contactos con amigos valen 0 para
    # ellos. Fundamento: el apego y el cuidado afectivo importan desde el nacimiento (Spitz 1945; Bowlby 1969), pero la
    # valoración global de uno mismo aparece en la niñez media (Harter 2012) y un bebé no puede tener amigos.
    # 20261203 (madrugada, autorización nocturna del usuario para calibrar los motores): False en la línea base. Medido:
    # con la fórmula calibrada, quitar a los menores Estima, amigos y contactos les sube la mortalidad (pilotos 33 y 34),
    # porque esos términos protegen a los niños que sí los tienen; las rondas de calibración 42-51 se hicieron con False.
    # 20261204 (usuario: "De acuerdo"): True en la línea base. Se decide por teoría, no por su efecto en la mortalidad.
    "FORMULA_MENORES_BASICA": True,
    # 20261201 (petición del usuario, piloto): cómo pasa D a la probabilidad de muerte.
    #   "logistica"    = P = 1/(1+e^-D), como hasta hoy (D = 0, el agente en todas sus varas, da P = 0.5).
    #   "restar_mitad" = P = max(0, 1/(1+e^-D) - 0.5): quien está en su vara o mejor no muere por la fórmula; el riesgo
    #                    crece al quedar por debajo, hasta P = 0.5 (~39 %/año). No agrega parámetros: 0.5 es el punto
    #                    medio de la logística.
    #   "calibrada"    = 20261202 (decisión del usuario): modelo de riesgo en tiempo discreto (regresión logística sobre
    #                    el intervalo del sorteo; Allison 1982; Singer y Willett 2003). P_semana = 1/(1+e^-(b*D - c)),
    #                    SIN dividir entre 52: es semanal porque el sorteo es semanal. c se calcula de MUERTE_BASE_ANUAL:
    #                    la probabilidad anual de morir del agente justo en todas sus varas (D = 0). Con 0.01 (Gurven y
    #                    Kaplan 2007, mortalidad adulta de cazadores-recolectores ~1 %/año), c = ln((1-h)/h) con
    #                    h = 1-(1-0.01)^(1/52), c = 8.55. b = MUERTE_PENDIENTE_B. La reproducción usa la misma recta con
    #                    el signo invertido (P_repro_semana = 1 - P_muerte_semana, más la corrección por dilución), salvo
    #                    que REPRO_BASE_ANUAL > 0, que le da su propio nivel base.
    # 20261203 (madrugada): "calibrada" es la línea base (antes "logistica"). Rondas de calibración 42-51 en el changelog.
    # 20261204 (usuario: "Ponlo"): ANCLAJE_DEMOGRAFICO. False (línea base) = motor anterior, sin anclar a curvas reales:
    # P = logística(D), dividida entre 52 en el sorteo semanal, y reproducción simétrica a la muerte; el balance sale de
    # la mezcla de factores de protección y riesgo y de sus varas. True = motor anclado ("calibrada": c del 1 % anual
    # de Gurven y Kaplan 2007 y REPRO_C). Gestación e infertilidad posparto aplican en ambos. MUERTE_PUNTO_CERO = None
    # se deriva del anclaje; un valor explícito ("logistica", "restar_mitad", "calibrada") manda sobre el anclaje.
    "ANCLAJE_DEMOGRAFICO": False,
    "MUERTE_PUNTO_CERO": None,
    # 20261204 (usuario: "añade un interruptor para la división por 52"): DIVISION_SEMANAL_52. True = la probabilidad
    # mapeada se divide entre 52 en el sorteo semanal de muerte y de reproducción. False = se usa tal cual cada semana.
    # None = según el modo: False en "calibrada" (ya es semanal), True en los demás. Un valor explícito manda.
    # 20261205 (usuario: "las líneas base no deben dividir por 52 salvo que se justifique con absoluta claridad y
    # firmeza"): False en ambos brazos. σ(D) no trae unidad de tiempo; leerla como anual era una interpretación.
    "DIVISION_SEMANAL_52": False,  # antes None (= True en el motor desanclado)
    # 20261204 (punto neutro, camino ii): TERMINO_MODO. "log_piso" = log(max(1e-3, valor/vara)) (histórico, asimétrico:
    # -6.9 en cero, sin tope arriba). "acotado" = (r-1)/(r+1) = tanh(log(r)/2): de -1 a +1 por construcción, 0 en la vara.
    "TERMINO_MODO": "log_piso",
    # 20261204 (camino i): PROTECCION_UMBRAL_PROPIO. True suma 4 términos de protección: cada satisfactor contra el
    # umbral PERSONAL del agente (Maslow directo), en muerte y en reproducción.
    "PROTECCION_UMBRAL_PROPIO": False,
    # 20261205 (factor del entorno): ABUNDANCIA_LOCAL. True suma un término de protección (muerte) y de promoción
    # (reproducción): Energía renovable en las 9 celdas alrededor del agente / suma de umbrales de Energía de quienes
    # viven en ellas. Recursos y hacinamiento en un solo término. Ver _termino_abundancia_local.
    "ABUNDANCIA_LOCAL": False,
    # 20261205 (4) (usuario: suavizado de Laplace): LAPLACE_SATISFACTORES. True = épsilon 1 (en vez de 1e-6) en las razones
    # de los cuatro satisfactores, (x + 1)/(vara + 1), como ya se hace en los conteos. Un satisfactor en cero deja de
    # caer al piso log(0.001) = -6.9: con vara 16 vale log(1/17) = -2.8.
    "LAPLACE_SATISFACTORES": False,
    # 20261205 (4) (usuario: RAZON_LOCAL_ABSOLUTA, sustituye a ABUNDANCIA_LOCAL). Un término de protección (muerte) y de
    # promoción (reproducción). "global": Energía renovable total del mundo / suma de umbrales de Energía de todos los
    # vivos (igual para todos ese día: pieza absoluta del entorno). "propio": Energía renovable en las 9 celdas cercanas
    # / umbral de Energía del propio agente (definición del glosario). False = sin término.
    "RAZON_LOCAL_ABSOLUTA": False,
    # 20261205 (bebés del brazo LU): CUIDADO_PADRES. Con PROTECCION_UMBRAL_PROPIO, un menor de 12 años toma como sus
    # términos de umbral propio el promedio de los de sus padres vivos: sus necesidades las cubren quienes lo cuidan
    # (Maslow; apego, Bowlby). Sin padres vivos usa los suyos.
    "CUIDADO_PADRES": False,
    # 20261205 (idea del usuario): PUNTO_NEUTRO_EDAD. Probabilidad cero en la mediana de D de los vecinos de edad
    # (edad ± 2 años); P = 2·max(0, σ(D − m) − 0.5). Ver MaslowModel._p_punto_neutro_edad.
    "PUNTO_NEUTRO_EDAD": False,
    "MUERTE_BASE_ANUAL": 0.01,
    "MUERTE_PENDIENTE_B": 1.0,
    "REPRO_BASE_ANUAL": 0.0,   # 0 = simétrica con la muerte; > 0 = probabilidad anual de reproducirse con D = 0
    # 20261202 (noche, autorización del usuario para calibrar los motores): ordenada al origen de la recta de
    # reproducción en el modo "calibrada", dada directamente: logit P_repro_semana = b*(protección - riesgo) + REPRO_C.
    # None = se deriva de REPRO_BASE_ANUAL (o simétrica). Se calibra para que la fecundidad por agente sea la mitad de la
    # tasa global de fecundidad de los cazadores-recolectores (5.7 hijos por mujer, Gurven y Kaplan 2007, p. 347): cada
    # agente se reproduce solo, así que representa a una persona, y por persona nace la mitad de hijos que por mujer.
    # 20261203 (madrugada): -16.0, elegido en la ronda 4 (piloto 51, 30 años): mejor ajuste conjunto (Siler, supervivencia
    # a 15 años 0.59, crecimiento 1.2 %, intervalo 44 meses, primer hijo a los 22 años). None = derivado (como antes).
    "REPRO_C": -16.0,
    # 20261202 (noche): gestación. Días mínimos entre dos partos del mismo agente (embarazo humano ~268-280 días;
    # Jukic et al. 2013). Mientras corre, el agente no entra al sorteo de reproducción. 0 = sin gestación (como antes).
    # No modela la concepción: el parto ocurre al ganar el sorteo, y el siguiente no puede llegar antes de este plazo.
    "GESTACION_DIAS": 273,
    # 20261203 (madrugada): infertilidad tras el parto (amenorrea de lactancia). Días que se suman a la gestación antes
    # de que el agente vuelva al sorteo. Marco de Bongaarts (Rodríguez, notas de Princeton, 2017): intervalo entre
    # nacimientos = i + 7.5 (espera a la concepción) + 2 (pérdidas) + 9 (gestación) meses = i + 18.5. Con el intervalo
    # de los cazadores-recolectores, 41.3 meses (Gurven y Kaplan 2007), i = 22.8 meses = 694 días; Konner y Worthman
    # (1980) miden entre 10 y 18 meses de amenorrea en madres que amamantan, alargados por la espera a la concepción.
    # La espera y las pérdidas no se suman aquí: las produce el propio sorteo semanal. 0 = sin este plazo (como antes).
    # 20261203 (petición del usuario: "el peso de los fundadores debiera disminuir al avanzar el tiempo, tanto en la suma
    # como en el promedio"): peso de la vara de los fundadores (semilla) en los modos que usan todas las varas
    # ("producto_*", "promedio_*"). "fijo" = pesa igual que las otras dos (como hasta hoy). "memoria_viva" = pesa la
    # fracción de la población viva que son fundadores: 1 el día 0, baja conforme mueren y nacen otros, 0 cuando ya no
    # queda ninguno. Sin constante nueva. No afecta a "comoda" (ahí la vara se escoge, no se pondera).
    "PESO_FUNDADORES": "memoria_viva",   # 20261204 línea base, junto con el promedio de varas (antes "fijo")
    # 20261203 (petición del usuario: "Sí, sigue" con revisar las varas de los bebés): la vara "generación de los padres"
    # por franja de edad usaba a los miembros VIVOS de esa generación que hoy tienen la edad del agente. Para un bebé no
    # hay ninguno (sus padres y coetáneos de sus padres ya son mayores), así que la franja se completaba con niños mayores
    # y adultos (medido: contactos 63 contra 5 del bebé, Estima 192 contra 49). Con True, la vara es lo que tenía la
    # generación de los padres CUANDO TENÍA la edad del agente (último registro de esa generación en esa franja), como en
    # la movilidad absoluta entre generaciones ("¿estoy mejor que mis padres a mi edad?"). False = como hasta hoy.
    "COHORTE_ANTERIOR_HISTORICA": True,   # 20261204 línea base, junto con el promedio de varas (antes False)
    "INFECUNDIDAD_POSPARTO_DIAS": 694,   # 20261203: línea base (22.8 meses); 0 = sin este plazo
    "RENOVABLE_POR_UNIDAD": False,  # 20261013: línea base = paquetes de hasta energiaminima; True = escenario E10 del OFAT
    # ======================================================================
    # ======================================================================
    # 20260729 FIX-X (volcado periódico y paro por archivo señal):
    # FLUSH_CADA_TICKS: cada cuántos ticks se vuelcan los buffers de I/O a
    #   disco. 0 = solo al final (comportamiento anterior). Con un valor > 0,
    #   un corte de energía o un reinicio del equipo solo cuesta el último
    #   tramo, no la corrida completa.
    # STOP_SIGNAL_FILE: nombre del archivo señal. Si aparece en el directorio
    #   de trabajo, la simulación vuelca lo que tenga y se detiene limpiamente
    #   (sin Ctrl+C, sin perder el buffer en RAM).
    # ======================================================================
    "FLUSH_CADA_TICKS": 1000,
    "STOP_SIGNAL_FILE": "DETENER.txt",
    # 20260730: interruptores SOLO para el diseño experimental 2x2 que separa
    # el efecto de FIX-Y (protección de muerte) del costo vectorial de
    # movimiento, tras la extinción temprana observada en el piloto de Tanda 1
    # (HANDOFF §2). Los defaults reproducen la decisión de Tanda 1 tal cual
    # (protección apagada, costo vectorial encendido); no tocar para correr
    # el modelo "normal" — solo pasar overrides puntuales al armar las 4
    # celdas del experimento.
    "FIX_Y_PROTECCION_ACTIVA": False,      # False = Tanda 1 (apagada). True = línea base previa.
    # 20261128 (decisión del usuario: "Caminar no debe consumir social ni estima ni seguridad, solo energía. El consumo
    # metabólico sí disminuye los cuatro satisfactores"): False. La ruta se evalúa entonces solo con la Energía del paso.
    "FACTOR_EDAD_CONSUMO": True,  # 20261201 línea base (decisión del usuario: "sí"); 20261130: True = consumo de los 4 satisfactores y paso según la edad (Schofield/FAO 2004)
    "COSTO_MOVIMIENTO_VECTORIAL": False,   # True = Tanda 1 (vectorial). False = solo Energy.
    # 20261128 (decisión del usuario: "El radio amerita su propio OFAT!" y después "Usemos las vecinas de moore, de con
    # Newman y el que le siga en alcance en vez de los radios"): vecindad dentro de la cual dos personas intercambian
    # cualquier satisfactor (Energía, Seguridad, Social, Estima), cuentan como "juntas" para la amistad y pueden ser
    # pareja. "moore" = celda propia y las 8 que la rodean (línea base, el esquema previo). "von_neumann" = celda propia
    # y las 4 de los lados (E37). "moore2" = celda propia y las 24 a dos pasos (E38). La extracción de un parche no cambia.
    "VECINDAD_INTERCAMBIO": "moore",
    # 20260731 FIX-AC (disparo probabilístico del hazard de muerte y reproducción):
    # no forma parte del plan de tandas del HANDOFF — surgió de la investigación
    # del colapso poblacional del piloto de Tanda 1. Cuatro modos (el orden
    # aquí es histórico, no de preferencia — ver cuál es el default abajo):
    #   "determinista" — cuenta regresiva, dispara al cruzar el acumulado
    #       (riesgo_acumulado_muerte / presion_acumulada_reproduccion) 1.0.
    #       Comportamiento original de Tanda 1. Conservado, ya NO es el default.
    #   "acumulado" — sortea cada evaluación semanal usando el ACUMULADO como
    #       probabilidad (random() < min(acumulado,1.0)). OJO: esto no solo
    #       introduce estocasticidad, también ADELANTA la media del evento —
    #       de ~1/p semanas a ~sqrt(pi/(2p)), un orden de magnitud — porque el
    #       riesgo crece cada semana que no se dispara. Confirmado empíricamente
    #       en el piloto E (25→171 muertes vs. celda A determinista).
    #   "semanal" — sortea cada evaluación contra la probabilidad SEMANAL FRESCA
    #       (probabilidad_mapeada/52 de ESE tick, no el acumulado). Preserva la
    #       media del proceso determinista y solo añade dispersión — es el
    #       estándar de análisis de supervivencia (riesgo constante por periodo,
    #       no creciente desde el último evento).
    #   "directa" (20260811, decidido con el usuario — AHORA EL DEFAULT) — sin
    #       acumular nada: sorteo de Bernoulli fresco cada periodo de
    #       evaluación (cada 7 ticks, el mismo de siempre) usando la
    #       probabilidad COMPLETA que sale directo de la fórmula activa
    #       (`probabilidad_mapeada`, sin dividir entre 52). Los otros tres
    #       modos convertían esa probabilidad en una "cuota" que se va
    #       llenando semana a semana — este no: cada evaluación es
    #       independiente de las anteriores, exactamente como se especificó.
    "HAZARD_DISPARO_MODO": "directa",
    # 20260801 FIX-AD (sorteo de reproducción restringido a edad reproductiva):
    # nace de instrumentar el embudo de reproducción en modo "semanal" (FIX-AC)
    # y encontrar que solo 14.5-18% de quienes ganan el sorteo semanal tienen
    # ≥12 años (el resto promedia 7-9 años) — porque edad_factor en
    # _calcular_Rᵣ_emergente premia la cercanía a la MEDIANA de edad de la
    # población viva, no a estar en edad reproductiva, y esa mediana está
    # sesgada joven (40% de la cohorte fundadora nace con <12 años).
    # Con el interruptor encendido:
    #   1) Los agentes <12 años no entran al sorteo de reproducción en absoluto.
    #   2) El mapeo por cuantiles de Rᵣ (y la mediana de edad que usa
    #      _calcular_Rᵣ_emergente) se normaliza SOLO sobre agentes ≥12 años,
    #      no sobre toda la población viva.
    # Muerte NO se toca — sigue normalizada sobre toda la población viva.
    # Es la distinción demográfica entre tasa BRUTA (muerte: aplica a
    # cualquier edad, población de referencia = todos) y tasa ESPECÍFICA POR
    # EDAD (reproducción: solo aplica a quien puede protagonizar el evento,
    # población de referencia = solo elegibles). Cada evento usa la población
    # de referencia que le corresponde demográficamente — no es una
    # inconsistencia, es la asimetría correcta.
    # Default False = comportamiento original (Tanda 1 / FIX-AC), no toca nada.
    "FIX_AD_REPRO_RESTRINGIDA_EDAD": False,
    # 20260803 FIX-AE (mortalidad por logística sobre razones contra la
    # población semilla): reemplaza el mapeo por cuantiles de MUERTE (no
    # reproducción, que sigue con su propio mecanismo sin cambios) por una
    # fórmula que compara los satisfactores del agente contra la MEDIANA
    # CONGELADA de la cohorte fundadora (`cohortes_referencia['semilla_satisfactores']`),
    # no contra la población viva actual — así el resultado sí puede
    # responder a una mejora o deterioro absoluto de las condiciones, algo
    # que el ranking por cuantiles no puede hacer por construcción (ver
    # Hallazgo 2, changelog_maslow_v3.md, sección FIX-AD).
    #
    # Fórmula (decidida con el usuario, ver HANDOFF_pendientes_20260803.md):
    #   razón_X = (mi_X + ε) / (mediana_X_semilla + ε)  para X en {energy,
    #             security, social, esteem}; mismo patrón para factor_familia,
    #             factor_amistad (ambos con +1/+1, réplica de la versión de
    #             enero 2026) y crias_factor.
    #   protección = Σ log(max(piso, razón_X)) sobre los 4 satisfactores +
    #                log(max(piso, factor_familia)) + log(max(piso, factor_amistad))
    #   riesgo = log(max(piso, crias_factor))
    #   D = riesgo - protección ; P_muerte = 1/(1+exp(-D))
    # Todo en log-espacio (matemáticamente idéntico a multiplicar) para que
    # los 6 términos tengan magnitud comparable — sumar razones/factores en
    # escala lineal directamente haría que el peso del soporte social
    # oscilara entre ~12% y ~97% de la protección según cómo cayeran los
    # otros factores, sin que nadie lo hubiera decidido así.
    # edad_factor NO participa (a propósito): dejarlo escribiría a mano la
    # relación edad-mortalidad que la tesis va a probar por separado
    # (ajuste a Gompertz), haciendo circular esa prueba. La edad solo afecta
    # la mortalidad por la vía indirecta ya existente: el factor de
    # velocidad decae desde los 65 años, un agente viejo recorre menos
    # terreno, sus razones de satisfactores caen, y por tanto su protección
    # baja — la curva de mortalidad por edad es un resultado emergente, no
    # un término explícito.
    # Default False = comportamiento original (ranking por cuantiles), no
    # toca nada de lo anterior. El ranking NO se borra — sigue siendo la
    # rama activa cuando este interruptor está apagado.
    #
    # 20260804 — comparación por cohorte de edad (parte del mismo interruptor,
    # no uno nuevo): se detectó que comparar a TODOS los agentes contra la
    # mediana de TODA la semilla (edad promedio ~25 años) castigaba a los
    # adolescentes — Esteem/Social/Security nacen altos y se gastan con el
    # tiempo antes de que el propio agente construya los suyos, así que un
    # adolescente sano sale mal parado solo por no ser adulto. Confirmado con
    # datos: adolescentes con y sin hijos morían igual de mal (570 y 455 por
    # mil contra 220-350 en adultos), así que no era la reproducción joven la
    # causa principal.
    #
    # Primer intento de corrección (probado y descartado, 20260804): partir a
    # la semilla en 8 franjas de edad fijas (_FRANJAS_EDAD_DIAS) y comparar
    # contra la mediana de la franja propia. Mejoró 12-18 (484→319 muertes
    # por mil) pero con solo 100 fundadores en 8 franjas, la de 5-12 años
    # quedó con solo 3 — esa muestra chica se volvió un techo/piso poco
    # confiable, y el problema se movió ahí (186 por mil, la mitad de todas
    # las muertes de esa corrida). El cálculo por franjas se conserva en
    # `cohortes_referencia['semilla_satisfactores_por_franja']` por si se
    # quiere comparar, pero YA NO SE USA.
    #
    # Segundo intento (probado y TAMBIÉN revertido, 20260805): comparación
    # PONDERADA por cercanía de edad — cada uno de los ~100 fundadores pesa
    # según qué tan cerca esté su edad de la del agente evaluado (peso
    # gaussiano, ancho = desviación estándar de edad de la propia semilla),
    # en vez de partir la semilla en cajas. Mejoró algo frente al primer
    # intento (5-12 bajó a 102/mil, duró más), pero siguió peor que el
    # original en 12-18 (416 vs 319/mil) y en duración (18,762 ticks vs
    # 73,957 sin corrección). Código conservado en `_mediana_ponderada_por_edad()`
    # y `cohortes_referencia['semilla_individual']`, pero YA NO SE USA.
    #
    # 20260805 — REVERTIDO A LA MEDIANA ÚNICA (diseño original), hallazgo
    # metodológico: `edad_factor` se sacó de la fórmula justamente para que
    # la relación edad-mortalidad emergiera del modelo y no de una decisión
    # de diseño nuestra. Pero comparar contra fundadores de la misma franja
    # o ponderar por cercanía de edad reintroduce la edad en el cálculo por
    # la puerta de atrás — la forma de la curva resultante queda determinada
    # en parte por dónde se pusieron los cortes o los pesos, no solo por la
    # dinámica emergente. Es la misma circularidad que se había resuelto,
    # con otro disfraz, y habría contaminado el ajuste a Gompertz (pieza
    # central de la tesis). El criterio de validación del modelo es ese
    # ajuste, no cuánto dura la población — que revertir el sesgo de edad
    # acorte la supervivencia no es una desventaja, es evidencia de que la
    # supervivencia larga original dependía en parte del mismo artefacto.
    # Detalle completo: changelog_maslow_v3.md sección "20260804-05".
    "FIX_AE_MORTALIDAD_LOGISTICA": True,  # 20261127: igual que la línea base del lote (revisión de congruencia)
    # 20260805 FIX-AF (reproducción por logística sobre razones contra la
    # población semilla) — mismo mecanismo que FIX-AE, aplicado a
    # reproducción (no muerte, que sigue con FIX_AE_MORTALIDAD_LOGISTICA sin
    # cambios). Reemplaza el mapeo por cuantiles de _calcular_probabilidad_
    # reproduccion_netlogo por una fórmula que compara al agente contra la
    # MISMA mediana congelada de la cohorte fundadora que ya usa FIX-AE
    # (`cohortes_referencia['semilla_satisfactores']`) — no se recalcula
    # nada nuevo. Motivo: el ranking por cuantiles obliga a que alguien gane
    # el sorteo cada semana aunque nadie esté realmente listo — confirmado
    # con datos (20260804): 99.7% de quienes mueren en 12-18 ya habían sido
    # padres, con mediana de edad al primer hijo de 11.997 años (el mismo
    # día que cumplen la edad mínima). FIX-AD (restringir la población de
    # referencia a 12-55) mejoró la dispersión pero no resolvió el fondo,
    # precisamente porque sigue siendo ranking — con menores sobrando en la
    # población, alguien de 12 sigue ganando por descarte.
    #
    # Fórmula (espejo exacto de FIX-AE, mismo protocolo de confirmación
    # previa con el usuario):
    #   protección = Σ log(max(piso, razón_X)) sobre los 4 satisfactores
    #                (energy, security, social, esteem) + factor_familia +
    #                factor_amistad — MISMAS razones y MISMA referencia
    #                congelada que ya calcula FIX-AE, reutilizadas tal cual.
    #   riesgo = log(max(piso, crias_factor)) — misma razón que en muerte:
    #            entre más hijos ya tenga, menos probable que tenga otro.
    #   D = protección - riesgo ; P_reproducción = 1/(1+exp(-D))
    # Signo INVERTIDO respecto a muerte a propósito: en muerte, D = riesgo -
    # protección (más protección → menos P_muerte); aquí más protección debe
    # subir P_reproducción, no bajarla.
    # edad_factor NO participa como término (misma razón metodológica que en
    # muerte). En su lugar, la ventana 12-55 años es un FILTRO DE ENTRADA
    # binario, incondicional (no depende de FIX_AD_REPRO_RESTRINGIDA_EDAD):
    # fuera de ese rango, P_reproducción = 0 sin calcular nada más.
    # Densidad NO participa (decidido con el usuario, 20260805): ya afecta
    # el resultado indirectamente, porque el hacinamiento penaliza Security
    # y Social directamente cada tick (`_aplicar_efectos_densidad`, siempre
    # activo) y esos dos satisfactores ya son dos de las seis razones de la
    # fórmula — agregar un término explícito de densidad contaría el mismo
    # efecto dos veces.
    # Default False = comportamiento original (ranking por cuantiles de Rᵣ),
    # no toca nada. El ranking NO se borra — sigue siendo la rama activa
    # cuando este interruptor está apagado.
    "FIX_AF_REPRODUCCION_LOGISTICA": True,  # 20261127: igual que la línea base del lote (revisión de congruencia)
    # 20260817 (petición del usuario) — modo de coetaneidad: cómo se
    # combinan las 3 referencias (semilla/fundadores, cohorte anterior,
    # población actual) en las fórmulas de muerte/reproducción por
    # logística (FIX-AE/FIX-AF). 8 valores probados, comparación completa
    # en changelog_maslow_v3.md sección "20260817":
    #   "comoda": una sola razón por factor, contra la referencia MÁS FÁCIL
    #     de las tres (MIN protección / MAX riesgo), medianas PLANAS. Fue
    #     el default hasta el 20260817 -- comportamiento sin cambios desde
    #     el 20260816. Extinta en las 3 semillas estándar (17,217 ticks
    #     promedio).
    #   "bandas_comoda" (DEFAULT desde 20260817 -- decisión explícita del
    #     usuario, ver más abajo): igual que "comoda", pero las 3 medianas
    #     de entrada son las de la banda de edad propia del agente (8
    #     franjas fijas, _FRANJAS_EDAD_DIAS), no las de toda la referencia.
    #   "producto_plano"/"producto_bandas": en vez de UNA razón contra la
    #     más fácil, se suman los 3 log(razón) -- uno por referencia -- con
    #     medianas planas o por banda. Las 6 corridas (3 semillas x 2
    #     variantes) se extinguieron.
    #   "promedio_plano"/"promedio_bandas": igual que producto_*, pero
    #     PROMEDIANDO los 3 log(razón) en vez de sumarlos -- media
    #     geométrica de razones, no triplica la escala de D. Las 6 corridas
    #     se extinguieron igual.
    #   "bandas_suavizadas"/"promedio_suavizadas": bandas de edad con
    #     encogimiento (shrinkage, Small Area Estimation) hacia la mediana
    #     plana, ponderado por tamaño de muestra y ancho de banda -- ver
    #     _combinar_banda_con_plana. "promedio_suavizadas" es la
    #     configuración más defendible metodológicamente de las 8 (sin
    #     cherry-picking, promedio correcto de razones, corrige sesgo de
    #     edad Y confiabilidad de muestra) -- y aun así se extinguió en
    #     las 18 corridas de la matriz 6 semillas x 3 edades (7,442 ticks
    #     promedio). "bandas_suavizadas" igual, peor que bandas_comoda en
    #     las 3 semillas estándar (una extinción, dos mucho más frágiles).
    #
    # DECISIÓN 20260817 (explícita del usuario, tras la matriz completa):
    # "bandas_comoda" queda como línea base en adelante. Es la ÚNICA de las
    # 8 configuraciones que sobrevivió de forma consistente -- 11 de 11
    # corridas completadas de su propia matriz 6x3 (semillas x edades), y
    # las 3 semillas estándar con populaciones de cientos a miles de
    # agentes, todavía creciendo al llegar al tope de 30,000 ticks.
    # Contraste metodológico que queda documentado, no resuelto: es la
    # configuración MENOS defendible en papel (hace cherry-picking entre
    # las 3 referencias -- ver winner's curse, Thaler 1988 -- y no corrige
    # la confiabilidad de muestra chica que esa elección introduce, ~17-47%
    # medido con DIAGNOSTICO_VARA_GANADORA). Ninguna corrección que la hace
    # más rigurosa (promediar, suavizar, o ambas) sobrevive -- la decisión
    # prioriza sostenibilidad demográfica observada sobre pureza
    # estadística de la comparación, con esa tensión anotada explícitamente
    # para la tesis, no oculta.
    # "contactos con amigos" es la única excepción, igual en los 8 modos:
    # nunca usa semilla (fundadores sin historial de contactos en tick 0,
    # ver 20260815-16) -- siempre 2 referencias, nunca 3.
    # 20261204 (usuario: "De acuerdo con el promedio, de todos modos, mantén como interruptor la vara más cómoda"):
    # "promedio_vecinas" es la línea base; "bandas_vecinas" (la más cómoda) queda como opción.
    # 20261204 (usuario: "sea cómoda gradual entonces para el motor anclado"): None = según el anclaje,
    # "bandas_vecinas" (cómoda) con ANCLAJE_DEMOGRAFICO=True y "promedio_vecinas" con False. Un valor explícito manda.
    # 20261204 (noche, usuario: "cómoda en ambos"): "bandas_vecinas" en los dos brazos. None sigue aceptado (según anclaje).
    "COETANEIDAD_MODO": "bandas_vecinas",  # antes None (4 dic, noche) y "promedio_vecinas" fijo (4 dic); antes "bandas_vecinas": 20261201 línea base (decisión del usuario: "sí"); antes "bandas_suavizadas" (27 nov)
    # 20260809/10 (decidido con el usuario, sesión nocturna): unificación de
    # la dote inicial entre fundadores y nacidos-en-simulación. Antes usaban
    # dos fórmulas distintas — fundadores con fracciones (0.8/0.6/0.4 ×
    # energiaminima para Security/Social/Esteem, Energy sin multiplicador) y
    # nacidos con enteros consecutivos (4/3/2/1 × factor_privilegio ×
    # energiaminima para Energy/Security/Social/Esteem) — sin que hubiera una
    # razón documentada para la diferencia; el patrón de enteros consecutivos
    # coincide con lo que el usuario recordaba del NetLogo original. Ahora
    # AMBOS usan la fórmula de los nacidos (4/3/2/1). Este interruptor es
    # EXCLUSIVO de los fundadores — multiplica su dote ya unificada, para no
    # tocar a los nacidos. Valor 1.0 = misma dote que un nacido, sin ventaja
    # ni desventaja. Pensado para un OFAT futuro (variar este valor y medir
    # el efecto de que los fundadores arranquen con más o menos que un
    # nacido común). No confundir con `factor_privilegio` (1.2, hardcoded,
    # aplica igual a fundadores y nacidos, sin cambios).
    "STOCK_INICIAL_FUNDADORES": 1.0,
    # 20261101 (OFAT nuevo, petición del usuario): análogo a STOCK_INICIAL_FUNDADORES pero
    # EXCLUSIVO de los agentes nacidos durante la corrida (is_setup_agent=False). No toca a
    # los fundadores. Valor 1.0 = misma dote que un fundador, sin ventaja ni desventaja.
    "STOCK_INICIAL_NACIDOS": 1.0,

    # 20261124 (petición del usuario): dos interruptores nuevos, apagados por omisión.
    #  - REGLA_PARTO: "original" (costo 10 x número de hijo, sin verificar pago) o "dote" (ecuación eq:dote de la
    #    tesis: el hijo n recibe disponible / (n + 1) de Energía y Seguridad / (n + 1), y el progenitor pierde
    #    exactamente eso; procede solo si la dote de Energía es >= energiaminima).
    #  - TECNOLOGIA_AGENTE_FIJA: True = nadie adopta tecnología por ninguna vía y T_i se queda en 1. El factor tau de
    #    los parches no renovables (el costo de extraer Seguridad) sigue creciendo.
    "REGLA_PARTO": "dote",  # 20261127: igual que la línea base del lote (revisión de congruencia)
    "TECNOLOGIA_AGENTE_FIJA": False,
    # 20261125 (petición del usuario): TAU_PARCHES_FIJO: True = tau de cada parche no renovable se queda en 1 (el parche se
    # rellena y sube de nivel igual, pero extraer Seguridad cuesta siempre C0 por unidad). Como T de un agente es el mayor
    # tau que adoptó, tau fijo implica T = 1: la combinación "tau fijo y T creciente" no existe en el modelo.
    "TAU_PARCHES_FIJO": False,
    # 20261125 (petición del usuario): cinco interruptores más.
    #  - VELOCIDAD_MODO: "infancia" (nuevo) = la velocidad baja desde VELOCIDAD_EDAD_INICIO (33.5 años en la línea base),
    #    1/(1+NeedsGrowthFactor)^(días desde esa edad), con piso VELOCIDAD_PISO (0 = sin piso); "vejez" = comportamiento anterior (desde los 65 años, decremento casi nulo).
    #  - RULETA_RUSA_ACTIVA: False = no hay muerte extra a partir de los 100 años.
    #  - REGALOS_MENORES_ACTIVOS: False = nadie regala Energía ni Seguridad a un menor de 12 años (buscada o en interact()).
    #  - VINCULO_ACTIVO: False = el parentesco y la amistad no cambian cuánto se transfiere ni a quién se prefiere
    #    (factor 0.1 para todos, multiplicadores 1.0). El signo de la Estima dentro de la red no cambia.
    #  - TRANSMISION_TECNOLOGIA: canales por los que la tecnología pasa entre agentes ("descendencia,regalo,comercio";
    #    "" = solo se adopta extrayendo uno mismo).
    "VELOCIDAD_MODO": "infancia",
    # 20261125 (petición del usuario): edad (años) desde la que empieza la baja de velocidad en el modo "infancia".
    "VELOCIDAD_EDAD_INICIO": 33.5,
    # 20261125 (decisión del usuario: "No uses piso, debe llegar a cero eventualmente"): piso de la velocidad en el modo
    # "infancia". 0.0 = sin piso (la ley compuesta se acerca a cero sin tocarlo); 0.1 = piso anterior.
    "VELOCIDAD_PISO": 0.0,
    "RULETA_RUSA_ACTIVA": True,
    "REGALOS_MENORES_ACTIVOS": True,
    # 20261126 (usuario: "la asignación de hijos debe considerar la diferencia de edad, de modo que sea numéricamente
    # factible que exista la relación padre - hijo, aunque cada padre tenga más de 2 hijos"; punto 8 de su Listado:
    # padres al menos 15 años mayores que el hijo). "factible" = cada fundador menor de 12 recibe
    # un padre entre los fundadores de PADRES_INICIALES_EDAD años con al menos PADRES_INICIALES_DIF_MIN años más que
    # él (el de menos hijos asignados, empates al azar); "original" = regla anterior (cada fundador de 12 a 55 recibe
    # 1 o 2 hijos al azar, sin mirar la diferencia de edad).
    "PADRES_INICIALES_REGLA": "factible",
    # 20261126 (usuario: "Los grupos de edad van entre los 12, 33.5 y 55, eso debe quedar en la tesis y en el código donde
    # aplique"): la edad de los padres fundadores es la misma ventana reproductiva del resto del modelo, 12 a 55 años (ya no
    # 15 a 50). Con la diferencia mínima de 15 años, en la práctica el padre más joven posible tiene 15.
    "PADRES_INICIALES_EDAD": (12, 55),
    "PADRES_INICIALES_DIF_MIN": 15,
    # 20261126 (usuario: que los otros familiares "fueran incluidos entre hermanos y amigos" en la cascada de los
    # menores de 12). True = escalón nuevo padre -> hermanos -> otros familiares (abuelo, tíos, primos) -> amigos ->
    # resto; False = cascada anterior de cuatro escalones.
    "CASCADA_OTROS_FAMILIARES": True,
    # 20261126 (usuario: "familia, amigos y en el mismo nivel (lo que le convenga más) parches y extraños"). True = un
    # menor de 12 que busca Energía o Seguridad va solo con la familia o los amigos mientras alguno pueda ayudarle; si
    # nadie de ellos puede, compara en una sola lista los parches y los extraños y va al que más le conviene. False =
    # regla del 13 ago: los parches compiten siempre con el primer escalón útil de la cascada.
    "CASCADA_PARCHES_AL_FINAL": True,
    # 20261126 (usuario, opción 1: los hermanos "deben tratarse distinto a los desconocidos"). True = en un encuentro,
    # los hermanos cuentan como red para la Estima (sube para los dos, igual que padre, hijos y amigos). False = como
    # desconocidos (sube o baja al azar).
    "HERMANOS_RED_ESTIMA": True,
    # 20261127 (decisión del usuario, punto "herencia de umbrales" del Listado): el hijo nace con los umbrales que tenga
    # en ese momento el progenitor que lo pare (Energía, Seguridad, Social y Estima), sin variación: "simplemente se copia
    # el umbral del padre al hijo sin variación y listo". True en la línea base; False = umbrales fijos al nacer
    # (2 × energiaminima × 1, 0.8, 0.6, 0.4), la regla anterior (escenario E33).
    # 20261204 (usuario: "debieran tomar los umbrales heredados al alcanzar la edad adulta, preferentemente de forma
    # gradual"; "Adelante"): "gradual" = el hijo nace con los umbrales básicos (como los fundadores) y los hace crecer
    # con su propia experiencia (regla de siempre); se guarda una copia congelada de los umbrales del progenitor (o el
    # promedio de los dos) del día del parto. Cada día el umbral efectivo = propio + w × max(0, heredado − propio), con
    # w = edad / 12 años (0 al nacer, 1 a los 12, la edad adulta del modelo: compra y entra al sorteo de reproducción).
    # El heredado nunca baja el umbral. A los 12 años el umbral queda en max(propio, heredado) y sigue la regla normal.
    # Sin constante nueva. Fundamento: las aspiraciones materiales se forman con el nivel de vida vivido en la casa
    # paterna durante la infancia (Easterlin; cita por verificar).
    "HERENCIA_UMBRALES": "gradual",   # 20261204 línea base (antes True)
    # 20261126 (usuario: otros familiares en la Estima y en el término de familia, "Añadelo"). True = abuelo, tíos,
    # primos, nietos y sobrinos (ver `_otros_familiares_vivos`) cuentan como red en la Estima de un encuentro y se suman
    # al conteo de familiares vivos del término de familia de las fórmulas de muerte y reproducción (y a su referencia).
    # False = solo padre, hijos y hermanos, como antes.
    "OTROS_FAMILIARES_RED": True,
    # 20261126 (usuario: "mantenlo como cuadrícula plana en vez de que sea un semi-toroide"). Antes la cuadrícula de Mesa
    # era un toro (bordes unidos) para la densidad local, el umbral de hacinamiento y el paso al azar, pero el movimiento
    # hacia un destino y las distancias eran planos. True = mundo plano en todo: nada cruza los bordes, y la densidad de una
    # celda junto al borde se divide solo entre la parte de su ventana que cae dentro del mundo. False = como antes.
    "MUNDO_PLANO": True,
    "VINCULO_ACTIVO": True,
    # 20261125 (decisión del usuario: "la línea base debiera ser el factor del vínculo emergente"): de dónde sale el factor
    # de vínculo. "emergente" = 0.1 + 0.1 x (encuentros recientes con esa persona / encuentros con el contacto más
    # frecuente), en la ventana de los últimos MAX_CONTACTOS encuentros; "parentesco" = 0.2 padre/hijo, 0.175 hermanos,
    # 0.15 amigos, 0.1 los demás (regla anterior). VINCULO_ACTIVO=False equivale a "ninguno" (0.1 para todos).
    "VINCULO_MODO": "emergente",
    "TRANSMISION_TECNOLOGIA": "descendencia,regalo,comercio",
    # 20260810 FIX-Z (b) — evaluación de destino en dos etapas. Especificado
    # en HANDOFF_pendientes_20260729.md §4.2, nunca codificado. Consolidado
    # con lo reportado por tres sesiones distintas: preselección barata (ya
    # existe, beneficio/costo del destino final) → evaluación DETALLADA del
    # trayecto COMPLETO (sin muestrear, celda por celda) solo para los
    # mejores RUTAS_A_EVALUAR candidatos.
    # CORREGIDO tras consultar 3 sesiones sobre el método de muestreo de
    # celdas dentro de un trayecto: dos de tres confirman que el diseño
    # final no muestrea una fracción del camino — evalúa la ruta completa.
    # Este parámetro mide únicamente AMPLITUD de búsqueda (cuántos destinos
    # candidatos reciben el análisis detallado), no la resolución/profundidad
    # de un solo camino — una sesión advirtió explícitamente contra usarlo
    # también como "n" de un muestreo parcial de celdas (son cosas distintas
    # y acoplarlas crea una dependencia oculta). Ver `_celdas_trayecto_
    # completo` para el tope de cómputo (no de modelado) que sí limita
    # cuántas celdas se evalúan en un trayecto muy largo.
    "RUTAS_A_EVALUAR": 3,
    # 20260810 (decidido con el usuario, prueba de contraste): "muerte
    # puramente mecánica" — preferencia de diseño declarada el 3 de agosto
    # (recuperada de otras sesiones, no estaba en esta), nunca implementada
    # porque esa misma conversación tomó el camino de FIX-AE en su lugar. Con
    # este interruptor en True, `_check_mortality_hazard_acumulado()` no hace
    # nada — la ÚNICA vía de muerte que queda activa es
    # `_check_death_resource_exhaustion()` (recursos <= 0). Apaga tanto el
    # hazard semanal (FIX-AE o el ranking viejo, lo que esté activo) como la
    # ruleta rusa de ≥100 años y Kaplan-Meier — los tres pasan por la misma
    # función. No apaga FIX-AF (reproducción), que sigue con su propio
    # interruptor independiente. Default False = no cambia el comportamiento
    # de siempre.
    "MUERTE_SOLO_ENERGIA": False,
    # 20261206 (rama sin motor de probabilidad): EDAD_MAXIMA_UNIFORME. None = apagado. [a, b] = cada agente recibe
    # una edad máxima al azar, uniforme entre a y b años, y muere al cumplirla (regla de Sugarscape, Epstein y
    # Axtell 1996, cap. II: 60-100). Actúa aunque MUERTE_SOLO_ENERGIA esté en True.
    "EDAD_MAXIMA_UNIFORME": None,
    # 20261207 (propuesta del usuario, costo real del parto): con la regla "dote", el excedente de Energía (sobre el
    # umbral) que no va a la dote se gasta como costo de gestación y lactancia; igual la Seguridad sobre su umbral. El
    # costo se cobra en partes iguales cada día durante GESTACION_DIAS + INFECUNDIDAD_POSPARTO_DIAS. Solo lo paga quien
    # da a luz (la pareja sigue pagando solo su dote). False = comportamiento anterior.
    "COSTO_PARTO_REAL": False,
    # 20261209 (usuario: "el costo del parto debiera tener efecto sobre los umbrales de la madre"): mientras paga el
    # costo del parto, los umbrales de Energía y Seguridad de quien dio a luz suben en el costo diario, para que salga a
    # buscar más. El cobro sin KillSwitch se hace sobre su umbral ORIGINAL. Al terminar el periodo la subida se retira.
    # Solo actúa con COSTO_PARTO_REAL. False = apagado.
    "COSTO_PARTO_EN_UMBRAL": False,
    # 20261207 (propuesta del usuario, exigencia en cascada): un menor de 12 años que busca Energía o Seguridad va con
    # sus padres y les exige; el donador da lo que tenga (sin pedir excedente ni candado del mercado de Seguridad),
    # hasta lo que le falta al menor para su umbral, sin el tope del vínculo. Si nadie del escalón tiene nada, pasa al
    # siguiente (hermanos, otros familiares, amigos, extraños). False = comportamiento anterior.
    "EXIGENCIA_CASCADA_MENORES": False,
    # 20261207: edad de destete en años (Sellen 2001: ~2.5, por verificar). Antes de esa edad el menor no usa parches
    # del terreno para Energía ni Seguridad: solo la cascada de personas. None = sin restricción.
    "DEPENDENCIA_INFANTIL_ANIOS": None,
    # 20261207 (rama monoanclada, propuesta del usuario): una sola constante k para los dos motores, sin pendiente ni
    # constante de reproducción: muerte P = σ(D − k); reproducción P = σ(D_repro − k), con D_repro = protección −
    # riesgo + dilución (la fórmula desanclada de siempre). Solo actúa fuera de MUERTE_PUNTO_CERO = "calibrada".
    # k = 0 reproduce la desanclada. None = apagado.
    "MONOANCLA_K": None,
    # 20261208 (usuario: quitar la constante de reproducción en la rama sin motor de muerte): reproducción al estilo
    # Sugarscape, sin sorteo. Cada semana (la misma cadencia del sorteo), quien está en edad fértil (12-55), ya pasó la
    # gestación y la infertilidad posparto, encuentra pareja y puede pagar la dote, tiene un hijo. REPRO_C, la pendiente
    # y la probabilidad de reproducción no se usan. False = sorteo de siempre.
    "REPRODUCCION_SIN_SORTEO": False,
    # 20261208 (D1, propuesta del usuario): la tasa de crecimiento del PIB per cápita (pib_tasa_anual, de 365 días
    # contra los 365 anteriores) se suma como tasa complementaria al crecimiento de los umbrales: cuando un umbral crece
    # (necesidad cubierta ayer y hoy) se multiplica por 1 + NeedsGrowthFactor + r, con r la tasa diaria equivalente,
    # (1 + tasa)^(1/365) − 1, y solo si es positiva. Antes del día 730 r = 0. Sin constante nueva. False = apagado.
    "UMBRAL_CRECE_PIB": False,
    # 20261210 (usuario: separar NeedsGrowthFactor según lo que representa). Cuatro parámetros nuevos:
    #  - METABOLISMO_CRECE_PIB: con METABOLISMO_CRECE, el metabolismo crece ×(1 + r) por cada cruce hacia arriba de un
    #    umbral, con r la tasa diaria del PIB per cápita a precios constantes (positiva o negativa, como los umbrales con
    #    UMBRAL_CRECE_PIB = "sustituye"). False = ×(1 + NeedsGrowthFactor), lo de siempre.
    #  - VELOCIDAD_TASA: tasa diaria de la baja de velocidad en VELOCIDAD_MODO = "infancia". Antes era NeedsGrowthFactor;
    #    1e-4 reproduce exactamente lo anterior. Constante arbitraria (sin fuente).
    #    VELOCIDAD_MODO = "marcha": la velocidad sigue la velocidad de marcha normal por edad de Bohannon y Andrews (2011),
    #    promedio de hombres y mujeres, relativa al máximo (40-49 años). Ver VELOCIDAD_MARCHA_TABLA.
    #  - TASA_OLVIDO: tasa diaria del desgaste de la memoria de intercambios (reciprocidad y amistad). Antes era
    #    NeedsGrowthFactor; 1e-4 reproduce exactamente lo anterior. Valor calibrado propuesto: 4.1e-4 (Roberts y Dunbar
    #    2015: la cercanía con amigos bajó 0.62 puntos de ~5.9 en 9 meses, −10.7 %).
    #  - GESTACION_REAL: sorteo = concepción; 273 días de gestación (la madre aún no paga, su umbral sube si
    #    COSTO_PARTO_EN_UMBRAL); el hijo nace al final y el costo se cobra en los INFECUNDIDAD_POSPARTO_DIAS de la
    #    lactancia, decreciendo de forma exponencial (máximo en el parto). Si la madre muere en la gestación, el hijo no
    #    nace. GESTACION_REAL_COLA = cociente entre el pago del último día y el del primero (constante arbitraria).
    "METABOLISMO_CRECE_PIB": False,
    "VELOCIDAD_TASA": 1.0E-4,
    "TASA_OLVIDO": 1.0E-4,
    "GESTACION_REAL": False,
    "GESTACION_REAL_COLA": 0.01,
    # 20261211 (decisión del usuario, ronda 29): con GESTACION_REAL, la dote del hijo y el costo se fijan al CONCEBIR. La dote
    # sale de la madre ese día y queda apartada (el feto se nutre en la gestación); se entrega al nacer. Si la madre muere
    # gestando, se pierde con ella. Sin esto la dote se calculaba al parir y 1 de cada 4 bebés nacía con 0 (ronda 29).
    "GESTACION_DOTE_APARTADA": False,
    # 20261212 (usuario): MEMORIA_SIN_MUERTOS. True: al morir alguien, su renglon se borra de la memoria de
    # intercambios de todos los vivos (reciprocidad y amistad por valor). Antes los muertos se quedaban para siempre,
    # ocupaban lugares entre los 5 candidatos a amigo y entraban a la muestra de los percentiles de amistad y olvido.
    "MEMORIA_SIN_MUERTOS": False,
    # 20261214 (usuario, ajustes a la amistad y la memoria). Cada uno con su interruptor, apagado por omisión.
    # VALOR_DANO_COMPLETO (punto 1): en el valor neto de la amistad se anota el monto completo de un intercambio negativo
    #   de Social o Estima, sin recortarlo al piso de 0 del satisfactor de quien recibe. El satisfactor sigue con piso 0.
    #   Los conteos de reciprocidad (buenas y total) no cambian.
    "VALOR_DANO_COMPLETO": False,
    # VALOR_EN_ENERGIA (punto 5): el Social y la Estima de cada intercambio se convierten a unidades de energía antes de
    #   sumarse al valor neto, con la regla del 27 nov 2026 (ruta y PIB): Social × 0.06·κ, Estima × 0.04·κ.
    "VALOR_EN_ENERGIA": False,
    # AMISTAD_CIERRE_POR_MUERTE (punto 6, registro completo de cada amistad): al morir alguien, sus amistades se
    #   cierran ese día con la causa 'examigo_muerte' y el muerto sale de la lista de amigos de los vivos (antes se
    #   quedaba en la lista, ocupaba cupo y salía después registrado como olvido o cupo). Además se registra el inicio
    #   de la amistad progenitor-hijo como 'amigo_primero' en relaciones_*.csv (antes no tenía fila de inicio).
    "AMISTAD_CIERRE_POR_MUERTE": False,
    # AMISTAD_SALE_VALOR_NEGATIVO (punto 7): en la revisión semanal, un amigo cuyo valor neto es menor que 0 deja de
    #   serlo, con la causa 'examigo_valor_negativo'. Respeta la misma protección de gracia que el corte del 10 %.
    "AMISTAD_SALE_VALOR_NEGATIVO": False,
    # REGISTRO_CUPO_SEMANAL (punto 8): una fila por semana en cupo_semanal_S*.csv con el cupo de cada decil, el
    #   promedio de amigos por persona, cuántos llegaron a su cupo y las amistades perdidas por cupo esa semana.
    "REGISTRO_CUPO_SEMANAL": False,
    # 20260716 INSTRUMENTO: 0 = desactivado. k > 0 = volcar diagnóstico de
    # contactos cada k ticks (una fila por agente vivo). Usar 50 en la corrida
    # piloto de calibración; volver a 0 para producción.
    "DIAG_CONTACTOS_INTERVAL": 0,   # 20260717 FIX-R12: apagado por defecto (era 50 para calibración). Poner 50 sólo en pilotos.
    "UMBRAL_AMISTAD_NETLOGO": 30,
    # NUEVO PARÁMETRO: Tipo de normalización
    # 20260802 (corrección de consistencia, petición del usuario): default
    # cambiado de "promedios" a "percentiles". Es lo que usa el OFAT real vía
    # el menú interactivo (ver Guia_Escenarios_Simulacion.md); el default
    # anterior contradecía la configuración experimental. Con "percentiles",
    # cada factor de Rm/Rr (energia_factor, seguridad_factor, edad_factor...)
    # se normaliza a un cuantil [0,1] antes de sumarse — misma varianza para
    # todos, mismo peso implícito. Con "promedios" (valor/media, sin acotar)
    # el peso de cada factor en la suma queda determinado por su dispersión
    # relativa empírica, no por una elección deliberada. Ver changelog
    # "20260802 — normalizacion_tipo" para el experimento A/D/I/J/M/N que
    # verifica si el Hallazgo 2 se sostiene bajo este cambio.
    "normalizacion_tipo": "percentiles",
    # NUEVO PARÁMETRO: Umbral de muertes para transición a fase dinámica
    "UMBRAL_MUERTES_KAPLAN_MEIER": 15,
    # NUEVO PARÁMETRO: Edad objetivo para promedio inicial
    "edad_objetivo": 33.5,  # Valor por defecto en años
    # ======================================================================
    # 🆕 NUEVOS PARÁMETROS PARA DENSIDAD POBLACIONAL COMO FACTOR DE ESTRÉS
    # ======================================================================
    # Radio para cálculo de densidad (en celdas)
    "DENSITY_RADIUS": 3,
    # Umbral máximo saludable (agentes por área del radio)
    # Basado en Sphere Handbook 2018: 3.5 m² mínimo por persona
    # Asumiendo cada celda = 4 m² (espacio vital básico)
    # Umbral = 0.25 agentes por celda ≈ 1 agente por 4 celdas ≈ 16 m²/agente
    "density_threshold": 0.25,
    # Penalización máxima por densidad alta en Security (0-100)
    "DENSITY_PENALTY_SECURITY_MAX": 30.0,
    # Penalización máxima por densidad alta en Social (0-100)
    "DENSITY_PENALTY_SOCIAL_MAX": 20.0,
    # Factor de reducción de velocidad en áreas densas (0-1)
    # 1.0 = velocidad normal, 0.1 = muy lento
    "DENSITY_SPEED_REDUCTION_MAX": 0.4,
}

# ======================================================================
# FASE 1 — SISTEMA DE BUFFER I/O: ESCRITURA EN LOTE PARA MÁXIMO RENDIMIENTO
# ======================================================================
# MOTIVO: Abrir y cerrar archivos miles de veces por simulación genera una
#         latencia de I/O que puede ser mayor que el cómputo real de la
#         simulación. Este sistema acumula todas las filas en RAM y las
#         vuelca al disco UNA SOLA VEZ al finalizar cada simulación.
# RESTRICCIÓN: NO modifica ninguna lógica medular del modelo.
# ======================================================================

def _buf_fila(model, archivo, encabezado, fila_str):
    """
    Añade una fila al buffer en memoria del modelo.
    Si el modelo no tiene buffer (compatibilidad), escribe directamente.
    """
    if hasattr(model, '_io_buf'):
        if archivo not in model._io_buf:
            model._io_buf[archivo] = {'enc': encabezado, 'filas': []}
        model._io_buf[archivo]['filas'].append(fila_str)
    else:
        # Fallback: escritura directa (comportamiento original)
        if not os.path.exists(archivo):
            with open(archivo, 'w', encoding='utf-8') as f:
                f.write(encabezado + '\n')
        with open(archivo, 'a', encoding='utf-8') as f:
            f.write(fila_str + '\n')


def flush_io_buffers(model, verbose=True):
    """
    Vuelca al disco TODOS los buffers pendientes del modelo en una sola operación.

    20260729 FIX-X (volcado periódico): ahora puede llamarse VARIAS veces durante
    la corrida, no solo al final. Es seguro: abre en modo 'a' (append) y escribe
    el encabezado únicamente si el archivo no existe todavía. El parámetro
    verbose=False silencia el mensaje para los volcados periódicos, que de otro
    modo saturarían la consola.
    """
    if not hasattr(model, '_io_buf'):
        return
    archivos_escritos = 0
    filas_escritas = 0
    for archivo, data in model._io_buf.items():
        filas = data['filas']
        if not filas:
            continue
        escribir_enc = not os.path.exists(archivo)
        with open(archivo, 'a', encoding='utf-8') as f:
            if escribir_enc:
                f.write(data['enc'] + '\n')
            f.write('\n'.join(filas) + '\n')
        archivos_escritos += 1
        filas_escritas += len(filas)
    model._io_buf = {}  # Limpiar buffer tras volcado
    if verbose:
        print(f"✓ [I/O] Buffer volcado: {filas_escritas} filas en {archivos_escritos} archivos.")


def merge_sim_files(sim_start_time, sim_ids):
    """
    FASE 3 — Combina los archivos por-simulación en archivos ACUMULADO_*.
    Llamar después de completar todas las simulaciones (paralelas o secuenciales).
    """
    prefijos = [
        'datos_simulacion',
        'muertes',
        'parches_transito',
        'tabla_tiempo_real',
        'parametros_simulacion',
        'cambios_energia',
        'relaciones',
        'diagnostico_demografico',
        'embudo_reproduccion',
        'exposicion_edad',
        'perfil_muerte',
        'perfil_vivos_por_edad',
        'exposicion_edad_hijos',
        'mercado_seguridad',  # 20261004
        'regalos_menores',  # 20261007
        'cruces_umbral',  # 20261007
        'censo_final',  # 20261007
        'extraccion_cooperativa',  # 20261008
        'factor_tecnologico',  # 20261010
        'adopciones_tecnologia',  # 20261010
        'agentes_por_nivel',  # 20261010
        'agentes_foto', 'partos_dote',  # 20261010
        'capacidad_carga',  # 20261010
        'diagnostico_cosecha',  # 20261014
        'parches_tipo',  # 20261014
        'social_estima_relacion',  # 20261126
    ]
    print(f"\n{'='*60}")
    print("FASE 3 — FUSIONANDO ARCHIVOS POR SIMULACIÓN...")
    print(f"{'='*60}")
    for prefijo in prefijos:
        archivo_out = f"{prefijo}_ACUMULADO_{sim_start_time}.csv"
        encabezado_escrito = os.path.exists(archivo_out)
        filas_fusionadas = 0
        # ==================================================================
        # 20260716 FIX-E: fusionar también archivos huérfanos por timestamp.
        # ------------------------------------------------------------------
        # MOTIVO: la versión anterior solo abría f"{prefijo}_S{sid}_{sim_start_time}.csv".
        #   Cualquier archivo escrito con otro timestamp (p. ej. el del
        #   constructor, ver FIX-A1) quedaba huérfano para siempre y sus datos
        #   nunca llegaban al ACUMULADO. FIX-A1 elimina la causa, pero este
        #   barrido recupera los huérfanos de corridas anteriores y protege
        #   contra cualquier desfase futuro.
        # CAMBIO: tras el barrido por timestamp exacto se hace un segundo pase
        #   con glob sobre f"{prefijo}_S*_*.csv"; se fusiona lo que quede.
        # ==================================================================
        archivos_a_fusionar = []
        for sid in sim_ids:
            archivo_sim = f"{prefijo}_S{sid:04d}_{sim_start_time}.csv"
            if os.path.exists(archivo_sim):
                archivos_a_fusionar.append(archivo_sim)

        # Segundo pase: huérfanos con timestamp distinto al del lote
        for huerfano in sorted(glob.glob(f"{prefijo}_S*_*.csv")):
            if huerfano not in archivos_a_fusionar:
                archivos_a_fusionar.append(huerfano)
                print(f"  ↪ Huérfano recuperado: {huerfano}")

        for archivo_sim in archivos_a_fusionar:
            with open(archivo_sim, 'r', encoding='utf-8') as fin:
                lineas = fin.readlines()
            if not lineas:
                os.remove(archivo_sim)
                continue
            with open(archivo_out, 'a', encoding='utf-8') as fout:
                if not encabezado_escrito:
                    fout.write(lineas[0])   # encabezado (primera línea)
                    encabezado_escrito = True
                fout.writelines(lineas[1:])  # datos sin encabezado
            filas_fusionadas += len(lineas) - 1
            # 20260716 FIX-E: solo se borra tras confirmar la escritura.
            os.remove(archivo_sim)  # eliminar temporal
        if filas_fusionadas > 0:
            print(f"  ✓ {archivo_out}  ({filas_fusionadas} filas)")
    print(f"{'='*60}\n")

# ======================================================================
# DICCIONARIO GLOBAL PARA ALMACENAR VECTORES DE EDADES POR CONFIGURACIÓN
# ======================================================================
# Almacena vectores de edades generados para reutilización
# Clave: (n_agentes, edad_objetivo) — SIN LA SEMILLA. Es a propósito
# (garantiza que varias sims de un mismo lote OFAT compartan el mismo
# vector inicial cuando así se quiere, ver docstring de
# generar_edades_ajustadas), pero tiene una consecuencia que ya causó
# resultados mal interpretados más de una vez (20260815-16, ver
# changelog_maslow_v3.md): si se corren VARIAS SEMILLAS DISTINTAS en el
# MISMO proceso de Python (ej. un script con `for semilla in [...]:`
# llamando run_simulation_optimizada varias veces), solo la primera
# llamada con cada (n_agentes, edad_objetivo) genera un vector fresco a
# partir de esa semilla — las siguientes, aunque cambien la semilla con
# random.seed(), heredan el vector YA CACHEADO de la primera. Para
# comparar semillas como si fueran poblaciones iniciales independientes,
# cada semilla debe correr en su PROPIO proceso de Python (o pasar
# usar_cache=False explícitamente a generar_edades_ajustadas).
# Valor: lista de edades en días
EDADES_CACHE = {}

# ======================================================================
# FUNCIÓN PARA AJUSTAR EDADES CON PROMEDIO EXACTO (MODIFICADA PARA CACHE)
# ======================================================================

def generar_edades_ajustadas(n_agentes, edad_objetivo, usar_cache=True,
                               vector_precalculado=None):
    """
    Genera una lista de edades (en años) con promedio exactamente igual a edad_objetivo.
    Usa cache para reutilizar vectores de edades con la misma configuración.

    20260708 BUG-FIX: Si vector_precalculado no es None, lo devuelve directamente.
    Esto garantiza que todas las sims del lote usen el mismo vector inicial.

    Args:
        n_agentes (int): Numero de agentes
        edad_objetivo (float): Edad promedio objetivo en anos
        usar_cache (bool): Si True, usa cache de edades ya generadas
        vector_precalculado (list|None): Si se proporciona, se usa directamente

    Returns:
        list: Lista de edades en días (convertidas desde años)
    """
    # 20260708 BUG-FIX-B: usar vector del pool initializer si disponible
    if vector_precalculado is None and _WORKER_VEC_EDADES is not None:
        vector_precalculado = _WORKER_VEC_EDADES

    # Si se proporciona vector pre-calculado, usarlo directamente
    if vector_precalculado is not None:
        print(f"  ✓ Usando vector de edades compartido ({len(vector_precalculado)} agentes)")
        return list(vector_precalculado)

    cache_key = (n_agentes, edad_objetivo)

    if usar_cache and cache_key in EDADES_CACHE:
        print(f"📋 Usando vector de edades desde cache para {n_agentes} agentes, edad objetivo {edad_objetivo} años")
        return EDADES_CACHE[cache_key].copy()

    # PASO 1: Generación aleatoria inicial (en años)
    # 20261127 (decisión del usuario, punto 2 del Listado): reparto PAREJO Y SIMÉTRICO alrededor de la edad objetivo,
    # de (objetivo - a) a (objetivo + a) con a = min(objetivo, 99 - objetivo); así media y mediana coinciden. Antes se
    # sorteaba de 0 a 99 y se desplazaba hasta la media; con objetivo 12 quedaban unos 52 de 100 fundadores en edad 0.
    _a = min(edad_objetivo, 99 - edad_objetivo)
    edades_años = [random.uniform(edad_objetivo - _a, edad_objetivo + _a) for _ in range(n_agentes)]

    # PASO 2: Cálculo del desfase inicial
    promedio_actual = sum(edades_años) / n_agentes
    desfase = edad_objetivo - promedio_actual

    # PASO 3: Aplicación del ajuste primario
    edades_ajustadas = [edad + desfase for edad in edades_años]

    # PASO 4: Corrección iterativa de límites (0-99 años)
    max_iteraciones = 20  # Límite de seguridad
    for iteracion in range(max_iteraciones):
        corregido = False

        # Aplicar límites 0 y 99
        for i in range(n_agentes):
            if edades_ajustadas[i] < 0:
                edades_ajustadas[i] = 0
                corregido = True
            elif edades_ajustadas[i] > 99:
                edades_ajustadas[i] = 99
                corregido = True

        # Si no se necesitaron correcciones, salir
        if not corregido:
            break

        # Recalcular y reaplicar desfase para mantener el promedio
        nuevo_promedio = sum(edades_ajustadas) / n_agentes
        nuevo_desfase = edad_objetivo - nuevo_promedio

        if abs(nuevo_desfase) < 0.0001:  # Precisión suficiente
            break

        edades_ajustadas = [e + nuevo_desfase for e in edades_ajustadas]

    # PASO 5: Verificación final
    promedio_final = sum(edades_ajustadas) / n_agentes
    error = abs(promedio_final - edad_objetivo)

    # MOSTRAR VECTOR DE EDADES INICIALES (una sola ocasión)
    print("\n" + "=" * 60)
    print("VECTOR DE EDADES INICIALES GENERADO (en años):")
    print("=" * 60)

    # Mostrar el vector formateado para mejor legibilidad
    print(f"Número de agentes: {n_agentes}")
    print(f"Edad objetivo: {edad_objetivo:.2f} años")
    print(f"Promedio obtenido: {promedio_final:.6f} años")
    print(f"Diferencia: {error:.6f} años")
    print("\nValores individuales (en años):")

    # Mostrar en formato de columnas para mejor legibilidad
    columnas = 10  # Número de columnas para mostrar
    for i in range(0, len(edades_ajustadas), columnas):
        linea = edades_ajustadas[i:i + columnas]
        valores_formateados = [f"{v:6.2f}" for v in linea]
        print("  " + " ".join(valores_formateados))

    # Mostrar estadísticas
    print(f"\nEstadísticas del vector:")
    print(f"  Mínimo: {min(edades_ajustadas):.2f} años")
    print(f"  Máximo: {max(edades_ajustadas):.2f} años")
    print(f"  Rango: {max(edades_ajustadas) - min(edades_ajustadas):.2f} años")
    print(f"  Desviación estándar: {np.std(edades_ajustadas):.2f} años")
    print("=" * 60 + "\n")

    if error > 0.001:
        print(f"⚠️ Advertencia: Diferencia en promedio final: {error:.6f} años")

    # PASO 6: Convertir a días para compatibilidad con el modelo
    edades_en_dias = [edad * 365 for edad in edades_ajustadas]

    # Almacenar en cache para reutilización
    EDADES_CACHE[cache_key] = edades_en_dias.copy()
    print(f"📋 Vector de edades almacenado en cache para reutilización (clave: {cache_key})")

    return edades_en_dias

# ======================================================================
# FUNCIONES AUXILIARES DE TRADUCCIÓN (NETLOGO a Python) - COMPLETAS
# ======================================================================

def _en_vecindad(p1, p2, tipo):
    """20261128: True si las celdas p1 y p2 son vecinas según `tipo` (VECINDAD_INTERCAMBIO), incluida la misma celda.
    Mundo plano: sin bordes unidos, la diferencia de coordenadas es directa."""
    if p1 is None or p2 is None:
        return False
    dx, dy = abs(p1[0] - p2[0]), abs(p1[1] - p2[1])
    if tipo == "von_neumann":
        return dx + dy <= 1
    if tipo == "moore2":
        return max(dx, dy) <= 2
    return max(dx, dy) <= 1  # moore


def _es_padre_hijo(a, b):
    """20261128 (reproducción con pareja): True si uno es progenitor del otro. Cada agente guarda sus progenitores en
    `padres` (uno, o dos con ReproduccionSexual); `parent` es el primero, por compatibilidad."""
    return a in getattr(b, 'padres', ()) or b in getattr(a, 'padres', ())


def _son_hermanos(a, b):
    """20261128: True si a y b comparten al menos un progenitor (medios hermanos incluidos)."""
    if a is b:
        return False
    pb = getattr(b, 'padres', ())
    return any(p in pb for p in getattr(a, 'padres', ()))


def _get_agent_by_id(schedule, agent_id):
    """
    OPT-4: Busca en _agentes_dict del modelo si esta disponible (O(1)), sino escanea (O(N)).

    ==========================================================================
    20260717 FIX-O3: el fallback lineal ahora es alcanzable.
    --------------------------------------------------------------------------
    MOTIVO: la guarda era `hasattr(model, '_agentes_dict')`, que sólo comprueba
        que el ATRIBUTO EXISTA, no que contenga algo. Como el diccionario se
        creaba vacío y nunca se poblaba (ver FIX-O1), esta rama devolvía None
        en el 100% de las llamadas y el escaneo lineal de respaldo —escrito
        justo debajo— era código muerto: inalcanzable por construcción.
        Una caché vacía se comportaba igual que "el agente no existe".
    CAMBIO: (a) se exige que el diccionario tenga contenido para usarlo; (b) si
        el id no está en la caché, se cae al escaneo lineal en vez de rendirse,
        y se repuebla la caché con lo encontrado. Así, un fallo de la caché
        degrada el rendimiento pero nunca la corrección.
    ==========================================================================
    """
    # Buscar el modelo a traves del schedule o de los agentes
    model = getattr(schedule, 'model', None)
    if model is None:
        for a in schedule.agents:
            model = getattr(a, 'model', None)
            if model:
                break

    # 20260717 FIX-O3: usar la caché sólo si tiene contenido.
    cache = getattr(model, '_agentes_dict', None) if model else None
    if cache:
        encontrado = cache.get(agent_id)
        if encontrado is not None:
            return encontrado
        # Ausente de la caché: puede estar desactualizada. No rendirse aquí.

    # Fallback: scan lineal (20260717 FIX-O3: ahora sí alcanzable)
    for agent in schedule.agents:
        if agent.unique_id == agent_id:
            # Repoblar la caché para que el siguiente lookup sea O(1)
            if cache is not None:
                cache[agent_id] = agent
            return agent
    return None
def _cuantil_interpolado(valor, valores_ordenados):
    """
    Cuantil interpolado de `valor` dentro de `valores_ordenados` (ya debe
    venir ordenada, ascendente). Extraído el 20260810 para reutilizar el
    mismo cálculo que ya hacían por separado `_calcular_probabilidad_muerte_
    netlogo` y `_calcular_probabilidad_reproduccion_netlogo` (el ranking
    viejo) — y que ahora también usa la fórmula híbrida de FIX-AE/FIX-AF
    (rank/n × nivel_semilla/nivel_actual). Mismo algoritmo de siempre, sin
    cambios de comportamiento: interpolación lineal entre el valor de abajo
    y el de arriba en la lista ordenada.

    Devuelve un número en [0, 1]; 0.5 si la lista está vacía.
    """
    n = len(valores_ordenados)
    if n == 0:
        return 0.5
    posicion = None
    for i, valor_ref in enumerate(valores_ordenados):
        if valor <= valor_ref:
            if i > 0 and valor > valores_ordenados[i - 1]:
                fraccion = (valor - valores_ordenados[i - 1]) / (valor_ref - valores_ordenados[i - 1])
                posicion = i - 1 + fraccion
            else:
                posicion = i
            break
    if posicion is None:
        posicion = n
    return max(0.0, min(1.0, posicion / n))


def calcular_media(lista_datos):
    """
    Versión corregida que maneja tanto listas como generadores.

    Args:
        lista_datos: Lista, tupla o generador de valores numéricos

    Returns:
        float: Promedio de los valores, o 0 si la lista está vacía
    """
    # ======================================================================
    # 🆕 CORRECCIÓN: 2026-02-01 - MANEJAR TIPOS DE DATOS MIXTOS
    # ======================================================================
    # MOTIVO: Algunas funciones pasan generadores que se consumen
    # CAMBIO: Convertir siempre a lista para evitar consumo múltiple
    # ======================================================================

    if hasattr(lista_datos, '__iter__') and not isinstance(lista_datos, (list, tuple)):
        # Convertir generador a lista
        lista_datos = list(lista_datos)

    if not lista_datos:
        return 0

    # Verificar que todos los elementos sean numéricos
    datos_validos = []
    for dato in lista_datos:
        try:
            # Intentar convertir a float
            valor = float(dato)
            if not (isinstance(valor, (int, float)) and not isinstance(valor, bool)):
                # Si no es numérico, saltar
                continue
            datos_validos.append(valor)
        except (ValueError, TypeError):
            # Saltar valores no convertibles
            continue

    if not datos_validos:
        return 0

    return sum(datos_validos) / len(datos_validos)


def _mediana_ponderada_por_edad(edad_agente, semilla_individual, campo, sigma):
    """
    20260804 (comparación por cohorte de edad, versión ponderada). Mediana
    simple de siempre, pero cada fundador de la semilla pesa según qué tan
    cerca esté su edad de `edad_agente` — así se usan los ~100 fundadores
    completos en cada comparación (nunca una caja chica y poco confiable),
    sin dejar de ser sensible a la edad.

    Peso gaussiano: exp(-(edad_agente - edad_i)^2 / (2*sigma^2)). `sigma` es
    la desviación estándar de las edades de la propia semilla (no un número
    inventado ni calibrado a mano) — si la semilla está muy repartida en
    edades, "cerca" es un rango más amplio; si está muy agrupada, más
    estricto.

    Devuelve el valor de un fundador real (no interpolado, igual que
    np.median con lista de tamaño impar) donde el peso acumulado cruza el
    50% del peso total, ordenando por el valor del campo.
    """
    if not semilla_individual:
        return 0.0

    sigma_efectivo = sigma if sigma and sigma > 0 else 1.0
    pares = []
    for fundador in semilla_individual:
        dist = edad_agente - fundador['edad_dias']
        peso = exp(-(dist * dist) / (2.0 * sigma_efectivo * sigma_efectivo))
        pares.append((fundador[campo], peso))

    pares.sort(key=lambda p: p[0])
    peso_total = sum(p[1] for p in pares)

    if peso_total <= 0:
        # Todos los pesos colapsaron a ~0 (agente muy lejos en edad de TODA
        # la semilla, caso extremo) — respaldo: mediana simple sin ponderar.
        valores = sorted(p[0] for p in pares)
        n = len(valores)
        return valores[n // 2] if n % 2 == 1 else (valores[n // 2 - 1] + valores[n // 2]) / 2.0

    mitad = peso_total / 2.0
    acumulado = 0.0
    for valor, peso in pares:
        acumulado += peso
        if acumulado >= mitad:
            return valor
    return pares[-1][0]

#20260201 elimine def calcular_moda(lista_datos):

def _safe_mean(data):
    """Implementa max list 1e-6 (mean [x] of turtles) de NetLogo."""
    mean_val = calcular_media(data)
    return max(1e-6, mean_val)

# 20260129 se elimina _safe_max

def box_count_agents(agent_positions, grid_size, box_size):
    if not agent_positions:
        return 0

    occupied_boxes = set()

    for x, y in agent_positions:
        box_x = int(x // box_size)
        box_y = int(y // box_size)
        occupied_boxes.add((box_x, box_y))

    return len(occupied_boxes)

def calcular_fractalidad(model):
    if not model.GenerateGraphs:
        return 0

    agent_positions = [a.pos for a in model.schedule.agents]
    if not agent_positions:
        return 0

    grid_size = model.grid.width

    all_sizes = np.array([1, 2, 4, 8, 16, 32])
    sizes = all_sizes[all_sizes <= grid_size].tolist()

    if len(sizes) < 2:
        return 0

    counts = [box_count_agents(agent_positions, grid_size, s) for s in sizes]

    log_sizes = np.log10(sizes)
    log_counts = np.array([np.log10(c) if c > 0 else 0 for c in counts])

    n = len(log_sizes)
    sum_x = np.sum(log_sizes)
    sum_y = np.sum(log_counts)
    sum_xy = np.sum(log_sizes * log_counts)
    sum_x2 = np.sum(log_sizes * log_sizes)

    denominator = (n * sum_x2 - sum_x * sum_x)

    if denominator == 0:
        return 0

    slope = (n * sum_xy - sum_x * sum_y) / denominator

    return round(np.abs(slope), 4)

# ======================================================================
# FUNCIONES PARA ACUMULAR 30 SIMULACIONES EN LOS MISMOS ARCHIVOS
# ======================================================================

def inicializar_csv_tabla_tiempo_real(sim_id, sim_start_time):
    """
    202602171900 - NUEVA FUNCIÓN: INICIALIZAR CSV DE TABLA DE REPORTE EN TIEMPO REAL
    MOTIVO: La tabla impresa en consola (📊 TABLA DE REPORTE EN TIEMPO REAL) no se persistía
            en ningún archivo. Esta función crea el archivo CSV con el encabezado correcto,
            replicando exactamente las 20 columnas de la tabla de consola más las columnas
            de identificación de simulación.
    CAMBIO: Función nueva, no modifica ninguna funcionalidad existente.
    ARCHIVOS DE REFERENCIA: run_simulation_optimizada() — bloque de impresión de tabla.
    INTEGRACIÓN: Debe llamarse una vez al inicio de run_simulation_optimizada(),
                 después de crear el modelo y antes del bucle principal.

    OPT FASE 1/2: Nombre de archivo cambiado a por-simulación para soportar paralelismo.
    La fusión en archivo ACUMULADO se realiza en merge_sim_files().

    Args:
        sim_id (int|str): Identificador de la simulación actual.
        sim_start_time (str): Marca de tiempo de inicio (formato AAAAMMDD_HHMMSS),
                              usada para construir el nombre del archivo acumulativo.

    Returns:
        str: Ruta del archivo CSV creado/existente.
    """
    # OPTIMIZACIÓN FASE 2: Archivo por-simulación para soporte de paralelismo
    archivo = f"tabla_tiempo_real_S{sim_id:04d}_{sim_start_time}.csv"

    # ======================================================================
    # ESCRIBIR ENCABEZADO SOLO SI EL ARCHIVO NO EXISTE
    # Mismo patrón que registrar_datos_netlogo_acumulativo() y demás funciones
    # de registro acumulativo del modelo.
    # ======================================================================
    if not os.path.exists(archivo):
        with open(archivo, 'w', encoding='utf-8') as f:
            # Columnas de identificación de simulación y lote
            f.write("Simulacion_ID,Inicio,")
            # Columnas que replica exactamente la tabla de consola (mismo orden que el print)
            f.write("Tick,")
            f.write("Poblacion,")
            f.write("Muertes_Acumuladas,")
            f.write("Nacimientos_Acumulados,")
            f.write("Sistema_Referencia,")
            f.write("Edad_Promedio_Anos,")
            f.write("Edad_Maxima_Anos,")
            f.write("Total_Trucks,")
            f.write("Total_Wrench,")
            f.write("Gini_Material,")
            f.write("CV_Relacional,")
            f.write("Densidad_Promedio,")
            f.write("Penalizacion_Security,")
            f.write("Penalizacion_Social,")
            f.write("P_Muerte_Promedio,")
            f.write("P_Reproduccion_Promedio,")
            f.write("Renovables_Restantes,")
            f.write("No_Renovables_Restantes,")
            f.write("Referencia_P75_Anos,")
            f.write("Desviacion_Edad_Promedio,")
            # 20260719 FIX-S4: totales agregados de necesidades de la población
            f.write("Total_Energy,")
            f.write("Total_Security,")
            f.write("Total_Social,")
            f.write("Total_Esteem\n")

    return archivo

def registrar_fila_tabla_tiempo_real(archivo, sim_id, sim_start_time, step,
                                     current_population, muertes_acumuladas,
                                     nacimientos_acumulados, sistema_referencia,
                                     edad_promedio, edad_maxima,
                                     total_trucks, total_wrench,
                                     gini_actual, cv_actual,
                                     densidad_promedio,
                                     penalizacion_security, penalizacion_social,
                                     prob_muerte_prom, prob_repro_prom,
                                     recursos_renovables, recursos_no_renovables,
                                     referencia_p75, desviacion_edad,
                                     total_energy=0.0, total_security=0.0,
                                     total_social=0.0, total_esteem=0.0):  # 20260719 FIX-S4
    """
    202602171900 - NUEVA FUNCIÓN: REGISTRAR UNA FILA EN EL CSV DE TABLA DE REPORTE EN TIEMPO REAL
    MOTIVO: Función companion de inicializar_csv_tabla_tiempo_real(). Escribe una fila
            con los mismos valores que se imprimen en consola en el bucle principal de
            run_simulation_optimizada(), sin alterar la impresión en consola existente.
    CAMBIO: Función nueva, no modifica ninguna funcionalidad existente.
    PATRÓN: Mismo que registrar_cambio_energia_acumulativo() y similares:
            verificar encabezado → append de la fila → cierre inmediato del archivo.
    INTEGRACIÓN: Debe llamarse inmediatamente después de cada print() de la tabla
                 en run_simulation_optimizada() — tanto el tick 0 como cada período.

    Args:
        archivo (str): Ruta del archivo CSV devuelta por inicializar_csv_tabla_tiempo_real().
        sim_id (int|str): Identificador de la simulación actual.
        sim_start_time (str): Marca de tiempo de inicio del lote.
        step (int): Tick actual de la simulación.
        current_population (int): Número de agentes vivos en este tick.
        muertes_acumuladas (int): Total de muertes acumuladas (len(muertes_edad_acumuladas)).
        nacimientos_acumulados (int): Total de nacimientos acumulados (num_crias_actual).
        sistema_referencia (str): "REF_FIJA" o "ANTIGUO".
        edad_promedio (float): Edad promedio de la población en años.
        edad_maxima (float): Edad máxima en la población en años.
        total_trucks (int): Conteo de agentes con shape="truck".
        total_wrench (int): Conteo de agentes con shape="wrench".
        gini_actual (float): Índice Gini material actual.
        cv_actual (float): Coeficiente de variación relacional actual.
        densidad_promedio (float): Densidad local promedio (agentes/celda).
        penalizacion_security (float): Penalización de seguridad por densidad (promedio).
        penalizacion_social (float): Penalización social por densidad (promedio).
        prob_muerte_prom (float): Probabilidad de muerte promedio poblacional.
        prob_repro_prom (float): Probabilidad de reproducción promedio poblacional.
        recursos_renovables (float): Total de recursos renovables restantes.
        recursos_no_renovables (float): Total de recursos no renovables restantes.
        referencia_p75 (float): Percentil 75 de la referencia fija, en años.
        desviacion_edad (float): Desviación de la edad media vs referencia P75, en años.

    Returns:
        None
    """
    # ======================================================================
    # VERIFICAR QUE EL ARCHIVO EXISTE (protección ante llamada fuera de orden)
    # Si no existe (por ejemplo si se llamó sin inicializar), crearlo con encabezado.
    # ======================================================================
    if not os.path.exists(archivo):
        inicializar_csv_tabla_tiempo_real(sim_id, sim_start_time)

    # ======================================================================
    # CONSTRUIR LA FILA CON TODOS LOS VALORES
    # El orden de los campos replica exactamente el orden de las columnas del
    # encabezado escrito en inicializar_csv_tabla_tiempo_real().
    # ======================================================================
    fila = [
        sim_id,                         # Simulacion_ID
        sim_start_time,                 # Inicio
        step,                           # Tick
        current_population,             # Poblacion
        muertes_acumuladas,             # Muertes_Acumuladas
        nacimientos_acumulados,         # Nacimientos_Acumulados
        sistema_referencia,             # Sistema_Referencia
        f"{edad_promedio:.6f}",         # Edad_Promedio_Anos (6 decimales para análisis)
        f"{edad_maxima:.6f}",           # Edad_Maxima_Anos
        total_trucks,                   # Total_Trucks
        total_wrench,                   # Total_Wrench
        f"{gini_actual:.6f}",           # Gini_Material
        f"{cv_actual:.6f}",             # CV_Relacional
        f"{densidad_promedio:.6f}",     # Densidad_Promedio
        f"{penalizacion_security:.6f}", # Penalizacion_Security
        f"{penalizacion_social:.6f}",   # Penalizacion_Social
        f"{prob_muerte_prom:.10f}",     # P_Muerte_Promedio (10 decimales, igual que la tabla)
        f"{prob_repro_prom:.10f}",      # P_Reproduccion_Promedio
        f"{recursos_renovables:.0f}",   # Renovables_Restantes
        f"{recursos_no_renovables:.0f}",# No_Renovables_Restantes
        f"{referencia_p75:.6f}",        # Referencia_P75_Anos
        f"{desviacion_edad:.6f}",       # Desviacion_Edad_Promedio
        # 20260719 FIX-S4: totales de necesidades de la población
        f"{total_energy:.2f}",          # Total_Energy
        f"{total_security:.2f}",        # Total_Security
        f"{total_social:.2f}",          # Total_Social
        f"{total_esteem:.2f}",          # Total_Esteem
    ]

    # ======================================================================
    # OPTIMIZACIÓN FASE 1: En lugar de abrir/escribir/cerrar el archivo por
    # cada llamada, se usa el sistema de buffer del modelo. El archivo real
    # se escribe a disco una sola vez al finalizar la simulación (flush_io_buffers).
    # El encabezado se pasa para que el buffer lo utilice si el archivo es nuevo.
    # ======================================================================
    # Reconstruir encabezado para el buffer (idéntico al de inicializar_csv_tabla_tiempo_real)
    # 20260719 FIX-S4: encabezado del buffer ampliado con los totales de necesidades
    _enc = ("Simulacion_ID,Inicio,Tick,Poblacion,Muertes_Acumuladas,Nacimientos_Acumulados,"
            "Sistema_Referencia,Edad_Promedio_Anos,Edad_Maxima_Anos,Total_Trucks,Total_Wrench,"
            "Gini_Material,CV_Relacional,Densidad_Promedio,Penalizacion_Security,Penalizacion_Social,"
            "P_Muerte_Promedio,P_Reproduccion_Promedio,Renovables_Restantes,No_Renovables_Restantes,"
            "Referencia_P75_Anos,Desviacion_Edad_Promedio,"
            "Total_Energy,Total_Security,Total_Social,Total_Esteem")
    # Usar archivo proveniente de inicializar_csv_tabla_tiempo_real
    # (ya contiene el nombre por-simulación)
    fila_str = ",".join(str(x) for x in fila)

    # Obtener model desde el contexto: archivo contiene el nombre con sim_id incrustado,
    # pero necesitamos el objeto model para el buffer. Se pasa implícitamente a través
    # del módulo de funciones de registro. Como fallback, escritura directa.
    # NOTA: registrar_fila_tabla_tiempo_real se llama desde run_simulation_optimizada
    # donde `model` está en scope. Se usa la escritura directa como fallback seguro,
    # ya que esta función es llamada con baja frecuencia (cada periodo_reporte ticks).
    with open(archivo, 'a', encoding='utf-8') as f:
        f.write(fila_str + "\n")

def registrar_datos_netlogo_acumulativo(model, sim_id, variable_independiente_nombre=None,
                                        variable_independiente_valor=None):
    """Versión que acumula múltiples simulaciones en el mismo archivo"""
    # ======================================================================
    # 🆕 MODIFICACIÓN: ELIMINAR GENERACIÓN DE ARCHIVOS CHECKPOINT Y REFERENCIA
    # ======================================================================
    # MOTIVO: Eliminar los archivos checkpoint_sim1_tick2000_*.csv,
    #         resumen_final_sim1_*.csv y referencia_fija_sim1_*.csv
    # CAMBIO: Eliminar cualquier código que genere estos archivos
    # NOTA: Esta función no genera esos archivos, se mantiene sin cambios
    #       excepto por la eliminación de prints de debug
    # ======================================================================

    # OPTIMIZACIÓN FASE 2: Archivo por-simulación para soporte de paralelismo
    archivo = f"datos_simulacion_S{sim_id:04d}_{model.sim_start_time}.csv"

    # Calcular métricas — OPTIMIZACIÓN FASE 1: UN SOLO BUCLE sobre agentes_vivos
    # Reemplaza ~10 llamadas sum()/calcular_media() separadas que cada una
    # recorrían la lista completa.
    agentes_vivos = model.get_agentes_vivos()
    total_agentes = len(agentes_vivos)

    # Inicializar acumuladores para el bucle único
    pob_0_14 = pob_15_64 = pob_65_plus = 0
    total_trucks = total_wrench = ar_activa = 0
    sum_energia = sum_seguridad = sum_social = sum_estima = 0.0
    sum_hazard_muerte = sum_hazard_repro = 0.0
    sum_edades = 0.0
    densidades_list = []
    pen_security_list = []
    pen_social_list = []
    tiempos_repro_list = []

    for a in agentes_vivos:
        age = a.age
        # Grupos etarios
        if age < 12 * 365:
            pob_0_14 += 1
        elif age < 65 * 365:
            pob_15_64 += 1
        else:
            pob_65_plus += 1
        # Forma
        if a.shape == "truck":
            total_trucks += 1
        elif a.shape == "wrench":
            total_wrench += 1
        # Autorrealización
        if a.autorealizada:
            ar_activa += 1
        # Satisfactores y recursos
        sum_energia += a.recursos
        sum_seguridad += a.satisfactores["Security"]
        sum_social += a.satisfactores["Social"]
        sum_estima += a.satisfactores["Esteem"]
        # Hazards
        sum_hazard_muerte += getattr(a, 'riesgo_acumulado_muerte', 0.0)
        sum_hazard_repro += getattr(a, 'presion_acumulada_reproduccion', 0.0)
        # Edad
        sum_edades += age / 365.0
        # Densidad
        if hasattr(a, 'densidad_local'):
            densidades_list.append(a.densidad_local)
        if hasattr(a, 'penalizacion_densidad_security'):
            pen_security_list.append(a.penalizacion_densidad_security)
        if hasattr(a, 'penalizacion_densidad_social'):
            pen_social_list.append(a.penalizacion_densidad_social)
        # Tiempos de reproducción
        if getattr(a, 'last_reproduction_tick', 0) > 0:
            tiempos_repro_list.append(model.schedule.steps - a.last_reproduction_tick)

    n = total_agentes if total_agentes > 0 else 1  # evitar división por cero
    energia_total    = sum_energia / n    if total_agentes else 0
    seguridad_total  = sum_seguridad / n  if total_agentes else 0
    social_total     = sum_social / n     if total_agentes else 0
    estima_total     = sum_estima / n     if total_agentes else 0

    renovables_count     = sum(1 for _p in model.recursos_renovables if model.renovable_disponible(_p))  # 20261014: con piso, parches con algo extraíble
    no_renovables_count  = sum(1 for recurso in model.recursos_no_renovables.values() if recurso > 0)
    muertos_30ticks = len(model.muertes_recientes_ages)

    # ======================================================================
    # 🆕 NUEVO CÁLCULO: NACIMIENTOS EN LOS ÚLTIMOS 30 TICKS
    # ======================================================================
    # Calcular nacimientos en los últimos 30 ticks de manera análoga a muertos_30ticks
    nacimientos_30ticks = sum(1 for tick_nacimiento in model.nacimientos_recientes
                              if model.schedule.steps - tick_nacimiento <= 30)
    # ======================================================================

    edad_muertos = calcular_media(model.muertes_recientes_ages) if model.muertes_recientes_ages else ""

    # NUEVO: Calcular métricas de desigualdad
    gini_material_actual, cv_relacional_actual, media_materiales, media_relacional = model._calcular_desigualdad()

    # 🆕 CORRECCIÓN: Calcular recursos renovables y no renovables restantes (CORREGIDO)
    renovables_restantes = sum(model.recursos_renovables.values())
    no_renovables_restantes = sum(model.recursos_no_renovables.values())

    # ======================================================================
    # 🆕 NUEVAS COLUMNAS PARA INSTRUMENTACIÓN (MODIFICACIÓN SOLICITADA)
    # ======================================================================
    # Calcular métricas de instrumentación
    hazard_muerte_promedio = 0.0
    hazard_reproduccion_promedio = 0.0
    nacimientos_tick = 0
    muertes_tick = 0
    ratio_nacimientos_muertes = 0.0
    tiempo_medio_reproduccion = 0.0
    tiempo_medio_muerte = 0.0
    poblacion_min = model.poblacion_min if hasattr(model, 'poblacion_min') else total_agentes
    poblacion_max = model.poblacion_max if hasattr(model, 'poblacion_max') else total_agentes
    esperanza_vida_media = 0.0
    edad_media_poblacion = 0.0
    varianza_edad_poblacion = 0.0

    if agentes_vivos:
        # OPTIMIZACIÓN FASE 1: Reutilizar valores ya calculados en el bucle unificado
        hazard_muerte_promedio     = sum_hazard_muerte / n
        hazard_reproduccion_promedio = sum_hazard_repro / n
        edad_media_poblacion       = sum_edades / n
        varianza_edad_poblacion    = (
            float(np.var([a.age / 365.0 for a in agentes_vivos])) if total_agentes > 1 else 0.0
        )

        nacimientos_tick = model.nacimientos_este_tick if hasattr(model, 'nacimientos_este_tick') else 0
        muertes_tick     = model.muertes_este_tick     if hasattr(model, 'muertes_este_tick')     else 0

        if muertes_tick > 0:
            ratio_nacimientos_muertes = nacimientos_tick / muertes_tick
        elif nacimientos_tick > 0:
            ratio_nacimientos_muertes = float('inf')

        if tiempos_repro_list:
            tiempo_medio_reproduccion = sum(tiempos_repro_list) / len(tiempos_repro_list)

        if model.muertes_recientes_tiempos:
            tiempo_medio_muerte = calcular_media(model.muertes_recientes_tiempos)

        if model.muertes_edad_acumuladas:
            esperanza_vida_media = calcular_media([edad / 365.0 for edad in model.muertes_edad_acumuladas])
    # ======================================================================

    # OPTIMIZACIÓN FASE 1: Encabezado como constante (construido una sola vez)
    _ENC_DATOS = (
        "Simulacion_ID,Inicio,nindividuos,VidaPromedio,MuerteProb,ReproduccionProb,LimitCrias,"
        "Natalidad,Nacimientos_30ticks,NoRenovablesTotales,RecursosConcentrados,KillSwitch,"
        "ReproduccionSexual,NeedsGrowthFactor,TortugasConcentradas,Tick,"
        "Poblacion_Total,Total_Trucks,Total_wrench,Energía_avg,Seguridad_avg,"
        "Social_avg,Estima_avg,AR_Activa,AR_Medio_NA,AR_Alto_NA,Tortugas_0-14,"
        "Tortugas_15-64,Tortugas_65+,Muertos_30ticks,Parches_con_renovables,Parches_con_no_renovables,"
        "Renovables_restantes,No_Renovables_restantes,Disponible,Disponible,Disponible,Disponible,"
        "Disponible,Disponible,Edad_muertos,MaxCrias,energiaminima,disminucion,"
        "MuerteNormal,NormalizacionTipo,Sistema_Referencia,Edad_Objetivo,"
        "Gini_Material,CV_Relacional,Media_Material,Media_Relacional,Poblacion_Total,"
        "Densidad_Promedio,Densidad_Maxima,Penalizacion_Security_Prom,Penalizacion_Social_Prom,"
        "Variable_Independiente_Nombre,Variable_Independiente_Valor,"
        "Hazard_Muerte_Promedio,Hazard_Reproduccion_Promedio,Nacimientos_Tick,Muertes_Tick,Ratio_Nacimientos_Muertes,"
        "Tiempo_Medio_Reproduccion,Tiempo_Medio_Muerte,Poblacion_Min,Poblacion_Max,Esperanza_Vida_Media,"
        "Edad_Media_Poblacion,Varianza_Edad_Poblacion,"
        "Referencia_Fija_P75,Ref_Cohorte_0_14,Ref_Cohorte_15_64,Ref_Cohorte_65_plus"
    )

    # ======================================================================
    # 🆕 MODIFICACIÓN: DETERMINAR SISTEMA DE REFERENCIA (REEMPLAZA LÓGICA DE DOS FASES)
    # ======================================================================
    # MOTIVO: Con el nuevo sistema de referencia fija, ya no tenemos fases
    #         Se reemplaza por el valor del percentil 75 congelado
    # CAMBIO:
    #   ANTES: Determinar fase según muertes acumuladas
    #   DESPUÉS: Usar sistema de referencia fija y estadísticas de cohortes
    # ======================================================================

    # Determinar sistema de referencia actual
    if hasattr(model, 'cohortes_referencia'):
        sistema_referencia = "REFERENCIA_FIJA"
        # 🆕 OBTENER ESTADÍSTICAS DE REFERENCIA FIJA
        referencia_p75 = model.cohortes_referencia['percentiles'][
                             'p75'] / 365 if 'percentiles' in model.cohortes_referencia else 0
        ref_cohorte_0_14 = len(model.cohortes_referencia['cohortes_etarias'][
                                   '0_14']) if 'cohortes_etarias' in model.cohortes_referencia else 0
        ref_cohorte_15_64 = len(model.cohortes_referencia['cohortes_etarias'][
                                    '15_64']) if 'cohortes_etarias' in model.cohortes_referencia else 0
        ref_cohorte_65_plus = len(model.cohortes_referencia['cohortes_etarias'][
                                      '65_plus']) if 'cohortes_etarias' in model.cohortes_referencia else 0
    else:
        # Sistema antiguo (por compatibilidad)
        sistema_referencia = "SISTEMA_ANTIGUO"
        referencia_p75 = 0
        ref_cohorte_0_14 = 0
        ref_cohorte_15_64 = 0
        ref_cohorte_65_plus = 0

    # 🆕 CALCULAR ESTADÍSTICAS DE DENSIDAD PARA EL REPORTE
    densidad_promedio = 0.0
    densidad_maxima = 0.0
    penalizacion_security_prom = 0.0
    penalizacion_social_prom = 0.0

    if agentes_vivos:
        # Calcular estadísticas de densidad
        densidades = [a.densidad_local for a in agentes_vivos if hasattr(a, 'densidad_local')]
        penalizaciones_security = [a.penalizacion_densidad_security for a in agentes_vivos
                                   if hasattr(a, 'penalizacion_densidad_security')]
        penalizaciones_social = [a.penalizacion_densidad_social for a in agentes_vivos
                                 if hasattr(a, 'penalizacion_densidad_social')]

        if densidades:
            densidad_promedio = calcular_media(densidades)
            densidad_maxima = max(densidades) if densidades else 0.0

        if penalizaciones_security:
            penalizacion_security_prom = calcular_media(penalizaciones_security)

        if penalizaciones_social:
            penalizacion_social_prom = calcular_media(penalizaciones_social)

    # Construir fila INCLUYENDO Simulacion_ID
    fila = [
        sim_id,
        model.sim_start_time,
        model.num_agents,
        model.EsperanzaVida,  # Nota: aunque la variable se llama EsperanzaVida, ahora representa VidaPromedio
        model.MuerteProb,
        model.ProbabilidadReproduccion,
        model.MaxCrias > 0,
        model.Natalidad,
        nacimientos_30ticks,  # 🆕 CAMBIADO: "" -> nacimientos_30ticks
        model.RecursosNoRenovables,
        model.ConcentratedResources,
        model.KillSwitch,
        model.ReproduccionSexual,
        model.NeedsGrowthFactor,
        model.ConcentratedStart,
        model.schedule.steps,
        total_agentes,
        total_trucks,  # NUEVO: Usar total_trucks calculado
        total_wrench,  # CAMBIADO: Usar total_wrench en lugar de total_persons
        energia_total,  # Nota: Variable contiene promedio, nombre corregido a Energía_avg
        seguridad_total,  # Nota: Variable contiene promedio, nombre corregido a Seguridad_avg
        social_total,  # Nota: Variable contiene promedio, nombre corregido a Social_avg
        estima_total,  # Nota: Variable contiene promedio, nombre corregido a Estima_avg
        ar_activa,
        "",
        "",
        pob_0_14,
        pob_15_64,
        pob_65_plus,
        muertos_30ticks,
        renovables_count,  # Columna 31: Parches_con_renovables
        no_renovables_count,  # Columna 32: Parches_con_no_renovables
        renovables_restantes,  # Columna 33: Renovables_restantes (CORREGIDO)
        no_renovables_restantes,  # Columna 34: No_Renovables_restantes (CORREGIDO)
        "", "", "", "", "", "",
        edad_muertos,
        model.MaxCrias,
        model.energiaminima,
        model.disminucion,
        model.MuerteNormal,
        model.normalizacion_tipo,
        sistema_referencia,  # 🆕 CAMBIADO: fase_ev -> sistema_referencia
        model.edad_objetivo,  # NUEVO: Añadir edad objetivo al final
        # NUEVAS MÉTRICAS DE DESIGUALDAD
        gini_material_actual,
        cv_relacional_actual,
        media_materiales,
        media_relacional,
        total_agentes,
        # NUEVAS MÉTRICAS DE DENSIDAD
        densidad_promedio,
        densidad_maxima,
        penalizacion_security_prom,
        penalizacion_social_prom,
        # NUEVO: Añadir variable independiente
        variable_independiente_nombre if variable_independiente_nombre else "",
        variable_independiente_valor if variable_independiente_valor else "",
        # ======================================================================
        # 🆕 NUEVAS MÉTRICAS DE INSTRUMENTACIÓN (MODIFICACIÓN SOLICITADA)
        # ======================================================================
        hazard_muerte_promedio,
        hazard_reproduccion_promedio,
        nacimientos_tick,
        muertes_tick,
        ratio_nacimientos_muertes,
        tiempo_medio_reproduccion,
        tiempo_medio_muerte,
        poblacion_min,
        poblacion_max,
        esperanza_vida_media,
        edad_media_poblacion,
        varianza_edad_poblacion,
        # ======================================================================
        # 🆕 NUEVAS MÉTRICAS DE REFERENCIA FIJA
        # ======================================================================
        referencia_p75,
        ref_cohorte_0_14,
        ref_cohorte_15_64,
        ref_cohorte_65_plus
        # ======================================================================
    ]

    # OPTIMIZACIÓN FASE 1: Escribir via buffer en RAM, no directamente a disco
    fila_str = ",".join(str(x) for x in fila)
    _buf_fila(model, archivo, _ENC_DATOS, fila_str)

    model.muertes_recientes_ages = []
    # ======================================================================
    # 🆕 RESETEO DE CONTADORES DE TICK (MODIFICACIÓN SOLICITADA)
    # ======================================================================
    if hasattr(model, 'nacimientos_este_tick'):
        model.nacimientos_este_tick = 0
    if hasattr(model, 'muertes_este_tick'):
        model.muertes_este_tick = 0
    # ======================================================================


def registrar_cambio_energia_acumulativo(model, fuente, destino, cantidad, sim_id):
    """OPTIMIZACIÓN FASE 1/2: buffer en RAM + archivo por-simulación"""
    archivo = f"cambios_energia_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = "Simulacion_ID,Inicio,Tick,Fuente,Destino,Cantidad"
    fila = f"{sim_id},{model.sim_start_time},{model.schedule.steps},{fuente},{destino},{abs(cantidad)}"
    _buf_fila(model, archivo, _enc, fila)

# ======================================================================
# NUEVA FUNCIÓN: REGISTRAR PARCHES DE TRÁNSITO
# ======================================================================

def registrar_parches_transito_acumulativo(model, sim_id):
    """Registra datos de parches con mayor tránsito — OPTIMIZACIÓN FASE 1/2: buffer + por-simulación"""
    if model.schedule.steps % model.data_collection_interval != 0 and model.schedule.steps > 0:
        return

    archivo = f"parches_transito_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = "Simulacion_ID,Inicio,Tick,Parche_X,Parche_Y,Visitas,Es_Top_5"

    # OPT-7: iterar solo parches con visitas (subset pre-calculado)
    for (x, y) in model._parches_con_visitas:
        visitas = model.visitas_parches.get((x, y), 0)
        if visitas > 0:
            es_top_5 = 1 if (x, y) in model.es_top_5 else 0
            fila = f"{sim_id},{model.sim_start_time},{model.schedule.steps},{x},{y},{visitas},{es_top_5}"
            _buf_fila(model, archivo, _enc, fila)

# ======================================================================
# 🆕 NUEVA FUNCIÓN: REGISTRAR MUERTES DETALLADAS
# ======================================================================

def registrar_muerte_acumulativo(model, sim_id, agente_id, tick, edad_en_dias, causa, probabilidad_muerte=None):
    """OPTIMIZACIÓN FASE 1/2: buffer en RAM + archivo por-simulación"""
    archivo = f"muertes_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = "Simulacion_ID,Agente_ID,Tick,Edad_Dias,Edad_Anos,Causa,Probabilidad_Muerte,Velocidad"

    edad_anos = edad_en_dias / 365.0

    agente = _get_agent_by_id(model.schedule, agente_id)
    if agente and hasattr(agente, 'probabilidad_muerte_actual'):
        probabilidad_normalizada = agente.probabilidad_muerte_actual
    elif probabilidad_muerte is not None:
        probabilidad_normalizada = probabilidad_muerte
    else:
        probabilidad_normalizada = 0.0
    probabilidad_normalizada = max(0.0, min(1.0, probabilidad_normalizada))

    _vel = agente._report_velocidad_ajustada() if agente is not None and hasattr(agente, '_report_velocidad_ajustada') else float('nan')
    fila = f"{sim_id},{agente_id},{tick},{edad_en_dias},{edad_anos:.6f},{causa},{probabilidad_normalizada:.6f},{_vel:.6g}"
    _buf_fila(model, archivo, _enc, fila)

# ======================================================================
# 20260730 DIAGNÓSTICO DEMOGRÁFICO POR TICK (petición del usuario, ver
# HANDOFF §2 — investigación de la extinción temprana en el piloto de
# Tanda 1). Separa dos posibles fallas de la reproducción: Rᵣ casi cero
# (nadie tiene ganas/condiciones internas) vs. casi nadie llega a cumplir
# la condición de edad+presión acumulada (nadie llega a intentarlo).
# ======================================================================

def registrar_diagnostico_demografico_acumulativo(model, sim_id):
    """Una fila por tick con Rm/Rr promedio, elegibilidad reproductiva y causas de muerte del tick.

    Se llama cada tick desde MaslowModel.step(), inmediatamente después de
    self.schedule.step() (para que probabilidad_muerte_actual/
    probabilidad_reproduccion_actual y los contadores _diag_* del tick ya
    estén actualizados). Buffer en RAM vía _buf_fila, igual que el resto de
    archivos por-simulación — respeta el volcado periódico de FIX-X.
    """
    archivo = f"diagnostico_demografico_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = ("Simulacion_ID,Tick,Poblacion_Viva,Rm_Promedio,Rr_Promedio,"
            "Num_Elegibles_Reproduccion,Edad_Promedio,Num_Edad_Reproductiva,"
            "Nacimientos_Tick,Muertes_FaltaEnergia,Muertes_HazardSemanal,"
            "Muertes_KaplanMeier,Muertes_RuletaRusa,"
            "Muertes_ConEnergyCero,Muertes_ConSecurityCero,"
            "Muertes_ConSocialCero,Muertes_ConEsteemCero")

    agentes_vivos = model.get_agentes_vivos()
    poblacion_viva = len(agentes_vivos)

    rm_prom = calcular_media([a.probabilidad_muerte_actual for a in agentes_vivos])
    # 20260802 (petición del usuario): Rr_Promedio se calcula SOLO sobre el grupo
    # en edad reproductiva (12-55, mismo rango consolidado que la compuerta de
    # disparo y la población de referencia de FIX-AD), no sobre toda la
    # población viva. Antes promediaba sobre todos, incluidos agentes fuera de
    # rango cuyo probabilidad_reproduccion_actual nunca se actualiza (queda
    # congelado en 0.0 desde la inicialización) — eso diluía el promedio en
    # proporción directa a la fracción de población fuera de rango, y se leyó
    # erróneamente como inestabilidad del mapeo por cuantiles en los pilotos
    # M-P de FIX-AD (confirmado: Rr_reportado ≈ fracción_elegible × Rr_real).
    agentes_edad_repro = [a for a in agentes_vivos if (12 * 365) <= a.age <= (55 * 365)]
    rr_prom = calcular_media([a.probabilidad_reproduccion_actual for a in agentes_edad_repro])

    # Elegibles: contador en vivo incrementado en _check_reproduction_hazard_acumulado
    # en el instante exacto en que se cumple la condición (edad 12-55 años Y presión
    # acumulada >= 1.0). NO se puede reconstruir escaneando agentes_vivos aquí porque
    # _ejecutar_reproduccion() ya reseteó presion_acumulada_reproduccion a 0 para
    # cualquier agente que haya disparado la reproducción este mismo tick.
    num_elegibles = getattr(model, '_diag_elegibles_repro_tick', 0)

    edad_promedio = calcular_media([a.age for a in agentes_vivos]) / 365.0 if agentes_vivos else 0.0
    # 20260802: consolidado a 12-55 (antes 15-50, una tercera definición ad hoc
    # distinta tanto de la compuerta de disparo como de línea 6670
    # `adultos_reproductivos`, que usa 12-50). Ahora es la MISMA población que
    # agentes_edad_repro arriba.
    num_edad_reproductiva = len(agentes_edad_repro)

    nacimientos_tick = getattr(model, '_diag_nacimientos_tick', 0)
    causas = getattr(model, '_diag_muertes_causa_tick', {})
    m_energia = causas.get("falta de energía", 0)
    m_hazard = causas.get("probabilidad de muerte (hazard acumulado semanal)", 0)
    m_km = causas.get("probabilidad de muerte (Kaplan-Meier)", 0)
    m_ruleta = causas.get("ruleta rusa", 0)

    # 20260803 FIX-AE: ver _morir().
    szero = getattr(model, '_diag_muertes_satisfactor_cero_tick', {})
    sz_energy = szero.get("Energy", 0)
    sz_security = szero.get("Security", 0)
    sz_social = szero.get("Social", 0)
    sz_esteem = szero.get("Esteem", 0)

    fila = (f"{sim_id},{model.schedule.steps},{poblacion_viva},{rm_prom:.6f},{rr_prom:.6f},"
            f"{num_elegibles},{edad_promedio:.4f},{num_edad_reproductiva},"
            f"{nacimientos_tick},{m_energia},{m_hazard},{m_km},{m_ruleta},"
            f"{sz_energy},{sz_security},{sz_social},{sz_esteem}")
    _buf_fila(model, archivo, _enc, fila)

# ======================================================================
# 20260801 FIX-AC: EMBUDO DE REPRODUCCIÓN POR TICK (petición del usuario,
# investigación del "factor de tres" faltante entre la expectativa de
# nacimientos calculada a partir de Rm/Rr y lo observado en modo "semanal").
# Registra las 3 etapas por separado: ganó el sorteo/cruce de umbral de este
# tick (sin filtrar por edad) -> pasó el filtro de edad>=12 -> produjo un
# nacimiento efectivo. Si la etapa 1 es mucho mayor que la etapa 2, el cuello
# de botella es la composición por edad de quién gana el sorteo (posible
# correlación entre Rr y edad vía el factor de "edad óptima" en
# _calcular_Rᵣ_emergente), no la tasa Rr promedio de la población.
# ======================================================================

def registrar_embudo_reproduccion_acumulativo(model, sim_id):
    """Una fila por tick: embudo ganó_sorteo -> paso_edad -> nacimiento_efectivo, con causas de fallo."""
    archivo = f"embudo_reproduccion_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = ("Simulacion_ID,Tick,Gano_Sorteo,Edad_Prom_Ganadores_Sorteo,"
            "Paso_Filtro_Edad,Nacimiento_Efectivo,Fallo_Otras_Causas")

    gano = getattr(model, '_diag_gano_sorteo_repro_tick', 0)
    edades_ganadores = getattr(model, '_diag_edades_ganadores_sorteo_repro', [])
    edad_prom_ganadores = (sum(edades_ganadores) / len(edades_ganadores)) if edades_ganadores else float('nan')
    paso_edad = getattr(model, '_diag_elegibles_repro_tick', 0)
    nacio = getattr(model, '_diag_nacimiento_efectivo_repro_tick', 0)
    fallos = getattr(model, '_diag_fallo_repro_causa_tick', {})
    total_fallos = sum(fallos.values())

    _edad_str = f"{edad_prom_ganadores:.4f}" if edades_ganadores else "NA"
    fila = f"{sim_id},{model.schedule.steps},{gano},{_edad_str},{paso_edad},{nacio},{total_fallos}"
    _buf_fila(model, archivo, _enc, fila)

# ======================================================================
# 20260804 FIX-AE: EXPOSICIÓN POBLACIONAL POR FRANJA DE EDAD, POR TICK
# (petición del usuario, para poder calcular tasas de mortalidad ajustadas
# por exposición, no solo conteos brutos de muertes por franja). Suma de
# esta columna sobre todos los ticks = agentes-día vividos en esa franja;
# tasa = muertes_en_franja (de muertes_S*.csv, ya tiene Edad_Anos) dividido
# entre esa suma. Mismas 8 franjas usadas en el análisis del piloto FIX-AE.
# ======================================================================
_FRANJAS_EDAD_DIAS = [
    ("0_1", 0, 1 * 365), ("1_5", 1 * 365, 5 * 365), ("5_12", 5 * 365, 12 * 365),
    ("12_18", 12 * 365, 18 * 365), ("18_30", 18 * 365, 30 * 365),
    ("30_45", 30 * 365, 45 * 365), ("45_65", 45 * 365, 65 * 365),
    ("65_plus", 65 * 365, float('inf')),
]

# 20260817 (2/2) — petición del usuario: variante de "producto" que en vez
# de SUMAR los 3 log(razón) los PROMEDIA -- misma información de las 3
# referencias, pero sin triplicar la escala de D (la advertencia que se
# había señalado antes de correr producto_plano/producto_bandas, y que se
# confirmó en los resultados: las 6 corridas de producto_* se extinguieron
# mucho más rápido que la línea base). Promediar log(razón) equivale a usar
# la media GEOMÉTRICA de las 3 razones en vez de su producto -- mismo
# mecanismo, escala comparable a un solo término.
#
# 20260817 (4/4) -- modo "bandas_suavizadas" (config F): la matriz de
# 6 semillas x 3 edades de bandas_comoda (config A) sobrevivió las 11
# corridas completadas antes de detenerla, pero con 5.8%-47.4% de "ruido de
# muestra chica" (ver diagnóstico DIAGNOSTICO_VARA_GANADORA) -- confirma que
# el efecto es real pero contaminado, variable de corrida a corrida.
# "bandas_suavizadas" aplica encogimiento (shrinkage, Small Area Estimation
# -- Rao & Molina 2015; tablas de vida relacionales de Brass 1971 como
# antecedente demográfico) a cada mediana por banda ANTES de que "más
# cómoda" elija entre las 3 referencias: en vez de usar la mediana de la
# banda tal cual (o la plana si la banda está vacía, blanco/negro), se
# MEZCLA banda y plana, ponderando por dos señales de confiabilidad:
#   1. Tamaño de la muestra (cuántos agentes hay en esa banda ahora mismo)
#      -- peso_muestra = n / (n + K_MUESTRA_SUAVIZADO); crece hacia 1 con
#      más agentes, cae hacia 0 con pocos.
#   2. Tamaño/ancho de la banda en años (cuántos años de edad abarca) --
#      peso_ancho = ANCHO_REFERENCIA_DIAS / (ANCHO_REFERENCIA_DIAS + ancho);
#      una banda angosta (0-1 año) agrupa gente más parecida entre sí que
#      una ancha (65+, con techo práctico de 100 años para no dividir entre
#      infinito) -- se le da más peso aunque tenga la misma n.
# peso_final = peso_muestra * peso_ancho. Ninguno de los otros modos usa
# esto -- son parámetros nuevos, elegidos por criterio (no calibrados con
# datos), documentados como tales, no derivados de la fórmula original.
K_MUESTRA_SUAVIZADO = 10
ANCHO_REFERENCIA_DIAS = 365
TECHO_EDAD_DIAS_SUAVIZADO = 100 * 365  # tope práctico para el ancho de "65_plus" (de otro modo, infinito)

def _ancho_franja_dias(nombre_franja):
    """Ancho en días de una franja de _FRANJAS_EDAD_DIAS, con techo práctico
    para la última franja (abierta hacia arriba)."""
    for nombre, lo, hi in _FRANJAS_EDAD_DIAS:
        if nombre == nombre_franja:
            return min(hi, TECHO_EDAD_DIAS_SUAVIZADO) - lo
    return ANCHO_REFERENCIA_DIAS  # respaldo neutro si el nombre no se reconoce

def _combinar_banda_con_plana(banda, plana, ancho_dias):
    """
    20260817 (4/4) -- mezcla una mediana por banda de edad con la mediana
    plana de la misma referencia, ponderando por tamaño de muestra y ancho
    de la banda (ver nota junto a K_MUESTRA_SUAVIZADO). `banda` puede ser
    None o {} (banda sin agentes) -- en ese caso el peso de muestra es 0 y
    el resultado es la mediana plana pura, mismo comportamiento que el
    respaldo ya usado en bandas_comoda.
    """
    n_banda = (banda or {}).get('n', 0)
    peso_muestra = n_banda / (n_banda + K_MUESTRA_SUAVIZADO)
    peso_ancho = ANCHO_REFERENCIA_DIAS / (ANCHO_REFERENCIA_DIAS + ancho_dias)
    peso = peso_muestra * peso_ancho
    combinado = {'n': n_banda, 'n_plano': (plana or {}).get('n', 0)}
    for clave, valor_plano in plana.items():
        if clave in ('n', 'n_plano'):
            continue
        valor_banda = (banda or {}).get(clave, valor_plano)
        combinado[clave] = peso * valor_banda + (1 - peso) * valor_plano
    return combinado

# Mapa único: modo -> (combinación, tipo de banda: None/'dura'/'suave'). Se
# usa en los puntos que antes revisaban tuplas de nombres sueltas (step(),
# las dos fórmulas, y _termino_coetaneidad) para no tener que acordarse de
# agregar cada modo nuevo en varios lugares distintos. 'dura' = banda tal
# cual (o respaldo plano si está vacía); 'suave' = banda mezclada con plana
# por confiabilidad (config F).
_COETANEIDAD_MODOS = {
    'comoda':             ('comoda', None),
    'bandas_comoda':      ('comoda', 'dura'),
    'bandas_suavizadas':  ('comoda', 'suave'),
    'producto_plano':     ('producto', None),
    'producto_bandas':    ('producto', 'dura'),
    'promedio_plano':     ('promedio', None),
    'promedio_bandas':    ('promedio', 'dura'),
    # 20260817 (5/5) -- config G, petición del usuario: la única celda de la
    # cuadrícula (combinación × banda) que faltaba entre las 3 más
    # defendibles. F ("bandas_suavizadas") corrige sesgo de edad y
    # confiabilidad de muestra, pero sigue combinando por "comoda"
    # (cherry-picking / winner's curse -- ver ranking metodológico en
    # changelog_maslow_v3.md). G reemplaza esa pieza por "promedio" (media
    # geométrica de razones, sin cherry-picking) sin tocar el resto de F --
    # ninguna función/estructura nueva, ambos interruptores (combinación,
    # banda) ya eran independientes por diseño.
    'promedio_suavizadas': ('promedio', 'suave'),
    # 20261125 (petición del usuario: "plantéalo como una nueva modalidad"): como promedio_suavizadas, pero cada una de
    # las tres referencias pesa según cuántas personas tiene detrás su grupo completo (fundadores, población viva,
    # generación de los padres), no un tercio cada una.
    'ponderado_suavizadas': ('ponderado', 'suave'),
    # 20261129 (petición del usuario: "Prueba llenar las franjas chicas con agentes de edad cercana"): como
    # bandas_comoda, pero si la franja propia tiene menos de N_MIN_FRANJA_VECINAS personas se le suman las
    # franjas vecinas (la de centro más cercano primero) hasta llegar a ese número. La vara de un bebé se
    # completa con niños, no con toda la población. Ver _grupos_con_franjas_vecinas.
    'bandas_vecinas':     ('comoda', 'vecina'),
    # 20261202 (petición del usuario: "en lugar de tener una razón de energía para sumar a D, tendríamos tantas razones
    # de energía como varas haya disponibles"): todas las varas a la vez (semilla, población actual, generación de los
    # padres), con las franjas de edad completadas con vecinas. Cada factor aporta un log(razón) por vara (3, o 2 en
    # contactos con amigos). D crece ~3 veces respecto a "comoda"; la escala la absorbe la pendiente b calibrada.
    'producto_vecinas':   ('producto', 'vecina'),
    # 20261203 (petición del usuario: "Prueba las tres opciones (suma, promedio y la más cómoda)"): las tres varas a la
    # vez, cada una con un tercio (media de los log(razón)), con franjas completadas con vecinas. Misma escala de D que
    # "comoda". Celda que faltaba para comparar las tres combinaciones con el mismo tipo de franja.
    'promedio_vecinas':   ('promedio', 'vecina'),
    # 20261201: el modo "bandas_propias_suprime" (franja propia; factor suprimido si hay menos de 10 personas) se probó
    # (piloto 31) y se QUITÓ por decisión del usuario: con todos los términos suprimidos D = 0 y P = 0.5 (~39 %/año).
}

# 20261129: mínimo de personas para que una franja sea vara por sí sola en el modo "bandas_vecinas". Se reusa
# K_MUESTRA_SUAVIZADO (10, elegido por criterio en agosto) para no introducir una constante nueva.
N_MIN_FRANJA_VECINAS = K_MUESTRA_SUAVIZADO


def _grupos_con_franjas_vecinas(agentes, n_min=None):
    """20261129 (modo "bandas_vecinas"): para cada franja de _FRANJAS_EDAD_DIAS devuelve la lista de agentes
    que forman su vara: los de la franja y, si son menos de n_min, los de las franjas vecinas, agregadas una
    por una empezando por la de centro de edad más cercano (empate: la más joven), hasta llegar a n_min o
    agotar las franjas. Las franjas propias vacías también reciben vara (tomada de las vecinas), así un agente
    cuya franja no tuvo fundadores se compara con los de edad cercana y no con toda la semilla. Si en total
    hay menos de n_min agentes, la vara es el grupo completo (igual que la mediana plana)."""
    if n_min is None:
        n_min = N_MIN_FRANJA_VECINAS
    nombres = [nombre for nombre, _, _ in _FRANJAS_EDAD_DIAS]
    centros = [(lo + min(hi, TECHO_EDAD_DIAS_SUAVIZADO)) / 2 for _, lo, hi in _FRANJAS_EDAD_DIAS]
    por_franja = [[a for a in agentes if lo <= a.age < hi] for _, lo, hi in _FRANJAS_EDAD_DIAS]
    resultado = {}
    for i, nombre in enumerate(nombres):
        grupo = list(por_franja[i])
        izq, der = i - 1, i + 1
        while len(grupo) < n_min and (izq >= 0 or der < len(nombres)):
            d_izq = centros[i] - centros[izq] if izq >= 0 else float('inf')
            d_der = centros[der] - centros[i] if der < len(nombres) else float('inf')
            if d_izq <= d_der:
                grupo.extend(por_franja[izq]); izq -= 1
            else:
                grupo.extend(por_franja[der]); der += 1
        if grupo:
            resultado[nombre] = grupo
    return resultado


# ======================================================================
# 20261130 (decisiones del usuario del 29 nov: factor de edad "A los cuatro", el caminar también, promedio de sexos,
# "lo que nos interesa es la proporción"; 30 nov: "Sí, adelante"). FACTOR DE EDAD DEL CONSUMO: el metabolismo de cada
# agente se multiplica por (metabolismo basal a su edad) ÷ (metabolismo basal de un adulto de 18 a 30 años).
# Fuente: ecuaciones de Schofield (1985) y pesos medianos por edad de FAO/WHO/UNU (2004, Human energy requirements,
# Tablas 3.2, 4.2, 4.3 y 5.2); promedio de hombres y mujeres. Control: el metabolismo basal calculado coincide con el
# publicado en las Tablas 4.2 y 4.3 con diferencia máxima de 1 kcal. Adultos: peso fijo igual al de los 17-18 años
# (67.8 kg hombres, 56.7 kg mujeres); cada franja adulta de Schofield se representa por su centro (24, 45 y 70 años) y
# el valor de 60+ se repite a los 100. Entre puntos: interpolación monótona por tramos (PCHIP), que pasa exactamente
# por cada punto sin inventar picos ni parámetros. Antes del primer punto (2 semanas) y después de 100 años, el valor
# del extremo. Pares (edad en años, factor):
_FACTOR_EDAD_PUNTOS = [
    (0.0417, 0.1546), (0.1250, 0.1879), (0.2083, 0.2164), (0.2917, 0.2408), (0.3750, 0.2614), (0.4583, 0.2787),
    (0.5417, 0.2930), (0.6250, 0.3056), (0.7083, 0.3165), (0.7917, 0.3259), (0.8750, 0.3351), (0.9583, 0.3443),
    (1.5, 0.4165), (2.5, 0.4996), (3.5, 0.5500), (4.5, 0.5762), (5.5, 0.6033), (6.5, 0.6318), (7.5, 0.6677),
    (8.5, 0.7109), (9.5, 0.7606), (10.5, 0.8000), (11.5, 0.8444), (12.5, 0.8924), (13.5, 0.9435), (14.5, 0.9936),
    (15.5, 1.0377), (16.5, 1.0700), (17.5, 1.0891), (24.0, 1.0), (45.0, 0.9742), (70.0, 0.8455), (100.0, 0.8455),
]
_FACTOR_EDAD_TABLA = None  # una entrada por día de edad, de 0 a 100 años; se calcula la primera vez que se usa


def factor_edad_consumo(edad_dias):
    """20261130: factor de edad del consumo (ver _FACTOR_EDAD_PUNTOS) para una edad en días."""
    global _FACTOR_EDAD_TABLA
    if _FACTOR_EDAD_TABLA is None:
        from scipy.interpolate import PchipInterpolator
        xs = np.array([p[0] for p in _FACTOR_EDAD_PUNTOS]); ys = np.array([p[1] for p in _FACTOR_EDAD_PUNTOS])
        dias = np.arange(0, 100 * 365 + 1)
        _FACTOR_EDAD_TABLA = PchipInterpolator(xs, ys)(np.clip(dias / 365.0, xs[0], xs[-1])).tolist()
    i = int(edad_dias)
    return _FACTOR_EDAD_TABLA[min(max(i, 0), len(_FACTOR_EDAD_TABLA) - 1)]

def registrar_exposicion_edad_acumulativo(model, sim_id):
    """Una fila por tick: población viva en cada franja de edad (para exposición/tasas)."""
    archivo = f"exposicion_edad_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = "Simulacion_ID,Tick," + ",".join(f"Pob_{nombre}" for nombre, _, _ in _FRANJAS_EDAD_DIAS)

    agentes_vivos = model.get_agentes_vivos()
    conteos = []
    for _, lo, hi in _FRANJAS_EDAD_DIAS:
        conteos.append(sum(1 for a in agentes_vivos if lo <= a.age < hi))

    fila = f"{sim_id},{model.schedule.steps}," + ",".join(str(c) for c in conteos)
    _buf_fila(model, archivo, _enc, fila)

def registrar_regalo_menor_acumulativo(model, tick, donador, receptor, cantidad, factor, tipo):
    """
    20261007 (decidido con el usuario): registro de SOLO ESCRITURA de cada donación recibida por un
    menor de 12 años (no usa números aleatorios ni cambia el estado del modelo). Una fila por donación:
    quién da, quién recibe, tipo (E=energía, S=seguridad; sufijo del camino), cantidad, factor de
    vínculo (0.2 padre/hijo, 0.175 hermano, 0.15 amigo, 0.1 otro), si eran amigos, edades y si el
    receptor es huérfano (sin padre vivo). Sirve para medir la red de ayuda entre menores.
    """
    sim_id = getattr(model, 'sim_id_actual', 1)
    archivo = f"regalos_menores_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = ("Simulacion_ID,Tick,Donador_ID,Receptor_ID,Tipo,Cantidad,Factor_vinculo,Es_amigo,"
            "Donador_Edad_Anos,Receptor_Edad_Anos,Receptor_Huerfano")
    padre = getattr(receptor, 'parent', None)
    huerfano = int(not (padre is not None and getattr(padre, 'is_alive', False)))
    es_amigo = int(donador in getattr(receptor, 'amigos', ()))
    fila = (f"{sim_id},{tick},{donador.unique_id},{receptor.unique_id},{tipo},{cantidad:.6g},{factor},{es_amigo},"
            f"{donador.age / 365.0:.3f},{receptor.age / 365.0:.3f},{huerfano}")
    _buf_fila(model, archivo, _enc, fila)


def registrar_cruce_umbral_acumulativo(model, agente, necesidad, bono, base="", dias=0.0):
    """
    20261007/08 (decidido con el usuario): registro de SOLO ESCRITURA de cada cruce de umbral hacia
    arriba que da bono de estima (necesidad: Energy / Security / Social). Una fila por cruce, con el
    bono, de dónde salió d (Base: menor, adulto, menor_conjunta, adulto_conjunta o fijo) y d (Dias_por_cruce).
    """
    sim_id = getattr(model, 'sim_id_actual', 1)
    archivo = f"cruces_umbral_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = "Simulacion_ID,Tick,Agente_ID,Edad_Anos,Necesidad,Bono_Estima,Base,Dias_por_cruce"
    fila = (f"{sim_id},{model.schedule.steps},{agente.unique_id},{agente.age / 365.0:.3f},{necesidad},"
            f"{bono:.6g},{base},{dias:.6g}")
    _buf_fila(model, archivo, _enc, fila)


def registrar_extraccion_cooperativa_acumulativo(model, tick, tipo, pos, n, base_total, pedido, aplicado):
    """
    20261008: registro de SOLO ESCRITURA de cada parche donde hubo extracción cooperativa (n >= 2
    agentes el mismo día): tipo (R renovable / N no renovable), posición, número de extractores, lo
    extraído en conjunto sin cooperar, lo adicional que correspondía y lo adicional aplicado (menor si
    el parche no alcanzaba: sobreexplotación).
    """
    sim_id = getattr(model, 'sim_id_actual', 1)
    archivo = f"extraccion_cooperativa_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = "Simulacion_ID,Tick,Tipo,Pos_x,Pos_y,N_extractores,Base_total,Extra_correspondiente,Extra_aplicado"
    fila = f"{sim_id},{tick},{tipo},{pos[0]},{pos[1]},{n},{base_total:.6g},{pedido:.6g},{aplicado:.6g}"
    _buf_fila(model, archivo, _enc, fila)


def registrar_censo_final_agentes(model, sim_id):
    """
    20261007 (decidido con el usuario): al terminar la simulación, una fila por agente VIVO con su
    edad. Junto con `muertes_S*.csv` (Tick y Edad_Dias de cada muerte) permite reconstruir el
    nacimiento y los días vividos de todos los agentes (nacimiento = tick final - edad, o tick de
    muerte - edad al morir) y así calcular tasas por agente-día (cruces de umbral, regalos).
    """
    archivo = f"censo_final_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = "Simulacion_ID,Tick_final,Agente_ID,Edad_Dias,Huerfano"
    for a in model.get_agentes_vivos():
        padre = getattr(a, 'parent', None)
        huerfano = int(not (padre is not None and getattr(padre, 'is_alive', False)))
        _buf_fila(model, archivo, _enc, f"{sim_id},{model.schedule.steps},{a.unique_id},{a.age},{huerfano}")


def registrar_mercado_seguridad_acumulativo(model, sim_id):
    """
    20261004 (petición del usuario): registro de la distribución de niveles
    ("eras") de los parches no renovables y del mercado de seguridad entre
    agentes, cada 10 ticks. Sirve para explicar CUÁNDO empieza el mercado
    (cuántos parches siguen gratis, en nivel 0) y cómo se mueve el precio.
    Columnas acumuladas (Ventas, Q, E, Seg_creada) son totales desde el
    inicio; para el flujo de un periodo se restan filas consecutivas.
    """
    tick = model.schedule.steps
    if tick % 10 != 0:
        return
    archivo = f"mercado_seguridad_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = ("Simulacion_ID,Tick,Era,Nivel_min,Nivel_prom,Nivel_max,Parches_nivel0,Parches_nivel1,"
            "Parches_nivel2,Parches_nivel3_o_mas,Compuerta_abierta,Vendedores_activos,Precio_parches,"
            "Precio_min,Precio_prom,Precio_max,Precio_desv,Ventas_acum,Q_acum,E_acum,Seg_creada_acum,Costo_sistema,"
            "Utilidad_vendedores_acum,Rechazos_techo_acum,Utilidad_economica_acum,Tasa_eleccion_prom,Recargo_prom")
    niveles = [model.nivel_no_renovable.get(pos, 0)
               for pos, cap in model.capacidad_inicial_no_renovable.items() if cap > 0]
    if niveles:
        n_min, n_max, n_prom = min(niveles), max(niveles), sum(niveles) / len(niveles)
    else:
        n_min = n_max = 0
        n_prom = 0.0
    c0 = sum(1 for n in niveles if n == 0)
    c1 = sum(1 for n in niveles if n == 1)
    c2 = sum(1 for n in niveles if n == 2)
    c3 = sum(1 for n in niveles if n >= 3)
    compuerta = int(bool(getattr(model, 'transmutation_switch', True)) and
                    getattr(model, '_promedio_nivel_no_renovable', 0.0) >= 1.0)
    vendedores = [a for a in model.get_agentes_vivos() if a._security_vendible() > 0]
    precios = [getattr(a, 'precio_propio', None) for a in vendedores]
    precios = [p for p in precios if p is not None and p > 0]
    if precios:
        p_min, p_max = min(precios), max(precios)
        p_prom = sum(precios) / len(precios)
        p_desv = (sum((p - p_prom) ** 2 for p in precios) / len(precios)) ** 0.5
    else:
        p_min = p_max = p_prom = p_desv = 0.0
    m = getattr(model, '_mercado_acum', {'ventas': 0, 'q': 0.0, 'E': 0.0, 'seg_creada': 0.0})
    _tasas = [a.tasa_eleccion() for a in vendedores if a._evals > 0]
    tasa_prom = (sum(_tasas) / len(_tasas)) if _tasas else 0.0
    mu_prom = (sum(a.mu_recargo for a in vendedores) / len(vendedores)) if vendedores else 1.0
    fila = (f"{sim_id},{tick},{int(getattr(model, '_ultimo_piso_nivel_no_renovable', 0))},{n_min},{n_prom:.4f},{n_max},"
            f"{c0},{c1},{c2},{c3},{compuerta},{len(vendedores)},{getattr(model, '_precio_promedio_parches', 0.0):.6g},"
            f"{p_min:.6g},{p_prom:.6g},{p_max:.6g},{p_desv:.6g},{m['ventas']},{m['q']:.6g},{m['E']:.6g},{m['seg_creada']:.6g},{getattr(model, '_costo_sistema', 0.0):.6g},"
            f"{m.get('utilidad', 0.0):.6g},{m.get('rechazos_techo', 0)},{m.get('utilidad_eco', 0.0):.6g},{tasa_prom:.6g},{mu_prom:.6g}")
    _buf_fila(model, archivo, _enc, fila)


def registrar_trayecto_acumulativo(model, sim_id, fila_str):
    """
    20260817 (petición del usuario -- HANDOFF §2.10, punto 10 de Tanda 2,
    pendiente desde el 30 de julio). Una fila por trayecto CERRADO, ya sea
    completado con éxito o abandonado -- guarda el vector de satisfactores
    ESPERADO al fijar el destino contra el REALMENTE obtenido al cerrar,
    para medir el error de anticipación del agente. Los trayectos
    abandonados se registran a propósito (columna Trayecto_Completado en
    False) -- son los más informativos, y se pierden si solo se registran
    llegadas exitosas. Ver TurtleAgent._iniciar_trayecto_acumulado /
    _cerrar_trayecto_acumulado (arman `fila_str`, ya en el orden de este
    encabezado).

    Vector_Esperado_E/_S/_So/_Es: E=Energy, S=Security, So=Social,
    Es=Esteem. Las 3 columnas que no corresponden a la necesidad activa
    del trayecto llegan como 'NA' (no 0) -- el modelo hoy solo estima el
    satisfactor de la necesidad activa al evaluar un destino, no el vector
    completo (llegaría con la evaluación en dos etapas de Tanda 3); un
    cero saldría sesgado al calcular el error de anticipación más
    adelante. Vector_Obtenido_* SÍ llega completo en las 4 -- son valores
    ya vividos, sin esa limitación.
    """
    archivo = f"trayectos_ACUMULADO_S{sim_id:04d}_{model.sim_start_time}.csv"
    encabezado = (
        "Tick,Agente_ID,Num_Amigos,Padre_Vivo,Num_Hermanos,Num_Hijos,"
        "Necesidad_Activa,Tipo_Destino,Destino_ID,"
        "Vector_Esperado_E,Vector_Esperado_S,Vector_Esperado_So,Vector_Esperado_Es,"
        "Vector_Obtenido_E,Vector_Obtenido_S,Vector_Obtenido_So,Vector_Obtenido_Es,"
        "Costo_Esperado,Costo_Real,Distancia_Chebyshev,Ticks_Reales,"
        "Extracciones_Oportunistas,Interacciones_Oportunistas,"
        "Trayecto_Completado,Causa_Abandono,"
        "Edad,Autorrealizado,Densidad_Local_Origen,Candidatos_Evaluados"
    )
    _buf_fila(model, archivo, encabezado, fila_str)

# ======================================================================
# 20260804 (2/2): INVESTIGACIÓN DEL PICO DE MUERTES 12-18 AÑOS (petición del
# usuario, HANDOFF FIX-AF). Dos piezas: el perfil exacto de cada muerte
# (qué tenía en 0 al morir), y una fotografía periódica de los VIVOS por
# franja de edad, para poder comparar "cómo llegan los que mueren" contra
# "cómo están típicamente los que siguen vivos" en la misma banda etaria.
# ======================================================================

def registrar_perfil_muerte_acumulativo(model, sim_id, agente, causa):
    """Una fila POR MUERTE: satisfactores, hijos, amigos y familiares exactos al morir."""
    archivo = f"perfil_muerte_S{sim_id:04d}_{model.sim_start_time}.csv"
    # 20261201 (petición del usuario: medir qué parte de las muertes de 5 a 30
    # años viene de tener un satisfactor en el piso de la fórmula). Se agregan
    # AL FINAL, sin mover las columnas de antes: D, P y cada término de la
    # última evaluación semanal, y cuáles términos estaban en el piso.
    # Solo lectura de valores ya calculados; no cambia el sorteo.
    _enc = ("Simulacion_ID,Tick,Agente_ID,Edad_Anos,Causa,"
            "Energy,Security,Social,Esteem,Num_Hijos,Num_Amigos,Num_Familiares_Vivos,"
            "D,P_Muerte," + ",".join(f"Term_{n}" for n in _TERMINOS_MUERTE) + ",Term_riesgo,Terminos_En_Piso")
    edad_anos = (agente.age - 1) / 365.0  # edad al INICIO del tick, igual criterio que registrar_muerte_acumulativo
    _terms = [getattr(agente, f'_term_muerte_{n}', float('nan')) for n in _TERMINOS_MUERTE]
    _riesgo = getattr(agente, '_term_muerte_riesgo', float('nan'))
    _D = _riesgo - sum(_terms)
    fila = (f"{sim_id},{model.schedule.steps},{agente.unique_id},{edad_anos:.6f},{causa},"
            f"{agente.recursos:.4f},{agente.satisfactores['Security']:.4f},"
            f"{agente.satisfactores['Social']:.4f},{agente.satisfactores['Esteem']:.4f},"
            f"{len(agente.children)},{len(agente.amigos)},{agente._contar_familia_viva()},"
            f"{_D:.4f},{getattr(agente, 'probabilidad_muerte_actual', float('nan')):.6f},"
            + ",".join(f"{t:.4f}" for t in _terms) + f",{_riesgo:.4f},"
            + "+".join(_terminos_en_piso(agente)))
    _buf_fila(model, archivo, _enc, fila)


# 20261201: los 7 términos de protección de la fórmula de muerte, en el orden
# en que _calcular_probabilidad_muerte_logistica_semilla los guarda en el agente.
# 20261201: canales por los que un agente pierde Seguridad (ver Agent._anotar_salida_seg)
_CANALES_SALIDA_SEG = ('consumo', 'hacinamiento', 'tecnologia', 'parto', 'regalo', 'movimiento')
_TERMINOS_MUERTE = ('energy', 'security', 'social', 'esteem', 'familia', 'amistad', 'contactos_amigos')
_LOG_PISO_MUERTE = log(1e-3)  # mismo PISO_LOG de la fórmula


def _terminos_en_piso(agente):
    """Términos de protección que quedaron exactamente en el piso log(0.001) = -6.9."""
    return [n for n in _TERMINOS_MUERTE
            if getattr(agente, f'_term_muerte_{n}', 0.0) <= _LOG_PISO_MUERTE + 1e-9]


def _acumular_exposicion_piso(model, agente, p_anual):
    """20261201: cuenta cada evaluación semanal de muerte por franja de edad,
    separando a quien tiene algún término en el piso de quien no. Con esto se
    calcula la tasa de muerte de cada grupo (muertes / evaluaciones). Solo
    cuenta; no usa números al azar ni cambia nada del agente."""
    acum = model.__dict__.setdefault('_expo_piso_semana', {})
    edad = agente.age - 1
    franja = next((nom for nom, lo, hi in _FRANJAS_EDAD_DIAS if lo <= edad < hi), None)
    if franja is None:
        return
    fila = acum.setdefault(franja, {'N_Eval': 0, 'N_Sin_Piso': 0, 'N_Con_Piso': 0,
                                    'SumP_Sin_Piso': 0.0, 'SumP_Con_Piso': 0.0,
                                    **{f'N_Piso_{n}': 0 for n in _TERMINOS_MUERTE}})
    pisos = _terminos_en_piso(agente)
    # 20261201 (punto cero): reparto de D en intervalos de 0.25, para calcular después, con las mismas evaluaciones,
    # qué mortalidad darían otras formas de pasar de D a P. Solo cuenta.
    _D = getattr(agente, '_term_muerte_riesgo', 0.0) - sum(getattr(agente, f'_term_muerte_{t}', 0.0) for t in _TERMINOS_MUERTE)
    _b = int(min(160, max(-160, _D // 0.25)))   # 20261202 (noche): ±40 en vez de ±10; con ±10 se amontonaban en el borde
    h = model.__dict__.setdefault('_hist_D', {}).setdefault(franja, {})
    h[_b] = h.get(_b, 0) + 1
    fila['N_Eval'] += 1
    if pisos:
        fila['N_Con_Piso'] += 1
        fila['SumP_Con_Piso'] += p_anual
        for n in pisos:
            fila[f'N_Piso_{n}'] += 1
    else:
        fila['N_Sin_Piso'] += 1
        fila['SumP_Sin_Piso'] += p_anual


def registrar_exposicion_piso_acumulativo(model, sim_id):
    """20261201: vuelca lo acumulado por _acumular_exposicion_piso (una fila por
    franja de edad en cada día con evaluación semanal) y lo vacía."""
    hist = getattr(model, '_hist_D', None)
    if hist and model.schedule.steps % 365 == 0:  # 20261201: reparto de D, volcado una vez al año
        arch_h = f"distribucion_D_S{sim_id:04d}_{model.sim_start_time}.csv"
        for franja, h in hist.items():
            for b, n_b in sorted(h.items()):
                _buf_fila(model, arch_h, "Simulacion_ID,Tick,Franja,D_desde,N_eval", f"{sim_id},{model.schedule.steps},{franja},{b * 0.25:.2f},{n_b}")
        hist.clear()
    acum = getattr(model, '_expo_piso_semana', None)
    if not acum:
        return
    archivo = f"exposicion_piso_S{sim_id:04d}_{model.sim_start_time}.csv"
    columnas = ['N_Eval', 'N_Sin_Piso', 'N_Con_Piso', 'SumP_Sin_Piso', 'SumP_Con_Piso'] + \
               [f'N_Piso_{n}' for n in _TERMINOS_MUERTE]
    _enc = "Simulacion_ID,Tick,Franja," + ",".join(columnas)
    for franja, fila in acum.items():
        _buf_fila(model, archivo, _enc,
                  f"{sim_id},{model.schedule.steps},{franja}," +
                  ",".join(f"{fila[c]:.6f}" if c.startswith('SumP') else str(fila[c]) for c in columnas))
    acum.clear()


def registrar_exposicion_edad_hijos_acumulativo(model, sim_id):
    """
    20260804 (tarea 1, petición del usuario): exposición EXACTA (cada tick, no
    cada 100) por franja de edad, partida en dos — con hijos (>=1) y sin
    hijos (0) — para poder calcular una tasa de mortalidad real de cada
    mitad, no solo comparar conteos. Cierra la prueba: si la hipótesis de
    "tener hijos jóven es lo que mata" es cierta, la mitad con hijos debe
    morir mucho más que la mitad sin hijos DENTRO de la misma franja de edad;
    si mueren igual, la hipótesis no se sostiene.
    """
    archivo = f"exposicion_edad_hijos_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = ("Simulacion_ID,Tick," +
            ",".join(f"Pob_{nombre}_ConHijos" for nombre, _, _ in _FRANJAS_EDAD_DIAS) + "," +
            ",".join(f"Pob_{nombre}_SinHijos" for nombre, _, _ in _FRANJAS_EDAD_DIAS))

    agentes_vivos = model.get_agentes_vivos()
    con_hijos = []
    sin_hijos = []
    for _, lo, hi in _FRANJAS_EDAD_DIAS:
        grupo = [a for a in agentes_vivos if lo <= a.age < hi]
        con_hijos.append(sum(1 for a in grupo if len(a.children) > 0))
        sin_hijos.append(sum(1 for a in grupo if len(a.children) == 0))

    fila = f"{sim_id},{model.schedule.steps}," + ",".join(str(c) for c in con_hijos) + "," + ",".join(str(c) for c in sin_hijos)
    _buf_fila(model, archivo, _enc, fila)


def registrar_perfil_vivos_por_edad_acumulativo(model, sim_id):
    """Cada 100 ticks: mediana de satisfactores/hijos de los VIVOS, por franja de edad.

    Permite comparar el perfil de quienes MUEREN en una franja (registrar_perfil_muerte_acumulativo)
    contra el perfil típico de quienes siguen VIVOS en esa misma franja en ese momento.
    """
    if model.schedule.steps % 100 != 0:
        return
    archivo = f"perfil_vivos_por_edad_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = ("Simulacion_ID,Tick,Franja,N_Agentes,"
            "Mediana_Energy,Mediana_Security,Mediana_Social,Mediana_Esteem,Mediana_Hijos")

    agentes_vivos = model.get_agentes_vivos()
    for nombre, lo, hi in _FRANJAS_EDAD_DIAS:
        grupo = [a for a in agentes_vivos if lo <= a.age < hi]
        if not grupo:
            continue
        n = len(grupo)
        med_energy = float(np.median([a.recursos for a in grupo]))
        med_security = float(np.median([a.satisfactores["Security"] for a in grupo]))
        med_social = float(np.median([a.satisfactores["Social"] for a in grupo]))
        med_esteem = float(np.median([a.satisfactores["Esteem"] for a in grupo]))
        med_hijos = float(np.median([len(a.children) for a in grupo]))
        fila = (f"{sim_id},{model.schedule.steps},{nombre},{n},"
                f"{med_energy:.4f},{med_security:.4f},{med_social:.4f},{med_esteem:.4f},{med_hijos:.4f}")
        _buf_fila(model, archivo, _enc, fila)

# ======================================================================
# 🆕 MODIFICACIÓN CRÍTICA: Asegurar cálculo de factores ANTES del reporte
# ======================================================================
# MOTIVO: Los factores Rₘ y Rᵣ se calculan durante step() del agente,
#         pero el reporte puede ejecutarse ANTES de que se hayan calculado
# CAMBIO: Forzar cálculo de factores para cada agente antes de registrar
# ======================================================================

# ======================================================================
# 🆕 NUEVA FUNCIÓN: REGISTRAR PROBABILIDADES DETALLADAS ACUMULATIVO (CORREGIDA)
# ======================================================================
"""
def registrar_probabilidades_detalladas_acumulativo(model, sim_id):

    #Registra las probabilidades detalladas de cada agente en archivo acumulativo.

    #🆕 MODIFICACIÓN 2026-02-05: ELIMINAR FORZADO DE CÁLCULO
    #CAMBIO 1: No registrar en tick 0 porque los agentes aún no han calculado factores
    #CAMBIO 2: NO forzar cálculo de factores - solo reportar valores ya calculados
    #CAMBIO 3: Si factores están vacíos, reportar ceros Y emitir advertencia
    #RAZÓN: Los factores reportados deben ser EXACTAMENTE los usados en el cálculo de
#       probabilidades. El ajuste de timing garantiza que existan.

    #🆕 MODIFICACIÓN 2026-02-XX: ELIMINAR LÓGICA DE RECÁLCULO FORZADO
    #CAMBIO: Eliminar el código que forzaba recálculo cuando factores estaban vacíos
    #RAZÓN: Con la corrección de sincronización, los factores se calcularán en el tick
#       correcto y estarán disponibles durante el registro. No es necesario forzar
#          recálculo, lo que podría generar valores inconsistentes.

    # 🆕 NO REGISTRAR EN TICK 0
    if model.schedule.steps == 0 or model.schedule.steps % 7 != 0:
        return

    archivo = f"probabilidades_detalladas_ACUMULADO_{model.sim_start_time}.csv"

    # Determinar si debemos escribir el encabezado
    escribir_encabezado = not os.path.exists(archivo) or os.path.getsize(archivo) == 0

    agentes_vivos = model.get_agentes_vivos()

    if not agentes_vivos:
        return

    with open(archivo, 'a', encoding='utf-8') as f:
        if escribir_encabezado:
            f.write(
                "Simulacion_ID,Inicio,Tick,Agente_ID,Edad_Anos,Recursos,Seguridad_Sat,Social_Sat,Estima_Sat,"
                "Amigos_Count,Hijos_Count,Familiares_Count,"
                "edad_factor,crias_factor,densidad_factor,aislamiento_factor,vulnerabilidad_edad_factor,"
                "energia_factor,seguridad_factor,social_factor,estima_factor,familia_factor,"
                "Rm,Probabilidad de muerte,"
                "edad_optima_factor,energia_factor,seguridad_factor,social_factor,amistad_factor,"
                "crias_factor,densidad_factor,cooldown_factor,carga_energetica,estres_reproductivo,"
                "Rr,Probabilidad de reproduccion,"
                "Velocidad ajustada,Causa de muerte,Velocidad_Ajustada\n"
            )

        for agente in agentes_vivos:
            edad_anos = agente.age / 365.0

            # Amigos_Count - contar solo amigos vivos
            amigos_vivos = [amigo for amigo in agente.amigos if hasattr(amigo, 'is_alive') and amigo.is_alive]
            amigos_count = len(amigos_vivos)

            hijos_count = len(agente.children)

            # Familiares_Count - contar solo familiares vivos
            familiares_count = 0
            familiares_count += sum(1 for _p in agente.padres if _p.is_alive)  # 20261128: uno o dos progenitores
            # Hijos vivos
            for hijo in agente.children:
                if hasattr(hijo, 'is_alive') and hijo.is_alive:
                    familiares_count += 1
            # Hermanos vivos
            for hermano_id in agente.hermanos:
                hermano = _get_agent_by_id(agente.model.schedule, hermano_id)
                if hermano and hermano.is_alive:
                    familiares_count += 1

            # 🆕 OBTENER FACTORES DE Rₘ - SOLO REPORTAR, NO CALCULAR
            # Si están vacíos, reportar ceros y advertir
            factores_Rm = getattr(agente, 'factores_Rₘ', {})

            # 🆕 ADVERTENCIA si factores están vacíos
            if not factores_Rm and model.schedule.steps > 0:
                print(
                    f"⚠️  ADVERTENCIA: Agente {agente.unique_id} en tick {model.schedule.steps} "
                    f"tiene factores_Rₘ vacíos. Esto indica problema de sincronización.")

            # Usar las claves correctas del diccionario
            edad_factor = factores_Rm.get('edad', 0.0)
            crias_factor_muerte = factores_Rm.get('crias', 0.0)
            densidad_factor_muerte = factores_Rm.get('densidad', 0.0)
            aislamiento_factor = factores_Rm.get('aislamiento', 0.0)
            vulnerabilidad_edad_factor = factores_Rm.get('vulnerabilidad_edad', 0.0)

            # Estos factores son NEGATIVOS en _calcular_Rₘ_emergente()
            energia_factor_muerte_raw = factores_Rm.get('energia', 0.0)
            energia_factor_muerte = abs(energia_factor_muerte_raw) if energia_factor_muerte_raw < 0 else 0.0

            seguridad_factor_muerte_raw = factores_Rm.get('seguridad', 0.0)
            seguridad_factor_muerte = abs(seguridad_factor_muerte_raw) if seguridad_factor_muerte_raw < 0 else 0.0

            social_factor_muerte_raw = factores_Rm.get('social', 0.0)
            social_factor_muerte = abs(social_factor_muerte_raw) if social_factor_muerte_raw < 0 else 0.0

            estima_factor_muerte_raw = factores_Rm.get('estima', 0.0)
            estima_factor_muerte = abs(estima_factor_muerte_raw) if estima_factor_muerte_raw < 0 else 0.0

            familia_factor_raw = factores_Rm.get('familia', 0.0)
            familia_factor = abs(familia_factor_raw) if familia_factor_raw < 0 else 0.0

            Rₘ_total = getattr(agente, 'Rₘ_calculado', 0.0)

            # 🆕 OBTENER FACTORES DE Rᵣ - SOLO REPORTAR, NO CALCULAR
            # Si están vacíos, reportar ceros y advertir
            factores_Rr = getattr(agente, 'factores_Rᵣ', {})

            # 🆕 ADVERTENCIA si factores están vacíos
            if not factores_Rr and model.schedule.steps > 0:
                print(
                    f"⚠️  ADVERTENCIA: Agente {agente.unique_id} en tick {model.schedule.steps} "
                    f"tiene factores_Rᵣ vacíos. Esto indica problema de sincronización.")

            # Usar las claves correctas del diccionario
            edad_optima_factor = factores_Rr.get('edad_optima', 0.0)
            energia_factor_reproduccion_raw = factores_Rr.get('energia', 0.0)

            # Los factores positivos en Rᵣ ya son positivos
            energia_factor_reproduccion = max(0.0, energia_factor_reproduccion_raw)

            seguridad_factor_reproduccion_raw = factores_Rr.get('seguridad', 0.0)
            seguridad_factor_reproduccion = max(0.0, seguridad_factor_reproduccion_raw)

            social_factor_reproduccion_raw = factores_Rr.get('social', 0.0)
            social_factor_reproduccion = max(0.0, social_factor_reproduccion_raw)

            amistad_factor_raw = factores_Rr.get('amistad', 0.0)
            amistad_factor = max(0.0, amistad_factor_raw)

            # Estos factores son NEGATIVOS en _calcular_Rᵣ_emergente()
            crias_factor_reproduccion_raw = factores_Rr.get('crias', 0.0)
            crias_factor_reproduccion = abs(crias_factor_reproduccion_raw) if crias_factor_reproduccion_raw < 0 else 0.0

            densidad_factor_reproduccion_raw = factores_Rr.get('densidad', 0.0)
            densidad_factor_reproduccion = abs(
                densidad_factor_reproduccion_raw) if densidad_factor_reproduccion_raw < 0 else 0.0

            cooldown_factor_raw = factores_Rr.get('cooldown', 0.0)
            cooldown_factor = abs(cooldown_factor_raw) if cooldown_factor_raw < 0 else 0.0

            carga_energetica_raw = factores_Rr.get('carga_energetica', 0.0)
            carga_energetica = abs(carga_energetica_raw) if carga_energetica_raw < 0 else 0.0

            estres_reproductivo_raw = factores_Rr.get('estres_reproductivo', 0.0)
            estres_reproductivo = abs(estres_reproductivo_raw) if estres_reproductivo_raw < 0 else 0.0

            Rᵣ_total = getattr(agente, 'Rᵣ_calculado', 0.0)

            # OBTENER VELOCIDAD AJUSTADA
            velocidad_ajustada = agente._report_velocidad_ajustada()

            # PROBABILIDADES DE MUERTE Y REPRODUCCIÓN (YA MAPEADAS POR CUANTILES)
            p_muerte_actual = getattr(agente, 'probabilidad_muerte_actual', 0.0)
            p_reproduccion_actual = getattr(agente, 'probabilidad_reproduccion_actual', 0.0)

            # OBTENER CAUSA DE MUERTE (si el agente ha muerto)
            causa_muerte = getattr(agente, 'causa_muerte', "")

            # 🆕 DEBUG CRÍTICO: Mostrar valores para diagnóstico
            #if agente.unique_id <= 2:  # Solo primeros 2 agentes para no saturar
            #    print(f"🔍 SIM {sim_id} Tick {model.schedule.steps}: Agente {agente.unique_id}")
            #    print(f"   Rₘ_calculado: {Rₘ_total:.10f}, Rᵣ_calculado: {Rᵣ_total:.10f}")
            #    print(f"   P_muerte: {p_muerte_actual:.10f}, P_reproduccion: {p_reproduccion_actual:.10f}")
            #    print(f"   Factores Rₘ: {factores_Rm}")
            #    print(f"   Factores Rᵣ: {factores_Rr}")
            #    print(f"   ¿Tiene factores_Rₘ?: {hasattr(agente, 'factores_Rₘ')}")
            #    print(f"   ¿Tiene factores_Rᵣ?: {hasattr(agente, 'factores_Rᵣ')}")
            #    print("-" * 50)

            # ESCRIBIR TODAS LAS COLUMNAS NUEVAS SEGÚN ESPECIFICACIÓN
            f.write(
                f"{sim_id},{model.sim_start_time},{model.schedule.steps},{agente.unique_id},"
                f"{edad_anos:.6f},{agente.recursos},{agente.satisfactores['Security']},"
                f"{agente.satisfactores['Social']},{agente.satisfactores['Esteem']},"
                f"{amigos_count},{hijos_count},{familiares_count},"
                f"{edad_factor},{crias_factor_muerte},{densidad_factor_muerte},"
                f"{aislamiento_factor},{vulnerabilidad_edad_factor},"
                f"{energia_factor_muerte},{seguridad_factor_muerte},{social_factor_muerte},"
                f"{estima_factor_muerte},{familia_factor},"
                f"{Rₘ_total},{p_muerte_actual},"
                f"{edad_optima_factor},{energia_factor_reproduccion},{seguridad_factor_reproduccion},"
                f"{social_factor_reproduccion},{amistad_factor},"
                f"{crias_factor_reproduccion},{densidad_factor_reproduccion},"
                f"{cooldown_factor},{carga_energetica},{estres_reproductivo},"
                f"{Rᵣ_total},{p_reproduccion_actual},"
                f"{velocidad_ajustada},{causa_muerte},{velocidad_ajustada}\n"
            )
"""
def registrar_relacion_acumulativo(model, fuente, destino, tipo, sim_id):
    """Relaciones — OPTIMIZACIÓN FASE 1/2: buffer en RAM + archivo por-simulación"""
    archivo = f"relaciones_S{sim_id:04d}_{model.sim_start_time}.csv"
    _enc = "Simulacion_ID,Inicio,source,target,tipo,tick"
    # 20261126: en "padre" se respeta el orden (source = padre, target = hijo). Antes se ordenaba por número y
    # las familias armadas el día 0 entre fundadores quedaban al revés en casi la mitad de los pares.
    ordenados = [fuente, destino] if tipo == "padre" else sorted([fuente, destino])
    fila = f"{sim_id},{model.sim_start_time},{ordenados[0]},{ordenados[1]},{tipo},{model.schedule.steps}"
    _buf_fila(model, archivo, _enc, fila)

# ======================================================================
# 1. CLASE AGENT (TORTUGA) - OPTIMIZADA CON CORRECCIONES PARA TRUCKS/PERSONS
# Y DENSIDAD POBLACIONAL COMO FACTOR DE ESTRÉS
# ======================================================================

# 20261210 (usuario: velocidad según la edad, con fuente). Velocidad de marcha normal (cómoda) por década, m/s, de
# Bohannon y Andrews (2011), Physiotherapy 97:182-189, tal como la reproduce la guía iWalk de la Universidad de Toronto
# (verificado el 10 dic 2026). Hombres: 1.36, 1.43, 1.43, 1.43, 1.34, 1.26, 0.97; mujeres: 1.34, 1.34, 1.39, 1.31, 1.24,
# 1.13, 0.94 (20-29 ... 80-99). Se usa el promedio de los dos sexos en el punto medio de cada década, dividido entre el
# máximo (40-49 años, 1.41 m/s). Antes de los 45 años vale 1 (los 20-39 salen 2-4 % abajo del máximo, dentro del ruido
# entre estudios; no se castiga a los jóvenes). Entre puntos, recta. Después de 89.5 años sigue la pendiente del último
# tramo hasta 0. Los hadza (Sayre et al. 2020, 2023) también bajan con la edad pero siguen muy activos; no se encontró una
# tabla de velocidad por edad para ellos, así que no entran en la cifra.
VELOCIDAD_MARCHA_TABLA = ((45.0, 1.0), (54.5, 1.37 / 1.41), (64.5, 1.29 / 1.41), (74.5, 1.195 / 1.41), (89.5, 0.955 / 1.41))


def velocidad_marcha_relativa(edad_anios):
    t = VELOCIDAD_MARCHA_TABLA
    if edad_anios <= t[0][0]:
        return 1.0
    for (a0, v0), (a1, v1) in zip(t, t[1:]):
        if edad_anios <= a1:
            return v0 + (v1 - v0) * (edad_anios - a0) / (a1 - a0)
    (a0, v0), (a1, v1) = t[-2], t[-1]
    return max(0.0, v1 + (v1 - v0) / (a1 - a0) * (edad_anios - a1))


class TurtleAgent(Agent):
    """An agent with Maslow's hierarchy of needs and resources."""
    def __init__(self, unique_id, model, age, initial_resources=100, is_trader=False, es_fundador=False):
        # CORRECCIÓN MESA 3.x: Agent.__init__ ya no acepta (unique_id, model)
        if _MESA_MAJOR >= 3:
            super().__init__(model)
            self.unique_id = unique_id  # sobreescribir el ID auto-asignado
        else:
            super().__init__(unique_id, model)

        # --- IDENTIDAD Y ESTADO BÁSICO ---
        self.unique_id = unique_id
        self.model = model
        self.age = age
        self.is_alive = True
        self.is_trader = is_trader

        # --- ESTADO DE MUERTE ---
        self.causa_muerte = None

        # ======================================================================
        # 🆕 CORRECCIÓN: 2026-02-01 - INICIALIZAR probabilidad_muerte_actual
        # ======================================================================
        # MOTIVO: run_simulation_optimizada accede a este atributo para calcular
        #         el promedio de probabilidad de muerte en agentes vivos.
        # CAMBIO: Inicializar el atributo en el constructor del agente.
        # ======================================================================
        self.probabilidad_muerte_actual = 0.0

        # ======================================================================
        # 🆕 CORRECCIÓN: 2026-02-01 - INICIALIZAR probabilidad_reproduccion_actual
        # ======================================================================
        # MOTIVO: run_simulation_optimizada accede a este atributo para calcular
        #         el promedio de probabilidad de reproducción en agentes vivos.
        # CAMBIO: Inicializar ambos atributos en el constructor del agente.
        # NOTA: Se mantiene compatibilidad con código existente que usa
        #       probabilidad_reproduccion y probabilidad_reproduccion_actual
        # ======================================================================
        self.probabilidad_reproduccion_actual = 0.0
        self.probabilidad_reproduccion = 0.0

        # --- CACHE DE DESTINOS Y POSICIONES ---
        self._destino_cache = {
            "energy": {"target": None, "last_updated": 0},
            "security": {"target": None, "last_updated": 0},
            "esteem": {"target": None, "last_updated": 0}
        }
        self._cached_neighbors = None
        self._cached_neighbors_pos = None
        # OPT-9: inicializar atributos Rm/Rr/densidad para evitar hasattr() en step()
        self.Rm_calculado = 0.0
        self.Rr_calculado = 0.0
        self.Rₘ_calculado = 0.0
        self.Rᵣ_calculado = 0.0
        self.factores_Rₘ = {}
        self.factores_Rᵣ = {}
        self.densidad_local = 0.0
        self.factor_velocidad_densidad = 1.0

        # --- DESTINOS Y BANDERAS DE DONACIÓN ---
        self.destino_energia = None
        self.energia_donada = False
        self.destino_seguridad = None
        self.security_donada = False
        self.destino_estima = None

        # --- CONTADORES DE INTERCAMBIO ---
        self.security_recibida = 0.0
        self.energy_extraida = 0.0
        self.energy_recibida = 0.0
        self.security_extraida = 0.0
        # 20261010: nivel tecnológico individual, metabolismo individual y cruces de umbral
        self.tec_factor = 1.0
        self.nivel_tec = 0
        self.metabolismo = getattr(model, 'disminucion', 0.05)
        self.n_cruces_umbral = 0
        self.ult_extraccion = 0.0   # 20261011: energía de su última extracción de renovable (costo de oportunidad)
        # 20261127 (decisión del usuario, punto 1 del Listado): "ahorro para el parto". Se enciende cuando gana el
        # sorteo de reproducción pero la dote no alcanza; mientras esté encendido, junta Energía hasta poder pagarla.
        self._ahorro_parto = False
        self._t_ultimo = 1.0        # 20261127: tecnología que usó en su última extracción de renovable
        self._evals = 0             # 20261011: veces que fue evaluado como vendedor candidato
        self._wins = 0              # ... y veces que fue elegido
        self.mu_recargo = 1.0       # recargo de demanda μ = 1 + victorias/evaluaciones

        # --- ESTRUCTURA FAMILIAR ---
        self.parent = None
        self.padres = []   # 20261128: progenitores (uno, o dos con ReproduccionSexual); `parent` es el primero
        self.children = []
        self.hermanos = []
        # 20261128 (decisión del usuario): MEMORIA DE INTERCAMBIOS. Por cada persona con la que ha intercambiado algo:
        # [buenos, total, tick de la última actualización], con pesos que se desgastan ×(1 + NeedsGrowthFactor)^-días.
        # Empieza vacía; se llena con el primer amigo (progenitor o amigo inicial) y crece un recuerdo por intercambio.
        self.memoria = {}
        self._enc_tick = {}   # encuentros sociales de hoy: id del otro -> True si lo recibido fue bueno

        # 20260816 (petición del usuario — "cohorte anterior" = generación
        # de los padres, definición demográfica genealógica, no un estado
        # actual). Número de generación: 0 = fundador, por defecto aquí —
        # correcto para fundadores (nunca se les asigna `.parent` después).
        # Para nacidos en simulación, `create_new_agent()` lo recalcula
        # justo después de asignar `.parent` (generación_del_padre + 1).
        self.generacion = 0

        # --- LISTA DE FAMILIARES (para factor de mortalidad) ---
        self.familiares = []

        # --- NECESIDADES DE MASLOW (Carencia) ---
        self.necesidades = {
            "Energy": 100.0,
            "Security": 80.0,
            "Social": 60.0,
            "Esteem": 40.0,
            "SelfAct": 20.0
        }

        # --- SATISFACTORES ---
        e_min = self.model.energiaminima
        # 20261124 (REV-1): antes era (age > 0), y los fundadores de edad 0 (hasta la mitad con edad
        # inicial 12) contaban como nacidos durante la corrida.
        is_setup_agent = es_fundador

        self.recursos = initial_resources
        self.satisfactores = {}
        factor_privilegio = 1.2

        # ======================================================================
        # 20260809/10 (decidido con el usuario): dote UNIFICADA — fundadores y
        # nacidos-en-simulación usan la misma fórmula (enteros consecutivos
        # 4/3/2/1 × factor_privilegio × energiaminima para Energy/Security/
        # Social/Esteem). Antes los fundadores usaban fracciones distintas
        # (0.8/0.6/0.4) sin razón documentada — ver DEFAULT_PARAMS
        # ["STOCK_INICIAL_FUNDADORES"] para el detalle completo. Los
        # fundadores multiplican esta dote ya unificada por
        # `model.stock_inicial_fundadores` (1.0 por defecto = sin diferencia
        # con un nacido). 20261101: los nacidos-en-simulación ya no llevan
        # un factor fijo de 1.0 — llevan `model.stock_inicial_nacidos` (1.0
        # por defecto = sin diferencia con un fundador), análogo pero
        # exclusivo de ellos, para el OFAT de dotación a recién nacidos.
        # ======================================================================
        _stock_fundadores = (getattr(model, 'stock_inicial_fundadores', 1.0) if is_setup_agent
                             else getattr(model, 'stock_inicial_nacidos', 1.0))
        self.satisfactores["Security"] = factor_privilegio * e_min * 3 * _stock_fundadores
        self.satisfactores["Social"] = factor_privilegio * e_min * 2 * _stock_fundadores
        self.satisfactores["Esteem"] = factor_privilegio * e_min * 1 * _stock_fundadores
        self.satisfactores["SelfAct"] = 0.0
        if is_setup_agent:
            # Energy (recursos) de los fundadores también se unifica — antes
            # llegaba como `initial_resources=energiaminima` desde
            # initialize_agents() (línea ~7302), sin factor_privilegio ni el
            # ×4. Se sobreescribe aquí para no duplicar la fórmula en dos
            # sitios — initialize_agents() sigue pasando el parámetro por
            # compatibilidad, pero para fundadores el valor real es este.
            self.recursos = factor_privilegio * e_min * 4 * _stock_fundadores
        else:
            # 20261101: Energy de los nacidos llega ya multiplicada por
            # `stock_inicial_nacidos` desde `_ejecutar_reproduccion()` (ver
            # `initial_resources_hatch`); se recalcula aquí también por si
            # algún otro llamador de create_new_agent no lo hiciera, para
            # que el factor nunca dependa de un solo punto del código.
            self.recursos = factor_privilegio * e_min * 4 * _stock_fundadores

        # --- UMBRALES DINÁMICOS ---
        self.umbral_energia_personal = 2 * e_min
        self.umbral_seguridad_personal = 2 * 0.8 * e_min
        self.umbral_social_personal = 2 * 0.6 * e_min
        self.umbral_estima_personal = 2 * 0.4 * e_min
        self._umbrales_heredados = None   # 20261204 HERENCIA_UMBRALES="gradual": copia congelada del progenitor
        self._umbrales_propios = None     # 20261204: umbrales que el menor hace crecer con su propia experiencia
        # 20261007: estado inicial (por encima/por debajo) de los umbrales de energía, seguridad y social,
        # para detectar cruces hacia arriba (la estima sube al cruzar un umbral).
        self._estado_umbrales = (self.recursos >= self.umbral_energia_personal,
                                 self.satisfactores["Security"] >= self.umbral_seguridad_personal,
                                 self.satisfactores["Social"] >= self.umbral_social_personal)
        self._estado_estima = self.satisfactores["Esteem"] >= self.umbral_estima_personal  # 20261010

        self.autorealizada = False

        # --- PARÁMETROS DE CRECIMIENTO ---
        self.needs_growth_factor = model.NeedsGrowthFactor
        self.needs_growth_energy = self.needs_growth_factor * 250000
        self.needs_growth_security = self.needs_growth_factor * 200000
        self.needs_growth_social = self.needs_growth_factor * 150000
        self.needs_growth_esteem = self.needs_growth_factor * 100000

        # --- RED SOCIAL ---
        self.amigos = []
        # ======================================================================
        # 20260717 FIX-P4: tick del último reencuentro con cada amigo.
        # Clave: unique_id del amigo. Valor: tick del último contacto.
        # Lo actualiza _add_contacto() y lo consulta
        # MaslowModel._depurar_amistades_inactivas() para disolver las
        # amistades que llevan demasiado tiempo sin alimentarse (ver FIX-P2).
        # ======================================================================
        self.amigos_ultimo_encuentro = {}
        self.contactos = []
        # ======================================================================
        # 20260716 FIX-K1: bandera de actividad del tick.
        # Un "contacto" exige que el agente esté HACIENDO algo en el parche
        # (extrayendo o intercambiando recursos), no el mero estar presente.
        # Se prende en los puntos de extracción/intercambio y se apaga al
        # inicio del step(). La lee _registrar_contactos_actividad() del modelo.
        # ======================================================================
        self.actuo_este_tick = False
        # ======================================================================
        # 20260716 FIX-L1: conjunto de agentes con los que hay un ENCUENTRO EN
        # CURSO (episodio abierto). Un contacto se cuenta UNA VEZ por episodio:
        # al pasar de separados a juntos. Mientras sigan juntos no se vuelve a
        # contar; al separarse, el id sale del conjunto y un reencuentro
        # posterior cuenta como contacto nuevo.
        # MOTIVO (piloto 20260716180311): contando un contacto por tick, dos
        # agentes extrayendo en el mismo parche 100 ticks seguidos generaban
        # 100 contactos entre sí. Resultado medido: mediana de 3 socios únicos
        # por agente (máx. 15) con el buffer de 100 saturado en el 58% de las
        # observaciones, y CERO amistades emergentes en 3000 ticks: el top-5 de
        # _formar_amistades_netlogo() no tenía candidatos porque el universo
        # social de cada agente eran 3 personas.
        # La variable medía TIEMPO COMPARTIDO (geografía); ahora mide
        # REENCUENTROS (afinidad).
        # ======================================================================
        self.episodio_activo = set()
        # 20260716 FIX-I1: lista paralela con el tick de cada contacto.
        # Permite medir la ventana temporal real del buffer: al saturar
        # MAX_CONTACTOS el buffer se vuelve una ventana móvil cuya duración
        # depende de la sociabilidad del agente (un agente sociable "olvida"
        # en pocos ticks; uno aislado recuerda miles). Sin este registro no
        # es posible calibrar MAX_CONTACTOS con evidencia.
        self.contactos_ticks = []

        # ======================================================================
        # 🆕 CORRECCIÓN: 2026-02-01 - INICIALIZAR ATRIBUTOS DE DENSIDAD
        # ======================================================================
        # MOTIVO: Los métodos de densidad asumen que estos atributos existen
        # CAMBIO: Inicializar atributos de densidad en el constructor
        # ======================================================================
        self.densidad_local = 0.0
        self.penalizacion_densidad_security = 0.0
        self.penalizacion_densidad_social = 0.0
        self.factor_velocidad_densidad = 1.0

        # ======================================================================
        # 🆕 CORRECCIÓN: 2026-02-01 - INICIALIZAR ESTADOS DE SATISFACCIÓN ANTERIOR
        # ======================================================================
        # MOTIVO: _actualizar_necesidades_y_umbrales() necesita estados anteriores
        # CAMBIO: Inicializar atributos para seguimiento de satisfacción
        # ======================================================================
        self.energia_satisfecha_anterior = True
        self.seguridad_satisfecha_anterior = True
        self.social_satisfecha_anterior = True
        self.estima_satisfecha_anterior = True

        # ======================================================================
        # 🆕 CORRECCIÓN: 2026-02-01 - INICIALIZAR VARIABLES DE HAZARD
        # ======================================================================
        # MOTIVO: Métodos de hazard acumulado asumen que estas variables existen
        # CAMBIO: Inicializar variables de riesgo y presión
        # ======================================================================
        self.riesgo_acumulado_muerte = 0.0
        self.presion_acumulada_reproduccion = 0.0
        self.last_reproduction_tick = 0

        # ======================================================================
        # 🆕 CORRECCIÓN: 2026-02-01 - INICIALIZAR PARÁMETROS DE DENSIDAD
        # ======================================================================
        # MOTIVO: Métodos de densidad usan estos parámetros del modelo
        # CAMBIO: Copiar parámetros relevantes del modelo al agente
        # ======================================================================
        self.density_radius = model.params.get("DENSITY_RADIUS", 3)
        self.density_threshold = model.params.get("density_threshold", 0.25)
        self.density_penalty_security_max = model.params.get("DENSITY_PENALTY_SECURITY_MAX", 30.0)
        self.density_penalty_social_max = model.params.get("DENSITY_PENALTY_SOCIAL_MAX", 20.0)
        self.density_speed_reduction_max = model.params.get("DENSITY_SPEED_REDUCTION_MAX", 0.4)

        # ======================================================================
        # 🆕 CORRECCIÓN: 2026-02-01 - INICIALIZAR VARIABLES DE FORMA Y COLOR
        # ======================================================================
        # MOTIVO: _actualizar_formas_agentes() asume que estos atributos existen
        # CAMBIO: Inicializar variables de forma y color
        # ======================================================================
        self.shape = "person"  # Valor por defecto
        self.color = "black"   # Valor por defecto

        # ======================================================================
        # 🆕 CORRECCIÓN: 2026-02-01 - INICIALIZAR FACTORES Rₘ Y Rᵣ
        # ======================================================================
        # MOTIVO: _calcular_Rₘ_emergente() y _calcular_Rᵣ_emergente() almacenan
        #         resultados en estos atributos
        # CAMBIO: Inicializar diccionarios vacíos para factores
        # ======================================================================
        self.factores_Rₘ = {}
        self.factores_Rᵣ = {}
        self.Rₘ_calculado = 0.0
        self.Rᵣ_calculado = 0.0

        # ======================================================================
        # 🆕 CORRECCIÓN: 2026-02-01 - INICIALIZAR VARIABLES DE BÚSQUEDA
        # ======================================================================
        # MOTIVO: Motor de búsqueda usa estas variables
        # CAMBIO: Inicializar variables relacionadas con búsqueda de necesidades
        # ======================================================================
        self.necesidad_activa = None
        self.destino_elegido = None
        # ======================================================================
        # 20260719 FIX-T1 (persistencia de destino): destinos guardados por
        # necesidad, portados del NetLogo original (20251014, buscar-energy).
        # ----------------------------------------------------------------------
        # En NetLogo cada agente conservaba destino-energia / -seguridad /
        # -social / -estima entre ticks: solo reelegía si el destino guardado
        # dejaba de ser válido (recurso agotado o agente muerto), y caminaba
        # hasta AMISTAD_PASOS_MAX pasos hacia él en un mismo tick. La traducción
        # a Python perdió esa lógica: self.destino_elegido se recalculaba entero
        # cada tick, así que un agente que iba por un parche de Security lejano
        # nunca lo alcanzaba (reelegía un vecino cercano cada tick). Aquí se
        # restituyen los destinos persistentes, uno por necesidad.
        # ======================================================================
        self.destinos_persistentes = {"Energy": None, "Security": None,
                                       "Social": None, "Esteem": None}

        # ======================================================================
        # 🆕 CORRECCIÓN: 2026-02-01 - INICIALIZAR ATRIBUTOS DE COMPATIBILIDAD
        # ======================================================================
        # MOTIVO: Código existente puede usar estos nombres alternativos
        # CAMBIO: Inicializar alias para mantener compatibilidad
        # ======================================================================
        self.riesgo_muerte = 0.0
        self.probabilidad_muerte = 0.0

        # ======================================================================
        # 🚨 CAMBIO CRÍTICO NETLOGO: ELIMINAR UMBRALES ELEVADOS AGREGADOS
        # NetLogo original no tiene estos umbrales elevados
        # Se eliminan: umbral_emergencia, umbral_seguridad_interaccion, umbral_reproduccion, _get_cached_destino, _set_cached_destino
        # ======================================================================

    def _calcular_Rₘ_emergente(self):
        """
        VERSIÓN CORREGIDA: Calcula riesgo de muerte emergente (Rₘ) con normalización consistente.

        🆕 MODIFICACIÓN 2026-02-13: ELIMINADA LLAMADA A _registrar_factores_a_csv()
        MOTIVO: Eliminar reportes detallados según requerimiento

        🆕 MODIFICACIÓN 2026-02-16: CAMBIO EN CÁLCULO DEL FACTOR EDAD
        CAMBIO:
            - ANTES: distancia a edad óptima fija (25 años)
            - AHORA: percentil de edad (posición relativa en la población)
            - Fórmula: distancia al percentil 50 (mediana) * 2 → rango [0,1]
        MOTIVO: Eliminar parámetros arbitrarios (25 años) y usar distribución real

        🆕 MODIFICACIÓN 2026-02-17: REVERSIÓN DEL CÁLCULO DEL FACTOR EDAD
        CAMBIO:
            - ANTES: percentil de edad (posición relativa en la población)
            - AHORA: distancia absoluta a la mediana poblacional dividida por normalización
            - Fórmula: edad_factor = abs(edad_dias - mediana) / normalizacion
        MOTIVO: Cumplir con el requerimiento específico de usar la mediana y normalización
        """
        # 🔍 DEBUG CRÍTICO 2026-02-05: Diagnóstico de ejecución
        # if self.unique_id <= 2:
        #    print(f"🔍 DEBUG Rₘ: Agente {self.unique_id} iniciando cálculo en tick {self.model.schedule.steps}")

        agentes_vivos = self.model.get_agentes_vivos()

        # 🔍 DEBUG CRÍTICO 2026-02-05
        # if self.unique_id <= 2:
        #    print(f"   Agentes vivos obtenidos: {len(agentes_vivos) if agentes_vivos else 0}")

        # ======================================================================
        # 🚨 CORRECCIÓN CRÍTICA: INICIALIZAR DICCIONARIOS DE FACTORES AL INICIO
        # ======================================================================
        # MOTIVO: Asegurar que los diccionarios existan incluso si hay retorno temprano
        # CAMBIO: Inicializar diccionarios vacíos al inicio del método
        # ======================================================================
        if not hasattr(self, 'factores_Rₘ'):
            self.factores_Rₘ = {}
        if not hasattr(self, 'Rₘ_calculado'):
            self.Rₘ_calculado = 0.0

        # 🆕 MODIFICACIÓN 2026-02-XX: NO VACIAR DICCIONARIOS SI NO HAY AGENTES VIVOS
        # Mantener los valores existentes o retornar el valor calculado anterior
        if not agentes_vivos:
            # NO VACIAR LOS DICCIONARIOS - mantener valores anteriores
            # self.factores_Rₘ = {}  # ¡ESTA LÍNEA CAUSABA EL PROBLEMA! - ELIMINADA
            # self.Rₘ_calculado = 0.0  # Mantener valor anterior en lugar de 0.0
            return getattr(self, 'Rₘ_calculado', 0.0)  # Retornar valor existente

        # ======================================================================
        # 🆕 DEFINICIÓN DE FUNCIÓN DE NORMALIZACIÓN SEGÚN TIPO
        # ======================================================================
        if self.model.normalizacion_tipo == "percentiles":
            def norm(valor, lista):
                return self._calcular_normalizacion_por_percentiles(valor, lista)
        elif self.model.normalizacion_tipo == "maximos":
            def norm(valor, lista):
                max_val = max(lista) if lista else 1.0
                return valor / max_val if max_val > 0 else 0.0
        else:  # promedios (default)
            def norm(valor, lista):
                avg_val = calcular_media(lista) if lista else 1.0
                return valor / avg_val if avg_val > 0 else 0.0

        # ======================================================================
        # 🆕 PREPARACIÓN DE DATOS POBLACIONALES PARA NORMALIZACIÓN
        # ======================================================================
        edades_poblacion = [a.age for a in agentes_vivos]
        recursos_poblacion = [a.recursos for a in agentes_vivos]
        seguridad_poblacion = [a.satisfactores["Security"] for a in agentes_vivos]
        social_poblacion = [a.satisfactores["Social"] for a in agentes_vivos]
        estima_poblacion = [a.satisfactores["Esteem"] for a in agentes_vivos]
        amistad_poblacion = [len(a.amigos) for a in agentes_vivos]
        hijos_poblacion = [len(a.children) for a in agentes_vivos]

        # Calcular densidad local de toda la población
        densidades_poblacion = []
        for agente in agentes_vivos:
            if hasattr(agente, 'densidad_local'):
                densidades_poblacion.append(agente.densidad_local)
            else:
                densidades_poblacion.append(0.0)

        # Calcular exceso de densidad sobre umbral
        exceso_densidad_poblacion = []
        for agente in agentes_vivos:
            if hasattr(agente, 'densidad_local'):
                exceso = max(0.0, agente.densidad_local - agente.density_threshold)
                exceso_densidad_poblacion.append(exceso)
            else:
                exceso_densidad_poblacion.append(0.0)

        # Calcular familiares vivos
        familiares_poblacion = []
        for agente in agentes_vivos:
            familiares_agente = set()
            for _p in agente.padres:  # 20261128: uno o dos progenitores
                if _p.is_alive:
                    familiares_agente.add(_p.unique_id)
            for hijo in agente.children:
                if hasattr(hijo, 'unique_id') and hijo.is_alive:
                    familiares_agente.add(hijo.unique_id)
            for hermano_id in agente.hermanos:
                hermano = _get_agent_by_id(agente.model.schedule, hermano_id)
                if hermano and hermano.is_alive:
                    familiares_agente.add(hermano_id)
            familiares_poblacion.append(len(familiares_agente))

        # ======================================================================
        # 🆕 2026-02-17: CÁLCULO DE FACTORES - EDAD POR DISTANCIA A LA MEDIANA
        # ======================================================================
        # FACTORES POSITIVOS (AUMENTAN RIESGO DE MUERTE)
        # ======================================================================

        # ======================================================================
        # 🆕 MODIFICACIÓN 2026-02-17: NUEVO CÁLCULO DEL FACTOR EDAD SEGÚN REQUERIMIENTO
        # ======================================================================
        # 1. Edad (factor positivo) - basado en distancia a la mediana poblacional
        #    Calcular la mediana de edades de la población
        edades_ordenadas = sorted(edades_poblacion)
        n_edades = len(edades_ordenadas)
        if n_edades % 2 == 0:
            mediana = (edades_ordenadas[n_edades // 2 - 1] + edades_ordenadas[n_edades // 2]) / 2.0
        else:
            mediana = edades_ordenadas[n_edades // 2]

        #    Calcular distancia absoluta a la mediana
        distancia_mediana = abs(self.age - mediana)

        #    Normalizar según el tipo seleccionado
        if self.model.normalizacion_tipo == "maximos":
            max_dist = max([abs(edad - mediana) for edad in edades_poblacion]) if edades_poblacion else 1.0
            normalizacion = max_dist if max_dist > 0 else 1.0
        else:  # promedios o cualquier otro (default)
            # Para promedios, usamos el promedio de las distancias a la mediana
            distancias = [abs(edad - mediana) for edad in edades_poblacion]
            normalizacion = calcular_media(distancias) if distancias else 1.0

        edad_factor = distancia_mediana / normalizacion if normalizacion > 0 else 0.0
        # ======================================================================

        # 2. Número de hijos/crías (factor positivo - carga)
        crias_factor = norm(len(self.children), hijos_poblacion)

        # 3. Exceso de densidad sobre umbral (factor positivo - hacinamiento)
        mi_exceso = max(0.0, self.densidad_local - self.density_threshold) if hasattr(self, 'densidad_local') else 0.0
        densidad_factor = norm(mi_exceso, exceso_densidad_poblacion)

        # ======================================================================
        # FACTORES NEGATIVOS (PROTEGEN CONTRA MUERTE)
        # ======================================================================

        # 4. Energía/recursos (factor negativo - protector)
        energia_factor = -norm(self.recursos, recursos_poblacion)

        # 5. Seguridad (factor negativo - protector)
        seguridad_factor = -norm(self.satisfactores["Security"], seguridad_poblacion)

        # 6. Social (factor negativo - protector)
        social_factor = -norm(self.satisfactores["Social"], social_poblacion)

        # 7. Estima (factor negativo - protector)
        estima_factor = -norm(self.satisfactores["Esteem"], estima_poblacion)

        # 8. Familia (factor negativo - protector)
        mi_familiares = 0
        mi_familiares += sum(1 for _p in self.padres if _p.is_alive)  # 20261128: uno o dos progenitores
        for hijo in self.children:
            if hasattr(hijo, 'unique_id') and hijo.is_alive:
                mi_familiares += 1
        for hermano_id in self.hermanos:
            hermano = _get_agent_by_id(self.model.schedule, hermano_id)
            if hermano and hermano.is_alive:
                mi_familiares += 1

        familia_factor = -norm(mi_familiares, familiares_poblacion)

        # 9. Amigos (factor negativo - protector)
        amistad_factor = -norm(len(self.amigos), amistad_poblacion)

        # ======================================================================
        # 🆕 CALCULAR Rₘ FINAL (SUMA DE TODOS LOS FACTORES)
        # ======================================================================
        Rₘ = (edad_factor + crias_factor + densidad_factor +
              energia_factor + seguridad_factor + social_factor + estima_factor + familia_factor + amistad_factor)

        # ======================================================================
        # 🆕 CAMBIO CRÍTICO 2026-02-02: PERMITIR VALORES NEGATIVOS
        # ======================================================================
        # VERSIÓN ANTERIOR: Rₘ_final = max(Rₘ, 0.0) (truncaba a cero)
        # VERSIÓN NUEVA: Rₘ_final = Rₘ (puede ser negativo)
        # ======================================================================
        Rₘ_final = Rₘ  # 🆕 PERMITIR VALORES NEGATIVOS

        # ======================================================================
        # 🚨 CORRECCIÓN CRÍTICA: ALMACENAR FACTORES ANTES DE RETORNAR
        # ======================================================================
        # MOTIVO: En la versión anterior, estos diccionarios solo se llenaban
        #         si se llegaba al final del método, pero había returns tempranos
        #         que dejaban diccionarios vacíos
        # CAMBIO: Asegurar que los factores se almacenen en TODOS los caminos
        # ======================================================================
        self.factores_Rₘ = {
            'edad': edad_factor,
            'crias': crias_factor,
            'densidad': densidad_factor,
            'energia': energia_factor,
            'seguridad': seguridad_factor,
            'social': social_factor,
            'estima': estima_factor,
            'familia': familia_factor,
            'amistad': amistad_factor
        }

        self.Rₘ_calculado = Rₘ_final

        # 🔍 DEBUG CRÍTICO 2026-02-05: Verificar que factores se llenaron
        # if self.unique_id <= 2:
        #    print(f"   ✅ Factores Rₘ calculados: {len(self.factores_Rₘ)} factores")
        #    print(f"   Rₘ_calculado = {Rₘ_final:.6f}")
        #    print(
        #        f"   Primeros 3 factores: edad={edad_factor:.6f}, crias={crias_factor:.6f}, densidad={densidad_factor:.6f}")

        # 🆕 RETORNAR VALOR EXPLÍCITAMENTE
        return Rₘ_final

    def _calcular_Rᵣ_emergente(self):
        """
        VERSIÓN CORREGIDA: Calcula aptitud reproductiva emergente (Rᵣ) con normalización consistente.

        🆕 MODIFICACIÓN 2026-02-13: ELIMINADA LLAMADA A _registrar_factores_a_csv()
        MOTIVO: Eliminar reportes detallados según requerimiento

        🆕 MODIFICACIÓN 2026-02-16: CAMBIO EN CÁLCULO DEL FACTOR EDAD
        CAMBIO:
            - ANTES: distancia a edad óptima fija (30 años)
            - AHORA: percentil de edad con máxima aptitud en mediana
            - Fórmula: 1 - (distancia al percentil 50 * 2) → rango [0,1]
        MOTIVO: Eliminar parámetros arbitrarios (30 años) y usar distribución real

        🆕 MODIFICACIÓN 2026-02-17: REVERSIÓN DEL CÁLCULO DEL FACTOR EDAD
        CAMBIO:
            - ANTES: percentil de edad (posición relativa en la población)
            - AHORA: distancia absoluta a la mediana poblacional dividida por normalización
            - Fórmula: edad_factor_Rr = abs(edad_dias - mediana) / normalizacion
        MOTIVO: Cumplir con el requerimiento específico de usar la mediana y normalización
        """
        # 🔍 DEBUG CRÍTICO 2026-02-05: Diagnóstico de ejecución
        # if self.unique_id <= 2:
        #    print(f"🔍 DEBUG Rᵣ: Agente {self.unique_id} iniciando cálculo en tick {self.model.schedule.steps}")

        # 🆕 MODIFICACIÓN: ELIMINAR FILTRO POR EDAD
        # ANTERIOR: if self.age < (12 * 365): return 0.0
        # NUEVO: Calcular para todos los agentes

        agentes_vivos = self.model.get_agentes_vivos()

        # 🔍 DEBUG CRÍTICO 2026-02-05
        # if self.unique_id <= 2:
        #    print(f"   Agentes vivos obtenidos: {len(agentes_vivos) if agentes_vivos else 0}")

        # ======================================================================
        # 🚨 CORRECCIÓN CRÍTICA: INICIALIZAR DICCIONARIOS DE FACTORES AL INICIO
        # ======================================================================
        # MOTIVO: Asegurar que los diccionarios existan incluso si hay retorno temprano
        # CAMBIO: Inicializar diccionarios vacíos al inicio del método
        # ======================================================================
        if not hasattr(self, 'factores_Rᵣ'):
            self.factores_Rᵣ = {}
        if not hasattr(self, 'Rᵣ_calculado'):
            self.Rᵣ_calculado = 0.0

        # 🆕 MODIFICACIÓN 2026-02-XX: NO VACIAR DICCIONARIOS SI NO HAY AGENTES VIVOS
        # Mantener los valores existentes o retornar el valor calculado anterior
        if not agentes_vivos:
            # NO VACIAR LOS DICCIONARIOS - mantener valores anteriores
            # self.factores_Rᵣ = {}  # ¡ESTA LÍNEA CAUSABA EL PROBLEMA! - ELIMINADA
            # self.Rᵣ_calculado = 0.0  # Mantener valor anterior en lugar de 0.0
            return getattr(self, 'Rᵣ_calculado', 0.0)  # Retornar valor existente

        # 🆕 MODIFICACIÓN: Usar TODA la población para normalización
        # ANTERIOR: Solo adultos reproductivos para comparación
        # NUEVO: Todos los agentes vivos
        poblacion_referencia = agentes_vivos  # 🆕 Usar toda la población

        # 20260801 FIX-AD (sorteo de reproducción restringido a edad reproductiva):
        # revierte parcialmente el cambio de arriba — cuando el interruptor está
        # encendido, la población de referencia para TODAS las normalizaciones de
        # Rᵣ (incluida la mediana de edad de la que depende edad_factor más abajo)
        # se restringe al rango reproductivo 12-55 años. Es la distinción
        # demográfica entre tasa bruta (toda la población) y tasa específica por
        # edad (solo quienes pueden protagonizar el evento). La muerte NO se
        # toca — sigue usando toda la población viva, porque el riesgo de morir
        # aplica a cualquier edad; ver DEFAULT_PARAMS para la asimetría
        # documentada. 20260802: rango superior 55 años añadido (petición del
        # usuario) — antes solo tenía piso, sin techo.
        if getattr(self.model, 'fix_ad_repro_restringida_edad', False):
            _pob_reproductiva = [a for a in agentes_vivos if (12 * 365) <= a.age <= (55 * 365)]
            if _pob_reproductiva:
                poblacion_referencia = _pob_reproductiva

        # ======================================================================
        # 🆕 DEFINICIÓN DE FUNCIÓN DE NORMALIZACIÓN SEGÚN TIPO
        # ======================================================================
        if self.model.normalizacion_tipo == "percentiles":
            def norm(valor, lista):
                return self._calcular_normalizacion_por_percentiles(valor, lista)
        elif self.model.normalizacion_tipo == "maximos":
            def norm(valor, lista):
                max_val = max(lista) if lista else 1.0
                return valor / max_val if max_val > 0 else 0.0
        else:  # promedios (default)
            def norm(valor, lista):
                avg_val = calcular_media(lista) if lista else 1.0
                return valor / avg_val if avg_val > 0 else 0.0

        # ======================================================================
        # 🆕 PREPARACIÓN DE DATOS POBLACIONALES PARA NORMALIZACIÓN (TODA POBLACIÓN)
        # ======================================================================

        # Listas para normalización de TODA la población
        recursos_poblacion = [a.recursos for a in poblacion_referencia]
        seguridad_poblacion = [a.satisfactores["Security"] for a in poblacion_referencia]
        social_poblacion = [a.satisfactores["Social"] for a in poblacion_referencia]
        estima_poblacion = [a.satisfactores["Esteem"] for a in poblacion_referencia]
        amistad_poblacion = [len(a.amigos) for a in poblacion_referencia]
        hijos_poblacion = [len(a.children) for a in poblacion_referencia]
        edades_poblacion = [a.age for a in poblacion_referencia]

        # Calcular exceso de densidad sobre umbral
        exceso_densidad_poblacion = []
        # Calcular familiares vivos
        familiares_poblacion = []

        for agente in poblacion_referencia:
            # Exceso de densidad
            if hasattr(agente, 'densidad_local'):
                exceso = max(0.0, agente.densidad_local - agente.density_threshold)
                exceso_densidad_poblacion.append(exceso)
            else:
                exceso_densidad_poblacion.append(0.0)

            # Familiares vivos
            familiares_agente = set()
            for _p in agente.padres:  # 20261128: uno o dos progenitores
                if _p.is_alive:
                    familiares_agente.add(_p.unique_id)
            for hijo in agente.children:
                if hasattr(hijo, 'unique_id') and hijo.is_alive:
                    familiares_agente.add(hijo.unique_id)
            for hermano_id in agente.hermanos:
                hermano = _get_agent_by_id(agente.model.schedule, hermano_id)
                if hermano and hermano.is_alive:
                    familiares_agente.add(hermano_id)
            familiares_poblacion.append(len(familiares_agente))

        # ======================================================================
        # 🆕 2026-02-17: CÁLCULO DE FACTORES - EDAD POR DISTANCIA A LA MEDIANA
        # ======================================================================
        # FACTORES POSITIVOS (AUMENTAN APTITUD REPRODUCTIVA)
        # ======================================================================

        # 1. Energía/recursos disponibles (factor positivo)
        energia_factor = norm(self.recursos, recursos_poblacion)

        # 2. Seguridad (factor positivo)
        seguridad_factor = norm(self.satisfactores["Security"], seguridad_poblacion)

        # 3. Conexión social (factor positivo)
        social_factor = norm(self.satisfactores["Social"], social_poblacion)

        # 4. Estima (factor positivo)
        estima_factor = norm(self.satisfactores["Esteem"], estima_poblacion)

        # 5. Red familiar (factor positivo)
        mi_familiares = 0
        mi_familiares += sum(1 for _p in self.padres if _p.is_alive)  # 20261128: uno o dos progenitores
        for hijo in self.children:
            if hasattr(hijo, 'unique_id') and hijo.is_alive:
                mi_familiares += 1
        for hermano_id in self.hermanos:
            hermano = _get_agent_by_id(self.model.schedule, hermano_id)
            if hermano and hermano.is_alive:
                mi_familiares += 1

        familia_factor = norm(mi_familiares, familiares_poblacion)

        # 6. Red de amigos (factor positivo)
        amistad_factor = norm(len(self.amigos), amistad_poblacion)

        # ======================================================================
        # FACTORES NEGATIVOS (LIMITAN REPRODUCCIÓN)
        # ======================================================================

        # ======================================================================
        # 🆕 MODIFICACIÓN 2026-02-17: NUEVO CÁLCULO DEL FACTOR EDAD SEGÚN REQUERIMIENTO
        # ======================================================================
        # 7. Edad (factor negativo) - basado en distancia a la mediana poblacional
        #    Calcular la mediana de edades de la población
        edades_ordenadas = sorted(edades_poblacion)
        n_edades = len(edades_ordenadas)
        if n_edades % 2 == 0:
            mediana = (edades_ordenadas[n_edades // 2 - 1] + edades_ordenadas[n_edades // 2]) / 2.0
        else:
            mediana = edades_ordenadas[n_edades // 2]

        #    Calcular distancia absoluta a la mediana
        distancia_mediana = abs(self.age - mediana)

        #    Normalizar según el tipo seleccionado
        if self.model.normalizacion_tipo == "maximos":
            max_dist = max([abs(edad - mediana) for edad in edades_poblacion]) if edades_poblacion else 1.0
            normalizacion = max_dist if max_dist > 0 else 1.0
        else:  # promedios o cualquier otro (default)
            # Para promedios, usamos el promedio de las distancias a la mediana
            distancias = [abs(edad - mediana) for edad in edades_poblacion]
            normalizacion = calcular_media(distancias) if distancias else 1.0

        edad_factor_crudo = distancia_mediana / normalizacion if normalizacion > 0 else 0.0

        #    Para reproducción, la edad es un factor NEGATIVO (limita)
        edad_factor = -edad_factor_crudo
        # ======================================================================

        # 8. Número de crías existentes (factor negativo)
        crias_factor = -norm(len(self.children), hijos_poblacion)

        # 9. Exceso de densidad (factor negativo)
        mi_exceso = max(0.0, self.densidad_local - self.density_threshold) if hasattr(self, 'densidad_local') else 0.0
        densidad_factor = -norm(mi_exceso, exceso_densidad_poblacion)

        # ======================================================================
        # 🆕 2026-02-10: FACTORES ELIMINADOS (NO EN ESPECIFICACIÓN)
        # ======================================================================
        # # 10. Cooldown reproductivo (factor negativo) - ELIMINADO
        # # 11. Carga energética de reproducción (factor negativo) - ELIMINADO

        # ======================================================================
        # 🆕 CALCULAR Rᵣ FINAL (SUMA DE TODOS LOS FACTORES)
        # ======================================================================
        Rᵣ = (energia_factor + seguridad_factor + social_factor + estima_factor + familia_factor + amistad_factor +
              edad_factor + crias_factor + densidad_factor)

        # ======================================================================
        # 🆕 CAMBIO CRÍTICO 2026-02-02: PERMITIR VALORES NEGATIVOS
        # ======================================================================
        # VERSIÓN ANTERIOR: Rᵣ_final = max(Rᵣ, 0.0) (truncaba a cero)
        # VERSIÓN NUEVA: Rᵣ_final = Rᵣ (puede ser negativo)
        # ======================================================================
        Rᵣ_final = Rᵣ  # 🆕 PERMITIR VALORES NEGATIVOS

        # ======================================================================
        # 🚨 CORRECCIÓN CRÍTICA: ALMACENAR FACTORES ANTES DE RETORNAR
        # ======================================================================
        # MOTIVO: En la versión anterior, estos diccionarios solo se llenaban
        #         si se llegaba al final del método, pero había returns tempranos
        #         que dejaban diccionarios vacíos
        # CAMBIO: Asegurar que los factores se almacenen en TODOS los caminos
        # ======================================================================
        self.factores_Rᵣ = {
            'energia': energia_factor,
            'seguridad': seguridad_factor,
            'social': social_factor,
            'estima': estima_factor,
            'familia': familia_factor,
            'amistad': amistad_factor,
            'edad': edad_factor,
            'crias': crias_factor,
            'densidad': densidad_factor
            # 🆕 2026-02-10: Factores eliminados (no en especificación)
            # 'cooldown': cooldown_factor,  # ELIMINADO
            # 'carga_energetica': carga_energetica  # ELIMINADO
        }
        self.Rᵣ_calculado = Rᵣ_final

        # 🔍 DEBUG CRÍTICO 2026-02-05: Verificar que factores se llenaron
        # if self.unique_id <= 2:
        #    print(f"   ✅ Factores Rᵣ calculados: {len(self.factores_Rᵣ)} factores")
        #    print(f"   Rᵣ_calculado = {Rᵣ_final:.6f}")
        #    print(
        #        f"   Primeros 3 factores: energia={energia_factor:.6f}, seguridad={seguridad_factor:.6f}, social={social_factor:.6f}")

        # 🆕 RETORNAR VALOR EXPLÍCITAMENTE
        return Rᵣ_final

    """
    def _registrar_factores_a_csv(self):
        
        Registrar factores inmediatamente después de calcularlos INCLUYENDO ATRIBUTOS DEL AGENTE
        🆕 MODIFICACIÓN 2026-02-10: ESTRUCTURA CSV FINAL CON PROBABILIDADES EXPLÍCITAS
        IMPORTANTE: Esta función se llama automáticamente desde _calcular_Rₘ_emergente() y
        _calcular_Rᵣ_emergente() cada 7 ticks (cuando self.model.schedule.steps % 7 == 0).

        MECANISMO DE REGISTRO:
        1. Los factores se calculan en _calcular_Rₘ_emergente() y _calcular_Rᵣ_emergente()
        2. Los factores se almacenan en self.factores_Rₘ y self.factores_Rᵣ (diccionarios)
        3. Los valores finales se almacenan en self.Rₘ_calculado y self.Rᵣ_calculado
        4. Esta función lee esos diccionarios y valores y los escribe en el CSV
        5. El CSV se actualiza cada 7 ticks para todos los agentes vivos

        CAMBIOS CRÍTICOS:
        1. CSV contiene SOLO los 9 factores aprobados (3 positivos + 6 negativos en Rm)
        2. Mismos 9 factores en Rr con signos opuestos
        3. AGREGADAS columnas explícitas de probabilidades:
           - "Probabilidad_Muerte" después de "Rm" (mismo valor que Rm)
           - "Probabilidad_Reproduccion" después de "Rr" (mismo valor que Rr)
        4. ELIMINADOS PERMANENTEMENTE del CSV:
           - aislamiento_factor (Rm) - redundante
           - vulnerabilidad_edad_factor (Rm) - redundante
           - edad_optima_factor (Rr) - reemplazado
           - cooldown_factor (Rr) - no en especificación
           - carga_energetica (Rr) - no en especificación
           - estres_reproductivo (Rr) - no en especificación
        5. Estructura simétrica: cada factor aparece en columnas Rm y Rr
        6. Sufijo _m para factores de Rm, _r para factores de Rr

        ESTRUCTURA FINAL DEL CSV (33 columnas):
        - 11 columnas de atributos del agente
        - 9 columnas de factores Rm + Rm + Probabilidad_Muerte
        - 9 columnas de factores Rr + Rr + Probabilidad_Reproduccion
        - Total: 11 + 11 + 11 = 33 columnas

        FACTORES Rm (orden en CSV):
        1-3. Positivos: edad_factor_m, crias_factor_m, densidad_factor_m
        4-9. Negativos: energia_factor_m, seguridad_factor_m, social_factor_m,
                        estima_factor_m, familia_factor_m, amistad_factor_m
        10. Rm (riesgo de muerte calculado)
        11. Probabilidad_Muerte (= Rm, columna explícita)

        FACTORES Rr (orden en CSV):
        1-6. Positivos: energia_factor_r, seguridad_factor_r, social_factor_r,
                        estima_factor_r, familia_factor_r, amistad_factor_r
        7-9. Negativos: edad_factor_r, crias_factor_r, densidad_factor_r
        10. Rr (aptitud reproductiva calculada)
        11. Probabilidad_Reproduccion (= Rr, columna explícita)

        🆕 MODIFICACIÓN 2026-02-09: ACTUALIZACIÓN DE ENCABEZADOS CSV
        CAMBIOS:
        1. Eliminadas columnas: aislamiento_factor, vulnerabilidad_edad_factor,
           edad_optima_factor, estres_reproductivo
        2. Agregada columna: amistad_factor en factores Rm
        3. Renombrada columna edad_optima_factor a edad_factor en factores Rr
        
        archivo = f"factores_detallados_ACUMULADO_{self.model.sim_start_time}.csv"

        # ======================================================================
        # ESCRIBIR ENCABEZADO SI EL ARCHIVO NO EXISTE
        # ======================================================================
        if not os.path.exists(archivo):
            with open(archivo, 'w', encoding='utf-8') as f:
                # ================================================================
                # SECCIÓN 1: ATRIBUTOS DEL AGENTE (11 columnas)
                # ================================================================
                f.write("Simulacion_ID,Tick,Agente_ID,Edad_Anos,Recursos,")
                f.write("Seguridad_Sat,Social_Sat,Estima_Sat,")
                f.write("Amigos_Count,Hijos_Count,Familiares_Count,")

                # ================================================================
                # SECCIÓN 2: FACTORES Rm (9 factores + Rm + Probabilidad_Muerte = 11 columnas)
                # ================================================================
                # Factores POSITIVOS de Rm (aumentan riesgo)
                f.write("edad_factor_m,crias_factor_m,densidad_factor_m,")
                # Factores NEGATIVOS de Rm (protegen)
                f.write("energia_factor_m,seguridad_factor_m,social_factor_m,")
                f.write("estima_factor_m,familia_factor_m,amistad_factor_m,")
                # Probabilidad de muerte (Rm) y columna explícita
                f.write("Rm,Probabilidad_Muerte,")

                # ================================================================
                # SECCIÓN 3: FACTORES Rr (9 factores + Rr + Probabilidad_Reproduccion = 11 columnas)
                # ================================================================
                # Factores POSITIVOS de Rr (aumentan aptitud)
                f.write("energia_factor_r,seguridad_factor_r,social_factor_r,")
                f.write("estima_factor_r,familia_factor_r,amistad_factor_r,")
                # Factores NEGATIVOS de Rr (limitan)
                f.write("edad_factor_r,crias_factor_r,densidad_factor_r,")
                # Probabilidad de reproducción (Rr) y columna explícita
                f.write("Rr,Probabilidad_Reproduccion\n")

        # ======================================================================
        # CALCULAR ATRIBUTOS DEL AGENTE
        # ======================================================================
        edad_anos = self.age / 365.0

        # Amigos_Count - contar solo amigos vivos
        amigos_vivos = 0
        for amigo in self.amigos:
            if amigo.is_alive:
                amigos_vivos += 1

        # Hijos_Count - contar solo hijos vivos
        hijos_vivos = 0
        for hijo in self.children:
            if hasattr(hijo, 'is_alive') and hijo.is_alive:
                hijos_vivos += 1

        # Familiares_Count - contar familiares vivos (padre + hijos + hermanos)
        familiares_vivos = 0
        familiares_vivos += sum(1 for _p in self.padres if _p.is_alive)  # 20261128: uno o dos progenitores
        for hijo in self.children:
            if hasattr(hijo, 'is_alive') and hijo.is_alive:
                familiares_vivos += 1
        for hermano_id in self.hermanos:
            hermano = _get_agent_by_id(self.model.schedule, hermano_id)
            if hermano and hermano.is_alive:
                familiares_vivos += 1

        # ======================================================================
        # OBTENER FACTORES Rm (9 factores)
        # ======================================================================
        # IMPORTANTE: Estos factores fueron calculados previamente en _calcular_Rₘ_emergente()
        # y almacenados en self.factores_Rₘ (diccionario)
        # ======================================================================
        factores_Rm = getattr(self, 'factores_Rₘ', {})

        # Factores POSITIVOS de Rm (aumentan riesgo de muerte)
        edad_factor_m = factores_Rm.get('edad', 0.0)
        crias_factor_m = factores_Rm.get('crias', 0.0)
        densidad_factor_m = factores_Rm.get('densidad', 0.0)

        # Factores NEGATIVOS de Rm (protegen contra muerte)
        energia_factor_m = factores_Rm.get('energia', 0.0)
        seguridad_factor_m = factores_Rm.get('seguridad', 0.0)
        social_factor_m = factores_Rm.get('social', 0.0)
        estima_factor_m = factores_Rm.get('estima', 0.0)
        familia_factor_m = factores_Rm.get('familia', 0.0)
        amistad_factor_m = factores_Rm.get('amistad', 0.0)

        # Probabilidad final de muerte (Rm)
        # IMPORTANTE: Este valor fue calculado en _calcular_Rₘ_emergente()
        # y almacenado en self.Rₘ_calculado
        Rm = getattr(self, 'Rₘ_calculado', 0.0)
        # Probabilidad_Muerte es el mismo valor que Rm (columna explícita para claridad)
        Probabilidad_Muerte = Rm

        # ======================================================================
        # OBTENER FACTORES Rr (9 factores)
        # ======================================================================
        # IMPORTANTE: Estos factores fueron calculados previamente en _calcular_Rᵣ_emergente()
        # y almacenados en self.factores_Rᵣ (diccionario)
        # ======================================================================
        factores_Rr = getattr(self, 'factores_Rᵣ', {})

        # Factores POSITIVOS de Rr (aumentan aptitud reproductiva)
        energia_factor_r = factores_Rr.get('energia', 0.0)
        seguridad_factor_r = factores_Rr.get('seguridad', 0.0)
        social_factor_r = factores_Rr.get('social', 0.0)
        estima_factor_r = factores_Rr.get('estima', 0.0)
        familia_factor_r = factores_Rr.get('familia', 0.0)
        amistad_factor_r = factores_Rr.get('amistad', 0.0)

        # Factores NEGATIVOS de Rr (limitan reproducción)
        edad_factor_r = factores_Rr.get('edad', 0.0)
        crias_factor_r = factores_Rr.get('crias', 0.0)
        densidad_factor_r = factores_Rr.get('densidad', 0.0)

        # Probabilidad final de reproducción (Rr)
        # IMPORTANTE: Este valor fue calculado en _calcular_Rᵣ_emergente()
        # y almacenado en self.Rᵣ_calculado
        Rr = getattr(self, 'Rᵣ_calculado', 0.0)
        # Probabilidad_Reproduccion es el mismo valor que Rr (columna explícita para claridad)
        Probabilidad_Reproduccion = Rr

        # ======================================================================
        # ESCRIBIR FILA COMPLETA AL CSV
        # ======================================================================
        # IMPORTANTE: Esta es la escritura real de los datos en el archivo CSV
        # Se ejecuta cada 7 ticks para cada agente vivo
        # ======================================================================
        with open(archivo, 'a', encoding='utf-8') as f:
            # ================================================================
            # SECCIÓN 1: ATRIBUTOS DEL AGENTE (11 valores)
            # ================================================================
            f.write(f"{self.model.sim_id_actual},{self.model.schedule.steps},{self.unique_id},")
            f.write(f"{edad_anos:.2f},{self.recursos:.2f},")
            f.write(
                f"{self.satisfactores['Security']:.2f},{self.satisfactores['Social']:.2f},{self.satisfactores['Esteem']:.2f},")
            f.write(f"{amigos_vivos},{hijos_vivos},{familiares_vivos},")

            # ================================================================
            # SECCIÓN 2: FACTORES Rm (9 valores + Rm + Probabilidad_Muerte)
            # ================================================================
            # Factores POSITIVOS de Rm
            f.write(f"{edad_factor_m},{crias_factor_m},{densidad_factor_m},")
            # Factores NEGATIVOS de Rm
            f.write(f"{energia_factor_m},{seguridad_factor_m},{social_factor_m},")
            f.write(f"{estima_factor_m},{familia_factor_m},{amistad_factor_m},")
            # Probabilidad Rm y Probabilidad_Muerte (mismo valor)
            f.write(f"{Rm},{Probabilidad_Muerte},")

            # ================================================================
            # SECCIÓN 3: FACTORES Rr (9 valores + Rr + Probabilidad_Reproduccion)
            # ================================================================
            # Factores POSITIVOS de Rr
            f.write(f"{energia_factor_r},{seguridad_factor_r},{social_factor_r},")
            f.write(f"{estima_factor_r},{familia_factor_r},{amistad_factor_r},")
            # Factores NEGATIVOS de Rr
            f.write(f"{edad_factor_r},{crias_factor_r},{densidad_factor_r},")
            # Probabilidad Rr y Probabilidad_Reproduccion (mismo valor)
            f.write(f"{Rr},{Probabilidad_Reproduccion}\n")

        # ======================================================================
        # 🚨 CAMBIO CRÍTICO NETLOGO: ELIMINAR UMBRALES ELEVADOS AGREGADOS
        # NetLogo original no tiene estos umbrales elevados
        # Se eliminan: umbral_emergencia, umbral_seguridad_interaccion, umbral_reproduccion, _get_cached_destino, _set_cached_destino
        # ======================================================================

    # ======================================================================
        # 🚨 CAMBIO CRÍTICO NETLOGO: ELIMINAR UMBRALES ELEVADOS AGREGADOS
        # NetLogo original no tiene estos umbrales elevados
        # Se eliminan: umbral_emergencia, umbral_seguridad_interaccion, umbral_reproduccion, _get_cached_destino, _set_cached_destino
        # ======================================================================
    """


    def _referencia_semilla_por_edad(self, semilla_completa, cohortes):
        """
        20260815 (petición del usuario — coetaneidad, propuesta 3:
        "coetáneos de la semilla"). Devuelve la mediana de los fundadores
        de la MISMA franja de edad que `self` en vez de la mediana de toda
        la semilla — `cohortes_referencia['semilla_satisfactores_por_franja']`,
        calculada desde 20260804 (respaldo automático a `semilla_completa`
        si la franja propia se quedó sin fundadores, ya resuelto en
        `_crear_referencia_fija`, no se duplica ese respaldo aquí).
        """
        # 20261129: en "bandas_vecinas" la franja de fundadores se completa con las vecinas (ver _grupos_con_franjas_vecinas).
        _clave = ('semilla_satisfactores_por_franja_vecinas'
                  if _COETANEIDAD_MODOS.get(self.model.coetaneidad_modo, ('comoda', None))[1] == 'vecina'
                  else 'semilla_satisfactores_por_franja')
        por_franja = cohortes.get(_clave, {}) if cohortes else {}
        banda_propia = next((nombre for nombre, lo, hi in _FRANJAS_EDAD_DIAS if lo <= self.age < hi), None)
        return por_franja.get(banda_propia, semilla_completa)

    def _contar_familia_viva(self):
        """Función auxiliar para contar familiares vivos (padre + hijos + hermanos).

        🆕 MODIFICACIÓN 2026-02-12: FUNCIÓN AUXILIAR PARA FILTROS DUROS
        PROPÓSITO: Centralizar el conteo de familiares vivos para uso en múltiples contextos
        USO: Utilizada por filtros de protección y cálculos de factores Rm/Rr

        RETORNA:
            int: Número total de familiares vivos (padre + hijos vivos + hermanos vivos)
        """
        familia_viva = 0

        # Contar padre si está vivo
        familia_viva += sum(1 for _p in self.padres if _p.is_alive)  # 20261128: uno o dos progenitores

        # Contar hijos vivos
        for hijo in self.children:
            if hasattr(hijo, 'is_alive') and hijo.is_alive:
                familia_viva += 1

        # Contar hermanos vivos
        for hermano_id in self.hermanos:
            hermano = _get_agent_by_id(self.model.schedule, hermano_id)
            if hermano and hermano.is_alive:
                familia_viva += 1

        # 20261126 (OTROS_FAMILIARES_RED): se suman abuelo, tíos, primos, nietos y sobrinos vivos
        if getattr(self.model, 'otros_familiares_red', False):
            familia_viva += len(self._otros_familiares_vivos())

        return familia_viva

    def _referencia_cohorte_anterior(self, semilla):
        """
        20260816 (petición del usuario — tercera referencia de coetaneidad:
        "cohorte anterior" = generación de los padres, genealógica). Medianas
        de la generación inmediatamente anterior a la propia
        (`self.generacion - 1`), o `semilla` como respaldo neutro si no hay
        nadie vivo en esa generación — incluido el caso de ser fundador
        (generación 0, no existe una generación "-1"). El respaldo hace que
        el mínimo/máximo de tres referencias se comporte igual que el de
        dos (semilla, actual) sin necesitar un caso especial en la fórmula.
        """
        por_gen = getattr(self.model, 'medianas_por_generacion', {})
        return por_gen.get(self.generacion - 1, semilla)

    def _referencia_actual_por_edad(self):
        """
        20260817 (petición del usuario -- experimento de coetaneidad con
        bandas de edad). Análogo a `_referencia_semilla_por_edad`, pero
        para la referencia de "población actual" (vivos): mediana de los
        vivos de la MISMA franja de edad que self, con respaldo a la
        mediana plana de toda la población viva (`medianas_poblacion_
        actual`) si la franja propia se quedó sin nadie.
        """
        por_franja = getattr(self.model, 'medianas_actual_por_franja', {})
        banda_propia = next((nombre for nombre, lo, hi in _FRANJAS_EDAD_DIAS if lo <= self.age < hi), None)
        plano = getattr(self.model, 'medianas_poblacion_actual', {})
        return por_franja.get(banda_propia, plano)

    def _referencia_cohorte_anterior_por_edad(self, semilla):
        """
        20260817 (petición del usuario -- experimento de coetaneidad con
        bandas de edad). Análogo a `_referencia_semilla_por_edad`, pero
        para "cohorte anterior" (generación de los padres): mediana de los
        vivos de esa generación Y de la MISMA franja de edad que self.
        Respaldo en cascada: si la franja propia no tiene nadie en esa
        generación, cae a la mediana plana de la generación completa
        (`_referencia_cohorte_anterior`, que a su vez cae a `semilla` si
        tampoco hay nadie vivo en la generación) -- mismo patrón de
        respaldo que ya usa `_referencia_semilla_por_edad`.
        """
        plano = self._referencia_cohorte_anterior(semilla)
        por_gen_y_franja = getattr(self.model, 'medianas_por_generacion_y_franja', {})
        por_franja = por_gen_y_franja.get(self.generacion - 1, {})
        banda_propia = next((nombre for nombre, lo, hi in _FRANJAS_EDAD_DIAS if lo <= self.age < hi), None)
        if getattr(self.model, 'cohorte_anterior_historica', False):
            # 20261203: primero lo que tenía la generación de los padres a esta edad; si nunca pasó por ella, como antes.
            hist = self.model.historico_generacion_y_franja.get(self.generacion - 1, {})
            if banda_propia in hist:
                return hist[banda_propia]
        return por_franja.get(banda_propia, plano)

    def _referencia_semilla_por_edad_suavizada(self, semilla_completa, cohortes):
        """
        20260817 (4/4) -- config F ("bandas_suavizadas"): versión suavizada
        de `_referencia_semilla_por_edad`. En vez de usar la mediana de la
        banda tal cual (o la plana si está vacía -- blanco/negro), MEZCLA
        banda y plana según confiabilidad (tamaño de muestra + ancho de la
        banda) -- ver `_combinar_banda_con_plana`.
        """
        por_franja = cohortes.get('semilla_satisfactores_por_franja', {}) if cohortes else {}
        banda_propia = next((nombre for nombre, lo, hi in _FRANJAS_EDAD_DIAS if lo <= self.age < hi), None)
        banda = por_franja.get(banda_propia)
        ancho = _ancho_franja_dias(banda_propia) if banda_propia else ANCHO_REFERENCIA_DIAS
        return _combinar_banda_con_plana(banda, semilla_completa, ancho)

    def _referencia_actual_por_edad_suavizada(self):
        """20260817 (4/4) -- config F, versión suavizada de `_referencia_actual_por_edad`."""
        por_franja = getattr(self.model, 'medianas_actual_por_franja', {})
        banda_propia = next((nombre for nombre, lo, hi in _FRANJAS_EDAD_DIAS if lo <= self.age < hi), None)
        banda = por_franja.get(banda_propia)
        plano = getattr(self.model, 'medianas_poblacion_actual', {})
        ancho = _ancho_franja_dias(banda_propia) if banda_propia else ANCHO_REFERENCIA_DIAS
        return _combinar_banda_con_plana(banda, plano, ancho)

    def _referencia_cohorte_anterior_por_edad_suavizada(self, semilla):
        """20260817 (4/4) -- config F, versión suavizada de `_referencia_cohorte_anterior_por_edad`."""
        plano = self._referencia_cohorte_anterior(semilla)
        por_gen_y_franja = getattr(self.model, 'medianas_por_generacion_y_franja', {})
        por_franja = por_gen_y_franja.get(self.generacion - 1, {})
        banda_propia = next((nombre for nombre, lo, hi in _FRANJAS_EDAD_DIAS if lo <= self.age < hi), None)
        banda = por_franja.get(banda_propia)
        ancho = _ancho_franja_dias(banda_propia) if banda_propia else ANCHO_REFERENCIA_DIAS
        return _combinar_banda_con_plana(banda, plano, ancho)

    def _termino_coetaneidad(self, valor_propio, clave, epsilon, es_riesgo,
                              ref_semilla, ref_actual, ref_cohorte,
                              incluir_semilla=True):
        """
        20260817 (petición del usuario -- experimento de bandas de edad y
        "producto de las 3 referencias", ver changelog_maslow_v3.md
        sección "20260817"). Calcula UN término log(razón) según
        `self.model.coetaneidad_modo`:

          "comoda"/"bandas_comoda": una sola razón contra la referencia
            MÁS FÁCIL de las tres (MIN si es protección, MAX si es
            riesgo) -- mecanismo sin cambios desde el 20260816, la
            diferencia entre estos dos modos está en si `ref_semilla`/
            `ref_actual`/`ref_cohorte` ya vienen filtradas por banda de
            edad o no (se resuelve en el punto de llamada).
          "producto_plano"/"producto_bandas": se suman los 3 log(razón),
            uno por referencia, en vez de un solo log contra la más
            fácil -- el agente tiene que verse bien contra las TRES a la
            vez, no solo contra la más benévola.

        PISO_LOG=1e-3 se aplica a CADA razón antes de tomar el logaritmo
        (nunca como resta de logs por separado) -- mismo patrón ya
        probado en el resto del archivo, evita que un satisfactor en 0.0
        (estado real y frecuente, no un caso límite) mande el término a
        -infinito.

        `incluir_semilla=False` -- excepción para "contactos con amigos":
        los fundadores no tienen historial de contactos en el tick 0 (ver
        20260815-16), así que esa referencia nunca participa, en ninguno
        de los modos -- siempre 2 referencias, nunca 3.

        20260817 (2/2) -- modos "promedio_*": igual que "producto_*" (suma
        de los 3 log(razón), usa las 3 referencias a la vez) pero DIVIDIDO
        entre el número de referencias -- media geométrica de las razones
        en vez de su producto, para no triplicar la escala de D (ver nota
        junto a _COETANEIDAD_MODOS).
        """
        PISO_LOG = 1e-3
        modo = getattr(self.model, 'coetaneidad_modo', 'comoda')
        combinacion, _ = _COETANEIDAD_MODOS.get(modo, ('comoda', None))

        referencias = []
        pesos = []  # 20261125: personas detrás de cada referencia (solo los usa "ponderado")
        _np = lambda d: d.get('n_plano', d.get('n', 0)) or 0
        if incluir_semilla:
            referencias.append(ref_semilla.get(clave, 0.0)); pesos.append(_np(ref_semilla))
        referencias.append(ref_actual.get(clave, 0.0)); pesos.append(_np(ref_actual))
        # 20261124 (REV-4): para los fundadores la cohorte anterior cae en la semilla, que no tiene
        # mediana_contactos_amigos; el 0.0 por omisión metía justo la referencia que incluir_semilla=False excluye.
        if incluir_semilla or clave in ref_cohorte:
            referencias.append(ref_cohorte.get(clave, 0.0)); pesos.append(_np(ref_cohorte))

        if combinacion == 'ponderado':
            logs = [self.model._f_razon((valor_propio + epsilon) / (ref + epsilon)) for ref in referencias]
            w = sum(pesos)
            if w <= 0:
                return sum(logs) / len(logs)
            return sum(p * x for p, x in zip(pesos, logs)) / w

        if combinacion in ('producto', 'promedio') and incluir_semilla and                 getattr(self.model, 'peso_fundadores_modo', 'fijo') != 'fijo':
            # 20261203 PESO_FUNDADORES="memoria_viva": la vara de los fundadores (índice 0) pesa la fracción de
            # fundadores entre los vivos; las otras dos pesan 1. Suma: Σ w·log. Promedio: Σ w·log / Σ w.
            w_s = getattr(self.model, 'peso_vara_fundadores', 1.0)
            ws = [w_s] + [1.0] * (len(referencias) - 1)
            total = sum(w * self.model._f_razon((valor_propio + epsilon) / (ref + epsilon)) for w, ref in zip(ws, referencias))
            if combinacion == 'promedio':
                total /= sum(ws)
            return total

        if combinacion in ('producto', 'promedio'):
            total = 0.0
            for ref in referencias:
                razon = (valor_propio + epsilon) / (ref + epsilon)
                total += self.model._f_razon(razon)
            if combinacion == 'promedio':
                total /= len(referencias)
            return total
        else:
            vara = max(referencias) if es_riesgo else min(referencias)
            razon = (valor_propio + epsilon) / (vara + epsilon)

            # 20260817 (3/3) -- diagnóstico opcional (petición del usuario,
            # discusión en changelog_maslow_v3.md sección "20260817"): ¿de
            # cuál de las 3 referencias sale la vara ganadora, y con cuántos
            # agentes detrás (clave 'n', ver _actualizar_medianas_poblacion_
            # actual)? Sirve para distinguir "la banda de edad genuinamente
            # afloja el estándar" de "la banda de edad tiene tan pocos
            # agentes que su mediana es puro ruido". Apagado por default
            # (interruptor DIAGNOSTICO_VARA_GANADORA) -- cero costo extra en
            # corridas normales, no toca el sorteo ni el resultado.
            if getattr(self.model, 'diagnostico_vara_ganadora', False):
                fuentes = []
                if incluir_semilla:
                    fuentes.append(('semilla', ref_semilla))
                fuentes.append(('actual', ref_actual))
                fuentes.append(('cohorte', ref_cohorte))
                nombre_ganador, ref_ganador = (
                    max(fuentes, key=lambda f: f[1].get(clave, 0.0)) if es_riesgo
                    else min(fuentes, key=lambda f: f[1].get(clave, 0.0))
                )
                # 20260817 (matriz 6x3 con diagnóstico): se cambia de lista
                # (un tuple por evento) a Counter con el 'n' ya en cubetas --
                # con poblaciones que llegan a miles de agentes en corridas
                # largas, una lista de eventos crecía sin control de memoria;
                # el Counter se queda del mismo tamaño (pocas decenas de
                # llaves) sin importar cuántos ticks corran.
                _n = ref_ganador.get('n', None)
                if _n is None:
                    _cubeta = 'n=?'
                elif _n <= 2:
                    _cubeta = 'n<=2'
                elif _n <= 5:
                    _cubeta = 'n 3-5'
                elif _n <= 19:
                    _cubeta = 'n 6-19'
                else:
                    _cubeta = 'n>=20'
                if not hasattr(self.model, '_dbg_vara_ganadora'):
                    self.model._dbg_vara_ganadora = Counter()
                self.model._dbg_vara_ganadora[(nombre_ganador, _cubeta)] += 1

            return self.model._f_razon(razon)

    def _termino_abundancia_local(self):
        """20261205 (factor del entorno, ABUNDANCIA_LOCAL): Energía renovable que hay en la celda del agente y sus 8
        vecinas, contra la suma de los umbrales de Energía de los agentes que viven en esas mismas 9 celdas.
        Razón > 1: el entorno alcanza para cubrir la necesidad fisiológica de quienes lo comparten. Junta recursos y
        hacinamiento en un solo término. Sustento: Maslow (necesidades fisiológicas, el satisfactor disponible) y
        dependencia de la densidad / capacidad de carga (Verhulst). Misma transformación f de los demás términos."""
        e = 1e-6
        celdas = self.model.grid.get_neighborhood(self.pos, moore=True, include_center=True)
        rr = self.model.recursos_renovables
        oferta = sum(rr.get(c, 0.0) for c in celdas)
        demanda = sum(a.umbral_energia_personal for a in self.model.grid.get_cell_list_contents(celdas)
                      if getattr(a, 'alive', True))
        return self.model._f_razon((oferta + e) / (demanda + e))

    def _termino_razon_local_absoluta(self):
        """20261205 (4) (RAZON_LOCAL_ABSOLUTA, propuesta del usuario). "global": Energía renovable del mundo / umbrales de
        Energía de todos los vivos, igual para todos ese día. "propio": Energía renovable en la celda del agente y sus 8
        vecinas / umbral de Energía del propio agente (no divide entre los vecinos: el hacinamiento ya entra por la
        Seguridad con DENSIDAD_MODO). Misma transformación f de los demás términos."""
        e = 1e-6
        if self.model.razon_local_absoluta == 'global':
            return self.model._f_razon(self.model._razon_energia_global())
        celdas = self.model.grid.get_neighborhood(self.pos, moore=True, include_center=True)
        rr = self.model.recursos_renovables
        oferta = sum(rr.get(c, 0.0) for c in celdas)
        return self.model._f_razon((oferta + e) / (self.umbral_energia_personal + e))

    def _terminos_umbral_propio(self):
        """20261204 (camino i): suma de f(satisfactor / umbral personal) para Energía, Seguridad, Social y Estima.
        f es la misma transformación de los demás términos (TERMINO_MODO). Un menor de 12 años con
        FORMULA_MENORES_BASICA no suma la Estima, igual que en la vara de población."""
        if self.model.cuidado_padres and self.age < 12 * 365:  # 20261205 CUIDADO_PADRES
            _vivos = [_p for _p in self.padres if _p.is_alive]
            if _vivos:
                return sum(_p._terminos_umbral_propio() for _p in _vivos) / len(_vivos)
        e = 1.0 if self.model.laplace_satisfactores else 1e-6  # 20261205 (4)
        f = self.model._f_razon
        t = (f((self.recursos + e) / (self.umbral_energia_personal + e)) +
             f((self.satisfactores["Security"] + e) / (self.umbral_seguridad_personal + e)) +
             f((self.satisfactores["Social"] + e) / (self.umbral_social_personal + e)))
        if not (getattr(self.model, 'formula_menores_basica', False) and self.age < 12 * 365):
            t += f((self.satisfactores["Esteem"] + e) / (self.umbral_estima_personal + e))
        return t

    def _contar_contactos_con_amigos(self):
        """
        20260815 (petición del usuario — factor de red de amigos, protección
        de muerte / promoción de reproducción). Cuenta cuántas entradas de
        `self.contactos` (ventana móvil de los últimos MAX_CONTACTOS
        encuentros, con duplicados — ver `_add_contacto`) corresponden a
        agentes que HOY son amigos — no el conteo de amigos en sí (eso ya
        es `factor_amistad`), sino qué tan seguido se encuentra realmente
        con ellos.
        """
        if not self.amigos or not self.contactos:
            return 0
        ids_amigos = {getattr(a, 'unique_id', None) for a in self.amigos}
        return sum(1 for c in self.contactos if c in ids_amigos)

    def _esta_protegido_de_muerte(self):
        """
        Verifica si el agente está protegido de evaluación de muerte por filtros duros.

        🆕 MODIFICACIÓN 2026-02-13: CAMBIO DE "Y" A "O" EN FILTROS DE PROTECCIÓN
        CAMBIO CRÍTICO: Separar las condiciones de "Y" a "O" según requerimiento:
            ANTES: autorrealizado *Y* (padre+hermano+amigo vivos) → protegido
            AHORA: autorrealizado *O* (padre+hermano+amigo vivos) → protegido

        MOTIVO: Ampliar la protección contra muerte a más agentes,
                balanceando muerte vs. reproducción (~40-60% población protegida)

        DIAGRAMA DE FLUJO MODIFICADO:

        POBLACIÓN TOTAL (100%)
                 │
                 ▼
        ¿Autorrealizado?
                 │
            ┌────┴────┐
            ▼         ▼
           SÍ        NO
         PROTEGIDO    │
         (return)     ▼
                    ¿Padre vivo Y hermano vivo Y amigo vivo?
                      │
                 ┌────┴────┐
                 ▼         ▼
                SÍ        NO
              PROTEGIDO  EVALUADO
              (return)   (return False)

        FILTROS IMPLEMENTADOS (EVALUACIÓN SECUENCIAL):

        1) FILTRO DE AUTORREALIZACIÓN:
           - Si autorrealizado → return True (PROTEGIDO, excluido de muerte)
           - Justificación: Agentes que han satisfecho todas las necesidades base tienen
             mayor resiliencia y capacidad de supervivencia (teoría de Maslow)

        2) FILTRO DE RED DE SOPORTE ROBUSTA (evaluado solo si NO autorrealizado):
           - Si tiene padre vivo Y hermano vivo Y amigo vivo → return True (PROTEGIDO)
           - Justificación: Meta-análisis con 308,849 participantes muestra que redes
             sociales/familiares robustas aumentan supervivencia 50-91%
             (Holt-Lunstad et al. 2010)

        3) Si NO cumple ningún filtro → return False (EVALUADO para muerte)

        RETORNA:
            bool: True si protegido (excluido de evaluación), False si debe ser evaluado
        """
        # ======================================================================
        # FILTRO 1: AUTORREALIZACIÓN (primera verificación)
        # ======================================================================
        if self.autorealizada:
            return True  # PROTEGIDO - excluido de evaluación de muerte

        # ======================================================================
        # FILTRO 2: RED DE SOPORTE ROBUSTA (segunda verificación)
        # Solo se evalúa si NO está autorrealizado
        # ======================================================================
        # Verificar padre vivo
        tiene_padre_vivo = any(_p.is_alive for _p in self.padres)  # 20261128: uno o dos progenitores

        # Verificar al menos un hermano vivo
        tiene_hermano_vivo = False
        for hermano_id in self.hermanos:
            hermano = _get_agent_by_id(self.model.schedule, hermano_id)
            if hermano and hermano.is_alive:
                tiene_hermano_vivo = True
                break  # Con uno es suficiente

        # Verificar al menos un amigo vivo
        tiene_amigo_vivo = False
        for amigo in self.amigos:
            if amigo.is_alive:
                tiene_amigo_vivo = True
                break  # Con uno es suficiente

        # 🆕 MODIFICACIÓN 2026-02-13: CAMBIO DE "Y" A "O" EN FILTROS DE PROTECCIÓN
        # ANTES: if tiene_padre_vivo and tiene_hermano_vivo and tiene_amigo_vivo:
        # AHORA: if tiene_padre_vivo or tiene_hermano_vivo or tiene_amigo_vivo:
        if tiene_padre_vivo or tiene_hermano_vivo or tiene_amigo_vivo:
            return True  # PROTEGIDO - excluido de evaluación de muerte

        # ======================================================================
        # NO PROTEGIDO - debe ser evaluado para muerte
        # ======================================================================
        return False

    def _actualizar_autorealizacion_binaria(self):
        """Versión optimizada"""
        # Evaluación directa sin crear listas intermedias
        base_satisfecha = (
                self.recursos > self.umbral_energia_personal and
                self.satisfactores["Security"] > self.umbral_seguridad_personal and
                self.satisfactores["Social"] > self.umbral_social_personal and
                self.satisfactores["Esteem"] > self.umbral_estima_personal
        )

        self.autorealizada = base_satisfecha
        self.satisfactores["SelfAct"] = 100.0 if base_satisfecha else 0.0

    #202602170904 SE DESACTIVA
    #def _update_satisfactores(self):
    #    """Versión optimizada"""
        #disminucion = self.model.params.get("disminucion", 0.05)
        #self.satisfactores["SelfAct"] = max(0.0, self.satisfactores["SelfAct"] - disminucion * 0.1)

    # ======================================================================
    # 🆕 MODIFICACIÓN 4: REESCRIBIR _actualizar_necesidades_y_umbrales()
    # ======================================================================
    # Objetivo: Separar satisfacción de crecimiento de umbral (umbral no crece instantáneamente)
    # Reemplaza el método _update_needs() actual
    # ======================================================================
    def _actualizar_necesidades_y_umbrales(self):
        """
        Actualización retardada tipo NetLogo.
        Los umbrales solo crecen si la necesidad estuvo satisfecha en el tick anterior.

        DOCUMENTACIÓN DE CAMBIO:
        - Reemplaza _update_needs() que tenía crecimiento condicional
        - Implementa retardo de 1 tick en crecimiento de umbrales
        - Estado anterior almacenado en atributos específicos
        """
        # Estado actual de satisfacción
        energia_satisfecha_ahora = self.recursos >= self.umbral_energia_personal
        seguridad_satisfecha_ahora = self.satisfactores["Security"] >= self.umbral_seguridad_personal
        social_satisfecha_ahora = self.satisfactores["Social"] >= self.umbral_social_personal
        estima_satisfecha_ahora = self.satisfactores["Esteem"] >= self.umbral_estima_personal

        _xp = getattr(self, '_extra_umbral_parto', None)  # 20261209: la subida temporal del parto no crece
        if _xp:
            self.umbral_energia_personal -= _xp[0]; self.umbral_seguridad_personal -= _xp[1]
        # CRECIMIENTO DE UMBRALES (con retardo)
        # Solo crece si EN EL TICK ANTERIOR ya estaba satisfecho
        # 20261124 (REV-6): el retardo solo se aplicaba a Estima; la tesis y este docstring lo declaran para los cuatro.
        if self.energia_satisfecha_anterior and energia_satisfecha_ahora:
            self.umbral_energia_personal *= self.model._g_umbral()

        if self.seguridad_satisfecha_anterior and seguridad_satisfecha_ahora:
            self.umbral_seguridad_personal *= self.model._g_umbral()

        if self.social_satisfecha_anterior and social_satisfecha_ahora:
            self.umbral_social_personal *= self.model._g_umbral()

        if self.estima_satisfecha_anterior and estima_satisfecha_ahora:
            self.umbral_estima_personal *= self.model._g_umbral()

        # 20261204 HERENCIA_UMBRALES="gradual": mientras es menor, el umbral efectivo mezcla el propio con el heredado
        if self._umbrales_heredados is not None:
            self._mezclar_umbrales_heredados((self.energia_satisfecha_anterior and energia_satisfecha_ahora,
                                              self.seguridad_satisfecha_anterior and seguridad_satisfecha_ahora,
                                              self.social_satisfecha_anterior and social_satisfecha_ahora,
                                              self.estima_satisfecha_anterior and estima_satisfecha_ahora))

        if _xp:
            self.umbral_energia_personal += _xp[0]; self.umbral_seguridad_personal += _xp[1]
        # Guardar estado actual para próximo tick
        self.energia_satisfecha_anterior = energia_satisfecha_ahora
        self.seguridad_satisfecha_anterior = seguridad_satisfecha_ahora
        self.social_satisfecha_anterior = social_satisfecha_ahora
        self.estima_satisfecha_anterior = estima_satisfecha_ahora

    def _mezclar_umbrales_heredados(self, crece):
        """20261204 HERENCIA_UMBRALES="gradual" (ver DEFAULT_PARAMS). `crece` dice, por necesidad (E, S, Soc, Est), si
        se cumplió hoy la regla de crecimiento (satisfecha ayer y hoy). El umbral propio crece con esa regla; el
        efectivo es propio + w × max(0, heredado − propio), w = edad / 12 años. A los 12 años termina la mezcla."""
        g = self.model._g_umbral()
        propios = tuple(p * g if c else p for p, c in zip(self._umbrales_propios, crece))
        w = min(1.0, self.age / (12 * 365))
        (self.umbral_energia_personal, self.umbral_seguridad_personal,
         self.umbral_social_personal, self.umbral_estima_personal) = (
            p + w * max(0.0, h - p) for p, h in zip(propios, self._umbrales_heredados))
        if w >= 1.0:
            self._umbrales_heredados = None
            self._umbrales_propios = None
        else:
            self._umbrales_propios = propios

    def _morir(self, causa):
        """Metodo centralizado para registrar la muerte de un agente"""
        self.causa_muerte = causa

        # 20260803 FIX-AE: instrumentación pedida por el usuario para el
        # piloto — de las muertes que ocurren, cuántas tienen algún
        # satisfactor exactamente en 0 en el momento de morir, y cuál.
        # Se registra aquí (no en la evaluación de probabilidad, que corre
        # cada semana para TODOS los agentes vivos, mueran o no) porque la
        # pregunta es sobre muertes, no sobre evaluaciones.
        _diag_szero = getattr(self.model, '_diag_muertes_satisfactor_cero_tick', None)
        if _diag_szero is not None:
            if self.recursos <= 0.0:
                _diag_szero['Energy'] = _diag_szero.get('Energy', 0) + 1
            if self.satisfactores["Security"] <= 0.0:
                _diag_szero['Security'] = _diag_szero.get('Security', 0) + 1
            if self.satisfactores["Social"] <= 0.0:
                _diag_szero['Social'] = _diag_szero.get('Social', 0) + 1
            if self.satisfactores["Esteem"] <= 0.0:
                _diag_szero['Esteem'] = _diag_szero.get('Esteem', 0) + 1

        # 20260804: perfil exacto de esta muerte (satisfactores, hijos, amigos,
        # familiares vivos) — investigación del pico de muertes 12-18 años.
        registrar_perfil_muerte_acumulativo(
            self.model, getattr(self.model, 'sim_id_actual', 1), self, causa)

        if getattr(self.model, 'gestacion_real', False):  # 20261210: muerte en la gestación (el hijo no nace) o lactancia
            if getattr(self, '_gestacion', None) is not None:
                self._gest_log('muerte_gestante', *self._gestacion.get('dote', (0.0, 0.0)))  # 20261211: dote perdida
            elif getattr(self, '_costo_parto_total', None) is not None:
                self._gest_log('muerte_lactancia', self._costo_parto_total[0], self._costo_parto_total[1])

        self.is_alive = False
        # OPT-4: remover del diccionario para que no participe en calculos
        self.model._agentes_dict.pop(self.unique_id, None)
        # 20261124 (REV-3): el muerto salía del diccionario pero seguía en la agenda y ocupando su celda
        # (bloqueaba _move_randomly) y en la lista de vivos hasta el día siguiente.
        self.model.schedule.remove(self)
        if self.pos is not None:
            self.model.grid.remove_agent(self)
        self.model.marcar_cache_como_dirty()
        if getattr(self.model, 'memoria_sin_muertos', False):  # 20261212: los muertos salen de la memoria de los vivos
            _uid = self.unique_id
            for _a in list(self.model._agentes_dict.values()):
                _m = getattr(_a, 'memoria', None)
                if _m and _m.pop(_uid, None) is not None:
                    _a._ver_valor = getattr(_a, '_ver_valor', 0) + 1  # invalida la cache del vinculo
        if getattr(self.model, 'amistad_cierre_por_muerte', False):  # 20261214 (punto 6): la muerte cierra sus amistades
            for _am in list(getattr(self, 'amigos', [])):
                self.model._disolver_amistad(self, _am, "examigo_muerte")

        # 🆕 CORRECCIÓN: Registrar edad AL INICIO del tick (antes del incremento)
        # _run_contadores() ya incrementó la edad en +1, debemos restarlo
        edad_al_morir = self.age - 1  # Edad al inicio del tick

        # Registrar en las estadísticas del modelo CON EDAD CORREGIDA
        self.model.total_muertes += 1
        self.model.muertes_edad_acumuladas.append(edad_al_morir)  # 🆕 CAMBIADO: edad_al_morir
        self.model.muertes_recientes_ages.append(edad_al_morir / 365)  # 🆕 CAMBIADO: edad_al_morir
        self.model.edades_muertos.append(edad_al_morir / 365)  # 🆕 CAMBIADO: edad_al_morir

        # ======================================================================
        # 🆕 MODIFICACIÓN: REGISTRAR TIEMPO HASTA MUERTE (MODIFICACIÓN SOLICITADA)
        # ======================================================================
        # Registrar tiempo desde última reproducción o desde nacimiento
        if self.last_reproduction_tick > 0:
            tiempo_hasta_muerte = self.model.schedule.steps - self.last_reproduction_tick
        else:
            tiempo_hasta_muerte = self.model.schedule.steps  # Desde inicio de simulación

        if not hasattr(self.model, 'muertes_recientes_tiempos'):
            self.model.muertes_recientes_tiempos = []
        self.model.muertes_recientes_tiempos.append(tiempo_hasta_muerte)
        # ======================================================================

        # 🆕 INCREMENTAR CONTADOR DE MUERTES EN ESTE TICK (MODIFICACIÓN SOLICITADA)
        if not hasattr(self.model, 'muertes_este_tick'):
            self.model.muertes_este_tick = 0
        self.model.muertes_este_tick += 1
        # ======================================================================

        # 20260730: contador de diagnóstico demográfico por causa, para
        # registrar_diagnostico_demografico_acumulativo (se resetea cada tick
        # en MaslowModel.step(), a diferencia de muertes_este_tick).
        _diag = getattr(self.model, '_diag_muertes_causa_tick', None)
        if _diag is not None:
            _diag[causa] = _diag.get(causa, 0) + 1

        # 🆕 OBTENER PROBABILIDAD DE MUERTE ACTUAL DEL AGENTE
        probabilidad_muerte_utilizada = self.probabilidad_muerte_actual

        # 🆕 REGISTRAR EN ARCHIVO CON PROBABILIDAD DE MUERTE Y EDAD CORREGIDA
        registrar_muerte_acumulativo(
            self.model,
            self.model.sim_id_actual,
            self.unique_id,
            self.model.schedule.steps,
            edad_al_morir,  # 🆕 CAMBIADO: usar edad_al_morir en lugar de self.age
            causa,
            probabilidad_muerte_utilizada  # 🆕 AGREGAR ESTE PARÁMETRO
        )

    def _check_death_resource_exhaustion(self):
        #"""Versión optimizada"""
        if self.recursos <= 0:
            # 🆕 MODIFICACIÓN: Pasar probabilidad de muerte (0.0 para muerte por recursos)
            # 2026-08-09: distingue la muerte por robo total de energía
            # (KillSwitch) de la falta de energía genérica — ver interact().
            if getattr(self, '_drenado_por_killswitch', False):
                self._morir("falta de energía (robo total - KillSwitch)")
            else:
                self._morir("falta de energía")
            if self.model.primer_muerto_tick is None:
                self.model.primer_muerto_tick = self.model.schedule.steps
            return


    def _calcular_probabilidad_muerte_logistica_semilla(self):
        """
        20260811 RESTAURADA (decidido con el usuario, tras confirmar que la
        híbrida del 10 de agosto no resolvía el colapso — solo lo retrasaba
        660→1318 ticks, ver `_formula_hibrida_20260810_desactivada` para el
        detalle completo de por qué se abandonó). Fórmula original de FIX-AE:
        logística sobre 6 razones contra la semilla congelada, sin ranking ni
        componente de población viva — la misma que corrió del 3 al 10 de
        agosto, y la misma que usó `transmutacion_fix` (7 de agosto).

        D = riesgo − protección ; P_muerte = 1 / (1 + e⁻ᴰ)

        protección = Σ log(max(piso, razón_X)) sobre Energy/Security/Social/
        Esteem/familia/amistad (razón = valor propio ÷ mediana de la semilla
        fundadora). riesgo = log(max(piso, crías_factor)). Sin edad_factor
        (ver DEFAULT_PARAMS — evita circularidad con el ajuste a Gompertz).

        Diferencia real con `transmutacion_fix` (20260811, decidido con el
        usuario): esta P ya NO se acumula semana a semana hasta cruzar 1.0
        (modo "determinista", el que corrió el 7 de agosto) — se evalúa
        DIRECTO cada periodo (modo "directa"/"semanal", ver DEFAULT_PARAMS
        ["HAZARD_DISPARO_MODO"] y `_check_mortality_hazard_acumulado`).
        """
        cohortes = getattr(self.model, 'cohortes_referencia', None)
        semilla = cohortes.get('semilla_satisfactores') if cohortes else None
        if not semilla:
            self.probabilidad_muerte_actual = 0.5
            self.probabilidad_muerte = 0.5
            self.riesgo_muerte = 0.5
            return 0.5

        pequeño = 1.0 if self.model.laplace_satisfactores else 1e-6  # 20261205 (4) LAPLACE_SATISFACTORES
        PISO_LOG = 1e-3

        # 20260815-16 (decidido con el usuario — "referencia más cómoda" fue
        # la GANADORA de las 5 variantes de coetaneidad probadas el
        # 20260815, ver changelog_maslow_v3.md, secciones "20260815"; las
        # otras 4 quedan conservadas, apagadas, en
        # _coetaneidad_variantes_20260815_desactivadas. El 20260816 se
        # amplía de DOS a TRES referencias: semilla, población actual, y
        # "cohorte anterior" (generación de los padres, genealógica — ver
        # `_referencia_cohorte_anterior`).
        #
        # "Referencia más cómoda": para los 6 factores de protección, la
        # vara (denominador) es la MÁS BAJA de las tres medianas — la más
        # fácil de superar. Para el riesgo (crías), la vara es la MÁS ALTA
        # de las tres — la más difícil de alcanzar, o sea menos riesgo. Al
        # agente siempre se le da el beneficio de la duda con la referencia
        # que más le favorezca.
        actual = getattr(self.model, 'medianas_poblacion_actual', semilla)
        cohorte_anterior = self._referencia_cohorte_anterior(semilla)

        # 20260817 (petición del usuario -- experimento de bandas de edad y
        # "producto de las 3 referencias", ver DEFAULT_PARAMS
        # ["COETANEIDAD_MODO"] y changelog_maslow_v3.md sección "20260817").
        # Con COETANEIDAD_MODO="comoda" (default) esto es exactamente el
        # mismo cálculo de siempre -- ref_semilla/ref_actual/ref_cohorte son
        # las medianas planas y _termino_coetaneidad reproduce el MIN/MAX de
        # una sola razón. El resto de esta función no cambia.
        _modo = self.model.coetaneidad_modo
        _tipo_banda = _COETANEIDAD_MODOS.get(_modo, ('comoda', None))[1]
        if _tipo_banda in ('dura', 'vecina'):  # 20261129: 'vecina' usa las mismas consultas; las medianas ya vienen completadas con franjas vecinas
            ref_semilla = self._referencia_semilla_por_edad(semilla, cohortes)
            ref_actual = self._referencia_actual_por_edad()
            ref_cohorte = self._referencia_cohorte_anterior_por_edad(semilla)
        elif _tipo_banda == 'suave':
            # 20260817 (4/4) -- config F: banda mezclada con plana por
            # confiabilidad (muestra + ancho), ver _combinar_banda_con_plana.
            ref_semilla = self._referencia_semilla_por_edad_suavizada(semilla, cohortes)
            ref_actual = self._referencia_actual_por_edad_suavizada()
            ref_cohorte = self._referencia_cohorte_anterior_por_edad_suavizada(semilla)
        else:
            ref_semilla, ref_actual, ref_cohorte = semilla, actual, cohorte_anterior

        num_familiares = self._contar_familia_viva()
        num_contactos_amigos = self._contar_contactos_con_amigos()

        # 20260812 (petición del usuario: medir qué tan "fuerte" es cada
        # factor) — se guarda cada uno de los términos por separado en
        # `self`, antes de sumarlos, para que el modelo pueda promediarlos
        # población-ancha en `step()` sin recalcular nada. Solo lectura,
        # no cambia el sorteo.
        self._term_muerte_energy = self._termino_coetaneidad(self.recursos, 'mediana_energy', pequeño, False, ref_semilla, ref_actual, ref_cohorte)
        self._term_muerte_security = self._termino_coetaneidad(self.satisfactores["Security"], 'mediana_security', pequeño, False, ref_semilla, ref_actual, ref_cohorte)
        self._term_muerte_social = self._termino_coetaneidad(self.satisfactores["Social"], 'mediana_social', pequeño, False, ref_semilla, ref_actual, ref_cohorte)
        self._term_muerte_esteem = self._termino_coetaneidad(self.satisfactores["Esteem"], 'mediana_esteem', pequeño, False, ref_semilla, ref_actual, ref_cohorte)
        self._term_muerte_familia = self._termino_coetaneidad(num_familiares, 'mediana_familiares', 1.0, False, ref_semilla, ref_actual, ref_cohorte)
        self._term_muerte_amistad = self._termino_coetaneidad(len(self.amigos), 'mediana_amigos', 1.0, False, ref_semilla, ref_actual, ref_cohorte)
        # 20260815-16 (petición del usuario) — red de amigos: número de
        # CONTACTOS con amigos (no el conteo de amigos, ya cubierto por
        # amistad arriba) como protección de muerte y promoción de
        # reproducción. Sin lado de semilla en NINGÚN modo: los fundadores
        # no tienen historial de contactos en el tick 0 (la amistad inicial
        # se asigna directo, sin pasar por _add_contacto — no hay dato real
        # que congelar ni que bandear).
        self._term_muerte_contactos_amigos = self._termino_coetaneidad(num_contactos_amigos, 'mediana_contactos_amigos', 1.0, False, ref_semilla, ref_actual, ref_cohorte, incluir_semilla=False)

        # 20261204 (camino i, PROTECCION_UMBRAL_PROPIO): cada satisfactor contra el umbral PERSONAL del agente
        # (Maslow directo: la necesidad está cubierta si el satisfactor alcanza su umbral). Vara propia, no de la población.
        self._term_muerte_umbrales = self._terminos_umbral_propio() if self.model.proteccion_umbral_propio else 0.0
        self._term_muerte_abundancia = self._termino_abundancia_local() if self.model.abundancia_local else 0.0  # 20261205
        self._term_muerte_rla = self._termino_razon_local_absoluta() if self.model.razon_local_absoluta else 0.0  # 20261205 (4)

        # 20261201 (FORMULA_MENORES_BASICA): a un menor de 12 años no se le evalúa por Estima, amigos ni contactos con amigos
        if getattr(self.model, 'formula_menores_basica', False) and self.age < 12 * 365:
            self._term_muerte_esteem = 0.0
            self._term_muerte_amistad = 0.0
            self._term_muerte_contactos_amigos = 0.0

        if self.model.MaxCrias > 0:
            crias_factor = (len(self.children) + 1) / (self.model.MaxCrias + 1)
            self._term_muerte_riesgo = log(max(PISO_LOG, crias_factor))
        else:
            # 20260817: crías (riesgo) recibe el MISMO tratamiento que los 7
            # de protección en todos los modos (petición del usuario,
            # confirmada explícitamente) -- es_riesgo=True usa MAX en vez de
            # MIN para "comoda"/"bandas_comoda"; en "producto_*" no cambia
            # nada (la suma de 3 logs es igual para riesgo que para protección).
            self._term_muerte_riesgo = self._termino_coetaneidad(len(self.children), 'mediana_hijos', 1.0, True, ref_semilla, ref_actual, ref_cohorte)

        proteccion = (
            self._term_muerte_energy +
            self._term_muerte_security +
            self._term_muerte_social +
            self._term_muerte_esteem +
            self._term_muerte_familia +
            self._term_muerte_amistad +
            self._term_muerte_contactos_amigos +
            self._term_muerte_umbrales +
            self._term_muerte_abundancia +
            self._term_muerte_rla
        )
        riesgo = self._term_muerte_riesgo

        D = riesgo - proteccion
        self._D_ult_muerte = D  # 20261205: para PUNTO_NEUTRO_EDAD
        if getattr(self.model, 'muerte_punto_cero', 'logistica') == 'calibrada':  # 20261202, ver DEFAULT_PARAMS
            # P ya es SEMANAL (el sorteo es semanal); el sorteo no divide entre 52 en este modo.
            _x = self.model.muerte_pendiente_b * D - self.model.muerte_c
            P_muerte = 1.0 / (1.0 + exp(-_x)) if _x > -700 else 0.0
        elif getattr(self.model, 'monoancla_k', None) is not None:  # 20261207 MONOANCLA_K
            _x = D - self.model.monoancla_k
            P_muerte = 1.0 / (1.0 + exp(-_x)) if _x > -700 else 0.0
        else:
            P_muerte = min(1.0, max(0.0, 1.0 / (1.0 + exp(-D))))
        if getattr(self.model, 'muerte_punto_cero', 'logistica') == 'restar_mitad':  # 20261201, ver DEFAULT_PARAMS
            P_muerte = max(0.0, P_muerte - 0.5)
        if self.model.punto_neutro_edad:  # 20261205: P = 0 en la mediana de D de los vecinos de edad
            P_muerte = self.model._p_punto_neutro_edad(D, self, 'muerte')

        self.probabilidad_muerte_actual = P_muerte
        self.probabilidad_muerte = P_muerte
        self.riesgo_muerte = P_muerte

        return P_muerte

    def _coetaneidad_variantes_20260815_desactivadas(self, semilla, actual, cohortes):
        """
        CONSERVADAS SOLO COMO REFERENCIA HISTÓRICA — no se llaman desde
        ningún lado. Las 4 variantes de coetaneidad probadas y descartadas
        el 20260815, antes de decidirse por "referencia más cómoda" (la que
        sí quedó activa en _calcular_probabilidad_muerte_logistica_semilla
        y _calcular_probabilidad_reproduccion_logistica_semilla). Detalle y
        comparativa completa de las 5: changelog_maslow_v3.md, secciones
        "20260815". Cada bloque calcula solo las "varas" (denominadores) de
        los 6 factores de protección + 1 de riesgo, mismo patrón que usa la
        activa — se muestran sin ejecutar la fórmula completa alrededor.
        """
        # --- Variante A (20260814): referencia dual/aditiva — cada razón
        # se suma DOS veces (semilla + actual) como términos separados, en
        # vez de resolverse a una sola vara por factor. Protección pasaba
        # de 6 a 12 términos; riesgo de 1 a 2. Resultado: mixto, 2 de 3
        # semillas mejoraban.
        def _varas_referencia_dual():
            return None  # no aplica: esta variante no usa "vara" única, ver arriba

        # --- Variante B (propuesta 1, "mejor-de-dos", 20260815): la vara de
        # protección es la MÁS ALTA de las dos medianas (nunca esconde
        # colapso); la de riesgo es la MÁS BAJA. Resultado: las 3 semillas
        # EMPEORAN de forma consistente — por construcción, siempre la
        # referencia más exigente.
        def _varas_mejor_de_dos():
            return {
                'energy': max(semilla['mediana_energy'], actual['mediana_energy']),
                'security': max(semilla['mediana_security'], actual['mediana_security']),
                'social': max(semilla['mediana_social'], actual['mediana_social']),
                'esteem': max(semilla['mediana_esteem'], actual['mediana_esteem']),
                'familiares': max(semilla['mediana_familiares'], actual['mediana_familiares']),
                'amigos': max(semilla['mediana_amigos'], actual['mediana_amigos']),
                'hijos': min(semilla['mediana_hijos'], actual['mediana_hijos']),
            }

        # --- Variante C (propuesta 3, "coetáneos de la semilla", 20260815):
        # compara contra la mediana de los fundadores de la MISMA franja de
        # edad (semilla_satisfactores_por_franja), no contra la población
        # actual en absoluto. Ya se había probado y revertido el
        # 20260804-05 por muestra chica (franja 5-12 con solo 3
        # fundadores) — se repitió con el código completo de hoy, mismo
        # resultado: sigue sin ayudar.
        def _varas_coetaneos_semilla():
            return self._referencia_semilla_por_edad(semilla, cohortes)

        # --- Variante D (propuesta 4, "solo riesgo", 20260815): protección
        # se queda con la semilla completa sin ningún cambio; solo el
        # riesgo (crías) se recalibra contra la población actual. Hallazgo
        # verificado: SIN EFECTO PRÁCTICO — la mediana de hijos vale 0.0
        # tanto en la semilla como en la población viva casi siempre (más
        # de la mitad de cualquier población tiene 0 hijos), así que
        # cambiar la fuente no cambia el resultado.
        def _varas_solo_riesgo():
            return {
                'energy': semilla['mediana_energy'], 'security': semilla['mediana_security'],
                'social': semilla['mediana_social'], 'esteem': semilla['mediana_esteem'],
                'familiares': semilla['mediana_familiares'], 'amigos': semilla['mediana_amigos'],
                'hijos': actual['mediana_hijos'],
            }

        return _varas_referencia_dual, _varas_mejor_de_dos, _varas_coetaneos_semilla, _varas_solo_riesgo

    def _formula_hibrida_20260810_desactivada(self):
        """
        CONSERVADA SOLO COMO REFERENCIA HISTÓRICA — no se llama desde ningún
        lado desde el 20260811. Fórmula híbrida (rank/n × nivel_semilla/
        nivel_actual), activa el 10 de agosto. Reemplazó a la logística
        original con la intención de evitar la muerte sincronizada de toda la
        cohorte (el ranking por cuantil, relativo a la población viva, no
        puede sincronizar por construcción). Validada con una corrida de
        5000 ticks: SÍ retrasó el colapso (660→1318 ticks) pero no lo evitó
        — 0 nacimientos en ambos casos. Se restauró la fórmula original
        arriba, con un cambio distinto para atacar la sincronización: quitar
        la acumulación semana-a-semana (ver `_calcular_probabilidad_muerte_
        logistica_semilla` y DEFAULT_PARAMS["HAZARD_DISPARO_MODO"]="directa").

        P_muerte = min(1, max(0, (rank/n) × (nivel_semilla ÷ nivel_actual)))
        """
        multiplicador = getattr(self.model, '_multiplicador_muerte_poblacion_vs_semilla', 1.0)

        if not hasattr(self, 'factores_Rₘ') or not self.factores_Rₘ:
            Rₘ = self._calcular_Rₘ_emergente()
        else:
            Rₘ = getattr(self, 'Rₘ_calculado', 0.0)

        agentes_vivos = self.model.get_agentes_vivos()
        if not agentes_vivos or len(agentes_vivos) < 2:
            cuantil = 0.5
        else:
            Rₘ_todos = []
            for agente in agentes_vivos:
                try:
                    if not hasattr(agente, 'factores_Rₘ') or not agente.factores_Rₘ:
                        Rₘ_agente = agente._calcular_Rₘ_emergente()
                    else:
                        Rₘ_agente = getattr(agente, 'Rₘ_calculado', 0.0)
                    Rₘ_todos.append(Rₘ_agente)
                except Exception:
                    Rₘ_todos.append(0.0)
            cuantil = _cuantil_interpolado(Rₘ, sorted(Rₘ_todos)) if len(Rₘ_todos) >= 2 else 0.5

        return min(1.0, max(0.0, cuantil * multiplicador))

    def _calcular_probabilidad_muerte_netlogo(self):
        """
        VERSIÓN FINAL MODIFICADA: Calcula Rₘ y lo MAPEA A PROBABILIDAD [0,1] usando cuantiles.

        🆕 MODIFICACIÓN 2026-01-30: ALMACENAR PROBABILIDAD EN EL ATRIBUTO CORRECTO
        CAMBIO: Almacenar probabilidad_mapeada en probabilidad_muerte_actual para coherencia

        🚨 MODIFICACIÓN 2026-02-XX: GARANTIZAR CÁLCULO DE Rₘ (REQUERIMIENTO 2 COMPLEMENTARIO)
        MOTIVO: Asegurar que Rₘ se calcule incluso si no se llamó previamente en el step()
        CAMBIO: Llamar a _calcular_Rₘ_emergente() si factores_Rₘ está vacío
        RAZÓN: El reporte necesita Rₘ para el mapeo por cuantiles

        🆕 MODIFICACIÓN 2026-02-XX: FUENTE ÚNICA Rₘ
        MOTIVO: Eliminar sistema paralelo de probabilidades, usar solo Rₘ
        CAMBIO: Reemplazar toda lógica previa por mapeo por cuantiles de Rₘ

        20260803 FIX-AE: si el interruptor está encendido, delega por completo
        en _calcular_probabilidad_muerte_logistica_semilla() y el ranking de
        abajo NUNCA se ejecuta para este agente en este tick. El ranking no
        se borra — sigue siendo la rama activa cuando el interruptor está
        apagado (default).
        """
        if getattr(self.model, 'fix_ae_mortalidad_logistica', False):
            return self._calcular_probabilidad_muerte_logistica_semilla()

        if self.model.MuerteProb and self.model.ProbabilidadReproduccion:
            # Flujo original: usa Rₘ_calculado si factores_Rₘ ya fue llenado
            # por _calcular_Rₘ_emergente() en este tick (paso 2 de step()).
            if not hasattr(self, 'factores_Rₘ') or not self.factores_Rₘ:
                Rₘ = self._calcular_Rₘ_emergente()
            else:
                Rₘ = getattr(self, 'Rₘ_calculado', 0.0)

            agentes_vivos = self.model.get_agentes_vivos()
            if not agentes_vivos or len(agentes_vivos) < 2:
                probabilidad_mapeada = 0.5
            else:
                # Recolectar Rₘ de todos los agentes (igual que código original)
                Rₘ_todos = []
                for agente in agentes_vivos:
                    try:
                        if not hasattr(agente, 'factores_Rₘ') or not agente.factores_Rₘ:
                            Rₘ_agente = agente._calcular_Rₘ_emergente()
                        else:
                            Rₘ_agente = getattr(agente, 'Rₘ_calculado', 0.0)
                        Rₘ_todos.append(Rₘ_agente)
                    except:
                        Rₘ_todos.append(0.0)

                # 2. Verificar que haya valores para trabajar
                if not Rₘ_todos:
                    probabilidad_mapeada = 0.5
                elif len(Rₘ_todos) < 2:
                    # Solo un agente, usar 0.5 como probabilidad neutral
                    probabilidad_mapeada = 0.5
                else:
                    # 3. Ordenar valores para cálculo de cuantiles
                    Rₘ_ordenados = sorted(Rₘ_todos)
                    n = len(Rₘ_ordenados)

                    # 4. Encontrar posición del valor actual en la distribución
                    posicion = 0
                    encontrado = False

                    for i, valor_ref in enumerate(Rₘ_ordenados):
                        if Rₘ <= valor_ref:
                            # Interpolación lineal para valores intermedios
                            if i > 0 and Rₘ > Rₘ_ordenados[i - 1]:
                                fraccion = (Rₘ - Rₘ_ordenados[i - 1]) / (valor_ref - Rₘ_ordenados[i - 1])
                                posicion = i - 1 + fraccion
                            else:
                                posicion = i
                            encontrado = True
                            break

                    # Si el valor es mayor que todos
                    if not encontrado:
                        posicion = n

                    # 5. Convertir posición a cuantil/probabilidad
                    cuantil = posicion / n

                    # 6. Asegurar rango [0, 1]
                    probabilidad_mapeada = max(0.0, min(1.0, cuantil))

            # 🆕 CORRECCIÓN CRÍTICA: ALMACENAR EN AMBOS ATRIBUTOS PARA COHERENCIA
            # probabilidad_muerte_actual es usado en muertes_ACUMULADO
            # probabilidad_muerte es usado en probabilidades_detalladas_ACUMULADO (compatibilidad)
            self.probabilidad_muerte_actual = probabilidad_mapeada
            self.probabilidad_muerte = probabilidad_mapeada
            self.riesgo_muerte = probabilidad_mapeada

            return probabilidad_mapeada
        else:
            # Si no se usa probabilidad de muerte, establecer valores en 0
            self.probabilidad_muerte_actual = 0.0
            self.probabilidad_muerte = 0.0
            return 0.0

    def _calcular_probabilidad_reproduccion_logistica_semilla(self):
        """
        20260811 (v3, decidido con el usuario) — REVERTIDO el cambio de
        signo de v2 (que duró una sola corrida de prueba). Vuelve al diseño
        original: crías_factor es RIESGO en las dos ecuaciones — a favor de
        la muerte, en contra de la reproducción. Confirmado explícitamente
        por el usuario tras ver el resultado de v2 (34 nacimientos en vez de
        22, pero extinción igual de rápida — más movimiento, no más
        sostenibilidad) y la advertencia metodológica que se dejó en v2.

        Fundamento teórico (petición del usuario: cita completa para la
        tesis en los dos lados):

        Muerte — costo de la reproducción (biología evolutiva, teoría de
        historias de vida): la energía invertida en reproducirse compite con
        la energía disponible para el mantenimiento del propio cuerpo, y eso
        acelera el deterioro fisiológico.
          Williams, G. C. (1966). "Natural selection, the costs of
          reproduction, and a refinement of Lack's principle." The American
          Naturalist, 100(916), 687–690.
          Stearns, S. C. (1992). The Evolution of Life Histories. Oxford
          University Press. (modelo estándar de reparto de recursos entre
          crecimiento, mantenimiento y reproducción — marco dominante en
          teoría de historias de vida).

        Reproducción — razón de progresión de paridad (demografía): la
        probabilidad de tener OTRO hijo, dado que ya se tienen N, decrece
        empíricamente con cada hijo adicional en poblaciones humanas — pasar
        de 0 a 1 hijo es sistemáticamente más común que de 3 a 4. Es el
        patrón opuesto al que tendría v2 (premiar fecundidad ya demostrada
        con más fecundidad futura).
          Preston, S. H., Heuveline, P., & Guillot, M. (2001). Demography:
          Measuring and Modeling Population Processes. Blackwell
          Publishers. (capítulo dedicado a razones de progresión de
          paridad — parity progression ratios — como herramienta estándar
          para medir exactamente este patrón).

        D_muerte = riesgo − protección (crías_factor dentro de riesgo, sin
        cambios). D_reproducción = protección − riesgo (mismo crías_factor,
        mismo riesgo, signo invertido respecto a muerte — la simetría
        algebraica P_reproducción = 1 − P_muerte, verificada y confirmada
        unos turnos atrás, vuelve a cumplirse exacto).

        El filtro de edad 12-55 se mantiene igual: binario e incondicional,
        no depende de FIX_AD_REPRO_RESTRINGIDA_EDAD.
        """
        if not ((12 * 365) <= self.age <= (55 * 365)):
            self.probabilidad_reproduccion_actual = 0.0
            self.probabilidad_reproduccion = 0.0
            return 0.0

        cohortes = getattr(self.model, 'cohortes_referencia', None)
        semilla = cohortes.get('semilla_satisfactores') if cohortes else None
        if not semilla:
            self.probabilidad_reproduccion_actual = 0.5
            self.probabilidad_reproduccion = 0.5
            return 0.5

        pequeño = 1.0 if self.model.laplace_satisfactores else 1e-6  # 20261205 (4) LAPLACE_SATISFACTORES
        PISO_LOG = 1e-3

        # 20260815-16 (decidido con el usuario — "referencia más cómoda",
        # ampliada de dos a tres referencias el 20260816; mismo mecanismo
        # que la fórmula de muerte, ver comentario completo ahí y en
        # changelog_maslow_v3.md secciones "20260815"/"20260816").
        actual = getattr(self.model, 'medianas_poblacion_actual', semilla)
        cohorte_anterior = self._referencia_cohorte_anterior(semilla)

        # 20260817: mismo mecanismo paramétrico que la fórmula de muerte —
        # ver el comentario completo ahí. Con COETANEIDAD_MODO="comoda"
        # (default) el comportamiento no cambia.
        _modo = self.model.coetaneidad_modo
        _tipo_banda = _COETANEIDAD_MODOS.get(_modo, ('comoda', None))[1]
        if _tipo_banda in ('dura', 'vecina'):  # 20261129: ver la fórmula de muerte
            ref_semilla = self._referencia_semilla_por_edad(semilla, cohortes)
            ref_actual = self._referencia_actual_por_edad()
            ref_cohorte = self._referencia_cohorte_anterior_por_edad(semilla)
        elif _tipo_banda == 'suave':
            # 20260817 (4/4) -- config F: banda mezclada con plana por
            # confiabilidad (muestra + ancho), ver _combinar_banda_con_plana.
            ref_semilla = self._referencia_semilla_por_edad_suavizada(semilla, cohortes)
            ref_actual = self._referencia_actual_por_edad_suavizada()
            ref_cohorte = self._referencia_cohorte_anterior_por_edad_suavizada(semilla)
        else:
            ref_semilla, ref_actual, ref_cohorte = semilla, actual, cohorte_anterior

        num_familiares = self._contar_familia_viva()
        # 20260815-16 (petición del usuario) — red de amigos: mismo
        # mecanismo que la fórmula de muerte (contactos con amigos, sin
        # lado de semilla en ningún modo).
        num_contactos_amigos = self._contar_contactos_con_amigos()

        term_energy = self._termino_coetaneidad(self.recursos, 'mediana_energy', pequeño, False, ref_semilla, ref_actual, ref_cohorte)
        term_security = self._termino_coetaneidad(self.satisfactores["Security"], 'mediana_security', pequeño, False, ref_semilla, ref_actual, ref_cohorte)
        term_social = self._termino_coetaneidad(self.satisfactores["Social"], 'mediana_social', pequeño, False, ref_semilla, ref_actual, ref_cohorte)
        term_esteem = self._termino_coetaneidad(self.satisfactores["Esteem"], 'mediana_esteem', pequeño, False, ref_semilla, ref_actual, ref_cohorte)
        term_familia = self._termino_coetaneidad(num_familiares, 'mediana_familiares', 1.0, False, ref_semilla, ref_actual, ref_cohorte)
        term_amistad = self._termino_coetaneidad(len(self.amigos), 'mediana_amigos', 1.0, False, ref_semilla, ref_actual, ref_cohorte)
        term_contactos_amigos = self._termino_coetaneidad(num_contactos_amigos, 'mediana_contactos_amigos', 1.0, False, ref_semilla, ref_actual, ref_cohorte, incluir_semilla=False)

        # 20260817: crías (riesgo) recibe el MISMO tratamiento que los 7 de
        # protección en todos los modos (petición del usuario, confirmada
        # explícitamente).
        if self.model.MaxCrias > 0:
            crias_factor = (len(self.children) + 1) / (self.model.MaxCrias + 1)
            term_riesgo = log(max(PISO_LOG, crias_factor))
        else:
            term_riesgo = self._termino_coetaneidad(len(self.children), 'mediana_hijos', 1.0, True, ref_semilla, ref_actual, ref_cohorte)

        # 20260811 v3: REVERTIDO a v1 — crías_factor vuelve a ser riesgo
        # (resta), no protección. Ver docstring completo arriba (fundamento
        # teórico: costo de la reproducción en muerte, razón de progresión
        # de paridad en reproducción — las dos citadas para la tesis).
        proteccion = (
            term_energy + term_security + term_social + term_esteem +
            term_familia + term_amistad + term_contactos_amigos
        )
        if self.model.proteccion_umbral_propio:  # 20261204 camino (i), ver _terminos_umbral_propio
            proteccion += self._terminos_umbral_propio()
        if self.model.abundancia_local:  # 20261205, ver _termino_abundancia_local
            proteccion += self._termino_abundancia_local()
        if self.model.razon_local_absoluta:  # 20261205 (4), ver _termino_razon_local_absoluta
            proteccion += self._termino_razon_local_absoluta()
        riesgo = term_riesgo

        # 20260812 — corrección de dilución por candado de edad (idea del
        # usuario, formalizada en log-momios en vez de multiplicar la
        # probabilidad final).
        #
        # Problema que corrige: la probabilidad de MUERTE se evalúa sobre
        # TODA la población viva; la de REPRODUCCIÓN solo sobre quienes
        # están en edad fértil (12-55 años, filtro de arriba). Eso hace que
        # el promedio poblacional de P(reproducción) esté artificialmente
        # diluido frente al de P(muerte) — no porque cada agente fértil
        # tenga peor suerte, sino porque hay agentes de fuera de rango que
        # cuentan como 0 en el promedio de reproducción y no tienen
        # contraparte equivalente en el de muerte. Confirmado con datos de
        # la corrida 20260811_1229_validacion_completa.
        #
        # Analogía demográfica (no es un parámetro inventado): la razón
        # (población total viva) / (población en edad fértil) es exactamente
        # la razón entre la Tasa Bruta de Natalidad (nacimientos ÷ población
        # total) y la Tasa General de Fecundidad (nacimientos ÷ población en
        # edad fértil) — dos medidas estándar de demografía cuya relación se
        # usa precisamente para reexpresar una tasa específica-por-edad como
        # si aplicara a toda la población.
        #   Preston, S. H., Heuveline, P., & Guillot, M. (2001). Demography:
        #   Measuring and Modeling Population Processes. Blackwell
        #   Publishers. (tasas crudas vs. tasas específicas por edad).
        #   Poston, D. L., & Bouvier, L. F. (2010). Population and Society:
        #   An Introduction to Demography. Cambridge University Press.
        #   (Tasa Bruta de Natalidad vs. Tasa General de Fecundidad como
        #   medidas estándar de fecundidad).
        #
        # Por qué se suma a D (log-momios) y NO se multiplica la
        # probabilidad final: multiplicar P por la razón puede empujarla por
        # encima de 1.0, y el recorte final a [0,1] aplasta de golpe a
        # exactamente 1.0 a cualquier agente que se pase, borrando la
        # diferencia entre agentes que ya venían con distinta protección
        # individual. Sumar log(razón) a D dentro de la misma función
        # logística usa el mismo mecanismo de suavizado que ya trae la
        # curva para protección y riesgo (ver los `log(...)` de arriba): la
        # probabilidad se acerca a 1.0 asintóticamente, nunca choca contra
        # un muro, y sigue reflejando la protección propia de cada agente.
        # No se le puso ningún tope adicional (número inventado tipo "2x" o
        # "3x") porque el usuario señaló correctamente que sería arbitrario;
        # el único límite que actúa es el [0,1] de la probabilidad misma,
        # que no es opcional, es la definición de probabilidad.
        agentes_vivos = self.model.get_agentes_vivos()
        n_total_vivos = len(agentes_vivos)
        n_fertil = sum(1 for a in agentes_vivos if (12 * 365) <= a.age <= (55 * 365))
        if n_fertil > 0 and n_total_vivos > 0:
            correccion_dilucion_edad = log(n_total_vivos / n_fertil)
        else:
            correccion_dilucion_edad = 0.0

        D = proteccion - riesgo + correccion_dilucion_edad
        self._D_ult_repro = D  # 20261205: para PUNTO_NEUTRO_EDAD
        if getattr(self.model, 'muerte_punto_cero', 'logistica') == 'calibrada':  # 20261202, ver DEFAULT_PARAMS
            # Simétrica con la muerte: logit P_repro = b*(protección - riesgo) + c_repro + dilución, semanal.
            # Con nivel base propio (REPRO_BASE_ANUAL > 0) la probabilidad ya está anclada por agente en edad fértil, así
            # que la corrección por dilución (pensada para promedios sobre toda la población) contaría dos veces: no se suma.
            _dil = 0.0 if self.model._repro_base_propia else correccion_dilucion_edad
            _x = self.model.muerte_pendiente_b * (proteccion - riesgo) + self.model.repro_c + _dil
            P_repro = 1.0 / (1.0 + exp(-_x)) if _x > -700 else 0.0
        elif getattr(self.model, 'monoancla_k', None) is not None:  # 20261207 MONOANCLA_K
            _x = D - self.model.monoancla_k
            P_repro = 1.0 / (1.0 + exp(-_x)) if _x > -700 else 0.0
        else:
            P_repro = min(1.0, max(0.0, 1.0 / (1.0 + exp(-D))))
        if self.model.punto_neutro_edad:  # 20261205: P = 0 en la mediana de D de los vecinos de edad fértiles
            P_repro = self.model._p_punto_neutro_edad(D, self, 'repro')

        self.probabilidad_reproduccion_actual = P_repro
        self.probabilidad_reproduccion = P_repro

        return P_repro

    def _formula_hibrida_reproduccion_20260810_desactivada(self):
        """
        CONSERVADA SOLO COMO REFERENCIA HISTÓRICA — no se llama desde ningún
        lado desde el 20260811. Espejo de reproducción de la fórmula híbrida
        de muerte (ver `_formula_hibrida_20260810_desactivada`) — mismo
        motivo de abandono: retrasó el colapso pero no lo evitó, 0
        nacimientos igual.

        P_reproducción = min(1, max(0, (rank/n) × (nivel_actual ÷ nivel_semilla)))
        """
        if not ((12 * 365) <= self.age <= (55 * 365)):
            return 0.0

        multiplicador = getattr(self.model, '_multiplicador_reproduccion_poblacion_vs_semilla', 1.0)

        if not hasattr(self, 'factores_Rᵣ') or not self.factores_Rᵣ:
            Rᵣ = self._calcular_Rᵣ_emergente()
        else:
            Rᵣ = getattr(self, 'Rᵣ_calculado', 0.0)

        agentes_vivos = self.model.get_agentes_vivos()
        if getattr(self.model, 'fix_ad_repro_restringida_edad', False):
            _elegibles = [a for a in agentes_vivos if (12 * 365) <= a.age <= (55 * 365)]
            if _elegibles:
                agentes_vivos = _elegibles

        if not agentes_vivos or len(agentes_vivos) < 2:
            cuantil = 0.5
        else:
            Rᵣ_todos = []
            for agente in agentes_vivos:
                try:
                    if not hasattr(agente, 'factores_Rᵣ') or not agente.factores_Rᵣ:
                        Rᵣ_agente = agente._calcular_Rᵣ_emergente()
                    else:
                        Rᵣ_agente = getattr(agente, 'Rᵣ_calculado', 0.0)
                    Rᵣ_todos.append(Rᵣ_agente)
                except Exception:
                    Rᵣ_todos.append(0.0)
            cuantil = _cuantil_interpolado(Rᵣ, sorted(Rᵣ_todos)) if len(Rᵣ_todos) >= 2 else 0.5

        return min(1.0, max(0.0, cuantil * multiplicador))

    def _calcular_probabilidad_reproduccion_netlogo(self):
        """
        VERSIÓN FINAL MODIFICADA: Calcula Rᵣ y lo MAPEA A PROBABILIDAD [0,1] usando cuantiles.

        20260805 FIX-AF: si el interruptor está encendido, delega por completo
        en _calcular_probabilidad_reproduccion_logistica_semilla() y el
        ranking de abajo NUNCA se ejecuta para este agente en este tick. El
        ranking no se borra — sigue siendo la rama activa cuando el
        interruptor está apagado (default).

        🆕 MODIFICACIÓN 2026-01-30: ALMACENAR PROBABILIDAD EN EL ATRIBUTO CORRECTO
        CAMBIO: Almacenar probabilidad_mapeada en probabilidad_reproduccion_actual para coherencia

        🚨 MODIFICACIÓN 2026-02-XX: GARANTIZAR CÁLCULO DE Rᵣ (REQUERIMIENTO 2 COMPLEMENTARIO)
        MOTIVO: Asegurar que Rᵣ se calcule incluso si no se llamó previamente en el step()
        CAMBIO: Llamar a _calcular_Rᵣ_emergente() si factores_Rᵣ está vacío
        RAZÓN: El reporte necesita Rᵣ para el mapeo por cuantiles

        🆕 MODIFICACIÓN 2026-02-XX: FUENTE ÚNICA Rᵣ
        MOTIVO: Eliminar sistema paralelo de probabilidades, usar solo Rᵣ
        CAMBIO: Reemplazar toda lógica previa por mapeo por cuantiles de Rᵣ
        """
        if getattr(self.model, 'fix_af_reproduccion_logistica', False):
            return self._calcular_probabilidad_reproduccion_logistica_semilla()

        if self.model.ProbabilidadReproduccion:
            # Flujo original: usa Rᵣ_calculado si factores_Rᵣ ya fue llenado
            # por _calcular_Rᵣ_emergente() en este tick (paso 2 de step()).
            if not hasattr(self, 'factores_Rᵣ') or not self.factores_Rᵣ:
                Rᵣ = self._calcular_Rᵣ_emergente()
            else:
                Rᵣ = getattr(self, 'Rᵣ_calculado', 0.0)

            agentes_vivos = self.model.get_agentes_vivos()
            # 20260801 FIX-AD: el mapeo por cuantiles de Rᵣ (quién gana el sorteo
            # de reproducción) también se restringe al rango 12-55 años cuando el
            # interruptor está encendido — así el ranking compite solo entre
            # quienes pueden reproducirse, no entre toda la población viva.
            # 20260802: rango superior 55 añadido (petición del usuario).
            if getattr(self.model, 'fix_ad_repro_restringida_edad', False):
                _agentes_reproductivos = [a for a in agentes_vivos if (12 * 365) <= a.age <= (55 * 365)]
                if _agentes_reproductivos:
                    agentes_vivos = _agentes_reproductivos
            if not agentes_vivos or len(agentes_vivos) < 2:
                probabilidad_mapeada = 0.5
            else:
                # Recolectar Rᵣ de todos los agentes (igual que código original)
                Rᵣ_todos = []
                for agente in agentes_vivos:
                    try:
                        if not hasattr(agente, 'factores_Rᵣ') or not agente.factores_Rᵣ:
                            Rᵣ_agente = agente._calcular_Rᵣ_emergente()
                        else:
                            Rᵣ_agente = getattr(agente, 'Rᵣ_calculado', 0.0)
                        Rᵣ_todos.append(Rᵣ_agente)
                    except:
                        Rᵣ_todos.append(0.0)

                # 2. Verificar que haya valores para trabajar
                if not Rᵣ_todos:
                    probabilidad_mapeada = 0.5
                elif len(Rᵣ_todos) < 2:
                    # Solo un agente, usar 0.5 como probabilidad neutral
                    probabilidad_mapeada = 0.5
                else:
                    # 3. Ordenar valores para cálculo de cuantiles
                    Rᵣ_ordenados = sorted(Rᵣ_todos)
                    n = len(Rᵣ_ordenados)

                    # 4. Encontrar posición del valor actual en la distribución
                    posicion = 0
                    encontrado = False

                    for i, valor_ref in enumerate(Rᵣ_ordenados):
                        if Rᵣ <= valor_ref:
                            # Interpolación lineal para valores intermedios
                            if i > 0 and Rᵣ > Rᵣ_ordenados[i - 1]:
                                fraccion = (Rᵣ - Rᵣ_ordenados[i - 1]) / (valor_ref - Rᵣ_ordenados[i - 1])
                                posicion = i - 1 + fraccion
                            else:
                                posicion = i
                            encontrado = True
                            break

                    # Si el valor es mayor que todos
                    if not encontrado:
                        posicion = n

                    # 5. Convertir posición a cuantil/probabilidad
                    cuantil = posicion / n

                    # 6. Asegurar rango [0, 1]
                    probabilidad_mapeada = max(0.0, min(1.0, cuantil))

            # 🆕 CORRECCIÓN CRÍTICA: ALMACENAR EN AMBOS ATRIBUTOS PARA COHERENCIA
            # probabilidad_reproduccion_actual es usado en reportes
            # probabilidad_reproduccion es usado en probabilidades_detalladas_ACUMULADO (compatibilidad)
            self.probabilidad_reproduccion_actual = probabilidad_mapeada
            self.probabilidad_reproduccion = probabilidad_mapeada

            return probabilidad_mapeada
        else:
            # Si no se usa probabilidad de reproducción, establecer valores en 0
            self.probabilidad_reproduccion_actual = 0.0
            self.probabilidad_reproduccion = 0.0
            return 0.0

    def _calcular_normalizacion_por_percentiles(self, valor_agente, valores_poblacion):
        """
        Normaliza un valor según su posición relativa en la distribución poblacional.
        Retorna un cuantil entre 0 y 1.

        0 = valor mínimo en la población
        0.5 = mediana (50% de la población tiene valores menores)
        1 = valor máximo en la población

        DOCUMENTACIÓN DE CAMBIO:
        - Nuevo método para normalización no paramétrica por percentiles
        - Reemplaza ratios promedios/máximos por cuantiles
        - Implementa interpolación lineal para valores intermedios
        - Mantenimiento: Añadido para soportar nueva opción de normalización
        """
        if not valores_poblacion or len(valores_poblacion) < 2:
            return 0.5  # Valor neutro si no hay suficientes datos

        # Crear copia ordenada de los valores
        valores_ordenados = sorted(valores_poblacion)
        n = len(valores_ordenados)

        # Encontrar posición del valor en la distribución
        # Manejar caso donde el valor es exactamente igual a algún valor existente
        posicion = 0
        for i, v in enumerate(valores_ordenados):
            if valor_agente <= v:
                # Interpolación lineal para valores intermedios
                if i > 0 and valor_agente > valores_ordenados[i - 1]:
                    # Interpolar entre los dos valores adyacentes
                    fraccion = (valor_agente - valores_ordenados[i - 1]) / (v - valores_ordenados[i - 1])
                    posicion = i - 1 + fraccion
                else:
                    posicion = i
                break

        # Si el valor es mayor que todos, posición = n
        if valor_agente > valores_ordenados[-1]:
            posicion = n

        # Calcular cuantil (posición relativa)
        cuantil = posicion / n

        # Asegurar rango [0, 1]
        return max(0.0, min(1.0, cuantil))

    #20260201 elimino _mapeo_cuantiles_probabilidad

    # MÉTODO MODIFICADO: IMPLEMENTACIÓN DE HAZARD ACUMULADO CON EVALUACIÓN PERIÓDICA
    # ======================================================================
    # CAMBIO CRÍTICO: Hazard acumulado con evaluación cada 7 ticks
    # ======================================================================
    def _check_mortality_hazard_acumulado(self):
        """
        Versión MODIFICADA con hazard acumulado, evaluación periódica cada 7 ticks,
        Y FILTROS DUROS DE PROTECCIÓN.

        🆕 MODIFICACIÓN 2026-02-13: LOS CAMBIOS EN _esta_protegido_de_muerte() SE PROPAGAN AUTOMÁTICAMENTE
        MOTIVO: Esta función llama a _esta_protegido_de_muerte() al inicio.
                Al cambiar la lógica en esa función de "Y" a "O", automáticamente
                más agentes quedarán protegidos de la evaluación de muerte.

        🆕 MODIFICACIÓN 2026-02-17: RULETA RUSA ANTES DE FILTROS DE PROTECCIÓN — BUG 6
        CAMBIO:
            - ANTES: ruleta rusa al final (después de filtros de protección y hazard acumulado)
            - AHORA: ruleta rusa al inicio, sin condiciones previas ni filtros
        MOTIVO: Los agentes con edad >= 100 años evitaban la ruleta rusa mediante red social
                (padre OR hermano OR amigo vivo) en _esta_protegido_de_muerte(), alcanzando
                edades de 300+ años (observado: 361.2 años en tick 122000, salida.txt).
                La ruleta representa mortalidad inevitable por edad extrema y debe ejecutarse
                independientemente de autorrealización o lazos sociales, replicando límite
                biológico humano máximo (~122 años según Jeanne Calment).
        EFECTO: Agentes >= 100 años tienen prob_ruleta (default 0.5) cada tick de morir sin
                posibilidad de evasión, estableciendo límite superior efectivo de longevidad.
        """
        # ======================================================================
        # 20260810 (decidido con el usuario, prueba de contraste): "muerte
        # puramente mecánica" — con MUERTE_SOLO_ENERGIA=True esta función
        # entera queda inerte. La ÚNICA vía de muerte que sigue activa es
        # `_check_death_resource_exhaustion()` (recursos <= 0), llamada aparte
        # en step(). Apaga ruleta rusa, hazard semanal (FIX-AE o ranking) y
        # Kaplan-Meier de un solo golpe — los tres viven en esta función.
        # ======================================================================
        _emu = getattr(self.model, 'edad_maxima_uniforme', None)  # 20261206, ver DEFAULT_PARAMS
        if _emu:
            if getattr(self, '_edad_maxima_dias', None) is None:
                self._edad_maxima_dias = random.uniform(float(_emu[0]), float(_emu[1])) * 365
            if self.age >= self._edad_maxima_dias:
                self._morir("edad maxima")
                return
        if getattr(self.model, 'muerte_solo_energia', False):
            return

        # ======================================================================
        # 🆕 PASO 0: RULETA RUSA (EVALUACIÓN PRIORITARIA, SIN FILTROS)
        # ======================================================================
        # CRÍTICO: Se ejecuta cada tick para agentes >= 100 años, sin excepciones.
        # No depende de filtros de protección, autorrealización ni red social.
        # Representa mortalidad inevitable por edad extrema (senescencia terminal).
        # ======================================================================
        if self.model.ruleta_rusa_activa and self.age >= (100 * 365) and random.random() < self.model.prob_ruleta:
            self._morir("ruleta rusa")
            return

        # ======================================================================
        # 🆕 PASO 1: APLICAR FILTROS DUROS DE PROTECCIÓN
        # ======================================================================
        # IMPORTANTE: Esta verificación ocurre ANTES de cualquier cálculo o evaluación
        # Si el agente está protegido, se salta COMPLETAMENTE todo el proceso de muerte
        # ======================================================================
        # 20260730 FIX-Y: protección de muerte apagada para el contraste antes/después
        # (HANDOFF §2.3). Se conservan intactas _esta_protegido_de_muerte() y _contar_familia_viva().
        # 20260730 (2/2): se agrega el interruptor FIX_Y_PROTECCION_ACTIVA (default False =
        # decisión de Tanda 1, protección apagada) SOLO para el diseño 2x2 que investiga la
        # extinción del piloto — no cambia el comportamiento por defecto de la Tanda 1.
        if getattr(self.model, 'fix_y_proteccion_activa', False) and self._esta_protegido_de_muerte():
            return

        # ======================================================================
        # PASO 2: EVALUACIÓN NORMAL DE MUERTE (solo para agentes NO protegidos)
        # ======================================================================
        # A partir de aquí, el código es IDÉNTICO al original
        # Solo se ejecuta para agentes que NO están protegidos por filtros duros
        # ======================================================================
        current_tick = self.model.schedule.steps

        # 🆕 MODIFICACIÓN: ACUMULAR HAZARD DE MUERTE SOLO CADA 7 TICKS
        if self.model.MuerteProb and self.model.ProbabilidadReproduccion:
            # Calcular probabilidad de muerte (se actualiza cada 7 ticks en NetLogo)
            # 🚨 CORRECCIÓN: Usar current_tick % 7 == 0 en lugar de (current_tick + 1) % 7 == 0
            if current_tick % 7 == 0:  # 🆕 CORRECCIÓN CRÍTICA
                # ==================================================================
                # 🆕 CAMBIO: _calcular_probabilidad_muerte_netlogo ahora retorna
                # probabilidad mapeada por cuantiles en rango [0,1]
                # ==================================================================
                probabilidad_mapeada = self._calcular_probabilidad_muerte_netlogo()

                # 🆕 CORRECCIÓN CRÍTICA: DIVIDIR POR 52 PARA PROBABILIDAD SEMANAL
                # probabilidad_mapeada ya está en [0,1] gracias al mapeo por cuantiles
                probabilidad_semanal = self.model._a_semanal(probabilidad_mapeada)  # 20261204: DIVISION_SEMANAL_52

                # 🆕 ACUMULAR HAZARD SOLO CADA 7 TICKS (no cada tick)
                self.riesgo_acumulado_muerte += probabilidad_semanal

                # 20260731 FIX-AC modo "semanal": guardar la probabilidad FRESCA de
                # esta evaluación (no el acumulado) para el sorteo de riesgo constante.
                self._prob_semanal_muerte_actual = probabilidad_semanal

                # 20261201: exposición con/sin término en el piso (solo cuenta).
                if getattr(self.model, 'fix_ae_mortalidad_logistica', False):
                    _acumular_exposicion_piso(self.model, self, probabilidad_mapeada)

        # 🆕 MODIFICACIÓN: EVALUAR MUERTE SOLO CADA 7 TICKS
        # 🚨 CORRECCIÓN: Usar current_tick % 7 == 0 en lugar de (current_tick + 1) % 7 == 0
        if current_tick % 7 == 0:  # 🆕 CORRECCIÓN CRÍTICA
            # SISTEMA 1: Probabilidad dinámica (MuerteProb = True)
            if self.model.MuerteProb:
                # 20260731 FIX-AC (disparo probabilístico, ver DEFAULT_PARAMS).
                # 20260811 (decidido con el usuario): se agrega un 4º modo,
                # "directa" — AHORA EL DEFAULT. Los otros tres (determinista/
                # acumulado/semanal) se CONSERVAN tal cual, sin borrar nada,
                # solo dejan de ser la rama que corre por default — siguen
                # accesibles seleccionando HAZARD_DISPARO_MODO explícitamente.
                _modo = getattr(self.model, 'hazard_disparo_modo', 'directa')
                if _modo == 'directa':
                    # 20260811 CORRECCIÓN (aclarada con el usuario): sigue
                    # dividiendo entre 52 antes del sorteo — solo se quita la
                    # ACUMULACIÓN semana a semana, no la conversión a tasa
                    # semanal. Con esta corrección, "directa" es funcionalmente
                    # idéntica al modo "semanal" (31 jul, FIX-AC) — se conserva
                    # como entrada de menú separada porque ahora es el default,
                    # pero no es lógica nueva, es la misma que 'semanal'.
                    if random.random() < probabilidad_semanal:
                        self._morir("probabilidad de muerte (evaluación directa)")
                        return
                elif _modo == 'acumulado':
                    if random.random() < min(self.riesgo_acumulado_muerte, 1.0):
                        self._morir("probabilidad de muerte (hazard acumulado semanal)")
                        self.riesgo_acumulado_muerte = 0.0
                        return
                elif _modo == 'semanal':
                    _p = getattr(self, '_prob_semanal_muerte_actual', 0.0)
                    if random.random() < _p:
                        self._morir("probabilidad de muerte (hazard acumulado semanal)")
                        self.riesgo_acumulado_muerte = 0.0
                        return
                # Si el riesgo acumulado supera 1.0, el agente muere
                elif self.riesgo_acumulado_muerte >= 1.0:
                    self._morir("probabilidad de muerte (hazard acumulado semanal)")
                    # Resetear hazard acumulado después de morir
                    self.riesgo_acumulado_muerte = 0.0
                    return
            else:
                # SISTEMAS 2 y 3: Solo si MuerteProb = False
                # SISTEMA 3: Kaplan-Meier (MuerteNormal = False)
                idx = int(self.age - (self.model.EsperanzaVida * 365))
                if 0 <= idx < len(self.model.km_survival_list):
                    probabilidad_supervivencia = self.model.km_survival_list[idx]
                    probabilidad_actual = 1.0 - probabilidad_supervivencia
                    if random.random() > probabilidad_supervivencia:
                        self._morir("probabilidad de muerte (Kaplan-Meier)")
                        return

    # ======================================================================
    # MÉTODO MODIFICADO: HAZARD ACUMULADO DE REPRODUCCIÓN
    # ======================================================================
    # CAMBIO CRÍTICO: Hazard acumulado con evaluación cada 7 ticks
    # ======================================================================
    def _check_reproduction_hazard_acumulado(self):
        """
        VERSIÓN MODIFICADA CON OPCIÓN A:
        - Calcula Rᵣ para TODOS los agentes vivos, no solo adultos reproductivos
        - Asigna Rᵣ = 0.0 para agentes fuera de edad reproductiva
        - Mapea por cuantiles usando la población total (n = todos los agentes vivos)

        🆕 MODIFICACIÓN 2026-02-05: AJUSTAR CONDICIÓN PARA SINCRONIZACIÓN
        CAMBIO: Verificar (current_tick + 1) % 7 == 0 para calcular probabilidades
        RAZÓN: Mantener sincronización con cálculo de factores

        🆕 MODIFICACIÓN 2026-02-XX: CORRECCIÓN DE SINCRONIZACIÓN CRÍTICA
        CAMBIO: Revertir cambio anterior - usar current_tick % 7 == 0 en lugar de (current_tick + 1) % 7 == 0
        RAZÓN: Para mantener sincronización con el cálculo de factores en el MISMO tick.
               La evaluación de hazard reproductivo debe usar las mismas probabilidades que se registran.
        """
        current_tick = self.model.schedule.steps

        # 20261210 GESTACION_REAL: quien está gestando no entra al sorteo; al cumplirse la gestación, pare.
        if getattr(self.model, 'gestacion_real', False) and getattr(self, '_gestacion', None) is not None:
            if current_tick >= self._gestacion['parto']:
                self._parir_gestacion()
            return

        # 20260801 FIX-AD (sorteo de reproducción restringido a edad reproductiva):
        # con el interruptor encendido, quien está fuera del rango 12-55 años no
        # entra al proceso en absoluto — ni acumula presión, ni participa del
        # sorteo semanal, ni cuenta como "1/n" en el mapeo por cuantiles de nadie
        # más (ver el filtro de población de referencia en _calcular_Rᵣ_emergente
        # y _calcular_probabilidad_reproduccion_netlogo). Asimetría deliberada
        # frente a muerte (ver DEFAULT_PARAMS): reproducción usa una tasa
        # ESPECÍFICA por edad (población de referencia = solo elegibles);
        # muerte sigue usando la tasa BRUTA (toda la población viva), porque
        # morir es un riesgo que aplica a cualquier edad y reproducirse no.
        # 20260802: rango superior 55 años añadido (petición del usuario) — antes
        # solo tenía piso (≥12), sin techo.
        if getattr(self.model, 'fix_ad_repro_restringida_edad', False) and not (
                (12 * 365) <= self.age <= (55 * 365)):
            return

        # 🆕 MODIFICACIÓN: CALCULAR PROBABILIDAD CADA 7 TICKS
        # 🚨 CORRECCIÓN: Usar current_tick % 7 == 0 en lugar de (current_tick + 1) % 7 == 0
        if current_tick % 7 == 0:  # 🆕 CORRECCIÓN CRÍTICA
            # Calcular probabilidad de reproducción usando mapeo por cuantiles
            probabilidad_mapeada = self._calcular_probabilidad_reproduccion_netlogo()

            # 🆕 DIVIDIR POR 52 PARA PROBABILIDAD SEMANAL
            probabilidad_semanal = self.model._a_semanal(probabilidad_mapeada)  # 20261204: DIVISION_SEMANAL_52

            # 🆕 ACUMULAR HAZARD
            self.presion_acumulada_reproduccion += probabilidad_semanal

            # 20260731 FIX-AC modo "semanal": ver bloque gemelo de muerte.
            self._prob_semanal_repro_actual = probabilidad_semanal

        # 🆕 MODIFICACIÓN: EVALUAR REPRODUCCIÓN SOLO CUANDO LA PRESIÓN ALCANZA EL UMBRAL
        # (sin verificación de tick, solo verificar umbral)
        # 20260731 FIX-AC (disparo probabilístico, ver bloque gemelo de muerte más
        # arriba y DEFAULT_PARAMS para los 3 modos). En "acumulado"/"semanal" SÍ se
        # gatea a cada 7 ticks (current_tick % 7 == 0) para no sortear 7 veces por
        # semana con la misma probabilidad — eso inflaría el disparo frente al
        # mecanismo de muerte, que en todos los modos solo se evalúa semanalmente.
        # 20260811 (decidido con el usuario): 4º modo "directa" — AHORA EL
        # DEFAULT, espejo exacto del de muerte. Los otros tres se conservan
        # intactos, solo dejan de ser el default.
        _modo_repro = getattr(self.model, 'hazard_disparo_modo', 'directa')
        # 20261202 (noche): gestación. Quien parió hace menos de GESTACION_DIAS no entra al sorteo (no gasta números al
        # azar: con GESTACION_DIAS = 0 todo queda igual que antes).
        _g = (0 if getattr(self.model, 'gestacion_real', False) else getattr(self.model, 'gestacion_dias', 0)) + getattr(self.model, 'infecundidad_posparto_dias', 0)  # 20261203; 20261210: con GESTACION_REAL la gestación va antes del parto
        if _g > 0 and self.last_reproduction_tick > 0 and current_tick - self.last_reproduction_tick < _g:
            return
        if getattr(self.model, 'reproduccion_sin_sorteo', False):  # 20261208: sin sorteo, deciden la dote y la pareja
            dispara_repro = self.model.ProbabilidadReproduccion and current_tick % 7 == 0
        elif _modo_repro == 'directa':
            # 20260811: dividido entre 52, sin acumular — ver nota gemela en
            # muerte. Funcionalmente igual a 'semanal', conservado aparte
            # porque es el default ahora.
            dispara_repro = (self.model.ProbabilidadReproduccion and current_tick % 7 == 0
                              and random.random() < probabilidad_semanal)
        elif _modo_repro == 'acumulado':
            dispara_repro = (self.model.ProbabilidadReproduccion and current_tick % 7 == 0
                              and random.random() < min(self.presion_acumulada_reproduccion, 1.0))
        elif _modo_repro == 'semanal':
            dispara_repro = (self.model.ProbabilidadReproduccion and current_tick % 7 == 0
                              and random.random() < getattr(self, '_prob_semanal_repro_actual', 0.0))
        else:
            dispara_repro = (self.model.ProbabilidadReproduccion
                              and self.presion_acumulada_reproduccion >= 1.0)

        if dispara_repro:
            # 20260801 FIX-AC (embudo de reproducción, petición del usuario):
            # ETAPA 1 — ganó el sorteo/cruce de umbral de ESTE tick, sin importar edad.
            self.model._diag_gano_sorteo_repro_tick = getattr(
                self.model, '_diag_gano_sorteo_repro_tick', 0) + 1
            self.model._diag_edades_ganadores_sorteo_repro = getattr(
                self.model, '_diag_edades_ganadores_sorteo_repro', [])
            self.model._diag_edades_ganadores_sorteo_repro.append(self.age / 365.0)

            # Verificar condiciones básicas de reproducción
            # 20260802 (petición del usuario): rango 12-55 años, para TODOS los
            # modos de disparo e independientemente de FIX-AD/ReproduccionSexual.
            # AGE_MAX_REPRO_DAYS=55*365 ya existía en el archivo, pero solo
            # dentro de `if self.model.ReproduccionSexual:` (default False, nunca
            # se ejecutaba) filtrando parejas — nunca gateaba al propio agente
            # que se reproduce. Esta es la compuerta real; antes no tenía techo.
            if (12 * 365) <= self.age <= (55 * 365):  # Edad reproductiva
                # ETAPA 2 — ganó el sorteo Y pasó el filtro de edad 12-55.
                # 20260730: contador de diagnóstico demográfico — se registra AQUÍ,
                # en el momento exacto en que se cumple la condición, porque
                # _ejecutar_reproduccion() resetea presion_acumulada_reproduccion a 0
                # unas líneas abajo. Un conteo posterior (post-hoc, escaneando
                # agentes_vivos ya terminado el tick) siempre da 0, aunque sí haya
                # habido agentes elegibles — es exactamente el bug que se detectó
                # al revisar el primer diagnostico_demografico.
                self.model._diag_elegibles_repro_tick = getattr(
                    self.model, '_diag_elegibles_repro_tick', 0) + 1
                # Intentar reproducción
                _nacio = self._ejecutar_reproduccion()
                # ETAPA 3 — produjo un nacimiento efectivo. _ejecutar_reproduccion()
                # no tiene actualmente ninguna vía de fallo (crea al agente sin
                # condiciones), así que esto debería igualar siempre a la etapa 2 —
                # se instrumenta para VERIFICARLO, no para asumirlo.
                if _nacio:
                    self.model._diag_nacimiento_efectivo_repro_tick = getattr(
                        self.model, '_diag_nacimiento_efectivo_repro_tick', 0) + 1
                else:
                    self.model._diag_fallo_repro_causa_tick = getattr(
                        self.model, '_diag_fallo_repro_causa_tick', {})
                    _causa = getattr(self, '_ultima_causa_fallo_reproduccion', 'desconocida')
                    self.model._diag_fallo_repro_causa_tick[_causa] = (
                        self.model._diag_fallo_repro_causa_tick.get(_causa, 0) + 1)
                # Si tuvo éxito, resetear presión
                self.presion_acumulada_reproduccion = 0.0

    def _concebir(self, partner, disponible, dote_e, disp_s, dote_s):
        """20261210 GESTACION_REAL (propuesta del usuario): el sorteo es la concepción. La madre aún no paga nada. Con
        COSTO_PARTO_EN_UMBRAL sus umbrales suben en el costo diario que pagaría hoy (lo que tiene sobre su umbral menos la
        dote, entre gestación + lactancia, igual que la subida de siempre), para que busque y guarde más. El hijo nace a
        los GESTACION_DIAS (ver _parir_gestacion); la subida se retira al terminar el cobro de la lactancia."""
        t = self.model.schedule.steps
        self._gestacion = {'concepcion': t, 'parto': t + int(self.model.gestacion_dias), 'pareja': partner}
        if getattr(self.model, 'gestacion_dote_apartada', False):  # 20261211: dote apartada y costo fijados hoy
            self._gestacion['dote'] = (dote_e, dote_s)
            self._gestacion['costo'] = (max(0.0, disponible - dote_e), max(0.0, disp_s - dote_s))
            self.recursos -= dote_e
            _seg_antes = self.satisfactores["Security"]
            self.satisfactores["Security"] -= dote_s
            self._anotar_salida_seg('parto', _seg_antes)
        if getattr(self.model, 'costo_parto_real', False) and getattr(self.model, 'costo_parto_en_umbral', False):
            _dias = max(1, int(self.model.gestacion_dias + self.model.infecundidad_posparto_dias))
            _ce0, _cs0 = max(0.0, disponible - dote_e), max(0.0, disp_s - dote_s)
            _xe, _xs = (getattr(self, '_extra_umbral_parto', None) or (0.0, 0.0))
            self.umbral_energia_personal += _ce0 / _dias - _xe
            self.umbral_seguridad_personal += _cs0 / _dias - _xs
            self._extra_umbral_parto = (_ce0 / _dias, _cs0 / _dias)
        self._gest_log('concepcion', 0.0, 0.0)
        self._ultima_causa_fallo_reproduccion = "concepcion"
        return True

    def _parir_gestacion(self):
        """20261210 GESTACION_REAL: nace el hijo de la gestación en curso (dote y costo se calculan hoy)."""
        self._pariendo = True
        try:
            self._ejecutar_reproduccion()
        finally:
            self._pariendo = False
            self._gestacion = None

    def _gest_log(self, evento, costo_e, costo_s, hijo=''):
        """20261210 GESTACION_REAL: un renglón por concepción, parto, fin del cobro o muerte de la madre."""
        m = self.model
        g = getattr(self, '_gestacion', None)
        res = getattr(self, '_reserva_parto', None) if evento == 'parto' else None
        pag = getattr(self, '_costo_pagado', None) if evento in ('fin_cobro', 'muerte_lactancia') else None
        _buf_fila(m, f"gestaciones_S{m.sim_id_actual:04d}_{m.sim_start_time}.csv",
                  "Simulacion_ID,Tick,Madre,Evento,Concepcion_Tick,Reserva_E,Reserva_S,Costo_E,Costo_S,Pagado_E,Pagado_S,Hijo",
                  f"{m.sim_id_actual},{m.schedule.steps},{self.unique_id},{evento},{g['concepcion'] if g else ''},"
                  f"{f'{res[0]:.6g}' if res else ''},{f'{res[1]:.6g}' if res else ''},{costo_e:.6g},{costo_s:.6g},"
                  f"{f'{pag[0]:.6g}' if pag else ''},{f'{pag[1]:.6g}' if pag else ''},{hijo}")

    def _ejecutar_reproduccion(self):
        """
        Ejecuta la reproducción cuando el hazard acumulado alcanza el umbral.

        🆕 MODIFICACIÓN 2026-02-12: DESCUENTO/SUMA PROGRESIVO POR NÚMERO DE CRÍAS
        - Réplica EXACTA de NetLogo:
          * Energy: - (nuevas_crias * energiaminima)
          * Security: - (nuevas_crias * energiaminima)
          * Social: + (nuevas_crias * energiaminima)
          * Esteem: + (nuevas_crias * energiaminima)
        """
        partner = None
        _parto_gest = getattr(self, '_pariendo', False)  # 20261210 GESTACION_REAL: parto de una gestación ya iniciada
        _apart = _parto_gest and getattr(self.model, 'gestacion_dote_apartada', False) and 'dote' in self._gestacion  # 20261211
        if _parto_gest:
            partner = self._gestacion.get('pareja')
            if partner is not None and not partner.is_alive:
                partner = None
        elif self.model.ReproduccionSexual:
            # 20261128 (petición del usuario: que la reproducción con pareja funcione según las reglas): la pareja está
            # en la MISMA celda, en edad reproductiva (12-55), sin pasar MaxCrias, no es progenitor, hijo ni hermano, y
            # puede pagar su propia dote. Se elige la que la memoria marca como más prometedora (empates al azar).
            # Antes se elegía al azar entre todos los vivos, en cualquier lugar, y el hijo solo registraba un padre.
            partner = self._elegir_pareja()
            if partner is None:
                self._ultima_causa_fallo_reproduccion = "sin_pareja"
                return False

        # Calcular nuevas crías ANTES de crear
        nuevas_crias = len(self.children) + 1

        # 20261124: REGLA_PARTO = "dote" (ver DEFAULT_PARAMS)
        dote_e = dote_s = None
        if self.model.regla_parto == "dote":
            # 20261210 GESTACION_REAL: al parir, lo disponible se mide sobre el umbral ORIGINAL (sin la subida de la gestación)
            _sub_e, _sub_s = ((getattr(self, '_extra_umbral_parto', None) or (0.0, 0.0)) if _parto_gest else (0.0, 0.0))
            disponible = self.recursos if self.model.KillSwitch else max(0.0, self.recursos - (self.umbral_energia_personal - _sub_e))
            dote_e = disponible / (nuevas_crias + 1)
            dote_s = max(0.0, self.satisfactores["Security"]) / (nuevas_crias + 1)
            if getattr(self.model, 'costo_parto_real', False):  # 20261208: la Seguridad como la Energía, sujeta a KillSwitch
                _disp_s = max(0.0, self.satisfactores["Security"] if self.model.KillSwitch
                              else self.satisfactores["Security"] - (self.umbral_seguridad_personal - _sub_s))
                dote_s = _disp_s / (nuevas_crias + 1)
            if _apart:  # 20261211: la dote ya salió de la madre al concebir; el costo es el fijado entonces
                dote_e, dote_s = self._gestacion['dote']
                disponible = self._gestacion['costo'][0] + dote_e
                _disp_s = self._gestacion['costo'][1] + dote_s
            if _parto_gest:
                self._reserva_parto = (self.recursos - (self.umbral_energia_personal - _sub_e),
                                       self.satisfactores["Security"] - (self.umbral_seguridad_personal - _sub_s))
            if dote_e < self.model.energiaminima and not _parto_gest:  # 20261210: un parto ya gestado no se cancela
                self._ultima_causa_fallo_reproduccion = "dote_insuficiente"
                self._ahorro_parto = True   # 20261127: ahorro para el parto
                return False
            self._ahorro_parto = False
        if getattr(self.model, 'gestacion_real', False) and not _parto_gest:
            return self._concebir(partner, disponible if dote_e is not None else 0.0, dote_e or 0.0,
                                  (_disp_s if getattr(self.model, 'costo_parto_real', False) and dote_s is not None else 0.0),
                                  dote_s or 0.0)
        dote_e_p = dote_s_p = None
        if partner is not None and self.model.regla_parto == "dote":
            dote_e_p, dote_s_p = partner._dote_propia()   # 20261128: la pareja da su propia dote

        # Crear nuevo agente. El valor de `base_resources` es un placeholder: `TurtleAgent.__init__`
        # lo sobreescribe con la dote unificada (4 × factor_privilegio × e_min) multiplicada por
        # `model.stock_inicial_nacidos` (20261101, OFAT de dotación a recién nacidos) — igual que
        # hace con los fundadores vía `stock_inicial_fundadores`. Ver comentario en `__init__`.
        new_agent = self.model.create_new_agent(
            parent_id=self.unique_id,
            pos=self.pos,
            base_resources=self.model.energiaminima
        )
        # 20260801 FIX-AC (embudo de reproducción): create_new_agent() no tiene hoy
        # ninguna vía de fallo conocida (sin tope de N_AGENTS, sin chequeo de grid
        # lleno), pero se verifica en vez de asumir — si alguna vez devuelve None,
        # aquí se registra la causa y se aborta sin dejar estado a medias.
        if new_agent is None:
            self._ultima_causa_fallo_reproduccion = "create_new_agent_devolvio_None"
            return False

        if dote_e is not None:
            antes_e, antes_s = self.recursos, self.satisfactores["Security"]
            new_agent.recursos = dote_e + (dote_e_p or 0.0)
            new_agent.satisfactores["Security"] = dote_s + (dote_s_p or 0.0)

        # 20261127 (decisión del usuario): HERENCIA DE UMBRALES. El hijo copia los umbrales actuales del progenitor (ya
        # crecidos por la escalada de necesidades), sin variación. El ahorro para el parto del hijo, cuando le toque,
        # usará estos umbrales, porque su meta es su propio umbral de Energía + la dote.
        _hu = getattr(self.model, 'herencia_umbrales', False)
        _us = ('umbral_energia_personal', 'umbral_seguridad_personal', 'umbral_social_personal', 'umbral_estima_personal')
        if _hu == 'gradual':
            # 20261204: el hijo conserva sus umbrales básicos; se congela lo heredado y se mezcla día a día hasta los 12
            new_agent._umbrales_heredados = tuple(getattr(self, _u) if partner is None else 0.5 * (getattr(self, _u) + getattr(partner, _u)) for _u in _us)
            new_agent._umbrales_propios = tuple(getattr(new_agent, _u) for _u in _us)
        elif _hu:
            for _u in _us:
                # 20261128: con pareja, el promedio de los umbrales de los dos progenitores
                setattr(new_agent, _u, getattr(self, _u) if partner is None else 0.5 * (getattr(self, _u) + getattr(partner, _u)))
        # 20261127 (revisión de congruencia, aceptada por el usuario): el estado arriba/abajo de cada umbral se recalcula
        # SIEMPRE después de la dote y de la herencia. Antes solo con herencia; sin ella (E33) quedaba el calculado con la
        # dotación provisional de __init__ y podía dar un cruce falso el primer día (p. ej. en E15).
        new_agent._estado_umbrales = (new_agent.recursos >= new_agent.umbral_energia_personal,
                                      new_agent.satisfactores["Security"] >= new_agent.umbral_seguridad_personal,
                                      new_agent.satisfactores["Social"] >= new_agent.umbral_social_personal)
        new_agent._estado_estima = new_agent.satisfactores["Esteem"] >= new_agent.umbral_estima_personal

        # 20261202 (validación demográfica: intervalo entre nacimientos y fecundidad por edad): un renglón por
        # nacimiento con la edad del progenitor y cuántos hijos tenía antes. Solo registro, no cambia nada.
        _buf_fila(self.model, f"nacimientos_S{self.model.sim_id_actual:04d}_{self.model.sim_start_time}.csv",
                  "Simulacion_ID,Tick,Padre,Edad_Padre_Dias,Hijos_Previos,Ultimo_Parto_Tick,Pareja,Hijo",
                  f"{self.model.sim_id_actual},{self.model.schedule.steps},{self.unique_id},{int(self.age)},"
                  f"{len(self.children)},{getattr(self, 'last_reproduction_tick', '')},"
                  f"{partner.unique_id if partner else ''},{new_agent.unique_id}")

        # Actualizar relaciones
        self.children.append(new_agent)
        registrar_relacion_acumulativo(self.model, self.unique_id, new_agent.unique_id, "padre",
                                       self.model.sim_id_actual)

        if partner:
            partner.children.append(new_agent)
            registrar_relacion_acumulativo(self.model, partner.unique_id, new_agent.unique_id, "padre",
                                           self.model.sim_id_actual)
            # 20261128: segundo progenitor: generación, hermanos por su lado y el pago de su parte
            new_agent.padres.append(partner)
            new_agent.generacion = max(getattr(self, 'generacion', 0), getattr(partner, 'generacion', 0)) + 1
            for _h in partner.children:
                if _h is not new_agent and _h.is_alive and _h.unique_id not in new_agent.hermanos:
                    new_agent.hermanos.append(_h.unique_id)
                    _h.hermanos.append(new_agent.unique_id)
            partner._pagar_parto(new_agent, dote_e_p, dote_s_p)
        # 20261128 (decisión del usuario): el primer amigo es el progenitor (o los dos); la dote es el primer recuerdo
        for _p in new_agent.padres:
            new_agent._hacer_primer_amigo(_p)
            if getattr(self.model, 'amistad_cierre_por_muerte', False):  # 20261214 (punto 6): inicio registrado
                registrar_relacion_acumulativo(self.model, _p.unique_id, new_agent.unique_id, "amigo_primero",
                                               self.model.sim_id_actual)

        self.model.num_crias_actual += 1
        self.model.nacimientos_recientes.append(self.model.schedule.steps)

        if not hasattr(self.model, 'nacimientos_este_tick'):
            self.model.nacimientos_este_tick = 0
        self.model.nacimientos_este_tick += 1

        # 20260730: contador de diagnóstico demográfico por tick (ver
        # registrar_diagnostico_demografico_acumulativo; se resetea cada tick
        # en MaslowModel.step(), a diferencia de nacimientos_este_tick).
        self.model._diag_nacimientos_tick = getattr(self.model, '_diag_nacimientos_tick', 0) + 1

        self.last_reproduction_tick = self.model.schedule.steps

        # ----------------------------------------------------------------------
        # 🆕 MODIFICACIÓN 2026-02-12: RÉPLICA EXACTA DE NETLOGO
        # ----------------------------------------------------------------------
        costo_energia = nuevas_crias * self.model.energiaminima

        # 1. Energy: DESCUENTO progresivo
        if dote_e is None:
            self.recursos = max(0.0, self.recursos - costo_energia)
        else:
            if not _apart:  # 20261211: con dote apartada ya se descontó al concebir
                self.recursos -= dote_e
            if getattr(self.model, 'costo_parto_real', False):  # 20261207 COSTO_PARTO_REAL
                _dias = max(1, int(self.model.gestacion_dias + self.model.infecundidad_posparto_dias))
                if _parto_gest:  # 20261210: con GESTACION_REAL se cobra solo en la lactancia
                    _dias = max(1, int(self.model.infecundidad_posparto_dias))
                _ce = max(0.0, disponible - dote_e)
                _cs = max(0.0, _disp_s - dote_s)
                self._costo_parto_diario = (_ce / _dias, _cs / _dias)
                self._costo_parto_dias = _dias
                if _parto_gest:
                    self._costo_parto_total = (_ce, _cs, _dias)
                    self._costo_pagado = [0.0, 0.0]
                    self._gest_log('parto', _ce, _cs, hijo=new_agent.unique_id)
                if getattr(self.model, 'costo_parto_en_umbral', False) and not _parto_gest:  # 20261209: la necesidad sube mientras paga
                    _xe, _xs = (getattr(self, '_extra_umbral_parto', None) or (0.0, 0.0))
                    self.umbral_energia_personal += _ce / _dias - _xe
                    self.umbral_seguridad_personal += _cs / _dias - _xs
                    self._extra_umbral_parto = (_ce / _dias, _cs / _dias)

        # 2. Security: DESCUENTO progresivo
        if dote_s is None:
            _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
            self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - costo_energia)
            self._anotar_salida_seg('parto', _seg_antes)
        else:
            _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
            if not _apart:  # 20261211
                self.satisfactores["Security"] -= dote_s
            self._anotar_salida_seg('parto', _seg_antes)
            _buf_fila(self.model, f"partos_dote_S{self.model.sim_id_actual:04d}_{self.model.sim_start_time}.csv",
                      "Simulacion_ID,Tick,Padre,Orden,E_antes,Dote_E,E_despues,S_antes,Dote_S,S_despues,Hijo,Umbral_E",
                      f"{self.model.sim_id_actual},{self.model.schedule.steps},{self.unique_id},{nuevas_crias},{antes_e:.6g},{dote_e:.6g},"
                      f"{self.recursos:.6g},{antes_s:.6g},{dote_s:.6g},{self.satisfactores['Security']:.6g},{new_agent.unique_id},"
                      f"{self.umbral_energia_personal:.6g}")

        # 3. Social: SUMA progresiva
        self.satisfactores["Social"] = self.satisfactores["Social"] + costo_energia

        # 4. Esteem: SUMA progresiva
        self.satisfactores["Esteem"] = self.satisfactores["Esteem"] + costo_energia

        self.model.registro_intercambios.append({
            "Inicio": self.model.sim_start_time, "Tick": self.model.schedule.steps,
            "Fuente": self.unique_id, "Destino": "reproduccion",
            "Cantidad": -(costo_energia if dote_e is None else dote_e),
        })

        # 20260801 FIX-AC (embudo de reproducción): confirma nacimiento efectivo.
        return True

    # ======================================================================
    # 🆕 MODIFICACIÓN: Asegurar cálculo de factores en cada ciclo relevante
    # ======================================================================
    # ======================================================================
    # 🚨 CORRECCIÓN CRÍTICA: SINCRONIZACIÓN CÁLCULO-REPORTE
    # ======================================================================
    # CAMBIO EN EL step() DEL AGENTE:
    # 1. Eliminar condición (self.model.schedule.steps + 0) % 7 == 0
    # 2. Usar self.model.schedule.steps % 7 == 0 consistentemente
    # 3. FORZAR cálculo en ticks de reporte (0, 7, 14...)
    # ======================================================================

    def step(self):
        """
            Paso del agente - CORRECCIÓN DEFINITIVA para garantizar cálculo de factores.

            🆕 MODIFICACIÓN 2026-02-16: ASEGURAR EVALUACIÓN DE AMISTADES EN CADA TICK
            CAMBIO: Se añade llamada a _formar_amistades_netlogo() al final del step
                    para procesar contactos acumulados durante el día.
            MOTIVO: Las amistades deben formarse tan pronto como se alcance el umbral
                    de contactos, no solo durante interacciones específicas.

            🆕 MODIFICACIÓN 2026-02-17: CORRECCIÓN ORDEN DE EJECUCIÓN — BUG 1
            CAMBIO:
                - ANTES: _check_death_resource_exhaustion() en posición 2 (antes del motor de búsqueda)
                - AHORA: _motor_busqueda_netlogo() en posición 4 (antes de _check_death_resource_exhaustion)
                - _check_death_resource_exhaustion() pasa a posición 5 (después del motor de búsqueda)
            MOTIVO: En el tick en que recursos == 0, el agente moría sin haber tenido la
                    oportunidad de ejecutar el motor de búsqueda de ese tick. La secuencia
                    correcta es: metabolismo → detectar necesidad → buscar y extraer recursos
                    → verificar si sigue vivo tras la búsqueda.
        """
        if not self.is_alive:
            return

        # OPT-9: atributos ya inicializados en __init__, sin hasattr necesario.

        # ======================================================================
        # 1. METABOLISMO / ENVEJECIMIENTO (SIEMPRE)
        # ======================================================================
        self._run_contadores()

        if getattr(self, '_costo_parto_dias', 0) > 0:  # 20261207 COSTO_PARTO_REAL: cobro diario de gestación y lactancia
            _ce, _cs = self._costo_parto_diario
            _tot = getattr(self, '_costo_parto_total', None)
            if _tot is not None:  # 20261210 GESTACION_REAL: pago exponencial decreciente, máximo el día del parto
                _n = _tot[2]
                _i = _n - self._costo_parto_dias
                _r = self.model.gestacion_real_cola ** (1.0 / (_n - 1)) if _n > 1 else 1.0
                _w = (_r ** _i) * (1.0 - _r) / (1.0 - _r ** _n) if _n > 1 and _r < 1.0 else 1.0 / _n
                _ce, _cs = _tot[0] * _w, _tot[1] * _w
            _xe, _xs = (getattr(self, '_extra_umbral_parto', None) or (0.0, 0.0))  # 20261209: se cobra sobre el umbral original
            if not self.model.KillSwitch:  # 20261209: sin KillSwitch se cobra solo de lo que tenga sobre su umbral
                _ce = min(_ce, max(0.0, self.recursos - (self.umbral_energia_personal - _xe)))
                _cs = min(_cs, max(0.0, self.satisfactores["Security"] - (self.umbral_seguridad_personal - _xs)))
            self.recursos -= _ce
            _seg_antes = self.satisfactores["Security"]
            self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - _cs)
            self._anotar_salida_seg('parto', _seg_antes)
            if _tot is not None:
                self._costo_pagado[0] += _ce
                self._costo_pagado[1] += _seg_antes - self.satisfactores["Security"]
            self._costo_parto_dias -= 1
            if _tot is not None and self._costo_parto_dias <= 0:
                self._gest_log('fin_cobro', _tot[0], _tot[1])
                self._costo_parto_total = None
            if self._costo_parto_dias <= 0 and getattr(self, '_extra_umbral_parto', None):  # 20261209: fin de la subida
                self.umbral_energia_personal -= self._extra_umbral_parto[0]
                self.umbral_seguridad_personal -= self._extra_umbral_parto[1]
                self._extra_umbral_parto = None

        # ======================================================================
        # 20260709 REVERSION OPT-1/OPT-6/OPT-8: restaurar frecuencias originales
        # ======================================================================
        current_tick = self.model.schedule.steps

        # Densidad: cada tick (original — revertido OPT-6)
        self._aplicar_efectos_densidad()

        # Rₘ/Rᵣ: cada 7 ticks, por agente (original — revertido OPT-1)
        if current_tick > 0 and current_tick % 7 == 0:
            self._calcular_Rₘ_emergente()
            self._calcular_Rᵣ_emergente()

        # ======================================================================
        # 🆕 MODIFICACIÓN 2026-02-17: CONDUCTA ANTES DE VERIFICAR MUERTE — BUG 1
        # MOTIVO: El agente debe poder buscar y extraer recursos antes de que se
        #         evalúe si murió por agotamiento. Ver docstring de este método.
        # ======================================================================
        # 3. CONDUCTA (movido aquí desde posición 6)
        # ======================================================================
        accion_ejecutada = self._motor_busqueda_netlogo()
        if not accion_ejecutada:
            self._move_randomly()

        # 20260716 FIX-K4: la bandera actuo_este_tick queda prendida si hubo
        # extracción o intercambio; el modelo la lee y la apaga tras registrar.

        # ======================================================================
        # 20260716 FIX-K3: se retira la llamada a _registrar_contactos_copresencia().
        # El registro pasa a nivel de modelo, tras el step() de todos los agentes
        # (ver MaslowModel._registrar_contactos_actividad). MOTIVO: dentro del
        # step por agente el orden importa —si A actúa antes que B, la bandera de
        # B aún es False y el encuentro se perdería—. A nivel de modelo, con
        # todos los agentes ya movidos, el registro es independiente del orden.
        # ======================================================================

        # ======================================================================
        # 4. MUERTE POR AGOTAMIENTO DE RECURSOS (movido aquí desde posición 2)
        # ======================================================================
        self._check_death_resource_exhaustion()
        if not self.is_alive:
            return

        # ======================================================================
        # 5. EVALUAR HAZARD DE MUERTE (usa probabilidad_muerte_actual)
        # ======================================================================
        self._check_mortality_hazard_acumulado()
        if not self.is_alive:
            return

        # ======================================================================
        # 6. EVALUAR HAZARD DE REPRODUCCIÓN (usa probabilidad_reproduccion_actual)
        # ======================================================================
        self._check_reproduction_hazard_acumulado()

        # ======================================================================
        # 7. ACTUALIZACIÓN DE NECESIDADES Y UMBRALES
        # ======================================================================
        self._actualizar_necesidades_y_umbrales()
        self._estima_por_cruce_umbral()  # 20261007: la estima sube al cruzar un umbral

        # ======================================================================
        # 8. ACTUALIZACIÓN DE AUTORREALIZACIÓN
        # ======================================================================
        self._actualizar_autorealizacion_binaria()

        # Amistades: cada tick (original — revertido OPT-8)
        self._formar_amistades_netlogo()

    # ======================================================================
    # 🚨 CORRECCIÓN EN EL MODELO: ORDEN DE EJECUCIÓN
    # ======================================================================
    # Asegurar que reporte se ejecute DESPUÉS de que todos los agentes hayan calculado
    # ======================================================================

    def _move_randomly(self):
        """Versión optimizada con cache de vecinos"""
        if not self.is_alive:
            return

        # 🆕 APLICAR FACTOR DE REDUCCIÓN DE VELOCIDAD POR DENSIDAD
        factor_velocidad_base = self._report_velocidad_ajustada()
        factor_velocidad_final = factor_velocidad_base * self.factor_velocidad_densidad

        if random.random() > factor_velocidad_final:
            return

        # Cache de vecinos
        if (self._cached_neighbors is None or
                self._cached_neighbors_pos != self.pos):
            self._cached_neighbors = self.model.grid.get_neighborhood(
                self.pos, moore=True, include_center=False
            )
            self._cached_neighbors_pos = self.pos

        # Usar cache para buscar celdas vacías
        vacias = [p for p in self._cached_neighbors if self.model.grid.is_cell_empty(p)]

        if vacias:
            new_position = random.choice(vacias)
            self.model.grid.move_agent(self, new_position)

            # NUEVO: Actualizar visitas del parche (réplica de NetLogo)
            self.model._actualizar_visitas_parche(new_position)  # CORRECCIÓN: Usar new_position

            # 🆕 COSTO POR MOVIMIENTO - EXACTA NETLOGO
            # NetLogo aplica disminucion en cada movimiento (no solo en metabolismo)
            # 20260730: costo extendido a todo el vector, proporciones del metabolismo (HANDOFF §2.5).
            costo_movimiento = self._paso()  # 20261011: crece con el metabolismo del agente
            self.recursos = max(0.0, self.recursos - costo_movimiento)
            self.model._flujo['energia_mov'] += costo_movimiento  # 20261010: contador de flujo
            self.model._diag['pasos'] += 1                        # 20261014: diagnóstico (solo lectura)
            # 20260730 (2/2): interruptor COSTO_MOVIMIENTO_VECTORIAL (default True = decisión
            # de Tanda 1) SOLO para el diseño 2x2 que investiga la extinción del piloto.
            if getattr(self.model, 'costo_movimiento_vectorial', False):
                _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
                self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - (0.08 * self.model.escala_consumo_piramide * costo_movimiento))
                self._anotar_salida_seg('movimiento', _seg_antes)
                self.satisfactores["Social"] = max(0.0, self.satisfactores["Social"] - (0.06 * self.model.escala_consumo_piramide * costo_movimiento))
                self.satisfactores["Esteem"] = max(0.0, self.satisfactores["Esteem"] - (0.04 * self.model.escala_consumo_piramide * costo_movimiento))
        else:
            new_position = random.choice(self._cached_neighbors)
            self.model.grid.move_agent(self, new_position)

            # NUEVO: Actualizar visitas del parche (réplica de NetLogo)
            self.model._actualizar_visitas_parche(new_position)  # CORRECCIÓN: Usar new_position

            # 🆕 COSTO POR MOVIMIENTO - EXACTA NETLOGO
            # 20260730: costo extendido a todo el vector, proporciones del metabolismo (HANDOFF §2.5).
            costo_movimiento = self._paso()  # 20261011: crece con el metabolismo del agente
            self.recursos = max(0.0, self.recursos - costo_movimiento)
            self.model._flujo['energia_mov'] += costo_movimiento  # 20261010: contador de flujo
            self.model._diag['pasos'] += 1                        # 20261014: diagnóstico (solo lectura)
            # 20260730 (2/2): interruptor COSTO_MOVIMIENTO_VECTORIAL (default True = decisión
            # de Tanda 1) SOLO para el diseño 2x2 que investiga la extinción del piloto.
            if getattr(self.model, 'costo_movimiento_vectorial', False):
                _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
                self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - (0.08 * self.model.escala_consumo_piramide * costo_movimiento))
                self._anotar_salida_seg('movimiento', _seg_antes)
                self.satisfactores["Social"] = max(0.0, self.satisfactores["Social"] - (0.06 * self.model.escala_consumo_piramide * costo_movimiento))
                self.satisfactores["Esteem"] = max(0.0, self.satisfactores["Esteem"] - (0.04 * self.model.escala_consumo_piramide * costo_movimiento))

    #20260129se elimina _get_target_pos_combined

    def _move_towards_target(self, target_pos):
        """Versión optimizada CON COSTO POR MOVIMIENTO

        🆕 MODIFICACIÓN 2026-02-17: CORRECCIÓN MOVIMIENTO EN MULTIGRID — BUG 3
        CAMBIO:
            - ANTES: `if new_position != self.pos and self.model.grid.is_cell_empty(new_position)`
            - AHORA: `if new_position != self.pos` (sin verificación is_cell_empty)
        MOTIVO: La grilla es MultiGrid, que permite múltiples agentes por celda.
                La condición is_cell_empty() bloqueaba el movimiento en áreas densas,
                haciendo que agentes con necesidad de Energy no pudieran avanzar hacia
                parches con recursos cuando las celdas intermedias estaban ocupadas.
                En MultiGrid la ocupación de una celda no impide el ingreso de otros agentes.
        """
        if target_pos is None or target_pos == self.pos:
            return False

        # 🆕 APLICAR FACTOR DE REDUCCIÓN DE VELOCidad POR DENSIDAD
        factor_velocidad_base = self._report_velocidad_ajustada()
        factor_velocidad_final = factor_velocidad_base * self.factor_velocidad_densidad

        if random.random() > factor_velocidad_final:
            return False

        current_x, current_y = self.pos
        target_x, target_y = target_pos

        # 20260730: movimiento diagonal (HANDOFF §2.5) — avanza en ambos ejes a la vez, un paso/tick.
        move_x = (1 if target_x > current_x else -1) if target_x != current_x else 0
        move_y = (1 if target_y > current_y else -1) if target_y != current_y else 0
        new_position = (
            (current_x + move_x) % self.model.grid.width,
            (current_y + move_y) % self.model.grid.height,
        )

        # ======================================================================
        # 🆕 MODIFICACIÓN 2026-02-17: ELIMINAR is_cell_empty() — BUG 3
        # En MultiGrid múltiples agentes pueden ocupar la misma celda.
        # La verificación is_cell_empty() era incorrecta y bloqueaba el movimiento.
        # ======================================================================
        if new_position != self.pos:
            self.model.grid.move_agent(self, new_position)

            # NUEVO: Actualizar visitas del parche (réplica de NetLogo)
            self.model._actualizar_visitas_parche(new_position)  # CORRECCIÓN: Usar new_position

            # 🆕 COSTO POR MOVIMIENTO - EXACTA NETLOGO
            # NetLogo aplica disminucion en cada movimiento hacia un objetivo
            # 20260730: costo extendido a todo el vector, proporciones del metabolismo (HANDOFF §2.5).
            costo_movimiento = self._paso()  # 20261011: crece con el metabolismo del agente
            self.recursos = max(0.0, self.recursos - costo_movimiento)
            self.model._flujo['energia_mov'] += costo_movimiento  # 20261010: contador de flujo
            self.model._diag['pasos'] += 1                        # 20261014: diagnóstico (solo lectura)
            # 20260730 (2/2): interruptor COSTO_MOVIMIENTO_VECTORIAL (default True = decisión
            # de Tanda 1) SOLO para el diseño 2x2 que investiga la extinción del piloto.
            if getattr(self.model, 'costo_movimiento_vectorial', False):
                _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
                self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - (0.08 * self.model.escala_consumo_piramide * costo_movimiento))
                self._anotar_salida_seg('movimiento', _seg_antes)
                self.satisfactores["Social"] = max(0.0, self.satisfactores["Social"] - (0.06 * self.model.escala_consumo_piramide * costo_movimiento))
                self.satisfactores["Esteem"] = max(0.0, self.satisfactores["Esteem"] - (0.04 * self.model.escala_consumo_piramide * costo_movimiento))

            return True

        return False

    #def _find_best_renewable_patch(self):
        """Versión optimizada usando cache del modelo"""
        #if not self.model._parches_renovables_activos:
            #return None

        #min_dist = float('inf')
        #mejor_parche = None
        #current_pos = self.pos

        # Buscar solo en parches activos
        #for pos in self.model._parches_renovables_activos:
            #dist = euclidean_distance(current_pos, pos)
            #if dist < min_dist:
                #min_dist = dist
                #mejor_parche = pos

        #return mejor_parche

        # ======================================================================
        # 🆕 MODIFICACIÓN: _report_velocidad_ajustada() - USAR REFERENCIA FIJA
        # ======================================================================
        # CAMBIO: Reemplazar llamada a get_esperanza_vida_efectiva() por referencia fija
        # MOTIVO: Evitar que velocidad dependa de distribución dinámica que causa
        #         retroalimentación destructiva
        # ======================================================================

    def _report_velocidad_ajustada(self):
        """
        Réplica de to-report velocidad-ajustada de NetLogo:
        Ajusta la velocidad de movimiento después de los 65 años.

        VERSIÓN MODIFICADA: Usa referencia fija (percentil 75) en lugar de
        esperanza de vida dinámica que causaba retroalimentación destructiva.

        Retorna un factor entre VELOCIDAD_PISO (0 en la línea base: sin piso) y 1.0 (normal); en modo "vejez", entre 0.1 y 1.0.
        """
        # 20261125 (petición del usuario): la baja empieza al terminar la infancia y crece con NeedsGrowthFactor, con la misma
        # ley compuesta diaria que hace crecer los umbrales de las necesidades.
        if self.model.velocidad_modo == "infancia":  # 20261210: VELOCIDAD_TASA en lugar de NeedsGrowthFactor
            return max(self.model.velocidad_piso, (1.0 + self.model.velocidad_tasa) ** -max(0, self.age - self.model.velocidad_edad_inicio_dias))
        if self.model.velocidad_modo == "marcha":  # 20261210: Bohannon y Andrews (2011), relativa al máximo
            return max(self.model.velocidad_piso, velocidad_marcha_relativa(self.age / 365.0))
        # Parámetros en días
        edad_dias = self.age
        UMBRAL_65_AÑOS_DIAS = 65 * 365

        # 🆕 OBTENER REFERENCIA FIJA DEL MODELO
        if hasattr(self.model, 'cohortes_referencia'):
            # Usar percentil 75 fijo del vector inicial
            esperanza_vida_dias = self.model.cohortes_referencia['percentiles']['p75']
        else:
            # Fallback al método antiguo (por compatibilidad)
            esperanza_vida_dias = self.model.get_esperanza_vida_efectiva()

        if esperanza_vida_dias == 0:
            esperanza_vida_dias = 1

        NeedsGrowthFactor = self.model.NeedsGrowthFactor

        # Condición de Edad Avanzada (65+ años) - MANTENIDO SIN CAMBIOS
        if edad_dias >= UMBRAL_65_AÑOS_DIAS:
            # Calcular la porción del tiempo de vida transcurrido desde los 65 años
            dias_excedidos = edad_dias - UMBRAL_65_AÑOS_DIAS
            tiempo_transcurrido_relativo = dias_excedidos / esperanza_vida_dias

            # Calcular el factor de decremento
            decremento_factor = NeedsGrowthFactor * tiempo_transcurrido_relativo

            # Calcular la velocidad ajustada: 1 - decremento
            velocidad_ajustada = 1.0 - decremento_factor

            # Aplicar el límite mínimo
            return max(0.1, velocidad_ajustada)

        # Agentes jóvenes/adultos (< 65 años)
        return 1.0

    def _run_contadores(self):
        """
        Replicación exacta de to contadores de NetLogo:
        Incrementa la edad y aplica el consumo metabólico a los satisfactores.
        """
        disminucion = self.model.params.get("disminucion", 0.05)
        if getattr(self.model, 'metabolismo_crece', False):
            disminucion = self.metabolismo  # 20261010: metabolismo individual (crece al cruzar umbrales)

        # 🚨 CORRECCIÓN: Se elimina la variable 'ajuste_velocidad' y se usa el costo base.
        disminucion_ajustada = disminucion
        if getattr(self.model, 'factor_edad_consumo', False):  # 20261130: consumo de los cuatro según la edad
            disminucion_ajustada = disminucion * factor_edad_consumo(self.age)

        self.age += 1

        self.model._flujo['energia_metab'] += min(self.recursos, disminucion_ajustada)  # 20261010: contador de flujo
        self.recursos = max(0.0, self.recursos - disminucion_ajustada)

        # 🆕 CORRECCIÓN: COMENTADO - NO registrar el metabolismo en cambios_energia
        # registrar_cambio_energia_acumulativo(self.model, self.unique_id, "metabolismo", -disminucion_ajustada,
        #                                      self.model.sim_id_actual)

        _esc = getattr(self.model, 'escala_consumo_piramide', 1.0)
        _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
        self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - (0.08 * _esc * disminucion_ajustada))
        self._anotar_salida_seg('consumo', _seg_antes)
        if _seg_antes < 0.05:  # 20261201: días que empezó con la Seguridad prácticamente en cero
            self._dias_seg_cero = getattr(self, '_dias_seg_cero', 0) + 1
        self.satisfactores["Social"] = max(0.0, self.satisfactores["Social"] - (0.06 * _esc * disminucion_ajustada))
        self.satisfactores["Esteem"] = max(0.0, self.satisfactores["Esteem"] - (0.04 * _esc * disminucion_ajustada))

    #20260129 se elimina search_and_consume#

    def interact(self, vecino, tipo_interaccion=None, necesidad_origen=None):
        """
        Versión CORREGIDA con incremento de security_recibida Y SEPARACIÓN SOCIAL/ESTIMA.

        🆕 MODIFICACIÓN 2026-02-16: SEPARAR EFECTOS DE SOCIAL Y ESTIMA
        CAMBIO:
            - Se añade parámetro tipo_interaccion: "social", "estima", o None (comportamiento antiguo)
            - Si tipo_interaccion == "social": SOLO se actualiza Social (NO Estima)
            - Si tipo_interaccion == "estima": se actualizan Social Y Estima (con aleatoriedad)
            - Si tipo_interaccion == None: comportamiento original (compatibilidad)
        MOTIVO: Las interacciones por necesidad "Social" no deben afectar Estima,
                solo las interacciones por necesidad "Estima" deben hacerlo.

        🐛 CORRECCIÓN DE TRANSMUTACIÓN 2026-08-07 (decidida con el usuario):
        necesidad_origen indica qué necesidad del AGENTE QUE BUSCA (self) originó
        esta llamada — "Energy", "Security", o None (compatibilidad). Antes,
        cuando self buscaba Security y vecino era la fuente (tenía Security de
        sobra), vecino solo recibía Energy de vuelta (`vecino.recursos +=`) —
        nunca se le acreditaba Security por donarla; la "transmutación" no
        transmutaba nada. Ahora, si necesidad_origen == "Security", la Energy
        que vecino recibe se convierte en Security propia 1:1, sin descuento
        (no hay parámetro nuevo que calibrar) — en vez de sumarse a su
        `recursos`. Para "Energy" o None, sin cambios: vecino sigue recibiendo
        Energy como siempre.
        """
        if not self.is_alive or not vecino.is_alive:
            return

        # 1. Lógica de FILTRO
        # ======================================================================
        # 20260719 FIX-S1: condición de agotamiento real de no renovables.
        # ----------------------------------------------------------------------
        # ANTES: self.model.RecursosNoRenovables <= 0 comparaba contra el
        #   PARÁMETRO (constante, p.ej. 1000), que nunca se modifica durante la
        #   corrida, así que la condición era SIEMPRE False y la relajación del
        #   filtro de muerte por agotamiento nunca se activaba.
        # AHORA: se compara contra el stock REAL restante en los parches
        #   (suma de recursos_no_renovables). El modelo cachea la suma en
        #   _no_renovables_restantes (actualizada en model.step); si no está
        #   disponible se calcula al vuelo.
        # ======================================================================
        _nr = getattr(self.model, '_no_renovables_restantes', None)
        if _nr is None:
            _nr = sum(self.model.recursos_no_renovables.values())
        recursos_agotados = _nr <= 0
        es_adulto = self.age >= (12 * 365)
        es_huerfano_joven = self.age < (12 * 365) and not any(_p.is_alive for _p in self.padres)  # 20261128
        # 🆕 OPCIÓN B: Relajar restricción para menores con hambre extrema
        hambre_extrema = self.recursos < (0.2 * self.model.energiaminima)

        # 20261005: un menor de 12 años que llega buscando SEGURIDAD recibe un regalo
        # (no compra). Va antes del filtro: así el menor con padre vivo, que antes
        # salía de aquí sin recibir nada, también recibe (y sigue buscando).
        _es_menor_busca_security = (necesidad_origen == "Security" and self.age < (12 * 365))
        _regalo_menor = 0.0  # 20261128: lo recibido de regalo al llegar (cuenta como intercambio real)
        if _es_menor_busca_security:
            _regalo_menor += self._recibir_regalo_security(vecino) or 0.0
        # 20261006: igual con la ENERGÍA (regalo del familiar al llegar el menor)
        _es_menor_busca_energy = (necesidad_origen == "Energy" and self.age < (12 * 365))
        if _es_menor_busca_energy:
            _regalo_menor += self._recibir_regalo_energy(vecino) or 0.0

        # 20261006 (hallazgo del usuario, comprobado con trayectos_ACUMULADO): un menor con
        # padre vivo que iba a un familiar por SOCIAL o ESTIMA salía de aquí sin ganar nada
        # (5,292 viajes de estima, 3 con ganancia, en una corrida original) porque este
        # filtro lo dejaba fuera de toda la interacción. Social y Estima NO son un
        # intercambio de recursos: el menor ahora las recibe siempre.
        _tipo_social = tipo_interaccion in ("social", "estima")
        if not (es_adulto or es_huerfano_joven or recursos_agotados or hambre_extrema or _tipo_social
                or _regalo_menor > 0):  # 20261128: el regalo recibido al llegar es un intercambio real
            return

        # 2. CÁLCULO DEL FACTOR DE VÍNCULO (factor)
        # 20260817 (petición del usuario -- aplicando la decisión ya tomada
        # el 20260730, HANDOFF §2.8: "prevalecen los valores de
        # _evaluar_destino"). Esa función usa 3 niveles -- ninguno=1.0x,
        # amigos=1.5x, padre/hijo=2.0x. Se traen esas MISMAS RAZONES aquí
        # (no los números crudos: en _evaluar_destino son multiplicadores
        # sobre un beneficio, aquí "factor" es una fracción de
        # energiaminima -- las unidades no son intercambiables, la razón
        # sí), anclado al piso que interact() ya tenía (0.1 = "ninguno"):
        # amigos 0.1×1.5=0.15, padre/hijo 0.1×2.0=0.2.
        #
        # 20260817 (2/2, petición del usuario): hermanos NO se colapsa al
        # piso (como se hizo en el primer intento) -- recibe un valor
        # intermedio entre amigos y padre/hijo: 0.175 (punto medio de 0.15
        # y 0.2). Mismo valor agregado, por simetría, al nivel de
        # hermanos=1.75x que ahora también existe en _evaluar_destino (ver
        # ahí) -- las dos funciones se mantienen unificadas en 4 niveles,
        # no 3.
        factor = 0.1
        if _es_padre_hijo(self, vecino):  # 20261128: uno o dos progenitores
            factor = 0.2
        elif _son_hermanos(self, vecino):
            factor = max(factor, 0.175)
        elif vecino in self.amigos:
            factor = max(factor, 0.15)
        if not self.model.vinculo_activo:
            factor = 0.1
        elif self.model.vinculo_modo == "emergente":
            factor = self._factor_vinculo(vecino)

        # 3. INTERCAMBIO REAL DE SATISFACTORES
        # ======================================================================
        # 20261128 (decisión del usuario; ver la nota MEMORIA, RECIPROCIDAD Y ENCUENTRO SOCIAL junto a _mem_decaer):
        # Social y Estima ya no se ganan en todo encuentro. Solo hay encuentro social si hubo un intercambio real de un
        # satisfactor (o si el viaje se hizo para buscar Social o Estima). Además:
        #  - CORRECCIÓN DE DIRECCIÓN (comprobado en el piloto 19: de 22,722 viajes de adultos a otra persona por
        #    Energía, solo 54 obtuvieron Energía sin extracción de paso): quien BUSCA Energía la RECIBE de la otra
        #    persona (su excedente, hasta lo que le falta). Antes la daba él, contra lo que evalúa _evaluar_destino.
        #  - KillSwitch (E2): quien busca toma toda la Energía que le falta, aunque deje a la otra persona en cero.
        #  - Quien regala gana Social y Estima (_bonificar_donador_por_menor, ya sin límite de edad del receptor).
        #  - Cada cosa recibida se anota en la memoria del receptor (bueno; el despojo del KillSwitch, malo).
        # ======================================================================
        max_mov = factor * self.model.energiaminima
        hubo_intercambio = _regalo_menor > 0
        energia_a_pasar = 0.0
        security_comprada = 0.0
        if _es_menor_busca_security or _es_menor_busca_energy:
            pass  # el menor recibió un regalo (arriba); no compra ni recibe más aquí
        elif necesidad_origen == "Security":
            _precio_vendedor, security_comprada, energia_a_pasar, _costo_producir, _rechazo_techo = self._condiciones_compra(vecino)
            if _rechazo_techo:
                self.model._mercado_acum['rechazos_techo'] += 1
            if energia_a_pasar > 0:
                hubo_intercambio = True
                self.recursos = max(0.0, self.recursos - energia_a_pasar)
                self.satisfactores["Security"] = self.satisfactores["Security"] + security_comprada
                self.security_recibida += security_comprada
                self._adquirir_tecnologia_de(vecino, "comercio")  # 20261010: el comprador adquiere la tecnología del vendedor
                _energia_transmutada = min(energia_a_pasar, _costo_producir)  # 20261010: costo marginal de producir q
                vecino.recursos += energia_a_pasar - _energia_transmutada
                vecino.energy_recibida += energia_a_pasar
                _m = self.model._mercado_acum
                _m['ventas'] += 1
                _m['q'] += security_comprada
                _m['E'] += energia_a_pasar
                _m['seg_creada'] += security_comprada
                _m['utilidad'] += energia_a_pasar - _energia_transmutada  # 20261010: ganancia del vendedor
                _m['utilidad_eco'] = _m.get('utilidad_eco', 0.0) + (energia_a_pasar - _energia_transmutada
                                                                    - vecino._costo_oportunidad(True))  # 20261011
                self._pagar_gasto_recepcion()
                vecino._pagar_gasto_recepcion()
                if _energia_transmutada > 0:
                    registrar_cambio_energia_acumulativo(self.model, vecino.unique_id, "transmutacion_a_seguridad",
                                                         -_energia_transmutada, self.model.sim_id_actual)
                registrar_cambio_energia_acumulativo(self.model, self.unique_id, vecino.unique_id, -energia_a_pasar,
                                                     self.model.sim_id_actual)
                registrar_cambio_energia_acumulativo(self.model, vecino.unique_id, self.unique_id, energia_a_pasar,
                                                     self.model.sim_id_actual)
                self._mem_registrar(vecino, True)   # recibió Seguridad
                vecino._mem_registrar(self, True)   # recibió el pago
        elif necesidad_origen == "Energy":
            # quien busca (self) recibe de vecino
            deficit_self = max(0.0, self.umbral_energia_personal - self.recursos)
            _meta = self._meta_energia_parto()
            if _meta is not None:
                deficit_self = max(deficit_self, _meta - self.recursos)
            energia_a_pasar = min(max_mov, vecino._excedente_energia_regalable(), deficit_self)
            _energia_normal = energia_a_pasar
            if self.model.KillSwitch:
                energia_a_pasar = min(deficit_self, max(0.0, vecino.recursos))
            if energia_a_pasar > 0:
                hubo_intercambio = True
                vecino.recursos = max(0.0, vecino.recursos - energia_a_pasar)
                if self.model.KillSwitch and energia_a_pasar > _energia_normal and vecino.recursos <= 0:
                    vecino._drenado_por_killswitch = True
                self.recursos += energia_a_pasar
                self.energy_recibida += energia_a_pasar
                self._pagar_gasto_recepcion()  # 20261005: el receptor paga el gasto fijo
                self._adquirir_tecnologia_de(vecino, "regalo")  # 20261010
                registrar_cambio_energia_acumulativo(self.model, vecino.unique_id, self.unique_id, -energia_a_pasar,
                                                     self.model.sim_id_actual)
                registrar_cambio_energia_acumulativo(self.model, self.unique_id, vecino.unique_id, energia_a_pasar,
                                                     self.model.sim_id_actual)
                self._mem_registrar(vecino, True)
                if energia_a_pasar > _energia_normal + 1e-12:
                    vecino._mem_registrar(self, False)   # despojo del KillSwitch: lo recuerda como malo
                else:
                    self._bonificar_donador_por_menor(vecino, self, energia_a_pasar, factor, "E_interact")
        elif tipo_interaccion in ("social", "estima"):
            # 20261128: quien busca Social o Estima regala lo que le sobra y la otra persona necesita (y gana el bono)
            self._regalar_a(vecino, factor)
            hubo_intercambio = True

        # ======================================================================
        # 20260813 (petición del usuario): Security como REGALO, sin pago, cuando el receptor (vecino) es un menor de
        # 12 años. 20261128: cuenta como intercambio real y se anota en la memoria del menor.
        # ======================================================================
        if vecino.age < (12 * 365) and self.model.regalos_menores_activos:
            _deficit_security = max(0.0, vecino.umbral_seguridad_personal - vecino.satisfactores["Security"])
            _superavit_security = max(0.0, self.satisfactores["Security"] - self.umbral_seguridad_personal)
            _security_regalada = min(max_mov, _superavit_security, _deficit_security)
            if _security_regalada > 0:
                _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
                self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - _security_regalada)
                self._anotar_salida_seg('regalo', _seg_antes)
                vecino.satisfactores["Security"] = vecino.satisfactores["Security"] + _security_regalada
                # 20261201: contador aparte (no security_recibida, que decide el Rol de los reportes) para cuadrar entradas
                vecino.security_regalo_menor = getattr(vecino, 'security_regalo_menor', 0.0) + _security_regalada
                vecino._pagar_gasto_recepcion()  # 20261005: el receptor paga el gasto fijo
                vecino._adquirir_tecnologia_de(self, "regalo")  # 20261010
                self._bonificar_donador_por_menor(self, vecino, _security_regalada, factor, "S_interact")
                vecino._mem_registrar(self, True)
                hubo_intercambio = True
                self.model._dbg_regalo_security_menor = getattr(self.model, '_dbg_regalo_security_menor', 0) + 1

        # 4. ENCUENTRO SOCIAL (solo si hubo intercambio real)
        if hubo_intercambio:
            self._encuentro_social(vecino, factor)
            self._formar_amistades_netlogo()


    def _security_vendible(self):
        """
        20261004 (decidido con el usuario): cuánta Security puede poner a la
        venta este agente. Con KillSwitch activo, TODA su Security; con
        KillSwitch apagado, solo el excedente: lo que tiene por encima de su
        umbral personal de seguridad (el mismo umbral que ya usa el regalo de
        Security a menores y el piso del precio). Una sola medida de
        "excedente" para todo el mecanismo (antes había tres: el 2×energía
        mínima fijo, el límite de lo vendible y el umbral personal).
        """
        seguridad = self.satisfactores["Security"]
        if getattr(self.model, 'KillSwitch', False):
            return max(0.0, seguridad)
        return max(0.0, seguridad - self.umbral_seguridad_personal)

    def _unidades_security_parche(self, posicion, recurso_disponible):
        """
        20261004 (decidido con el usuario): unidades de Security que este
        agente obtendría HOY de un parche no renovable, con el costo de la
        era ACTUAL de ese parche. Nivel 0: gratis (hasta `energiaminima`,
        topado por lo que tenga el parche). Nivel k>=1: cada unidad cuesta
        10**k de energía más la comisión fija `disminucion`, y la extracción
        puede ser PARCIAL: solo se obtienen las unidades que el agente puede
        pagar. Antes el comprador evaluaba el parche como si fuera gratis.
        """
        consumo_max = int(min(self.model.energiaminima, recurso_disponible) + 1e-9)
        nivel = self.model.nivel_no_renovable.get(posicion, 0)
        # 20261005 (decidido con el usuario): el nivel 0 TAMBIÉN cuesta (10**0 = 1
        # de energía por unidad, más el gasto fijo `disminucion`); antes era
        # gratis. El tope por necesidad solo aplica desde el nivel 1 (en el
        # nivel 0 se conserva el comportamiento anterior: hasta `energiaminima`).
        # 20261005 (petición del usuario: "siempre enteros"): las unidades de
        # seguridad extraídas son ENTERAS (los stocks de los parches ya lo son).
        alcanzable = int((self._presupuesto_energia_compra() - self.model.disminucion) / self.model.costo_unidad_parche(posicion) + 1e-9)
        tope_necesidad = int(ceil(self._security_requerida() - 1e-9)) if nivel >= 1 else consumo_max
        return float(max(0, min(consumo_max, alcanzable, tope_necesidad)))

    def _presupuesto_energia_compra(self):
        """
        20261004: energía que este agente puede GASTAR comprando seguridad
        (a un vendedor o a un parche en era costosa): su excedente sobre su
        umbral personal de energía. Es el mismo presupuesto para el vendedor
        y para el parche (comparación en las mismas condiciones) y evita que
        el agente se quede sin la energía que necesita para vivir (probado:
        con la extracción parcial pagada con TODA su energía, las muertes por
        falta de energía pasaron de 27 a 71 en la misma semilla).
        20261004 (tarde, petición del usuario): SIN el tope de `energiaminima`
        que tenía -- "el agente puede usar tanta de su energía como seguridad
        requiera y haya disponible en el mercado". El tope ya no es una
        cantidad fija sino la necesidad (`_security_requerida`).
        """
        # 20261004 (noche, petición del usuario): con KillSwitch ACTIVO ese límite
        # se quita -- el agente puede pagar con TODA su energía la seguridad
        # que necesita para satisfacerse.
        if getattr(self.model, 'KillSwitch', False):
            return max(0.0, self.recursos)
        return max(0.0, self.recursos - self.umbral_energia_personal)

    def _condiciones_compra(self, vendedor):
        """
        20261010 (decidido con el usuario): condiciones de una compra de seguridad a `vendedor`.
        Devuelve (p, q, E, costo_de_producir, rechazado_por_techo), con p = energía por unidad de seguridad,
        q = unidades enteras, E = p·q = energía que paga el comprador.
        Con MERCADO_COSTO_LOCAL: p no baja del costo marginal de producir las q unidades (promedio por unidad
        de las q más baratas del sistema) y p·q + disminucion·(distancia al vendedor + 1) no puede superar
        lo que le cuesta al comprador extraerlas él mismo desde donde está; si lo supera, no hay trato (q = 0).
        Sin números aleatorios.
        """
        m = self.model
        cs = getattr(m, '_costo_sistema', 1.0)
        p0 = getattr(vendedor, 'precio_propio', None)
        if not p0 or p0 <= 0:
            p0 = cs
        p = max(p0, cs)
        if not getattr(m, 'mercado_costo_local', False):
            q = float(self._q_entera_compra(vendedor, p))
            return p, q, q * p, cs * q, False
        if getattr(m, 'mercado_recargo', False):
            return self._condiciones_compra_recargo(vendedor, cs)
        q = self._q_entera_compra(vendedor, p)
        if q <= 0:
            return p, 0.0, 0.0, 0.0, False
        c = m.costo_marginal_global(q)
        if c is None:
            c = cs * q
        if c / q > p:
            p = c / q
            q = self._q_entera_compra(vendedor, p)
            if q <= 0:
                return p, 0.0, 0.0, 0.0, False
            c = m.costo_marginal_global(q)
            if c is None:
                c = cs * q
        alt = m.costo_extraccion_desde(self.pos, q, self._paso())
        if alt is not None:
            techo = alt - (self._paso() * chebyshev_distance(self.pos, vendedor.pos) + m.disminucion)
            if q * p > techo + 1e-9 * abs(techo):
                return p, 0.0, 0.0, 0.0, True
        return p, float(q), q * p, c, False

    def _condiciones_compra_recargo(self, vendedor, cs):
        """
        20261011 (decidido con el usuario): compra con recargo de demanda y costos de oportunidad. El vendedor cobra
        E(q) = μ·(costo marginal de producir q + su costo de oportunidad). El comprador toma la mayor q (hasta lo que
        requiere y el vendedor puede vender) tal que E(q) cabe en su presupuesto y E(q) + paso·distancia + comisión no
        supera su alternativa (extraer él mismo + su propio costo de oportunidad). Devuelve (p, q, E, costo de
        producir, rechazado_por_techo). Sin números aleatorios.
        """
        m = self.model
        mu = vendedor.mu_recargo
        co_v = vendedor._costo_oportunidad(True)
        requerida = self._security_requerida()
        if requerida <= 1e-9:
            return mu * (cs + co_v), 0.0, 0.0, 0.0, False
        q_max = min(int(ceil(requerida - 1e-9)), int(vendedor._security_vendible() + 1e-9))
        presupuesto = self._presupuesto_energia_compra() - m.disminucion
        paso = self._paso()
        dist = chebyshev_distance(self.pos, vendedor.pos)
        co_b = self._costo_oportunidad(False)
        rechazo = False
        for q in range(q_max, 0, -1):
            c = m.costo_marginal_global(q)
            if c is None:
                c = cs * q
            E = mu * (c + co_v)
            if E > presupuesto:
                continue
            alt = m.costo_extraccion_desde(self.pos, q, paso)
            if alt is not None:
                techo = alt + co_b - (paso * dist + m.disminucion)
                if E > techo + 1e-9 * abs(techo):
                    rechazo = True
                    continue
            return E / q, float(q), E, c, False
        return mu * (cs + co_v), 0.0, 0.0, 0.0, rechazo

    def _q_entera_compra(self, vendedor, precio):
        """
        20261004 (tarde, petición del usuario: "deben ser valores enteros"):
        unidades ENTERAS de seguridad que este comprador adquiere de un
        vendedor al precio `precio` (energía por unidad). Una unidad no se
        divide. Tope: la necesidad redondeada hacia arriba (si le falta 0.3 se
        compra 1 unidad: no se puede comprar media), las unidades enteras que
        el vendedor tiene vendibles, y las que el excedente de energía del
        comprador alcanza a pagar. Solo aplica a la compraventa entre agentes;
        la extracción de parches conserva cantidades continuas.
        """
        requerida = self._security_requerida()
        if requerida <= 1e-9 or precio <= 0:
            return 0
        q = min(int(ceil(requerida - 1e-9)),
                int(vendedor._security_vendible() + 1e-9),
                int((self._presupuesto_energia_compra() - self.model.disminucion) / precio + 1e-9))
        return max(0, q)

    def _conteo_contactos(self):
        """20261125: (versión, conteo por agente, máximo) de la ventana de contactos; se recalcula solo si cambió."""
        v = (getattr(self, '_ver_contactos', 0), len(self.contactos))
        c = getattr(self, '_cache_conteo_contactos', None)
        if c is None or c[0] != v:
            cnt = Counter(self.contactos)
            c = self._cache_conteo_contactos = (v, cnt, max(cnt.values()) if cnt else 0)
        return c

    def _mult_vinculo(self, otro, constante):
        """20261125: multiplicador de vínculo al elegir destino. parentesco = la constante de siempre (2.0/1.75/1.5, o 1.0
        para los demás); ninguno = 1.0; emergente = 10 x factor de vínculo (1.0 a 2.0, misma razón que en interact())."""
        modo = self.model.vinculo_modo
        if modo == "parentesco":
            return constante
        if modo == "ninguno":
            return 1.0
        return 10.0 * self._factor_vinculo(otro)

    # ======================================================================
    # 20261128 (decisión del usuario): MEMORIA, RECIPROCIDAD Y ENCUENTRO SOCIAL
    # ----------------------------------------------------------------------
    # Comentarios textuales en changelog_maslow_v3.md, entrada (6) del 20261128. Resumen:
    #  - Social y Estima sin tope; el tamaño de lo que se mueve es proporcional a la pirámide (0.06·κ y 0.04·κ de la
    #    Energía que se movería entre los dos, los mismos pesos del consumo).
    #  - Encuentro social solo cuando dos personas hacen algo juntas en la misma celda (intercambio real de un
    #    satisfactor o extracción del mismo parche el mismo día). Social con cualquiera; Estima solo entre amigos.
    #  - Signo aleatorio para todos. Lo que A le da a B sale bueno con probabilidad (buenos + 1) / (total + 2) según
    #    la memoria de A sobre lo que B le ha dado (reciprocidad, regla de Laplace: nunca llega a 1).
    #  - La memoria guarda todo intercambio de los cuatro satisfactores y se desgasta al ritmo NeedsGrowthFactor.
    # ======================================================================
    def _mem_decaer(self, reg, tick):
        g = self.model.tasa_olvido  # 20261210: TASA_OLVIDO en lugar de NeedsGrowthFactor
        dt = tick - reg[2]
        if dt > 0 and g > 0:
            f = (1.0 + g) ** (-dt)
            reg[0] *= f
            reg[1] *= f
            reg[3] *= f  # 20261128: valor neto de Social + Estima recibido (amistad por valor)
        reg[2] = tick

    def _mem_registrar(self, otro, bueno):
        """Anota que `otro` le dio algo a este agente; `bueno` = le hizo bien."""
        if otro is None or otro is self:
            return
        tick = self.model.schedule.steps
        reg = self.memoria.get(otro.unique_id)
        if reg is None:
            reg = self.memoria[otro.unique_id] = [0.0, 0.0, tick, 0.0]
        else:
            self._mem_decaer(reg, tick)
        reg[1] += 1.0
        if bueno:
            reg[0] += 1.0

    def _mem_sumar_valor(self, otro, delta):
        """20261128 (amistad por valor): suma a la memoria el Social o la Estima (con signo) que `otro` le dio."""
        if otro is None or otro is self or not delta:
            return
        tick = self.model.schedule.steps
        reg = self.memoria.get(otro.unique_id)
        if reg is None:
            reg = self.memoria[otro.unique_id] = [0.0, 0.0, tick, 0.0]
        else:
            self._mem_decaer(reg, tick)
        reg[3] += delta
        self._ver_valor = getattr(self, '_ver_valor', 0) + 1  # invalida la caché del vínculo

    def _valores_amistad(self):
        """20261128: {id: valor neto} de todas las personas que alguna vez le dieron Social o Estima (con desgaste)."""
        t = self.model.schedule.steps
        out = {}
        for oid, reg in self.memoria.items():
            self._mem_decaer(reg, t)
            if reg[3] != 0.0:
                out[oid] = reg[3]
        return out

    def _valores_vinculo(self):
        """20261128: ({id: valor neto}, mayor valor positivo) de la memoria, calculado una vez por día (el desgaste
        diario es el mismo factor para todos, así que la razón valor / máximo no cambia dentro del día)."""
        t = self.model.schedule.steps
        c = getattr(self, '_cache_valores_vinculo', None)
        if c is None or c[0] != t or c[3] != getattr(self, '_ver_valor', 0):
            vals = self._valores_amistad()
            mx = max([x for x in vals.values() if x > 0], default=0.0)
            c = self._cache_valores_vinculo = (t, vals, mx, getattr(self, '_ver_valor', 0))
        return c[1], c[2]

    def _mem_prob_bueno(self, otro):
        """Probabilidad, según la memoria de este agente, de que lo que `otro` le dé sea bueno (Laplace)."""
        reg = self.memoria.get(otro.unique_id)
        if reg is None:
            return 0.5
        self._mem_decaer(reg, self.model.schedule.steps)
        return (reg[0] + 1.0) / (reg[1] + 2.0)

    def _son_amigos(self, otro):
        return (otro in self.amigos) or (self in getattr(otro, 'amigos', ()))

    def _hacer_primer_amigo(self, otro):
        """20261128 (decisión del usuario): primer amigo (progenitor, o amigo inicial de un fundador). Amistad mutua
        que después sigue las reglas de cualquier amistad (olvido y cupo), y un recuerdo bueno en cada lado."""
        tick = self.model.schedule.steps
        for a, b in ((self, otro), (otro, self)):
            if b not in a.amigos:
                a.amigos.append(b)
            if not hasattr(a, 'amigos_ultimo_encuentro'):
                a.amigos_ultimo_encuentro = {}
            a.amigos_ultimo_encuentro[b.unique_id] = tick
            a._mem_registrar(b, True)

    def _encuentro_social(self, otro, factor):
        """
        20261128: encuentro social entre dos personas que hicieron algo juntas en la misma celda. Cada una recibe de
        la otra Social (signo por reciprocidad) y, si son amigos, también Estima (signo por reciprocidad, sorteo
        aparte). Tamaño: factor de vínculo × energiaminima × peso de la pirámide (0.06·κ Social, 0.04·κ Estima).
        """
        if otro is None or otro is self or not self.is_alive or not otro.is_alive:
            return
        m = self.model
        k = m.escala_consumo_piramide
        tam = factor * m.energiaminima
        amigos = self._son_amigos(otro)
        _s0 = {self: self.satisfactores["Social"], otro: otro.satisfactores["Social"]}
        _e0 = {self: self.satisfactores["Esteem"], otro: otro.satisfactores["Esteem"]}
        # probabilidades antes de anotar nada: lo que A da a B depende de la memoria de A sobre B
        p = {self: otro._mem_prob_bueno(self), otro: self._mem_prob_bueno(otro)}  # receptor -> prob. de recibir bueno
        d = getattr(m, '_dbg_social', None)
        if d is None:
            d = m._dbg_social = {'encuentros': 0, 'social_pos': 0, 'entre_amigos': 0}
        # 20261214 (usuario): punto 1, el valor neto anota el daño completo (el satisfactor sigue con piso 0); punto 5,
        # Social y Estima pasan a unidades de energía con su peso de la pirámide (regla del 27 nov: ruta y PIB).
        _completo = getattr(m, 'valor_dano_completo', False)
        _conv_s, _conv_e = (0.06 * k, 0.04 * k) if getattr(m, 'valor_en_energia', False) else (1.0, 1.0)
        for rec, dad in ((self, otro), (otro, self)):
            sg = 1 if random.random() < p[rec] else -1
            d['social_pos'] += int(sg > 0)
            _antes = rec.satisfactores["Social"]
            _mov = sg * 0.06 * k * tam
            rec.satisfactores["Social"] = max(0.0, rec.satisfactores["Social"] + _mov)
            rec._mem_registrar(dad, sg > 0)
            _dv = _mov if _completo else rec.satisfactores["Social"] - _antes
            rec._mem_sumar_valor(dad, _dv * _conv_s if _conv_s != 1.0 else _dv)
            rec._enc_tick[dad.unique_id] = sg > 0
            if amigos:
                se = 1 if random.random() < p[rec] else -1
                _antes = rec.satisfactores["Esteem"]
                _mov = se * 0.04 * k * tam
                rec.satisfactores["Esteem"] = max(0.0, rec.satisfactores["Esteem"] + _mov)
                rec._mem_registrar(dad, se > 0)
                _dv = _mov if _completo else rec.satisfactores["Esteem"] - _antes
                rec._mem_sumar_valor(dad, _dv * _conv_e if _conv_e != 1.0 else _dv)
        d['encuentros'] += 1
        d['entre_amigos'] += int(amigos)
        m.total_intercambios_altruistas += 1
        m._anotar_social_estima(self, otro, self.satisfactores["Social"] - _s0[self], self.satisfactores["Esteem"] - _e0[self])
        m._anotar_social_estima(otro, self, otro.satisfactores["Social"] - _s0[otro], otro.satisfactores["Esteem"] - _e0[otro])
        self.actuo_este_tick = True
        otro.actuo_este_tick = True

    def _excedente_energia_regalable(self):
        """20261128: Energía que este agente puede regalar sin bajar de su umbral (ni de su meta de ahorro para el parto)."""
        base = self.umbral_energia_personal
        meta = self._meta_energia_parto()
        if meta is not None:
            base = max(base, meta)
        return max(0.0, self.recursos - base)

    def _regalar_a(self, receptor, factor):
        """
        20261128 (decisión del usuario: "quien regala cualquier cosa a cualquier persona gana social y estima"): en un
        intercambio buscado por Social o Estima, el que busca regala lo que le sobra y la otra persona necesita, a lo más
        factor × energiaminima de Energía y lo mismo de Seguridad. Devuelve lo regalado (Energía + Seguridad).
        """
        tope = factor * self.model.energiaminima
        dar_e = min(tope, self._excedente_energia_regalable(),
                    max(0.0, receptor.umbral_energia_personal - receptor.recursos))
        dar_s = min(tope, self._security_vendible(),
                    max(0.0, receptor.umbral_seguridad_personal - receptor.satisfactores["Security"]))
        if dar_e > 0:
            self.recursos -= dar_e
            receptor.recursos += dar_e
            receptor.energy_recibida += dar_e
            registrar_cambio_energia_acumulativo(self.model, self.unique_id, receptor.unique_id, -dar_e, self.model.sim_id_actual)
            registrar_cambio_energia_acumulativo(self.model, receptor.unique_id, self.unique_id, dar_e, self.model.sim_id_actual)
            self._bonificar_donador_por_menor(self, receptor, dar_e, factor, "E_regalo")
            receptor._mem_registrar(self, True)
        if dar_s > 0:
            _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
            self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - dar_s)
            self._anotar_salida_seg('regalo', _seg_antes)
            receptor.satisfactores["Security"] += dar_s
            receptor.security_recibida += dar_s
            self._bonificar_donador_por_menor(self, receptor, dar_s, factor, "S_regalo")
            receptor._mem_registrar(self, True)
        if dar_e > 0 or dar_s > 0:
            receptor._pagar_gasto_recepcion()
            receptor._adquirir_tecnologia_de(self, "regalo")
        return dar_e + dar_s

    def _beneficio_social_esperado(self, otro, tipo):
        """
        20261128: lo que este agente espera ganar de `tipo` ("Social" o "Esteem") yendo con `otro`, según su memoria:
        (2·p − 1) × tamaño, con p = probabilidad de que lo que `otro` le dé sea bueno; la Estima solo entre amigos. Se
        suma el bono por regalar (cantidad × factor, en Social y en Estima) de lo que podría darle a `otro`.
        """
        m = self.model
        factor = self._factor_vinculo(otro)
        tam = factor * m.energiaminima
        p = self._mem_prob_bueno(otro)
        if tipo == "Social":
            b = (2.0 * p - 1.0) * 0.06 * m.escala_consumo_piramide * tam
        else:
            b = (2.0 * p - 1.0) * 0.04 * m.escala_consumo_piramide * tam if self._son_amigos(otro) else 0.0
        dar_e = min(tam, self._excedente_energia_regalable(), max(0.0, otro.umbral_energia_personal - otro.recursos))
        dar_s = min(tam, self._security_vendible(),
                    max(0.0, otro.umbral_seguridad_personal - otro.satisfactores["Security"]))
        return b + (dar_e + dar_s) * factor

    def _factor_vinculo(self, otro):
        """20261005: el mismo factor de vínculo que usa `interact()` (0.2 padre/hijo,
        0.175 hermanos, 0.15 amigos, 0.1 los demás)."""
        factor = 0.1
        if not self.model.vinculo_activo:
            return factor
        if self.model.vinculo_modo == "emergente":
            if getattr(self.model, 'amistad_medida', 'contactos') == "valor":
                # 20261128 (decisión del usuario, "2. Si"): el vínculo emergente también se mide por el Social + Estima
                # neto recibido, no por la ventana de los últimos 100 contactos: 0.1 + 0.1 × valor / mayor valor propio.
                vals, mx = self._valores_vinculo()
                v = vals.get(otro.unique_id, 0.0)
                return 0.1 + 0.1 * v / mx if (mx > 0 and v > 0) else 0.1
            _, cnt, mx = self._conteo_contactos()
            return 0.1 + 0.1 * cnt.get(otro.unique_id, 0) / mx if mx > 0 else 0.1
        if _es_padre_hijo(self, otro):  # 20261128: uno o dos progenitores
            factor = 0.2
        elif _son_hermanos(self, otro):
            factor = max(factor, 0.175)
        elif otro in self.amigos:
            factor = max(factor, 0.15)
        return factor

    def _recibir_regalo_security(self, donador):
        """
        20261005 (petición del usuario: que los menores reciban la seguridad
        GRATIS no debe impedirles seguir BUSCÁNDOLA): cuando un menor de 12 años
        que busca seguridad llega a un familiar/conocido, éste le REGALA (sin
        pago): min(factor de vínculo × energiaminima, la seguridad vendible del
        donador, lo que le falta al menor para su umbral). El menor paga solo el
        gasto fijo de recepción (0.05) y el donador gana el bono de Social y
        Estima por donar a un menor (`_bonificar_donador_por_menor`).
        """
        if not self.model.regalos_menores_activos:
            return 0.0
        factor = self._factor_vinculo(donador)
        regalada = min(factor * self.model.energiaminima, donador._security_vendible(),
                       max(0.0, self.umbral_seguridad_personal - self.satisfactores["Security"]))
        if getattr(self.model, 'exigencia_cascada_menores', False):  # 20261208: da lo que tenga sobre su umbral (todo con
            _disp = donador.satisfactores["Security"] if getattr(self.model, 'KillSwitch', False) else                 donador.satisfactores["Security"] - donador.umbral_seguridad_personal      # KillSwitch), hasta lo que le falta
            regalada = min(max(0.0, _disp), max(0.0, self.umbral_seguridad_personal - self.satisfactores["Security"]))
        if regalada > 0:
            _seg_antes = donador.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
            donador.satisfactores["Security"] = max(0.0, donador.satisfactores["Security"] - regalada)
            donador._anotar_salida_seg('regalo', _seg_antes)
            self.satisfactores["Security"] += regalada
            self.security_regalo_menor = getattr(self, 'security_regalo_menor', 0.0) + regalada  # 20261201: ver arriba
            self._pagar_gasto_recepcion()
            self._adquirir_tecnologia_de(donador, "regalo")  # 20261010
            self._bonificar_donador_por_menor(donador, self, regalada, factor, "S_busca")
            self._mem_registrar(donador, True)  # 20261128
            self.model._regalos_security_menores_busqueda = getattr(self.model, '_regalos_security_menores_busqueda', 0) + 1
            self.model._regalos_security_menores_cantidad = getattr(self.model, '_regalos_security_menores_cantidad', 0.0) + regalada
            self.actuo_este_tick = True
            donador.actuo_este_tick = True
        return regalada

    def _recibir_regalo_energy(self, donador):
        """
        20261006 (petición del usuario): igual que la seguridad, un menor de 12 años
        que busca ENERGÍA y llega a un familiar/conocido recibe un regalo: a lo
        más factor de vínculo × energiaminima, sin exceder el excedente del
        donador sobre su umbral de energía (todo con KillSwitch) ni lo que le falta
        al menor para su umbral. Paga el gasto fijo de recepción; el donador gana
        Social y Estima por donar a un menor.
        """
        if not self.model.regalos_menores_activos:
            return 0.0
        factor = self._factor_vinculo(donador)
        if getattr(self.model, 'KillSwitch', False):
            sobrante = max(0.0, donador.recursos)
        else:
            sobrante = max(0.0, donador.recursos - donador.umbral_energia_personal)
        regalada = min(factor * self.model.energiaminima, sobrante,
                       max(0.0, self.umbral_energia_personal - self.recursos))
        if getattr(self.model, 'exigencia_cascada_menores', False):  # 20261208: sobrante ya respeta KillSwitch; sin tope de vínculo
            regalada = min(sobrante, max(0.0, self.umbral_energia_personal - self.recursos))
        if regalada > 0:
            donador.recursos = max(0.0, donador.recursos - regalada)
            self.recursos += regalada
            self.energy_recibida += regalada
            self._pagar_gasto_recepcion()
            self._adquirir_tecnologia_de(donador, "regalo")  # 20261010
            self._bonificar_donador_por_menor(donador, self, regalada, factor, "E_busca")
            self._mem_registrar(donador, True)  # 20261128
            self.model._regalos_energy_menores_busqueda = getattr(self.model, '_regalos_energy_menores_busqueda', 0) + 1
            self.model._regalos_energy_menores_cantidad = getattr(self.model, '_regalos_energy_menores_cantidad', 0.0) + regalada
            self.actuo_este_tick = True
            donador.actuo_este_tick = True
        return regalada

    def _bono_estima_cruce(self):
        """
        20261008 (decidido con el usuario): bono de estima de UN cruce de umbral. Con el bono
        adaptativo, d = agente-días acumulados del grupo del agente / cruces acumulados del grupo
        (contando el actual), con dos grupos (menores de 12 años y adultos) según la edad del agente
        ahora; mientras el grupo no tiene ningún cruce previo se usa la cuenta conjunta. El bono es d ×
        desgaste diario de estima (0.04 × escala × disminucion = 0.02). Sin números aleatorios.
        Devuelve (bono, base, d); `base` indica de dónde salió d (menor, adulto, menor_conjunta,
        adulto_conjunta o fijo).
        """
        m = self.model
        desgaste_dia = 0.04 * m.escala_consumo_piramide * m.disminucion
        if not getattr(m, 'estima_bono_adaptativo', False):
            return m.estima_dias_cruce * desgaste_dia, "fijo", m.estima_dias_cruce
        grupo = 'menor' if self.age < (12 * 365) else 'adulto'
        acum = m._estima_acum
        previos = acum[grupo]['cr']
        acum[grupo]['cr'] += 1
        if previos >= 1:
            dias = acum[grupo]['ad'] / acum[grupo]['cr']
            base = grupo
        else:
            cruces = acum['menor']['cr'] + acum['adulto']['cr']
            dias = (acum['menor']['ad'] + acum['adulto']['ad']) / cruces
            base = grupo + "_conjunta"
        m._estima_dias_ultimo[grupo] = dias
        return dias * desgaste_dia, base, dias

    def _paso(self):
        """20261011: costo en energía de moverse una casilla: el metabolismo del agente (crece con los cruces de umbral)."""
        paso = self.metabolismo if getattr(self.model, 'movimiento_crece', False) else self.model.disminucion
        if getattr(self.model, 'factor_edad_consumo', False):  # 20261130: caminar también según la edad
            paso *= factor_edad_consumo(self.age)
        return paso

    def _costo_oportunidad(self, incluir_fee=True):
        """
        20261011 (decidido con el usuario): costo de oportunidad de dedicar un día a una transacción:
        máx(energía ganada en su última extracción de renovable, umbral de energía − energía actual, si es positivo)
        más, si `incluir_fee`, el costo de la transacción (0.05).
        """
        deficit = max(0.0, self.umbral_energia_personal - self.recursos)
        co = max(self.ult_extraccion, deficit)
        return co + (self.model.disminucion if incluir_fee else 0.0)

    def tasa_eleccion(self):
        """20261011: victorias ÷ evaluaciones de este agente como vendedor candidato."""
        return (self._wins / self._evals) if self._evals > 0 else 0.0

    def _unidades_renovable_necesarias(self, disponible):
        """
        20261011 (decidido con el usuario): unidades enteras de renovable que extrae en este viaje. Por unidad:
        las necesarias para cubrir el déficit hasta su umbral de energía (al menos 1, a lo más energiaminima y lo que
        haya sobre el piso). Evita excedentes de energía de años. Con RENOVABLE_POR_UNIDAD=False: bloque de energiaminima.
        """
        tope = int(min(self.model.energiaminima, disponible) + 1e-9)
        if tope < 1:
            return 0.0
        if not getattr(self.model, 'renovable_por_unidad', False):
            return float(tope)
        _meta = self._meta_energia_parto()   # 20261127: con ahorro para el parto, el déficit es contra la dote
        deficit = (self.umbral_energia_personal if _meta is None else _meta) - self.recursos
        n = int(ceil(deficit / self._T_usable() - 1e-9)) if deficit > 0 else 1
        return float(max(1, min(tope, n)))

    def _T(self):
        """20261010: energía que da una unidad de recurso renovable a este agente (su nivel tecnológico)."""
        return self.tec_factor if getattr(self.model, 'factor_emergente', False) else 1.0

    def _adoptar_tec(self, nivel, factor, canal, fuente):
        """
        20261010 (decidido con el usuario): el agente adquiere un nivel tecnológico (nunca baja). Se
        registra la adopción (`adopciones_tecnologia_S*.csv`) cuando sube su nivel entero.
        """
        if self.model.tecnologia_agente_fija:
            return
        if canal != "extraccion" and canal not in self.model.transmision_tecnologia:
            return
        subio_nivel = nivel > self.nivel_tec
        if factor > self.tec_factor:
            self.tec_factor = factor
        if subio_nivel:
            self.nivel_tec = nivel
            self.model._adopciones[canal] += 1
            sim_id = getattr(self.model, 'sim_id_actual', 1)
            archivo = f"adopciones_tecnologia_S{sim_id:04d}_{self.model.sim_start_time}.csv"
            _enc = "Simulacion_ID,Tick,Receptor_ID,Nivel_nuevo,Factor_tecnologico,Canal,Fuente"
            _buf_fila(self.model, archivo, _enc,
                      f"{sim_id},{self.model.schedule.steps},{self.unique_id},{nivel},{factor:.6g},{canal},{fuente}")

    def _adquirir_tecnologia_de(self, fuente, canal):
        """20261010: regalo o comercio: quien recibe adquiere el nivel de quien da o vende, si es mayor."""
        if not getattr(self.model, 'factor_emergente', False):
            return
        if fuente.nivel_tec > self.nivel_tec or fuente.tec_factor > self.tec_factor:
            self._adoptar_tec(fuente.nivel_tec, fuente.tec_factor, canal, f"agente_{fuente.unique_id}")

    def _estima_por_cruce_umbral(self):
        """
        20261007/08 (decidido con el usuario): la estima sube cuando el agente CRUZA hacia arriba el
        umbral personal de energía, de seguridad o de social (pasa de estar por debajo a estar por
        encima): es el logro de cubrir una necesidad. La subida de cada cruce la calcula
        `_bono_estima_cruce` (frecuencia acumulada de cruces del grupo del agente × desgaste diario de
        estima). El umbral de estima no cuenta para la estima (sería circular). Maslow (1943): la estima
        descansa en el logro, la suficiencia y la competencia.
        20261010 (decidido con el usuario): además, con METABOLISMO_CRECE, el metabolismo del agente crece
        ×(1 + NeedsGrowthFactor) por cada cruce hacia arriba de CUALQUIER umbral (energía, seguridad,
        social o estima).
        """
        m_ = self.model
        bono_activo = getattr(m_, 'estima_bono_adaptativo', False) or getattr(m_, 'estima_dias_cruce', 0.0) > 0
        crece_m = getattr(m_, 'metabolismo_crece', False) and (getattr(m_, 'NeedsGrowthFactor', 0.0) > 0
                                                                or getattr(m_, 'metabolismo_crece_pib', False))
        if not bono_activo and not crece_m:
            return
        estados = (self.recursos >= self.umbral_energia_personal,
                   self.satisfactores["Security"] >= self.umbral_seguridad_personal,
                   self.satisfactores["Social"] >= self.umbral_social_personal)
        ganancia = 0.0
        n_cruces = 0
        for antes, ahora, nombre in zip(self._estado_umbrales, estados, ("Energy", "Security", "Social")):
            if ahora and not antes:
                n_cruces += 1
                if bono_activo:
                    bono, base, dias = self._bono_estima_cruce()
                    ganancia += bono
                    registrar_cruce_umbral_acumulativo(m_, self, nombre, bono, base, dias)  # solo escritura
        estima_ahora = self.satisfactores["Esteem"] >= self.umbral_estima_personal
        if estima_ahora and not self._estado_estima:
            n_cruces += 1
        self._estado_umbrales = estados
        self._estado_estima = estima_ahora
        if crece_m and n_cruces > 0:
            self.metabolismo *= m_._g_metabolismo() ** n_cruces  # 20261210: NeedsGrowthFactor o el PIB
            self.n_cruces_umbral += n_cruces
        if ganancia > 0:
            self.satisfactores["Esteem"] = (self.satisfactores["Esteem"] + ganancia)
            m_._estima_cruces['eventos'] += 1
            m_._estima_cruces['cantidad'] += ganancia

    def _dote_propia(self):
        """20261128: dote (Energía, Seguridad) que daría este agente por su siguiente hijo con la regla "dote"."""
        n = len(self.children) + 1
        disponible = self.recursos if self.model.KillSwitch else max(0.0, self.recursos - self.umbral_energia_personal)
        return disponible / (n + 1), max(0.0, self.satisfactores["Security"]) / (n + 1)

    def _elegir_pareja(self):
        """20261128: pareja para la reproducción sexual (ver reproduce). 20261128 (decisión del usuario: "Aplica esos
        radios a la formación de parejas"): la pareja puede estar en la vecindad VECINDAD_INTERCAMBIO (antes, la misma celda)."""
        m = self.model
        cands = []
        _vec = getattr(m, "vecindad_intercambio", "moore")
        for a in m.schedule.agents:
            if a is self or getattr(a, 'pos', None) is None or self.pos is None:
                continue
            if not _en_vecindad(self.pos, a.pos, _vec):
                continue
            if a is self or not getattr(a, 'is_alive', False) or not isinstance(a, TurtleAgent):
                continue
            if not (12 * 365 <= a.age <= 55 * 365):
                continue
            if m.MaxCrias > 0 and len(a.children) >= m.MaxCrias:
                continue
            if _es_padre_hijo(self, a) or _son_hermanos(self, a):
                continue
            if m.regla_parto == "dote":
                if a._dote_propia()[0] < m.energiaminima:
                    continue
            elif a.recursos < m.energiaminima:
                continue
            cands.append(a)
        if not cands:
            return None
        probs = [self._mem_prob_bueno(a) for a in cands]
        pmax = max(probs)
        return random.choice([a for a, p in zip(cands, probs) if p == pmax])

    def _pagar_parto(self, hijo, dote_e, dote_s):
        """20261128: la pareja paga su parte del parto con la misma regla que el otro progenitor y recibe la misma
        recompensa de Social y Estima (n × energiaminima, con n = su número de hijos)."""
        n = len(self.children)
        costo = n * self.model.energiaminima
        if dote_e is None:
            self.recursos = max(0.0, self.recursos - costo)
            _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
            self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - costo)
            self._anotar_salida_seg('parto', _seg_antes)
        else:
            antes_e, antes_s = self.recursos, self.satisfactores["Security"]
            self.recursos -= dote_e
            _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
            self.satisfactores["Security"] -= dote_s
            self._anotar_salida_seg('parto', _seg_antes)
            self._ahorro_parto = False
            _buf_fila(self.model, f"partos_dote_S{self.model.sim_id_actual:04d}_{self.model.sim_start_time}.csv",
                      "Simulacion_ID,Tick,Padre,Orden,E_antes,Dote_E,E_despues,S_antes,Dote_S,S_despues,Hijo,Umbral_E",
                      f"{self.model.sim_id_actual},{self.model.schedule.steps},{self.unique_id},{n},{antes_e:.6g},{dote_e:.6g},"
                      f"{self.recursos:.6g},{antes_s:.6g},{dote_s:.6g},{self.satisfactores['Security']:.6g},{hijo.unique_id},"
                      f"{self.umbral_energia_personal:.6g}")
        self.satisfactores["Social"] += costo
        self.satisfactores["Esteem"] += costo
        self.last_reproduction_tick = self.model.schedule.steps

    def _meta_energia_parto(self):
        """
        20261127 (decisión del usuario, punto 1 del Listado): Energía que necesita para pagar la dote del siguiente hijo
        (regla "dote": excedente / (n + 1) >= energiaminima, con n = hijos que tendría). None si no está ahorrando.
        """
        if not self._ahorro_parto:
            return None
        if self.model.regla_parto != "dote" or self.age > 55 * 365 or (
                self.model.MaxCrias > 0 and len(self.children) >= self.model.MaxCrias):
            self._ahorro_parto = False
            return None
        base = 0.0 if self.model.KillSwitch else self.umbral_energia_personal
        meta = base + (len(self.children) + 2) * self.model.energiaminima
        # 20261127 (corrección tras el piloto 13): el ahorro NO se apaga al alcanzar la meta, sino al nacer el hijo
        # (o al salir de la edad reproductiva). Si se apagaba al alcanzarla, el excedente se gastaba (metabolismo,
        # compra de Seguridad) antes del siguiente sorteo ganado y la dote volvía a fallar: en 10 años de E1 solo
        # 32-34 de unos 300 sorteos ganados terminaron en parto. Con la meta alcanzada la necesidad no es Energía
        # (quien llama compara recursos < meta); si baja de la meta, vuelve a juntar.
        return meta

    def _anotar_salida_seg(self, canal, antes):
        """20261201 (petición del usuario: por qué los de 5 a 30 años se quedan sin Seguridad). Suma, por canal, la
        Seguridad que el agente perdió de verdad (después del tope en cero). Solo registra; no usa azar."""
        d = antes - self.satisfactores["Security"]
        if d > 0:
            s = self.__dict__.setdefault('_seg_salidas', {})
            s[canal] = s.get(canal, 0.0) + d

    def _T_usable(self):
        """
        20261127 (decisión del usuario, punto 4 del Listado, opción c): usar tecnología gasta Seguridad, como el
        invernadero que necesita que se le meta algo para producir más. Extraer con tecnología t cuesta t - 1 unidades de
        Seguridad propia; quien no tiene esa Seguridad usa solo la tecnología que puede pagar (t = 1 + su Seguridad).
        """
        T = self._T()
        if T <= 1.0:
            return T
        return min(T, 1.0 + max(0.0, self.satisfactores["Security"]))

    def _meta_energia_ahorro(self):
        """
        20261005/07 (petición del usuario): energía que el agente debe tener para
        poder pagar UNA unidad de seguridad (el 6 oct fueron todas las que requiere;
        se revirtió el 7 oct) en la fuente más barata conocida:
        el parche con recurso de menor costo por unidad (10**nivel) o, con la
        compuerta abierta, el precio medio de los vendedores; más el gasto fijo
        `disminucion`. Con KillSwitch activo puede usar toda su energía; sin
        él, solo el excedente sobre su umbral personal de energía (por eso se
        suma el umbral). Sin ninguna fuente, la meta es el umbral (no ahorra).
        """
        # 20261007 (decidido con el usuario, revierte lo del 6 oct): la meta es UNA unidad -- el piso
        # para salir a buscar seguridad. Una vez que puede pagar una unidad, compra o extrae lo que su
        # energía permita (hasta lo que requiere). Con la meta de TODAS las unidades, entre 87% y 100% de los
        # adultos quedaban con la energía como necesidad activa aunque tuvieran 360-800 de energía.
        unidades = 1
        costo = getattr(self.model, '_costo_unidad_minimo_parches', None)
        if getattr(self.model, 'transmutation_switch', True) and getattr(self.model, '_promedio_nivel_no_renovable', 0.0) >= 1.0:
            pm = getattr(self.model, '_precio_promedio_mercado_venta', None)
            if pm and pm > 0:
                costo = pm if costo is None else min(costo, pm)
        if costo is None:
            return self.umbral_energia_personal
        base = 0.0 if getattr(self.model, 'KillSwitch', False) else self.umbral_energia_personal
        return base + self.model.disminucion + costo * unidades

    def _pagar_gasto_recepcion(self):
        """
        20261005 (petición del usuario): al TRANSFERIR recursos físicos (energía
        o seguridad) entre agentes, por cualquier modalidad (donación de
        energía, regalo de seguridad a un menor, compraventa de seguridad), el
        RECEPTOR paga el gasto fijo `disminucion` (0.05 de energía). Es un
        gasto, no una comisión: no se transfiere a nadie, se pierde. En la
        compraventa pagan ambos, porque ambos reciben (el comprador recibe
        seguridad; el vendedor, energía).
        """
        g = self.model.disminucion
        self.recursos = max(0.0, self.recursos - g)
        registrar_cambio_energia_acumulativo(self.model, self.unique_id, "gasto_recepcion", -g,
                                             self.model.sim_id_actual)

    def _puede_transar(self):
        """
        20261005: solo COMPRA seguridad (paga con energía) quien tiene 12 años o
        más. Un menor de 12 años NO compra: recibe la seguridad como REGALO de
        sus familiares y conocidos (`_recibir_regalo_security`), aunque la siga
        BUSCANDO (cascada padres -> hermanos -> amigos -> extraños) como siempre.
        """
        return self.age >= (12 * 365)

    def _security_requerida(self):
        """
        20261004 (tarde, petición del usuario): cuánta seguridad requiere este
        agente: lo que le falta para llegar a su umbral personal de seguridad.
        Es el único tope de la cantidad que compra (a un vendedor o, desde el
        nivel 1, a un parche): paga tanta energía como esa seguridad requiera.
        """
        return max(0.0, self.umbral_seguridad_personal - self.satisfactores["Security"])

    def _bonificar_donador_por_menor(self, donador, receptor, cantidad, factor, tipo="E"):
        """
        20260813 (petición del usuario): quien dona CUALQUIER satisfactor
        (padres, hermanos, amigos, extraños) a un menor de 12 años gana
        Social Y Estima — por la MISMA cantidad que donó, multiplicada por
        el mismo bono de vínculo (`factor`, 0.1-0.2 desde el 20260817) que
        ya usa interact() para calcular cuánto se puede mover entre
        familiares/amigos. Se
        SUMA al aumento de Social que el donador ya recibe en cualquier
        interacción (factor×10, 20260812) — no lo reemplaza.
        """
        # 20261128 (decisión del usuario: "quien regala cualquier cosa a cualquier persona (menor o mayor de edad) gana
        # social y estima"): el bono ya no se limita a receptores menores de 12 años. El registro de regalos a menores
        # sigue anotando solo a los menores.
        if cantidad <= 0:
            return
        if receptor.age < (12 * 365):
            registrar_regalo_menor_acumulativo(self.model, self.model.schedule.steps, donador, receptor,
                                               cantidad, factor, tipo)
        bono = cantidad * factor
        self.model._donador_bono['eventos'] += 1
        self.model._donador_bono['cantidad'] += bono
        donador.satisfactores["Social"] = (donador.satisfactores["Social"] + bono)
        donador.satisfactores["Esteem"] = (donador.satisfactores["Esteem"] + bono)

    # 20260129 Se elimina _check_and_add_friend

    # ======================================================================
    # 🆕 MÉTODOS NUEVOS PARA EL MOTOR DE BÚSQUEDA DE NETLOGO - CORREGIDOS
    # ======================================================================

    def _identificar_necesidad_activa(self, contar=True):
        """
        Identifica la primera necesidad insatisfecha según el orden jerárquico.
        Orden: Energy → Security → Social → Esteem
        Retorna el nombre de la necesidad activa o None si todas están satisfechas.
        """
        # ======================================================================
        # 🆕 MODIFICACIÓN: 2024-01-01 - LÓGICA JERÁRQUICA ESTRICTA
        # ======================================================================
        # MOTIVO: Solo evaluar siguiente necesidad si la actual está satisfecha
        # CAMBIO: Evaluar en orden estricto y detener en primera necesidad insatisfecha
        # ARCHIVOS NETLOGO DE REFERENCIA: buscar-recursos (líneas ~700-800)
        # ======================================================================

        # 20260812 — diagnóstico puntual (a petición del usuario): confirmar
        # si "Social" alguna vez llega a ser la necesidad activa, o si la
        # jerarquía estricta nunca la deja aparecer (Social se satisface por
        # el lado, vía oportunista, antes de que le toque su turno).
        if not hasattr(self.model, '_dbg_necesidad_activa'):
            self.model._dbg_necesidad_activa = {"Energy": 0, "Security": 0, "Social": 0, "Esteem": 0, "None": 0}

        # 1. Energy - verificar si está por debajo del umbral
        if self.recursos < self.umbral_energia_personal:
            if contar: self.model._dbg_necesidad_activa["Energy"] += 1
            return "Energy"

        # 20261127 (decisión del usuario, punto 1): AHORRO PARA EL PARTO. Quien ganó el sorteo de reproducción y no pudo
        # pagar la dote sigue juntando Energía hasta tener la dote del siguiente hijo (misma lógica que el ahorro
        # dirigido de Seguridad; sin constante nueva). Se apaga al salir de la edad reproductiva.
        _meta_parto = self._meta_energia_parto()
        if _meta_parto is not None and self.recursos < _meta_parto:
            if contar: self.model._dbg_necesidad_activa["Energy"] += 1
            if contar: self.model._ahorro_parto_ticks = getattr(self.model, '_ahorro_parto_ticks', 0) + 1
            return "Energy"

        # 2. Security - solo evaluar si Energy está satisfecha
        if self.satisfactores["Security"] < self.umbral_seguridad_personal:
            # 20261005 (petición del usuario) -- AHORRO DIRIGIDO, regla INDIVIDUAL:
            # si el agente puede transar y su energía no alcanza para pagar ni UNA
            # unidad de seguridad en la fuente más barata que conoce (parche o
            # vendedor), la necesidad de energía se supedita a la de seguridad:
            # sigue juntando energía hasta poder pagarla. No deja de buscar
            # seguridad cuando puede pagar; no se contrapone con seguir buscando
            # ambas (en el camino recoge lo que encuentre).
            if self._puede_transar() and self.recursos < self._meta_energia_ahorro():
                if contar: self.model._dbg_necesidad_activa["Energy"] += 1
                if contar: self.model._ahorro_dirigido_ticks = getattr(self.model, '_ahorro_dirigido_ticks', 0) + 1
                return "Energy"
            if contar: self.model._dbg_necesidad_activa["Security"] += 1
            return "Security"

        # 3. Social - solo evaluar si Energy y Security están satisfechas
        if self.satisfactores["Social"] < self.umbral_social_personal:
            if contar: self.model._dbg_necesidad_activa["Social"] += 1
            return "Social"

        # 4. Esteem - solo evaluar si Energy, Security y Social están satisfechas
        if self.satisfactores["Esteem"] < self.umbral_estima_personal:
            if contar: self.model._dbg_necesidad_activa["Esteem"] += 1
            return "Esteem"

        # Todas las necesidades están satisfechas
        if contar: self.model._dbg_necesidad_activa["None"] += 1
        return None

    def _obtener_niveles_cascada_menor(self):
        """
        20260813 (petición del usuario): para menores de 12 años, orden de
        prioridad de personas a las que recurrir para CUALQUIER satisfactor
        — padres → hermanos → amigos → el resto de agentes. Cada nivel se
        prueba completo antes de caer al siguiente (ver
        `_generar_candidatos_menor`, que decide si un nivel "puede ayudar
        ahora" o hay que avanzar).
        """
        padres = [_p for _p in self.padres if _p.is_alive]  # 20261128: uno o dos progenitores
        hermanos = []
        for hermano_id in self.hermanos:
            hermano = _get_agent_by_id(self.model.schedule, hermano_id)
            if hermano and hermano.is_alive:
                hermanos.append(hermano)
        # 20261126 (CASCADA_OTROS_FAMILIARES): escalón de otros familiares entre hermanos y amigos. Quien ya está en un
        # escalón anterior no se repite en los siguientes.
        otros_fam = self._otros_familiares_vivos() if getattr(self.model, 'cascada_otros_familiares', False) else []
        ya = {a.unique_id for a in (padres + hermanos)}
        otros_fam = [a for a in otros_fam if a.unique_id not in ya]
        ya |= {a.unique_id for a in otros_fam}
        amigos = [a for a in self.amigos if getattr(a, 'is_alive', False) and a.unique_id not in ya]
        ids_excluidos = ya | {a.unique_id for a in amigos}
        ids_excluidos.add(self.unique_id)
        extranos = [a for a in self.model.get_agentes_vivos() if a.unique_id not in ids_excluidos]
        if getattr(self.model, 'cascada_otros_familiares', False):
            return [padres, hermanos, otros_fam, amigos, extranos]
        return [padres, hermanos, amigos, extranos]

    def _otros_familiares_vivos(self):
        """20261126: familiares vivos que no son padre, hijo ni hermano. Como cada persona tiene un solo padre, la
        familia es un árbol: abuelo (padre del padre), tíos (los otros hijos del abuelo y los hermanos registrados del
        padre), primos (hijos de los tíos), nietos (hijos de los hijos) y sobrinos (hijos de los hermanos)."""
        vivos = {}

        def _add(a):
            if a is not None and a is not self and getattr(a, 'is_alive', False):
                vivos[a.unique_id] = a

        tios = []
        for p in self.padres:   # 20261128: uno o dos progenitores
            for abuelo in getattr(p, 'padres', []):
                _add(abuelo)
                tios.extend(c for c in abuelo.children if c is not p and c not in tios)
            for hid in getattr(p, 'hermanos', []):
                h = _get_agent_by_id(self.model.schedule, hid)
                if h is not None and h is not p and h not in tios:
                    tios.append(h)
        tios = [t for t in tios if t not in self.padres]
        for t in tios:
            _add(t)
            for primo in t.children:
                _add(primo)
        for hijo in self.children:
            for nieto in hijo.children:
                _add(nieto)
        for hid in self.hermanos:
            h = _get_agent_by_id(self.model.schedule, hid)
            if h is not None:
                for sobrino in h.children:
                    _add(sobrino)
        return sorted(vivos.values(), key=lambda a: a.unique_id)   # orden fijo: no depende del orden de un set

    def _agente_puede_ayudar_menor(self, agente, tipo_satisfactor):
        """
        20260813 — si `agente` tiene algo que dar AHORA MISMO a un menor
        para `tipo_satisfactor`, dentro de la cascada padres→hermanos→
        amigos→extraños. Decide cuándo un nivel de la cascada "no puede
        ayudar" y hay que caer al siguiente (petición explícita del
        usuario: no basta con que esté vivo, tiene que poder ayudar).

        - Social/Esteem: SIEMPRE puede (desde el 20260812 ya no dependen de
          ningún excedente de Energy — ver interact()).
        - Energy: su propio excedente normal (mismo umbral que ya usa
          `_generar_destinos_candidatos` para adultos) — SALVO que
          KillSwitch esté activo, en cuyo caso basta con que tenga
          cualquier cantidad > 0 (mismo criterio de "robo total" que ya
          aplica en interact(), no es un caso nuevo — ver el bloque
          KILLSWITCH ahí).
        - Security: respeta el mismo candado que ya existe para la vía
          agente-a-agente (`transmutation_switch` +
          `_promedio_nivel_no_renovable >= 1.0`) — la cascada de menores no
          lo pasa por alto, solo decide A QUIÉN preferir dentro de quienes
          ya son elegibles.
        """
        if tipo_satisfactor in ("Social", "Esteem"):
            return True
        if not self.model.regalos_menores_activos:
            return False
        if getattr(self.model, 'exigencia_cascada_menores', False):  # 20261207/08: con KillSwitch basta con que tenga algo;
            _ks = getattr(self.model, 'KillSwitch', False)               # sin KillSwitch, que tenga algo sobre su umbral
            if tipo_satisfactor == "Energy":
                return agente.recursos > (0.0 if _ks else agente.umbral_energia_personal)
            if tipo_satisfactor == "Security":
                return agente.satisfactores["Security"] > (0.0 if _ks else agente.umbral_seguridad_personal)
        umbral2 = self.model.energiaminima * 2
        if tipo_satisfactor == "Energy":
            if agente.recursos > umbral2:
                return True
            return bool(getattr(self.model, 'KillSwitch', False)) and agente.recursos > 0
        if tipo_satisfactor == "Security":
            if not getattr(self.model, 'transmutation_switch', True):
                return False
            if getattr(self.model, '_promedio_nivel_no_renovable', 0.0) < 1.0:
                return False
            # 20261004: vendedor = quien tiene Security vendible (excedente
            # sobre su umbral personal; toda con KillSwitch).
            return agente._security_vendible() > 0
        return False

    def _generar_candidatos_menor(self, tipo_satisfactor):
        """
        20260813 (petición del usuario): candidatos-agente para un menor de
        12 años, siguiendo la cascada padres→hermanos→amigos→extraños —
        se devuelve el primer nivel que tenga al menos un candidato que
        pueda ayudar AHORA; si ninguno puede, se avanza al siguiente nivel
        (no solo por estar vivo). Reemplaza, SOLO para menores, la lista de
        "cualquier agente con excedente"/"todos los agentes vivos" que usan
        los adultos — los parches (Energy/Security) NO se tocan aquí, se
        agregan aparte, siempre disponibles como respaldo (decisión del
        usuario: un menor sin nadie en la cascada no debe quedarse sin
        ninguna fuente).
        """
        self._escalon_conocido = False      # 20261126: True si ayuda alguien de la familia o de los amigos
        niveles = self._obtener_niveles_cascada_menor()
        for i, nivel in enumerate(niveles):
            usables = [a for a in nivel if self._agente_puede_ayudar_menor(a, tipo_satisfactor)]
            if usables:
                self._escalon_conocido = i < len(niveles) - 1      # el último escalón es el de los extraños
                return [("agente", a) for a in usables]
        return []

    def _candidatos_menor_con_parches(self, destinos, tipo_satisfactor):
        """20261126 (CASCADA_PARCHES_AL_FINAL): agrega la cascada a `destinos` (que ya trae los parches). Si alguien de
        la familia o de los amigos puede ayudar, se quitan los parches: el menor va solo con ellos. Si no, quedan los
        parches y los extraños juntos y el menor elige el que más le conviene."""
        cand = self._generar_candidatos_menor(tipo_satisfactor)
        _dep = getattr(self.model, 'dependencia_infantil_dias', None)
        if (getattr(self.model, 'cascada_parches_al_final', False) and self._escalon_conocido) or (
                _dep is not None and self.age < _dep):  # 20261207: antes del destete, sin parches
            destinos[:] = [d for d in destinos if not (isinstance(d, tuple) and d[0] == "parche")]
        destinos.extend(cand)

    def _generar_destinos_candidatos(self, tipo_satisfactor):
        """
        Genera lista de destinos candidatos para satisfacer una necesidad.

        🆕 MODIFICACIÓN 2026-02-16: INCLUIR AGENTES COMO FUENTES DE ENERGÍA Y SEGURIDAD
        CAMBIO:
            - Para tipo_satisfactor == "Energy": Buscar entre parches con recursos renovables
              Y agentes con excedente de recursos.
            - Para tipo_satisfactor == "Security": Buscar entre parches con recursos no renovables
              Y agentes con excedente de seguridad.
        MOTIVO: Los agentes ahora pueden obtener recursos de otros agentes además de parches,
                reflejando intercambios económicos y sociales en la simulación.

        Args:
            tipo_satisfactor: "Energy", "Security", "Social", o "Esteem"

        Returns:
            list: Lista de destinos (parches como tuplas, agentes como objetos)
        """
        # OPT-3: Con vision_radius == grid_size, el agente ve todo.
        # En lugar de get_neighborhood(radius=30) que construye ~900 celdas, se usan
        # directamente las listas pre-calculadas del modelo.
        destinos = []
        radio_vision = self.model.vision_radius
        usar_cuadricula_completa = radio_vision >= min(self.model.grid.width, self.model.grid.height)

        if tipo_satisfactor == "Energy":
            # Parches renovables
            if usar_cuadricula_completa:
                parches_renov = self.model._parches_renovables_activos
            else:
                vecinos_celdas = self.model.grid.get_neighborhood(
                    self.pos, moore=True, include_center=False, radius=radio_vision)
                parches_renov = [c for c in vecinos_celdas if c in self.model._parches_renovables_activos]
            # 20260810 (decidido con el usuario — "paquetes" de renovables por
            # inversión de energía, ley de rendimientos acelerados de Kurzweil):
            # cada parche renovable ofrece el nivel 0 (gratis, 1:1, como
            # siempre) MÁS un candidato por cada "era" que el sistema de no
            # renovables ya cruzó (mismo contador `_ultimo_piso_nivel_no_
            # renovable` que dispara el reinicio de precio de Security — ver
            # MaslowModel.step()). Nivel k: paga k de Energy, recibe hasta
            # k! (factorial) unidades del parche — ver `_ejecutar_busqueda`
            # para la extracción real y su justificación completa.
            _niveles_renovables_desbloqueados = (getattr(self.model, '_ultimo_piso_nivel_no_renovable', 0)
                                                 if self.model.paquetes_renovables else 0)  # 20261010: sin paquetes
            _piso_r = self.model._piso_renovable
            for celda in parches_renov:
                recurso = self.model.recursos_renovables.get(celda, 0)
                # 20261010: con piso de 1 unidad hace falta al menos 1 unidad extraíble (stock - piso >= 1)
                if (recurso - _piso_r >= 1.0) if _piso_r > 0 else (recurso > 0):
                    destinos.append(("parche", celda, recurso, 0))
                    for _k in range(1, _niveles_renovables_desbloqueados + 1):
                        destinos.append(("parche", celda, recurso, _k))
            # Agentes con excedente — cascada padres→hermanos→amigos→
            # extraños para menores de 12 años (20260813, petición del
            # usuario); comportamiento sin cambios para adultos.
            if self.age < (12 * 365):
                self._candidatos_menor_con_parches(destinos, "Energy")
            else:
                umbral2 = self.model.energiaminima * 2
                for agente in self.model.get_agentes_vivos():
                    if agente.unique_id != self.unique_id and agente.recursos > umbral2:
                        destinos.append(("agente", agente))

        elif tipo_satisfactor == "Security":
            # Parches no renovables
            if usar_cuadricula_completa:
                parches_nren = self.model._parches_no_renovables_activos
            else:
                vecinos_celdas = self.model.grid.get_neighborhood(
                    self.pos, moore=True, include_center=False, radius=radio_vision)
                parches_nren = [c for c in vecinos_celdas if c in self.model._parches_no_renovables_activos]
            for celda in parches_nren:
                recurso = self.model.recursos_no_renovables.get(celda, 0)
                if recurso > 0:
                    # tier 0 fijo: los no renovables no tienen "paquetes" (esa
                    # idea es solo para renovables) — se mantiene en 4 elementos
                    # nada más para que el tipo "parche" sea uniforme en todo
                    # el código (ver _evaluar_destino, _ejecutar_busqueda).
                    destinos.append(("parche", celda, recurso, 0))
            umbral2 = self.model.energiaminima * 2
            # ==============================================================
            # 20260719 FIX-U1 (transmutación condicionada, versión ORIGINAL):
            # un agente solo era fuente de Security cuando los no renovables
            # se AGOTABAN por completo (`_no_renovables_restantes <= 0`).
            # MOTIVO original: el diagnóstico del 19 jul 2026 mostró que el
            # 97.6% de las necesidades de Security se satisfacían por
            # intercambio con vecinos (más cercanos que el parche), de modo
            # que los no renovables nunca se consumían y la simulación no
            # llegaba a la extinción.
            #
            # 🐛 CORRECCIÓN 20260810 (encontrada por el usuario): esa condición
            # quedó obsoleta el mismo día, al construir las "eras" — un parche
            # no renovable ya NO se queda en cero, se rellena a su capacidad
            # inicial en la misma línea que lo vacía (`_extraer_no_renovable_
            # con_costo`). Eso hace que `_no_renovables_restantes <= 0` sea, en
            # la práctica, un estado que ya no se puede alcanzar — el disparador
            # había quedado inerte sin que nadie lo notara hasta ahora.
            #
            # Reemplazo: la vía agente-a-agente se activa cuando el sistema ya
            # dio, en promedio, una vuelta completa de agotamiento-relleno por
            # todos los parches no renovables — `_promedio_nivel_no_renovable
            # >= 1.0` (la misma variable que ya dispara el reinicio de precios,
            # calculada una vez por tick en MaslowModel.step()). Es un umbral
            # simple, no un pulso: como el nivel nunca baja, una vez cruzado
            # queda cruzado para siempre — no hace falta detectar el instante
            # exacto (ese cuidado sí aplica al reinicio de precio, que si debe
            # dispararse una sola vez por cruce, ver el bloque en step()).
            # ==============================================================
            # 20260721 FIX-W (interruptor de transmutación): si el switch está
            # apagado, NUNCA se usa la vía-agente para Security; si está
            # encendido, solo una vez que el sistema completó su primera
            # vuelta de era (arriba).
            if self.age < (12 * 365) and getattr(self.model, 'exigencia_cascada_menores', False):
                self._candidatos_menor_con_parches(destinos, "Security")  # 20261207: la exigencia no pasa por el mercado
            elif getattr(self.model, 'transmutation_switch', True):
                if getattr(self.model, '_promedio_nivel_no_renovable', 0.0) >= 1.0:
                    # Cascada para menores (20260813) — respeta el mismo
                    # candado de arriba (transmutation_switch +
                    # _promedio_nivel_no_renovable), solo decide a quién
                    # preferir DENTRO de quienes ya son elegibles.
                    if self.age < (12 * 365):
                        self._candidatos_menor_con_parches(destinos, "Security")
                    else:
                        for agente in self.model.get_agentes_vivos():
                            # 20261004: vendedor = quien tiene Security vendible.
                            if agente.unique_id != self.unique_id and agente._security_vendible() > 0:
                                destinos.append(("agente", agente))

        elif tipo_satisfactor in ["Social", "Esteem"]:
            if self.age < (12 * 365):
                destinos.extend(self._generar_candidatos_menor(tipo_satisfactor))
            else:
                for agente in self.model.get_agentes_vivos():
                    if agente.unique_id != self.unique_id:
                        destinos.append(("agente", agente))

        return destinos

    def _evaluar_destino(self, destino, tipo_satisfactor):
        """
        Evalúa un destino según la relación beneficio/costo.

        🆕 MODIFICACIÓN 2026-02-16: SOPORTE PARA EVALUAR AGENTES COMO FUENTES DE ENERGÍA/SEGURIDAD
        CAMBIO: Añadir lógica para calcular beneficio cuando el destino es un agente
                y la necesidad es Energy o Security.
        MOTIVO: Permitir que los agentes comparen objetivamente entre parches y agentes
                como fuentes de recursos, eligiendo el más conveniente.

        Args:
            destino: tuple o agente
            tipo_satisfactor: tipo de necesidad a satisfacer

        Returns:
            float: Valor de conveniencia (beneficio/costo)
        """
        tipo_destino = destino[0] if isinstance(destino, tuple) else "agente"

        # Calcular distancia
        if tipo_destino == "parche":
            # 20260810: la tupla "parche" ahora siempre trae un 4º elemento,
            # el nivel de "paquete" (0 = gratis 1:1 de siempre; k>0 = paga k
            # de Energy, recibe hasta k! del renovable — ver _ejecutar_
            # busqueda). Los parches de Security siempre vienen con nivel 0.
            _, posicion, recurso_disponible, nivel_paquete = destino
            distancia = chebyshev_distance(self.pos, posicion)
        else:
            agente_destino = destino[1] if isinstance(destino, tuple) else destino
            distancia = chebyshev_distance(self.pos, agente_destino.pos)

        if distancia == 0:
            distancia = 0.1  # Evitar división por cero

        # Calcular costo de movimiento
        costo_movimiento = distancia * self._paso()
        _total_energia = None  # 20261011: energía total del destino (solo Security con ELECCION_COSTO_TOTAL)

        # Calcular beneficio esperado según tipo de destino y necesidad
        if tipo_destino == "parche":
            # Beneficio de parche
            if tipo_satisfactor in ["Energy", "Security"]:
                if nivel_paquete == 0:
                    if tipo_satisfactor == "Security":
                        # 20261004 (decidido con el usuario): el comprador evalúa
                        # el parche no renovable con el costo de extracción de la
                        # era ACTUAL de ese parche (nivel 0 = gratis; nivel k =
                        # 10**k por unidad, extracción parcial). Antes lo
                        # evaluaba como gratis siempre.
                        beneficio = self._unidades_security_parche(posicion, recurso_disponible)
                        if self.model.eleccion_costo_total:
                            _total_energia = (beneficio * self.model.costo_unidad_parche(posicion) + costo_movimiento
                                              + self.model.disminucion
                                              + (self._costo_oportunidad(False) if self.model.mercado_recargo else 0.0))
                    else:
                        # 20261010: unidades extraíbles (sin el piso) × energía por unidad de MI nivel tecnológico
                        # 20261127: con la tecnología que puede pagar, menos su costo en Seguridad pasado a Energía (peso 0.08·κ)
                        _t = self._T_usable()
                        beneficio = (self._unidades_renovable_necesarias(recurso_disponible - self.model._piso_renovable) * _t
                                     - (_t - 1.0) * 0.08 * self.model.escala_consumo_piramide)
                else:
                    # 20260810 (decidido con el usuario — "paquetes" de
                    # renovables, ley de rendimientos acelerados de Kurzweil:
                    # ver nota completa en _ejecutar_busqueda). Beneficio NETO
                    # en Energy: lo que entrega el paquete (topado por lo que
                    # el parche tenga de verdad) menos lo que cuesta pagarlo.
                    # Puede salir negativo — un nivel que el parche no puede
                    # cubrir de sobra no debe verse atractivo frente al gratis.
                    #
                    # 🐛 CORRECCIÓN (encontrada por el usuario): faltaba
                    # verificar que el agente REALMENTE tenga esa energía para
                    # pagar — antes esto evaluaba el paquete como si el costo
                    # siempre fuera pagable, igual de "abstracto" para un
                    # agente con superávit que para uno casi sin energía.
                    # `_extraer_renovable` (la ejecución real) SÍ rechaza la
                    # extracción si `self.recursos < costo_energia` — sin este
                    # ajuste, un agente pobre podía "elegir" un paquete caro,
                    # gastar el viaje entero, y llegar a que la extracción
                    # fallara. Mismo criterio que ya usa Security al comprarle
                    # a un parche o a otro agente: acotar por lo que el agente
                    # de verdad tiene, no por el rendimiento nominal solo.
                    _costo_energia_paquete = nivel_paquete
                    if self.recursos < _costo_energia_paquete:
                        beneficio = -float('inf')  # no le alcanza — nunca se elige
                    else:
                        _rendimiento_nominal = factorial(nivel_paquete)
                        beneficio = min(_rendimiento_nominal, recurso_disponible) - _costo_energia_paquete
            else:
                beneficio = 0

        else:  # tipo_destino == "agente"
            agente_destino = destino[1] if isinstance(destino, tuple) else destino

            # ======================================================================
            # 🆕 MODIFICACIÓN 2026-02-16: CALCULAR BENEFICIO PARA AGENTES
            # ======================================================================
            if tipo_satisfactor == "Energy":
                # Beneficio esperado de interactuar con agente para obtener energía
                # Estimación conservadora: 50% del excedente del donador
                excedente = max(0, agente_destino.recursos - agente_destino.umbral_energia_personal)
                beneficio = min(self.model.energiaminima, excedente * 0.5)

            elif tipo_satisfactor == "Security":
                # 20260810 (decidido con el usuario — Task "evaluación del
                # comprador usa FIX-Z (b)"): beneficio REAL, con el precio
                # propio del vendedor (ver _ajustar_precio_venta), no el
                # estimado genérico del excedente que había antes. Cuánto
                # puedo pagar (acotado por mi propio superávit de Energy,
                # igual que antes) × cuánta Security me da esa Energy al
                # precio que este vendedor sostiene ahora mismo.
                precio_vendedor = getattr(agente_destino, 'precio_propio', None)
                if not precio_vendedor or precio_vendedor <= 0:
                    precio_vendedor = getattr(self.model, '_costo_sistema', 1.0)
                # 20261006: el precio efectivo nunca baja del costo del sistema vigente
                precio_vendedor = max(precio_vendedor, getattr(self.model, '_costo_sistema', 0.0))
                energia_estimada_a_pagar = self._presupuesto_energia_compra()
                # 20261002: el precio es ENERGÍA por unidad de Security, así
                # que la Security que da esa Energy es energía ÷ precio (antes
                # se multiplicaba: un precio más alto daba MÁS Security), y no
                # puede exceder lo que el vendedor tiene de sobra.
                # 20261004: "de sobra" = Security vendible (excedente sobre su
                # umbral personal; toda si KillSwitch está activo).
                _security_disponible_dest = agente_destino._security_vendible()
                if self.age < (12 * 365):
                    # 20261005: un menor no compra: su beneficio es el REGALO que el
                    # candidato le daría (no depende de la energía del menor).
                    beneficio = min(self._factor_vinculo(agente_destino) * self.model.energiaminima,
                                    agente_destino._security_vendible(), self._security_requerida())
                    if self.model.eleccion_costo_total:
                        _total_energia = costo_movimiento + self.model.disminucion  # regalo: sin precio
                else:
                    _cond = self._condiciones_compra(agente_destino)  # 20261010: piso marginal y techo del comprador
                    beneficio = float(_cond[1])
                    if self.model.eleccion_costo_total:
                        _total_energia = _cond[2] + costo_movimiento + self.model.disminucion
                # El costo de movimiento ya entra en la conveniencia final
                # (beneficio ÷ costo_movimiento, más abajo) — no se resta el
                # precio aparte para no contarlo dos veces: un precio malo ya
                # se refleja aquí como menos Security por la misma Energy.

                # 20260808 (decidido con el usuario): igual que Social y Esteem,
                # priorizar familiares y amigos como fuente de la transmutación
                # Security↔Energy — antes esta rama no tenía ningún multiplicador.
                # 20260817 (petición del usuario -- unificación §2.8, ver
                # interact()): se reordena para revisar primero el vínculo
                # MÁS fuerte (padre/hijo), y se agrega el nivel de hermanos
                # (1.75x, intermedio entre amigos 1.5x y padre/hijo 2.0x) —
                # antes no existía, un hermano contaba igual que un
                # desconocido. Hermanos se detecta por mismo `.parent` (no
                # por `self.hermanos`, lista que no se llena en ningún lado
                # activo del código -- era solo para un emparejamiento de
                # "hermanos" entre fundadores sin hijos, retirado el
                # 2026-02-16).
                if _es_padre_hijo(self, agente_destino):  # 20261128
                    beneficio *= self._mult_vinculo(agente_destino, 2.0)
                elif agente_destino in self.children or self in agente_destino.children:
                    beneficio *= self._mult_vinculo(agente_destino, 2.0)
                elif _son_hermanos(self, agente_destino):  # 20261128
                    beneficio *= self._mult_vinculo(agente_destino, 1.75)
                elif agente_destino in self.amigos:
                    beneficio *= self._mult_vinculo(agente_destino, 1.5)
                else:
                    beneficio *= self._mult_vinculo(agente_destino, 1.0)

            elif tipo_satisfactor in ("Social", "Esteem"):
                # 20261128 (decisión del usuario): lo que la MEMORIA espera de esta persona (reciprocidad), más el bono
                # por regalarle lo que le sobra y ella necesita. Sustituye los beneficios fijos de 5 (Social) y 10
                # (Estima), los multiplicadores por parentesco y el descuento a la mitad para desconocidos.
                beneficio = self._beneficio_social_esperado(agente_destino, tipo_satisfactor)

            else:
                beneficio = 0
            # ======================================================================

        # 20261201: anticipación de lo que la celda de destino suma o quita por los agentes que ya están ahí
        if getattr(self.model, 'destino_anticipa_celda', False) and beneficio not in (float('inf'), -float('inf')):
            beneficio = self._anticipar_celda(destino, tipo_destino, tipo_satisfactor, beneficio)

        # Calcular conveniencia (beneficio / costo)
        if _total_energia is not None:
            # 20261011: unidades por energía total gastada; el factor mínimo desempata por distancia, sin azar
            conveniencia = beneficio / max(_total_energia, 1e-12) * (1.0 - 1e-9 * distancia)
        elif beneficio == 0 and tipo_satisfactor in ("Social", "Esteem"):
            conveniencia = -1e-9 * costo_movimiento  # 20261128: sin nada que esperar, desempata la cercanía
        else:
            conveniencia = beneficio / (costo_movimiento + 0.1)

        self._ult_beneficio_eval = beneficio   # 20261127: beneficio absoluto para la etapa 2 (punto 3 del Listado)
        return conveniencia

    def _anticipar_celda(self, destino, tipo_destino, tipo_satisfactor, beneficio):
        """
        20261201 (DESTINO_ANTICIPA_CELDA). El agente ve cuántos agentes vivos hay HOY en la celda de destino (n, sin
        contarse) y ajusta el beneficio esperado con los dos mecanismos que dependen de eso:
        (a) Extracción cooperativa (si está activa), solo en parches de Energía o Seguridad sin "paquete": cada uno de
            esos n que extraiga hoy le daría una vez más su extracción base, sin costo, hasta lo que quede en el
            parche (misma regla que _liquidar_extraccion_cooperativa). Se supone que los n extraen.
        (b) Hacinamiento (si quita satisfactores): con n+1 en la celda, x = 1 - 1/(n+1) y un día ahí le quita
            x·MULT veces su consumo diario de Seguridad y de Social. Se descuenta en las unidades de lo que busca:
            Seguridad si busca Seguridad, Social si busca Social; si busca Energía, ambas pérdidas pasadas a Energía
            con los mismos pesos de la pirámide que ya usa el costo de la tecnología (0.08·κ y 0.06·κ).
        Solo lee; no usa azar.
        """
        m = self.model
        pos = destino[1] if tipo_destino == "parche" else (destino[1].pos if isinstance(destino, tuple) else destino.pos)
        if pos is None:
            return beneficio
        n = sum(1 for a in m.grid.get_cell_list_contents([pos]) if a is not self and getattr(a, 'is_alive', False))
        if n <= 0:
            return beneficio
        esc = getattr(m, 'escala_consumo_piramide', 1.0)
        # (a) extracción cooperativa
        if (tipo_destino == "parche" and getattr(m, 'extraccion_cooperativa', False) and tipo_satisfactor in ("Energy", "Security")
                and destino[3] == 0 and beneficio > 0):
            recurso = destino[2]
            if tipo_satisfactor == "Energy":
                _t = self._T_usable()
                base = self._unidades_renovable_necesarias(recurso - m._piso_renovable)
                sobra = max(0.0, recurso - m._piso_renovable - base)
                beneficio += min(n * base, sobra) * _t
            else:
                base = beneficio  # unidades de Seguridad que extraería él solo
                beneficio += float(int(min(n * base, max(0.0, recurso - base)) + 1e-9))
        # (b) hacinamiento
        if getattr(m, 'densidad_penaliza_satisfactores', False):
            if getattr(m, 'densidad_modo', 'relativo') == 'mismo_parche':
                x = 1.0 - 1.0 / (n + 1)
            else:
                x = 0.0  # el modo relativo depende de la densidad en un radio, no de la celda: no se anticipa
            if x > 0:
                _m = self.metabolismo if getattr(m, 'metabolismo_crece', False) else m.disminucion
                if getattr(m, 'factor_edad_consumo', False):
                    _m *= factor_edad_consumo(self.age)
                k = x * m.densidad_penalizacion_mult
                p_seg, p_soc = k * 0.08 * esc * _m, k * 0.06 * esc * _m
                if tipo_satisfactor == "Security":
                    beneficio -= p_seg
                elif tipo_satisfactor == "Social":
                    beneficio -= p_soc
                elif tipo_satisfactor == "Energy":
                    beneficio -= p_seg * 0.08 * esc + p_soc * 0.06 * esc
        return beneficio

    def _celdas_trayecto_completo(self, origen, destino):
        """
        FIX-Z (b) — celdas del trayecto entre origen y destino, para la
        evaluación detallada. CORREGIDO el 20260810 tras consultar tres
        sesiones sobre el método de muestreo: dos de tres (la última y la
        antepenúltima/primera) confirman que el diseño final NO muestrea una
        fracción del trayecto — evalúa la ruta COMPLETA, celda por celda. Lo
        que se limita es a CUÁNTOS candidatos se les aplica este análisis
        (`RUTAS_A_EVALUAR`), no cuántas celdas se miran dentro de una ruta
        — son dos cosas distintas (amplitud de búsqueda vs. resolución de un
        camino) y una sesión advirtió explícitamente contra acoplarlas.
        (Versión anterior de este mismo cambio, implementada y luego
        corregida en el momento: usaba `n = RUTAS_A_EVALUAR` para muestrear
        solo n celdas cerca del origen y n cerca del destino — quedó mal por
        las razones de arriba, corregida antes de validar nada con datos.)

        Tope de CÓMPUTO (no de modelado): datos medidos en otra sesión
        muestran trayectos típicos de 1-3 celdas, pero el grid permite
        trayectos más largos — se limita a 15 celdas como salvaguarda de
        rendimiento, no como parámetro que deba justificarse en la tesis.
        """
        dx = destino[0] - origen[0]
        dy = destino[1] - origen[1]
        dist = max(abs(dx), abs(dy))
        if dist <= 1:
            return []
        TOPE_COMPUTO_CELDAS = 15
        pasos = min(int(dist) - 1, TOPE_COMPUTO_CELDAS)
        celdas = []
        vistas = set()
        for paso in range(1, pasos + 1):
            t = paso / dist
            x = int(round(origen[0] + dx * t))
            y = int(round(origen[1] + dy * t))
            if (x, y) not in vistas:
                vistas.add((x, y))
                celdas.append((x, y))
        return celdas

    def _evaluar_trayecto_completo(self, destino, tipo_satisfactor, beneficio_base, beneficio_abs=0.0):
        """
        FIX-Z (b) — evaluación DETALLADA del trayecto, solo para los mejores
        `RUTAS_A_EVALUAR` candidatos de la etapa barata (ver
        `_seleccionar_mejor_destino`). Operacionalización de racionalidad
        limitada (Simon): evaluación exhaustiva sobre pocos candidatos
        preseleccionados, no sobre todo el espacio — registrado para la
        tesis en el changelog.

        ALCANCE (decisión de Claude Code, documentada — no verificada contra
        ninguna sesión con la misma precisión que el resto): suma lo
        disponible en las celdas del trayecto para Energy (parches
        renovables) y Security (parches no renovables) — los dos con un
        valor físico de parche claro y sin ambigüedad. NO incluye una
        estimación de Social/Esteem por agentes presentes en el trayecto —
        ninguna de las tres sesiones consultadas dejó una fórmula verificable
        para eso (solo "se suma sin ponderación, signo positivo, de Esteem a
        Energy"), y no se quiso inventar una sin confirmar. Pendiente de
        refinar si hace falta.

        Costo: vectorial completo del trayecto — la distancia total,
        multiplicada por el costo de movimiento en los 4 satisfactores
        (mismos coeficientes que el costo de movimiento normal: Energy
        100%, Security 8%, Social 6%, Esteem 4%).
        """
        # 🐛 CORRECCIÓN DE BUG (encontrada en el smoke test 20260810): los
        # candidatos-agente TAMBIÉN vienen envueltos en tupla, `("agente",
        # agente)` — no solo los parches, `("parche", posicion, recurso)`.
        # "es tupla" no distingue parche de agente; hay que mirar el primer
        # elemento (la etiqueta). Mismo patrón que ya usa `_evaluar_destino`.
        if isinstance(destino, tuple) and destino[0] == "parche":
            posicion_destino = destino[1]
        else:
            _agente_destino = destino[1] if isinstance(destino, tuple) else destino
            posicion_destino = _agente_destino.pos
        if tipo_satisfactor == "Security" and getattr(self.model, 'eleccion_costo_total', False):
            # 20261011: la elección de seguridad es por unidades por energía total; el trayecto no suma recursos
            return beneficio_base
        celdas = self._celdas_trayecto_completo(self.pos, posicion_destino)

        # 20261127 (decisión del usuario, punto 3 del Listado): todo en EQUIVALENTES DE ENERGÍA. Cada cantidad se
        # multiplica por su peso en la pirámide (Energía 1, Seguridad 0.08·κ, Social 0.06·κ, Estima 0.04·κ; con κ = 10,
        # 5:4:3:2 respecto de la Energía): "multiplicar la cantidad de cada satisfactor utilizando las proporciones de la
        # pirámide, así todo quedaría en unidades de energía". La etapa 2 es una ganancia neta: lo que obtiene en el
        # destino + lo que hay en el camino - lo que gasta caminando. Antes sumaba la calificación de la etapa 1 (un
        # cociente sin unidades) con unidades de recursos y costos de los cuatro satisfactores.
        k = self.model.escala_consumo_piramide
        w = {"Energy": 1.0, "Security": 0.08 * k, "Social": 0.06 * k, "Esteem": 0.04 * k}
        beneficio_trayecto = 0.0
        for celda in celdas:
            beneficio_trayecto += w["Energy"] * self.model.recursos_renovables.get(celda, 0.0)
            beneficio_trayecto += w["Security"] * self.model.recursos_no_renovables.get(celda, 0.0)

        distancia_total = chebyshev_distance(self.pos, posicion_destino)
        costo_movimiento_total = distancia_total * self._paso()
        if getattr(self.model, 'costo_movimiento_vectorial', False):
            costo_vectorial = costo_movimiento_total * (w["Energy"] + w["Security"] * 0.08 * k
                                                        + w["Social"] * 0.06 * k + w["Esteem"] * 0.04 * k)
        else:
            costo_vectorial = costo_movimiento_total * w["Energy"]  # 20261128: caminar solo gasta Energía

        return w.get(tipo_satisfactor, 1.0) * beneficio_abs + beneficio_trayecto - costo_vectorial

    def _seleccionar_mejor_destino(self, destinos, tipo_satisfactor):
        """
        Selecciona el destino con mayor valor de conveniencia.

        Args:
            destinos: lista de destinos candidatos
            tipo_satisfactor: tipo de necesidad

        Returns:
            mejor_destino: el destino seleccionado o None
        """
        if not destinos:
            return None

        # ======================================================================
        # 20260810 FIX-Z (b) — evaluación en dos etapas (HANDOFF_pendientes_
        # 20260729.md §4.2, nunca codificado hasta esta fecha; consolidado con
        # lo reportado por tres sesiones consultadas por el usuario).
        # Etapa 1 (barata): TODOS los candidatos, solo beneficio/costo del
        # destino final — es lo que ya hacía esta función antes de este
        # cambio, sin tocar `_evaluar_destino`.
        # Etapa 2 (detallada): solo los mejores `RUTAS_A_EVALUAR` candidatos
        # de la etapa 1 se evalúan con el trayecto completo (ver
        # `_evaluar_trayecto_completo`) — evaluación exhaustiva sobre pocos
        # candidatos preseleccionados, no sobre todo el espacio (operacio-
        # nalización de racionalidad limitada, Simon — registrado para la
        # tesis en el changelog).
        # ======================================================================
        _puntuados_etapa1 = []
        _beneficio_abs = {}
        for d in destinos:
            self._ult_beneficio_eval = 0.0
            _c = self._evaluar_destino(d, tipo_satisfactor)
            _puntuados_etapa1.append((d, _c))
            _beneficio_abs[id(d)] = self._ult_beneficio_eval
        _puntuados_etapa1.sort(key=lambda par: par[1], reverse=True)

        _n_finalistas = max(1, getattr(self.model, 'rutas_a_evaluar', 3))
        _finalistas = _puntuados_etapa1[:_n_finalistas]

        mejor_conveniencia = -float('inf')
        mejor_destino = None
        for _destino, _beneficio_base in _finalistas:
            _conveniencia_final = self._evaluar_trayecto_completo(_destino, tipo_satisfactor, _beneficio_base,
                                                                  _beneficio_abs.get(id(_destino), 0.0))
            if _conveniencia_final > mejor_conveniencia:
                mejor_conveniencia = _conveniencia_final
                mejor_destino = _destino
        if mejor_destino is None and _puntuados_etapa1:
            # defensivo: no debería pasar (siempre hay al menos un finalista),
            # pero evita perder la selección si algo falla en la etapa 2.
            mejor_destino = _puntuados_etapa1[0][0]
        # 20261005 (hallazgo al volver enteras las cantidades): si NINGÚN destino da
        # al menos una unidad de seguridad (conveniencia <= 0), no se elige
        # ninguno. Antes se elegía el primero igual, y el agente se quedaba
        # persiguiendo para siempre un parche que no podía pagar (el destino
        # persiste mientras el parche tenga recurso), sin volver a evaluar.
        if tipo_satisfactor == "Security" and mejor_conveniencia <= 0:
            mejor_destino = None

        # ======================================================================
        # 20260810 (decidido con el usuario): ajuste del precio de venta de
        # cada vendedor de Security evaluado en esta ronda — sube si ganó,
        # baja si no fue elegido (ver _ajustar_precio_venta). Se hace aquí,
        # justo después de decidir el ganador, porque es el único punto que
        # ve a TODOS los candidatos Y sabe cuál ganó.
        # ======================================================================
        if tipo_satisfactor == "Security":
            # 🐛 CORRECCIÓN DE BUG (smoke test 20260810): los candidatos-agente
            # también son tuplas (`("agente", agente)`) — "no es tupla" nunca
            # era cierto para ellos, así que este bucle nunca corría. Hay que
            # mirar la etiqueta (destino[0] == "agente"), no si es tupla.
            # 20261005 (hallazgo del diagnóstico, avisado al usuario): el 92-99.8%
            # de las selecciones de un vendedor las hacían MENORES de 12 años con
            # sus familiares (cascada de menores), y en interact() un menor con
            # padre vivo sale sin transar (el Security de menores va por regalo).
            # Esas selecciones inflaban el precio de los padres (hasta 1e5-5e6)
            # sin que pudiera haber compra. Ahora el precio solo se ajusta
            # cuando quien elige PUEDE transar (misma condición que interact()).
            # 20261006 (petición del usuario): se ajusta el precio de TODOS los
            # candidatos-agente evaluados (se revierte "solo los 3 finalistas" del
            # 5 oct): el elegido sube, los demás bajan. Solo cuando quien evalúa
            # puede comprar (12 años o más).
            if self._puede_transar():
                for _destino in destinos:
                    if isinstance(_destino, tuple) and _destino[0] == "agente":
                        _agente_vendedor = _destino[1]
                        _gano = (_destino is mejor_destino)
                        _agente_vendedor._ajustar_precio_venta(_gano)

        # 20260719 FIX-S5b (diagnóstico destino Security parche-vs-agente):
        # solo medición, no altera la selección. Cuenta, cuando la necesidad es
        # Security, si el destino ganador fue un parche no renovable o un agente.
        if tipo_satisfactor == "Security":
            _dbg = getattr(self.model, '_dbg_nren', None)
            if _dbg is not None and mejor_destino is not None:
                # 🐛 CORRECCIÓN DE BUG PREEXISTENTE (encontrada 20260810, no
                # introducida por los cambios de hoy): "es tupla" nunca
                # distinguió parche de agente — los candidatos-agente TAMBIÉN
                # son tuplas (`("agente", agente)`). Este contador llevaba
                # desde el 19 de julio contando mal (todo como "dest_parche").
                if isinstance(mejor_destino, tuple) and mejor_destino[0] == "parche":
                    _dbg['dest_parche'] = _dbg.get('dest_parche', 0) + 1
                else:
                    _dbg['dest_agente'] = _dbg.get('dest_agente', 0) + 1
            if _dbg is not None and mejor_destino is None and destinos == []:
                _dbg['sin_destino'] = _dbg.get('sin_destino', 0) + 1

        return mejor_destino

    def _extraer_renovable(self, posicion, nivel_paquete=0):
        """
        Extrae de un parche renovable (Energy). Reemplaza la versión anterior
        del mismo día (pérdida de eficiencia continua) — REVERTIDA por
        petición del usuario: iba en la dirección contraria a la que quería.

        Nivel 0 (siempre disponible): gratis, 1:1, exactamente como antes de
        hoy — sin costo, tope de `energiaminima` por intento.

        Nivel k > 0 — "paquetes" por inversión de energía (20260810, decidido
        con el usuario tras varias vueltas de diseño; análogo, para
        renovables, al costo creciente por "eras" de los no renovables, pero
        en la dirección de la RECOMPENSA en vez del castigo — la idea del
        usuario fue "mejoramiento de técnicas agropecuarias": los canales de
        crecida del Nilo aumentaron la cosecha en temporada; la presa de
        Asuán después permitió cosechar TODO el año, no solo un poco más de
        lo mismo — cada tecnología nueva es más veces mejor que la anterior,
        no solo "más grande".

        Fundamento matemático — LEY DE RENDIMIENTOS ACELERADOS (Kurzweil):
        Kurzweil, R. (2001), "The Law of Accelerating Returns"; retomado en
        Kurzweil, R. (2005), "The Singularity Is Near", Viking. LA LEY NO ES
        UNA FÓRMULA ÚNICA (Kurzweil la ajusta de forma distinta según el
        texto, siempre sobre datos empíricos de cómputo) — lo que se toma
        aquí es su contenido matemático: no es que el valor crezca
        exponencial con una tasa FIJA (eso sería `base^k`, con una base
        arbitraria — la primera versión de esta idea usaba 2 y 3, el usuario
        pidió quitar los números inventados) — es que la TASA DE CRECIMIENTO
        misma se acelera. Se operacionalizó sin ninguna constante elegida a
        mano, usando solo `k` (el número de "eras" que el sistema completo
        de no renovables ya cruzó — ver `_ultimo_piso_nivel_no_renovable` en
        MaslowModel.step()):
            costo(k)       = k        (aritmético — sin base)
            rendimiento(k) = k!       (factorial — el multiplicador entre un
                                        nivel y el siguiente, k+1, también
                                        crece; no hay una tasa fija)
        El retorno neto es `k!/k = (k-1)!` — mejora en cada nivel sin que se
        haya elegido ningún número: sale solo de dividir las dos fórmulas.

        Sin techo puesto a mano en ninguna dirección — ni el rendimiento ni
        el costo tienen un límite superior en la fórmula. Lo que sí limita
        la extracción real: el parche solo tiene lo que tiene (`min(k!,
        recurso_disponible)`), y el agente solo puede pagar lo que tiene
        ahorrado (si no le alcanza, no extrae — sin deuda, sin descuento
        parcial, mismo criterio que ya usa la extracción de no renovables).

        NOTA PARA LA TESIS (petición explícita del usuario, 20260810): esta
        sección necesita cita completa a Kurzweil y suficiente contexto sobre
        la ley de rendimientos acelerados al redactarse — dejarlo registrado
        aquí y en cambelog_maslow_v3.md para no perderlo.

        Devuelve True si extrajo algo, False si no había recurso o no le
        alcanzaba la energía para pagar el paquete.
        """
        recurso_disponible = self.model.recursos_renovables.get(posicion, 0)
        if recurso_disponible <= 0:
            self.model._diag['ren_fallos'] += 1  # 20261014: diagnóstico (solo lectura)
            return False

        if nivel_paquete == 0:
            # 20261008 (decidido con el usuario): la extracción de renovables es en UNIDADES ENTERAS
            consumo = self._unidades_renovable_necesarias(recurso_disponible - self.model._piso_renovable)  # 20261011: por unidad
            if consumo <= 0:
                self.model._diag['ren_fallos'] += 1  # 20261014: el parche no tenía una unidad extraíble
                return False
            _T = self._T_usable()  # 20261127: la tecnología que puede pagar con Seguridad (punto 4, opción c)
            if _T > 1.0:
                _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
                self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - (_T - 1.0))
                self._anotar_salida_seg('tecnologia', _seg_antes)
                self.model._seguridad_por_tecnologia = getattr(self.model, '_seguridad_por_tecnologia', 0.0) + (_T - 1.0)
            self._t_ultimo = _T
            self.recursos += consumo * _T
            self.energy_extraida += consumo * _T
            self.ult_extraccion = consumo * _T  # 20261011: base del costo de oportunidad
            self.model.recursos_renovables[posicion] -= consumo
            self.model._X_ren_tick += consumo
            self.model._diag['ren_ev'] += 1            # 20261014: diagnóstico (solo lectura)
            self.model._diag['ren_unid'] += consumo
            self.model._ren_parches_dia.add(posicion)
            self.model._trab_dia["R"].add(self.unique_id)  # 20261209: día de trabajo en energía
            self.model._flujo['energia_renov'] += consumo * _T
            self.model._registrar_extraccion_tick('R', posicion, self, consumo)  # 20261008: cooperativa
            return True

        costo_energia = nivel_paquete
        if self.recursos < costo_energia:
            return False
        rendimiento_nominal = factorial(nivel_paquete)
        consumo = float(int(min(rendimiento_nominal, recurso_disponible) + 1e-9))  # 20261008: unidades enteras
        if consumo <= 0:
            return False
        self.recursos -= costo_energia
        self.recursos += consumo
        self.energy_extraida += consumo
        self.model.recursos_renovables[posicion] -= consumo
        self.model._registrar_extraccion_tick('R', posicion, self, consumo)  # 20261008: cooperativa
        return True

    def _extraer_no_renovable_con_costo(self, posicion, consumo):
        """
        20260810 (decidido con el usuario): costo de extracción creciente por
        "eras" en un parche no renovable. Cada parche tiene su propio nivel
        (empieza en 0); el costo de extraer es `10^nivel` por unidad de
        Security, más el costo fijo de transacción `disminucion` que existía
        en el NetLogo original y nunca se tradujo a Python (`energy -
        disminucion` en `buscar-security`) — los dos se SUMAN, no se
        reemplazan. Se paga en Energy y se pierde (no se convierte en nada),
        pero se registra en `cambios_energia` con un destino sintético, para
        poder contarlo después.

        Cuando el parche llega a 0, se rellena a su capacidad inicial
        (`capacidad_inicial_no_renovable`, capturada al repartir en
        `initialize_resources`) y su nivel sube en 1 — la siguiente "vuelta"
        cuesta 10 veces más. Sin tope (decisión explícita del usuario): si el
        agente no tiene suficiente Energy para pagar, simplemente no extrae
        esta vez — no hay descuento parcial ni deuda.

        🐛 CORRECCIÓN 20260810 (encontrada por el usuario): en nivel 0 (el
        parche todavía no ha dado ninguna "vuelta") la extracción debe ser
        COMPLETAMENTE gratis — ni `10^0=1` por unidad ni la comisión
        `disminucion`. El costo empieza a existir cuando el parche cruza su
        PRIMER cambio de era (nivel ≥ 1), no antes. La fórmula `10^nivel`
        para nivel ≥ 1 no cambia.

        Devuelve True si se realizó la extracción (y ya se aplicaron todos
        los efectos: Security ganada, Energy pagada si aplica, parche
        descontado, relleno/nivel si aplica); False si no le alcanzaba la
        Energy.
        """
        nivel = self.model.nivel_no_renovable.get(posicion, 0)
        # 20261005 (decidido con el usuario): el nivel 0 TAMBIÉN cuesta -- 10**0
        # = 1 de energía por unidad (más el gasto fijo `disminucion`); antes era
        # 100% gratis (decisión del 10 ago 2026, que se revierte).
        costo_por_unidad = self.model.costo_unidad_parche(posicion)  # 20261010: 10**nivel o C0·F del parche
        # 20261004 (decidido con el usuario): la extracción puede ser
        # PARCIAL -- si el agente no puede pagar las `consumo` unidades,
        # extrae solo las que su energía alcanza a pagar (antes: todo o
        # nada, y un agente con menos de ~100 de energía en nivel 1 no
        # podía extraer nada). El gasto fijo `disminucion` se paga una vez
        # por extracción. El tope por necesidad solo aplica desde el nivel 1.
        alcanzable = int((self._presupuesto_energia_compra() - self.model.disminucion) / costo_por_unidad + 1e-9)
        tope_necesidad = int(ceil(self._security_requerida() - 1e-9)) if nivel >= 1 else int(consumo + 1e-9)
        consumo = float(min(int(consumo + 1e-9), alcanzable, tope_necesidad))  # unidades ENTERAS
        if consumo <= 0:
            self.model._diag['nr_fallos'] += 1  # 20261014: diagnóstico (solo lectura)
            return False
        costo_energia = consumo * costo_por_unidad + self.model.disminucion

        if self.recursos + 1e-9 < costo_energia:  # tolerancia de redondeo (extracción parcial)
            self.model._diag['nr_fallos'] += 1
            return False

        self.recursos = max(0.0, self.recursos - costo_energia)
        self.satisfactores["Security"] += consumo
        self.security_extraida += consumo
        self.model.recursos_no_renovables[posicion] -= consumo
        self.model._registrar_extraccion_tick('N', posicion, self, consumo)  # 20261008: cooperativa
        self.model._X_nr_tick += consumo                       # 20261010: insumo del factor F
        self.model._trab_dia["N"].add(self.unique_id)          # 20261209: día de trabajo en Seguridad
        self.model._diag['nr_ev'] += 1                         # 20261014: diagnóstico (solo lectura)
        self.model._flujo['energia_pago_nr'] += costo_energia  # 20261010: contador de flujo
        if self.model.factor_emergente:                        # 20261010: adquiere el nivel tecnológico de este parche
            self._adoptar_tec(nivel, self.model._F_parche.get(posicion, 1.0), "extraccion", f"parche_{posicion[0]}_{posicion[1]}")

        registrar_cambio_energia_acumulativo(
            self.model, self.unique_id, "costo_extraccion_no_renovable",
            -costo_energia, self.model.sim_id_actual
        )

        if self.model.recursos_no_renovables[posicion] <= 0:
            capacidad_inicial = self.model.capacidad_inicial_no_renovable.get(posicion, 0.0)
            if capacidad_inicial > 0:
                self.model.recursos_no_renovables[posicion] = capacidad_inicial
                self.model.nivel_no_renovable[posicion] = nivel + 1
                self.model._F_parche[posicion] = self.model._factor_al_rellenar(posicion)  # 20261010/11: factor de su nuevo nivel

        return True

    def _ajustar_precio_venta(self, gano):
        """
        20260810 (decidido con el usuario, varias vueltas de diseño): precio
        de venta PROPIO de cada vendedor de Security — no hay un precio único
        del sistema, cada agente sostiene el suyo.

        Techo/arranque: `precio_promedio_mercado` (promedio de los
        `precio_propio` de todos los vendedores activos ahora mismo). Se usa
        también para inicializar a un vendedor nuevo (primera vez que este
        método corre para él) y para reiniciar a TODOS los vendedores activos
        cuando el promedio de nivel de los parches no renovables cruza un
        entero exacto (cambio de "era" — ver MaslowModel.step()).

        Piso: `excedente_security_propio ÷ excedente_energy_propio` — nunca
        vende por debajo de lo que su propia situación amerita.

        Ajuste: log-espacio + logística, la misma convención que el resto del
        modelo (D=log(razón), magnitud=1/(1+exp(-|D|))-0.5, acotada sola sin
        parámetro nuevo — máximo 50% de cambio por evaluación). Ganó → sube;
        no fue elegido → baja — SIEMPRE en esa dirección, sin importar si ya
        estaba por encima o por debajo del promedio (corrección hecha durante
        la implementación: una versión anterior con `precio×razón` invertía
        la dirección cuando el vendedor ya estaba barato — un vendedor barato
        que ganaba se volvía MÁS barato, al revés de la intención "gana →
        sube, prueba si el mercado aguanta más". Corregido aquí.)
        """
        if getattr(self.model, 'mercado_recargo', False) and getattr(self.model, 'mercado_costo_local', False):
            # 20261011 (decidido con el usuario): recargo de demanda μ = 1 + victorias/evaluaciones. El precio de
            # referencia (por 1 unidad) es μ·(costo marginal de producirla + costo de oportunidad del vendedor).
            self._evals += 1
            if gano:
                self._wins += 1
            self.mu_recargo = 1.0 + self._wins / self._evals
            _c1 = self.model.costo_marginal_global(1)
            if _c1 is None:
                _c1 = getattr(self.model, '_costo_sistema', 1.0)
            self.precio_propio = max(1e-6, self.mu_recargo * (_c1 + self._costo_oportunidad(True)))
            return

        precio_mercado = getattr(self.model, '_precio_promedio_mercado_venta', None)
        if not precio_mercado or precio_mercado <= 0:
            precio_mercado = getattr(self.model, '_costo_sistema', 1.0)

        precio_actual = getattr(self, 'precio_propio', None)
        if not precio_actual or precio_actual <= 0:
            precio_actual = precio_mercado  # primera vez que este vendedor tiene precio

        D = log(max(1e-6, precio_actual) / max(1e-6, precio_mercado))
        magnitud = 1.0 / (1.0 + exp(-abs(D))) - 0.5  # en [0, 0.5), acotada sola

        if gano:
            nuevo_precio = precio_actual * (1.0 + magnitud)
        else:
            nuevo_precio = precio_actual * (1.0 - magnitud)

        # 20261006 (decidido con el usuario): el PISO del precio es el COSTO DEL SISTEMA
        # vigente (costo promedio de los parches, ponderado por lo que les queda a
        # los parches): el vendedor produce al costo del sistema y no vende por
        # debajo de él. Se mueve con el sistema: si el costo sube, el precio sube.
        # Sustituye al piso por excedente propio del agente y al precio del primer
        # cambio de era (4-5 oct): el ajuste por oferta y demanda parte del costo
        # del sistema, no del piso del agente.
        _precio_final = max(nuevo_precio, getattr(self.model, '_costo_sistema', 0.0))

        # 🐛 CORRECCIÓN 20260811 (bug encontrado por el usuario en la prueba
        # N1): el ajuste multiplicativo (hasta ×1.5 por victoria) no tenía
        # techo — un vendedor que gana muchas evaluaciones seguidas (p. ej.
        # el único con Security de sobra en su vecindario) compone ×1.5 una y
        # otra vez sin límite, y a los pocos miles de evaluaciones desborda el
        # float64 (`precio_propio` → inf), lo que después revienta el log()
        # de otro agente al dividir contra ese precio. No es una decisión de
        # diseño nueva — es el mismo tipo de salvaguarda numérica que ya usa
        # el resto del modelo (ver PISO_LOG=1e-3 en las fórmulas de muerte/
        # reproducción): una franja ancha, sin intención de calibrarse, solo
        # para que el float nunca se salga de rango. No topa el comportamiento
        # económico real (1e12 es várias órdenes de magnitud más que
        # cualquier precio con sentido en esta simulación).
        # 20261010: con el factor F los costos superan 1e12 en pocos años; el tope numérico solo se usa sin F
        _tope_precio = 1e300 if getattr(self.model, 'factor_emergente', False) else 1e12
        self.precio_propio = max(1e-6, min(_tope_precio, _precio_final))

    def _extraccion_interaccion_oportunista(self, posicion_destino_final, necesidad_origen=None):
        """
        FIX-Z (a) — extracción e interacción oportunista en ruta. Especificado
        en `HANDOFF_pendientes_20260729.md` §4.2, nunca codificado hasta esta
        fecha. Consolidado el 20260810 con lo reportado por tres sesiones
        distintas consultadas por el usuario (Esteem sin restringir a la red).

        🔁 REDISEÑO 20260810 (decidido con el usuario, segunda vuelta): la
        versión anterior podía hacer DOS cosas en la misma celda (extraer de
        un parche Y ADEMÁS interactuar con un agente presente) y siempre
        forzaba "estima" para cualquier agente encontrado, sin mirar qué
        necesidad traía el agente. Reemplazado por:

        1. Al caer en cada celda del trayecto hacia el destino persistente,
           se intenta UNA sola extracción/intercambio — la primera posible
           de esta lista, en este orden: (a) el satisfactor que originó el
           destino persistente (`necesidad_origen`) — se prueba primero
           porque es lo que el agente más necesita ahora mismo; (b) Energy;
           (c) Security; (d) Social; (e) Esteem — jerarquía clásica para lo
           que sea que sobre. Si el origen coincide con alguno de (b)-(e) no
           se prueba dos veces, ya quedó cubierto en (a).
        2. En cuanto una es posible, se ejecuta y la función termina — no se
           acumulan dos beneficios en la misma celda.
        3. En la SIGUIENTE celda del trayecto (siguiente tick, un paso por
           tick), se vuelve a evaluar la lista completa desde cero — "reinicia
           el ciclo" tal como lo pidió el usuario. Esto ya ocurre solo, porque
           esta función se llama una vez por tick, no hace falta código extra
           para "reiniciar".

        No duplica si la celda actual YA es el destino final (eso lo maneja
        la lógica normal de llegada, en `_ejecutar_busqueda`).

        Respeta FIX-U/TRANSMUTATION_SWITCH: la extracción de un parche no
        renovable siempre es legítima; la vía agente-a-agente de Security
        (restringida por `_generar_destinos_candidatos`) NO se intenta aquí
        — este método nunca inicia una transacción agente-a-agente de
        Security por su cuenta, solo Social/Esteem con quien encuentre.

        Reutiliza exactamente la misma extracción que la búsqueda planeada —
        un parche no cobra distinto por ser hallado de paso: renovables nivel
        0 gratis 1:1 (ver `_extraer_renovable`), no renovables por "eras" (ver
        `_extraer_no_renovable_con_costo`).
        """
        if self.pos == posicion_destino_final:
            return  # ya lo maneja la lógica normal de llegada, no duplicar

        # Orden de prioridad: el que origina el destino persistente primero,
        # luego la jerarquía clásica para lo que quede — sin repetir el que
        # ya se puso primero.
        orden = []
        if necesidad_origen in ("Energy", "Security", "Social", "Esteem"):
            orden.append(necesidad_origen)
        for _tipo in ("Energy", "Security", "Social", "Esteem"):
            if _tipo not in orden:
                orden.append(_tipo)

        for _tipo in orden:
            if _tipo == "Energy":
                # 20260810: solo nivel 0 (gratis, 1:1) en el paso oportunista
                # — los "paquetes" de niveles superiores exigen comparar
                # varias ofertas del mismo parche a propósito (ver
                # _evaluar_destino), y este método actúa sin deliberar, sobre
                # la celda donde el agente ya cayó de paso. Decisión de
                # alcance de Claude Code, no confirmada con el usuario —
                # revisar si se quiere extender.
                _ok_op = self._extraer_renovable(self.pos, 0)
                self.model._diag['ren_ev_op' if _ok_op else 'ren_fallos_op'] += 1  # 20261014: separa lo oportunista
                if _ok_op:
                    self.actuo_este_tick = True
                    self._reg_dbg_oportunista("Energy")
                    self._marcar_oportunista_en_trayecto(necesidad_origen, "Energy")
                    return  # una sola extracción/intercambio por celda

            elif _tipo == "Security":
                recurso_no_renov = self.model.recursos_no_renovables.get(self.pos, 0)
                if recurso_no_renov > 0:
                    consumo = min(self.model.energiaminima, recurso_no_renov)
                    if consumo > 0 and self._extraer_no_renovable_con_costo(self.pos, consumo):
                        self.actuo_este_tick = True
                        self._reg_dbg_oportunista("Security")
                        self._marcar_oportunista_en_trayecto(necesidad_origen, "Security")
                        return

            elif _tipo in ("Social", "Esteem"):
                # 20261128 (decisión del usuario: "social y estima no deben intercambiarse solo por encontrarse en la
                # ruta"): ya no hay encuentros sociales de paso. Sigue al siguiente tipo de la lista (o termina).
                continue

    def _reg_dbg_oportunista(self, tipo):
        """
        20260812 — instrumentación para verificar con datos si la vía
        oportunista (FIX-Z-a) realmente se usa para Social/Esteem, a
        petición del usuario. Solo cuenta, no cambia ningún sorteo.
        """
        if not hasattr(self.model, '_dbg_oportunista'):
            self.model._dbg_oportunista = {"Energy": 0, "Security": 0, "Social": 0, "Esteem": 0}
        self.model._dbg_oportunista[tipo] += 1

    def _marcar_oportunista_en_trayecto(self, necesidad_origen, tipo):
        """
        20260817 -- cuenta, para las columnas Extracciones_Oportunistas/
        Interacciones_Oportunistas de trayectos_ACUMULADO, cuántas veces
        FIX-Z (a) actuó DURANTE el trayecto abierto para `necesidad_origen`
        (el destino persistente que el agente perseguía cuando pasó por
        esta celda -- no necesariamente el mismo `tipo` que se resolvió de
        paso). No-op si no hay trayecto abierto para esa necesidad
        (defensivo).
        """
        contadores = getattr(self, '_trayecto_contadores_oportunistas', {}).get(necesidad_origen)
        if contadores is None:
            return
        clave = 'extracciones' if tipo in ("Energy", "Security") else 'interacciones'
        contadores[clave] += 1

    def _reg_dbg_busqueda(self, necesidad_activa, resultado_tipo):
        """
        20260812 — diagnóstico puntual para investigar por qué la vía normal
        da 0 en Social/Security (a petición del usuario). Cuenta, por
        necesidad, si el agente ya estaba cerca, si llegó tras moverse, si se
        movió sin llegar (el destino se descarta igual — ver FIX-T2/motor de
        búsqueda: `resultado` de _ejecutar_busqueda controla si se suelta el
        destino persistente, y hoy vale True con solo moverse, no solo al
        interactuar), o si no se movió en absoluto.
        """
        if not hasattr(self.model, '_dbg_busqueda'):
            self.model._dbg_busqueda = {}
        d = self.model._dbg_busqueda.setdefault(necesidad_activa,
            {"ya_cerca": 0, "llega_tras_moverse": 0, "se_movio_sin_llegar": 0, "no_se_movio": 0})
        d[resultado_tipo] += 1

    def _reg_dbg_via_normal(self, necesidad_activa):
        """
        20260812 — mismo contador que _reg_dbg_oportunista pero para la vía
        NO oportunista (búsqueda dirigida normal, `_ejecutar_busqueda`), para
        poder comparar cuánto pesa cada vía por tipo de necesidad.
        """
        if not hasattr(self.model, '_dbg_via_normal'):
            self.model._dbg_via_normal = {"Energy": 0, "Security": 0, "Social": 0, "Esteem": 0}
        if necesidad_activa in self.model._dbg_via_normal:
            self.model._dbg_via_normal[necesidad_activa] += 1

    def _ejecutar_busqueda(self, necesidad_activa, destino_elegido):
        """
        Ejecuta la búsqueda hacia el destino elegido.

        🆕 MODIFICACIÓN 2026-02-16: ASEGURAR LLAMADA A INTERACT() PARA SOCIAL/ESTIMA
        CAMBIO:
            - Para necesidades Social/Estima con destino agente, llamar a interact()
              con el tipo de interacción apropiado
            - Para necesidades Energy/Security con destino agente, llamar a interact()
              sin tipo específico (comportamiento original)
        MOTIVO: Garantizar que todas las interacciones con agentes pasen por interact()
                y que los efectos en Estima solo ocurran cuando corresponde.

        🆕 MODIFICACIÓN 2026-02-17: CORRECCIÓN RETORNO EN PARCHE SIN RECURSOS — BUG 4
        CAMBIO:
            - ANTES: cuando el agente llega a un parche y consumo == 0 (parche vaciado
                     por otro agente en el mismo tick), la función retornaba True.
            - AHORA: en ese caso la función retorna False.
        MOTIVO: Varios agentes podían seleccionar el mismo parche en el mismo tick
                (porque _parches_renovables_activos se actualiza al final del step del
                modelo, no durante). El primero en llegar consumía; los siguientes
                llegaban, obtenían consumo = min(energiaminima, 0) = 0, no extraían
                nada, pero retornaban True. Al retornar False, el step() del agente
                activa _move_randomly() como fallback en lugar de terminar sin recursos.
        CAMBIOS PUNTUALES:
            - Línea "# Si ya está cerca, no necesita moverse más / return True"
              → return False
            - Dentro de `if nueva_distancia <= 1.5:`, después del bloque Security,
              se añade `return False` antes de salir del bloque (caso llegó pero consumo==0)

        Args:
            necesidad_activa: tipo de necesidad
            destino_elegido: destino seleccionado

        Returns:
            tuple (accion_tomada, exito): `accion_tomada` (bool) — True si el
            agente hizo algo este tick (se movió o interactuó/extrajo), para
            que step() no le sume además un _move_randomly() encima.
            `exito` (bool) — True SOLO si se completó la búsqueda con
            extracción/interacción efectiva; es lo único que debe soltar el
            destino persistente (FIX-T2). Antes del 20260814 esta función
            devolvía un solo bool y `_motor_busqueda_netlogo` soltaba el
            destino con CUALQUIER movimiento exitoso, no solo con éxito real
            — bug encontrado por el usuario: un agente que solo se acercaba
            (sin llegar) perdía su destino guardado y podía terminar
            reeligiendo otro distinto al siguiente tick, en vez de seguir
            caminando hacia el mismo. Ver `_motor_busqueda_netlogo`.
        """
        if not destino_elegido:
            return False, False

        tipo_destino = destino_elegido[0] if isinstance(destino_elegido, tuple) else "agente"

        if tipo_destino == "parche":
            # Destino es un parche
            _, posicion, _, nivel_paquete = destino_elegido
            distancia_actual = euclidean_distance(self.pos, posicion)

            if distancia_actual <= 1.5:  # En el mismo parche o adyacente
                # Consumir recurso inmediatamente
                if necesidad_activa == "Energy":
                    if self._extraer_renovable(posicion, nivel_paquete):
                        # 20260716 FIX-K6: extracción efectiva → hubo actividad
                        self.actuo_este_tick = True
                        return True, True

                elif necesidad_activa == "Security":
                    recurso_disponible = self.model.recursos_no_renovables.get(posicion, 0)
                    consumo = min(self.model.energiaminima, recurso_disponible)
                    # 20260719 FIX-S5: diagnóstico de extracción de no renovables
                    _dbg = getattr(self.model, '_dbg_nren', None)
                    if _dbg is not None:
                        _dbg['security_llega_parche'] += 1
                        if recurso_disponible <= 0:
                            _dbg['recurso_cero'] += 1
                    if consumo > 0 and self._extraer_no_renovable_con_costo(posicion, consumo):
                        if _dbg is not None:
                            _dbg['extrajo'] += 1
                            _dbg['total_extraido'] += consumo
                        # 20260716 FIX-K6: extracción efectiva → hubo actividad
                        self.actuo_este_tick = True
                        return True, True

                # ======================================================================
                # 🆕 MODIFICACIÓN 2026-02-17: RETORNO False EN PARCHE SIN RECURSOS — BUG 4
                # ANTES: return True  (el agente reportaba éxito aunque consumo == 0)
                # AHORA: accion_tomada=False (el step() activará _move_randomly() como
                # fallback); exito=False, el destino no se suelta aquí — igual quedará
                # invalidado la próxima vez que se consulte (parche sin recurso).
                # ======================================================================
                return False, False

            else:
                # Mover hacia el parche
                movio = self._move_towards_target(posicion)

                # FIX-Z (a): extracción/interacción oportunista en la celda
                # de paso, antes de comprobar si ya llegó al destino final.
                self._extraccion_interaccion_oportunista(posicion, necesidad_activa)

                # Verificar nuevamente después del movimiento
                nueva_distancia = euclidean_distance(self.pos, posicion)
                if nueva_distancia <= 1.5:
                    # Ahora está cerca, consumir (misma lógica que arriba, simplificada)
                    if necesidad_activa == "Energy":
                        if self._extraer_renovable(posicion, nivel_paquete):
                            return True, True

                    elif necesidad_activa == "Security":
                        recurso_disponible = self.model.recursos_no_renovables.get(posicion, 0)
                        consumo = min(self.model.energiaminima, recurso_disponible)
                        if consumo > 0 and self._extraer_no_renovable_con_costo(posicion, consumo):
                            # Registrar contactos
                            agentes_en_celda = self.model.grid.get_cell_list_contents([posicion])
                            for otro_agente in agentes_en_celda:
                                if (otro_agente.is_alive and
                                        otro_agente.unique_id != self.unique_id and
                                        hasattr(otro_agente, 'contactos')):
                                    # 20260716 FIX-K5: retirado (ver arriba)
                                    pass

                            return True, True

                    # ======================================================================
                    # 🆕 MODIFICACIÓN 2026-02-17: RETORNO False TRAS LLEGADA SIN RECURSOS — BUG 4
                    # El agente se movió y llegó al parche (nueva_distancia <= 1.5) pero
                    # consumo == 0 porque otro agente ya lo había vaciado en el mismo tick.
                    # accion_tomada=False (dispara _move_randomly()); exito=False.
                    # ======================================================================
                    return False, False

                # 20260814 (petición del usuario, corrección FIX-T2): todavía
                # en camino, no llegó — accion_tomada=movio (evita el
                # _move_randomly() de step() si sí se movió), pero exito=False
                # SIEMPRE, para que el destino persistente NO se suelte solo
                # por haber dado un paso. Antes: `return movio` (un solo bool)
                # hacía que _motor_busqueda_netlogo soltara el destino con
                # cualquier movimiento exitoso, no solo con éxito real.
                return movio, False

        else:  # tipo_destino == "agente"
            # Destino es otro agente
            agente_destino = destino_elegido[1] if isinstance(destino_elegido, tuple) else destino_elegido
            distancia_actual = euclidean_distance(self.pos, agente_destino.pos)

            # 20261128 (decisión del usuario): todo intercambio entre dos personas ocurre en la MISMA celda (antes
            # bastaba la celda vecina, distancia <= 1.5).
            # 20261128 (decisión del usuario: "Si es para intercambiar estima, puede aplicar en el radio del esquema
            # previo"): para Social y Estima basta la celda vecina (1.5); Energía y Seguridad, la misma celda.
            # 20261128 ("Usemos las vecinas de moore, de con Newman y el que le siga en alcance en vez de los radios"): una
            # sola vecindad para todo intercambio, parámetro VECINDAD_INTERCAMBIO (línea base Moore).
            _vec = getattr(self.model, "vecindad_intercambio", "moore")
            if _en_vecindad(self.pos, agente_destino.pos, _vec):  # Ya está donde puede intercambiar
                # ======================================================================
                # 🆕 MODIFICACIÓN 2026-02-16: INTERACCIÓN CON AGENTE SEGÚN NECESIDAD
                # ======================================================================
                if necesidad_activa in ["Energy", "Security"]:
                    # Interacción para recursos (comportamiento original)
                    self.interact(agente_destino, necesidad_origen=necesidad_activa)
                elif necesidad_activa == "Social":
                    # Interacción social SIN efecto en Estima
                    self.interact(agente_destino, tipo_interaccion="social")
                elif necesidad_activa == "Esteem":
                    # Interacción para estima CON efecto en Estima
                    self.interact(agente_destino, tipo_interaccion="estima")
                self._reg_dbg_via_normal(necesidad_activa)
                self._reg_dbg_busqueda(necesidad_activa, "ya_cerca")

                # 20260716 FIX-L5: se retira el _add_contacto() de aquí.
                # FIX-I5 lo dejó registrando un contacto POR TICK al alcanzar al
                # agente destino, saltándose el control de episodio de FIX-L3.
                # Verificado en el piloto 20260716191523: pese a FIX-L1..L4, la
                # moda seguía en 100 (Ag 60: moda=(52,100)) porque esta ruta
                # nunca pasaba por el barrido del modelo.
                # El contacto lo registra ahora _registrar_contactos_actividad().
                self.actuo_este_tick = True

                return True, True
            else:
                # Mover hacia el agente
                movio = self._move_towards_target(agente_destino.pos)

                # FIX-Z (a): extracción/interacción oportunista en la celda
                # de paso (el destino final aquí es un agente, no un parche;
                # se compara contra su posición al momento de moverse).
                self._extraccion_interaccion_oportunista(agente_destino.pos, necesidad_activa)

                # Verificar nuevamente después del movimiento
                nueva_distancia = euclidean_distance(self.pos, agente_destino.pos)
                if _en_vecindad(self.pos, agente_destino.pos, _vec):  # 20261128
                    # Ahora está cerca, interactuar
                    if necesidad_activa in ["Energy", "Security"]:
                        self.interact(agente_destino, necesidad_origen=necesidad_activa)
                    elif necesidad_activa == "Social":
                        self.interact(agente_destino, tipo_interaccion="social")
                    elif necesidad_activa == "Esteem":
                        self.interact(agente_destino, tipo_interaccion="estima")
                    self._reg_dbg_via_normal(necesidad_activa)
                    self._reg_dbg_busqueda(necesidad_activa, "llega_tras_moverse")

                    # 20260716 FIX-L5: retirado (ver arriba). Solo se marca la
                    # actividad; el registro pasa por el barrido del modelo.
                    self.actuo_este_tick = True
                    return True, True
                self._reg_dbg_busqueda(necesidad_activa, "se_movio_sin_llegar" if movio else "no_se_movio")
                # 20260814 (corrección FIX-T2, petición del usuario): todavía en
                # camino — accion_tomada=movio, exito=False SIEMPRE (ver nota
                # igual más arriba, rama "parche").
                return movio, False

    def _destino_id_para_racha(self, destino):
        """
        20260814 — identidad estable de un destino, solo para medir rachas de
        persistencia (ver _motor_busqueda_netlogo). Un parche se identifica
        por su posición; un agente, por su unique_id — así una tupla
        ("parche", pos, recurso, nivel) recién regenerada con el mismo
        recurso pero un `nivel` distinto sigue contando como "el mismo
        destino" (lo que importa es A DÓNDE va, no el detalle del paquete).
        """
        if destino is None:
            return None
        if isinstance(destino, tuple):
            if destino[0] == "parche":
                return ("parche", destino[1])
            return ("agente", destino[1].unique_id)
        return ("agente", destino.unique_id)

    def _motor_busqueda_netlogo(self):
        """
        Motor de búsqueda principal según la lógica de NetLogo.
        Identifica necesidad activa, evalúa destinos, selecciona el mejor y ejecuta.
        """
        # 1. Identificar necesidad activa (jerarquía estricta)
        self.necesidad_activa = self._identificar_necesidad_activa()

        if not self.necesidad_activa:
            # No hay necesidad activa, comportamiento por defecto
            return False

        n = self.necesidad_activa

        # ==================================================================
        # 20260719 FIX-T2 (persistencia de destino): conservar el destino
        # guardado si sigue siendo válido; reelegir solo si dejó de serlo.
        # Réplica de la lógica NetLogo (buscar-energy):
        #   1) invalidar destino si el recurso se agotó o el agente murió;
        #   2) si no hay destino, elegir uno nuevo;
        #   3) el paso hacia el destino lo da _ejecutar_busqueda (que ya
        #      contempla acercarse y extraer al llegar).
        # ==================================================================
        if not hasattr(self, 'destinos_persistentes'):
            self.destinos_persistentes = {"Energy": None, "Security": None,
                                          "Social": None, "Esteem": None}

        guardado = self.destinos_persistentes.get(n)
        if not self._destino_sigue_valido(guardado, n):
            # 20260817 (petición del usuario -- trayectos_ACUMULADO, HANDOFF
            # §2.10, punto 10 de Tanda 2): si había un trayecto abierto para
            # esta necesidad, se cierra aquí como ABANDONADO -- antes de
            # nulificar `guardado`, para poder registrar la causa. No-op si
            # no había trayecto abierto (defensivo, ver _cerrar_trayecto_
            # acumulado). Los trayectos abandonados se registran a propósito
            # -- son los más informativos, y se pierden si solo se registran
            # llegadas exitosas.
            self._cerrar_trayecto_acumulado(n, completado=False,
                                             causa_abandono=self._causa_invalidacion_destino(guardado, n))
            guardado = None
            self.destinos_persistentes[n] = None

        if guardado is None:
            # 2. Generar destinos candidatos y elegir uno nuevo
            destinos_candidatos = self._generar_destinos_candidatos(n)
            if not destinos_candidatos:
                return False
            guardado = self._seleccionar_mejor_destino(destinos_candidatos, n)
            if not guardado:
                return False
            self.destinos_persistentes[n] = guardado
            # 20260817: abre el registro del trayecto NUEVO -- ver
            # _iniciar_trayecto_acumulado.
            self._iniciar_trayecto_acumulado(n, guardado, len(destinos_candidatos))

        self.destino_elegido = guardado

        # ==================================================================
        # 20260814 (petición del usuario): verificar con datos, no solo con
        # lectura de código, que un agente de verdad conserva el MISMO
        # destino varios ticks seguidos tras la corrección de FIX-T2 — no
        # solo que la lógica lo permita. Mide "rachas": ticks consecutivos
        # persiguiendo el mismo destino (mismo parche o mismo agente) antes
        # de que cambie. Una racha de longitud 1 en TODOS los casos
        # significaría que la corrección no tuvo efecto real; rachas largas
        # confirman que sí se sostiene.
        # ==================================================================
        _id_destino_actual = self._destino_id_para_racha(guardado)
        if not hasattr(self, '_racha_destino_actual'):
            self._racha_destino_actual = {}
        _previa = self._racha_destino_actual.get(n)
        if _previa is not None and _previa[0] == _id_destino_actual:
            self._racha_destino_actual[n] = (_id_destino_actual, _previa[1] + 1)
        else:
            if _previa is not None:
                if not hasattr(self.model, '_dbg_rachas_destino'):
                    self.model._dbg_rachas_destino = []
                self.model._dbg_rachas_destino.append(_previa[1])
            self._racha_destino_actual[n] = (_id_destino_actual, 1)

        # 4. Ejecutar búsqueda hacia el destino (da el paso y extrae si llega)
        accion_tomada, exito = self._ejecutar_busqueda(n, guardado)

        # 20260719 FIX-T2, CORREGIDO 20260814 (petición del usuario): antes se
        # soltaba el destino con CUALQUIER `resultado` truthy — incluido
        # simplemente haberse movido un paso sin llegar (`_ejecutar_busqueda`
        # devolvía `movio`, no si la búsqueda tuvo éxito real). Eso hacía que
        # un agente en camino pudiera perder su destino guardado y reelegir
        # uno distinto al siguiente tick, en vez de seguir caminando hacia el
        # mismo — justo lo que FIX-T2 se suponía que evitaba. Ahora
        # `_ejecutar_busqueda` devuelve `(accion_tomada, exito)` por separado:
        # el destino SOLO se suelta con `exito=True` (extracción/interacción
        # real). `accion_tomada` sigue controlando si step() además dispara
        # _move_randomly() como fallback — sin cambios en ese comportamiento.
        if exito:
            self.destinos_persistentes[n] = None
            # 20260817: cierra el trayecto como COMPLETADO -- ver
            # _cerrar_trayecto_acumulado.
            self._cerrar_trayecto_acumulado(n, completado=True, causa_abandono="NA")

        return accion_tomada

    def _destino_sigue_valido(self, destino, necesidad):
        """
        20260719 FIX-T2 (persistencia de destino): True si un destino guardado
        sigue siendo utilizable. Réplica del `if not is-agent? destino ...` del
        NetLogo. Un parche deja de valer si su recurso llegó a 0; un agente, si
        murió o ya no tiene excedente de la necesidad.
        """
        if destino is None:
            return False
        # 20261006 (corrección pedida por el usuario): un destino-AGENTE guardado como
        # tupla ("agente", ag) se confundía con un parche (se usaba `ag` como si
        # fuera una posición), así que para Energy/Security se invalidaba SIEMPRE al
        # siguiente tick y el agente reelegía cada día. Ahora se revisa la etiqueta:
        # un agente sigue siendo válido mientras viva y siga teniendo algo que dar.
        if isinstance(destino, tuple) and destino[0] == "agente":
            ag = destino[1]
            if not getattr(ag, 'is_alive', False):
                return False
            if necesidad == "Energy":
                if getattr(self.model, 'KillSwitch', False):
                    return ag.recursos > 0
                return ag.recursos > self.model.energiaminima * 2
            if necesidad == "Security":
                return ag._security_vendible() > 0
            return True
        # Parche: tupla ("parche", posicion, ...)
        if isinstance(destino, tuple):
            pos = destino[1]
            if necesidad == "Energy":
                return self.model.renovable_disponible(pos)  # 20261014: con piso, extraíble >= 1 (antes: stock > 0)
            if necesidad == "Security":
                return self.model.recursos_no_renovables.get(pos, 0) > 0
            return True
        # Agente
        ag = destino[1] if isinstance(destino, tuple) else destino
        if not getattr(ag, 'is_alive', False):
            return False
        return True

    def _causa_invalidacion_destino(self, destino, necesidad):
        """
        20260817 -- para la columna Causa_Abandono de trayectos_ACUMULADO:
        por qué un destino guardado dejó de ser válido, mismos criterios
        que _destino_sigue_valido (no se decide nada aquí, solo se explica
        una decisión ya tomada ahí).
        """
        if destino is None:
            return "sin_destino_previo"
        if isinstance(destino, tuple) and destino[0] == "agente":  # 20261006
            ag = destino[1]
            return "agente_murio" if not getattr(ag, 'is_alive', False) else "agente_sin_excedente"
        if isinstance(destino, tuple):
            pos = destino[1]
            if necesidad == "Energy":
                return "recurso_agotado" if not self.model.renovable_disponible(pos) else "otro"
            if necesidad == "Security":
                return "recurso_agotado" if self.model.recursos_no_renovables.get(pos, 0) <= 0 else "otro"
            return "otro"
        ag = destino[1] if isinstance(destino, tuple) else destino
        if not getattr(ag, 'is_alive', False):
            return "agente_murio"
        return "otro"

    def _iniciar_trayecto_acumulado(self, necesidad, destino, num_candidatos):
        """
        20260817 (petición del usuario -- HANDOFF §2.10, punto 10 de Tanda 2,
        pendiente desde el 30 de julio). Abre el registro de un trayecto
        NUEVO hacia `destino`: guarda el vector ESPERADO y el contexto de
        arranque, para compararlo contra lo REALMENTE obtenido cuando el
        trayecto cierre (`_cerrar_trayecto_acumulado`). Se llama solo
        cuando se elige un destino nuevo, nunca cuando se conserva uno
        persistente de un tick anterior (FIX-T2) -- eso seguiría siendo el
        MISMO trayecto, no uno nuevo.

        Vector_Esperado_*: el modelo hoy solo estima el satisfactor de la
        necesidad activa (`_evaluar_destino`/`_evaluar_trayecto_completo`
        no producen un vector de 4 componentes, solo un escalar de
        conveniencia) -- decisión ya tomada de que los otros 3 componentes
        vayan como NA, no 0 (un cero saldría sesgado al medir error de
        anticipación en Tanda 3, cuando exista la evaluación en dos etapas
        completa). Se guarda solo la clave de la necesidad activa; las
        otras 3 quedan ausentes del dict a propósito, y se leen como 'NA'
        al cerrar el trayecto.
        """
        if isinstance(destino, tuple):
            tipo_destino = destino[0]
            if tipo_destino == "parche":
                # Corregido 20261120: "x_y" en vez de str(tupla) = "(x, y)", cuya coma interna
                # partía el campo en el CSV de trayectos (ver nota junto a fila_str).
                destino_id = "{}_{}".format(*destino[1])
                posicion_destino = destino[1]
            else:
                destino_id = str(destino[1].unique_id)
                posicion_destino = destino[1].pos
        else:
            tipo_destino = "agente"
            destino_id = str(destino.unique_id)
            posicion_destino = destino.pos

        beneficio_esperado = self._evaluar_destino(destino, necesidad)
        distancia = chebyshev_distance(self.pos, posicion_destino)
        costo_esperado = distancia * self._paso()

        if not hasattr(self, '_trayecto_actual'):
            self._trayecto_actual = {}
        if not hasattr(self, '_trayecto_contadores_oportunistas'):
            self._trayecto_contadores_oportunistas = {}

        num_hermanos = sum(
            1 for a in self.model.get_agentes_vivos()
            if _son_hermanos(self, a)  # 20261128: comparten al menos un progenitor
        )

        self._trayecto_actual[necesidad] = {
            'tick_inicio': self.model.schedule.steps,
            'tipo_destino': tipo_destino,
            'destino_id': destino_id,
            'vector_esperado': {necesidad: beneficio_esperado},
            'costo_esperado': costo_esperado,
            'distancia_chebyshev': distancia,
            'num_amigos': len(self.amigos),
            'padre_vivo': any(_p.is_alive for _p in self.padres),  # 20261128
            'num_hermanos': num_hermanos,
            'num_hijos': len(self.children),
            'candidatos_evaluados': num_candidatos,
            'densidad_local_origen': getattr(self, 'densidad_local', 0.0),
            'satisfactores_inicio': {
                'Energy': self.recursos,
                'Security': self.satisfactores['Security'],
                'Social': self.satisfactores['Social'],
                'Esteem': self.satisfactores['Esteem'],
            },
        }
        self._trayecto_contadores_oportunistas[necesidad] = {'extracciones': 0, 'interacciones': 0}

    def _cerrar_trayecto_acumulado(self, necesidad, completado, causa_abandono="NA"):
        """
        20260817 -- cierra el registro abierto por `_iniciar_trayecto_
        acumulado` y escribe la fila en trayectos_ACUMULADO_*.csv. No-op
        (defensivo) si no había trayecto abierto para esta necesidad -- pasa
        en el primer tick de cada corrida, cuando `_destino_sigue_valido`
        invalida un `None` que nunca fue un trayecto real.

        Vector_Obtenido_*: a diferencia del esperado, SÍ se llena completo
        (los 4 satisfactores) -- no hay limitación de estimación aquí, son
        valores ya vividos: se comparan directo contra el snapshot guardado
        al abrir el trayecto.

        Costo_Real: aproximado como ticks_reales × disminucion (el costo de
        movimiento por tick ya documentado en el resto del archivo) -- no
        se lleva una cuenta exacta del gasto de movimiento aislado del
        resto de la Energy que cambia por otras razones en el mismo tramo
        (interacciones, extracciones); es la mejor aproximación disponible
        sin instrumentar el movimiento tick a tick por separado, anotado
        aquí para que quede a la vista, no presentado como medición exacta.
        """
        datos = getattr(self, '_trayecto_actual', {}).pop(necesidad, None)
        if datos is None:
            return

        contadores = getattr(self, '_trayecto_contadores_oportunistas', {}).pop(
            necesidad, {'extracciones': 0, 'interacciones': 0})

        ticks_reales = self.model.schedule.steps - datos['tick_inicio']
        costo_real = ticks_reales * self._paso()

        vector_esperado = {tipo: datos['vector_esperado'].get(tipo, 'NA')
                           for tipo in ('Energy', 'Security', 'Social', 'Esteem')}
        estado_actual = {
            'Energy': self.recursos,
            'Security': self.satisfactores['Security'],
            'Social': self.satisfactores['Social'],
            'Esteem': self.satisfactores['Esteem'],
        }
        vector_obtenido = {tipo: (estado_actual[tipo] - datos['satisfactores_inicio'][tipo])
                           for tipo in ('Energy', 'Security', 'Social', 'Esteem')}

        autorrealizado = self._identificar_necesidad_activa(contar=False) is None  # 20261124 (REV-5): no contar dos veces

        fila_vals = [
            self.model.schedule.steps, self.unique_id,
            datos['num_amigos'], datos['padre_vivo'], datos['num_hermanos'], datos['num_hijos'],
            necesidad,
            datos['tipo_destino'], datos['destino_id'],
            vector_esperado['Energy'], vector_esperado['Security'],
            vector_esperado['Social'], vector_esperado['Esteem'],
            round(vector_obtenido['Energy'], 4), round(vector_obtenido['Security'], 4),
            round(vector_obtenido['Social'], 4), round(vector_obtenido['Esteem'], 4),
            round(datos['costo_esperado'], 4), round(costo_real, 4),
            datos['distancia_chebyshev'], ticks_reales,
            contadores['extracciones'], contadores['interacciones'],
            completado, causa_abandono,
            round(self.age / 365, 2), autorrealizado, round(datos['densidad_local_origen'], 4),
            datos['candidatos_evaluados'],
        ]
        # CORREGIDO 20261120 (detectado 20261118): cuando el destino era un parche, destino_id se
        # escribía como "(21, 24)" SIN comillas, la coma interna partía el campo y esa fila traía
        # una columna más que el encabezado. Ahora se escribe "21_24" (ver _iniciar_trayecto_acumulado del
        # trayecto). El lote OFAT definitivo de 2,087 corridas conserva el formato viejo: su
        # copia congelada del simulador no se tocó, y el Analytics (_p39_trayectos_por_anio) lee
        # ambos formatos por posición.
        fila_str = ",".join(str(v) for v in fila_vals)
        registrar_trayecto_acumulativo(self.model, self.model.sim_id_actual, fila_str)

    # ======================================================================
    # FIN DE MÉTODOS NUEVOS PARA MOTOR DE BÚSQUEDA
    # ======================================================================

    #20260201 elimino _calcular_moda_contactos

    def _formar_amistades_netlogo(self):
        """
        Lógica de formación de amistades según NetLogo.
        Si hay suficiente interacción con una misma tortuga, se convierten en amigos.

        🆕 MODIFICACIÓN 2026-01-30: CORREGIR FORMULACIÓN DE AMISTADES
        CAMBIO: Verificar que el agente exista en el schedule antes de agregarlo a la lista de amigos
        """
        # ======================================================================
        # 🆕 MODIFICACIÓN: 2026-01-30 - CORRECCIÓN DE FORMULACIÓN DE AMISTADES
        # ======================================================================
        # MOTIVO: Amigos_Count muestra 0 en probabilidades_detalladas_ACUMULADO
        # CAMBIO: 1. Verificar que el agente objetivo exista en schedule y esté vivo
        #         2. Verificar que no sea ya amigo antes de agregar
        #         3. Asegurar que la relación sea recíproca
        # ARCHIVOS NETLOGO DE REFERENCIA: Líneas ~1430-1450 (formar-amistad)
        # ======================================================================

        # ======================================================================
        # BLOQUE DIAG DE CONTACTOS — retirado el 20260716, se conserva comentado.
        # ----------------------------------------------------------------------
        # Se añadió el 20260715 para verificar si los agentes alcanzaban el
        # umbral de amistad. Cumplió su función: mostró que con el conteo por
        # tick la moda llegaba a 100 (un solo socio saturaba el buffer), lo que
        # llevó a FIX-L3 (conteo por episodio de encuentro).
        # Se retira porque (a) su compuerta de entrada `len(self.contactos) < 10`
        # desapareció con FIX-M5, y (b) el CSV diagnostico_contactos_* —activable
        # con DIAG_CONTACTOS_INTERVAL— cubre lo mismo con más detalle y sin
        # inundar la consola. Reactivar sólo para depuración puntual en vivo.
        #
        # if self.model.schedule.steps % 200 == 0 and self.unique_id % 20 == 0:
        #     print(f"[DIAG] Tick {self.model.schedule.steps} Ag {self.unique_id}: "
        #           f"contactos={len(self.contactos)} moda={self._calcular_moda_contactos()}")
        # ======================================================================

        # ======================================================================
        # 20260716 FIX-M5: se ELIMINA la compuerta `if len(self.contactos) < 10`.
        # ----------------------------------------------------------------------
        # MOTIVO: era una constante hardcodeada sin justificación en el código.
        #   Provenía de reducir el `length contactos >= 100` del NetLogo original
        #   (20260212, procedimiento `interactuar`), que exigía el buffer LLENO
        #   porque allí se contaba un contacto por tick y el buffer se llenaba en
        #   ~100 ticks. Con el conteo por episodio (FIX-L3) el buffer puede tardar
        #   miles de ticks en llenarse, de modo que la compuerta —en cualquier
        #   valor— sólo retrasa arbitrariamente la evaluación.
        #   El umbral emergente por percentil (FIX-M2/M3) ya incorpora el criterio
        #   de "suficiencia": si un agente tiene pocos contactos, su frecuencia no
        #   superará el percentil poblacional y no formará amistad. No hace falta
        #   una segunda barrera.
        # ======================================================================

        # ======================================================================
        # 20260716 FIX-B: evaluar los 5 contactos más frecuentes, no solo la moda
        # ----------------------------------------------------------------------
        # MOTIVO: la versión anterior usaba _calcular_moda_contactos(), que llama
        #   a most_common(1). Si el contacto más frecuente YA era amigo (caso
        #   típico: la amistad inicial es también el compañero más cruzado), la
        #   función retornaba y el agente quedaba bloqueado permanentemente: no
        #   podía formar ninguna otra amistad por más contactos que acumulara.
        #   Diagnóstico 20260715: Ag 40 alcanzó moda=(29,7) en tick 1600 con el
        #   buffer de contactos lleno y aun así no formó amistades emergentes.
        # CAMBIO: se recorren los 5 candidatos más frecuentes y se toma el primero
        #   que cumpla frecuencia>=5, no sea ya amigo, exista en schedule y esté
        #   vivo. Conserva intactos los umbrales (contactos>=10, frecuencia>=5).
        # ADVERTENCIA METODOLÓGICA: este cambio altera el comportamiento
        #   demográfico (más amistades → más protección OR social → menor
        #   mortalidad). Las 100 simulaciones OFAT previas al 20260716 NO son
        #   comparables con las posteriores. Requiere re-ejecución completa.
        # ======================================================================
        # ======================================================================
        # 20260716 FIX-M6: el umbral deja de ser la constante 5 y pasa a ser el
        # valor vigente calculado por el modelo en _actualizar_umbral_amistad()
        # (percentil poblacional de las frecuencias de contacto, o
        # umbral_interacciones cuando UMBRAL_AMISTAD_TIPO = "fijo").
        # ======================================================================
        umbral = getattr(self.model, 'umbral_amistad_actual',
                         getattr(self.model, 'umbral_interacciones', 5))

        # ======================================================================
        # 20260717 FIX-N2: incrementar los contadores de diagnóstico definidos en
        # el modelo (FIX-N1). Sin este bloque el diccionario diag_amistad se crea
        # pero nadie lo escribe: el volcado [DIAG-AMISTAD] del piloto
        # 20260717102954 reportó llamadas=0 pese a que los contactos existían
        # (mediana 9, máx 100, hasta 39 socios únicos), lo que era imposible ya
        # que _add_contacto() y esta función se invocan en líneas consecutivas
        # del barrido. Los ceros eran del instrumento, no del modelo.
        # RETIRAR junto con FIX-N1/N3b una vez identificado el defecto.
        # ======================================================================
        _diag = getattr(self.model, 'diag_amistad', None)
        if _diag is not None:
            _diag['llamadas'] += 1

        candidatos = self._calcular_candidatos_contactos(n=5)
        if not candidatos:
            if _diag is not None:
                _diag['sin_candidatos'] += 1
            return

        target_agent = None
        moda_id = None
        frecuencia = 0

        for cand_id, cand_frec in candidatos:
            # 20260716 FIX-M6: umbral emergente (antes: constante 5)
            if cand_frec < umbral:
                if _diag is not None:
                    _diag['frec_baja'] += 1        # 20260717 FIX-N2
                continue

            # Descartar si ya son amigos
            ya_es_amigo = False
            for amigo in self.amigos:
                if hasattr(amigo, 'unique_id') and amigo.unique_id == cand_id:
                    ya_es_amigo = True
                    break
            if ya_es_amigo:
                if _diag is not None:
                    _diag['ya_amigo'] += 1         # 20260717 FIX-N2
                continue

            # Debe existir en el schedule
            posible = _get_agent_by_id(self.model.schedule, cand_id)
            if not posible:
                if _diag is not None:
                    _diag['no_en_schedule'] += 1   # 20260717 FIX-N2
                continue

            # Debe estar vivo
            if not posible.is_alive:
                if _diag is not None:
                    _diag['no_vivo'] += 1          # 20260717 FIX-N2
                continue

            target_agent = posible
            moda_id = cand_id
            frecuencia = cand_frec
            break

        if target_agent is None:
            if _diag is not None:
                _diag['sin_target'] += 1           # 20260717 FIX-N2
            return  # Ningún candidato del top-5 cumple todas las condiciones

        # Formar amistad (recíproca)
        # 1. Agregar a mis amigos
        self.amigos.append(target_agent)
        # 20260717 FIX-P7: sellar el tick de inicio como primer "reencuentro".
        # Sin esto, una amistad recién formada no tendría marca temporal y
        # _depurar_amistades_inactivas() la disolvería en la primera depuración.
        _tick_ahora = getattr(self.model.schedule, 'steps', 0)
        if not hasattr(self, 'amigos_ultimo_encuentro'):
            self.amigos_ultimo_encuentro = {}
        self.amigos_ultimo_encuentro[target_agent.unique_id] = _tick_ahora
        if not hasattr(target_agent, 'amigos_ultimo_encuentro'):
            target_agent.amigos_ultimo_encuentro = {}
        target_agent.amigos_ultimo_encuentro[self.unique_id] = _tick_ahora

        # 2. Asegurar que el otro también me agregue a mí
        # 🆕 CORRECCIÓN: Verificar que self no esté ya en la lista de amigos del target
        soy_ya_amigo = False
        for amigo_target in target_agent.amigos:
            if hasattr(amigo_target, 'unique_id') and amigo_target.unique_id == self.unique_id:
                soy_ya_amigo = True
                break

        if not soy_ya_amigo:
            target_agent.amigos.append(self)

        # 3. Registrar la relación de amistad
        registrar_relacion_acumulativo(self.model, self.unique_id, moda_id, "amigo",
                                       self.model.sim_id_actual)

        # 20260717 FIX-N2: amistades efectivamente formadas
        if _diag is not None:
            _diag['formadas'] += 1

        # ======================================================================
        # 20260717 FIX-R8: desplazamiento al formar (cupo lleno -> sale el más frío).
        # ----------------------------------------------------------------------
        # Cuando una amistad nueva hace que el agente supere su cupo Dunbar, sale
        # de inmediato el vínculo MÁS FRÍO (menor frecuencia de reencuentro; a
        # igualdad, el visto menos recientemente), de a UNO. Es la contraparte
        # inmediata del recorte gradual: la formación no rompe el cupo, pero
        # tampoco poda en masa. No aplica durante la gracia (el cupo aún no rige)
        # y sólo si el cupo está activo y definido. La disolución se registra como
        # 'examigo_cupo'. Se aplica a ambos lados del vínculo recién creado.
        # ======================================================================
        modelo = self.model
        if (getattr(modelo, 'cupo_amistad_activo', True)
                and not modelo._en_periodo_gracia()):
            for agente in (self, target_agent):
                cupo = modelo._cupo_de_agente(agente)
                if cupo is None:
                    continue
                while len(agente.amigos) > cupo:
                    frec = modelo._medida_amistad(agente)  # 20261128: valor o frecuencia según AMISTAD_MEDIDA
                    ue = getattr(agente, 'amigos_ultimo_encuentro', {})
                    # El más frío, excluyendo a la pareja recién formada para no
                    # deshacer en el acto la amistad que se acaba de crear.
                    candidatos_salida = [
                        am for am in agente.amigos
                        if getattr(am, 'unique_id', None) not in (
                            self.unique_id, target_agent.unique_id)]
                    if not candidatos_salida:
                        break
                    mas_frio = min(
                        candidatos_salida,
                        key=lambda am: (frec.get(getattr(am, 'unique_id', -1), 0),
                                        ue.get(getattr(am, 'unique_id', -1), 0)))
                    modelo._disolver_amistad(agente, mas_frio, "examigo_cupo")
                    if _diag is not None:
                        _diag['perdidas'] += 1
                        _diag['perdidas_cupo'] += 1

        # 🆕 DEBUG: Para verificar que se están formando amistades
        # 20260721 FIX-V (apagar print de formación suelto): este print de
        # FIX-M7 se disparaba cada 100 ticks SIN mirar el interruptor de
        # diagnóstico, así que seguía imprimiendo aunque DIAG_CONTACTOS_INTERVAL=0.
        # Ahora queda gobernado por el mismo interruptor que el resto del
        # diagnóstico (0 = producción, sin mensajes 🔗).
        if (getattr(self.model, 'diag_contactos_interval', 0) > 0
                and self.model.schedule.steps % 100 == 0):
            # 20260716 FIX-M7: reportar también el umbral vigente.
            print(f"🔗 SIM {self.model.sim_id_actual} Tick {self.model.schedule.steps}: "
                  f"Agente {self.unique_id} forma amistad con {moda_id} "
                  f"(frecuencia: {frecuencia} | umbral vigente: {umbral})")

    def _add_contacto(self, otro_id, reciproco_agente=None):
        """
        20260716 FIX-I2: registro centralizado de contactos.

        MOTIVO: hasta esta versión el registro estaba disperso en 8 sitios del
            motor de búsqueda, con reglas INCONSISTENTES entre sí:
              - unos sitios registraban todo contacto en la celda;
              - otros aplicaban un filtro de deduplicación
                (`if otro_id not in self.contactos[-10:]`) que suprimía
                justamente los encuentros repetidos con el mismo agente, es
                decir, la señal que el umbral de frecuencia necesita medir;
              - el límite estaba hardcodeado en 100 e ignoraba el parámetro
                MAX_CONTACTOS (24 del menú), que resultaba inerte.
            Toda escritura de contactos pasa ahora por aquí.

        Args:
            otro_id (int): unique_id del agente contactado.
            reciproco_agente: si se pasa, se registra también el contacto
                inverso en ese agente (contacto mutuo).
        """
        tick_actual = getattr(self.model.schedule, 'steps', 0)
        max_c = getattr(self.model, 'max_contactos', 100)

        self.contactos.append(otro_id)
        self.contactos_ticks.append(tick_actual)
        self._ver_contactos = getattr(self, '_ver_contactos', 0) + 1  # 20261125: invalida el conteo del vínculo emergente
        while len(self.contactos) > max_c:
            self.contactos.pop(0)
            if self.contactos_ticks:
                self.contactos_ticks.pop(0)

        # ==================================================================
        # 20260717 FIX-P5: si el contactado ya es amigo, el reencuentro
        # ALIMENTA la amistad: se refresca el tick del último encuentro y el
        # reloj de olvido vuelve a cero (ver FIX-P2 y
        # MaslowModel._depurar_amistades_inactivas). Éste es el punto natural
        # para hacerlo: todo contacto pasa por aquí.
        # ==================================================================
        if not hasattr(self, 'amigos_ultimo_encuentro'):
            self.amigos_ultimo_encuentro = {}
        for _amigo in self.amigos:
            if getattr(_amigo, 'unique_id', None) == otro_id:
                self.amigos_ultimo_encuentro[otro_id] = tick_actual
                break

        if reciproco_agente is not None and hasattr(reciproco_agente, 'contactos'):
            if not hasattr(reciproco_agente, 'contactos_ticks'):
                reciproco_agente.contactos_ticks = []
            reciproco_agente.contactos.append(self.unique_id)
            reciproco_agente.contactos_ticks.append(tick_actual)
            while len(reciproco_agente.contactos) > max_c:
                reciproco_agente.contactos.pop(0)
                if reciproco_agente.contactos_ticks:
                    reciproco_agente.contactos_ticks.pop(0)

            # 20260717 FIX-P6: refrescar el reencuentro también del lado del
            # recíproco. La amistad es simétrica: si se enfría, se enfría para
            # ambos, y ambos relojes deben reiniciarse a la vez.
            if not hasattr(reciproco_agente, 'amigos_ultimo_encuentro'):
                reciproco_agente.amigos_ultimo_encuentro = {}
            for _amigo in reciproco_agente.amigos:
                if getattr(_amigo, 'unique_id', None) == self.unique_id:
                    reciproco_agente.amigos_ultimo_encuentro[self.unique_id] = tick_actual
                    break

    def _registrar_contactos_copresencia(self):
        """
        20260716 FIX-K2: OBSOLETO — reemplazado por
        MaslowModel._registrar_contactos_actividad().

        La versión FIX-I3 registraba contacto con todo agente vivo en la misma
        celda CADA TICK, con independencia de que ambos estuvieran haciendo
        algo. El piloto del 20260716 mostró el efecto: dos agentes detenidos en
        la misma celda generaban un contacto por tick entre sí, saturando el
        buffer de 100 con un solo socio (Ag 100: moda=(98, 100) en el tick 200).
        Eso medía TIEMPO COMPARTIDO, no ENCUENTROS: el vecino inmediato
        desplazaba del buffer a todos los demás.

        Definición vigente de contacto: dos o más agentes en el mismo parche o
        vecindad (radio 1.5, consistente con el resto del motor de búsqueda)
        que están EXTRAYENDO o INTERCAMBIANDO recursos. La necesidad que motive
        a cada uno es irrelevante —ése era el punto original—, pero el mero
        estar no cuenta.

        Se conserva como no-op para no romper llamadas externas.
        """
        return

    def _registrar_contactos_copresencia_OBSOLETO(self):
        """
        20260716 FIX-I3 (retirado): registraba contacto con TODOS los agentes
        vivos que comparten celda, sin importar qué necesidad persiga el agente.

        JUSTIFICACIÓN TEÓRICA: el diseño anterior sólo registraba contactos
            dentro de ramas del motor de búsqueda (extracción en parche o
            aproximación a otro agente). Eso equivalía a asumir que el contacto
            social está FÍSICAMENTE IMPEDIDO mientras el agente persigue
            necesidades inferiores. La prepotencia de Maslow es una tesis sobre
            la MOTIVACIÓN, no sobre la co-presencia física: un ser humano está
            inmerso en un entorno social del que no puede aislarse y tiene
            contactos con independencia de la necesidad que lo mueva.
            Con el registro anterior, la ausencia de amistades emergentes era
            inseparable de un artefacto del instrumento; con co-presencia, si
            aun así no emergen amistades, la conclusión es atribuible al modelo.

        NOTA: se invoca tras el movimiento del tick, sobre la posición final.
        """
        if not self.is_alive or self.pos is None:
            return
        try:
            agentes_en_celda = self.model.grid.get_cell_list_contents([self.pos])
        except Exception:
            return
        for otro in agentes_en_celda:
            if (getattr(otro, 'is_alive', False) and
                    otro.unique_id != self.unique_id and
                    hasattr(otro, 'contactos')):
                self._add_contacto(otro.unique_id, reciproco_agente=otro)

    def _calcular_candidatos_contactos(self, n=5):
        """
        20260716 FIX-B: Devuelve los n contactos más frecuentes como lista de
        tuplas (unique_id, frecuencia), ordenada de mayor a menor frecuencia.

        Reemplaza el uso exclusivo de _calcular_moda_contactos() —que solo
        devolvía most_common(1)— dentro de _formar_amistades_netlogo(), para
        que un agente cuyo contacto más frecuente ya es amigo pueda seguir
        formando amistades con el siguiente candidato.

        _calcular_moda_contactos() se conserva sin cambios: lo usan el bloque
        de diagnóstico y cualquier código externo que espere la firma antigua.

        Args:
            n (int): número máximo de candidatos a devolver.

        Returns:
            list[tuple[int, int]]: [(id_agente, frecuencia), ...] o [] si no
            hay contactos registrados.
        """
        if getattr(self.model, 'amistad_medida', 'contactos') == "valor":
            # 20261128: los n que más Social + Estima neto le han dado (solo valores positivos).
            v = [(i, x) for i, x in self._valores_amistad().items() if x > 0]
            v.sort(key=lambda t: -t[1])
            return v[:n]

        if not self.contactos:
            return []

        try:
            contador = Counter(self.contactos)
            return contador.most_common(n)
        except Exception as e:
            print(f"⚠️  Error calculando candidatos de contactos: {e}")
            return []

    def _calcular_moda_contactos(self):
        """
        Calcula la moda (valor más frecuente) en la lista de contactos.
        Retorna el ID del agente más frecuente y su frecuencia.

        🚨 CORRECCIÓN: Este método faltaba y causaba AttributeError
        20260716: se conserva intacto. _formar_amistades_netlogo() ya no lo usa
        (ver FIX-B y _calcular_candidatos_contactos), pero sigue disponible.
        """
        if not self.contactos:
            return None, 0

        try:
            # Usar Counter para encontrar el ID más frecuente
            contador = Counter(self.contactos)

            # Encontrar el ID con mayor frecuencia
            moda_id, frecuencia = contador.most_common(1)[0]

            return moda_id, frecuencia

        except Exception as e:
            print(f"⚠️ Error calculando moda de contactos para agente {self.unique_id}: {e}")
            return None, 0

    # ======================================================================
    # 🆕 NUEVOS MÉTODOS PARA DENSIDAD POBLACIONAL COMO FACTOR DE ESTRÉS
    # ======================================================================

    def _calcular_densidad_local(self):
        """
        Calcula la densidad poblacional en el radio especificado.

        Basado en Sphere Handbook 2018: 3.5 m² mínimo per persona.
        Asumiendo cada celda = 4 m² (espacio vital básico).

        Returns:
            float: Densidad (agentes por celda) en el área local
        """
        if not self.is_alive:
            return 0.0

        # Obtener todos los agentes en el radio especificado
        vecinos = self.model.grid.get_neighbors(
            self.pos, moore=True, include_center=True, radius=self.density_radius
        )

        # Contar solo agentes vivos
        agentes_cercanos = [a for a in vecinos if a.is_alive]

        # Calcular área aproximada (área del círculo)
        # Área = π * r² (aproximación para área circular en celdas)
        area_aproximada = 3.14159 * (self.density_radius ** 2)

        # Evitar división por cero
        if area_aproximada == 0:
            area_aproximada = 1

        # 20261126 (MUNDO_PLANO): junto al borde, el área se reduce a la parte de la ventana que cae dentro del mundo
        if getattr(self.model, 'mundo_plano', False):
            _r = int(self.density_radius)
            _w, _h = self.model.grid.width, self.model.grid.height
            _x, _y = self.pos
            _dentro = ((min(_x + _r, _w - 1) - max(_x - _r, 0) + 1) * (min(_y + _r, _h - 1) - max(_y - _r, 0) + 1))
            area_aproximada *= _dentro / float((2 * _r + 1) ** 2)

        # Calcular densidad (agentes por área)
        densidad = len(agentes_cercanos) / area_aproximada

        return densidad

    def _aplicar_efectos_densidad(self):
        """
        Aplica penalizaciones por densidad poblacional alta según los estándares
        del Sphere Handbook 2018.

        Efectos:
        1. Penaliza Security (estrés psicológico por hacinamiento)
        2. Penaliza Social (conflictos interpersonales por falta de espacio)
        3. Reduce velocidad de movimiento (evitación comportamental)
        """
        if not self.is_alive:
            return

        # Calcular densidad actual
        self.densidad_local = self._calcular_densidad_local()

        # 20261201: modo Sphere -- solo cuentan los agentes de la misma celda (ver DEFAULT_PARAMS["DENSIDAD_MODO"])
        if getattr(self.model, 'densidad_modo', 'relativo') == 'mismo_parche':
            n_celda = sum(1 for a in self.model.grid.get_cell_list_contents([self.pos]) if getattr(a, 'is_alive', False))
            self._n_mismo_parche = n_celda
            exceso_densidad = 1.0 - 1.0 / max(1, n_celda)  # regla de Sugarscape: un lugar por celda
            if exceso_densidad <= 0.0:
                self.penalizacion_densidad_security = 0.0
                self.penalizacion_densidad_social = 0.0
                self.factor_velocidad_densidad = 1.0
                return
            self._aplicar_penalizaciones_densidad(exceso_densidad)
            return

        # 20261015 (2/2): umbral vigente = relativo (media + 1 DE de todos los parches) o el fijo
        _umbral = self.density_threshold
        if getattr(self.model, 'densidad_umbral_dinamico', False) and self.model._umbral_densidad_dinamico is not None:
            _umbral = self.model._umbral_densidad_dinamico

        # Si la densidad está por debajo del umbral, no hay penalización
        if _umbral <= 1e-9 or self.densidad_local <= _umbral:
            self.penalizacion_densidad_security = 0.0
            self.penalizacion_densidad_social = 0.0
            self.factor_velocidad_densidad = 1.0
            return

        # Calcular exceso relativo de densidad
        # exceso = (densidad_actual - umbral) / umbral
        exceso_densidad = (self.densidad_local - _umbral) / _umbral

        # Limitar exceso a 1.0 (100% sobre el umbral) para evitar penalizaciones extremas
        exceso_densidad = min(exceso_densidad, 1.0)
        self._aplicar_penalizaciones_densidad(exceso_densidad)

    def _aplicar_penalizaciones_densidad(self, exceso_densidad):
        """20261201: separado de _aplicar_efectos_densidad (sin cambiar nada) para que los dos modos de hacinamiento
        apliquen exactamente las mismas penalizaciones y el mismo frenado a partir del exceso x (0 a 1)."""
        # 1. Penalización en Security (estrés psicológico)
        # Penalización lineal desde 0 hasta DENSITY_PENALTY_SECURITY_MAX
        self.penalizacion_densidad_security = exceso_densidad * self.density_penalty_security_max

        # Aplicar penalización a la necesidad de Security
        self.necesidades["Security"] = min(100.0, max(0.0,
                                                      self.necesidades[
                                                          "Security"] + self.penalizacion_densidad_security))

        # 2. Penalización en Social (conflictos interpersonales)
        self.penalizacion_densidad_social = exceso_densidad * self.density_penalty_social_max

        # Aplicar penalización a la necesidad de Social
        self.necesidades["Social"] = min(100.0, max(0.0,
                                                    self.necesidades["Social"] + self.penalizacion_densidad_social))

        # 20261015 (petición del usuario): la penalización llega a los satisfactores que deciden el comportamiento. Máximo diario =
        # DENSIDAD_PENALIZACION_MULT × el consumo diario de ese satisfactor (el mismo que paga en _run_contadores): con el exceso
        # relativo (0 a 1) la pérdida extra es lineal. Los reportes (`necesidades`, penalizacion_densidad_*) quedan como estaban.
        if getattr(self.model, 'densidad_penaliza_satisfactores', False):
            _m = self.metabolismo if getattr(self.model, 'metabolismo_crece', False) else self.model.disminucion
            if getattr(self.model, 'factor_edad_consumo', False):  # 20261130: el tope es "el consumo diario que paga", ya con la edad
                _m *= factor_edad_consumo(self.age)
            _esc = getattr(self.model, 'escala_consumo_piramide', 1.0)
            _k = exceso_densidad * self.model.densidad_penalizacion_mult
            _ps = _k * 0.08 * _esc * _m
            _pc = _k * 0.06 * _esc * _m
            _seg_antes = self.satisfactores["Security"]  # 20261201: registro de salidas de Seguridad
            self.satisfactores["Security"] = max(0.0, self.satisfactores["Security"] - _ps)
            self._anotar_salida_seg('hacinamiento', _seg_antes)
            self.satisfactores["Social"] = max(0.0, self.satisfactores["Social"] - _pc)

        # 3. Reducción de velocidad (evitación comportamental)
        # Mayor densidad = menor velocidad
        self.factor_velocidad_densidad = max(
            self.density_speed_reduction_max,  # Mínimo permitido
            1.0 - (exceso_densidad * (1.0 - self.density_speed_reduction_max))
        )

    # ======================================================================
    # 🆕 NUEVO MÉTODO: VERIFICACIÓN DEL SISTEMA DE AMISTADES
    # ======================================================================

    def _verificar_sistema_amistades(self):
        """
        Método de verificación para debug del sistema de amistades.
        Se puede llamar periódicamente para verificar que el sistema funciona.
        """
        agentes_vivos = self.model.get_agentes_vivos()

        if not agentes_vivos:
            return

        # Calcular estadísticas de amistades
        total_amistades = 0
        agentes_con_amigos = 0
        max_amigos = 0
        min_amigos = float('inf')

        for agente in agentes_vivos:
            amigos_vivos = [amigo for amigo in agente.amigos if hasattr(amigo, 'is_alive') and amigo.is_alive]
            num_amigos = len(amigos_vivos)

            total_amistades += num_amigos
            if num_amigos > 0:
                agentes_con_amigos += 1
            if num_amigos > max_amigos:
                max_amigos = num_amigos
            if num_amigos < min_amigos:
                min_amigos = num_amigos

        promedio_amigos = total_amistades / len(agentes_vivos) if agentes_vivos else 0
        porcentaje_con_amigos = (agentes_con_amigos / len(agentes_vivos) * 100) if agentes_vivos else 0

        #20260201 Elimino Reportar solo si hay cambios significativos

        # Verificar reciprocidad de amistades
        if self.model.schedule.steps % 1000 == 0:
            amistades_no_reciprocas = 0
            for agente in agentes_vivos:
                for amigo in agente.amigos:
                    if hasattr(amigo, 'is_alive') and amigo.is_alive:
                        # Verificar que la amistad sea recíproca
                        soy_amigo = False
                        for amigo_de_amigo in amigo.amigos:
                            if hasattr(amigo_de_amigo, 'unique_id') and amigo_de_amigo.unique_id == agente.unique_id:
                                soy_amigo = True
                                break
                        if not soy_amigo:
                            amistades_no_reciprocas += 1

            #20260201 Elimino if amistades_no_reciprocas > 0:

# ======================================================================
# 🆕 MÉTODO MODIFICADO: REESCRIBIR step() DEL AGENTE PARA IMPLEMENTAR REGLAS DE FLUJO
# ======================================================================
# CAMBIO CRÍTICO: Reestructurar para asegurar que biología (hazard) siempre se ejecute
# ======================================================================
# 20260129 se elimina _calcular_probabilidad_interaccion

# ======================================================================
# 2. CLASE MODEL - MODIFICADA CON EDAD OBJETIVO, MÉTRICAS DE DESIGUALDAD
# Y DENSIDAD POBLACIONAL
# ======================================================================

class MaslowModel(Model):
    def _f_razon(self, r):
        """20261204: transforma la razón valor/vara en el término de la fórmula. "log_piso" (histórico):
        log(max(1e-3, r)), de -6.9 a +infinito. "acotado": (r - 1)/(r + 1) = tanh(log(r)/2), de -1 (r = 0) a +1
        (r infinita), 0 en la vara; es el mismo logaritmo, comprimido de forma simétrica y sin piso."""
        if self.termino_modo == 'acotado':
            return (r - 1.0) / (r + 1.0)
        return log(max(1e-3, r))

    def _razon_energia_global(self):
        """20261205 (4) (RAZON_LOCAL_ABSOLUTA "global"): Energía renovable total del mundo / suma de los umbrales de
        Energía de todos los vivos. Se calcula una vez por tick."""
        tick = self.schedule.steps
        if getattr(self, '_rla_tick', None) != tick:
            self._rla_tick = tick
            oferta = sum(self.recursos_renovables.values())
            demanda = sum(a.umbral_energia_personal for a in self.get_agentes_vivos())
            self._rla_valor = (oferta + 1e-6) / (demanda + 1e-6)
        return self._rla_valor

    def _p_punto_neutro_edad(self, D, agente, tipo):
        """20261205 (PUNTO_NEUTRO_EDAD, idea del usuario): el punto neutro, probabilidad cero, es la mediana de D de
        los agentes de la misma vecindad de edad (su edad en años ± 2), con el D de su última evaluación.
        P = 2·max(0, σ(D − m) − 0.5): cero para quien está igual o mejor que la mediana de sus vecinos de edad,
        crece hasta 1 para quien está peor. tipo 'muerte' usa D de muerte (más alto = peor); 'repro' usa D de
        reproducción (más alto = mejor), así que la probabilidad crece para quien está mejor que la mediana."""
        tick = self.schedule.steps
        if getattr(self, '_pne_tick', None) != tick:
            self._pne_tick = tick
            self._pne_cache = {}
            self._pne_por_anio = {'muerte': {}, 'repro': {}}
            for a in self.get_agentes_vivos():
                _y = int(a.age // 365)
                for _t, _att in (('muerte', '_D_ult_muerte'), ('repro', '_D_ult_repro')):
                    _v = getattr(a, _att, None)
                    if _v is not None:
                        self._pne_por_anio[_t].setdefault(_y, []).append(_v)
        y = int(agente.age // 365)
        clave = (tipo, y)
        if clave not in self._pne_cache:
            vals = []
            for _y in range(y - 2, y + 3):
                vals.extend(self._pne_por_anio[tipo].get(_y, ()))
            vals.sort()
            n = len(vals)
            self._pne_cache[clave] = (vals[n // 2] if n % 2 else 0.5 * (vals[n // 2 - 1] + vals[n // 2])) if n else None
        m = self._pne_cache[clave]
        if m is None:
            m = D
        x = D - m
        s = 1.0 / (1.0 + exp(-x)) if x > -700 else 0.0
        return 2.0 * max(0.0, s - 0.5)

    def _a_semanal(self, p):
        """20261204: probabilidad del sorteo semanal. DIVISION_SEMANAL_52 True: p/52. 'exacta': 1-(1-p)^(1/52),
        p leída como anual. False: p tal cual (ya semanal)."""
        if self.division_semanal_52 == 'exacta':
            return 1.0 - (1.0 - min(p, 1.0)) ** (1.0 / 52.0)
        return p / self._divisor_semanal

    def __init__(self, N_AGENTS=100, EsperanzaVida=73, SDVida=12, Natalidad=37.12,
                 MaxCrias=0, MuerteNormal=True, MuerteProb=True, ConcentratedStart=False,
                 ConcentratedResources=False, GenerateGraphs=False, NeedsGrowthFactor=1.0E-4,
                 LIMIT_BY_MAX_TICKS=True, normalizacion_tipo="percentiles", edad_objetivo=33.5, **kwargs):  # 20261127: como DEFAULT_PARAMS

        # CORRECCIÓN COMPATIBILIDAD MESA 2.x/3.x
        super().__init__()

        # CORRECCIÓN MESA 3.x: next_id() fue eliminado; proveer implementación propia
        # que garantiza IDs únicos y crecientes independientemente de la versión de Mesa.
        self._id_counter = 0

        # Parámetros básicos
        self.num_agents = N_AGENTS
        self.grid = MultiGrid(kwargs.get("GridSize", DEFAULT_PARAMS["GridSize"]), kwargs.get("GridSize", DEFAULT_PARAMS["GridSize"]),
                              not bool(kwargs.get("MUNDO_PLANO", DEFAULT_PARAMS["MUNDO_PLANO"])))  # 20261124 (REV-7); 20261126: torus = no MUNDO_PLANO: ignoraba el GridSize pedido
        self.schedule = RandomActivation(self)
        self.running = True
        self.current_id = 0

        # Parámetros de simulación
        self.params = kwargs
        self.EsperanzaVida = EsperanzaVida  # Nota: aunque la variable se llama EsperanzaVida, ahora representa VidaPromedio
        self.SDVida = SDVida  # NetLogo usa 12 años por defecto
        self.Natalidad = Natalidad
        self.MuerteNormal = MuerteNormal
        self.MuerteProb = MuerteProb
        self.ConcentratedStart = ConcentratedStart
        self.ConcentratedResources = ConcentratedResources
        self.GenerateGraphs = GenerateGraphs
        self.NeedsGrowthFactor = NeedsGrowthFactor
        # 🐛 CORRECCIÓN DE BUG 2026-08-09 (mismo patrón que KillSwitch, encontrado
        # al auditar el archivo completo por instrucción del usuario): estos tres
        # también leían SIEMPRE de DEFAULT_PARAMS, ignorando cualquier valor
        # pasado a la simulación. Ninguna corrida hecha hasta ahora intentó
        # cambiar vision/RecursosNoRenovables/ProbabilidadReproduccion desde su
        # default, así que no invalida resultados previos — pero el bug era real.
        self.vision_radius = kwargs.get("vision", DEFAULT_PARAMS["vision"])
        self.RecursosNoRenovables = kwargs.get("RecursosNoRenovables", DEFAULT_PARAMS["RecursosNoRenovables"])
        self.ProbabilidadReproduccion = kwargs.get("ProbabilidadReproduccion", DEFAULT_PARAMS["ProbabilidadReproduccion"])
        # 🐛 CORRECCIÓN DE BUG 2026-08-09 (decidida con el usuario): antes leía
        # SIEMPRE de DEFAULT_PARAMS, ignorando en silencio cualquier valor de
        # KillSwitch pasado a la simulación — mismo patrón de bug que ya se
        # había encontrado y corregido con normalizacion_tipo. Todas las
        # corridas hechas hasta ahora corrieron con KillSwitch=True sin que
        # nadie lo hubiera podido apagar aunque lo intentara.
        self.KillSwitch = kwargs.get("KillSwitch", DEFAULT_PARAMS["KillSwitch"])
        self.energiaminima = kwargs.get("energiaminima", 10)
        self.disminucion = kwargs.get("disminucion", DEFAULT_PARAMS["disminucion"])
        self.ReproduccionSexual = kwargs.get("ReproduccionSexual", DEFAULT_PARAMS["ReproduccionSexual"])  # 20261128: antes True por omisión aquí y False en DEFAULT_PARAMS
        # 20260708 BUG-FIX: leer de kwargs con fallback a DEFAULT_PARAMS (era 0.5 hardcoded)
        self.prob_ruleta = float(kwargs.get("prob_ruleta", DEFAULT_PARAMS.get("prob_ruleta", 0.1)))
        self.umbral_interacciones = kwargs.get("UMBRAL_INTERACCIONES", 5)
        # ======================================================================
        # 20260716 FIX-J: conectar parámetros que estaban INERTES.
        # ----------------------------------------------------------------------
        # MOTIVO: MAX_CONTACTOS (24 del menú) y UMBRAL_AMISTAD_NETLOGO (25) eran
        #   configurables por el usuario y quedaban registrados en el CSV de
        #   parámetros vía getattr(model, 'max_contactos', 100), pero el atributo
        #   NUNCA se asignaba: el modelo caía siempre al default del getattr y el
        #   agente usaba un 100 hardcodeado. Cambiar el parámetro no tenía efecto.
        # ======================================================================
        self.max_contactos = kwargs.get("MAX_CONTACTOS", 100)
        self.umbral_amistad_netlogo = kwargs.get("UMBRAL_AMISTAD_NETLOGO", 30)
        # ======================================================================
        # 20260716 FIX-M2: umbral de amistad emergente por percentil.
        # ----------------------------------------------------------------------
        # MOTIVO: los umbrales previos eran constantes hardcodeadas sin sustento.
        #   El NetLogo original (20260212, `interactuar`) exigía buffer lleno
        #   (>=100 contactos) y frecuencia >=30; al traducirse a Python alguien
        #   los redujo a 10 y 5 ("umbrales reducidos") para forzar amistades que
        #   no aparecían. Ninguno de los cuatro valores tiene justificación, y
        #   los del NetLogo estaban calibrados para un conteo de UN CONTACTO POR
        #   TICK — régimen abandonado en FIX-L3, que cuenta por episodio de
        #   encuentro. Con el nuevo conteo las frecuencias reales van de 1 a 21
        #   (piloto 20260716205233), de modo que 30 sería inalcanzable y 5 se
        #   cumple con holgura: ningún valor fijo es transferible.
        # CAMBIO: el umbral se calcula como el percentil P de la distribución
        #   poblacional de frecuencias de contacto, recalculado periódicamente.
        #   Semántica: "somos amigos si nos encontramos mucho más seguido de lo
        #   que se encuentra la gente típica en esta población, en este momento".
        # COHERENCIA ARQUITECTÓNICA: es el mismo criterio que ya usan Rm y Rr,
        #   que normalizan sus 9 factores contra la distribución poblacional
        #   (ver normalizacion_tipo). El umbral de amistad era la única pieza
        #   del modelo con un número fijo.
        # ADVERTENCIA METODOLÓGICA: altera el comportamiento demográfico. Las
        #   corridas previas al 20260716 no son comparables.
        # ======================================================================
        self.umbral_amistad_tipo = kwargs.get("UMBRAL_AMISTAD_TIPO", "percentil")
        self.umbral_amistad_percentil = kwargs.get("UMBRAL_AMISTAD_PERCENTIL", 90)
        self.umbral_amistad_minimo = kwargs.get("UMBRAL_AMISTAD_MINIMO", 2)
        # ======================================================================
        # 20260717 FIX-P2: ventana de olvido de amistades.
        # ----------------------------------------------------------------------
        # MOTIVO: hasta el 20260717 las amistades sólo se creaban, nunca se
        #   perdían. El umbral por percentil (FIX-M) regula el RITMO de formación
        #   pero no un techo: como no hay salida, el número de amigos por agente
        #   crece sin límite. Medido en 3000 ticks con edad=25:
        #     P=90 -> mediana 11 amigos/agente, máx 28, ritmo ~120 por 500 ticks
        #     P=97 -> mediana  7 amigos/agente, máx 14, ritmo  ~46 por 500 ticks
        #   En ambos casos el ritmo se mantiene plano hasta el final: subir P
        #   reduce la pendiente, no la elimina. A 16000 ticks (duración típica
        #   de una corrida sin tope) se acumularían decenas de amigos por agente,
        #   incompatible con el círculo de confianza de Dunbar (1996), ya citado
        #   en el Cap. 3, y con la premisa de asentamiento fundacional.
        # CAMBIO: una amistad requiere mantenimiento. Si dos amigos no se
        #   reencuentran en AMISTAD_OLVIDO_TICKS, el vínculo se disuelve. No hay
        #   ruptura ni conflicto: la amistad se enfría.
        # COHERENCIA: si el contacto se define por reencuentro (FIX-L3), la
        #   amistad se sostiene por reencuentro. El número de amigos deja de ser
        #   una constante impuesta y pasa a ser un EQUILIBRIO EMERGENTE entre
        #   formación y pérdida, que es lo que el modelo debe producir.
        # ======================================================================
        # ======================================================================
        # 20260717 FIX-Q2: el olvido también es emergente.
        # ----------------------------------------------------------------------
        # MOTIVO: FIX-P introdujo la pérdida de amistad con una ventana fija de
        #   365 ticks. Ese 365 es exactamente el tipo de constante arbitraria que
        #   el modelo viene eliminando: no está anclada a nada y reintroduce por
        #   la puerta de atrás el problema que FIX-M resolvió en la formación.
        # CAMBIO: el umbral de olvido se calcula, como el de formación, sobre la
        #   distribución poblacional de frecuencias de contacto — pero en el
        #   extremo bajo. Semántica: "dejamos de ser amigos si nos vemos menos
        #   que los que menos se ven". La ventana temporal fija se conserva como
        #   brazo de contraste (AMISTAD_OLVIDO_TIPO = "fijo").
        # COHERENCIA: el modelo queda con un solo criterio en toda su
        #   arquitectura — Rm/Rr, formación de amistad y olvido de amistad se
        #   miden contra la distribución poblacional del momento.
        # ======================================================================
        self.amistad_olvido_tipo = kwargs.get("AMISTAD_OLVIDO_TIPO", "percentil")
        self.amistad_medida = kwargs.get("AMISTAD_MEDIDA", DEFAULT_PARAMS["AMISTAD_MEDIDA"])  # 20261128
        self.amistad_olvido_percentil = kwargs.get("AMISTAD_OLVIDO_PERCENTIL", 10)
        self.amistad_olvido_ticks = kwargs.get("AMISTAD_OLVIDO_TICKS", 365)
        # ======================================================================
        # 20260717 FIX-R2: cupo de amistades tipo Dunbar (ver FIX-R en DEFAULT_PARAMS).
        # ----------------------------------------------------------------------
        # MOTIVO: el olvido por frecuencia (FIX-P/Q) limpia amistades frías pero
        #   no impone techo: un agente muy gregario acumula amigos sin límite. El
        #   cupo aporta la capacidad social limitada (Dunbar 1996, ya citado en el
        #   Cap. 3). No es una constante: emerge de la relación contactos↔amigos
        #   observada en la propia población, por deciles de contactos, y se
        #   recalcula cada 7 ticks. Modo suave: al bajar el cupo no se expulsa de
        #   golpe; el recorte es de un amigo (el más frío) por ciclo.
        # ======================================================================
        self.cupo_amistad_activo = kwargs.get("CUPO_AMISTAD_ACTIVO", True)
        self.cupo_amistad_deciles = kwargs.get("CUPO_AMISTAD_DECILES", 10)
        self.amistad_gracia_ticks = kwargs.get("AMISTAD_GRACIA_TICKS", DEFAULT_PARAMS["AMISTAD_GRACIA_TICKS"])
        self.amistad_gracia_frac = kwargs.get("AMISTAD_GRACIA_FRAC", DEFAULT_PARAMS["AMISTAD_GRACIA_FRAC"])
        self.cupo_recorte_por_ciclo = kwargs.get("CUPO_RECORTE_POR_CICLO", 1)
        # 20260721 FIX-W (interruptor de transmutación): ver DEFAULT_PARAMS.
        self.transmutation_switch = kwargs.get("TRANSMUTATION_SWITCH", True)
        # 20261006 (decidido con el usuario): escala del consumo metabólico y de movimiento de
        # seguridad, social y estima (10.0 = proporción de la pirámide de Maslow). Ver DEFAULT_PARAMS.
        self.escala_consumo_piramide = kwargs.get("ESCALA_CONSUMO_PIRAMIDE", DEFAULT_PARAMS["ESCALA_CONSUMO_PIRAMIDE"])
        self.escala_renovables_por_era = kwargs.get("ESCALA_RENOVABLES_POR_ERA", DEFAULT_PARAMS["ESCALA_RENOVABLES_POR_ERA"])
        self.estima_dias_cruce = kwargs.get("ESTIMA_DIAS_POR_CRUCE_UMBRAL", DEFAULT_PARAMS["ESTIMA_DIAS_POR_CRUCE_UMBRAL"])
        self._estima_cruces = {'eventos': 0, 'cantidad': 0.0}
        # 20261008: bono de estima adaptativo por grupo (ver DEFAULT_PARAMS). `_estima_acum` guarda, por
        # grupo (menor de 12 años / adulto), los agente-días ('ad') y los cruces ('cr') acumulados.
        self.estima_bono_adaptativo = bool(kwargs.get("ESTIMA_BONO_ADAPTATIVO", DEFAULT_PARAMS["ESTIMA_BONO_ADAPTATIVO"]))
        self._estima_acum = {'menor': {'ad': 0, 'cr': 0}, 'adulto': {'ad': 0, 'cr': 0}}
        self._estima_dias_ultimo = {'menor': 0.0, 'adulto': 0.0}
        # 20261008: extracción cooperativa (ver DEFAULT_PARAMS). `_extracciones_tick` guarda, por
        # (tipo 'R' renovable / 'N' no renovable, posición del parche), qué agentes extrajeron hoy y cuánto.
        self.extraccion_cooperativa = bool(kwargs.get("EXTRACCION_COOPERATIVA", DEFAULT_PARAMS["EXTRACCION_COOPERATIVA"]))
        self._extracciones_tick = {}
        self._coop = {'eventos': 0, 'extra_renovable': 0.0, 'extra_no_renovable': 0.0, 'n_max': 0,
                      'limitado_por_parche': 0}
        # 20261009: totales del bono al donador (solo escritura, para el resumen)
        self._donador_bono = {'eventos': 0, 'cantidad': 0.0}
        # 20261010: diseño de parches y tecnología (ver DEFAULT_PARAMS)
        self.factor_emergente = bool(kwargs.get("FACTOR_EMERGENTE", DEFAULT_PARAMS["FACTOR_EMERGENTE"]))
        self.reposicion_logistica = bool(kwargs.get("REPOSICION_LOGISTICA", DEFAULT_PARAMS["REPOSICION_LOGISTICA"]))
        self.paquetes_renovables = bool(kwargs.get("PAQUETES_RENOVABLES", DEFAULT_PARAMS["PAQUETES_RENOVABLES"]))
        self.metabolismo_crece = bool(kwargs.get("METABOLISMO_CRECE", DEFAULT_PARAMS["METABOLISMO_CRECE"]))
        self.g_renovable = float(kwargs.get("REPOSICION_RENOVABLE_G", DEFAULT_PARAMS["REPOSICION_RENOVABLE_G"]))
        self.renovables_factor = float(kwargs.get("RENOVABLES_FACTOR", DEFAULT_PARAMS["RENOVABLES_FACTOR"]))
        self.g_renovable *= self.renovables_factor          # 20261126: ver RENOVABLES_FACTOR
        self.costo_base = 1.0
        self._piso_renovable = 1.0 if self.reposicion_logistica else 0.0
        self._F = 1.0                 # factor F[t]
        self._F_parche = {}           # factor F del día en que cada parche no renovable llegó a su nivel actual
        self._C_nr_acum = 0.0         # unidades extraídas de no renovables desde el inicio
        self._X_nr_tick = 0.0         # ... y hoy
        self._X_ren_tick = 0.0        # unidades extraídas de renovables hoy
        self._gamma_hist = []         # últimos 30 γ (para D suavizado)
        self._flujo = {'energia_renov': 0.0, 'energia_metab': 0.0, 'energia_mov': 0.0, 'energia_pago_nr': 0.0}
        self._flujo_prev = dict(self._flujo)
        self._v10 = {'x_nr': 0.0, 'x_ren': 0.0}
        self._adopciones = {'extraccion': 0, 'descendencia': 0, 'regalo': 0, 'comercio': 0}
        self._ult_capacidad_carga = {'N_estrella': 0.0, 'frac_parches_vivos': 1.0, 'u_obs': 0.0}
        self.mercado_costo_local = bool(kwargs.get("MERCADO_COSTO_LOCAL", DEFAULT_PARAMS["MERCADO_COSTO_LOCAL"]))
        self._parches_nr_activos = []   # [(posicion, costo por unidad, stock entero)] de los no renovables con stock
        self._orden_parches_cache = {}  # posicion -> parches ordenados por costo todo incluido desde ahí
        self._orden_global = None       # parches ordenados solo por costo por unidad
        self.tecnologia_modo = str(kwargs.get("TECNOLOGIA_MODO", DEFAULT_PARAMS["TECNOLOGIA_MODO"]))
        self.movimiento_crece = bool(kwargs.get("MOVIMIENTO_CRECE", DEFAULT_PARAMS["MOVIMIENTO_CRECE"]))
        self.eleccion_costo_total = bool(kwargs.get("ELECCION_COSTO_TOTAL", DEFAULT_PARAMS["ELECCION_COSTO_TOTAL"]))
        self.mercado_recargo = bool(kwargs.get("MERCADO_RECARGO", DEFAULT_PARAMS["MERCADO_RECARGO"]))
        self.renovable_por_unidad = bool(kwargs.get("RENOVABLE_POR_UNIDAD", DEFAULT_PARAMS["RENOVABLE_POR_UNIDAD"]))
        self.destino_renovable_extraible = bool(kwargs.get("DESTINO_RENOVABLE_EXTRAIBLE", DEFAULT_PARAMS["DESTINO_RENOVABLE_EXTRAIBLE"]))
        self.densidad_modo = str(kwargs.get("DENSIDAD_MODO", DEFAULT_PARAMS["DENSIDAD_MODO"]))  # 20261201
        self.formula_menores_basica = bool(kwargs.get("FORMULA_MENORES_BASICA", DEFAULT_PARAMS["FORMULA_MENORES_BASICA"]))  # 20261201
        self.anclaje_demografico = bool(kwargs.get("ANCLAJE_DEMOGRAFICO", DEFAULT_PARAMS["ANCLAJE_DEMOGRAFICO"]))  # 20261204
        _mpc = kwargs.get("MUERTE_PUNTO_CERO", DEFAULT_PARAMS["MUERTE_PUNTO_CERO"])  # 20261201; 20261204 None = según anclaje
        self.muerte_punto_cero = str(_mpc) if _mpc is not None else ('calibrada' if self.anclaje_demografico else 'logistica')
        # 20261202: modo "calibrada" (ver DEFAULT_PARAMS). c sale de la probabilidad anual en D = 0 con sorteo semanal.
        self.muerte_base_anual = float(kwargs.get("MUERTE_BASE_ANUAL", DEFAULT_PARAMS["MUERTE_BASE_ANUAL"]))
        self.muerte_pendiente_b = float(kwargs.get("MUERTE_PENDIENTE_B", DEFAULT_PARAMS["MUERTE_PENDIENTE_B"]))
        self.repro_base_anual = float(kwargs.get("REPRO_BASE_ANUAL", DEFAULT_PARAMS["REPRO_BASE_ANUAL"]))
        _h = 1.0 - (1.0 - self.muerte_base_anual) ** (1.0 / 52.0)
        self.muerte_c = log((1.0 - _h) / _h)
        _rc = kwargs.get("REPRO_C", DEFAULT_PARAMS["REPRO_C"])
        self._repro_base_propia = (_rc is not None) or self.repro_base_anual > 0   # 20261202: sin corrección por dilución
        if _rc is not None:
            self.repro_c = float(_rc)
        elif self.repro_base_anual > 0:
            _hr = 1.0 - (1.0 - self.repro_base_anual) ** (1.0 / 52.0)
            self.repro_c = -log((1.0 - _hr) / _hr)   # logit de la probabilidad semanal de reproducirse con D = 0
        else:
            self.repro_c = self.muerte_c               # simétrica: P_repro(D) = 1 - P_muerte(D)
        _d52 = kwargs.get("DIVISION_SEMANAL_52", DEFAULT_PARAMS["DIVISION_SEMANAL_52"])  # 20261204
        if isinstance(_d52, str):
            _d52 = _d52.strip().lower() not in ('false', '0', '', 'none')
        self.division_semanal_52 = (self.muerte_punto_cero != 'calibrada') if _d52 is None else bool(_d52)
        if str(kwargs.get("DIVISION_SEMANAL_52", DEFAULT_PARAMS["DIVISION_SEMANAL_52"])).strip().lower() == 'exacta':
            self.division_semanal_52 = 'exacta'
        self._divisor_semanal = 52.0 if self.division_semanal_52 else 1.0
        # 20261204: TERMINO_MODO y PROTECCION_UMBRAL_PROPIO (ver DEFAULT_PARAMS)
        self.termino_modo = str(kwargs.get("TERMINO_MODO", DEFAULT_PARAMS["TERMINO_MODO"])).strip().lower()
        _pup = kwargs.get("PROTECCION_UMBRAL_PROPIO", DEFAULT_PARAMS["PROTECCION_UMBRAL_PROPIO"])
        self.proteccion_umbral_propio = (_pup.strip().lower() not in ('false', '0', '')) if isinstance(_pup, str) else bool(_pup)
        _al = kwargs.get("ABUNDANCIA_LOCAL", DEFAULT_PARAMS["ABUNDANCIA_LOCAL"])  # 20261205
        self.abundancia_local = (_al.strip().lower() not in ('false', '0', '')) if isinstance(_al, str) else bool(_al)
        _ls = kwargs.get("LAPLACE_SATISFACTORES", DEFAULT_PARAMS["LAPLACE_SATISFACTORES"])  # 20261205 (4)
        self.laplace_satisfactores = (_ls.strip().lower() not in ('false', '0', '')) if isinstance(_ls, str) else bool(_ls)
        _rla = kwargs.get("RAZON_LOCAL_ABSOLUTA", DEFAULT_PARAMS["RAZON_LOCAL_ABSOLUTA"])  # 20261205 (4)
        _rla = str(_rla).strip().lower()
        self.razon_local_absoluta = _rla if _rla in ('global', 'propio') else False
        _b = lambda v: (v.strip().lower() not in ('false', '0', '')) if isinstance(v, str) else bool(v)
        self.cuidado_padres = _b(kwargs.get("CUIDADO_PADRES", DEFAULT_PARAMS["CUIDADO_PADRES"]))  # 20261205
        self.punto_neutro_edad = _b(kwargs.get("PUNTO_NEUTRO_EDAD", DEFAULT_PARAMS["PUNTO_NEUTRO_EDAD"]))  # 20261205
        self.gestacion_dias = int(kwargs.get("GESTACION_DIAS", DEFAULT_PARAMS["GESTACION_DIAS"]))  # 20261202 (noche)
        self.infecundidad_posparto_dias = int(kwargs.get("INFECUNDIDAD_POSPARTO_DIAS", DEFAULT_PARAMS["INFECUNDIDAD_POSPARTO_DIAS"]))  # 20261203
        self.destino_anticipa_celda = bool(kwargs.get("DESTINO_ANTICIPA_CELDA", DEFAULT_PARAMS["DESTINO_ANTICIPA_CELDA"]))  # 20261201
        self.densidad_penaliza_satisfactores = bool(kwargs.get("DENSIDAD_PENALIZA_SATISFACTORES", DEFAULT_PARAMS["DENSIDAD_PENALIZA_SATISFACTORES"]))
        self.densidad_penalizacion_mult = float(kwargs.get("DENSIDAD_PENALIZACION_MULT", DEFAULT_PARAMS["DENSIDAD_PENALIZACION_MULT"]))
        self.densidad_umbral_dinamico = bool(kwargs.get("DENSIDAD_UMBRAL_DINAMICO", DEFAULT_PARAMS["DENSIDAD_UMBRAL_DINAMICO"]))
        self._umbral_densidad_dinamico = None   # se calcula cada día en _actualizar_umbral_densidad (None = usar el fijo)
        self._densidad_media_sd = (0.0, 0.0)
        self._gamma_prev = 0.0          # γ del día anterior (para el rellenado de parches en modo tau)
        self._cum_global = None         # costo acumulado de las q unidades más baratas del sistema
        self._cum_pos_cache = {}        # posicion -> (costo de unidades, suma de distancias, parches usados) acumulados
        # 20261014: contadores de diagnóstico de la cosecha (solo lectura; se vuelcan cada 10 días)
        self._diag = {'ren_ev': 0, 'ren_unid': 0.0, 'ren_fallos': 0, 'ren_parches_dia': 0, 'nr_ev': 0, 'nr_fallos': 0, 'pasos': 0,
                      'ren_ev_op': 0, 'ren_fallos_op': 0}
        self._ren_parches_dia = set()
        self._diag_prev_nec = {}
        self._diag_prev_ventas = 0
        # 20261004: contadores acumulados del mercado de seguridad entre agentes
        # (ventas, Security entregada q, energía pagada E, Security creada por
        # transmutación). Se vuelcan en `mercado_seguridad_S*.csv`.
        self._mercado_acum = {'ventas': 0, 'q': 0.0, 'E': 0.0, 'seg_creada': 0.0, 'utilidad': 0.0, 'rechazos_techo': 0}
        # 20260729 FIX-X (volcado periódico y paro por señal): ver DEFAULT_PARAMS.
        self.flush_cada_ticks = kwargs.get("FLUSH_CADA_TICKS", 1000)
        self.stop_signal_file = kwargs.get("STOP_SIGNAL_FILE", "DETENER.txt")
        # 20260730: interruptores del diseño 2x2 (FIX-Y x costo de movimiento). Ver DEFAULT_PARAMS.
        self.fix_y_proteccion_activa = kwargs.get("FIX_Y_PROTECCION_ACTIVA", False)
        self.costo_movimiento_vectorial = kwargs.get("COSTO_MOVIMIENTO_VECTORIAL", DEFAULT_PARAMS["COSTO_MOVIMIENTO_VECTORIAL"])
        self.factor_edad_consumo = bool(kwargs.get("FACTOR_EDAD_CONSUMO", DEFAULT_PARAMS["FACTOR_EDAD_CONSUMO"]))  # 20261130
        self.vecindad_intercambio = kwargs.get("VECINDAD_INTERCAMBIO", DEFAULT_PARAMS["VECINDAD_INTERCAMBIO"])
        assert self.vecindad_intercambio in ("moore", "von_neumann", "moore2"), self.vecindad_intercambio
        self.hazard_disparo_modo = kwargs.get("HAZARD_DISPARO_MODO", DEFAULT_PARAMS["HAZARD_DISPARO_MODO"])
        # 20260801 FIX-AD (sorteo de reproducción restringido a edad reproductiva): ver DEFAULT_PARAMS.
        self.fix_ad_repro_restringida_edad = kwargs.get("FIX_AD_REPRO_RESTRINGIDA_EDAD", False)
        # 20260803 FIX-AE (mortalidad por logística sobre razones contra la población semilla): ver DEFAULT_PARAMS.
        self.fix_ae_mortalidad_logistica = kwargs.get("FIX_AE_MORTALIDAD_LOGISTICA", DEFAULT_PARAMS["FIX_AE_MORTALIDAD_LOGISTICA"])
        # 20260805 FIX-AF (reproducción por logística sobre razones contra la población semilla): ver DEFAULT_PARAMS.
        self.fix_af_reproduccion_logistica = kwargs.get("FIX_AF_REPRODUCCION_LOGISTICA", DEFAULT_PARAMS["FIX_AF_REPRODUCCION_LOGISTICA"])
        # 20260817: modo de coetaneidad (comoda/bandas_comoda/producto_plano/producto_bandas) -- ver DEFAULT_PARAMS.
        self.coetaneidad_modo = kwargs.get("COETANEIDAD_MODO", DEFAULT_PARAMS.get("COETANEIDAD_MODO", "bandas_comoda"))
        if self.coetaneidad_modo is None:  # 20261204: derivado del anclaje
            self.coetaneidad_modo = "bandas_vecinas" if self.anclaje_demografico else "promedio_vecinas"
        self.peso_fundadores_modo = kwargs.get("PESO_FUNDADORES", DEFAULT_PARAMS["PESO_FUNDADORES"])  # 20261203
        self.peso_vara_fundadores = 1.0
        self.cohorte_anterior_historica = bool(kwargs.get("COHORTE_ANTERIOR_HISTORICA", DEFAULT_PARAMS["COHORTE_ANTERIOR_HISTORICA"]))  # 20261203
        self.historico_generacion_y_franja = {}  # generación -> franja -> medianas de cuando esa generación tuvo esa edad
        # 20260817 (3/3): diagnóstico opcional de "vara ganadora" en modo
        # comoda/bandas_comoda -- ver _termino_coetaneidad. Apagado por
        # default, no toca el sorteo ni el resultado, solo instrumenta.
        self.diagnostico_vara_ganadora = kwargs.get("DIAGNOSTICO_VARA_GANADORA", False)
        # 20260810: muerte puramente mecánica (solo agotamiento de energía) — ver DEFAULT_PARAMS.
        self.muerte_solo_energia = kwargs.get("MUERTE_SOLO_ENERGIA", DEFAULT_PARAMS["MUERTE_SOLO_ENERGIA"])
        _emu = kwargs.get("EDAD_MAXIMA_UNIFORME", DEFAULT_PARAMS["EDAD_MAXIMA_UNIFORME"])  # 20261206
        if isinstance(_emu, str):
            _emu = None if _emu.strip().lower() in ('', 'none', 'false') else [float(x) for x in _emu.replace('[', '').replace(']', '').split(',')]
        self.edad_maxima_uniforme = list(_emu) if _emu else None
        self.costo_parto_en_umbral = _b(kwargs.get("COSTO_PARTO_EN_UMBRAL", DEFAULT_PARAMS["COSTO_PARTO_EN_UMBRAL"]))  # 20261209
        # 20261210: NeedsGrowthFactor separado según lo que representa (ver DEFAULT_PARAMS)
        self.metabolismo_crece_pib = _b(kwargs.get("METABOLISMO_CRECE_PIB", DEFAULT_PARAMS["METABOLISMO_CRECE_PIB"]))
        self.velocidad_tasa = float(kwargs.get("VELOCIDAD_TASA", DEFAULT_PARAMS["VELOCIDAD_TASA"]))
        self.tasa_olvido = float(kwargs.get("TASA_OLVIDO", DEFAULT_PARAMS["TASA_OLVIDO"]))
        self.gestacion_real = _b(kwargs.get("GESTACION_REAL", DEFAULT_PARAMS["GESTACION_REAL"]))
        self.gestacion_real_cola = float(kwargs.get("GESTACION_REAL_COLA", DEFAULT_PARAMS["GESTACION_REAL_COLA"]))
        self.gestacion_dote_apartada = _b(kwargs.get("GESTACION_DOTE_APARTADA", DEFAULT_PARAMS["GESTACION_DOTE_APARTADA"]))
        self.memoria_sin_muertos = _b(kwargs.get("MEMORIA_SIN_MUERTOS", DEFAULT_PARAMS["MEMORIA_SIN_MUERTOS"]))  # 20261212
        # 20261214: ajustes a la amistad y la memoria (ver DEFAULT_PARAMS)
        self.valor_dano_completo = _b(kwargs.get("VALOR_DANO_COMPLETO", DEFAULT_PARAMS["VALOR_DANO_COMPLETO"]))
        self.valor_en_energia = _b(kwargs.get("VALOR_EN_ENERGIA", DEFAULT_PARAMS["VALOR_EN_ENERGIA"]))
        self.amistad_cierre_por_muerte = _b(kwargs.get("AMISTAD_CIERRE_POR_MUERTE", DEFAULT_PARAMS["AMISTAD_CIERRE_POR_MUERTE"]))
        self.amistad_sale_valor_negativo = _b(kwargs.get("AMISTAD_SALE_VALOR_NEGATIVO", DEFAULT_PARAMS["AMISTAD_SALE_VALOR_NEGATIVO"]))
        self.registro_cupo_semanal = _b(kwargs.get("REGISTRO_CUPO_SEMANAL", DEFAULT_PARAMS["REGISTRO_CUPO_SEMANAL"]))
        self._cupo_perdidas_semana = 0  # amistades perdidas por cupo desde la última fila semanal
        self.costo_parto_real = _b(kwargs.get("COSTO_PARTO_REAL", DEFAULT_PARAMS["COSTO_PARTO_REAL"]))  # 20261207
        self.exigencia_cascada_menores = _b(kwargs.get("EXIGENCIA_CASCADA_MENORES", DEFAULT_PARAMS["EXIGENCIA_CASCADA_MENORES"]))  # 20261207
        _dep = kwargs.get("DEPENDENCIA_INFANTIL_ANIOS", DEFAULT_PARAMS["DEPENDENCIA_INFANTIL_ANIOS"])  # 20261207
        self.dependencia_infantil_dias = float(_dep) * 365 if _dep not in (None, "", "None") else None
        _k = kwargs.get("MONOANCLA_K", DEFAULT_PARAMS["MONOANCLA_K"])  # 20261207
        self.monoancla_k = float(_k) if _k not in (None, "", "None") else None
        _ucp = kwargs.get("UMBRAL_CRECE_PIB", DEFAULT_PARAMS["UMBRAL_CRECE_PIB"])  # 20261208 D1; 20261209 "sustituye"
        self.umbral_crece_pib = _ucp if _ucp in ('sustituye', 'complemento') else _b(_ucp)
        self.pib_tasa_anual = 0.0
        self._trab_dia = {"R": set(), "N": set()}  # 20261209: agentes que extrajeron hoy (días de trabajo, reporte)
        self.reproduccion_sin_sorteo = _b(kwargs.get("REPRODUCCION_SIN_SORTEO", DEFAULT_PARAMS["REPRODUCCION_SIN_SORTEO"]))  # 20261208
        # 20260809/10: dote unificada fundadores/nacidos — ver DEFAULT_PARAMS.
        self.stock_inicial_fundadores = kwargs.get("STOCK_INICIAL_FUNDADORES", DEFAULT_PARAMS["STOCK_INICIAL_FUNDADORES"])
        # 20261101 (OFAT nuevo): análogo, exclusivo de los nacidos durante la corrida — ver DEFAULT_PARAMS.
        self.stock_inicial_nacidos = kwargs.get("STOCK_INICIAL_NACIDOS", DEFAULT_PARAMS["STOCK_INICIAL_NACIDOS"])
        self.regla_parto = str(kwargs.get("REGLA_PARTO", DEFAULT_PARAMS["REGLA_PARTO"]))
        if self.regla_parto not in ("original", "dote"):
            raise ValueError(f"REGLA_PARTO desconocida: {self.regla_parto}")
        self.tecnologia_agente_fija = bool(kwargs.get("TECNOLOGIA_AGENTE_FIJA", DEFAULT_PARAMS["TECNOLOGIA_AGENTE_FIJA"]))
        self.tau_parches_fijo = bool(kwargs.get("TAU_PARCHES_FIJO", DEFAULT_PARAMS["TAU_PARCHES_FIJO"]))
        self.velocidad_modo = str(kwargs.get("VELOCIDAD_MODO", DEFAULT_PARAMS["VELOCIDAD_MODO"]))
        self.velocidad_edad_inicio_dias = float(kwargs.get("VELOCIDAD_EDAD_INICIO", DEFAULT_PARAMS["VELOCIDAD_EDAD_INICIO"])) * 365
        self.velocidad_piso = float(kwargs.get("VELOCIDAD_PISO", DEFAULT_PARAMS["VELOCIDAD_PISO"]))
        if self.velocidad_modo not in ("infancia", "vejez", "marcha"):
            raise ValueError(f"VELOCIDAD_MODO desconocido: {self.velocidad_modo}")
        self.ruleta_rusa_activa = bool(kwargs.get("RULETA_RUSA_ACTIVA", DEFAULT_PARAMS["RULETA_RUSA_ACTIVA"]))
        self.regalos_menores_activos = bool(kwargs.get("REGALOS_MENORES_ACTIVOS", DEFAULT_PARAMS["REGALOS_MENORES_ACTIVOS"]))
        self.padres_iniciales_regla = kwargs.get("PADRES_INICIALES_REGLA", DEFAULT_PARAMS["PADRES_INICIALES_REGLA"])
        self.padres_iniciales_edad = tuple(kwargs.get("PADRES_INICIALES_EDAD", DEFAULT_PARAMS["PADRES_INICIALES_EDAD"]))
        self.padres_iniciales_dif_min = float(kwargs.get("PADRES_INICIALES_DIF_MIN", DEFAULT_PARAMS["PADRES_INICIALES_DIF_MIN"]))
        self.cascada_otros_familiares = bool(kwargs.get("CASCADA_OTROS_FAMILIARES", DEFAULT_PARAMS["CASCADA_OTROS_FAMILIARES"]))
        self.cascada_parches_al_final = bool(kwargs.get("CASCADA_PARCHES_AL_FINAL", DEFAULT_PARAMS["CASCADA_PARCHES_AL_FINAL"]))
        self.hermanos_red_estima = bool(kwargs.get("HERMANOS_RED_ESTIMA", DEFAULT_PARAMS["HERMANOS_RED_ESTIMA"]))
        self.otros_familiares_red = bool(kwargs.get("OTROS_FAMILIARES_RED", DEFAULT_PARAMS["OTROS_FAMILIARES_RED"]))
        self.mundo_plano = bool(kwargs.get("MUNDO_PLANO", DEFAULT_PARAMS["MUNDO_PLANO"]))
        _hu = kwargs.get("HERENCIA_UMBRALES", DEFAULT_PARAMS["HERENCIA_UMBRALES"])  # 20261127; 20261204 acepta "gradual"
        self.herencia_umbrales = 'gradual' if str(_hu).strip().lower() == 'gradual' else (str(_hu).strip().lower() not in ('false', '0', '') if isinstance(_hu, str) else bool(_hu))
        self.vinculo_activo = bool(kwargs.get("VINCULO_ACTIVO", DEFAULT_PARAMS["VINCULO_ACTIVO"]))
        self.vinculo_modo = str(kwargs.get("VINCULO_MODO", DEFAULT_PARAMS["VINCULO_MODO"])) if self.vinculo_activo else "ninguno"
        if self.vinculo_modo not in ("emergente", "parentesco", "ninguno"):
            raise ValueError(f"VINCULO_MODO desconocido: {self.vinculo_modo}")
        self.transmision_tecnologia = frozenset(x.strip() for x in str(kwargs.get("TRANSMISION_TECNOLOGIA", DEFAULT_PARAMS["TRANSMISION_TECNOLOGIA"])).split(",") if x.strip())
        if self.transmision_tecnologia - {"descendencia", "regalo", "comercio"}:
            raise ValueError("TRANSMISION_TECNOLOGIA admite descendencia, regalo, comercio")
        # 20260810 FIX-Z (b): ver DEFAULT_PARAMS.
        self.rutas_a_evaluar = kwargs.get("RUTAS_A_EVALUAR", DEFAULT_PARAMS["RUTAS_A_EVALUAR"])
        # Cupo vigente por decil de contactos; lo llena _actualizar_cupos_amistad().
        # Clave: índice de decil (0..deciles-1). Valor: cupo (int) de ese decil.
        self.cupo_por_decil = {}
        # Cortes de contactos que delimitan los deciles (se recalcula cada 7 ticks).
        self._cortes_deciles_contactos = []
        # Valor vigente del umbral de olvido; lo recalcula _actualizar_umbral_amistad().
        self.umbral_olvido_actual = 0
        # Valor vigente; se recalcula en _actualizar_umbral_amistad().
        self.umbral_amistad_actual = self.umbral_amistad_minimo
        # ======================================================================
        # 20260717 FIX-N1: instrumento de diagnóstico de rechazos de amistad.
        # ----------------------------------------------------------------------
        # MOTIVO: tras FIX-M (umbral emergente), el piloto 20260717095048 mostró
        #   que el umbral vigente oscila entre 2 y 7 y que 2311 observaciones de
        #   92 agentes distintos SUPERAN ese umbral (Frec_max >= Umbral_amistad),
        #   y aun así N_amigos nunca pasa de 1 en toda la corrida: las únicas
        #   amistades son las 17 sembradas en la inicialización, ninguna
        #   emergente. Descartados ya el conteo de contactos (FIX-L), la
        #   compuerta (FIX-M5) y el umbral (FIX-M6), el bloqueo tiene que estar
        #   DENTRO de _formar_amistades_netlogo(), entre la selección del
        #   candidato y el append.
        # CÓMO: cada rechazo incrementa un contador según su causa. El desglose
        #   se imprime con el reporte periódico y al cierre de la simulación.
        #   RETIRAR una vez identificado el defecto.
        # ======================================================================
        self.diag_amistad = {
            'llamadas': 0,          # veces que se invocó _formar_amistades_netlogo
            'sin_candidatos': 0,    # el agente no tenía contactos registrados
            'frec_baja': 0,         # candidato por debajo del umbral vigente
            'ya_amigo': 0,          # candidato ya estaba en la lista de amigos
            'no_en_schedule': 0,    # _get_agent_by_id no lo encontró
            'no_vivo': 0,           # candidato existe pero is_alive == False
            'sin_target': 0,        # ningún candidato del top-5 pasó los filtros
            'formadas': 0,          # amistades efectivamente creadas
            'perdidas': 0,          # 20260717 FIX-P3: amistades disueltas por olvido
            'perdidas_olvido': 0,   # 20260717 FIX-R3: disueltas por enfriamiento
            'perdidas_cupo': 0,     # 20260717 FIX-R3: disueltas por exceder el cupo
        }
        # ======================================================================
        # 20260716 INSTRUMENTO: diagnóstico de contactos.
        # DIAG_CONTACTOS_INTERVAL = 0 desactiva el registro (default en
        # producción). Un valor k > 0 vuelca una fila por agente vivo cada k
        # ticks a diagnostico_contactos_S*.csv, para calibrar con evidencia
        # MAX_CONTACTOS y el percentil del umbral de amistad emergente.
        # ======================================================================
        self.diag_contactos_interval = kwargs.get("DIAG_CONTACTOS_INTERVAL", 0)
        self.social_boost = kwargs.get("SocialBoost", 20)

        # CORRECCIÓN: Usar directamente el parámetro MaxCrias
        self.MaxCrias = MaxCrias

        self.LIMIT_BY_MAX_TICKS = LIMIT_BY_MAX_TICKS
        # NUEVO PARÁMETRO: Tipo de normalización
        self.normalizacion_tipo = normalizacion_tipo
        # NUEVO PARÁMETRO: Edad objetivo para promedio inicial
        self.edad_objetivo = edad_objetivo  # En años

        # NUEVO PARÁMETRO: Umbral de muertes para transición a fase dinámica
        #self.UMBRAL_MUERTES_KAPLAN_MEIER = kwargs.get("UMBRAL_MUERTES_KAPLAN_MEIER", 15)

        # NUEVOS PARÁMETROS DE OPTIMIZACIÓN
        self.data_collection_interval = kwargs.get("DATA_COLLECTION_INTERVAL", 30)
        self.global_averages_interval = kwargs.get("GLOBAL_AVERAGES_INTERVAL", 7)
        self.partial_save_interval = kwargs.get("PARTIAL_SAVE_INTERVAL", 2000)

        # NUEVO: Intervalo para cálculo de desigualdad
        self.INTERVALO_CALCULO_DESIGUALDAD = 30

        # NUEVO: Variables para Trucks y Persons - CORREGIDAS
        self.promedio_energy_recibida = 0.0
        self.promedio_security_recibida = 0.0
        self.promedio_energy_extraida = 0.0
        self.promedio_security_extraida = 0.0
        self.total_trucks = 0
        self.total_persons = 0

        # NUEVO: Variables para parches con mayor tránsito
        self.visitas_parches = {}  # Diccionario pos -> numero de visitas
        # OPT-4: diccionario unique_id -> agente para lookup O(1)
        self._agentes_dict = {}
        # OPT-7: conjunto de parches con al menos una visita
        self._parches_con_visitas = set()
        # OPT-11: intervalo configurable para calculo Rm/Rr (default 7 ticks)
        self.INTERVALO_RM_RR = kwargs.get("INTERVALO_RM_RR", 7)
        self.top_5_parches = []  # Lista de los 5 parches más visitados
        self.es_top_5 = set()  # Conjunto de posiciones que es top-5

        # NUEVO: Variables para Trucks y Persons
        self.promedio_energy_recibida = 0.0
        self.promedio_security_recibida = 0.0
        self.promedio_energy_extraida = 0.0
        self.promedio_security_extraida = 0.0
        self.total_trucks = 0
        self.total_wrench = 0  # CAMBIADO de total_persons a total_wrench

        # Estadísticas globales
        # ======================================================================
        # 20260716 FIX-A1: sim_start_time y sim_id_actual como parámetros
        # ----------------------------------------------------------------------
        # MOTIVO: El constructor generaba su propio timestamp con datetime.now().
        #   run_simulation_optimizada lo sobrescribía DESPUÉS (con el del lote),
        #   pero initialize_agents() —que corre DENTRO del constructor— ya había
        #   escrito las amistades iniciales usando el timestamp propio. Esas filas
        #   iban a relaciones_S0001_<ts_constructor>.csv, que merge_sim_files()
        #   nunca encontraba (busca el ts del lote) → archivos huérfanos y cero
        #   'amigo' en relaciones_ACUMULADO. Causa raíz de P8 "Sin amistades".
        # CAMBIO: se reciben por kwargs; el fallback a datetime.now() se conserva
        #   solo para uso interactivo del modelo fuera de run_simulation_optimizada.
        # ======================================================================
        self.sim_start_time = kwargs.get('sim_start_time') or datetime.now().strftime("%Y%m%d%H%M%S")
        self.sim_id_actual = kwargs.get('sim_id_actual', 1)
        # 20260716 FIX-A2: buffer de I/O creado ANTES de initialize_agents().
        # Antes se creaba en run_simulation_optimizada (línea ~6350), es decir
        # después del constructor: _buf_fila() no encontraba _io_buf y caía a la
        # rama de escritura directa a disco. Ahora toda escritura del constructor
        # entra al buffer y se vuelca con flush_io_buffers() al nombre correcto.
        self._io_buf = {}
        self.total_muertes = 0
        self.edades_muertos = []
        self.num_crias_actual = 0
        self.total_intercambios_altruistas = 0
        self.primer_muerto_tick = None
        self.registro_relaciones = []
        self.registro_intercambios = []
        self.muertes_recientes_ages = []
        self.datos_simulacion_header_written = False

        # ======================================================================
        # 🆕 NUEVO ATRIBUTO: NACIMIENTOS RECIENTES PARA CÁLCULO DE NACIMIENTOS_30TICKS
        # ======================================================================
        self.nacimientos_recientes = deque(maxlen=2000)  # OPT-12: deque de capacidad fija
        # ======================================================================

        # ======================================================================
        # 🆕 NUEVOS ATRIBUTOS PARA INSTRUMENTACIÓN (MODIFICACIÓN SOLICITADA)
        # ======================================================================
        self.nacimientos_este_tick = 0
        self.muertes_este_tick = 0
        self.muertes_recientes_tiempos = []  # Tiempos hasta muerte para cálculo de tiempo medio
        self.poblacion_min = N_AGENTS
        self.poblacion_max = N_AGENTS
        # ======================================================================

        # 🆕 NUEVOS ATRIBUTOS PARA ESPERANZA DE VIDA EN DOS FASES
        self.edad_promedio_inicial = 0.0  # Edad promedio inicial en días
        self.edad_promedio_calibracion = 0.0  # 🆕 Nueva variable para calibración
        self.edad_mas_viejo_vivo = 0.0  # 🆕 NUEVO ATRIBUTO: Edad del agente más viejo vivo (para fase inicial)
        self.muertes_edad_acumuladas = []  # Lista de edades al morir (en días)
        #self.fase_esperanza_vida = "Fase Inicial"  # "Fase Inicial" o "Fase Dinámica"

        # 🆕 NUEVOS ATRIBUTOS PARA MÉTRICAS DE DESIGUALDAD
        self.gini_material_historico = []  # Lista de valores Gini por tick
        self.cv_relacional_historico = []  # Lista de valores CV por tick
        self.ultimo_calculo_desigualdad = 0

        # 🆕 INICIALIZAR CONTADORES PARA LOS ARCHIVOS ACUMULATIVOS
        self._acumulado_header_written = False
        self._relaciones_acumulado_header_written = False
        self._cambios_energia_acumulado_header_written = False
        self.sim_id_actual = 1  # Valor por defecto, se actualizará en run_simulation_optimizada

        # 🆕 NUEVOS ATRIBUTOS PARA DENSIDAD POBLACIONAL
        self.densidad_promedio_global = 0.0
        self.densidad_maxima_global = 0.0
        self.penalizacion_security_promedio = 0.0
        self.penalizacion_social_promedio = 0.0

        # 20260708 BUG-FIX: Vectores pre-calculados (compartidos entre procesos)
        self._vector_edades_precalculado       = kwargs.get("_vector_edades_precalculado", None)
        self._resource_positions_precalculadas = kwargs.get("_resource_positions_precalculadas", None)

        # ======================================================================
        # 20260708 BUG-FIX: Parámetros de densidad como atributos del modelo.
        # _calcular_Rm_Rr_todos() y _calcular_densidades_todos() los referencian
        # como self.density_threshold, self.DENSITY_RADIUS, etc., pero no
        # estaban siendo asignados en __init__. Se leen de kwargs con fallback
        # a DEFAULT_PARAMS para garantizar que siempre existan.
        # ======================================================================
        self.DENSITY_RADIUS            = int(kwargs.get("DENSITY_RADIUS",
                                            DEFAULT_PARAMS.get("DENSITY_RADIUS", 3)))
        self.density_threshold         = float(kwargs.get("density_threshold",
                                            DEFAULT_PARAMS.get("density_threshold", 0.25)))
        self.DENSITY_PENALTY_SECURITY_MAX = float(kwargs.get("DENSITY_PENALTY_SECURITY_MAX",
                                            DEFAULT_PARAMS.get("DENSITY_PENALTY_SECURITY_MAX", 30.0)))
        self.DENSITY_PENALTY_SOCIAL_MAX   = float(kwargs.get("DENSITY_PENALTY_SOCIAL_MAX",
                                            DEFAULT_PARAMS.get("DENSITY_PENALTY_SOCIAL_MAX", 20.0)))
        self.DENSITY_SPEED_REDUCTION_MAX  = float(kwargs.get("DENSITY_SPEED_REDUCTION_MAX",
                                            DEFAULT_PARAMS.get("DENSITY_SPEED_REDUCTION_MAX", 0.4)))
        # ======================================================================

        # Cálculos derivados
        dias_vida = self.EsperanzaVida * 365
        self.desviacionVidaDias = self.SDVida * 365  # Usar SDVida actualizada (12 años)
        self.death_prob_per_day = 1.0 / (dias_vida) if dias_vida > 0 else 0

        # Cache de promedios globales
        self.global_averages = {
            "energy": 1.0, "security": 1.0, "social": 1.0,
            "esteem": 1.0, "crias": 1.0,
            "familiares": 1.0, "amigos": 1.0  # NUEVAS MÉTRICAS
        }
        self._last_global_update = 0

        # CACHE DE ESTRUCTURAS OPTIMIZADAS
        self._agentes_vivos_cache = None
        self._cache_dirty = True
        self._parches_renovables_activos = set()
        self._parches_no_renovables_activos = set()

        # ⭐⭐ NUEVO: INICIALIZACIÓN DE KAPLAN-MEIER ⭐⭐
        self.km_survival_list = []  # Lista de probabilidades de supervivencia S(t)

        # Inicializar curva de Kaplan-Meier si corresponde (MuerteProb=false y MuerteNormal=false)
        if not self.MuerteProb and not self.MuerteNormal:
            self._init_km_survival()

        # ⭐⭐ FIN DE NUEVA INICIALIZACIÓN ⭐⭐

        # Inicialización
        self.initialize_resources()
        self.initialize_agents()

        # ======================================================================
        # 🆕 NUEVO: CREAR REFERENCIA FIJA BASADA EN VECTOR INICIAL
        # ======================================================================
        # Objetivo: Almacenar distribución de edades inicial para uso como referencia
        #           fija durante toda la simulación, evitando retroalimentación
        # ======================================================================
        self._crear_referencia_fija()

        # NUEVO: Inicializar visitas de parches
        self._inicializar_visitas_parches()

        # NUEVO: Inicializar visitas de parches
        self._inicializar_visitas_parches()

        # DataCollector optimizado (menos frecuente) - MODIFICADO PARA INCLUIR DENSIDAD
        # DataCollector optimizado (menos frecuente) - MODIFICADO PARA INCLUIR DENSIDAD
        self.datacollector = DataCollector(
            model_reporters={
                "Poblacion_Total": lambda m: m._get_poblacion_total(),
                "Pob 0-14": lambda m: m._get_poblacion_por_edad(0, 15),
                "Pob 15-64": lambda m: m._get_poblacion_por_edad(15, 65),
                "Pob 65+": lambda m: m._get_poblacion_por_edad(65, 200),
                "Total Energy": lambda m: sum(a.necesidades["Energy"] for a in m.get_agentes_vivos()),
                "Total Security": lambda m: sum(a.necesidades["Security"] for a in m.get_agentes_vivos()),
                "Total Social": lambda m: sum(a.necesidades["Social"] for a in m.get_agentes_vivos()),
                "Total Esteem": lambda m: sum(a.necesidades["Esteem"] for a in m.get_agentes_vivos()),
                "AR Activa Count": lambda m: sum(1 for a in m.get_agentes_vivos() if a.autorealizada),
                "Total Renovables": lambda m: sum(m.recursos_renovables.values()),
                "Recursos_No_Renovables_Total": lambda m: sum(m.recursos_no_renovables.values()),
                "Avg Energy": lambda m: calcular_media([a.necesidades["Energy"] for a in m.get_agentes_vivos()]),
                "Avg Security": lambda m: calcular_media([a.necesidades["Security"] for a in m.get_agentes_vivos()]),
                "Avg Social": lambda m: calcular_media([a.necesidades["Social"] for a in m.get_agentes_vivos()]),
                "Avg Esteem": lambda m: calcular_media([a.necesidades["Esteem"] for a in m.get_agentes_vivos()]),
                "Avg SelfAct": lambda m: calcular_media([a.necesidades["SelfAct"] for a in m.get_agentes_vivos()]),
                "Resources_Avg": lambda m: calcular_media([a.recursos for a in m.get_agentes_vivos()]),
                "Security_Sat_Avg": lambda m: calcular_media(
                    [a.satisfactores["Security"] for a in m.get_agentes_vivos()]),
                "Fractalidad": calcular_fractalidad,
                "NormalizacionTipo": lambda m: m.normalizacion_tipo,
                # ======================================================================
                # 🆕 MODIFICACIÓN: REEMPLAZAR "FaseEsperanzaVida" POR "Referencia_Fija_P75"
                # ======================================================================
                # MOTIVO: Con el nuevo sistema de referencia fija, ya no tenemos fases
                #         Se reemplaza por el valor del percentil 75 congelado
                # CAMBIO:
                #   ANTES: "FaseEsperanzaVida": lambda m: m.fase_esperanza_vida,
                #   DESPUÉS: "Referencia_Fija_P75": (ver código abajo)
                # ======================================================================
                "Referencia_Fija_P75": lambda m: (
                    m.cohortes_referencia['percentiles']['p75'] / 365
                    if hasattr(m, 'cohortes_referencia') and 'percentiles' in m.cohortes_referencia
                    else 0.0
                ),
                "MuertesAcumuladas": lambda m: len(m.muertes_edad_acumuladas),
                "EdadObjetivo": lambda m: m.edad_objetivo,  # NUEVO: Reportar edad objetivo
                # NUEVAS MÉTRICAS DE DESIGUALDAD
                "Gini_Material": lambda m: m.gini_material_historico[-1][1] if m.gini_material_historico else 0,
                "CV_Relacional": lambda m: m.cv_relacional_historico[-1][1] if m.cv_relacional_historico else 0,
                # NUEVO: Reportar Trucks y wrench
                "Total_Trucks": lambda m: m.total_trucks,
                "Total_wrench": lambda m: m.total_wrench,  # CAMBIADO
                # 🆕 NUEVAS MÉTRICAS DE DENSIDAD
                "Densidad_Promedio": lambda m: m.densidad_promedio_global,
                "Densidad_Maxima": lambda m: m.densidad_maxima_global,
                "Penalizacion_Security_Prom": lambda m: m.penalizacion_security_promedio,
                "Penalizacion_Social_Prom": lambda m: m.penalizacion_social_promedio,
                # ======================================================================
                # 🆕 NUEVAS MÉTRICAS DE INSTRUMENTACIÓN (MODIFICACIÓN SOLICITADA)
                # ======================================================================
                "Hazard_Muerte_Promedio": lambda m: calcular_media(
                    [a.riesgo_acumulado_muerte for a in m.get_agentes_vivos()]) if m.get_agentes_vivos() else 0,
                "Hazard_Reproduccion_Promedio": lambda m: calcular_media(
                    [a.presion_acumulada_reproduccion for a in m.get_agentes_vivos()]) if m.get_agentes_vivos() else 0,
                "Nacimientos_Tick": lambda m: m.nacimientos_este_tick,
                "Muertes_Tick": lambda m: m.muertes_este_tick,
                "Ratio_Nacimientos_Muertes": lambda
                    m: m.nacimientos_este_tick / m.muertes_este_tick if m.muertes_este_tick > 0 else float(
                    'inf') if m.nacimientos_este_tick > 0 else 0,
                "Tiempo_Medio_Reproduccion": lambda m: calcular_media(
                    [m.schedule.steps - a.last_reproduction_tick for a in m.get_agentes_vivos() if
                     a.last_reproduction_tick > 0]) if any(
                    a.last_reproduction_tick > 0 for a in m.get_agentes_vivos()) else 0,
                "Tiempo_Medio_Muerte": lambda m: calcular_media(
                    m.muertes_recientes_tiempos) if m.muertes_recientes_tiempos else 0,
                "Poblacion_Min": lambda m: m.poblacion_min,
                "Poblacion_Max": lambda m: m.poblacion_max,
                "Esperanza_Vida_Media": lambda m: calcular_media(
                    [edad / 365.0 for edad in m.muertes_edad_acumuladas]) if m.muertes_edad_acumuladas else 0,
                "Edad_Media_Poblacion": lambda m: calcular_media(
                    [a.age / 365.0 for a in m.get_agentes_vivos()]) if m.get_agentes_vivos() else 0,
                "Varianza_Edad_Poblacion": lambda m: np.var([a.age / 365.0 for a in m.get_agentes_vivos()]) if len(
                    m.get_agentes_vivos()) > 1 else 0,
                # ======================================================================
                # 🆕 NUEVA MÉTRICA: SISTEMA DE REFERENCIA UTILIZADO
                # ======================================================================
                # Se añade para identificar claramente qué sistema está en uso
                "Sistema_Referencia": lambda m: (
                    "REFERENCIA_FIJA"
                    if hasattr(m, 'cohortes_referencia')
                    else "SISTEMA_ANTIGUO"
                ),
                # ======================================================================
                # 🆕 NUEVA MÉTRICA: ESTADÍSTICAS DE COHORTES DE REFERENCIA
                # ======================================================================
                # Para monitorear la distribución de edades congelada
                "Ref_Cohorte_0_14": lambda m: (
                    len(m.cohortes_referencia['cohortes_etarias']['0_14'])
                    if hasattr(m, 'cohortes_referencia') and 'cohortes_etarias' in m.cohortes_referencia
                    else 0
                ),
                "Ref_Cohorte_15_64": lambda m: (
                    len(m.cohortes_referencia['cohortes_etarias']['15_64'])
                    if hasattr(m, 'cohortes_referencia') and 'cohortes_etarias' in m.cohortes_referencia
                    else 0
                ),
                "Ref_Cohorte_65_plus": lambda m: (
                    len(m.cohortes_referencia['cohortes_etarias']['65_plus'])
                    if hasattr(m, 'cohortes_referencia') and 'cohortes_etarias' in m.cohortes_referencia
                    else 0
                ),
                # ======================================================================
                # 🆕 NUEVA MÉTRICA: COMPARACIÓN ENTRE REFERENCIA FIJA Y POBLACIÓN ACTUAL
                # ======================================================================
                # Para monitorear desviaciones entre la referencia fija y la población actual
                "Desviacion_Edad_Media": lambda m: (
                    (calcular_media([a.age / 365.0 for a in m.get_agentes_vivos()]) -
                     (m.cohortes_referencia['estadisticas']['edad_promedio'] / 365.0))
                    if (m.get_agentes_vivos() and hasattr(m, 'cohortes_referencia') and
                        'estadisticas' in m.cohortes_referencia)
                    else 0.0
                ),
                # ======================================================================
            },
            agent_reporters={
                "Age": "age",
                "Energy": lambda a: a.necesidades["Energy"],
                "Social": lambda a: a.necesidades["Social"],
                "Resources": "recursos",
                "Amigos": lambda a: len(a.amigos),
                "Shape": lambda a: a.shape,  # NUEVO: Reportar forma del agente
                # 🆕 NUEVOS REPORTERS DE DENSIDAD
                "Densidad_Local": lambda a: a.densidad_local if hasattr(a, 'densidad_local') else 0.0,
                "Penalizacion_Security": lambda a: a.penalizacion_densidad_security if hasattr(a,
                                                                                               'penalizacion_densidad_security') else 0.0,
                "Penalizacion_Social": lambda a: a.penalizacion_densidad_social if hasattr(a,
                                                                                           'penalizacion_densidad_social') else 0.0,
                "Factor_Velocidad": lambda a: a.factor_velocidad_densidad if hasattr(a,
                                                                                     'factor_velocidad_densidad') else 1.0,
                # 🆕 NUEVOS REPORTERS PARA MOTOR DE BÚSQUEDA
                "Necesidad_Activa": lambda a: a.necesidad_activa if hasattr(a, 'necesidad_activa') else None,
                # 🆕 NUEVO REPORTER PARA FRECUENCIAS INDIVIDUALIZADAS
                "Decision_Interval": lambda a: a.decision_interval if hasattr(a, 'decision_interval') else 7,
                # ======================================================================
                # 🆕 NUEVO REPORTER: DISTANCIA A LA REFERENCIA FIJA
                # ======================================================================
                # Para cada agente, calcula cuánto se desvía su edad del percentil 75 de referencia
                "Desviacion_P75_Referencia": lambda a: (
                    (a.age - a.model.cohortes_referencia['percentiles']['p75']) / 365.0
                    if (hasattr(a, 'model') and hasattr(a.model, 'cohortes_referencia') and
                        'percentiles' in a.model.cohortes_referencia)
                    else 0.0
                ),
                # ======================================================================
                # 🆕 NUEVO REPORTER: CATEGORÍA DE EDAD RELATIVA A REFERENCIA
                # ======================================================================
                # Clasifica al agente según su edad en relación al percentil 75 de referencia
                "Categoria_Edad_Referencia": lambda a: (
                    "MENOR_P75" if a.age < a.model.cohortes_referencia['percentiles']['p75']
                    else "IGUAL_O_MAYOR_P75"
                    if hasattr(a, 'model') and hasattr(a.model, 'cohortes_referencia') and
                       'percentiles' in a.model.cohortes_referencia
                    else "SIN_REFERENCIA"
                ),
            }
        )

    def _inicializar_visitas_parches(self):
        """Inicializa el registro de visitas de parches (réplica de NetLogo)"""
        self.visitas_parches = {}
        self.top_5_parches = []
        self.es_top_5 = set()

        # Inicializar todos los parches con 0 visitas
        for x in range(self.grid.width):
            for y in range(self.grid.height):
                self.visitas_parches[(x, y)] = 0

    def _actualizar_visitas_parche(self, posicion):
        """Actualiza las visitas de un parche. OPT-7: mantiene set de parches visitados."""
        if posicion in self.visitas_parches:
            self.visitas_parches[posicion] += 1
            self._parches_con_visitas.add(posicion)  # OPT-7
            if self.schedule.steps % 10 == 0:
                self._actualizar_top_5_parches()

    def _actualizar_top_5_parches(self):
        """
        Actualiza la lista de los 5 parches más visitados (réplica de NetLogo)
        """
        # Filtrar parches con visitas > 0
        parches_visitados = {pos: visitas for pos, visitas in self.visitas_parches.items() if visitas > 0}

        # Obtener los n parches con más visitas (n = min(5, total parches visitados))
        n = min(5, len(parches_visitados))

        if n > 0:
            # Ordenar por número de visitas (descendente)
            parches_ordenados = sorted(parches_visitados.items(), key=lambda x: x[1], reverse=True)

            # Tomar los top n
            self.top_5_parches = [pos for pos, _ in parches_ordenados[:n]]

            # Actualizar conjunto de parches top-5
            self.es_top_5 = set(self.top_5_parches)

    def _calcular_promedios_trucks_persons(self):
        """
        Calcula promedios para determinar Trucks y Persons (réplica de NetLogo)
        """
        agentes_vivos = self.get_agentes_vivos()

        if not agentes_vivos:
            self.promedio_energy_recibida = 0
            self.promedio_security_recibida = 0
            self.promedio_energy_extraida = 0
            self.promedio_security_extraida = 0
            return

        # Calcular promedios
        self.promedio_energy_recibida = float(np.mean([a.energy_recibida for a in agentes_vivos])) if agentes_vivos else 0.0  # OPT-10
        self.promedio_security_recibida = float(np.mean([a.security_recibida for a in agentes_vivos])) if agentes_vivos else 0.0  # OPT-10
        self.promedio_energy_extraida = float(np.mean([a.energy_extraida for a in agentes_vivos])) if agentes_vivos else 0.0  # OPT-10
        self.promedio_security_extraida = float(np.mean([a.security_extraida for a in agentes_vivos])) if agentes_vivos else 0.0  # OPT-10

    def _actualizar_formas_agentes(self):
        """
        Actualiza las formas de los agentes según la lógica de NetLogo (réplica exacta)
        """
        agentes_vivos = self.get_agentes_vivos()

        for agente in agentes_vivos:
            if agente.autorealizada:
                # Si es autorealizado -> mariposa (butterfly) y amarillo
                agente.shape = "butterfly"
                agente.color = "yellow"
            else:
                if agente.age < (12 * 365):
                    # Menor de 12 años -> círculo
                    agente.shape = "circle"
                    agente.color = "black"
                else:
                    # Mayor de 12 años
                    # ======================================================================
                    # 🆕 MODIFICACIÓN: 2026-01-23 - DEFINICIÓN DE TRUCKS CORREGIDA
                    # ======================================================================
                    # MOTIVO: La condición actual para trucks es demasiado estricta
                    #         (energy_recibida > promedio Y security_recibida > promedio)
                    # CAMBIO: Hacer la condición más realista para permitir que algunos
                    #         agentes sean clasificados como trucks
                    # ARCHIVOS NETLOGO DE REFERENCIA: Líneas ~1250-1270 (actualizar-formas)
                    # ======================================================================
                    # CORRECCIÓN: Usar condiciones más realistas para trucks
                    if (agente.energy_recibida > (self.promedio_energy_recibida * 0.8) or
                            agente.security_recibida > (self.promedio_security_recibida * 0.8)):
                        # Si recibe más energía O seguridad que el 80% del promedio -> truck (comerciante)
                        agente.shape = "truck"
                        agente.color = "black"
                    elif (agente.energy_extraida > self.promedio_energy_extraida and
                          agente.security_extraida > self.promedio_security_extraida):
                        # Si extrae más energía y seguridad que el promedio -> wrench (productor)
                        agente.shape = "wrench"
                        agente.color = "black"
                    else:
                        # Por defecto: persona
                        agente.shape = "person"
                        agente.color = "black"

        # Contar trucks y persons
        self.total_trucks = sum(1 for a in agentes_vivos if a.shape == "truck")
        self.total_wrench = sum(1 for a in agentes_vivos if a.shape == "wrench")

    def get_esperanza_vida_efectiva(self):
        """
        Retorna la esperanza de vida efectiva (en días) según el protocolo de dos fases.
        MODIFICACIÓN: En Fase Inicial, usa la edad del agente vivo más viejo.

        Fase Inicial (menos muertes que umbral): Usa la edad del agente más viejo vivo.
        Fase Dinámica (suficientes muertes): Calcula esperanza de vida con promedio ponderado.
        """
        # Verificar si hemos alcanzado el umbral para transición
        if len(self.muertes_edad_acumuladas) < self.UMBRAL_MUERTES_KAPLAN_MEIER:
            self.fase_esperanza_vida = "Fase Inicial"

            # 🆕 MODIFICACIÓN: Obtener edad del agente vivo más viejo
            agentes_vivos = self.get_agentes_vivos()
            if agentes_vivos:
                # Buscar el agente con mayor edad
                edad_mas_viejo = max(agente.age for agente in agentes_vivos)

                # 🆕 VERIFICACIÓN: Asegurar que no sea cero o muy pequeño
                MINIMO_MU_DIAS = 5 * 365  # Mínimo 5 años (1825 días)
                edad_mas_viejo_ajustada = max(MINIMO_MU_DIAS, edad_mas_viejo)

                # 🆕 ALMACENAR PARA REFERENCIA
                self.edad_mas_viejo_vivo = edad_mas_viejo_ajustada

                return edad_mas_viejo_ajustada
            else:
                # Fallback a edad promedio de calibración si no hay agentes vivos
                return self.edad_promedio_calibracion
        else:
            self.fase_esperanza_vida = "Fase Dinámica"

            # Calcular esperanza de vida como promedio de edades de los fallecidos
            if self.muertes_edad_acumuladas:
                # Promedio ponderado suave
                peso_inicial = 0.3  # 30% peso para edad inicial
                peso_muertes = 0.7  # 70% peso para edades de muertes

                avg_muertes = calcular_media(self.muertes_edad_acumuladas)

                # 🆕 MODIFICACIÓN: En fase dinámica, usar edad del más viejo como referencia inicial
                # en lugar de edad_promedio_calibracion
                agentes_vivos = self.get_agentes_vivos()
                if agentes_vivos:
                    edad_mas_viejo = max(agente.age for agente in agentes_vivos)
                    referencia_inicial = max(self.edad_promedio_calibracion, edad_mas_viejo)
                else:
                    referencia_inicial = self.edad_promedio_calibracion

                # Calcular promedio ponderado
                esperanza_vida_dias = (peso_inicial * referencia_inicial) + (peso_muertes * avg_muertes)

                # Protección contra valores extremos
                MINIMO_MU_DIAS = 5 * 365  # 5 años = 1825 días

                if esperanza_vida_dias < MINIMO_MU_DIAS:
                    # Si es muy bajo, usar promedio entre mínimo y valor calculado
                    esperanza_vida_dias = (MINIMO_MU_DIAS + esperanza_vida_dias) / 2

                # Asegurar que no sea menor que el mínimo absoluto
                esperanza_vida_dias = max(MINIMO_MU_DIAS, esperanza_vida_dias)

                return esperanza_vida_dias
            else:
                # Fallback a edad del más viejo si no hay muertes registradas
                agentes_vivos = self.get_agentes_vivos()
                if agentes_vivos:
                    edad_mas_viejo = max(agente.age for agente in agentes_vivos)
                    MINIMO_MU_DIAS = 5 * 365
                    return max(MINIMO_MU_DIAS, edad_mas_viejo)
                else:
                    return self.edad_promedio_calibracion

    def _calcular_desigualdad(self):
        """
        OPT-5: Gini y CV vectorizados con NumPy. O(N) en lugar de loops Python.
        Gini: algoritmo vectorizado equivalente al de Sugarscape.
        CV: std/mean con np.std/np.mean.
        """
        agentes_vivos = self.get_agentes_vivos()
        if len(agentes_vivos) < 2:
            return 0.0, 0.0, 0.0, 0.0

        # OPT-5: arrays NumPy de una sola pasada
        mat = np.array([max(0.0, a.recursos + a.satisfactores["Security"]) for a in agentes_vivos])
        rel = np.array([max(0.0, a.satisfactores["Social"] + a.satisfactores["Esteem"]) for a in agentes_vivos])

        # Gini vectorizado (Sugarscape equivalente)
        mat_s = np.sort(mat)
        n = len(mat_s)
        s = mat_s.sum()
        if s == 0:
            gini_material = 0.0
        else:
            idx = np.arange(1, n + 1)
            gini_material = float(max(0.0, min(1.0,
                (2.0 * np.sum(idx * mat_s) / (n * s)) - (n + 1) / n)))

        media_materiales = float(mat.mean()) if len(mat) > 0 else 0.0

        # CV vectorizado
        if len(rel) < 2:
            cv_relacional, media_relacional = 0.0, 0.0
        else:
            media_relacional = float(rel.mean())
            cv_relacional = float(rel.std(ddof=1) / media_relacional) if media_relacional > 0 else 0.0

        return gini_material, cv_relacional, media_materiales, media_relacional

    def _get_poblacion_total(self):
        """Método optimizado para obtener población total"""
        return len(self.get_agentes_vivos())

    def _get_poblacion_por_edad(self, edad_min, edad_max):
        """Método optimizado para obtener población por rango de edad"""
        return sum(1 for a in self.get_agentes_vivos()
                   if edad_min * 365 <= a.age < edad_max * 365)

    def renovable_disponible(self, pos):
        """
        20261014: True si el parche renovable `pos` tiene algo que extraer. Con DESTINO_RENOVABLE_EXTRAIBLE y piso > 0:
        al menos 1 unidad entera por encima del piso (stock − piso >= 1). Si no: stock > 0 (comportamiento anterior).
        """
        s = self.recursos_renovables.get(pos, 0.0)
        piso = getattr(self, '_piso_renovable', 0.0)
        if getattr(self, 'destino_renovable_extraible', False) and piso > 0:
            return (s - piso) >= 1.0
        return s > 0

    def costo_unidad_parche(self, posicion):
        """
        20261010: energía que cuesta una unidad de seguridad en el parche no renovable `posicion`: con
        FACTOR_EMERGENTE vale C0·F (F del día en que el parche llegó a su nivel); si no, 10**nivel.
        """
        if self.factor_emergente:
            return self.costo_base * self._F_parche.get(posicion, 1.0)
        return 10 ** self.nivel_no_renovable.get(posicion, 0)

    _QMAX = 64

    def _cum_marginal_global(self):
        """20261011: costo acumulado de las 1..64 unidades más baratas del sistema (primero el parche más barato)."""
        cum = self._cum_global
        if cum is None:
            orden = sorted(self._parches_nr_activos, key=lambda x: (x[1], x[0]))
            self._orden_global = orden
            cum = [0.0]
            total, n = 0.0, 0
            for _pos, k, s in orden:
                if n >= self._QMAX:
                    break
                for _ in range(min(s, self._QMAX - n)):
                    total += k
                    n += 1
                    cum.append(total)
            self._cum_global = cum
        return cum

    def costo_marginal_global(self, q):
        """
        20261010/11: energía total de producir q unidades de seguridad tomando primero las más baratas del
        sistema (si el parche más barato no tiene stock suficiente, el siguiente). Es el piso del vendedor
        (transmuta sin viajar). Devuelve None si el sistema no tiene q unidades.
        """
        q = int(q)
        if q <= 0:
            return 0.0
        cum = self._cum_marginal_global()
        return cum[q] if q < len(cum) else None

    def _cum_extraccion_pos(self, pos):
        """20261011: acumulados (por unidad extraída desde `pos`, tomando primero los parches de menor costo todo
        incluido) de: costo de las unidades, suma de distancias recorridas y número de parches usados."""
        c = self._cum_pos_cache.get(pos)
        if c is None:
            dis = self.disminucion
            lista = []
            for p, k, s in self._parches_nr_activos:
                d = chebyshev_distance(pos, p)
                lista.append((k + dis * d, p, k, s, d))
            lista.sort(key=lambda x: (x[0], x[1]))
            uk, sd, npat = [0.0], [0], [0]
            a_uk, a_sd, a_np, n = 0.0, 0, 0, 0
            for _clave, _p, k, s, d in lista:
                if n >= self._QMAX:
                    break
                usadas = min(s, self._QMAX - n)
                for i in range(usadas):
                    a_uk += k
                    if i == 0:
                        a_sd += d
                        a_np += 1
                    uk.append(a_uk)
                    sd.append(a_sd)
                    npat.append(a_np)
                n += usadas
            c = (uk, sd, npat)
            self._cum_pos_cache[pos] = c
        return c

    def costo_extraccion_desde(self, pos, q, paso=None):
        """
        20261010/11: energía total que le cuesta a un agente parado en `pos` extraer q unidades él mismo: por cada
        parche usado, u·k + paso·distancia + disminucion (comisión fija). Es la alternativa del comprador (su
        techo). `paso` = costo de una casilla (el metabolismo del agente). None si no hay stock.
        """
        q = int(q)
        if q <= 0:
            return 0.0
        uk, sd, npat = self._cum_extraccion_pos(pos)
        if q >= len(uk):
            return None
        paso = self.disminucion if paso is None else paso
        return uk[q] + paso * sd[q] + self.disminucion * npat[q]

    def _factor_al_rellenar(self, pos):
        """
        20261011: factor del nuevo nivel de un parche que acaba de rellenarse. Modo "tau": τ_p·(1+γ), con γ del día
        anterior (X_nr ÷ Σ umbral de seguridad de los vivos). Modo "F": el factor global F del día.
        """
        if self.tau_parches_fijo:
            return 1.0
        if self.tecnologia_modo == "tau":
            return self._F_parche.get(pos, 1.0) * (1.0 + self._gamma_prev)
        return self._F

    def _S0_nr(self):
        """20261010: stock inicial total de los parches no renovables (S0)."""
        s0 = getattr(self, '_S0_nr_cache', None)
        if not s0:
            s0 = float(sum(v for v in self.capacidad_inicial_no_renovable.values() if v > 0))
            self._S0_nr_cache = s0
        return s0

    def _actualizar_umbral_densidad(self):
        """
        20261015 (2/2, petición del usuario): umbral de hacinamiento relativo = media + 1 desviación estándar de la densidad local
        de TODOS los parches (las celdas de la cuadrícula). La densidad local de una celda es la que mide un agente parado en ella:
        agentes vivos en la ventana de (2r+1)×(2r+1) celdas (con los bordes unidos, la cuadrícula es un toro, el agente se cuenta
        a sí mismo) dividido entre π·r². Sin números aleatorios. Con DENSIDAD_UMBRAL_DINAMICO = False no hace nada.
        """
        if not self.densidad_umbral_dinamico:
            self._umbral_densidad_dinamico = None
            return
        ancho, alto = self.grid.width, self.grid.height
        cuenta = np.zeros((ancho, alto))
        for a in self.get_agentes_vivos():
            cuenta[a.pos[0], a.pos[1]] += 1.0
        r = int(self.DENSITY_RADIUS)
        if getattr(self, 'mundo_plano', False):
            # 20261126 (MUNDO_PLANO): ventana sin bordes unidos; cada celda se divide solo entre su parte dentro del mundo
            def _ventana(m):
                pad = np.pad(m, r)
                s1_ = sum(pad[r + d: r + d + ancho, :] for d in range(-r, r + 1))
                return sum(s1_[:, r + d: r + d + alto] for d in range(-r, r + 1))
            fr = _ventana(np.ones_like(cuenta)) / float((2 * r + 1) ** 2)
            dens = _ventana(cuenta) / ((3.14159 * (r ** 2) if r > 0 else 1.0) * fr)
        else:
            s1 = np.zeros_like(cuenta)
            for d in range(-r, r + 1):
                s1 += np.roll(cuenta, d, axis=0)
            s2 = np.zeros_like(cuenta)
            for d in range(-r, r + 1):
                s2 += np.roll(s1, d, axis=1)
            dens = s2 / (3.14159 * (r ** 2) if r > 0 else 1.0)
        media, sd = float(dens.mean()), float(dens.std())
        self._densidad_media_sd = (media, sd)
        self._umbral_densidad_dinamico = media + sd

    def _registrar_umbral_densidad(self):
        """20261015 (2/2): registro de solo escritura cada 10 días: media, desviación estándar y umbral del día, y qué parte de los
        agentes quedó por encima (con la densidad que midieron ese día)."""
        tick = self.schedule.steps
        if tick % 10 != 0:
            return
        vivos = self.get_agentes_vivos()
        n = len(vivos)
        umbral = self._umbral_densidad_dinamico if (self.densidad_umbral_dinamico and self._umbral_densidad_dinamico is not None) \
            else self.density_threshold
        sobre = sum(1 for a in vivos if a.densidad_local > umbral) if n else 0
        dens_ag = (sum(a.densidad_local for a in vivos) / n) if n else 0.0
        sim_id = getattr(self, 'sim_id_actual', 1)
        if getattr(self, 'densidad_modo', 'relativo') == 'mismo_parche':
            # 20261201: registro propio del modo Sphere (el de abajo describe el umbral relativo)
            ns = [getattr(a, '_n_mismo_parche', 1) for a in vivos]
            _buf_fila(self, f"hacinamiento_parche_S{sim_id:04d}_{self.sim_start_time}.csv",
                      "Simulacion_ID,Tick,N,Pct_agentes_compartiendo_celda,Agentes_por_celda_ocupada,Max_en_una_celda",
                      f"{sim_id},{tick},{n},{(100.0 * sum(1 for k in ns if k >= 2) / n) if n else 0.0:.4f},"
                      f"{(n / len({a.pos for a in vivos})) if n else 0.0:.4f},{max(ns) if ns else 0}")
        arch = f"densidad_umbral_S{sim_id:04d}_{self.sim_start_time}.csv"
        _buf_fila(self, arch, "Simulacion_ID,Tick,N,Dens_media_parches,Dens_sd_parches,Umbral,Dens_media_agentes,Pct_agentes_sobre_umbral",
                  f"{sim_id},{tick},{n},{self._densidad_media_sd[0]:.6g},{self._densidad_media_sd[1]:.6g},{umbral:.6g},"
                  f"{dens_ag:.6g},{(100.0 * sobre / n) if n else 0.0:.4f}")

    def _g_umbral(self):
        """20261208-09: factor diario de crecimiento de un umbral (se aplica cuando la necesidad se cubrió ayer y hoy).
        UMBRAL_CRECE_PIB False: 1 + NeedsGrowthFactor (lo de siempre). True o "complemento": 1 + NeedsGrowthFactor + r,
        solo r positiva. "sustituye" (usuario, 9 dic: la constante se sustituye por la tasa del PIB): 1 + r, con r
        positiva o negativa. r = tasa diaria equivalente del PIB per cápita REAL (precios de t = 0), 0 antes del día 730."""
        m = self.umbral_crece_pib
        if not m:
            return 1.0 + self.NeedsGrowthFactor
        r = (1.0 + self.pib_tasa_anual) ** (1.0 / 365.0) - 1.0 if self.pib_tasa_anual > -1.0 else 0.0
        if m == 'sustituye':
            return 1.0 + r
        return 1.0 + self.NeedsGrowthFactor + max(0.0, r)

    def _g_metabolismo(self):
        """20261210: factor por cruce de umbral del metabolismo. METABOLISMO_CRECE_PIB: 1 + r (r = tasa diaria del PIB per
        cápita a precios constantes, positiva o negativa, 0 antes del día 730). Si no, 1 + NeedsGrowthFactor."""
        if self.metabolismo_crece_pib:
            return (1.0 + self.pib_tasa_anual) ** (1.0 / 365.0) if self.pib_tasa_anual > -1.0 else 1.0
        return 1.0 + self.NeedsGrowthFactor

    def _registrar_pib_per_capita(self, tick, x_nr):
        """
        20261208-09 (usuario): "PIB" del modelo, para reporte y para D1. Producto del día = Energía que los agentes
        obtuvieron de los renovables (con tecnología y extracción cooperativa) + Seguridad extraída de los no renovables,
        valorada en energía de tres maneras:
          - constantes: al precio de mercado del primer día (precios constantes de t = 0). Es la que usa D1.
          - corrientes: al precio de mercado de ese día (precios corrientes).
          - pirámide: con el peso fijo 0.08 × ESCALA_CONSUMO_PIRAMIDE (equivalente energético).
        Por persona = ÷ vivos. Valor diario, de los 365 días previos (total ÷ promedio de vivos) y tasa anual (365 días
        contra los 365 anteriores, desde el día 730, cambia cada día). Sin números aleatorios.
        """
        from collections import deque
        precio = getattr(self, '_precio_promedio_mercado_venta', None) or 0.0
        if not hasattr(self, '_pib_hist'):
            self._pib_hist = {k: deque(maxlen=730) for k in ('constantes', 'corrientes', 'piramide')}
            self._pib_flujo_prev = 0.0
            self._precio_seguridad_t0 = None
        if self._precio_seguridad_t0 is None and precio > 0:
            self._precio_seguridad_t0 = precio
        p0 = self._precio_seguridad_t0 or 0.0
        e = self._flujo['energia_renov'] - self._pib_flujo_prev
        self._pib_flujo_prev = self._flujo['energia_renov']
        vivos = sum(1 for a in self.schedule.agents if getattr(a, 'is_alive', False))
        valor_s = {'constantes': x_nr * p0, 'corrientes': x_nr * precio, 'piramide': x_nr * 0.08 * float(self.escala_consumo_piramide)}

        def _pc(seg):
            v = sum(b for _, b in seg) / len(seg) if seg else 0.0
            return (sum(a for a, _ in seg) / v) if v > 0 else 0.0
        cols = []
        for k in ('constantes', 'corrientes', 'piramide'):
            self._pib_hist[k].append((e + valor_s[k], vivos))
            h = list(self._pib_hist[k])
            pc_dia = (e + valor_s[k]) / vivos if vivos else 0.0
            pc_365 = _pc(h[-365:])
            tasa = ''
            if len(h) >= 730:
                prev = _pc(h[-730:-365])
                if prev > 0:
                    tasa = pc_365 / prev - 1.0
            if k == 'constantes':
                self.pib_tasa_anual = tasa if tasa != '' else 0.0
            cols += [f"{valor_s[k]:.6g}", f"{pc_dia:.6g}", f"{pc_365:.6g}", (f"{tasa:.6g}" if tasa != '' else '')]
        # 20261209 (usuario: medir el precio en esfuerzo): agentes distintos que extrajeron hoy, por recurso y en total
        _tr, _tn = self._trab_dia["R"], self._trab_dia["N"]
        cols += [str(len(_tr)), str(len(_tn)), str(len(_tr | _tn))]
        # 20261210 (usuario): productividad laboral = producto del día a precios constantes ÷ días de trabajo
        _dt = len(_tr | _tn)
        cols.append(f"{(e + valor_s['constantes']) / _dt:.6g}" if _dt else '')
        self._trab_dia = {"R": set(), "N": set()}
        enc = "Simulacion_ID,Tick,Vivos,Energia_dia,Seguridad_dia,Precio_seguridad_dia,Precio_seguridad_t0," + ",".join(
            f"Seguridad_en_energia_{k},PIB_pc_dia_{k},PIB_pc_365d_{k},Tasa_anual_365d_{k}" for k in ('constantes', 'corrientes', 'piramide')) + ",Dias_trabajo_energia,Dias_trabajo_seguridad,Dias_trabajo_total,Productividad_laboral_dia"
        _buf_fila(self, f"pib_per_capita_S{self.sim_id_actual:04d}_{self.sim_start_time}.csv", enc,
                  f"{self.sim_id_actual},{tick},{vivos},{e:.6g},{x_nr:.6g},{precio:.6g},{p0:.6g}," + ",".join(cols))

    def _actualizar_factor_tecnologico(self):
        """
        20261010 (decidido con el usuario): ecuación en diferencias de un tick para el factor F:
            γ[t] = X_nr[t] / S0 ;  F[t+1] = F[t]·(1 + γ[t]) ;  D[t] = ln 2 / γ[t] (diagnóstico).
        X_nr = unidades extraídas hoy de los no renovables; S0 = su stock inicial total. Cada nivel exige
        vaciar una vez cada parche, así que F se multiplica por ~e en cada era. Además acumula los
        contadores de 10 días y escribe los registros periódicos (factor, niveles, capacidad de carga,
        fotos por agente). Sin números aleatorios.
        """
        tick = self.schedule.steps
        x = self._X_nr_tick
        self._registrar_pib_per_capita(tick, x)  # 20261208: indicador de reporte, no cambia la dinámica
        self._X_nr_tick = 0.0
        self._C_nr_acum += x
        gamma = 0.0
        if self.factor_emergente:
            if self.tecnologia_modo == "tau":
                # 20261011 (Opción 1): γ = X_nr ÷ Σ umbral de seguridad de los vivos. F global no se usa (τ por parche).
                suma_umbral = sum(a.umbral_seguridad_personal for a in self.get_agentes_vivos())
                gamma = (x / suma_umbral) if suma_umbral > 0 else 0.0
                self._gamma_prev = gamma
            else:
                s0 = self._S0_nr()
                gamma = (x / s0) if s0 > 0 else 0.0
                self._F *= (1.0 + gamma)
            self._gamma_hist.append(gamma)
            if len(self._gamma_hist) > 30:
                self._gamma_hist.pop(0)
        v = self._v10
        v['gamma'] = v.get('gamma', 0.0) + gamma
        self._diag['ren_parches_dia'] += len(self._ren_parches_dia)  # parches renovables distintos con extracción hoy
        self._ren_parches_dia = set()
        v['x_nr'] += x
        v['x_ren'] += self._X_ren_tick
        self._X_ren_tick = 0.0
        if tick % 10 == 0:
            self._registrar_salidas_tecnologia(tick)
            self._registrar_diagnostico_cosecha(tick)
        if tick % 365 == 0:
            self._registrar_foto_agentes(tick)

    def _registrar_salidas_tecnologia(self, tick):
        """20261010: registros cada 10 días (solo escritura): factor, agentes por nivel y capacidad de carga."""
        import math
        sim_id = getattr(self, 'sim_id_actual', 1)
        if not getattr(self, '_parches_tipo_escrito', False):
            # 20261014 (solo lectura): tipo y capacidad de cada parche, una sola vez; el analizador (P9) lo usa para saber qué
            # parches son renovables con recursos dispersos
            self._parches_tipo_escrito = True
            _arch_t = f"parches_tipo_S{sim_id:04d}_{self.sim_start_time}.csv"
            _enc_t = "Simulacion_ID,Parche_X,Parche_Y,Tipo,Capacidad"
            for _pos, _K in sorted(getattr(self, 'capacidad_maxima_renovable', {}).items()):
                _buf_fila(self, _arch_t, _enc_t, f"{sim_id},{_pos[0]},{_pos[1]},Renovable,{_K:.6g}")
            for _pos, _K in sorted(self.capacidad_inicial_no_renovable.items()):
                if _K > 0:
                    _buf_fila(self, _arch_t, _enc_t, f"{sim_id},{_pos[0]},{_pos[1]},No_Renovable,{_K:.6g}")
        vivos = self.get_agentes_vivos()
        n = len(vivos)
        s0 = self._S0_nr()
        v = self._v10
        gamma_10d = v.get('gamma', 0.0) / 10.0
        gam_med = (sum(self._gamma_hist) / len(self._gamma_hist)) if self._gamma_hist else 0.0
        d30 = (math.log(2.0) / gam_med) if gam_med > 0 else float('inf')
        # --- factor tecnológico
        _taus = [self._F_parche.get(p, 1.0) for p, c in self.capacidad_inicial_no_renovable.items() if c > 0] or [1.0]
        tau_med, tau_min, tau_max = sum(_taus) / len(_taus), min(_taus), max(_taus)
        arch = f"factor_tecnologico_S{sim_id:04d}_{self.sim_start_time}.csv"
        _buf_fila(self, arch, "Simulacion_ID,Tick,X_nr_10d,C_acumulado,Gamma_medio_10d,F,D_30d_dias,Nivel_promedio,Era_global,"
                  "Tau_medio,Tau_min,Tau_max",
                  f"{sim_id},{tick},{v['x_nr']:.6g},{self._C_nr_acum:.6g},{gamma_10d:.6g},{self._F:.6g},{d30:.6g},"
                  f"{getattr(self, '_promedio_nivel_no_renovable', 0.0):.4f},{int(getattr(self, '_ultimo_piso_nivel_no_renovable', 0))},"
                  f"{tau_med:.6g},{tau_min:.6g},{tau_max:.6g}")
        # --- agentes por nivel tecnológico
        arch = f"agentes_por_nivel_S{sim_id:04d}_{self.sim_start_time}.csv"
        por_nivel = {}
        for a in vivos:
            d = por_nivel.setdefault(a.nivel_tec, [0, 0, 0.0])
            d[0] += 1
            d[1] += 1 if a.age < 12 * 365 else 0
            d[2] += a.tec_factor
        for nivel in sorted(por_nivel):
            c, menores, suma_f = por_nivel[nivel]
            _buf_fila(self, arch, "Simulacion_ID,Tick,Nivel_tec,Agentes,Menores,Factor_tec_medio",
                      f"{sim_id},{tick},{nivel},{c},{menores},{suma_f / c:.6g}")
        # --- capacidad de carga: teórica frente a lo observado
        capmax = getattr(self, 'capacidad_maxima_renovable', {})
        p_parches = len(capmax)
        g = self.g_renovable
        t_med = (sum(a._T() for a in vivos) / n) if n else 1.0
        m_med = (sum(a.metabolismo for a in vivos) / n) if (n and self.metabolismo_crece) else self.disminucion
        ds_med = 0.08 * self.escala_consumo_piramide * m_med
        c_sis = getattr(self, '_costo_sistema', 1.0) or 1.0
        n_estrella = (p_parches * g * t_med / (m_med + c_sis * ds_med)) if p_parches else 0.0
        x_ren_dia = v['x_ren'] / 10.0
        u_obs = (x_ren_dia / (p_parches * g)) if p_parches else 0.0
        d_flujo = {k: (self._flujo[k] - self._flujo_prev[k]) / 10.0 for k in self._flujo}
        self._flujo_prev = dict(self._flujo)
        demanda = d_flujo['energia_metab'] + d_flujo['energia_mov'] + d_flujo['energia_pago_nr']
        vivos_r = sum(1 for pos in capmax if self.recursos_renovables.get(pos, 0.0) > 1.0)
        frac_vivos = (vivos_r / p_parches) if p_parches else 0.0
        x_nr_dia = v['x_nr'] / 10.0
        c_pag = (d_flujo['energia_pago_nr'] / x_nr_dia) if x_nr_dia > 0 else 0.0     # costo medio pagado por unidad
        t_pond = (d_flujo['energia_renov'] / x_ren_dia) if x_ren_dia > 0 else 0.0    # T ponderada por lo extraído
        prog = (t_pond / c_pag) if c_pag > 0 else 0.0                                # progreso real: T ÷ costo pagado
        dem_pc = (demanda / n) if n else 0.0
        n_eff = (p_parches * g * t_pond / dem_pc) if dem_pc > 0 else 0.0             # capacidad de carga con valores medidos
        # 20261014: umbrales medios y excedente de energía (solo lectura): contrastan la hipótesis de que la seguridad
        # colapsa cuando la energía media llega al umbral (el presupuesto de compra = energía − umbral se agota)
        _adul = [a for a in vivos if a.age >= 12 * 365] or vivos
        u_en = (sum(a.umbral_energia_personal for a in vivos) / n) if n else 0.0
        u_se = (sum(a.umbral_seguridad_personal for a in vivos) / n) if n else 0.0
        u_so = (sum(a.umbral_social_personal for a in vivos) / n) if n else 0.0
        exc_en = (sum(max(0.0, a.recursos - a.umbral_energia_personal) for a in _adul) / len(_adul)) if _adul else 0.0
        frac_en = (sum(1 for a in _adul if a.recursos >= a.umbral_energia_personal) / len(_adul)) if _adul else 0.0
        arch = f"capacidad_carga_S{sim_id:04d}_{self.sim_start_time}.csv"
        _buf_fila(self, arch,
                  "Simulacion_ID,Tick,N,Factor_tec_medio_T,Metabolismo_medio_m,Costo_sistema_c,N_estrella_teorica,"
                  "u_observada,Energia_renov_dia,Energia_metabolismo_dia,Energia_movimiento_dia,"
                  "Energia_pago_no_renov_dia,Demanda_total_dia,Oferta_sobre_demanda,Parches_renov_stock_mayor_1,"
                  "Costo_pagado_medio,T_ponderada,Progreso_real,N_estrella_efectiva,Umbral_energia_medio,Umbral_seguridad_medio,"
                  "Umbral_social_medio,Excedente_energia_adultos,Frac_adultos_energia_sobre_umbral",
                  f"{sim_id},{tick},{n},{t_med:.6g},{m_med:.6g},{c_sis:.6g},{n_estrella:.6g},{u_obs:.6g},"
                  f"{d_flujo['energia_renov']:.6g},{d_flujo['energia_metab']:.6g},{d_flujo['energia_mov']:.6g},"
                  f"{d_flujo['energia_pago_nr']:.6g},{demanda:.6g},"
                  f"{(d_flujo['energia_renov'] / demanda) if demanda > 0 else 0.0:.6g},{frac_vivos:.4f},"
                  f"{c_pag:.6g},{t_pond:.6g},{prog:.6g},{n_eff:.6g},{u_en:.6g},{u_se:.6g},{u_so:.6g},{exc_en:.6g},{frac_en:.4f}")
        self._ult_capacidad_carga = {'N_estrella': n_estrella, 'frac_parches_vivos': frac_vivos, 'u_obs': u_obs}
        self._v10 = {'x_nr': 0.0, 'x_ren': 0.0}

    def _registrar_diagnostico_cosecha(self, tick):
        """
        20261014 (petición del usuario): registro de SOLO LECTURA cada 10 días para distinguir tres explicaciones de
        que la cosecha de renovables no crezca con la población: competencia por parches (stock bajo, extracciones
        fallidas), tiempo (pasos y fracción de días por necesidad) o simple falta de demanda. No usa números aleatorios.
        """
        sim_id = getattr(self, 'sim_id_actual', 1)
        d = self._diag
        n = len(self.get_agentes_vivos())
        dias = 10.0
        capmax = getattr(self, 'capacidad_maxima_renovable', {})
        fr = sorted(self.recursos_renovables.get(pos, 0.0) / K for pos, K in capmax.items() if K > 0)
        stock_med = (sum(fr) / len(fr)) if fr else 0.0
        stock_p10 = fr[int(0.1 * (len(fr) - 1))] if fr else 0.0
        extraible = [max(0.0, self.recursos_renovables.get(pos, 0.0) - self._piso_renovable) for pos in capmax]
        f10 = (sum(1 for e in extraible if e < self.energiaminima) / len(extraible)) if extraible else 0.0
        f1 = (sum(1 for e in extraible if e < 1.0) / len(extraible)) if extraible else 0.0
        nec = dict(getattr(self, '_dbg_necesidad_activa', {}))
        dn = {k: nec.get(k, 0) - self._diag_prev_nec.get(k, 0) for k in ("Energy", "Security", "Social", "Esteem", "None")}
        self._diag_prev_nec = nec
        tot = float(sum(dn.values())) or 1.0
        ventas = getattr(self, '_mercado_acum', {}).get('ventas', 0)
        dv = ventas - self._diag_prev_ventas
        self._diag_prev_ventas = ventas
        arch = f"diagnostico_cosecha_S{sim_id:04d}_{self.sim_start_time}.csv"
        enc = ("Simulacion_ID,Tick,N,Ren_extracciones_dia,Ren_unidades_por_extraccion,Ren_fallos_dia,Ren_parches_distintos_dia,"
               "Ren_extracciones_por_agente_dia,NR_extracciones_dia,NR_fallos_dia,Pasos_por_agente_dia,Ventas_dia,"
               "Stock_renov_medio_frac,Stock_renov_p10_frac,Parches_renov_extraible_menor_10,Parches_renov_extraible_menor_1,"
               "Necesidad_Energy_frac,Necesidad_Security_frac,Necesidad_Social_frac,Necesidad_Esteem_frac,Necesidad_Ninguna_frac,"
               "Ren_extracciones_oportunistas_dia,Ren_fallos_oportunistas_dia")
        fila = (f"{sim_id},{tick},{n},{d['ren_ev'] / dias:.6g},{(d['ren_unid'] / d['ren_ev']) if d['ren_ev'] else 0.0:.6g},"
                f"{d['ren_fallos'] / dias:.6g},{d['ren_parches_dia'] / dias:.6g},{d['ren_ev'] / dias / max(1, n):.6g},"
                f"{d['nr_ev'] / dias:.6g},{d['nr_fallos'] / dias:.6g},{d['pasos'] / dias / max(1, n):.6g},{dv / dias:.6g},"
                f"{stock_med:.4f},{stock_p10:.4f},{f10:.4f},{f1:.4f},"
                f"{dn['Energy'] / tot:.4f},{dn['Security'] / tot:.4f},{dn['Social'] / tot:.4f},{dn['Esteem'] / tot:.4f},{dn['None'] / tot:.4f},"
                f"{d['ren_ev_op'] / dias:.6g},{d['ren_fallos_op'] / dias:.6g}")
        _buf_fila(self, arch, enc, fila)
        self._diag = {'ren_ev': 0, 'ren_unid': 0.0, 'ren_fallos': 0, 'ren_parches_dia': 0, 'nr_ev': 0, 'nr_fallos': 0, 'pasos': 0,
                      'ren_ev_op': 0, 'ren_fallos_op': 0}

    def _registrar_foto_agentes(self, tick):
        """20261010: una foto por agente vivo cada 365 días (para Gini, CV y descomposición por nivel)."""
        sim_id = getattr(self, 'sim_id_actual', 1)
        arch = f"agentes_foto_S{sim_id:04d}_{self.sim_start_time}.csv"
        # 20261124 (petición del usuario): rol, riqueza y contactos; las formas se recalculan aquí porque
        # _actualizar_formas_agentes solo corre cada 10 días (no cambia la dinámica: nadie decide con la forma)
        self._calcular_promedios_trucks_persons()
        self._actualizar_formas_agentes()
        enc = ("Simulacion_ID,Tick,Agente_ID,Edad_Anos,Nivel_tec,Factor_tec,Metabolismo,Energia,Seguridad,Social,Estima,Cruces_umbral,Rol,Riqueza,N_amigos,N_contactos,N_contactos_distintos,Familiares_vivos,Hijos,"
                   "Energia_recibida,Energia_extraida,Seguridad_recibida,Seguridad_extraida,Densidad_local,Velocidad,"
                   "Social_dado_anio,Estima_dada_anio,Receptores_distintos_anio,"
                   # 20261201: salidas de Seguridad acumuladas por canal y días con Seguridad en cero (desde que nació)
                   + ",".join(f"Seg_sale_{c}" for c in _CANALES_SALIDA_SEG) + ",Dias_seg_cero,Seguridad_regalo_menor")
        for a in self.get_agentes_vivos():
            _buf_fila(self, arch, enc,
                      f"{sim_id},{tick},{a.unique_id},{a.age / 365.0:.3f},{a.nivel_tec},{a.tec_factor:.6g},{a.metabolismo:.6g},"
                      f"{a.recursos:.6g},{a.satisfactores['Security']:.6g},{a.satisfactores['Social']:.6g},"
                      f"{a.satisfactores['Esteem']:.6g},{a.n_cruces_umbral},{a.shape},{a.recursos + a.satisfactores['Security']:.6g},{len(a.amigos)},"
                      f"{len(a.contactos)},{len(set(a.contactos))},{a._contar_familia_viva()},{len(a.children)},{a.energy_recibida:.6g},{a.energy_extraida:.6g},"
                      f"{a.security_recibida:.6g},{a.security_extraida:.6g},{a.densidad_local:.6g},{a._report_velocidad_ajustada():.6g},"
                      f"{getattr(a, '_ss_social_dado', 0.0):.6g},{getattr(a, '_ss_estima_dada', 0.0):.6g},{len(getattr(a, '_ss_receptores', ()))},"
                      + ",".join(f"{getattr(a, '_seg_salidas', {}).get(c, 0.0):.6g}" for c in _CANALES_SALIDA_SEG)
                      + f",{getattr(a, '_dias_seg_cero', 0)},{getattr(a, 'security_regalo_menor', 0.0):.6g}")
            a._ss_social_dado, a._ss_estima_dada, a._ss_receptores = 0.0, 0.0, set()
        # 20261126: Social y Estima ganadas en encuentros, por relación entre quien gana y quien la provoca (del año)
        arch2 = f"social_estima_relacion_S{sim_id:04d}_{self.sim_start_time}.csv"
        enc2 = "Simulacion_ID,Tick,Relacion,Receptor_menor,Encuentros,Social_ganado,Estima_ganada,Estima_perdida"
        for (rel, menor), v in sorted(getattr(self, '_ss_rel', {}).items()):
            _buf_fila(self, arch2, enc2, f"{sim_id},{tick},{rel},{menor},{v[0]},{v[1]:.6g},{v[2]:.6g},{v[3]:.6g}")
        self._ss_rel = {}

    def _anotar_social_estima(self, receptor, dador, d_social, d_estima):
        """
        20261126 (petición del usuario: medir Social y Estima por relación y buscar liderazgos). Registro de SOLO
        ESCRITURA: `receptor` ganó `d_social` de Social y cambió `d_estima` de Estima por encontrarse con `dador`.
        Acumula por relación (padre_hijo, hermano, amigo, otro) y si el receptor es menor de 12, y en el dador lo que
        provocó en otros y a cuántas personas distintas (columnas nuevas de la foto anual). No usa azar.
        """
        if _es_padre_hijo(receptor, dador):  # 20261128: uno o dos progenitores
            rel = "padre_hijo"
        elif _son_hermanos(receptor, dador):
            rel = "hermano"
        elif dador in receptor.amigos or receptor in dador.amigos:
            rel = "amigo"
        else:
            rel = "otro"
        if not hasattr(self, '_ss_rel'):
            self._ss_rel = {}
        v = self._ss_rel.setdefault((rel, int(receptor.age < 12 * 365)), [0, 0.0, 0.0, 0.0])
        v[0] += 1
        v[1] += d_social
        if d_estima >= 0:
            v[2] += d_estima
        else:
            v[3] -= d_estima
        dador._ss_social_dado = getattr(dador, '_ss_social_dado', 0.0) + d_social
        dador._ss_estima_dada = getattr(dador, '_ss_estima_dada', 0.0) + d_estima
        if not hasattr(dador, '_ss_receptores'):
            dador._ss_receptores = set()
        dador._ss_receptores.add(receptor.unique_id)

    def _registrar_extraccion_tick(self, tipo, posicion, agente, cantidad):
        """
        20261008: anota que `agente` extrajo `cantidad` del parche `posicion` hoy (tipo 'R' renovable,
        'N' no renovable). Insumo de `_liquidar_extraccion_cooperativa`. No usa números aleatorios.
        20261128: se anota siempre (también sin extracción cooperativa, E31): de aquí salen los encuentros sociales
        de quienes extraen juntos.
        """
        reg = self._extracciones_tick.setdefault((tipo, posicion), {})
        if agente.unique_id in reg:
            reg[agente.unique_id][1] += cantidad
        else:
            reg[agente.unique_id] = [agente, cantidad]

    def _encuentros_extraccion(self, registro):
        """
        20261128 (decisión del usuario): quienes extraen del MISMO parche el mismo día tienen un encuentro social. Cada
        quien tiene uno al día (aunque extraiga de dos parches), con la persona que su memoria marca como más
        prometedora entre las que extrajeron con ella (empates al azar). Si a una persona ya la eligieron, igual elige
        a la suya. Se recorre en orden de (tipo, posición) y de id.
        """
        ya = set()
        for (tipo, pos), reg in sorted(registro.items(), key=lambda kv: (kv[0][0], kv[0][1])):
            ags = [ag for _id, (ag, _b) in sorted(reg.items()) if getattr(ag, 'is_alive', False)]
            if len(ags) < 2:
                continue
            for ag in ags:
                if ag.unique_id in ya:
                    continue
                otros = [o for o in ags if o is not ag]
                probs = [ag._mem_prob_bueno(o) for o in otros]
                pmax = max(probs)
                elegido = random.choice([o for o, p in zip(otros, probs) if p == pmax])
                ya.add(ag.unique_id)
                ag._encuentro_social(elegido, ag._factor_vinculo(elegido))
                self._n_encuentros_extraccion = getattr(self, '_n_encuentros_extraccion', 0) + 1

    def _liquidar_extraccion_cooperativa(self):
        """
        20261008 (decidido con el usuario): EXTRACCIÓN COOPERATIVA. Al final del día, en cada parche donde
        extrajeron n >= 2 agentes distintos, cada uno recibe (n-1) veces lo que ya extrajo (su cantidad
        queda multiplicada por n), sin costo adicional. Lo adicional no puede exceder lo que queda en el
        parche; si no alcanza, se reparte en proporción a lo extraído (en unidades enteras). Solo reciben los agentes que siguen vivos. El parche pierde exactamente lo que ganan
        los agentes; un parche no renovable que llega a 0 se rellena y sube de nivel igual que en
        `_extraer_no_renovable_con_costo`. Se procesa en orden de (tipo, posición): sin números
        aleatorios, el resultado no depende del orden en que actuaron los agentes. Registra cada parche
        con cooperación en `extraccion_cooperativa_S*.csv`.
        """
        registro = self._extracciones_tick
        self._extracciones_tick = {}
        if not registro:
            return
        self._encuentros_extraccion(registro)  # 20261128: encuentros sociales de quienes extrajeron juntos
        if not self.extraccion_cooperativa:
            return
        tick = self.schedule.steps
        for (tipo, pos), reg in sorted(registro.items(), key=lambda kv: (kv[0][0], kv[0][1])):
            n = len(reg)
            if n < 2:
                continue
            base_total = sum(b for _, b in reg.values())
            pedido = (n - 1) * base_total
            capa = self.recursos_renovables if tipo == 'R' else self.recursos_no_renovables
            stock = max(0.0, capa.get(pos, 0.0))
            disponible = max(0.0, stock - (self._piso_renovable if tipo == 'R' else 0.0))  # 20261010: piso de 1 unidad
            factor = min(1.0, disponible / pedido) if pedido > 0 else 0.0
            aplicado = 0.0
            for ag, b in reg.values():
                if not getattr(ag, 'is_alive', False):
                    continue
                extra = (n - 1) * b * factor
                extra = float(int(extra + 1e-9))  # unidades enteras (renovables y no renovables)
                if extra <= 0:
                    continue
                if tipo == 'R':
                    _T = getattr(ag, '_t_ultimo', 1.0)  # 20261127: la tecnología que ya pagó en su extracción de hoy
                    ag.recursos += extra * _T
                    ag.energy_extraida += extra * _T
                    ag.ult_extraccion += extra * _T  # 20261011
                    self._X_ren_tick += extra
                    self._flujo['energia_renov'] += extra * _T
                else:
                    ag.satisfactores["Security"] += extra
                    ag.security_extraida += extra
                    self._X_nr_tick += extra  # 20261010: insumo del factor F
                aplicado += extra
            nuevo = max(0.0, stock - aplicado)
            capa[pos] = nuevo
            if tipo == 'N' and nuevo <= 1e-9:
                capacidad_inicial = self.capacidad_inicial_no_renovable.get(pos, 0.0)
                if capacidad_inicial > 0:
                    nivel = self.nivel_no_renovable.get(pos, 0)
                    capa[pos] = capacidad_inicial
                    self.nivel_no_renovable[pos] = nivel + 1
                    self._F_parche[pos] = self._factor_al_rellenar(pos)  # 20261010/11
            c = self._coop
            c['eventos'] += 1
            c['n_max'] = max(c['n_max'], n)
            c['extra_renovable' if tipo == 'R' else 'extra_no_renovable'] += aplicado
            if factor < 1.0:
                c['limitado_por_parche'] += 1
            registrar_extraccion_cooperativa_acumulativo(self, tick, tipo, pos, n, base_total, pedido, aplicado)

    def _estima_contar_agente_dias(self):
        """
        20261008: suma al acumulado de cada grupo (menores de 12 años / adultos) los agentes vivos de
        este tick (un agente-día cada uno), ANTES de que actúen los agentes: así los cruces de este tick
        ya cuentan el día de hoy. Insumo de `_bono_estima_cruce`. No usa números aleatorios.
        """
        if not getattr(self, 'estima_bono_adaptativo', False):
            return
        limite = 12 * 365
        menores = adultos = 0
        for a in self.get_agentes_vivos():
            if a.age < limite:
                menores += 1
            else:
                adultos += 1
        self._estima_acum['menor']['ad'] += menores
        self._estima_acum['adulto']['ad'] += adultos

    def get_agentes_vivos(self):
        """Cache de agentes vivos - CORRECCIÓN para garantizar actualización"""
        # SIEMPRE reconstruir si está marcado como dirty
        if self._cache_dirty or self._agentes_vivos_cache is None:
            # Reconstruir cache
            self._agentes_vivos_cache = [a for a in self.schedule.agents if hasattr(a, 'is_alive') and a.is_alive]
            self._cache_dirty = False

            # Debug para diagnóstico
            #if self.schedule.steps % 7 == 0 and self.schedule.steps > 0:
                #print(
                    #f"🔄 Cache reconstruido en tick {self.schedule.steps}: {len(self._agentes_vivos_cache)} agentes vivos")

        return self._agentes_vivos_cache

    def marcar_cache_como_dirty(self):
        """Marcar cache como obsoleta"""
        self._cache_dirty = True

    def _actualizar_medianas_poblacion_actual(self):
        """
        20260814 (petición del usuario — referencia dual/coetaneidad,
        decidido: aplica a los 6 factores de protección Y al de riesgo).
        Mismas 7 cantidades que `semilla_satisfactores` (congelada en el
        tick 0 por `_crear_referencia_fija`), pero recalculadas de la
        población VIVA de este tick — sin congelar. Se llama UNA vez por
        tick, antes de `schedule.step()`, para que todos los agentes usen
        el mismo snapshot estable durante su turno (evita O(N²): recalcular
        dentro del step() de cada agente recorrería a todos los demás por
        cada agente).

        Con población muy chica la mediana se vuelve inestable/poco
        significativa — decisión explícita del usuario: no se le pone
        ningún resguardo especial, la fórmula ya se autolimita (si el
        agente ES la mediana, razon_actual≈1, log≈0, término neutro).
        """
        vivos = self.get_agentes_vivos()
        if not vivos:
            # Sin nadie vivo no hay a quién calcularle nada este tick — se
            # deja el valor previo (o el default de abajo si es el primero),
            # inofensivo porque no habrá agentes que lo consulten.
            if not hasattr(self, 'medianas_poblacion_actual'):
                self.medianas_poblacion_actual = {
                    'mediana_energy': self.energiaminima, 'mediana_security': self.energiaminima,
                    'mediana_social': 0.0, 'mediana_esteem': 0.0,
                    'mediana_familiares': 0.0, 'mediana_amigos': 0.0, 'mediana_hijos': 0.0,
                    'mediana_contactos_amigos': 0.0, 'n': 0,
                }
            return

        self.medianas_poblacion_actual = {
            'mediana_energy': float(np.median([a.recursos for a in vivos])),
            'mediana_security': float(np.median([a.satisfactores["Security"] for a in vivos])),
            'mediana_social': float(np.median([a.satisfactores["Social"] for a in vivos])),
            'mediana_esteem': float(np.median([a.satisfactores["Esteem"] for a in vivos])),
            'mediana_familiares': float(np.median([a._contar_familia_viva() for a in vivos])),
            'mediana_amigos': float(np.median([len(a.amigos) for a in vivos])),
            'mediana_hijos': float(np.median([len(a.children) for a in vivos])),
            # 20260815 (petición del usuario — factor de red de amigos):
            # mediana de CONTACTOS con amigos, sin lado de semilla (los
            # fundadores no tienen historial de contactos en el tick 0).
            'mediana_contactos_amigos': float(np.median([a._contar_contactos_con_amigos() for a in vivos])),
            # 20260817 (3/3) — tamaño de muestra detrás de esta mediana, para
            # el diagnóstico de "vara ganadora" (ver _termino_coetaneidad y
            # changelog_maslow_v3.md sección "20260817"). No participa en
            # ningún cálculo de la fórmula, solo diagnóstico.
            'n': len(vivos),
        }

    @staticmethod
    def _medianas_de_grupo(grupo):
        """
        20260816 — mismas 8 cantidades (las 7 de siempre + contactos con
        amigos), calculadas sobre un grupo arbitrario de agentes VIVOS. Se
        extrae aparte para no duplicar la fórmula entre
        `_actualizar_medianas_poblacion_actual` (toda la población) y
        `_actualizar_medianas_por_generacion` (una por generación).
        """
        return {
            'mediana_energy': float(np.median([a.recursos for a in grupo])),
            'mediana_security': float(np.median([a.satisfactores["Security"] for a in grupo])),
            'mediana_social': float(np.median([a.satisfactores["Social"] for a in grupo])),
            'mediana_esteem': float(np.median([a.satisfactores["Esteem"] for a in grupo])),
            'mediana_familiares': float(np.median([a._contar_familia_viva() for a in grupo])),
            'mediana_amigos': float(np.median([len(a.amigos) for a in grupo])),
            'mediana_hijos': float(np.median([len(a.children) for a in grupo])),
            'mediana_contactos_amigos': float(np.median([a._contar_contactos_con_amigos() for a in grupo])),
            # 20260817 (3/3): tamaño de muestra -- ver nota en
            # _actualizar_medianas_poblacion_actual.
            'n': len(grupo),
        }

    def _actualizar_medianas_por_generacion(self):
        """
        20260816 (petición del usuario — "cohorte anterior" = generación de
        los padres, definición demográfica genealógica: 0=fundadores,
        1=hijos de fundadores, 2=nietos, etc. — ver `TurtleAgent.generacion`
        y `create_new_agent`). Agrupa a la población VIVA por generación y
        calcula las mismas 8 medianas de `_medianas_de_grupo` para cada una.
        Guardado en `self.medianas_por_generacion` (dict: número de
        generación → dict de medianas), recalculado cada tick igual que
        `medianas_poblacion_actual`.

        Con generaciones sin nadie vivo (la propia, o la anterior a la que
        un agente quisiera comparar) no hay entrada en el dict — quien
        consulte esto debe resolver el respaldo (a `medianas_poblacion_
        actual` o a la semilla), no se decide aquí.
        """
        vivos = self.get_agentes_vivos()
        self.medianas_por_generacion = {}
        if not vivos:
            return
        por_generacion = {}
        for a in vivos:
            por_generacion.setdefault(getattr(a, 'generacion', 0), []).append(a)
        for gen, grupo in por_generacion.items():
            self.medianas_por_generacion[gen] = self._medianas_de_grupo(grupo)

    def _actualizar_medianas_por_generacion_y_franja(self):
        """
        20260817 (petición del usuario -- experimento de coetaneidad con
        bandas de edad, modos "bandas_comoda"/"producto_bandas" de
        COETANEIDAD_MODO). Extiende _actualizar_medianas_por_generacion:
        para cada generación, además parte a sus agentes vivos en las 8
        franjas de _FRANJAS_EDAD_DIAS y calcula las mismas 8 medianas de
        _medianas_de_grupo para cada combinación (generación, franja).
        Guardado en self.medianas_por_generacion_y_franja (dict:
        generación -> dict: nombre_franja -> medianas). Combinaciones sin
        ningún agente vivo no tienen entrada -- el respaldo (a
        medianas_por_generacion sin banda, y de ahí a la semilla) se
        resuelve en el punto de consulta
        (`_referencia_cohorte_anterior_por_edad`), no aquí.

        Solo se llama cuando COETANEIDAD_MODO lo necesita (ver step()) --
        cruzar generación × franja es más caro que las medianas planas y
        no vale la pena calcularlo en corridas que no lo usan.
        """
        vivos = self.get_agentes_vivos()
        self.medianas_por_generacion_y_franja = {}
        if not vivos:
            return
        por_generacion = {}
        for a in vivos:
            por_generacion.setdefault(getattr(a, 'generacion', 0), []).append(a)
        _vecina = _COETANEIDAD_MODOS.get(self.coetaneidad_modo, ('comoda', None))[1] == 'vecina'  # 20261129
        for gen, grupo_gen in por_generacion.items():
            por_franja = {}
            if _vecina:
                for nombre_franja, grupo_franja in _grupos_con_franjas_vecinas(grupo_gen).items():
                    por_franja[nombre_franja] = self._medianas_de_grupo(grupo_franja)
            for nombre_franja, lo, hi in ([] if _vecina else _FRANJAS_EDAD_DIAS):
                grupo_franja = [a for a in grupo_gen if lo <= a.age < hi]
                if grupo_franja:
                    por_franja[nombre_franja] = self._medianas_de_grupo(grupo_franja)
            if por_franja:
                self.medianas_por_generacion_y_franja[gen] = por_franja
            # 20261203 COHORTE_ANTERIOR_HISTORICA: se guarda la vara de cada franja solo mientras la generación tiene
            # miembros propios en ella; al salir de esa edad queda congelada como "lo que tenían a esa edad".
            if self.cohorte_anterior_historica and por_franja:
                hist = self.historico_generacion_y_franja.setdefault(gen, {})
                for nombre_franja, lo, hi in _FRANJAS_EDAD_DIAS:
                    if nombre_franja in por_franja and any(lo <= a.age < hi for a in grupo_gen):
                        hist[nombre_franja] = por_franja[nombre_franja]

    def _actualizar_medianas_actual_por_franja(self):
        """
        20260817 -- análogo a _actualizar_medianas_por_generacion_y_franja
        pero para la referencia de "población actual" (vivos), sin partir
        por generación: solo por las 8 franjas de _FRANJAS_EDAD_DIAS.
        Guardado en self.medianas_actual_por_franja (dict: nombre_franja
        -> medianas). Franjas sin nadie vivo no tienen entrada -- respaldo
        a medianas_poblacion_actual (plana) en el punto de consulta.
        """
        vivos = self.get_agentes_vivos()
        self.medianas_actual_por_franja = {}
        if _COETANEIDAD_MODOS.get(self.coetaneidad_modo, ('comoda', None))[1] == 'vecina':  # 20261129
            for nombre_franja, grupo in _grupos_con_franjas_vecinas(vivos).items():
                self.medianas_actual_por_franja[nombre_franja] = self._medianas_de_grupo(grupo)
            return
        for nombre_franja, lo, hi in _FRANJAS_EDAD_DIAS:
            grupo = [a for a in vivos if lo <= a.age < hi]
            if grupo:
                self.medianas_actual_por_franja[nombre_franja] = self._medianas_de_grupo(grupo)

    # ======================================================================
    # 🆕 MÉTODO CORREGIDO: INICIALIZACIÓN DE RECURSOS - EXACTA NETLOGO
    # ======================================================================
    def initialize_resources(self):
        """
        Inicialización de recursos renovables y no renovables.

        🆕 MODIFICACIÓN 2026-02-16: CORREGIR DISTRIBUCIÓN DE RECURSOS RENOVABLES
        CAMBIO:
            - ANTES: Renovables tenían 100 fijos por parche
            - AHORA:
                a) Cantidad total de renovables = RecursosNoRenovables (definido por usuario)
                b) Se distribuye equitativamente entre el 10% de parches renovables
                c) No renovables: misma lógica (ya estaba correcta)
        MOTIVO: El total de recursos renovables debe ser igual al total de no renovables,
                según acuerdo de diseño.
        """
        max_x, max_y = self.grid.width, self.grid.height
        self.recursos_renovables = {}
        self.recursos_no_renovables = {}
        # 20260810 (decidido con el usuario): "eras" de los no renovables —
        # capacidad con la que arrancó cada parche (para saber cuándo se
        # agotó "una vuelta completa") y el nivel de esa vuelta (sube 1 cada
        # vez que el parche se agota y se rellena; costo = 10^nivel). Ver
        # el uso en _ejecutar_busqueda (extracción) y en el precio de
        # mercado entre agentes.
        self.capacidad_inicial_no_renovable = {}
        self.nivel_no_renovable = {}

        # ----------------------------------------------------------------------
        # PARÁMETROS DE DISTRIBUCIÓN
        # ----------------------------------------------------------------------
        total_no_renovables = self.RecursosNoRenovables
        total_renovables = total_no_renovables  # 🆕 MISMA CANTIDAD PARA RENOVABLES
        _fr = getattr(self, 'renovables_factor', 1.0)       # 20261126: ver RENOVABLES_FACTOR
        if _fr != 1.0:
            total_renovables = int(round(total_renovables * _fr))

        num_parches_totales = max_x * max_y
        num_parches_renovables = int(num_parches_totales * 0.1)  # 10% parches
        num_parches_no_renovables = int(num_parches_totales * 0.1)  # 10% parches

        # ----------------------------------------------------------------------
        # RECURSOS RENOVABLES (ENERGÍA) - CORREGIDO
        # ----------------------------------------------------------------------
        if not self.ConcentratedResources:
            # DISTRIBUCIÓN ALEATORIA
            # Identificar candidatos (todos los parches)
            candidatos = [(x, y) for x in range(max_x) for y in range(max_y)]

            # 20260413 CG438592: vector compartido por lote
            # 20260708 BUG-FIX: usar posiciones pre-calculadas si disponibles en params
            _pre_res = getattr(self, '_resource_positions_precalculadas', None)
            if _pre_res is not None:
                _sr_set, _snr_set = _pre_res
                _RESOURCE_POS_CACHE[(max_x, total_no_renovables)] = (_sr_set, _snr_set)
                print(f"  Vector recursos inyectado desde parametros ({len(_sr_set)} ren, {len(_snr_set)} no-ren)")

            _cache_key_res = (max_x, total_no_renovables)
            # 20260708 BUG-FIX-B: usar posiciones del pool initializer si disponibles
            if _WORKER_POS_REN is not None and _WORKER_POS_NR is not None:
                if _cache_key_res not in _RESOURCE_POS_CACHE:
                    _RESOURCE_POS_CACHE[_cache_key_res] = (_WORKER_POS_REN, _WORKER_POS_NR)
                    print(f"  Vector recursos recibido del proceso principal ({len(_WORKER_POS_REN)} ren, {len(_WORKER_POS_NR)} no-ren)")
            if _cache_key_res not in _RESOURCE_POS_CACHE:
                _cands = [(x2, y2) for x2 in range(max_x) for y2 in range(max_y)]
                _sr = random.sample(_cands, min(num_parches_renovables, len(_cands)))
                _sr_set = set(_sr)
                _cands_nr = [(x2, y2) for x2 in range(max_x) for y2 in range(max_y) if (x2,y2) not in _sr_set]
                _snr = random.sample(_cands_nr, min(num_parches_no_renovables, len(_cands_nr)))
                _RESOURCE_POS_CACHE[_cache_key_res] = (_sr_set, set(_snr))
                print(f"  Vector recursos generado y almacenado ({len(_sr_set)} ren, {len(_snr)} no-ren)")
            else:
                print(f"  Vector recursos desde cache/proceso-principal")
            _cache_ren, _cache_nr = _RESOURCE_POS_CACHE[_cache_key_res]
            seleccionados_renov = _cache_ren
            seleccionados_no_renov_ext = _cache_nr
            self.posiciones_renovables    = _cache_ren
            self.posiciones_no_renovables = _cache_nr
            # Compatibilidad con codigo siguiente (usa lista)
            seleccionados_renov_lista = list(seleccionados_renov)

            # ======================================================================
            # 🆕 CORRECCIÓN: Distribuir total_renovables equitativamente
            # ======================================================================
            base_renov = total_renovables // num_parches_renovables if num_parches_renovables > 0 else 0
            extra_renov = total_renovables % num_parches_renovables if num_parches_renovables > 0 else 0

            for x in range(max_x):
                for y in range(max_y):
                    if (x, y) in (seleccionados_renov_lista if isinstance(seleccionados_renov, set) else seleccionados_renov):
                        recurso = base_renov
                        if extra_renov > 0:
                            recurso += 1
                            extra_renov -= 1
                        self.recursos_renovables[(x, y)] = float(recurso)
                    else:
                        self.recursos_renovables[(x, y)] = 0.0
            # ======================================================================
        else:
            # DISTRIBUCIÓN CONCENTRADA (10% del área en cuadrante negativo)
            center_x, center_y = max_x // 2, max_y // 2
            radio = int(max_x * 0.15)  # Aproximadamente 10% del área total

            # Identificar parches en el área concentrada
            parches_concentrados_renov = []
            for x in range(max_x):
                for y in range(max_y):
                    if x < center_x and ((x - 0) ** 2 + (y - center_y) ** 2) < radio ** 2:
                        parches_concentrados_renov.append((x, y))

            num_parches_concentrados = len(parches_concentrados_renov)

            # ======================================================================
            # 🆕 CORRECCIÓN: Distribuir total_renovables equitativamente
            # ======================================================================
            base_renov = total_renovables // num_parches_concentrados if num_parches_concentrados > 0 else 0
            extra_renov = total_renovables % num_parches_concentrados if num_parches_concentrados > 0 else 0

            for x in range(max_x):
                for y in range(max_y):
                    if (x, y) in parches_concentrados_renov:
                        recurso = base_renov
                        if extra_renov > 0:
                            recurso += 1
                            extra_renov -= 1
                        self.recursos_renovables[(x, y)] = float(recurso)
                    else:
                        self.recursos_renovables[(x, y)] = 0.0
            # ======================================================================

        # ----------------------------------------------------------------------
        # RECURSOS NO RENOVABLES (SEGURIDAD) - YA CORRECTO
        # ----------------------------------------------------------------------
        if not self.ConcentratedResources:
            # DISTRIBUCIÓN ALEATORIA
            # Identificar parches que NO son renovables (candidatos)
            candidatos_no_renov = []
            for x in range(max_x):
                for y in range(max_y):
                    if self.recursos_renovables.get((x, y), 0) == 0:
                        candidatos_no_renov.append((x, y))

            # 20260413 CG438592: usar cache (ya calculado junto a renovables)
            seleccionados_no_renov = seleccionados_no_renov_ext if hasattr(self, 'posiciones_no_renovables') else []

            # Distribuir el total entre los parches seleccionados
            base_no_renov = total_no_renovables // num_parches_no_renovables if num_parches_no_renovables > 0 else 0
            extra_no_renov = total_no_renovables % num_parches_no_renovables if num_parches_no_renovables > 0 else 0

            for x in range(max_x):
                for y in range(max_y):
                    if (x, y) in seleccionados_no_renov:
                        recurso = base_no_renov
                        if extra_no_renov > 0:
                            recurso += 1
                            extra_no_renov -= 1
                        self.recursos_no_renovables[(x, y)] = float(recurso)
                        # 20260810: capacidad con la que arranca este parche —
                        # se usa para saber cuándo "se agotó una vuelta
                        # completa" y subir el nivel (costo = 10^nivel).
                        self.capacidad_inicial_no_renovable[(x, y)] = float(recurso)
                    else:
                        self.recursos_no_renovables[(x, y)] = 0.0
        else:
            # DISTRIBUCIÓN CONCENTRADA (10% del área en cuadrante positivo)
            center_x, center_y = max_x // 2, max_y // 2
            radio = int(max_x * 0.15)

            # Identificar parches en el área concentrada
            parches_concentrados_no_renov = []
            for x in range(max_x):
                for y in range(max_y):
                    if x >= center_x and ((x - max_x) ** 2 + (y - center_y) ** 2) < radio ** 2:
                        parches_concentrados_no_renov.append((x, y))

            num_parches_concentrados = len(parches_concentrados_no_renov)

            # Distribuir el total entre los parches concentrados
            base_no_renov = total_no_renovables // num_parches_concentrados if num_parches_concentrados > 0 else 0
            extra_no_renov = total_no_renovables % num_parches_concentrados if num_parches_concentrados > 0 else 0

            for x in range(max_x):
                for y in range(max_y):
                    if (x, y) in parches_concentrados_no_renov:
                        recurso = base_no_renov
                        if extra_no_renov > 0:
                            recurso += 1
                            extra_no_renov -= 1
                        self.recursos_no_renovables[(x, y)] = float(recurso)
                        # 20260810: capacidad con la que arranca este parche —
                        # se usa para saber cuándo "se agotó una vuelta
                        # completa" y subir el nivel (costo = 10^nivel).
                        self.capacidad_inicial_no_renovable[(x, y)] = float(recurso)
                    else:
                        self.recursos_no_renovables[(x, y)] = 0.0

        # Inicializar variables auxiliares
        self._parches_renovables_activos = set()
        self._parches_no_renovables_activos = set()
        self._actualizar_parches_activos()

        # ======================================================================
        # 🆕 INICIALIZAR CAPACIDAD MÁXIMA PARA REGENERACIÓN
        # ======================================================================
        self.capacidad_maxima_renovable = {}
        for pos, recurso in self.recursos_renovables.items():
            if recurso > 0:
                self.capacidad_maxima_renovable[pos] = recurso
        # ======================================================================

    def _actualizar_parches_activos(self):
        """Actualizar cache de parches con recursos disponibles"""
        self._parches_renovables_activos = {
            pos for pos in self.recursos_renovables
            if self.renovable_disponible(pos)  # 20261014: con piso, solo los que tienen algo extraíble
        }
        self._parches_no_renovables_activos = {
            pos for pos, recurso in self.recursos_no_renovables.items()
            if recurso > 0
        }

    def _init_km_survival(self):
        """
        Réplica exacta de to init-km-survival de NetLogo.
        Inicializa la lista de probabilidades de supervivencia S(t) = exp(-t / max_days)
        para t = 0..max_days donde max_days = EsperanzaVida * 365
        """
        max_days = self.EsperanzaVida * 365
        self.km_survival_list = []

        # Calcular S(t) = exp(-t / max_days) para cada día t desde 0 hasta max_days
        # Esto replica exactamente el foreach en NetLogo líneas 617-622
        for t in range(int(max_days) + 1):
            # exp(-t / max_days) es la probabilidad de supervivencia al día t
            survival_prob = exp(-t / max_days)
            self.km_survival_list.append(survival_prob)

    def _next_id(self):
        """CORRECCIÓN MESA 3.x: next_id() fue eliminado en Mesa 3.x.
        Esta implementación propia funciona en todas las versiones."""
        self._id_counter += 1
        return self._id_counter

    def create_new_agent(self, parent_id, pos, base_resources=100):
        #"""Versión optimizada"""
        age_in_days = 0
        new_agent = TurtleAgent(self._next_id(), self, age_in_days,
                                initial_resources=base_resources, is_trader=random.choice([True, False]))
        new_agent.parent = _get_agent_by_id(self.schedule, parent_id)
        new_agent.padres = [new_agent.parent] if new_agent.parent is not None else []  # 20261128
        # 20260816 (petición del usuario — "cohorte anterior"): generación
        # heredada del padre (+1); si por algún motivo no se encontró el
        # padre, se queda en 0 (el default de __init__) en vez de romperse.
        if new_agent.parent is not None:
            new_agent.generacion = getattr(new_agent.parent, 'generacion', 0) + 1
            # 20261010 (decidido con el usuario): el hijo nacido DESPUÉS de que el padre adopta hereda su nivel
            if self.factor_emergente and new_agent.parent.nivel_tec > 0:
                new_agent._adoptar_tec(new_agent.parent.nivel_tec, new_agent.parent.tec_factor, "descendencia",
                                       f"agente_{new_agent.parent.unique_id}")
            # 20261124 (REV-2): los hermanos solo se registraban entre los hijos iniciales; ningún nacido
            # durante la corrida tenía hermanos en familia_factor ni en la cascada de ayuda a menores.
            for _h in new_agent.parent.children:
                if _h is not new_agent and _h.is_alive:
                    new_agent.hermanos.append(_h.unique_id)
                    _h.hermanos.append(new_agent.unique_id)
        self.schedule.add(new_agent)
        # 20260717 FIX-O2: registrar al recién nacido en _agentes_dict (ver FIX-O1).
        # Sin esto, cada nacimiento reproducía el defecto para el nuevo agente.
        self._agentes_dict[new_agent.unique_id] = new_agent
        self.grid.place_agent(new_agent, pos)
        self.marcar_cache_como_dirty()  # Cache obsoleta
        return new_agent

    def _asignar_primeros_amigos_fundadores(self):
        """
        20261128 (decisión del usuario): todo fundador empieza con un primer amigo. El progenitor asignado es el primer
        amigo de su hijo (y el hijo, del progenitor). Quienes quedan sin ningún amigo (adultos sin hijos asignados y
        menores sin progenitor posible) se emparejan al azar entre sí, la misma regla que antes se usaba solo con los
        adultos sin hijos; si sobra uno, se une a un par al azar. Cada primera amistad deja un recuerdo bueno en cada
        lado y después sigue las reglas de cualquier amistad (olvido y cupo).
        """
        agentes = [a for a in self.schedule.agents if getattr(a, 'is_alive', False)]
        for a in agentes:
            for p in a.padres:
                a._hacer_primer_amigo(p)
                if getattr(self, 'amistad_cierre_por_muerte', False):  # 20261214 (punto 6): inicio registrado
                    registrar_relacion_acumulativo(self, p.unique_id, a.unique_id, "amigo_primero", self.sim_id_actual)
        sin = [a for a in agentes if not a.amigos]
        random.shuffle(sin)
        pares = [(sin[i], sin[i + 1]) for i in range(0, len(sin) - 1, 2)]
        if len(sin) % 2 == 1 and len(sin) >= 3:
            pares.append((sin[-1], random.choice(sin[:-1])))
        for a1, a2 in pares:
            a1._hacer_primer_amigo(a2)
            registrar_relacion_acumulativo(self, a1.unique_id, a2.unique_id, "amigo", self.sim_id_actual)
        self._n_primeros_amigos = {'padre_hijo': sum(len(a.padres) for a in agentes), 'pares': len(pares),
                                   'sin_amigo': sum(1 for a in agentes if not a.amigos)}

    def _asignar_amistades_entre_adultos_sin_hijos(self):
        """
        Asigna amistades entre adultos sin hijos durante la inicialización.

        🆕 NUEVA FUNCIÓN 2026-02-16: REEMPLAZA A _asignar_amistades_aleatorias()
        MOTIVO:
            - ANTERIOR: Se asignaban amistades aleatorias entre pares de adultos con probabilidad 25%
            - AHORA: Se asignan amistades SOLO entre adultos que NO tienen hijos
        MECANISMO:
            1. Selecciona adultos sin hijos (edad >= 12 años y sin hijos)
            2. Los mezcla aleatoriamente
            3. Los empareja en grupos de dos
            4. Cada par forma una amistad recíproca (100% de probabilidad)
            5. Se registra cada amistad en archivo relaciones_ACUMULADO

        JUSTIFICACIÓN:
            - Adultos con hijos ya tienen red familiar; los sin hijos necesitan red social
            - Garantiza diversidad estructural en la red sin sobrecargar de amistades
            - Relación determinista (no probabilística) para asegurar conectividad básica

        NOTA: Esta función se llama desde initialize_agents() después de
              la asignación familiar.
        """
        # Obtener todos los agentes adultos sin hijos (>12 años y sin hijos)
        agentes_adultos_sin_hijos = [
            agente for agente in self.schedule.agents
            if (agente.is_alive and
                agente.age >= (12 * 365) and
                len(agente.children) == 0)
        ]

        if len(agentes_adultos_sin_hijos) < 2:
            print(
                f"⚠️  No hay suficientes adultos sin hijos para formar amistades (solo {len(agentes_adultos_sin_hijos)})")
            return

        print(f"\n🔗 FORMANDO AMISTADES ENTRE ADULTOS SIN HIJOS:")
        print(f"   Adultos sin hijos disponibles: {len(agentes_adultos_sin_hijos)}")

        # Mezclar aleatoriamente
        random.shuffle(agentes_adultos_sin_hijos)

        amistades_formadas = 0

        # Emparejar en grupos de dos
        for i in range(0, len(agentes_adultos_sin_hijos) - 1, 2):
            agente1 = agentes_adultos_sin_hijos[i]
            agente2 = agentes_adultos_sin_hijos[i + 1]

            # Verificar que no sean el mismo agente (por seguridad)
            if agente1.unique_id == agente2.unique_id:
                continue

            # Verificar que no sean ya amigos
            ya_son_amigos = False
            for amigo in agente1.amigos:
                if hasattr(amigo, 'unique_id') and amigo.unique_id == agente2.unique_id:
                    ya_son_amigos = True
                    break

            if not ya_son_amigos:
                # Formar amistad recíproca
                agente1.amigos.append(agente2)
                agente2.amigos.append(agente1)
                # 20260717 FIX-P8: las amistades sembradas en la inicialización
                # también quedan sujetas al olvido: se sellan en el tick 0 y, si
                # los fundadores no se reencuentran, se disuelven como cualquier
                # otra. No son un privilegio permanente.
                if not hasattr(agente1, 'amigos_ultimo_encuentro'):
                    agente1.amigos_ultimo_encuentro = {}
                if not hasattr(agente2, 'amigos_ultimo_encuentro'):
                    agente2.amigos_ultimo_encuentro = {}
                agente1.amigos_ultimo_encuentro[agente2.unique_id] = 0
                agente2.amigos_ultimo_encuentro[agente1.unique_id] = 0

                # Registrar la relación
                registrar_relacion_acumulativo(
                    self,
                    agente1.unique_id,
                    agente2.unique_id,
                    "amigo",
                    self.sim_id_actual
                )

                amistades_formadas += 1

        print(f"   Amistades formadas: {amistades_formadas}")
        if amistades_formadas > 0:
            promedio = (amistades_formadas * 2) / len(agentes_adultos_sin_hijos)
            print(f"   Promedio de amigos por adulto sin hijos: {promedio:.2f}")

    def initialize_agents(self):
        """Inicialización MODIFICADA con ajuste de edad promedio exacto Y AMISTADES ENTRE ADULTOS SIN HIJOS"""
        all_agents = []

        # ⭐⭐ INICIALIZAR KAPLAN-MEIER AL INICIO (si corresponde) ⭐⭐
        if not self.MuerteProb and not self.MuerteNormal:
            self._init_km_survival()

        # ======================================================================
        # MODIFICACIÓN PRINCIPAL: GENERAR EDADES CON PROMEDIO EXACTO USANDO CACHE
        # ======================================================================
        # Generar edades ajustadas con promedio exacto igual a edad_objetivo
        # Usar cache para reutilizar vectores de edades
        # 20260708 BUG-FIX: usar vector pre-calculado si disponible en params
        _vec_pre = getattr(self, '_vector_edades_precalculado', None)
        edades_en_dias = generar_edades_ajustadas(
            self.num_agents, self.edad_objetivo, usar_cache=True,
            vector_precalculado=_vec_pre)

        # Verificar el promedio resultante
        promedio_edades_dias = sum(edades_en_dias) / len(edades_en_dias)
        promedio_edades_años = promedio_edades_dias / 365

        # Crear agentes con las edades ajustadas
        for i in range(self.num_agents):
            age_in_days = int(edades_en_dias[i])  # Usar la edad ajustada

            a = TurtleAgent(self._next_id(), self, age_in_days,
                            initial_resources=self.energiaminima, is_trader=random.choice([True, False]), es_fundador=True)
            self.schedule.add(a)
            # ==================================================================
            # 20260717 FIX-O1: poblar _agentes_dict al crear el agente.
            # ------------------------------------------------------------------
            # MOTIVO: OPT-4 introdujo self._agentes_dict = {} como caché de
            #   lookup O(1) para _get_agent_by_id(), pero NUNCA se le insertó un
            #   solo agente: en todo el archivo sólo existía la creación vacía y
            #   un .pop() al morir. El diccionario permanecía vacío toda la
            #   simulación, de modo que _get_agent_by_id() devolvía siempre None
            #   —sin caer al escaneo lineal de respaldo, porque su guarda es
            #   `hasattr(model, '_agentes_dict')`, que es True aunque esté vacío—.
            # CONSECUENCIA: NINGÚN agente podía ser localizado por id. Verificado
            #   en el piloto 20260717134804: no_en_schedule = 227996 y no_vivo = 0
            #   (si alguna vez lo encontrara, algunos estarían muertos y no_vivo
            #   sería > 0). Ninguna amistad emergente podía formarse: el candidato
            #   superaba el umbral y moría en el lookup. Es la causa raíz del
            #   "Amigos_Count = 0" documentado ya el 2026-01-30, y explica por qué
            #   bajar los umbrales de 100/30 a 10/5 no tuvo efecto.
            # ALCANCE: afecta también la protección OR familiar (línea ~6047, que
            #   consulta _agentes_dict para padre/hermanos vivos) y la asignación
            #   de new_agent.parent en la reproducción. Las 100 corridas OFAT
            #   previas al 20260717 corrieron con ambos mecanismos inertes.
            # ==================================================================
            self._agentes_dict[a.unique_id] = a

            if self.ConcentratedStart:
                center_x, center_y = self.grid.width // 2, self.grid.height // 2
                max_offset = 3
                x = np.clip(int(center_x + random.uniform(-max_offset, max_offset)), 0, self.grid.width - 1)
                y = np.clip(int(center_y + random.uniform(-max_offset, max_offset)), 0, self.grid.height - 1)
                pos = (x, y)
            else:
                # CORRECCIÓN MESA 3.x: find_empty() fue eliminado.
                # Mesa 3.x ofrece grid.empties (set de coords libres) en su lugar.
                if _MESA_MAJOR >= 3:
                    empties = list(self.grid.empties)
                    pos = random.choice(empties) if empties else None
                else:
                    pos = self.grid.find_empty()

            if pos:
                self.grid.place_agent(a, pos)
                all_agents.append(a)
            else:
                self.schedule.remove(a)

        # 🆕 CALCULAR EDAD PROMEDIO INICIAL (en días)
        if all_agents:
            # Debe ser igual a edad_objetivo * 365 (dentro de la tolerancia)
            self.edad_promedio_inicial = sum(agente.age for agente in all_agents) / len(all_agents)
            self.edad_promedio_calibracion = self.edad_promedio_inicial  # 🆕 Inicializar calibración
        else:
            self.edad_promedio_inicial = self.edad_objetivo * 365  # Valor por defecto
            self.edad_promedio_calibracion = self.edad_objetivo * 365  # 🆕

        # ======================================================================
        # 🆕 MODIFICACIÓN: 2024-01-01 - ASIGNACIÓN SISTEMÁTICA DE HIJOS Y HERMANOS
        # ======================================================================
        # MOTIVO: Asignar hijos a adultos y hermanos entre agentes al inicio
        # CAMBIO: Sistema completo de asignación familiar bidireccional
        # ARCHIVOS NETLOGO DE REFERENCIA: setup-turtles (líneas ~1800-1900)
        # ======================================================================

        # 1. Identificar adultos en edad reproductiva (12-55 años)
        # 20260804 (tarea 7, consolidación de rango): antes filtraba 12-50 con
        # este mismo comentario diciendo "15-50" — ni el comentario ni el
        # límite superior coincidían con el resto del archivo. Consolidado al
        # rango 12-55 usado en la compuerta de disparo de reproducción y en
        # FIX-AD (ver changelog_maslow_v3.md, sección FIX-AD, 20260802).
        adultos_reproductivos = [a for a in all_agents if (12 * 365) <= a.age <= (55 * 365)]

        # 2. Identificar jóvenes menores de 12 años (potenciales hijos)
        jovenes_menores = [a for a in all_agents if a.age < (12 * 365)]

        # 3. Asignar 1-2 hijos a cada adulto reproductivo
        random.shuffle(jovenes_menores)
        random.shuffle(adultos_reproductivos)

        # 20261126 (ver PADRES_INICIALES_REGLA): regla "factible". Cada menor, en orden aleatorio, recibe como padre al
        # candidato posible con menos hijos asignados hasta ese momento (empates al azar). Posible = edad dentro de
        # PADRES_INICIALES_EDAD y al menos PADRES_INICIALES_DIF_MIN años mayor que el menor. Un menor sin ningún
        # candidato posible queda sin padre. Un padre puede quedar con más de 2 hijos.
        if getattr(self, 'padres_iniciales_regla', 'original') == "factible":
            _emin, _emax = self.padres_iniciales_edad
            _posibles_padres = [a for a in all_agents if (_emin * 365) <= a.age <= (_emax * 365)]
            _hijos_de = {a.unique_id: [] for a in _posibles_padres}
            for hijo in jovenes_menores:
                cand = [a for a in _posibles_padres if a.age - hijo.age >= self.padres_iniciales_dif_min * 365]
                if not cand:
                    continue
                menos = min(len(_hijos_de[a.unique_id]) for a in cand)
                adulto = random.choice([a for a in cand if len(_hijos_de[a.unique_id]) == menos])
                hijo.parent = adulto
                hijo.padres = [adulto]  # 20261128
                adulto.children.append(hijo)
                _hijos_de[adulto.unique_id].append(hijo.unique_id)
                registrar_relacion_acumulativo(self, adulto.unique_id, hijo.unique_id, "padre", self.sim_id_actual)
            for _ids in _hijos_de.values():
                for hijo_id in _ids:
                    hijo = _get_agent_by_id(self.schedule, hijo_id)
                    if hijo:
                        hijo.hermanos = [hid for hid in _ids if hid != hijo_id]
                for i, a_id in enumerate(_ids):          # cada par de hermanos se escribe una vez
                    for b_id in _ids[i + 1:]:
                        par_ordenado = sorted([a_id, b_id])
                        registrar_relacion_acumulativo(self, par_ordenado[0], par_ordenado[1], "hermano",
                                                       self.sim_id_actual)
            adultos_reproductivos = []           # la regla original de abajo no corre

        hijo_index = 0
        for adulto in adultos_reproductivos:
            # Cada adulto obtiene entre 1 y 2 hijos si hay disponibles
            num_hijos = random.randint(1, 2)
            hijos_asignados = []

            for _ in range(num_hijos):
                if hijo_index < len(jovenes_menores):
                    hijo = jovenes_menores[hijo_index]
                    hijo_index += 1

                    # Establecer relación padre-hijo bidireccional
                    hijo.parent = adulto
                    hijo.padres = [adulto]  # 20261128
                    adulto.children.append(hijo)
                    hijos_asignados.append(hijo.unique_id)

                    # Registrar relación padre-hijo
                    registrar_relacion_acumulativo(self, adulto.unique_id, hijo.unique_id, "padre", self.sim_id_actual)

            # 4. Asignar hermanos entre hijos del mismo padre
            if len(hijos_asignados) > 1:
                for i, hijo_id in enumerate(hijos_asignados):
                    hijo = _get_agent_by_id(self.schedule, hijo_id)
                    if hijo:
                        # Todos los otros hijos del mismo padre son hermanos
                        hermanos_ids = [hid for hid in hijos_asignados if hid != hijo_id]
                        hijo.hermanos = hermanos_ids.copy()

                        # Registrar relaciones de hermanos
                        for hermano_id in hermanos_ids:
                            if hermano_id not in hijo.hermanos:
                                # Registrar solo una vez por par
                                par_ordenado = sorted([hijo_id, hermano_id])
                                registrar_relacion_acumulativo(self, par_ordenado[0], par_ordenado[1], "hermano",
                                                               self.sim_id_actual)

        # ======================================================================
        # 🆕 MODIFICACIÓN 2026-02-16: ELIMINAR ASIGNACIÓN DE HERMANOS ENTRE ADULTOS SIN HIJOS
        # ======================================================================
        # MOTIVO: Según requerimiento, los adultos sin hijos NO deben ser emparejados como hermanos
        # CAMBIO: Se elimina el bloque completo que asignaba hermanos a adultos sin hijos
        # ANTES:
        # adultos_sin_hijos = [a for a in all_agents if len(a.children) == 0 and a.age >= (12 * 365)]
        # random.shuffle(adultos_sin_hijos)
        # for i in range(0, len(adultos_sin_hijos), 2):
        #     if i + 1 < len(adultos_sin_hijos):
        #         a1 = adultos_sin_hijos[i]
        #         a2 = adultos_sin_hijos[i + 1]
        #         a1.hermanos.append(a2.unique_id)
        #         a2.hermanos.append(a1.unique_id)
        #         registrar_relacion_acumulativo(self, a1.unique_id, a2.unique_id, "hermano", self.sim_id_actual)
        # ======================================================================

        # ======================================================================
        # 🆕 MODIFICACIÓN 2026-02-16: ELIMINAR ASIGNACIÓN DE AMISTADES ALEATORIAS ANTERIOR
        # ======================================================================
        # MOTIVO: Se reemplaza el sistema anterior de amistades aleatorias por la nueva función
        #         _asignar_amistades_entre_adultos_sin_hijos()
        # CAMBIO: Se elimina la llamada a _asignar_amistades_aleatorias()
        # ANTES: self._asignar_amistades_aleatorias()
        # AHORA: Se llama a la nueva función (ver más abajo)
        # ======================================================================

        # ======================================================================
        # 🆕 NUEVA FUNCIÓN 2026-02-16: ASIGNAR AMISTADES ENTRE ADULTOS SIN HIJOS
        # ======================================================================
        # MOTIVO: Crear red social inicial entre adultos sin hijos (no entre todos los adultos)
        # IMPORTANTE: Se ejecuta DESPUÉS de la asignación familiar
        # ======================================================================
        # 20261128 (decisión del usuario: "todos deben asignarse al inicio de la simulación, cómo se asignan padres"):
        # reemplaza a _asignar_amistades_entre_adultos_sin_hijos (que solo emparejaba adultos sin hijos).
        self._asignar_primeros_amigos_fundadores()
        # ======================================================================

        # 🆕 MODIFICACIÓN: Calcular promedios y actualizar formas al inicio
        self._calcular_promedios_trucks_persons()
        self._actualizar_formas_agentes()

    #def _asignar_amistades_aleatorias(self):
        """
        Asigna amistades aleatorias entre agentes adultos durante la inicialización.

        🆕 NUEVA FUNCIÓN 2026-02-13: AÑADIR AMIGOS ALEATORIAMENTE EN INICIALIZACIÓN
        MOTIVO: Crear red social inicial para mejorar dinámica de interacciones
        MECANISMO:
            1. Selecciona pares aleatorios de agentes adultos (>12 años)
            2. Cada par tiene probabilidad fija (25%) de formar amistad
            3. Las amistades son recíprocas (bidireccionales)
            4. Se registra cada amistad en archivo relaciones_ACUMULADO
            5. Los agentes pueden repetirse en múltiples pares

        JUSTIFICACIÓN:
            - Red social inicial cero dificulta formación temprana de amistades
            - Aleatoriedad garantiza diversidad estructural en la red
            - Adultos como base porque menores dependen de familiares

        PARÁMETROS IMPLÍCITOS:
            - PROBABILIDAD_AMISTAD = 0.25 (25% de pares forman amistad)
            - EDAD_MINIMA_AMISTAD = 12 * 365 (12 años en días)

        NOTA: Esta función se llama desde initialize_agents() después de
              la asignación familiar para evitar interferencias.
        """
        # Obtener todos los agentes adultos vivos (>12 años)
        #agentes_adultos = [
            #agente for agente in self.schedule.agents
            #if agente.is_alive and agente.age >= (12 * 365)
        #]

        #if len(agentes_adultos) < 2:
            #print("⚠️  No hay suficientes adultos para formar amistades")
            #return

        #print(f"\n🔗 FORMANDO AMISTADES ALEATORIAS ENTRE ADULTOS:")
        #print(f"   Adultos disponibles: {len(agentes_adultos)}")

        # Parámetros de configuración
        #PROBABILIDAD_AMISTAD = 0.25  # 25% de probabilidad por par
        #NUM_INTENTOS = len(agentes_adultos) * 2  # Número de pares a intentar

        #amistades_formadas = 0

        #for intento in range(NUM_INTENTOS):
            # Seleccionar dos agentes diferentes aleatoriamente
            #idx1, idx2 = random.sample(range(len(agentes_adultos)), 2)
            #agente1 = agentes_adultos[idx1]
            #agente2 = agentes_adultos[idx2]

            # Verificar que no sean el mismo agente (por seguridad)
            #if agente1.unique_id == agente2.unique_id:
                #continue

            # Decidir si forman amistad según probabilidad
            #if random.random() < PROBABILIDAD_AMISTAD:
                # Verificar que no sean ya amigos
                #ya_son_amigos = False
                #for amigo in agente1.amigos:
                    #if hasattr(amigo, 'unique_id') and amigo.unique_id == agente2.unique_id:
                        #ya_son_amigos = True
                        #break

                #if not ya_son_amigos:
                    # Formar amistad recíproca
                    #agente1.amigos.append(agente2)
                    #agente2.amigos.append(agente1)

                    # Registrar la relación
                    #registrar_relacion_acumulativo(
                        #self,
                        #agente1.unique_id,
                        #agente2.unique_id,
                        #"amigo",
                        #self.sim_id_actual
                    #)

                    #amistades_formadas += 1

        #print(f"   Amistades formadas: {amistades_formadas}")
        #print(f"   Promedio de amigos por adulto: {amistades_formadas * 2 / len(agentes_adultos):.2f}")

    def _calcular_promedios_globales(self):
        """
        Versión corregida que usa listas en lugar de generadores - INCLUYE FAMILIA Y AMISTAD

        🆕 MODIFICACIÓN 2026-02-02: MANTENER FRECUENCIA ORIGINAL
        MOTIVO: Esta función se llama cada 7 ticks (global_averages_interval = 7)
               y es necesaria para cálculos de normalización
        CAMBIO: Ninguno (se mantiene igual)
        """
        agentes_vivos = self.get_agentes_vivos()
        if not agentes_vivos:
            return

        # CORRECCIÓN: Usar listas en lugar de generadores
        self.global_averages["energy"] = _safe_mean([a.recursos for a in agentes_vivos])
        self.global_averages["security"] = _safe_mean([a.satisfactores["Security"] for a in agentes_vivos])
        self.global_averages["social"] = _safe_mean([a.satisfactores["Social"] for a in agentes_vivos])
        self.global_averages["esteem"] = _safe_mean([a.satisfactores["Esteem"] for a in agentes_vivos])
        self.global_averages["crias"] = _safe_mean([len(a.children) for a in agentes_vivos])

        # NUEVO: Calcular promedios de probabilidades
        self.global_averages["prob_muerte"] = _safe_mean([a.probabilidad_muerte_actual for a in agentes_vivos])
        self.global_averages["prob_reproduccion"] = _safe_mean(
            [a.probabilidad_reproduccion_actual for a in agentes_vivos])

        # AÑADIR PROMEDIOS DE FAMILIA Y AMISTAD PARA MONITOREO
        lista_familiares = []
        lista_amigos = []

        for agente in agentes_vivos:
            # Calcular familiares de este agente
            familiares_agente = []

            # Padre
            for _p in agente.padres:  # 20261128: uno o dos progenitores
                if _p.is_alive:
                    familiares_agente.append(_p.unique_id)

            # Hijos
            for hijo in agente.children:
                if hasattr(hijo, 'unique_id') and hijo.is_alive:
                    familiares_agente.append(hijo.unique_id)

            # Hermanos
            for hermano_id in agente.hermanos:
                hermano = _get_agent_by_id(self.schedule, hermano_id)
                if hermano and hermano.is_alive:
                    familiares_agente.append(hermano_id)

            # Eliminar duplicados y contar
            lista_familiares.append(len(set(familiares_agente)))
            lista_amigos.append(len(agente.amigos))

        self.global_averages["familiares"] = _safe_mean(lista_familiares)
        self.global_averages["amigos"] = _safe_mean(lista_amigos)

        self._last_global_update = self.schedule.steps

        # 🆕 CALCULAR ESTADÍSTICAS GLOBALES DE DENSIDAD
        self._calcular_estadisticas_densidad()

    def _calcular_estadisticas_densidad(self):
        """
        Calcula estadísticas globales de densidad poblacional.
        Basado en Sphere Handbook 2018: 3.5 m² mínimo por persona.
        """
        agentes_vivos = self.get_agentes_vivos()

        if not agentes_vivos:
            self.densidad_promedio_global = 0.0
            self.densidad_maxima_global = 0.0
            self.penalizacion_security_promedio = 0.0
            self.penalizacion_social_promedio = 0.0
            return

        # Calcular estadísticas de densidad
        densidades = []
        penalizaciones_security = []
        penalizaciones_social = []

        for agente in agentes_vivos:
            # Asegurarse de que el agente tenga los atributos de densidad
            if hasattr(agente, 'densidad_local'):
                densidades.append(agente.densidad_local)

            if hasattr(agente, 'penalizacion_densidad_security'):
                penalizaciones_security.append(agente.penalizacion_densidad_security)

            if hasattr(agente, 'penalizacion_densidad_social'):
                penalizaciones_social.append(agente.penalizacion_densidad_social)

        # Calcular promedios
        if densidades:
            self.densidad_promedio_global = calcular_media(densidades)
            self.densidad_maxima_global = max(densidades) if densidades else 0.0
        else:
            self.densidad_promedio_global = 0.0
            self.densidad_maxima_global = 0.0

        if penalizaciones_security:
            self.penalizacion_security_promedio = calcular_media(penalizaciones_security)
        else:
            self.penalizacion_security_promedio = 0.0

        if penalizaciones_social:
            self.penalizacion_social_promedio = calcular_media(penalizaciones_social)
        else:
            self.penalizacion_social_promedio = 0.0

    # ======================================================================
    # 🆕 MÉTODO CORREGIDO: REGENERACIÓN DE RECURSOS RENOVABLES - EXACTA NETLOGO
    # ======================================================================
    def _regenerar_recursos_renovables_netlogo(self):
        """
        Réplica EXACTA de NetLogo: Regeneración de recursos renovables.

        🆕 MODIFICACIÓN 2026-02-12: TASA CONFIGURABLE
        - Tasa de regeneración: (1 - NeedsGrowthFactor) por tick
        - Tope máximo: 100 unidades (configurable)
        - Solo parches con recurso < 100

        🆕 MODIFICACIÓN 2026-02-16: TOPE DINÁMICO SEGÚN CAPACIDAD INICIAL
        CAMBIO:
            - ANTES: Tope fijo de 100 unidades
            - AHORA: Se almacena la capacidad inicial de cada parche y se usa como tope
        MOTIVO: Si en el futuro la cantidad inicial de recursos renovables cambia,
                la regeneración debe respetar esa capacidad, no un valor fijo.

        🆕 MODIFICACIÓN 2026-02-17: CORRECCIÓN CONDICIÓN DE REGENERACIÓN — BUG 2
        CAMBIO:
            - ANTES: `if recurso > 0` como condición para regenerar
            - AHORA: `if capacidad_maxima > 0` (es parche renovable) como condición
        MOTIVO: Un parche que llega a exactamente 0.0 satisfacía `recurso > 0 == False`
                y quedaba permanentemente muerto: nunca volvía a regenerar. Dado que
                `capacidad_maxima_renovable` sólo contiene parches que fueron inicializados
                con recurso > 0, usarlo como condición identifica correctamente los parches
                renovables independientemente de su nivel actual.

        🐛 CORRECCIÓN DE BUG 2026-08-06: REPOSICIÓN FIJA (+1/tick), NO PROPORCIONAL AL DÉFICIT
        ANTES: `regeneracion = deficit * (1.0 - NeedsGrowthFactor)` — con NeedsGrowthFactor=0.0001
               eso repone el 99.99% del déficit en UN SOLO tick, sin importar qué tan grande sea
               (un parche vaciado por completo vuelve a estar prácticamente lleno al tick siguiente).
        AHORA: reposición fija de +1 unidad por tick por parche, sin exceder su capacidad.
        MOTIVO: esa tasa proporcional nunca fue un valor de diseño decidido — es un bug. El
                usuario diseñó originalmente "+1 unidad por tick"; la fórmula proporcional hacía
                que los renovables fueran, en la práctica, un recurso ilimitado para cualquier
                tamaño de población observado (confirmado: `Renovables_Restantes` se midió fijo
                en 1000 durante 159 años simulados bajo FIX-AE+FIX-AF, sin una sola excepción —
                ver changelog_maslow_v3.md, sección FIX-AF, corrida `semilla_20260730_fixaf`).
        """
        # ======================================================================
        # 🆕 INICIALIZAR DICCIONARIO DE CAPACIDADES MÁXIMAS SI NO EXISTE
        # ======================================================================
        if not hasattr(self, 'capacidad_maxima_renovable'):
            self.capacidad_maxima_renovable = {}
            # Almacenar la capacidad máxima de cada parche renovable
            for pos, recurso in self.recursos_renovables.items():
                if recurso > 0:  # Es un parche renovable
                    self.capacidad_maxima_renovable[pos] = recurso  # Capacidad inicial
        # ======================================================================

        # ----------------------------------------------------------------------
        # 🐛 CORRECCIÓN DE BUG 2026-08-06: reposición fija, no proporcional al
        # déficit — ver docstring arriba. `tasa_regeneracion`/NeedsGrowthFactor
        # ya NO se usan aquí (se conserva el parámetro por compatibilidad con
        # otras partes del modelo, pero esta función no lo consulta más).
        # ----------------------------------------------------------------------
        REGENERACION_FIJA_POR_TICK = 1.0
        # 20261007 (decidido con el usuario): capacidad y reposición escalan con la era k como 10^k
        # (ESCALA_RENOVABLES_POR_ERA); el costo de extraer renovables no cambia.
        _era_general = getattr(self, '_ultimo_piso_nivel_no_renovable', 0)
        _factor_era = 1.0 if self.reposicion_logistica else float(self.escala_renovables_por_era) ** _era_general

        for pos, recurso in self.recursos_renovables.items():
            # ======================================================================
            # 🆕 MODIFICACIÓN 2026-02-17: CONDICIÓN BASADA EN CAPACIDAD, NO EN RECURSO ACTUAL
            # Solo regenerar si es parche renovable (tiene capacidad_maxima > 0) y está bajo el tope
            # ======================================================================
            capacidad_maxima = self.capacidad_maxima_renovable.get(pos, 0.0) * _factor_era
            if capacidad_maxima > 0 and recurso < capacidad_maxima:
                if self.reposicion_logistica:
                    # 20261010 (decidido con el usuario): logística con r0 = 4·g/K (el mismo rendimiento
                    # máximo sostenible que la reposición lineal anterior: r0·K/4 = g)
                    _r0 = 4.0 * self.g_renovable / capacidad_maxima
                    nuevo_recurso = recurso + _r0 * recurso * (1.0 - recurso / capacidad_maxima)
                else:
                    nuevo_recurso = recurso + REGENERACION_FIJA_POR_TICK * _factor_era
                self.recursos_renovables[pos] = min(capacidad_maxima, nuevo_recurso)

    def registrar_datos_netlogo_identico(self, sim_id, variable_independiente_nombre=None,
                                         variable_independiente_valor=None):
        """Método de clase para el reporteo idéntico"""
        registrar_datos_netlogo_acumulativo(self, sim_id, variable_independiente_nombre, variable_independiente_valor)

        # ======================================================================
        # 🆕 MODIFICACIÓN: Asegurar cálculo de factores en orden correcto
        # ======================================================================


    def _calcular_Rm_Rr_todos(self):
        """
        OPT-1: Calcula Rm, Rr y probabilidades de muerte/reproduccion para TODOS los
        agentes en un solo pase O(N log N), eliminando el patron O(N^2) donde cada
        agente recalculaba las listas poblacionales completas.

        OPT-2: Usa bisect.bisect_left para normalizacion por percentiles O(log N)
        en lugar del loop lineal O(N) de _calcular_normalizacion_por_percentiles.

        OPT-6: Calcula densidades locales para todos los agentes en este mismo pase.

        OPT-8: Evalua formacion de amistades para todos los agentes en este pase.

        Asigna directamente en cada agente:
            a.Rm_calculado, a.Rr_calculado
            a.probabilidad_muerte_actual, a.probabilidad_reproduccion_actual
        """
        agentes = self.get_agentes_vivos()
        n = len(agentes)
        if n < 2:
            for a in agentes:
                a.Rm_calculado = 0.0
                a.Rr_calculado = 0.0
                a.probabilidad_muerte_actual = 0.5
                a.probabilidad_muerte = 0.5
                a.probabilidad_reproduccion_actual = 0.5
                a.probabilidad_reproduccion = 0.5
            return

        # ------------------------------------------------------------------
        # OPT-1: Construir arrays poblacionales UNA VEZ - O(N)
        # ------------------------------------------------------------------
        edades    = np.array([a.age for a in agentes], dtype=np.float64)
        recursos  = np.array([a.recursos for a in agentes], dtype=np.float64)
        segs      = np.array([a.satisfactores["Security"] for a in agentes], dtype=np.float64)
        socs      = np.array([a.satisfactores["Social"] for a in agentes], dtype=np.float64)
        ests      = np.array([a.satisfactores["Esteem"] for a in agentes], dtype=np.float64)
        amigos_n  = np.array([len(a.amigos) for a in agentes], dtype=np.float64)
        hijos_n   = np.array([len(a.children) for a in agentes], dtype=np.float64)

        # OPT-6: densidades locales (todas de una vez)
        densidades = np.array([getattr(a, 'densidad_local', 0.0) for a in agentes], dtype=np.float64)
        excesos    = np.maximum(0.0, densidades - self.density_threshold)

        # OPT-4: familiares usando _agentes_dict O(1)
        fam_n = np.zeros(n, dtype=np.float64)
        for i, a in enumerate(agentes):
            cnt = 0
            cnt += sum(1 for _p in a.padres if self._agentes_dict.get(_p.unique_id) and _p.is_alive)  # 20261128
            for hijo in a.children:
                if hijo.is_alive:
                    cnt += 1
            for hid in a.hermanos:
                h = self._agentes_dict.get(hid)
                if h and h.is_alive:
                    cnt += 1
            fam_n[i] = cnt

        # ------------------------------------------------------------------
        # OPT-2: Funcion de normalizacion vectorizada con bisect
        # ------------------------------------------------------------------
        tipo = self.normalizacion_tipo

        def norm_vec(arr):
            """
            Normaliza array segun tipo. Devuelve array normalizado [0,1].
            20260708 BUG-FIX: para percentiles se usa searchsorted (rango minimo
            para empates) en lugar de argsort (rango arbitrario).
            argsort asignaba rangos 0-79 a 80 agentes todos en edad 0, dando
            f_edad hasta 0.79 a agentes que deberian tener f_edad=0.0.
            searchsorted asigna rango 0 a TODOS los agentes en el mismo valor.
            """
            if tipo == "percentiles":
                # searchsorted devuelve el indice de la primera posicion donde
                # el valor podria insertarse -> mismo rango para valores iguales
                arr_sorted = np.sort(arr)
                ranks = np.searchsorted(arr_sorted, arr, side='left')
                return ranks.astype(np.float64) / n
            elif tipo == "maximos":
                mx = arr.max()
                return arr / mx if mx > 0 else np.zeros(n)
            else:  # promedios (default)
                mn = arr.mean()
                return arr / mn if mn > 0 else np.zeros(n)

        # ------------------------------------------------------------------
        # Factor edad: debe ser IDENTICO al calculo de _calcular_Rm_emergente
        # para garantizar que OPT-1 produzca los mismos valores que el codigo original.
        # IMPORTANTE: Para tipo="percentiles", _calcular_Rm_emergente usa
        # distancia_mediana / media_de_distancias (rama else, linea 1800), NO
        # searchsorted. Usar searchsorted aqui crea inconsistencia con el calculo
        # de quantiles posterior en _calcular_probabilidad_muerte_netlogo.
        # 20260708 BUG-FIX-C: Alinear f_edad de OPT-1 con formula original.
        # ------------------------------------------------------------------
        mediana   = np.median(edades)
        dist_edad = np.abs(edades - mediana)
        if tipo == "maximos":
            denom_e = dist_edad.max() if dist_edad.max() > 0 else 1.0
            f_edad = dist_edad / denom_e
        else:
            # promedios Y percentiles usan media de distancias (igual que _calcular_Rm_emergente)
            denom_e = dist_edad.mean() if dist_edad.mean() > 0 else 1.0
            f_edad = dist_edad / denom_e  # unbounded: replica comportamiento original

        # ------------------------------------------------------------------
        # Normalizar cada factor
        # ------------------------------------------------------------------
        n_recursos = norm_vec(recursos)
        n_segs     = norm_vec(segs)
        n_socs     = norm_vec(socs)
        n_ests     = norm_vec(ests)
        n_amigos   = norm_vec(amigos_n)
        n_hijos    = norm_vec(hijos_n)
        n_excesos  = norm_vec(excesos)
        n_fam      = norm_vec(fam_n)

        # ------------------------------------------------------------------
        # OPT-1: Rm y Rr para todos los agentes - O(N)
        # ------------------------------------------------------------------
        Rm = f_edad + n_hijos + n_excesos - n_recursos - n_segs - n_socs - n_ests - n_fam - n_amigos
        Rr = n_recursos + n_segs + n_socs + n_ests + n_fam + n_amigos - f_edad - n_hijos - n_excesos

        # ------------------------------------------------------------------
        # OPT-1+OPT-2: Mapeo por cuantiles en O(N log N)
        # Posicion relativa de cada Rm en la distribucion -> probabilidad
        # ------------------------------------------------------------------
        Rm_idx = np.argsort(Rm)
        p_muerte = np.empty(n, dtype=np.float64)
        p_muerte[Rm_idx] = np.arange(n, dtype=np.float64) / n

        Rr_idx = np.argsort(Rr)
        p_repro = np.empty(n, dtype=np.float64)
        p_repro[Rr_idx] = np.arange(n, dtype=np.float64) / n

        # ------------------------------------------------------------------
        # OPT-1: Asignar a cada agente - O(N)
        # ------------------------------------------------------------------
        for i, a in enumerate(agentes):
            a.Rm_calculado  = float(Rm[i])
            a.Rr_calculado  = float(Rr[i])
            # Mantener compatibilidad con nombres unicode usados en el modelo
            a.Rₘ_calculado  = float(Rm[i])
            a.Rᵣ_calculado  = float(Rr[i])
            a.factores_Rₘ = {
                'edad': float(f_edad[i]), 'crias': float(n_hijos[i]),
                'densidad': float(n_excesos[i]), 'energia': float(-n_recursos[i]),
                'seguridad': float(-n_segs[i]), 'social': float(-n_socs[i]),
                'estima': float(-n_ests[i]), 'familia': float(-n_fam[i]),
                'amistad': float(-n_amigos[i])
            }
            pm = float(p_muerte[i])
            pr = float(p_repro[i])
            a.probabilidad_muerte_actual = pm
            a.probabilidad_muerte = pm
            a.probabilidad_reproduccion_actual = pr
            a.probabilidad_reproduccion = pr

        # OPT-8 REVERTIDO 20260709: _formar_amistades_netlogo() vuelve al step()
        # del agente cada tick. La version cada 7 ticks (OPT-8) fue la causa de
        # que los agentes jovenes nunca formaran amistades antes de que sus padres
        # murieran, quedando desprotegidos y extintos antes del tick 3600.
        # La formacion de amistades CADA TICK garantiza que se procesen los
        # contactos acumulados durante el movimiento de ese mismo dia.
        for a in agentes:
            try:
                a._formar_amistades_netlogo()
            except Exception:
                pass

    def _calcular_densidades_todos(self):
        """
        OPT-6: Calcula la densidad local de todos los agentes en un solo pase del modelo.
        Se llama cada INTERVALO_RM_RR ticks junto con _calcular_Rm_Rr_todos.
        Elimina el calculo por agente dentro de step() cada tick.
        """
        agentes = self.get_agentes_vivos()
        for a in agentes:
            try:
                vecinos = self.grid.get_neighbors(
                    a.pos, moore=True, include_center=True,
                    radius=self.DENSITY_RADIUS
                )
                n_vecinos = len([v for v in vecinos if hasattr(v, 'is_alive') and v.is_alive])
                area = (2 * self.DENSITY_RADIUS + 1) ** 2
                a.densidad_local = n_vecinos / area if area > 0 else 0.0

                # Aplicar penalizaciones si supera umbral
                if a.densidad_local > self.density_threshold:
                    exceso = a.densidad_local - self.density_threshold
                    factor = min(1.0, exceso / self.density_threshold)
                    a.satisfactores["Security"] = max(0.0,
                        a.satisfactores["Security"] - self.DENSITY_PENALTY_SECURITY_MAX * factor)
                    a.satisfactores["Social"] = max(0.0,
                        a.satisfactores["Social"] - self.DENSITY_PENALTY_SOCIAL_MAX * factor)
                    a.factor_velocidad_densidad = max(
                        1.0 - self.DENSITY_SPEED_REDUCTION_MAX,
                        1.0 - self.DENSITY_SPEED_REDUCTION_MAX * factor)
                else:
                    a.factor_velocidad_densidad = 1.0
            except Exception:
                pass

    def _en_periodo_gracia(self):
        """
        20260717 FIX-R4: True si la simulación aún está en el periodo de gracia
        inicial = max(AMISTAD_GRACIA_TICKS, AMISTAD_GRACIA_FRAC * MAX_TICKS).

        Durante la gracia las amistades se forman sin tope (para que el cupo se
        derive de conducta real, no de una fase vacía) y las amistades iniciales
        del tick 0 no caducan por olvido.
        """
        max_ticks = getattr(self, '_max_steps_configurado', 0) or 0
        frac = getattr(self, 'amistad_gracia_frac', 0.0)
        piso = getattr(self, 'amistad_gracia_ticks', 365)
        gracia = max(piso, int(frac * max_ticks))
        return self.schedule.steps < gracia

    def _actualizar_cupos_amistad(self):
        """
        20260717 FIX-R4: recalcula el cupo de amigos por decil de contactos.

        CÓMO: se parte la población viva en CUPO_AMISTAD_DECILES tramos según su
            número de contactos (10 = deciles). Para cada tramo se promedia el
            número de SOCIOS ÚNICOS de sus integrantes (ver FIX-R14); ese
            promedio es el cupo de todo agente que caiga en ese tramo. El cupo
            emerge de la relación contactos↔socios observada, no de una
            constante, y sirve de techo para los amigos.

        CADENCIA: cada 7 ticks (junto con umbrales y mantenimiento). No se aplica
            durante el periodo de gracia (ver _en_periodo_gracia): el cupo se
            empieza a derivar sólo cuando hay conducta estabilizada.

        DESACTIVACIÓN: CUPO_AMISTAD_ACTIVO = False deja el mecanismo inerte.
        """
        if not getattr(self, 'cupo_amistad_activo', True):
            return
        if self.schedule.steps % 7 != 0:
            return
        if self._en_periodo_gracia():
            return

        vivos = [a for a in self.schedule.agents if getattr(a, 'is_alive', False)]
        if not vivos:
            return

        n_deciles = max(1, int(getattr(self, 'cupo_amistad_deciles', 10)))
        _tam = {a.unique_id: self._tamano_social(a) for a in vivos}  # 20261128: valor o contactos
        contactos_arr = np.array([_tam[a.unique_id][0] for a in vivos], dtype=float)

        # Cortes que delimitan los deciles por número de contactos.
        cortes = [float(np.percentile(contactos_arr, 100.0 * k / n_deciles))
                  for k in range(1, n_deciles)]
        self._cortes_deciles_contactos = cortes

        # Asignar cada agente a su decil y acumular sus SOCIOS ÚNICOS.
        # ==================================================================
        # 20260717 FIX-R14: el cupo se deriva de SOCIOS ÚNICOS, no de amigos ya
        # formados.
        # ------------------------------------------------------------------
        # MOTIVO: derivar el cupo del promedio de AMIGOS del decil creaba un
        #   círculo vicioso: cupo bajo -> pocos amigos -> promedio de amigos
        #   bajo -> cupo bajo. Verificado en prueba: el cupo colapsaba a 1 en
        #   todos los deciles y la red quedaba en ~0.2 amigos/agente, con miles
        #   de disoluciones por cupo (expulsión en cadena).
        # CAMBIO: el cupo se calcula sobre el promedio de SOCIOS ÚNICOS del
        #   decil (personas distintas en el buffer de contactos). Los socios NO
        #   dependen del cupo, así que la retroalimentación desaparece. El cupo
        #   pasa a significar "cuántas relaciones distintas maneja la gente con
        #   tu nivel de contactos" y sirve de techo para los amigos, que siguen
        #   siendo el subconjunto que supera el umbral de formación.
        # RESULTADO (prueba 1000 ticks, edad=25): cupo_por_decil de 1 a 28,
        #   amigos/agente media 2.5 (mediana 1, máx 12), perdidas_cupo = 0.
        #   Distribución tipo Dunbar emergente, sin constante impuesta.
        # ==================================================================
        suma = [0] * n_deciles
        cuenta = [0] * n_deciles
        for a in vivos:
            d = self._decil_de_contactos(_tam[a.unique_id][0])
            suma[d] += _tam[a.unique_id][1]
            cuenta[d] += 1

        # Cupo = promedio de socios únicos del decil (redondeado). Mínimo 1 para
        # no anular la sociabilidad de un decil que aún no acumula contactos.
        self.cupo_por_decil = {}
        for d in range(n_deciles):
            if cuenta[d] > 0:
                self.cupo_por_decil[d] = max(1, int(round(suma[d] / cuenta[d])))
            else:
                self.cupo_por_decil[d] = 1

    def _decil_de_contactos(self, n_contactos):
        """
        20260717 FIX-R4: devuelve el índice de decil (0..deciles-1) que
        corresponde a un número de contactos, según los cortes vigentes.
        """
        cortes = getattr(self, '_cortes_deciles_contactos', [])
        d = 0
        for corte in cortes:
            if n_contactos > corte:
                d += 1
            else:
                break
        return min(d, max(0, len(cortes)))

    def _cupo_de_agente(self, agente):
        """
        20260717 FIX-R4: cupo de amigos vigente para un agente, según el decil
        en que cae su número de contactos. Sin cupo definido aún -> None (sin tope).
        """
        if not getattr(self, 'cupo_amistad_activo', True):
            return None
        if not self.cupo_por_decil:
            return None
        d = self._decil_de_contactos(self._tamano_social(agente)[0])  # 20261128: valor o contactos
        return self.cupo_por_decil.get(d)

    def _depurar_amistades_inactivas(self):
        """
        20260717 FIX-P9: disuelve las amistades que llevan demasiado tiempo sin
        reencuentro.

        REGLA: si dos amigos no vuelven a encontrarse (contacto por episodio,
            ver FIX-L3) en amistad_olvido_ticks, el vínculo se pierde. No hay
            ruptura ni conflicto: la amistad se enfría por falta de trato.

        POR QUÉ: hasta el 20260717 las amistades sólo entraban y nunca salían.
            El umbral por percentil (FIX-M) regula el ritmo de formación pero no
            impone techo, de modo que los amigos por agente crecían sin límite
            (P=90: mediana 11, máx 28 en sólo 3000 ticks; P=97: mediana 7, máx
            14, con ritmo plano hasta el final). Con entrada y salida, el número
            de amigos se estabiliza SOLO, en el punto donde las amistades que
            nacen igualan a las que se pierden: un equilibrio emergente, no una
            constante impuesta.

        SIMETRÍA: la amistad es recíproca, así que se elimina de ambas listas a
            la vez. Un vínculo no puede existir sólo de un lado.

        REGISTRO: cada disolución se escribe en relaciones_* con tipo
            'examigo'. Se usa un tipo distinto de 'amigo' a propósito: el
            analytics filtra por tipo == 'amigo' (P8), de modo que estas filas
            no contaminan los conteos existentes y quedan disponibles para
            analizar la dinámica de formación y pérdida.

        CADENCIA: cada 7 ticks, la misma de Rm/Rr y del umbral de amistad. Una
            amistad puede sobrevivir hasta 6 ticks de más; es irrelevante frente
            a una ventana de olvido de cientos de ticks.

        DESACTIVACIÓN: amistad_olvido_ticks = 0 conserva el comportamiento
            previo al 20260717 (amistades permanentes).
        """
        tipo = getattr(self, 'amistad_olvido_tipo', 'percentil')
        cupo_on = getattr(self, 'cupo_amistad_activo', True)
        # Si ambos mecanismos están inertes, no hay nada que depurar.
        if tipo == 'ninguno' and not cupo_on and not getattr(self, 'amistad_sale_valor_negativo', False):
            return
        if self.schedule.steps % 7 != 0:
            return

        tick_actual = self.schedule.steps
        _diag = getattr(self, 'diag_amistad', None)
        umbral_olvido = getattr(self, 'umbral_olvido_actual', 0.0)
        en_gracia = self._en_periodo_gracia()

        for ag in self.schedule.agents:
            if not getattr(ag, 'is_alive', False):
                continue
            if not getattr(ag, 'amigos', None):
                continue
            if not hasattr(ag, 'amigos_ultimo_encuentro'):
                ag.amigos_ultimo_encuentro = {}

            frecuencias = self._medida_amistad(ag)  # 20261128: valor neto o frecuencia, según AMISTAD_MEDIDA

            # ==================================================================
            # 20260717 FIX-Q4 + FIX-R5: mantenimiento en dos etapas.
            #   ETAPA 1 — OLVIDO: disuelve los vínculos fríos (por debajo del
            #     umbral emergente, o vencidos en modo "fijo"). No corre durante
            #     la gracia para las amistades iniciales (tick 0).
            #   ETAPA 2 — CUPO: si tras el olvido el agente aún supera su cupo
            #     Dunbar, recorta el MÁS FRÍO, de a uno por ciclo (recorte
            #     gradual, FIX-R). No corre durante la gracia.
            # El olvido va primero: puede que baste para dejar al agente dentro
            # del cupo y evite un recorte forzado.
            # ==================================================================

            # ---------- ETAPA 0 (20261214, punto 7): valor neto negativo ----------
            # Regla aparte del corte del 10 %: si muchos valores son negativos el corte cae abajo de 0 y un amigo
            # con valor negativo podría quedar arriba. Misma protección de gracia que la etapa 1 (amistades
            # iniciales del día 0 durante el primer año). Va antes para que la causa quede como "valor negativo".
            if getattr(self, 'amistad_sale_valor_negativo', False):
                a_salir = []
                for amigo in ag.amigos:
                    aid = getattr(amigo, 'unique_id', None)
                    if aid is None:
                        continue
                    if en_gracia and ag.amigos_ultimo_encuentro.get(aid) == 0:
                        continue
                    if frecuencias.get(aid, 0.0) < 0.0:
                        a_salir.append(amigo)
                for amigo in a_salir:
                    self._disolver_amistad(ag, amigo, "examigo_valor_negativo")
                    if _diag is not None:
                        _diag['perdidas'] += 1
                if a_salir:
                    frecuencias = self._medida_amistad(ag)

            # ---------- ETAPA 1: olvido ----------
            if tipo != 'ninguno':
                a_olvidar = []
                for amigo in ag.amigos:
                    aid = getattr(amigo, 'unique_id', None)
                    if aid is None:
                        continue
                    # Amistades iniciales (selladas en tick 0) protegidas por gracia.
                    if en_gracia and ag.amigos_ultimo_encuentro.get(aid) == 0:
                        continue
                    if tipo == 'fijo':
                        ventana = getattr(self, 'amistad_olvido_ticks', 365)
                        if not ventana or ventana <= 0:
                            continue
                        ultimo = ag.amigos_ultimo_encuentro.get(aid)
                        if ultimo is None:
                            ag.amigos_ultimo_encuentro[aid] = tick_actual
                            continue
                        if (tick_actual - ultimo) > ventana:
                            a_olvidar.append(amigo)
                    else:
                        if frecuencias.get(aid, 0) < umbral_olvido:
                            a_olvidar.append(amigo)

                for amigo in a_olvidar:
                    self._disolver_amistad(ag, amigo, "examigo_olvido")
                    if _diag is not None:
                        _diag['perdidas'] += 1
                        _diag['perdidas_olvido'] += 1

            # ---------- ETAPA 2: cupo (recorte gradual) ----------
            if cupo_on and not en_gracia:
                cupo = self._cupo_de_agente(ag)
                recorte = getattr(self, 'cupo_recorte_por_ciclo', 1)
                n_sobra = len(ag.amigos) - cupo if cupo is not None else 0
                if cupo is not None and n_sobra > 0:
                    # Recortar como máximo 'recorte' amigos por ciclo, empezando
                    # por el más frío (menor frecuencia de reencuentro; a igualdad,
                    # el visto menos recientemente).
                    ordenados = sorted(
                        ag.amigos,
                        key=lambda am: (frecuencias.get(getattr(am, 'unique_id', -1), 0),
                                        ag.amigos_ultimo_encuentro.get(getattr(am, 'unique_id', -1), 0)))
                    for amigo in ordenados[:min(recorte, n_sobra)]:
                        self._disolver_amistad(ag, amigo, "examigo_cupo")
                        if _diag is not None:
                            _diag['perdidas'] += 1
                            _diag['perdidas_cupo'] += 1

    def _registrar_cupo_semanal(self):
        """20261214 (usuario, punto 8): ¿se afloja el cupo con el tiempo? Una fila por semana: cupo de cada decil,
        promedio de amigos vivos por persona, cuántas personas llegaron a su cupo (amigos >= cupo), amistades perdidas
        por cupo en la semana (al formar y en la revisión) y el promedio de personas con valor positivo en la memoria,
        que es de donde sale el cupo."""
        vivos = [a for a in self.schedule.agents if getattr(a, 'is_alive', False)]
        n = len(vivos)
        n_dec = max(1, int(getattr(self, 'cupo_amistad_deciles', 10)))
        cupos = [self.cupo_por_decil.get(d, '') for d in range(n_dec)] if self.cupo_por_decil else [''] * n_dec
        amigos_v = [sum(1 for x in getattr(a, 'amigos', []) if getattr(x, 'is_alive', False)) for a in vivos]
        llenos = 0
        socios = 0
        for a, na in zip(vivos, amigos_v):
            c = self._cupo_de_agente(a)
            if c is not None and na >= c:
                llenos += 1
            socios += self._tamano_social(a)[1]
        en_gracia = int(self._en_periodo_gracia())
        enc = ("Simulacion_ID,Inicio,tick,en_gracia,vivos,amigos_promedio,llegaron_a_cupo,perdidas_cupo_semana,"
               "socios_valor_positivo_promedio," + ",".join(f"cupo_decil_{d + 1}" for d in range(n_dec)))
        fila = (f"{self.sim_id_actual},{self.sim_start_time},{self.schedule.steps},{en_gracia},{n},"
                f"{(sum(amigos_v) / n) if n else 0:.4f},{llenos},{self._cupo_perdidas_semana},"
                f"{(socios / n) if n else 0:.4f}," + ",".join(str(c) for c in cupos))
        _buf_fila(self, f"cupo_semanal_S{self.sim_id_actual:04d}_{self.sim_start_time}.csv", enc, fila)
        self._cupo_perdidas_semana = 0

    def _disolver_amistad(self, ag, amigo, tipo_registro):
        """
        20260717 FIX-R5: disuelve una amistad de forma simétrica y la registra.

        tipo_registro distingue la causa en relaciones_*:
          'examigo_olvido' -> el vínculo se enfrió (bajó del umbral).
          'examigo_cupo'   -> se recortó por exceder la capacidad social (Dunbar).
        El analytics filtra por tipo == 'amigo', así que estos tipos no
        contaminan los conteos existentes y permiten analizar la dinámica de red
        por causa de disolución.
        """
        aid = getattr(amigo, 'unique_id', None)
        if aid is None:
            return
        ag.amigos = [x for x in ag.amigos if getattr(x, 'unique_id', None) != aid]
        if hasattr(ag, 'amigos_ultimo_encuentro'):
            ag.amigos_ultimo_encuentro.pop(aid, None)
        if hasattr(amigo, 'amigos'):
            amigo.amigos = [x for x in amigo.amigos
                            if getattr(x, 'unique_id', None) != ag.unique_id]
        if hasattr(amigo, 'amigos_ultimo_encuentro'):
            amigo.amigos_ultimo_encuentro.pop(ag.unique_id, None)
        registrar_relacion_acumulativo(self, ag.unique_id, aid,
                                       tipo_registro, self.sim_id_actual)
        if tipo_registro == "examigo_cupo":  # 20261214 (punto 8): pérdidas por cupo de la semana
            self._cupo_perdidas_semana = getattr(self, '_cupo_perdidas_semana', 0) + 1

    def _medida_amistad(self, ag):
        """20261128: {id: medida} con que se forma, olvida y recorta la amistad de `ag`: valor neto de Social + Estima
        recibido (AMISTAD_MEDIDA = "valor") o frecuencia en la ventana de contactos ("contactos")."""
        if getattr(self, 'amistad_medida', 'contactos') == "valor":
            return ag._valores_amistad()
        return Counter(getattr(ag, 'contactos', []))

    def _tamano_social(self, ag):
        """20261128: (tamaño de la red, socios distintos) para el cupo de amigos. Con la medida por valor: valor positivo
        total recibido y número de personas que le han dado valor positivo; con contactos: largo de la ventana y socios."""
        if getattr(self, 'amistad_medida', 'contactos') == "valor":
            v = [x for x in ag._valores_amistad().values() if x > 0]
            return float(sum(v)), len(v)
        c = getattr(ag, 'contactos', [])
        return float(len(c)), len(set(c))

    def _actualizar_umbral_amistad(self):
        """
        20260716 FIX-M3: recalcula el umbral de amistad como percentil de la
        distribución poblacional de frecuencias de contacto.

        CÓMO: se reúnen en una sola muestra las frecuencias de contacto de todos
            los agentes vivos. Si el agente A registró a B tres veces y a C siete
            veces, la muestra recibe 3 y 7. Sobre esa muestra se toma el percentil
            P (umbral_amistad_percentil). El resultado es el umbral vigente para
            toda la población: un par se hace amigo si su frecuencia lo supera.

        CADENCIA: cada 7 ticks, la misma del cálculo per-agente de Rm/Rr. Entre
            recálculos se usa el último valor. Recalcularlo cada tick costaría
            O(N x MAX_CONTACTOS) por tick sin cambiar el resultado de forma
            apreciable: la distribución no se mueve en un tick.

        PISO: umbral_amistad_minimo (2 por defecto). En una población colapsada
            casi todas las frecuencias son 1 y el percentil caería a 1, con lo
            que un único encuentro bastaría para una amistad. El piso mantiene
            la regla mínima "haberse reencontrado al menos una vez".

        MODO FIJO: si umbral_amistad_tipo != "percentil", se usa
            umbral_interacciones sin recalcular. Sirve como brazo de contraste
            (fijo vs. emergente) para el diseño OFAT.
        """
        if self.umbral_amistad_tipo != "percentil":
            if getattr(self, 'amistad_medida', 'contactos') == "valor":
                # 20261128: con la amistad por valor, el umbral fijo (E23) se traduce a las mismas unidades: el valor de
                # UMBRAL_INTERACCIONES encuentros sociales buenos con un desconocido (factor 0.1): N × 0.06·κ × 0.1 × energiaminima.
                self.umbral_amistad_actual = (self.umbral_interacciones * 0.06 * self.escala_consumo_piramide
                                              * 0.1 * self.energiaminima)
            else:
                self.umbral_amistad_actual = self.umbral_interacciones
            return

        if self.schedule.steps % 7 != 0:
            return  # se conserva el último valor calculado

        muestra = []
        for ag in self.schedule.agents:
            if not getattr(ag, 'is_alive', False):
                continue
            muestra.extend(self._medida_amistad(ag).values())  # 20261128: valor neto o frecuencia

        _por_valor = getattr(self, 'amistad_medida', 'contactos') == "valor"
        if not muestra:
            self.umbral_amistad_actual = 1e-9 if _por_valor else self.umbral_amistad_minimo
            return

        arr = np.array(muestra, dtype=float)
        valor = float(np.percentile(arr, self.umbral_amistad_percentil))
        if _por_valor:
            # 20261128: piso = haber recibido más bien que mal (valor > 0); sin redondear (cantidades continuas).
            self.umbral_amistad_actual = max(1e-9, valor)
        else:
            # ceil: exigir superar el percentil, no empatarlo.
            self.umbral_amistad_actual = max(self.umbral_amistad_minimo,
                                             int(ceil(valor)))

        # ==================================================================
        # 20260717 FIX-Q3: umbral de OLVIDO sobre la misma distribución.
        # Se calcula aquí para no recorrer dos veces los buffers de contactos
        # de toda la población. "percentil" toma el extremo bajo; "promedio"
        # toma la media. En modo "fijo" o "ninguno" no se usa.
        # ==================================================================
        if self.amistad_olvido_tipo == "percentil":
            self.umbral_olvido_actual = float(
                np.percentile(arr, self.amistad_olvido_percentil))
        elif self.amistad_olvido_tipo == "promedio":
            self.umbral_olvido_actual = float(arr.mean())
        else:
            self.umbral_olvido_actual = 0.0

    def _registrar_contactos_actividad(self):
        """
        20260716 FIX-L3: registra UN contacto por EPISODIO de encuentro.

        DEFINICIÓN DE CONTACTO (vigente desde 20260716):
            Un contacto ocurre cuando dos agentes que NO estaban juntos pasan a
            estar juntos (distancia <= 1.5) y ambos están HACIENDO algo:
            extrayendo recursos del parche o intercambiando recursos. La
            necesidad que motive a cada uno es irrelevante. El mero estar
            presente no cuenta, y permanecer juntos tampoco suma contactos
            nuevos: hay que separarse y reencontrarse.

        POR QUÉ POR EPISODIO Y NO POR TICK:
            Contando por tick, la variable medía cuánto tiempo dos agentes
            estuvieron pegados, no cuántas veces se encontraron. Un vecino de
            parche monopolizaba el buffer (mediana de 3 socios únicos, con
            Frec_max mediana de 55 sobre 100 espacios) y ningún umbral —fijo o
            por percentil— podía producir amistades: no había candidatos entre
            quienes elegir. Por episodio, los 100 espacios guardan encuentros
            distintos y la distribución de frecuencias vuelve a ser informativa.

        POR QUÉ A NIVEL DE MODELO: dentro del step() de cada agente el orden de
            ejecución importa. Si A actúa antes que B en el mismo tick, al
            evaluar A la bandera de B todavía es False y el encuentro se
            perdería. Aquí todos los agentes ya ejecutaron su step.

        RADIO 1.5: consistente con el resto del motor de búsqueda (celda propia
            y las 8 vecinas).

        COSTE: O(N^2) por tick sobre agentes vivos. Con N ~ 100 es despreciable
            frente a Rm/Rr, que ya es O(N^2) por ciclo semanal.
        """
        vivos = [a for a in self.schedule.agents
                 if getattr(a, 'is_alive', False) and a.pos is not None]

        # 1. Co-localización actual (independiente de la actividad): define si
        #    un episodio sigue abierto o ya se cerró.
        colocalizados = {a.unique_id: set() for a in vivos}
        _vec_juntos = getattr(self, "vecindad_intercambio", "moore")  # 20261128: misma vecindad que el intercambio
        for i in range(len(vivos)):
            for j in range(i + 1, len(vivos)):
                a1, a2 = vivos[i], vivos[j]
                try:
                    # 20261128: juntos = en la vecindad de intercambio; el contacto exige además un encuentro social hoy
                    if _en_vecindad(a1.pos, a2.pos, _vec_juntos):
                        colocalizados[a1.unique_id].add(a2.unique_id)
                        colocalizados[a2.unique_id].add(a1.unique_id)
                except Exception:
                    continue

        # 2. Abrir episodios nuevos: juntos ahora, no antes, y ambos actuando.
        for i in range(len(vivos)):
            for j in range(i + 1, len(vivos)):
                a1, a2 = vivos[i], vivos[j]
                if a2.unique_id not in colocalizados[a1.unique_id]:
                    continue
                if not hasattr(a1, 'episodio_activo'):
                    a1.episodio_activo = set()
                if not hasattr(a2, 'episodio_activo'):
                    a2.episodio_activo = set()
                if a2.unique_id in a1.episodio_activo:
                    continue  # episodio en curso: ya se contó al iniciarse
                if not (getattr(a1, 'actuo_este_tick', False) and
                        getattr(a2, 'actuo_este_tick', False)):
                    continue  # juntos, pero alguno no está haciendo nada
                # 20261128 (decisión del usuario: para la amistad "solo cuentan los encuentros buenos"): el episodio
                # se abre si hoy tuvieron un encuentro social, y cada quien anota el contacto solo si lo que recibió
                # del otro fue bueno.
                _b1 = a1._enc_tick.get(a2.unique_id)
                _b2 = a2._enc_tick.get(a1.unique_id)
                if _b1 is None and _b2 is None:
                    continue
                if _b1:
                    a1._add_contacto(a2.unique_id)
                if _b2:
                    a2._add_contacto(a1.unique_id)
                a1.episodio_activo.add(a2.unique_id)
                a2.episodio_activo.add(a1.unique_id)
                a1._formar_amistades_netlogo()
                a2._formar_amistades_netlogo()

        # 3. Cerrar episodios de los pares que se separaron (o murieron).
        for a in vivos:
            if hasattr(a, 'episodio_activo'):
                a.episodio_activo &= colocalizados[a.unique_id]

        # 4. Apagar banderas de actividad para el siguiente tick.
        for a in self.schedule.agents:
            if hasattr(a, 'actuo_este_tick'):
                a.actuo_este_tick = False
            if getattr(a, '_enc_tick', None):
                a._enc_tick = {}  # 20261128

    def _registrar_diagnostico_contactos(self):
        """
        20260716 INSTRUMENTO: vuelca la distribución de contactos por agente.

        OBJETIVO: reunir la evidencia que hoy falta para responder dos
        preguntas de diseño que no pueden decidirse a ojo:

          1. ¿Es 100 el valor correcto de MAX_CONTACTOS? Requiere la
             distribución de len(contactos) y, sobre todo, la VENTANA TEMPORAL
             que abarca el buffer cuando satura (columna ventana_ticks): al
             llegar al tope, el buffer se vuelve una ventana móvil cuya
             duración depende de la sociabilidad del agente.
          2. ¿Qué percentil P usar en umbral_amistad = percentil(P, frecs)?
             Requiere la distribución completa de frecuencias de contacto, no
             sólo la moda. Se registran mediana, P75, P90, P95 y máximo.

        Una fila por agente vivo cada diag_contactos_interval ticks.
        Coste: se desactiva con DIAG_CONTACTOS_INTERVAL = 0 (default).
        """
        intervalo = getattr(self, 'diag_contactos_interval', 0)
        if not intervalo or intervalo <= 0:
            return
        tick = self.schedule.steps
        if tick % intervalo != 0:
            return

        archivo = f"diagnostico_contactos_S{self.sim_id_actual:04d}_{self.sim_start_time}.csv"
        encabezado = ("Simulacion_ID,Tick,Agente_ID,Edad_anios,Necesidad_activa,"
                      "Poblacion_viva,N_contactos,N_socios_unicos,Buffer_saturado,"
                      "Ventana_ticks,Frec_mediana,Frec_promedio,Frec_p75,Frec_p90,"
                      "Frec_p95,Frec_max,N_amigos,Episodios_abiertos,Umbral_amistad")  # 20260716 FIX-M8

        vivos = [a for a in self.schedule.agents if getattr(a, 'is_alive', False)]
        pob_viva = len(vivos)
        max_c = getattr(self, 'max_contactos', 100)

        for ag in vivos:
            contactos = getattr(ag, 'contactos', [])
            n_cont = len(contactos)

            if n_cont > 0:
                frec = np.array(list(Counter(contactos).values()), dtype=float)
                f_med = float(np.median(frec))
                f_prom = float(frec.mean())
                f_p75 = float(np.percentile(frec, 75))
                f_p90 = float(np.percentile(frec, 90))
                f_p95 = float(np.percentile(frec, 95))
                f_max = float(frec.max())
                n_unicos = int(len(frec))
            else:
                f_med = f_prom = f_p75 = f_p90 = f_p95 = f_max = 0.0
                n_unicos = 0

            # Ventana temporal cubierta por el buffer
            ticks_buf = getattr(ag, 'contactos_ticks', [])
            ventana = (tick - ticks_buf[0]) if ticks_buf else 0
            saturado = 1 if n_cont >= max_c else 0

            try:
                necesidad = ag._identificar_necesidad_activa(contar=False)
            except Exception:
                necesidad = "NA"

            fila = (f"{self.sim_id_actual},{tick},{ag.unique_id},"
                    f"{ag.age / 365.0:.2f},{necesidad},{pob_viva},"
                    f"{n_cont},{n_unicos},{saturado},{ventana},"
                    f"{f_med:.3f},{f_prom:.3f},{f_p75:.3f},{f_p90:.3f},"
                    f"{f_p95:.3f},{f_max:.0f},{len(getattr(ag, 'amigos', []))},"
                    f"{len(getattr(ag, 'episodio_activo', []))},"
                    # 20260716 FIX-M8: umbral vigente al momento del volcado
                    f"{getattr(self, 'umbral_amistad_actual', 0)}")
            _buf_fila(self, archivo, encabezado, fila)

    def step(self):
        """
        Paso del modelo - se ejecuta en cada tick

        🆕 MODIFICACIÓN 2026-02-13: ELIMINADA LLAMADA A registrar_probabilidades_detalladas_acumulativo()
        MOTIVO: Eliminar reportes detallados según requerimiento
        """
        # Marcar cache como dirty antes de cada step
        self.marcar_cache_como_dirty()

        # 20260730: contadores de diagnóstico demográfico DEL TICK (distintos de
        # muertes_este_tick/nacimientos_este_tick, que en realidad se resetean
        # cada DATA_COLLECTION_INTERVAL ticks, no cada tick — ver
        # registrar_diagnostico_demografico_acumulativo). Se reinician aquí,
        # ANTES de correr los agentes, y se leen después de schedule.step().
        self._diag_muertes_causa_tick = {}
        self._diag_nacimientos_tick = 0
        self._diag_elegibles_repro_tick = 0
        # 20260801 FIX-AC (embudo de reproducción, petición del usuario): ver
        # registrar_embudo_reproduccion_acumulativo.
        self._diag_gano_sorteo_repro_tick = 0
        self._diag_edades_ganadores_sorteo_repro = []
        self._diag_nacimiento_efectivo_repro_tick = 0
        self._diag_fallo_repro_causa_tick = {}
        # 20260803 FIX-AE: ver _morir() y registrar_diagnostico_demografico_acumulativo.
        self._diag_muertes_satisfactor_cero_tick = {}

        # 20260709: OPT-1/OPT-6 revertidos. Rₘ/Rᵣ y densidad se calculan
        # dentro del step() de cada agente con las frecuencias originales:
        # densidad: cada tick; Rₘ/Rᵣ: cada 7 ticks; amistades: cada tick.

        # ======================================================================
        # 20260814 (petición del usuario — referencia dual/coetaneidad):
        # medianas de la población VIVA actual, mismas 7 cantidades que ya
        # congela `semilla_satisfactores` (Energy/Security/Social/Esteem/
        # familiares/amigos/hijos), pero recalculadas cada tick en vez de
        # congeladas en el tick 0. Se computan UNA vez por tick aquí (no
        # dentro del step() de cada agente, que sería O(N²)) y se guardan
        # en `self.medianas_poblacion_actual` para que
        # _calcular_probabilidad_muerte_logistica_semilla/_reproduccion...
        # las lean como snapshot estable durante todo el tick.
        # ======================================================================
        self._actualizar_medianas_poblacion_actual()

        # 20261203 PESO_FUNDADORES="memoria_viva": fracción de fundadores (generación 0) entre los vivos de hoy.
        if self.peso_fundadores_modo == 'memoria_viva':
            _vivos = self.get_agentes_vivos()
            self.peso_vara_fundadores = (sum(1 for a in _vivos if getattr(a, 'generacion', 0) == 0) / len(_vivos)) if _vivos else 0.0

        # 20260816 (petición del usuario — "cohorte anterior" = generación
        # de los padres, definición demográfica genealógica). Mismo patrón
        # que arriba, pero UNA mediana POR NÚMERO DE GENERACIÓN, no una
        # sola para toda la población — ver `_actualizar_medianas_por_generacion`.
        self._actualizar_medianas_por_generacion()

        # 20260817: las medianas por banda de edad (generación × franja, y
        # actual × franja) solo se calculan cuando COETANEIDAD_MODO las va
        # a usar -- cruzar por franja es más trabajo y no vale la pena en
        # corridas que se quedan en "comoda"/"producto_plano".
        if _COETANEIDAD_MODOS.get(self.coetaneidad_modo, ('comoda', None))[1] in ('dura', 'suave', 'vecina'):
            self._actualizar_medianas_por_generacion_y_franja()
            self._actualizar_medianas_actual_por_franja()

        # 20261008: agente-días del día por grupo (insumo del bono de estima por cruce de umbral)
        self._estima_contar_agente_dias()

        # 20261015 (2/2): umbral de hacinamiento relativo del día (antes de que los agentes midan su densidad)
        self._actualizar_umbral_densidad()

        # 1. Ejecutar step() de todos los agentes
        self.schedule.step()
        self._registrar_umbral_densidad()
        self._liquidar_extraccion_cooperativa()  # 20261008: trabajo en equipo en los parches
        self._actualizar_factor_tecnologico()  # 20261010: factor F, contadores y registros periódicos

        # ======================================================================
        # 20260811 (petición del usuario): registrar la probabilidad REAL de
        # muerte/reproducción (`probabilidad_muerte_actual`/`probabilidad_
        # reproduccion_actual` — la salida acotada [0,1] de la fórmula activa,
        # NO el acumulador `riesgo_acumulado_muerte`). Necesario aparte porque
        # bajo el modo "directa" (nuevo default, sin acumular) el acumulador
        # ya no se resetea nunca para quien sigue vivo y crece sin límite —
        # la columna vieja "Hazard_Muerte_Promedio" (ver DataCollector) deja
        # de representar una probabilidad real bajo este modo. Canal aparte,
        # no toca esa columna ni nada de la tubería de reporte existente.
        # ======================================================================
        _vivos_ahora_prob = self.get_agentes_vivos()
        if _vivos_ahora_prob:
            _p_muerte_prom = calcular_media([getattr(a, 'probabilidad_muerte_actual', 0.0) for a in _vivos_ahora_prob])
            _p_repro_prom = calcular_media([getattr(a, 'probabilidad_reproduccion_actual', 0.0) for a in _vivos_ahora_prob])
            _n_prom = len(_vivos_ahora_prob)
            _energy_prom = calcular_media([a.recursos for a in _vivos_ahora_prob])
            _security_prom = calcular_media([a.satisfactores["Security"] for a in _vivos_ahora_prob])
            _social_prom = calcular_media([a.satisfactores["Social"] for a in _vivos_ahora_prob])
            _esteem_prom = calcular_media([a.satisfactores["Esteem"] for a in _vivos_ahora_prob])
            # 20260811 (petición del usuario): el mismo promedio de P(reproducción)
            # pero SOLO entre agentes en edad fértil (12-55 años) — para comparar
            # peras con peras contra P(muerte), que no tiene candado de edad.
            # Fuera de este subgrupo, probabilidad_reproduccion_actual siempre es
            # 0.0 por el candado (ver _calcular_probabilidad_reproduccion_
            # logistica_semilla) — no tiene caso promediarlos aquí, se excluyen
            # del promedio en vez de contar como cero.
            _en_edad_fertil = [a for a in _vivos_ahora_prob if (12 * 365) <= a.age <= (55 * 365)]
            _n_fertil = len(_en_edad_fertil)
            _p_repro_fertil_prom = calcular_media([a.probabilidad_reproduccion_actual for a in _en_edad_fertil]) if _en_edad_fertil else 0.0
            # 20260811 (petición del usuario — comparación "peras con peras"
            # de verdad): P(muerte), con SU PROPIA fórmula, pero restringida al
            # MISMO subgrupo de edad fértil — antes se comparaba contra el
            # promedio de muerte de TODOS los agentes, que no es el mismo
            # conjunto. Si la simetría algebraica (D_repro = −D_muerte) es
            # exacta, estas dos deberían coincidir prácticamente sin diferencia,
            # a diferencia de la comparación anterior (0.266 vs 0.311).
            _p_muerte_fertil_prom = calcular_media([a.probabilidad_muerte_actual for a in _en_edad_fertil]) if _en_edad_fertil else 0.0
        else:
            _p_muerte_prom = _p_repro_prom = _energy_prom = _security_prom = _social_prom = _esteem_prom = 0.0
            _p_repro_fertil_prom = _p_muerte_fertil_prom = 0.0
            _n_prom = _n_fertil = 0
        _nombre_csv_prob = f"probabilidades_reales_S{getattr(self, 'sim_id_actual', 1)}.csv"
        _es_primera_vez = not os.path.exists(_nombre_csv_prob)
        with open(_nombre_csv_prob, "a", encoding="utf-8") as _f_prob:
            if _es_primera_vez:
                _f_prob.write("Tick,Poblacion,P_Muerte_Promedio,P_Reproduccion_Promedio,N_EdadFertil,P_Reproduccion_EdadFertil_Promedio,P_Muerte_EdadFertil_Promedio,Energy_avg,Security_avg,Social_avg,Esteem_avg\n")
            _f_prob.write(f"{self.schedule.steps},{_n_prom},{_p_muerte_prom},{_p_repro_prom},{_n_fertil},{_p_repro_fertil_prom},{_p_muerte_fertil_prom},{_energy_prom},{_security_prom},{_social_prom},{_esteem_prom}\n")

        # ======================================================================
        # 20260812 (petición del usuario: medir qué tan "fuerte" es el efecto
        # de cada factor protector/de riesgo en cada probabilidad). Promedia,
        # población-ancha, cada uno de los 7 términos log(razón) que arma
        # _calcular_probabilidad_muerte_logistica_semilla (protección=6
        # términos, riesgo=1) — guardados ya calculados en cada agente, no se
        # recalcula nada aquí. También cuenta cuántas veces cada término tocó
        # el piso (PISO_LOG=1e-3 → log≈-6.9), para medir el rango real de
        # cada factor, no solo su promedio.
        # ======================================================================
        _PISO_LOG_TERM = log(1e-3)
        _terminos_nombres = ['energy', 'security', 'social', 'esteem', 'familia', 'amistad', 'riesgo']
        if _vivos_ahora_prob:
            _term_prom = {}
            _term_piso_pct = {}
            for _n in _terminos_nombres:
                _valores = [getattr(a, f'_term_muerte_{_n}', None) for a in _vivos_ahora_prob]
                _valores = [v for v in _valores if v is not None]
                _term_prom[_n] = calcular_media(_valores) if _valores else 0.0
                _term_piso_pct[_n] = (sum(1 for v in _valores if v <= _PISO_LOG_TERM + 1e-9) / len(_valores)) if _valores else 0.0
        else:
            _term_prom = {_n: 0.0 for _n in _terminos_nombres}
            _term_piso_pct = {_n: 0.0 for _n in _terminos_nombres}
        _nombre_csv_terminos = f"terminos_formula_S{getattr(self, 'sim_id_actual', 1)}.csv"
        _es_primera_vez_terminos = not os.path.exists(_nombre_csv_terminos)
        with open(_nombre_csv_terminos, "a", encoding="utf-8") as _f_term:
            if _es_primera_vez_terminos:
                _cols = ",".join(f"term_{_n}_avg" for _n in _terminos_nombres) + "," + \
                        ",".join(f"term_{_n}_pct_piso" for _n in _terminos_nombres)
                _f_term.write(f"Tick,Poblacion,{_cols}\n")
            _vals = ",".join(f"{_term_prom[_n]}" for _n in _terminos_nombres) + "," + \
                    ",".join(f"{_term_piso_pct[_n]}" for _n in _terminos_nombres)
            _f_term.write(f"{self.schedule.steps},{_n_prom},{_vals}\n")

        # 20260730: diagnóstico demográfico por tick (petición del usuario,
        # investigación de la extinción temprana del piloto de Tanda 1).
        registrar_diagnostico_demografico_acumulativo(self, getattr(self, 'sim_id_actual', 1))
        # 20260801: embudo de reproducción por tick (petición del usuario).
        registrar_embudo_reproduccion_acumulativo(self, getattr(self, 'sim_id_actual', 1))
        # 20260804: exposición poblacional por franja de edad (petición del usuario).
        registrar_exposicion_edad_acumulativo(self, getattr(self, 'sim_id_actual', 1))
        # 20261004: niveles de los parches no renovables + mercado de seguridad.
        registrar_mercado_seguridad_acumulativo(self, getattr(self, 'sim_id_actual', 1))
        # 20260804 (2/2): perfil de los vivos por franja de edad, cada 100 ticks
        # (investigación del pico de muertes 12-18 años).
        registrar_perfil_vivos_por_edad_acumulativo(self, getattr(self, 'sim_id_actual', 1))
        # 20260804 (tarea 1): exposición partida por con/sin hijos, cada tick.
        registrar_exposicion_edad_hijos_acumulativo(self, getattr(self, 'sim_id_actual', 1))
        # 20261201: evaluaciones de muerte con/sin término en el piso, por franja.
        registrar_exposicion_piso_acumulativo(self, getattr(self, 'sim_id_actual', 1))

        # 20260716 FIX-M4: recalcular el umbral de amistad ANTES del registro
        # de contactos, para que las amistades del tick se evalúen contra el
        # umbral vigente de la población.
        self._actualizar_umbral_amistad()

        # 20260717 FIX-R6: recalcular los cupos Dunbar por decil (cada 7 ticks,
        # fuera de la gracia). Debe ir antes de _depurar_amistades_inactivas,
        # que aplica el recorte por cupo.
        self._actualizar_cupos_amistad()

        # ======================================================================
        # 20260717 FIX-N3b: volcado del desglose de rechazos de amistad.
        # ----------------------------------------------------------------------
        # CORRECCIÓN respecto a FIX-N3: el volcado estaba DENTRO de
        # _actualizar_umbral_amistad(), después de su corte `if steps % 7 != 0:
        # return`. La condición exigía entonces que el tick fuera múltiplo de 7
        # Y de 1000 a la vez; como 1000 % 7 = 6, 2000 % 7 = 5 y 3000 % 7 = 4,
        # el print no podía dispararse nunca y el piloto 20260717101216 no
        # imprimió una sola línea. Se reubica aquí, fuera de esa compuerta.
        # RETIRAR junto con FIX-N1/N2 una vez identificado el defecto.
        # ======================================================================
        # 20260717 FIX-R13: el volcado [DIAG-AMISTAD] queda gobernado por el
        # mismo interruptor que el diagnóstico de contactos: sólo imprime si
        # DIAG_CONTACTOS_INTERVAL > 0. En producción (=0) no aparece.
        _d = getattr(self, 'diag_amistad', None)
        if (_d is not None and getattr(self, 'diag_contactos_interval', 0) > 0
                and self.schedule.steps > 0 and self.schedule.steps % 500 == 0):
            # 20260717 FIX-Q5: mostrar también el umbral de olvido vigente.
            print(f"[DIAG-AMISTAD] Tick {self.schedule.steps} | "
                  f"umbral={self.umbral_amistad_actual} "
                  f"olvido={getattr(self, 'umbral_olvido_actual', 0):.2f} | "
                  f"llamadas={_d['llamadas']} sin_cand={_d['sin_candidatos']} "
                  f"frec_baja={_d['frec_baja']} ya_amigo={_d['ya_amigo']} "
                  f"no_sched={_d['no_en_schedule']} no_vivo={_d['no_vivo']} "
                  f"sin_target={_d['sin_target']} FORMADAS={_d['formadas']} "
                  # 20260717 FIX-P11/R7: pérdidas totales y por causa
                  f"PERDIDAS={_d.get('perdidas', 0)} "
                  f"(olvido={_d.get('perdidas_olvido', 0)} "
                  f"cupo={_d.get('perdidas_cupo', 0)})")

        # ======================================================================
        # 20260717 FIX-P10: depurar amistades sin reencuentro reciente.
        # Va DESPUÉS del registro de contactos del tick anterior y ANTES del
        # nuevo, de modo que un reencuentro de este tick refresque el vínculo
        # antes de que se evalúe su disolución en la siguiente depuración.
        # ======================================================================
        self._depurar_amistades_inactivas()
        if getattr(self, 'registro_cupo_semanal', False) and self.schedule.steps % 7 == 0:
            self._registrar_cupo_semanal()  # 20261214 (punto 8)

        # 20260716 FIX-K9: registro de contactos por actividad conjunta.
        # Va DESPUÉS del step de todos los agentes (independencia del orden del
        # scheduler) y ANTES del diagnóstico (para que el volcado vea los
        # contactos del tick ya registrados).
        self._registrar_contactos_actividad()

        # 20260716 INSTRUMENTO: volcado del diagnóstico de contactos.
        # Se ejecuta tras el step de los agentes, con los contactos del tick
        # ya registrados. Inerte si DIAG_CONTACTOS_INTERVAL = 0.
        self._registrar_diagnostico_contactos()

        # 2. REGENERAR RECURSOS RENOVABLES (CADA TICK)
        self._regenerar_recursos_renovables_netlogo()

        # ======================================================================
        # 20260719 FIX-S2: cachear el stock real de no renovables cada tick, para
        # la condición de agotamiento (FIX-S1) y la tabla de tiempo real.
        # ======================================================================
        self._no_renovables_restantes = sum(self.recursos_no_renovables.values())

        # ======================================================================
        # 20260808 (transmutación con precio de oferta/demanda, decidido con el
        # usuario): totales de Security y Energy de la población viva, cacheados
        # una vez por tick (no en cada intercambio, sería muy costoso). Se usan
        # en interact() para fijar cuánta Security compra una unidad de Energy —
        # ver docstring de interact() y DEFAULT_PARAMS["TRANSMUTATION_SWITCH"].
        # Con un tick de rezago respecto al intercambio (se calculan DESPUÉS del
        # step de los agentes, igual que _no_renovables_restantes arriba) — el
        # mismo patrón que ya usa el resto del modelo.
        # ======================================================================
        _agentes_vivos_ahora = self.get_agentes_vivos()
        self._total_security_actual = sum(a.satisfactores["Security"] for a in _agentes_vivos_ahora) if _agentes_vivos_ahora else 0.0
        self._total_energy_actual = sum(a.recursos for a in _agentes_vivos_ahora) if _agentes_vivos_ahora else 0.0

        # ======================================================================
        # 20260810 (decidido con el usuario): precio promedio de los parches
        # no renovables — cuánta Energy cuesta, en promedio, una unidad de
        # Security en el sistema ahora mismo. Ponderado por lo que le queda a
        # cada parche (un parche casi vacío pesa poco en el promedio, aunque
        # su nivel/costo sea alto). Se usa para reiniciar el precio de venta
        # entre agentes cuando el promedio de nivel cruza un entero exacto
        # (ver la subasta entre agentes). Cacheado una vez por tick.
        # ======================================================================
        _suma_costo_ponderado = 0.0
        _suma_restante = 0.0
        _suma_nivel = 0.0
        _n_parches_no_renov = 0
        _costo_unidad_min = None  # 20261005: costo por unidad del parche con recurso más barato
        _lista_nr = []  # 20261010: (posicion, costo por unidad, stock entero) de los parches con al menos 1 unidad
        for _pos, _capacidad in self.capacidad_inicial_no_renovable.items():
            if _capacidad <= 0:
                continue
            _n_parches_no_renov += 1
            _nivel_parche = self.nivel_no_renovable.get(_pos, 0)
            _suma_nivel += _nivel_parche
            _restante = self.recursos_no_renovables.get(_pos, 0.0)
            _costo_parche = self.costo_unidad_parche(_pos)  # 20261010: 10**nivel o C0·F del parche
            if _restante > 0 and (_costo_unidad_min is None or _costo_parche < _costo_unidad_min):
                _costo_unidad_min = _costo_parche
            _suma_costo_ponderado += _costo_parche * _restante
            if _restante >= 1.0:
                _lista_nr.append((_pos, _costo_parche, int(_restante + 1e-9)))
            _suma_restante += _restante
        self._costo_unidad_minimo_parches = _costo_unidad_min
        self._parches_nr_activos = _lista_nr
        self._orden_parches_cache = {}
        self._orden_global = None
        self._cum_global = None
        self._cum_pos_cache = {}
        self._precio_promedio_parches = (_suma_costo_ponderado / _suma_restante) if _suma_restante > 0 else 1.0
        # 20261006 (decidido con el usuario): el COSTO DEL SISTEMA que usan el vendedor (costo de
        # producir), el piso del precio y el precio de arranque es el costo por unidad del
        # parche con recurso de COSTO MÁS BAJO (la alternativa marginal real del comprador), no
        # el promedio ponderado. Se calcula una vez por tick (un tick de rezago, como el resto).
        self._costo_sistema = _costo_unidad_min if _costo_unidad_min is not None else self._precio_promedio_parches
        self._promedio_nivel_no_renovable = (_suma_nivel / _n_parches_no_renov) if _n_parches_no_renov > 0 else 0.0

        # 20260810: detecta el cruce de un entero del promedio de nivel —
        # dispara el reinicio del precio de venta entre agentes (ver la
        # subasta).
        # 🐛 CORRECCIÓN (encontrada al aclarar con el usuario la pregunta del
        # residuo): la versión anterior comparaba "promedio == entero exacto"
        # — un pulso que se puede SALTAR por completo si dos o más parches se
        # agotan y rellenan en el MISMO tick (la suma de niveles brinca de,
        # p.ej., 89 a 91, sin pasar nunca por 90 — el residuo nunca da cero
        # justo en ese cruce). Se corrige comparando el PISO (parte entera)
        # del promedio contra el piso del tick anterior: detecta el cruce
        # aunque se lo salte de un brinco, porque compara "dónde estoy" contra
        # "dónde estaba", no "toqué exactamente el entero".
        self._reinicio_precio_disparado_este_tick = False
        _piso_actual_nivel = int(self._promedio_nivel_no_renovable)  # nivel >= 0 siempre, floor simple
        _piso_anterior_nivel = getattr(self, '_ultimo_piso_nivel_no_renovable', 0)
        if _piso_actual_nivel > _piso_anterior_nivel:
            self._ultimo_piso_nivel_no_renovable = _piso_actual_nivel
            self._reinicio_precio_disparado_este_tick = True

        # ======================================================================
        # 20260810: precio promedio del mercado ENTRE AGENTES (distinto del
        # precio de los parches de arriba) — promedio de los `precio_propio`
        # de los vendedores activos ahora mismo (Security > umbral, mismo
        # criterio que ya usa _generar_destinos_candidatos). Si hubo cambio
        # de era este tick (ver arriba), se reinicia el precio de TODOS los
        # vendedores activos al precio de los parches — "el mercado se
        # recalibra cuando cambia la realidad de extracción".
        # ======================================================================
        # 20261004 (decidido con el usuario): vendedor activo = quien tiene
        # Security vendible (excedente sobre su umbral personal; toda con
        # KillSwitch). Al cambiar de era, TODOS los agentes vivos ponen a la
        # venta su seguridad al precio promedio de los parches (ponderado por
        # lo que les queda); el promedio de mercado se calcula solo sobre los
        # que tienen algo vendible.
        _vendedores_activos = [a for a in _agentes_vivos_ahora if a._security_vendible() > 0]
        if self._reinicio_precio_disparado_este_tick:
            # 20261005 (decidido con el usuario): el piso del precio es el
            # precio del PRIMER cambio de era (nivel 0 -> 1) y se queda fijo
            # toda la simulación; las eras siguientes solo reinician el precio
            # de arranque de los vendedores (más abajo).
            if getattr(self, '_precio_inicio_era', None) is None:
                self._precio_inicio_era = self._precio_promedio_parches
            for _v in _agentes_vivos_ahora:
                _v.precio_propio = self._costo_sistema
        _precios_vendedores = [getattr(a, 'precio_propio', None) for a in _vendedores_activos]
        _precios_vendedores = [p for p in _precios_vendedores if p is not None and p > 0]
        self._precio_promedio_mercado_venta = (
            sum(_precios_vendedores) / len(_precios_vendedores)
        ) if _precios_vendedores else self._costo_sistema

        # ======================================================================
        # 20260810 (decidido con el usuario — fórmula híbrida de FIX-AE/FIX-AF):
        # multiplicador poblacional nivel_semilla/nivel_actual — qué tan bien
        # está la población VIVA de hoy comparada con la mediana de los
        # fundadores (misma referencia congelada que ya usa FIX-AE), sobre los
        # 4 satisfactores. Log-espacio, misma convención que el resto del
        # modelo. Muerte usa nivel_semilla÷nivel_actual (población peor que
        # los fundadores → sube el riesgo para todos); reproducción usa el
        # RECÍPROCO (población peor → baja la presión de reproducirse) —
        # mismo patrón de signo invertido que ya separa a FIX-AE de FIX-AF.
        # Cacheado una vez por tick, reutilizado por cada agente en
        # `_calcular_probabilidad_muerte_logistica_semilla`/`_reproduccion_
        # logistica_semilla`. Ver changelog_maslow_v3.md y la nota de tesis
        # en esos dos métodos.
        # ======================================================================
        _semilla_ref = self.cohortes_referencia.get('semilla_satisfactores') if hasattr(self, 'cohortes_referencia') else None
        if _semilla_ref and _agentes_vivos_ahora:
            _med_energy = float(np.median([a.recursos for a in _agentes_vivos_ahora]))
            _med_security = float(np.median([a.satisfactores["Security"] for a in _agentes_vivos_ahora]))
            _med_social = float(np.median([a.satisfactores["Social"] for a in _agentes_vivos_ahora]))
            _med_esteem = float(np.median([a.satisfactores["Esteem"] for a in _agentes_vivos_ahora]))
            _piso_log_pob = 1e-3
            _pequeño_pob = 1e-6
            _log_razon_poblacion_vs_semilla = (
                log(max(_piso_log_pob, (_med_energy + _pequeño_pob) / (_semilla_ref['mediana_energy'] + _pequeño_pob))) +
                log(max(_piso_log_pob, (_med_security + _pequeño_pob) / (_semilla_ref['mediana_security'] + _pequeño_pob))) +
                log(max(_piso_log_pob, (_med_social + _pequeño_pob) / (_semilla_ref['mediana_social'] + _pequeño_pob))) +
                log(max(_piso_log_pob, (_med_esteem + _pequeño_pob) / (_semilla_ref['mediana_esteem'] + _pequeño_pob)))
            )
        else:
            _log_razon_poblacion_vs_semilla = 0.0  # sin semilla o población vacía -> neutro (multiplicador 1.0)
        self._multiplicador_muerte_poblacion_vs_semilla = exp(-_log_razon_poblacion_vs_semilla)
        self._multiplicador_reproduccion_poblacion_vs_semilla = exp(_log_razon_poblacion_vs_semilla)

        # 20260719 FIX-S5: contadores de diagnóstico de extracción de no renovables.
        # Miden por qué el stock no baja pese a que Security se activa. Inertes si
        # _dbg_nren no existe. Ver README de diagnóstico al final del historial.
        if not hasattr(self, '_dbg_nren'):
            self._dbg_nren = {'security_llega_parche':0,'recurso_cero':0,'extrajo':0,'total_extraido':0.0}

        # Actualizar cache de parches activos
        self._actualizar_parches_activos()

        # ======================================================================
        # 🆕 MODIFICACIÓN: ACTUALIZAR POBLACIÓN MÍNIMA Y MÁXIMA
        # ======================================================================
        poblacion_actual = len(self.get_agentes_vivos())
        if poblacion_actual < self.poblacion_min:
            self.poblacion_min = poblacion_actual
        if poblacion_actual > self.poblacion_max:
            self.poblacion_max = poblacion_actual

        # ======================================================================
        # 🆕 MODIFICACIÓN CRÍTICA 2026-02-02: REPORTAR DESPUÉS DE EJECUTAR AGENTES
        # ======================================================================
        # 2. LUEGO: Reportar probabilidades detalladas (cada 7 ticks)
        #    Esto asegura que los agentes ya hayan calculado Rₘ/Rᵣ
        #    Los agentes calculan Rₘ/Rᵣ en su step() cuando schedule.steps % 7 == 0
        # ======================================================================
        # 🗑️ ELIMINADO 2026-02-13: if self.schedule.steps % 7 == 0:
        #     registrar_probabilidades_detalladas_acumulativo(self, self.sim_id_actual)
        # ======================================================================

        # ======================================================================
        # 🆕 MODIFICACIÓN CRÍTICA: CALCULAR FACTORES GLOBALES
        # ======================================================================
        # Esto asegura que Rₘ/Rᵣ se calculen para la distribución actual
        # antes de que cualquier función de reporte intente acceder a ellos
        # ======================================================================
        if (self.schedule.steps % self.global_averages_interval == 0 or
                self.schedule.steps == 0):
            self._calcular_promedios_globales()

            # NUEVO: Calcular promedios para Trucks y Persons
            self._calcular_promedios_trucks_persons()

        # NUEVO: Actualizar formas de agentes (Trucks y Persons)
        if self.schedule.steps % 10 == 0:
            self._actualizar_formas_agentes()

        # NUEVO: Calcular métricas de desigualdad cada 30 ticks
        if self.schedule.steps % self.INTERVALO_CALCULO_DESIGUALDAD == 0:
            gini_actual, cv_actual, media_materiales, media_relacional = self._calcular_desigualdad()
            self.gini_material_historico.append((self.schedule.steps, gini_actual))
            self.cv_relacional_historico.append((self.schedule.steps, cv_actual))
            self.ultimo_calculo_desigualdad = self.schedule.steps

        # 🆕 CALCULAR ESTADÍSTICAS DE DENSIDAD PERIÓDICAMENTE
        if self.schedule.steps % 30 == 0:
            self._calcular_estadisticas_densidad()

        # ======================================================================
        # 🆕 MODIFICACIÓN 2026-02-02: REMOVER REGISTRO DUPLICADO DE PROBABILIDADES
        # ======================================================================
        # El registro de probabilidades ya se hizo en el bloque de schedule.steps % 7 == 0
        # Eliminamos el registro condicional basado en data_collection_interval
        # ======================================================================

        # Registrar datos periódicamente (pero NO probabilidades detalladas)
        if self.schedule.steps % self.data_collection_interval == 0:
            # 1. DataCollector (métricas básicas)
            self.datacollector.collect(self)

            # 2. NO registrar probabilidades detalladas aquí (ya se hizo cada 7 ticks)
            # 🆕 COMENTADO: registrar_probabilidades_detalladas_acumulativo(self, self.sim_id_actual)

            # 3. Registrar otros datos
            self.registrar_datos_netlogo_identico(self.sim_id_actual,
                                                  getattr(self, 'variable_independiente_nombre', None),
                                                  getattr(self, 'variable_independiente_valor', None))

            # NUEVO: Registrar parches de tránsito
            registrar_parches_transito_acumulativo(self, self.sim_id_actual)

        # ======================================================================
        # 🆕 NUEVO: LIMPIAR NACIMIENTOS ANTIGUOS
        # ======================================================================
        self.nacimientos_recientes = [t for t in self.nacimientos_recientes
                                      if self.schedule.steps - t <= 30]

        # ======================================================================
        # 🆕 MODIFICACIÓN: LIMPIAR TIEMPOS DE MUERTE ANTIGUOS
        # ======================================================================
        if hasattr(self, 'muertes_recientes_tiempos'):
            if len(self.muertes_recientes_tiempos) > 30:
                self.muertes_recientes_tiempos = self.muertes_recientes_tiempos[-30:]

        # Verificar si la simulación debe continuar
        if len(self.get_agentes_vivos()) == 0:
            self.running = False
            print(f"⚠️ SIMULACIÓN {self.sim_id_actual} TERMINADA - No quedan agentes vivos")

    # ======================================================================
    # 🆕 NUEVO MÉTODO: CREAR REFERENCIA FIJA BASADA EN VECTOR INICIAL
    # ======================================================================

    def _crear_referencia_fija(self):
        """
        Crea una referencia demográfica fija basada en el vector de edades inicial.

        Almacena:
        1. Vector completo de edades en días (generado por generar_edades_ajustadas)
        2. Percentiles clave (p25, p50, p75) para cálculos de referencia
        3. Cohortes etarias (0-14, 15-64, 65+ años) para análisis

        Esta referencia permanece CONGELADA durante toda la simulación,
        evitando retroalimentación destructiva por muertes de agentes jóvenes.
        """
        # Obtener agentes vivos iniciales
        agentes_iniciales = self.get_agentes_vivos()

        if not agentes_iniciales:
            # Caso extremo: no hay agentes, crear referencia con valores por defecto
            print("⚠️ Advertencia: No hay agentes iniciales, usando referencia por defecto")
            edades_en_dias = [self.edad_objetivo * 365]
        else:
            # Extraer edades de todos los agentes iniciales (en días)
            edades_en_dias = [agente.age for agente in agentes_iniciales]

        # Calcular percentiles clave
        import numpy as np

        if len(edades_en_dias) >= 4:  # Mínimo para percentiles
            p25 = float(np.percentile(edades_en_dias, 25))
            p50 = float(np.percentile(edades_en_dias, 50))
            p75 = float(np.percentile(edades_en_dias, 75))
        else:
            # Si pocos datos, usar valores simples
            promedio = sum(edades_en_dias) / len(edades_en_dias) if edades_en_dias else self.edad_objetivo * 365
            p25 = promedio * 0.75
            p50 = promedio
            p75 = promedio * 1.25

        # Clasificar en cohortes etarias (en días)
        cohorte_0_14 = [edad for edad in edades_en_dias if edad < (12 * 365)]
        cohorte_15_64 = [edad for edad in edades_en_dias if (12 * 365) <= edad < (65 * 365)]
        cohorte_65_plus = [edad for edad in edades_en_dias if edad >= (65 * 365)]

        # ======================================================================
        # 20260803 FIX-AE (mortalidad por logística sobre razones contra la
        # población semilla): congelar también la distribución de los 4
        # satisfactores y de familia/amigos/hijos de la cohorte fundadora, no
        # solo la edad. Se calcula en este mismo punto (después de
        # initialize_agents(), que ya asignó familia y amistades iniciales —
        # ver _asignar_amistades_entre_adultos_sin_hijos()), para que las
        # medianas de familiares/amigos reflejen la estructura social ya
        # armada, no una población recién creada sin vínculos.
        # ======================================================================
        if agentes_iniciales:
            recursos_semilla = [a.recursos for a in agentes_iniciales]
            security_semilla = [a.satisfactores["Security"] for a in agentes_iniciales]
            social_semilla = [a.satisfactores["Social"] for a in agentes_iniciales]
            esteem_semilla = [a.satisfactores["Esteem"] for a in agentes_iniciales]
            familiares_semilla = [a._contar_familia_viva() for a in agentes_iniciales]
            amigos_semilla = [len(a.amigos) for a in agentes_iniciales]
            hijos_semilla = [len(a.children) for a in agentes_iniciales]

            semilla_satisfactores = {
                'mediana_energy': float(np.median(recursos_semilla)),
                'mediana_security': float(np.median(security_semilla)),
                'mediana_social': float(np.median(social_semilla)),
                'mediana_esteem': float(np.median(esteem_semilla)),
                'mediana_familiares': float(np.median(familiares_semilla)),
                'mediana_amigos': float(np.median(amigos_semilla)),
                'mediana_hijos': float(np.median(hijos_semilla)),
                'n': len(agentes_iniciales),  # 20260817 (3/3): ver nota en _actualizar_medianas_poblacion_actual.
            }
        else:
            # Caso extremo sin agentes iniciales: valores neutros de respaldo.
            semilla_satisfactores = {
                'mediana_energy': self.energiaminima, 'mediana_security': self.energiaminima,
                'mediana_social': 0.0, 'mediana_esteem': 0.0,
                'mediana_familiares': 0.0, 'mediana_amigos': 0.0, 'mediana_hijos': 0.0,
                'n': 0,
            }

        # ======================================================================
        # 20260804 (comparación por cohorte de edad, petición del usuario):
        # mismo esquema que arriba (mediana simple, sin ponderar), pero UNA
        # POR FRANJA DE EDAD en vez de una sola para toda la semilla —
        # usando las mismas 8 franjas de _FRANJAS_EDAD_DIAS que ya usa el
        # resto del archivo (exposicion_edad, perfil_vivos_por_edad, etc.),
        # para no crear una sexta definición de rangos de edad distinta.
        # Si una franja queda sin fundadores (posible con solo 100 semillas
        # repartidas en 8 franjas), se usa como respaldo la mediana de TODA
        # la semilla calculada arriba — mismo patrón defensivo que FIX-AD.
        # ======================================================================
        semilla_satisfactores_por_franja = {}
        for nombre_franja, lo, hi in _FRANJAS_EDAD_DIAS:
            grupo = [a for a in agentes_iniciales if lo <= a.age < hi] if agentes_iniciales else []
            if grupo:
                semilla_satisfactores_por_franja[nombre_franja] = {
                    'mediana_energy': float(np.median([a.recursos for a in grupo])),
                    'mediana_security': float(np.median([a.satisfactores["Security"] for a in grupo])),
                    'mediana_social': float(np.median([a.satisfactores["Social"] for a in grupo])),
                    'mediana_esteem': float(np.median([a.satisfactores["Esteem"] for a in grupo])),
                    'mediana_familiares': float(np.median([a._contar_familia_viva() for a in grupo])),
                    'mediana_amigos': float(np.median([len(a.amigos) for a in grupo])),
                    'mediana_hijos': float(np.median([len(a.children) for a in grupo])),
                    'n': len(grupo),  # 20260817 (3/3): ver nota en _actualizar_medianas_poblacion_actual.
                }
            # Si el grupo está vacío, deliberadamente NO se agrega entrada para
            # esta franja — el respaldo (mediana de toda la semilla) se resuelve
            # en el punto de consulta, no aquí, para que quede explícito.
        # 20261129 (modo "bandas_vecinas"): mismas medianas, pero cada franja de fundadores completada con las
        # franjas vecinas hasta N_MIN_FRANJA_VECINAS personas. Solo la usa ese modo.
        semilla_satisfactores_por_franja_vecinas = {
            nombre_franja: {
                'mediana_energy': float(np.median([a.recursos for a in grupo])),
                'mediana_security': float(np.median([a.satisfactores["Security"] for a in grupo])),
                'mediana_social': float(np.median([a.satisfactores["Social"] for a in grupo])),
                'mediana_esteem': float(np.median([a.satisfactores["Esteem"] for a in grupo])),
                'mediana_familiares': float(np.median([a._contar_familia_viva() for a in grupo])),
                'mediana_amigos': float(np.median([len(a.amigos) for a in grupo])),
                'mediana_hijos': float(np.median([len(a.children) for a in grupo])),
                'n': len(grupo),
            }
            for nombre_franja, grupo in _grupos_con_franjas_vecinas(agentes_iniciales or []).items()
        }
        # 20260804 (2/2): NOTA — semilla_satisfactores_por_franja queda calculada
        # pero YA NO SE USA en _calcular_probabilidad_muerte_logistica_semilla.
        # Se probó (semilla 20260730, 20,000 ticks) y confirmó el riesgo que ya
        # se había anticipado: con solo 100 fundadores en 8 franjas, alguna
        # franja puede quedar con muy pocos (la de 5-12 años tuvo solo 3), y esa
        # muestra chica se vuelve un techo/piso poco confiable para siempre. El
        # pico de mortalidad de 12-18 sí mejoró (484→319 por mil) pero apareció
        # uno nuevo, peor, en 5-12 (186 por mil, la mitad de todas las muertes
        # de esa corrida). Se conserva el cálculo por si se quiere comparar o
        # revertir, pero la rama activa ahora es la ponderada, más abajo.

        # ======================================================================
        # 20260804 (3/3) — comparación por cohorte PONDERADA POR CERCANÍA DE
        # EDAD (reemplaza a la de franjas fijas, por el motivo de arriba).
        # En vez de partir a los 100 fundadores en cajas, se guardan TODOS
        # individualmente (edad + los 7 valores). Al evaluar a un agente, cada
        # fundador pesa según qué tan cerca esté su edad de la del agente — así
        # se usan los 100 datos siempre, sin cajas chicas poco confiables, y
        # sin perder sensibilidad a la edad. El "qué tan cerca es cerca" no se
        # inventa: se usa la propia dispersión de edades de la semilla
        # (desviación estándar, ya calculada abajo en 'estadisticas'), no un
        # número calibrable nuevo. Ver _mediana_ponderada_por_edad() y su uso
        # en _calcular_probabilidad_muerte_logistica_semilla().
        # ======================================================================
        if agentes_iniciales:
            semilla_individual = [
                {
                    'edad_dias': a.age,
                    'energy': a.recursos,
                    'security': a.satisfactores["Security"],
                    'social': a.satisfactores["Social"],
                    'esteem': a.satisfactores["Esteem"],
                    'familiares': a._contar_familia_viva(),
                    'amigos': len(a.amigos),
                    'hijos': len(a.children),
                }
                for a in agentes_iniciales
            ]
        else:
            semilla_individual = []

        # Almacenar como atributo del modelo
        self.cohortes_referencia = {
            'vector_completo': edades_en_dias,
            'percentiles': {
                'p25': p25,
                'p50': p50,
                'p75': p75  # Este será usado como referencia principal
            },
            'cohortes_etarias': {
                '0_14': cohorte_0_14,
                '15_64': cohorte_15_64,
                '65_plus': cohorte_65_plus
            },
            'estadisticas': {
                'n_agentes': len(edades_en_dias),
                'edad_promedio': sum(edades_en_dias) / len(edades_en_dias) if edades_en_dias else 0,
                'edad_minima': min(edades_en_dias) if edades_en_dias else 0,
                'edad_maxima': max(edades_en_dias) if edades_en_dias else 0,
                'desviacion_estandar': float(np.std(edades_en_dias)) if len(edades_en_dias) > 1 else 0
            },
            # 20260803 FIX-AE: ver bloque de arriba.
            'semilla_satisfactores': semilla_satisfactores,
            # 20260804: comparación por cohorte de edad (franjas fijas) — ya
            # NO se usa, ver nota arriba. Se conserva solo para comparar/revertir.
            'semilla_satisfactores_por_franja': semilla_satisfactores_por_franja,
            'semilla_satisfactores_por_franja_vecinas': semilla_satisfactores_por_franja_vecinas,  # 20261129
            # 20260804: comparación por cohorte PONDERADA por cercanía de edad
            # — esta es la que sí se usa. Ver bloque de arriba.
            'semilla_individual': semilla_individual,
        }

        # 🆕 ELIMINAR ATRIBUTOS OBSOLETOS DE SISTEMA DE DOS FASES
        # Eliminar fase_esperanza_vida (reemplazado por referencia fija)
        if hasattr(self, 'fase_esperanza_vida'):
            delattr(self, 'fase_esperanza_vida')

        # Reporte inicial de la referencia fija
        print(f"📊 REFERENCIA FIJA CREADA - SIM {getattr(self, 'sim_id_actual', 1)}:")
        print(f"   • Edades iniciales: {len(edades_en_dias)} agentes")
        print(f"   • Percentiles: P25={p25 / 365:.1f} años, P50={p50 / 365:.1f} años, P75={p75 / 365:.1f} años")
        print(f"   • Cohortes: 0-14: {len(cohorte_0_14)}, 15-64: {len(cohorte_15_64)}, 65+: {len(cohorte_65_plus)}")
        print(f"   • Referencia principal: P75 = {p75 / 365:.1f} años (usado para velocidad ajustada)")

# ======================================================================
# 3. FUNCIONES DE SIMULACIÓN OPTIMIZADAS - MODIFICADAS
# ======================================================================

def guardar_resultados_finales_optimizado(model, sim_start_time, sim_id):
    """Guardado final optimizado SIN archivos de checkpoint y referencia fija individuales"""
    try:
        # Cálculos eficientes para el resumen
        agentes_vivos_final = model.get_agentes_vivos()
        final_population = len(agentes_vivos_final)
        final_avg_age = calcular_media([a.age / 365 for a in agentes_vivos_final]) if agentes_vivos_final else 0
        final_no_renovables = sum(model.recursos_no_renovables.values())
        final_renovables = sum(model.recursos_renovables.values())

        # NUEVO: Obtener métricas de desigualdad finales
        gini_final = model.gini_material_historico[-1][1] if model.gini_material_historico else 0
        cv_final = model.cv_relacional_historico[-1][1] if model.cv_relacional_historico else 0

        # 🆕 OBTENER ESTADÍSTICAS DE REFERENCIA FIJA
        referencia_p75 = 0.0
        if hasattr(model, 'cohortes_referencia') and 'percentiles' in model.cohortes_referencia:
            referencia_p75 = model.cohortes_referencia['percentiles']['p75'] / 365
        else:
            # Fallback para compatibilidad
            referencia_p75 = model.edad_objetivo * 1.25  # Estimación conservadora

        # 🆕 OBTENER ESTADÍSTICAS DE DENSIDAD FINALES
        densidad_promedio_final = model.densidad_promedio_global if hasattr(model, 'densidad_promedio_global') else 0.0
        densidad_maxima_final = model.densidad_maxima_global if hasattr(model, 'densidad_maxima_global') else 0.0
        penalizacion_security_final = model.penalizacion_security_promedio if hasattr(model,
                                                                                      'penalizacion_security_promedio') else 0.0
        penalizacion_social_final = model.penalizacion_social_promedio if hasattr(model,
                                                                                  'penalizacion_social_promedio') else 0.0

        # Reporte final en consola
        print(f"\n{'=' * 80}")
        print(f"📊 RESUMEN FINAL - SIMULACIÓN {sim_id}")
        print(f"{'=' * 80}")
        print(f"   • Día final: {model.schedule.steps}")
        print(f"   • Población final: {final_population}")
        print(f"   • Muertes totales: {model.total_muertes}")
        print(f"   • Nacimientos totales: {model.num_crias_actual}")
        print(f"   • Tipo de normalización: {model.normalizacion_tipo}")
        print(f"   • Sistema de referencia: REFERENCIA FIJA (P75 congelado)")
        if hasattr(model, 'cohortes_referencia'):
            print(f"   • Referencia P75 fija: {referencia_p75:.1f} años")
        print(f"   • Muertes acumuladas: {len(model.muertes_edad_acumuladas)}")
        print(f"   • Edad promedio inicial: {model.edad_promedio_inicial / 365:.6f} años")
        print(f"   • Edad objetivo: {model.edad_objetivo:.2f} años")

        # NUEVO: Reportar Trucks y wrench (cambiado de Persons)
        print(f"   • Total Trucks final: {model.total_trucks}")
        print(f"   • Total wrench final: {model.total_wrench}")

        # 🆕 REPORTAR ESTADÍSTICAS DE DENSIDAD
        print(f"   • Densidad promedio final: {densidad_promedio_final:.4f} agentes/celda")
        print(f"   • Densidad máxima final: {densidad_maxima_final:.4f} agentes/celda")
        print(f"   • Penalización Security final: {penalizacion_security_final:.2f}")
        print(f"   • Penalización Social final: {penalizacion_social_final:.2f}")

        # 🆕 REPORTAR RECURSOS RESTANTES FINALES
        print(f"   • Recursos renovables restantes: {final_renovables:.0f}")
        print(f"   • Recursos no renovables restantes: {final_no_renovables:.0f}")

        # NUEVO: Reportar métricas de desigualdad finales
        if model.gini_material_historico:
            print(f"   • Gini final (materiales): {gini_final:.4f}")
            print(f"   • CV final (relacional): {cv_final:.4f}")

        # 🆕 REPORTAR ESTADÍSTICAS DE INSTRUMENTACIÓN
        if hasattr(model, 'nacimientos_este_tick') and hasattr(model, 'muertes_este_tick'):
            ratio = model.nacimientos_este_tick / model.muertes_este_tick if model.muertes_este_tick > 0 else float(
                'inf')
            print(f"   • Ratio nacimientos/muertes final: {ratio:.2f}")

        if hasattr(model, 'poblacion_min') and hasattr(model, 'poblacion_max'):
            print(f"   • Población mínima: {model.poblacion_min}")
            print(f"   • Población máxima: {model.poblacion_max}")

        if model.primer_muerto_tick is not None:
            print(f"   • Primer muerto en tick: {model.primer_muerto_tick}")

        # 🆕 REPORTAR COMPARACIÓN ENTRE REFERENCIA FIJA Y POBLACIÓN ACTUAL
        if agentes_vivos_final and hasattr(model, 'cohortes_referencia'):
            edad_media_actual = calcular_media([a.age / 365.0 for a in agentes_vivos_final])
            edad_media_referencia = model.cohortes_referencia['estadisticas']['edad_promedio'] / 365.0
            desviacion_edad = edad_media_actual - edad_media_referencia
            print(f"   • Desviación edad media vs referencia: {desviacion_edad:+.2f} años")

        print(f"{'=' * 80}")

        # ======================================================================
        # 🆕 MODIFICACIÓN II: ELIMINAR GENERACIÓN DE ARCHIVOS INDIVIDUALES
        # ======================================================================
        # MOTIVO: Eliminar los archivos checkpoint_sim1_tick2000_*.csv,
        #         resumen_final_sim1_*.csv y referencia_fija_sim1_*.csv
        # CAMBIO: No generar estos archivos individuales
        # ======================================================================

        # Solo mostrar el resumen en pantalla sin crear archivos individuales
        print(f"✓ SIMULACIÓN {sim_id} TERMINADA - Población final: {final_population}")
        print("✓ Archivos individuales de checkpoint y referencia eliminados según requerimiento II")

    except Exception as e:
        print(f"❌ Error durante el guardado final: {e}")
        import traceback
        traceback.print_exc()

def obtener_resumen_optimizado(model):
    """
    Obtiene un resumen optimizado de los resultados de la simulación.

    Args:
        model: Modelo MaslowModel

    Returns:
        dict: Diccionario con resumen de resultados
    """
    agentes_vivos_final = model.get_agentes_vivos()

    # ======================================================================
    # 🆕 CORRECCIÓN: 2026-02-01 - CALCULAR PROBABILIDADES CON SEGURIDAD
    # ======================================================================
    def calcular_probabilidades_promedio_seguro(agentes):
        """Calcula promedios de probabilidades de forma segura."""
        if not agentes:
            return 0.0, 0.0

        prob_muerte_list = []
        prob_repro_list = []

        for agente in agentes:
            # Usar getattr con valor por defecto 0.0
            prob_muerte = getattr(agente, 'probabilidad_muerte_actual', 0.0)
            prob_repro = getattr(agente, 'probabilidad_reproduccion_actual', 0.0)

            prob_muerte_list.append(prob_muerte)
            prob_repro_list.append(prob_repro)

        prob_muerte_prom = calcular_media(prob_muerte_list) if prob_muerte_list else 0.0
        prob_repro_prom = calcular_media(prob_repro_list) if prob_repro_list else 0.0

        return prob_muerte_prom, prob_repro_prom

    # Calcular estadísticas finales
    if agentes_vivos_final:
        edad_promedio_dias = calcular_media([a.age for a in agentes_vivos_final])
        edad_promedio = edad_promedio_dias / 365.0
        edad_maxima = max([a.age for a in agentes_vivos_final]) / 365.0

        # 🆕 CORRECCIÓN: Usar función segura
        prob_muerte_prom, prob_repro_prom = calcular_probabilidades_promedio_seguro(agentes_vivos_final)

        # Otros cálculos
        recursos_promedio = calcular_media([a.recursos for a in agentes_vivos_final])
        seguridad_promedio = calcular_media(
            [getattr(a, 'satisfactores', {}).get('Security', 0.0) for a in agentes_vivos_final])
        social_promedio = calcular_media(
            [getattr(a, 'satisfactores', {}).get('Social', 0.0) for a in agentes_vivos_final])
        estima_promedio = calcular_media(
            [getattr(a, 'satisfactores', {}).get('Esteem', 0.0) for a in agentes_vivos_final])
        ar_count = sum(1 for a in agentes_vivos_final if getattr(a, 'autorealizada', False))
    else:
        edad_promedio = 0.0
        edad_maxima = 0.0
        prob_muerte_prom = 0.0
        prob_repro_prom = 0.0
        recursos_promedio = 0.0
        seguridad_promedio = 0.0
        social_promedio = 0.0
        estima_promedio = 0.0
        ar_count = 0

    # Obtener referencia P75
    referencia_p75 = 0.0
    if hasattr(model, 'cohortes_referencia') and 'percentiles' in model.cohortes_referencia:
        referencia_p75 = model.cohortes_referencia['percentiles']['p75'] / 365

    # Métricas de desigualdad
    gini_final = model.gini_material_historico[-1][1] if model.gini_material_historico else 0
    cv_final = model.cv_relacional_historico[-1][1] if model.cv_relacional_historico else 0

    # Métricas de densidad
    densidad_promedio = getattr(model, 'densidad_promedio_global', 0.0)

    # Construir resumen
    resumen = {
        'sim_id': model.sim_id_actual,
        'ticks_totales': model.schedule.steps,
        'poblacion_final': len(agentes_vivos_final),
        # 20260816: dato para "Población Mínima Viable" (Minimum Viable
        # Population, MVP, en la literatura ecológica/demográfica -- ver
        # Shaffer 1981). model.poblacion_min ya se calculaba tick a tick
        # (línea ~10031) y ya vivía en el CSV por tick (columna
        # Poblacion_Min) y en el print de consola final -- lo único que
        # faltaba era pasarlo también al resumen/resultado.json, para que
        # cada corrida deje registrado el piso poblacional más bajo que
        # tocó, sin necesidad de reabrir el CSV completo para sacarlo.
        # No cambia ningún cálculo de la simulación, solo agrega este
        # valor ya existente al resumen final.
        # Interpretación para Analytics: solo tiene sentido leerlo como
        # "población mínima viable" cuando la corrida NO se extinguió
        # (poblacion_final > 0) -- si se extinguió, este número es
        # simplemente el último tramo antes de llegar a cero, no evidencia
        # de que la población pueda sobrevivir desde ahí.
        'poblacion_min_historico': model.poblacion_min,
        # 20260906: mismo caso que poblacion_min_historico -- el modelo ya
        # calculaba model.poblacion_max en vivo (y lo imprimía en pantalla)
        # pero nunca se agregó al resumen. Detectado al querer esta columna
        # para el análisis del OFAT del 19 de agosto (esas 180 corridas se
        # reconstruyeron leyendo el último renglón de su CSV por tick,
        # scratchpad/enriquecer_resultados_totales.py -- este cambio evita
        # tener que repetir ese rodeo en corridas futuras).
        'poblacion_maxima_historico': model.poblacion_max,
        'muertes_totales': model.total_muertes,
        'nacimientos_totales': model.num_crias_actual,
        'edad_promedio_final': edad_promedio,
        'edad_maxima_final': edad_maxima,
        'prob_muerte_promedio_final': prob_muerte_prom,
        'prob_repro_promedio_final': prob_repro_prom,
        'recursos_promedio_final': recursos_promedio,
        'seguridad_promedio_final': seguridad_promedio,
        'social_promedio_final': social_promedio,
        'estima_promedio_final': estima_promedio,
        'ar_count_final': ar_count,
        'recursos_renovables_final': sum(model.recursos_renovables.values()),
        'recursos_no_renovables_final': sum(model.recursos_no_renovables.values()),
        'gini_final': gini_final,
        # 20261004: totales del mercado de seguridad entre agentes (ventas, seguridad
        # entregada q, energía pagada E, seguridad creada por transmutación) y niveles.
        'mercado_ventas_total': model._mercado_acum['ventas'],
        'mercado_security_entregada_total': model._mercado_acum['q'],
        'mercado_energia_pagada_total': model._mercado_acum['E'],
        'mercado_security_creada_total': model._mercado_acum['seg_creada'],
        'nivel_parches_promedio_final': getattr(model, '_promedio_nivel_no_renovable', 0.0),
        'estima_cruces_umbral_eventos_total': model._estima_cruces['eventos'],
        'estima_cruces_umbral_cantidad_total': model._estima_cruces['cantidad'],
        'estima_dias_por_cruce_final_menores': model._estima_dias_ultimo['menor'],
        'estima_dias_por_cruce_final_adultos': model._estima_dias_ultimo['adulto'],
        'estima_agente_dias_menores': model._estima_acum['menor']['ad'],
        'estima_agente_dias_adultos': model._estima_acum['adulto']['ad'],
        'estima_cruces_menores': model._estima_acum['menor']['cr'],
        'estima_cruces_adultos': model._estima_acum['adulto']['cr'],
        'donador_bono_eventos_total': model._donador_bono['eventos'],
        'donador_bono_cantidad_total': model._donador_bono['cantidad'],
        'factor_tecnologico_final': getattr(model, '_F', 1.0),
        'tau_medio_final': (sum(model._F_parche.get(p, 1.0) for p, c in model.capacidad_inicial_no_renovable.items() if c > 0)
                            / max(1, sum(1 for c in model.capacidad_inicial_no_renovable.values() if c > 0))),
        'mercado_utilidad_total': getattr(model, '_mercado_acum', {}).get('utilidad', 0.0),
        'mercado_utilidad_economica_total': getattr(model, '_mercado_acum', {}).get('utilidad_eco', 0.0),
        'mercado_rechazos_techo_total': getattr(model, '_mercado_acum', {}).get('rechazos_techo', 0),
        'extraido_no_renovables_total': getattr(model, '_C_nr_acum', 0.0),
        'tec_factor_medio_final': (sum(a.tec_factor for a in model.get_agentes_vivos()) / max(1, len(model.get_agentes_vivos()))),
        'nivel_tec_medio_final': (sum(a.nivel_tec for a in model.get_agentes_vivos()) / max(1, len(model.get_agentes_vivos()))),
        'nivel_tec_max_final': max([a.nivel_tec for a in model.get_agentes_vivos()] or [0]),
        'adopciones_extraccion_total': getattr(model, '_adopciones', {}).get('extraccion', 0),
        'adopciones_descendencia_total': getattr(model, '_adopciones', {}).get('descendencia', 0),
        'adopciones_regalo_total': getattr(model, '_adopciones', {}).get('regalo', 0),
        'adopciones_comercio_total': getattr(model, '_adopciones', {}).get('comercio', 0),
        'capacidad_carga_teorica_final': getattr(model, '_ult_capacidad_carga', {}).get('N_estrella', 0.0),
        'u_observada_final': getattr(model, '_ult_capacidad_carga', {}).get('u_obs', 0.0),
        'parches_renov_stock_mayor_1_final': getattr(model, '_ult_capacidad_carga', {}).get('frac_parches_vivos', 0.0),
        'energia_renov_total': getattr(model, '_flujo', {}).get('energia_renov', 0.0),
        'energia_metabolismo_total': getattr(model, '_flujo', {}).get('energia_metab', 0.0),
        'energia_movimiento_total': getattr(model, '_flujo', {}).get('energia_mov', 0.0),
        'energia_pago_no_renov_total': getattr(model, '_flujo', {}).get('energia_pago_nr', 0.0),
        'coop_parches_dia_total': model._coop['eventos'],
        'coop_n_extractores_max': model._coop['n_max'],
        'coop_extra_renovable_total': model._coop['extra_renovable'],
        'coop_extra_no_renovable_total': model._coop['extra_no_renovable'],
        'coop_limitado_por_parche_total': model._coop['limitado_por_parche'],
        'regalos_energy_menores_busqueda_total': getattr(model, '_regalos_energy_menores_busqueda', 0),
        'regalos_energy_menores_cantidad_total': getattr(model, '_regalos_energy_menores_cantidad', 0.0),
        'regalos_security_menores_busqueda_total': getattr(model, '_regalos_security_menores_busqueda', 0),
        'regalos_security_menores_cantidad_total': getattr(model, '_regalos_security_menores_cantidad', 0.0),
        'cv_relacional_final': cv_final,
        'densidad_promedio_final': densidad_promedio,
        'total_trucks_final': getattr(model, 'total_trucks', 0),
        'total_wrench_final': getattr(model, 'total_wrench', 0),
        'normalizacion_tipo': model.normalizacion_tipo,
        'edad_objetivo': model.edad_objetivo,
        'referencia_p75_años': referencia_p75,
        'desviacion_edad_media_vs_referencia': edad_promedio - referencia_p75 if referencia_p75 > 0 else 0.0,
    }

    # Agregar variable independiente si existe
    if hasattr(model, 'variable_independiente_nombre') and hasattr(model, 'variable_independiente_valor'):
        resumen[model.variable_independiente_nombre] = model.variable_independiente_valor

    return resumen

def _formatear_parametros_como_texto(model):
    """
    Genera un texto formateado con todos los parámetros de la simulación y sus descripciones.

    🆕 NUEVA FUNCIÓN 2026-02-19: CREAR ENCABEZADO COMPLETO DE PARÁMETROS
    MOTIVO: Requerimiento de incluir todos los parámetros y descripciones
            en pantalla y archivos al inicio de cada simulación.
    """
    texto = []
    texto.append("=" * 120)
    texto.append("PARÁMETROS DE CONFIGURACIÓN DE LA SIMULACIÓN")
    texto.append("=" * 120)

    # Parámetros básicos
    texto.append(f"N_AGENTS: {model.num_agents} - Número inicial de agentes")
    texto.append(f"EsperanzaVida: {model.EsperanzaVida} - Vida promedio inicial en años")
    texto.append(f"SDVida: {model.SDVida} - Desviación estándar de la vida promedio")
    texto.append(f"Natalidad: {model.Natalidad} - Tasa de natalidad por 1000 habitantes")
    texto.append(f"MaxCrias: {model.MaxCrias} - Número máximo de crías por agente (0=ilimitado)")
    texto.append(f"MuerteNormal: {model.MuerteNormal} - Usar distribución normal para muertes")
    texto.append(f"MuerteProb: {model.MuerteProb} - Usar probabilidad dinámica para muertes")
    texto.append(f"ConcentratedStart: {model.ConcentratedStart} - Agentes concentrados al inicio")
    texto.append(f"ConcentratedResources: {model.ConcentratedResources} - Recursos concentrados")
    texto.append(f"GenerateGraphs: {model.GenerateGraphs} - Generar gráficos")
    texto.append(f"NeedsGrowthFactor: {model.NeedsGrowthFactor} - Factor de crecimiento de necesidades")
    texto.append(f"vision: {model.vision_radius} - Radio de visión de los agentes")
    texto.append(f"GridSize: {model.grid.width} - Tamaño de la cuadrícula (NxN)")
    texto.append(f"RecursosNoRenovables: {model.RecursosNoRenovables} - Total de recursos no renovables")
    texto.append(f"ProbabilidadReproduccion: {model.ProbabilidadReproduccion} - Usar probabilidad para reproducción")
    texto.append(f"KillSwitch: {model.KillSwitch} - Activar robo total de energía")
    texto.append(f"UMBRAL_INTERACCIONES: {getattr(model, 'umbral_interacciones', 5)} - Umbral mínimo de interacciones")
    texto.append(f"SocialBoost: {getattr(model, 'social_boost', 20)} - Boost social para interacciones")
    texto.append(f"disminucion: {model.disminucion} - Tasa de disminución de recursos por tick")
    texto.append(f"energiaminima: {model.energiaminima} - Energía mínima para supervivencia")
    texto.append(f"ReproduccionSexual: {model.ReproduccionSexual} - Reproducción sexual (requiere pareja)")
    texto.append(f"prob_ruleta: {model.prob_ruleta} - Probabilidad de muerte por ruleta rusa")
    # 20260710 DISPLAY-FIX: mostrar valor de MAX_TICKS junto a LIMIT_BY_MAX_TICKS
    limit_label = f"{model.LIMIT_BY_MAX_TICKS}"
    if model.LIMIT_BY_MAX_TICKS:
        limit_label += f"  |  MAX_TICKS: {getattr(model, '_max_steps_configurado', '?')} - Número máximo de ticks programado"
    texto.append(f"LIMIT_BY_MAX_TICKS: {limit_label} - Limitar por número máximo de ticks")

    # Parámetros de optimización
    texto.append(f"DATA_COLLECTION_INTERVAL: {model.data_collection_interval} - Intervalo de recolección de datos")
    texto.append(f"GLOBAL_AVERAGES_INTERVAL: {model.global_averages_interval} - Intervalo para promedios globales")
    texto.append(f"PARTIAL_SAVE_INTERVAL: {model.partial_save_interval} - Intervalo de guardado parcial")
    texto.append(f"MAX_CONTACTOS: {getattr(model, 'max_contactos', 100)} - Máximo número de contactos por agente")
    texto.append(
        f"UMBRAL_AMISTAD_NETLOGO: {getattr(model, 'umbral_amistad_netlogo', 30)} - Umbral NetLogo original (superado)\n"
        # 20260716 FIX-M10: mostrar el umbral de amistad vigente en pantalla.
        f"UMBRAL_AMISTAD_TIPO: {getattr(model, 'umbral_amistad_tipo', 'percentil')} - Umbral de amistad: percentil (emergente) o fijo\n"
        f"UMBRAL_AMISTAD_PERCENTIL: {getattr(model, 'umbral_amistad_percentil', 90)} - Percentil P sobre las frecuencias de contacto poblacionales\n"
        f"UMBRAL_AMISTAD_MINIMO: {getattr(model, 'umbral_amistad_minimo', 2)} - Piso del umbral emergente\n"
        # 20260717 FIX-P13/Q7: mostrar los parámetros de olvido de amistades.
        f"AMISTAD_OLVIDO_TIPO: {getattr(model, 'amistad_olvido_tipo', 'percentil')} - Criterio de olvido: percentil / promedio / fijo / ninguno\n"
        f"AMISTAD_OLVIDO_PERCENTIL: {getattr(model, 'amistad_olvido_percentil', 10)} - Percentil bajo bajo el cual la amistad se disuelve\n"
        f"AMISTAD_OLVIDO_TICKS: {getattr(model, 'amistad_olvido_ticks', 365)} - Ticks sin reencuentro (sólo si AMISTAD_OLVIDO_TIPO = fijo)\n"
        # 20260717 FIX-R10: mostrar los parámetros del cupo Dunbar.
        f"CUPO_AMISTAD_ACTIVO: {getattr(model, 'cupo_amistad_activo', True)} - Tope de amigos por agente (Dunbar emergente)\n"
        f"CUPO_AMISTAD_DECILES: {getattr(model, 'cupo_amistad_deciles', 10)} - Tramos por nivel de contactos para derivar el cupo\n"
        f"AMISTAD_GRACIA_TICKS: {getattr(model, 'amistad_gracia_ticks', 90)} - Piso del periodo de gracia inicial\n"
        f"AMISTAD_GRACIA_FRAC: {getattr(model, 'amistad_gracia_frac', 0.10)} - Fracción de MAX_TICKS para la gracia (se toma el mayor)\n"
        f"CUPO_RECORTE_POR_CICLO: {getattr(model, 'cupo_recorte_por_ciclo', 1)} - Amigos recortados por ciclo al exceder el cupo\n"
        # 20260721 FIX-W (interruptor de transmutación)
        f"TRANSMUTATION_SWITCH: {getattr(model, 'transmutation_switch', True)} - Transmutación Security agente-a-agente (True=solo con no renov agotados; False=off)")

    # 20260804 (tarea 8, petición del usuario): estos 7 no aparecían en pantalla
    # ni en parametros_simulacion_*.csv — ver misma nota junto a _reg_param.
    texto.append(
        f"FIX_Y_PROTECCION_ACTIVA: {getattr(model, 'fix_y_proteccion_activa', False)} - Protección de muerte activa (True) o apagada (False, default Tanda 1)")
    texto.append(
        f"COSTO_MOVIMIENTO_VECTORIAL: {getattr(model, 'costo_movimiento_vectorial', False)} - Costo de movimiento sobre todo el vector de satisfactores (Tanda 1)")
    texto.append(
        f"HAZARD_DISPARO_MODO: {getattr(model, 'hazard_disparo_modo', 'determinista')} - FIX-AC: determinista/acumulado/semanal")
    texto.append(
        f"FIX_AD_REPRO_RESTRINGIDA_EDAD: {getattr(model, 'fix_ad_repro_restringida_edad', False)} - FIX-AD: sorteo de reproducción restringido a edad 12-55")
    texto.append(
        f"FIX_AE_MORTALIDAD_LOGISTICA: {getattr(model, 'fix_ae_mortalidad_logistica', False)} - FIX-AE: mortalidad por logística sobre razones vs. semilla")
    texto.append(
        f"FIX_AF_REPRODUCCION_LOGISTICA: {getattr(model, 'fix_af_reproduccion_logistica', False)} - FIX-AF: reproducción por logística sobre razones vs. semilla")
    texto.append(
        f"FLUSH_CADA_TICKS: {getattr(model, 'flush_cada_ticks', 1000)} - FIX-X: ticks entre volcados de I/O a disco (0=solo al final)")
    texto.append(
        f"STOP_SIGNAL_FILE: {getattr(model, 'stop_signal_file', 'DETENER.txt')} - FIX-X: archivo señal para detener la simulación limpiamente")

    # Nuevos parámetros
    texto.append(
        f"normalizacion_tipo: {model.normalizacion_tipo} - Tipo de normalización (promedios/maximos/percentiles)")
    texto.append(
        f"UMBRAL_MUERTES_KAPLAN_MEIER: {getattr(model, 'UMBRAL_MUERTES_KAPLAN_MEIER', 15)} - Umbral de muertes para Kaplan-Meier")
    texto.append(f"edad_objetivo: {model.edad_objetivo} - Edad objetivo para promedio inicial (años)")

    # Parámetros de densidad poblacional
    # 20260710 DISPLAY-FIX: usar atributos en MAYÚSCULAS (los que realmente existen
    # en el modelo) en lugar de minúsculas que devolvían el fallback siempre.
    texto.append(f"DENSITY_RADIUS: {getattr(model, 'density_radius', 3)} - Radio para cálculo de densidad (celdas)")
    texto.append(
        f"density_threshold: {getattr(model, 'density_threshold', 0.25)} - Umbral máximo saludable de densidad (agentes/celda)")
    texto.append(
        f"DENSITY_PENALTY_SECURITY_MAX: {getattr(model, 'DENSITY_PENALTY_SECURITY_MAX', 30.0)} - Penalización máxima por densidad alta en Security")
    texto.append(
        f"DENSITY_PENALTY_SOCIAL_MAX: {getattr(model, 'DENSITY_PENALTY_SOCIAL_MAX', 20.0)} - Penalización máxima por densidad alta en Social")
    texto.append(
        f"DENSITY_SPEED_REDUCTION_MAX: {getattr(model, 'DENSITY_SPEED_REDUCTION_MAX', 0.4)} - Factor de reducción de velocidad en áreas densas")

    texto.append("=" * 120)
    return "\n".join(texto)

# ======================================================================
# 3. FUNCIONES DE SIMULACIÓN OPTIMIZADAS - MODIFICADAS
# ======================================================================

def run_simulation_optimizada(sim_id, sim_start_time, num_steps=1000,
                              variable_independiente_nombre=None, variable_independiente_valor=None,
                              periodo_reporte=1000,
                              **params_personalizados):
    """
    Ejecuta una simulación optimizada del modelo Maslow con sistema de referencia fija.

    🆕 MODIFICACIÓN 2026-02-19: AÑADIR ENCABEZADO COMPLETO DE PARÁMETROS
    CAMBIO: Se añade llamada a _formatear_parametros_como_texto() para mostrar
            todos los parámetros con descripciones al inicio de cada simulación
            tanto en pantalla como en archivos.
    """
    # Obtener normalizacion_tipo de params_personalizados si existe
    # 20260803: el fallback estaba hardcodeado en "promedios" aquí, DUPLICANDO
    # (y contradiciendo) el default de DEFAULT_PARAMS — cuando ese default se
    # cambió a "percentiles" (ver changelog, sección normalizacion_tipo),
    # cualquier corrida que no pasara normalizacion_tipo explícitamente seguía
    # cayendo en "promedios" de todos modos, silenciosamente. Corregido para
    # que el fallback real sea DEFAULT_PARAMS, no un segundo valor propio.
    normalizacion_tipo = params_personalizados.get("normalizacion_tipo", DEFAULT_PARAMS["normalizacion_tipo"])

    # Actualizar parámetros con el tipo de normalización seleccionado
    params_actualizados = DEFAULT_PARAMS.copy()
    params_actualizados["normalizacion_tipo"] = normalizacion_tipo

    # CORRECCIÓN: Asegurar que MaxCrias esté en params_actualizados con valor 0
    if "MaxCrias" not in params_actualizados:
        params_actualizados["MaxCrias"] = 0

    # Aplicar parámetros personalizados adicionales
    params_actualizados.update(params_personalizados)

    # Si no se proporcionó edad_objetivo en params_personalizados, usar el valor por defecto
    if "edad_objetivo" not in params_actualizados:
        params_actualizados["edad_objetivo"] = DEFAULT_PARAMS["edad_objetivo"]

    # Crear modelo
    # ======================================================================
    # 20260716 FIX-A3: inyectar sim_start_time y sim_id_actual ANTES de que
    # el constructor ejecute initialize_agents(). Sin esto, las amistades
    # iniciales se escribían con el timestamp propio del modelo (ver FIX-A1).
    # ======================================================================
    params_actualizados['sim_start_time'] = sim_start_time
    params_actualizados['sim_id_actual'] = sim_id
    model = MaslowModel(**params_actualizados)
    model.sim_start_time = sim_start_time
    model.sim_id_actual = sim_id
    # 20260716 FIX-D: fijar _max_steps_configurado con el MAX_TICKS efectivo
    # ANTES del bloque de display (línea ~6360). Antes se asignaba num_steps
    # (10_000_000) y solo se corregía en la línea ~6478, ya impreso el bloque:
    # la consola mostraba "MAX_TICKS: 10000000" en corridas topadas en 2000.
    model._max_steps_configurado = params_actualizados.get(
        "MAX_TICKS", DEFAULT_PARAMS.get("MAX_TICKS", 10000))

    # 🆕 ESTABLECER VARIABLE INDEPENDIENTE EN EL MODELO
    if variable_independiente_nombre:
        model.variable_independiente_nombre = variable_independiente_nombre
    if variable_independiente_valor is not None:
        model.variable_independiente_valor = variable_independiente_valor

    # ======================================================================
    # 🆕 202602171900 - BLOQUE 1 DE 3: INICIALIZAR CSV DE TABLA EN TIEMPO REAL
    archivo_tabla_rt = inicializar_csv_tabla_tiempo_real(sim_id, sim_start_time)
    # ======================================================================

    # OPTIMIZACIÓN FASE 1: Inicializar buffer de I/O en RAM para esta simulación
    # ======================================================================
    # 20260716 FIX-A4: NO reinicializar. El buffer ya se creó en el constructor
    # (FIX-A2) y a estas alturas contiene las relaciones de inicialización
    # (familia y amistades iniciales, tick 0). Reasignar {} aquí las borraba.
    # ======================================================================
    if not hasattr(model, '_io_buf'):
        model._io_buf = {}

    # ======================================================================
    # 🆕 MODIFICACIÓN 2026-02-19: MOSTRAR ENCABEZADO COMPLETO DE PARÁMETROS
    # ======================================================================
    # Mostrar en pantalla
    print(_formatear_parametros_como_texto(model))

    # Guardar en archivo de parámetros — OPTIMIZACIÓN FASE 2: archivo por-simulación
    archivo_parametros = f"parametros_simulacion_S{sim_id:04d}_{sim_start_time}.csv"
    _enc_params = "Simulacion_ID,Parametro,Valor,Descripcion"
    def _reg_param(nombre, valor, desc):
        _buf_fila(model, archivo_parametros, _enc_params,
                  f"{sim_id},{nombre},{valor},{desc}")

    # Registrar cada parámetro vía buffer
    _reg_param("N_AGENTS",                  model.num_agents,                                  "Número inicial de agentes")
    _reg_param("EsperanzaVida",             model.EsperanzaVida,                               "Vida promedio inicial en años")
    _reg_param("SDVida",                    model.SDVida,                                      "Desviación estándar de la vida promedio")
    _reg_param("Natalidad",                 model.Natalidad,                                   "Tasa de natalidad por 1000 habitantes")
    _reg_param("MaxCrias",                  model.MaxCrias,                                    "Número máximo de crías por agente (0=ilimitado)")
    _reg_param("MuerteNormal",              model.MuerteNormal,                                "Usar distribución normal para muertes")
    _reg_param("MuerteProb",                model.MuerteProb,                                  "Usar probabilidad dinámica para muertes")
    _reg_param("ConcentratedStart",         model.ConcentratedStart,                           "Agentes concentrados al inicio")
    _reg_param("ConcentratedResources",     model.ConcentratedResources,                       "Recursos concentrados")
    _reg_param("GenerateGraphs",            model.GenerateGraphs,                              "Generar gráficos")
    _reg_param("NeedsGrowthFactor",         model.NeedsGrowthFactor,                           "Factor de crecimiento de necesidades")
    _reg_param("vision",                    model.vision_radius,                               "Radio de visión de los agentes")
    _reg_param("GridSize",                  model.grid.width,                                  "Tamaño de la cuadrícula (NxN)")
    _reg_param("RecursosNoRenovables",      model.RecursosNoRenovables,                        "Total de recursos no renovables")
    _reg_param("ProbabilidadReproduccion",  model.ProbabilidadReproduccion,                    "Usar probabilidad para reproducción")
    _reg_param("KillSwitch",                model.KillSwitch,                                  "Activar robo total de energía")
    _reg_param("UMBRAL_INTERACCIONES",      getattr(model, 'umbral_interacciones', 5),         "Umbral mínimo de interacciones")
    _reg_param("SocialBoost",               getattr(model, 'social_boost', 20),                "Boost social para interacciones")
    _reg_param("disminucion",               model.disminucion,                                 "Tasa de disminución de recursos por tick")
    _reg_param("energiaminima",             model.energiaminima,                               "Energía mínima para supervivencia")
    _reg_param("ReproduccionSexual",        model.ReproduccionSexual,                          "Reproducción sexual (requiere pareja)")
    _reg_param("prob_ruleta",               model.prob_ruleta,                                 "Probabilidad de muerte por ruleta rusa")
    _reg_param("LIMIT_BY_MAX_TICKS",        model.LIMIT_BY_MAX_TICKS,                          "Limitar por número máximo de ticks")
    _reg_param("DATA_COLLECTION_INTERVAL",  model.data_collection_interval,                   "Intervalo de recolección de datos")
    _reg_param("GLOBAL_AVERAGES_INTERVAL",  model.global_averages_interval,                   "Intervalo para promedios globales")
    _reg_param("PARTIAL_SAVE_INTERVAL",     model.partial_save_interval,                      "Intervalo de guardado parcial")
    _reg_param("MAX_CONTACTOS",             getattr(model, 'max_contactos', 100),              "Máximo número de contactos por agente")
    _reg_param("UMBRAL_AMISTAD_NETLOGO",    getattr(model, 'umbral_amistad_netlogo', 30),      "Umbral NetLogo original (superado por UMBRAL_AMISTAD_TIPO)")
    # 20260716 FIX-M9: registrar los parámetros del umbral de amistad emergente.
    _reg_param("UMBRAL_AMISTAD_TIPO",       getattr(model, 'umbral_amistad_tipo', 'percentil'),  "Umbral de amistad: percentil (emergente) o fijo")
    _reg_param("UMBRAL_AMISTAD_PERCENTIL",  getattr(model, 'umbral_amistad_percentil', 90),      "Percentil P sobre la distribución poblacional de frecuencias de contacto")
    _reg_param("UMBRAL_AMISTAD_MINIMO",     getattr(model, 'umbral_amistad_minimo', 2),          "Piso del umbral emergente de amistad")
    # 20260717 FIX-P12/Q6: registrar los parámetros de olvido de amistades.
    _reg_param("AMISTAD_MEDIDA",            getattr(model, 'amistad_medida', 'valor'),           "Qué se mide para la amistad: valor (Social + Estima neto recibido) / contactos (frecuencia en la ventana)")
    _reg_param("AMISTAD_OLVIDO_TIPO",       getattr(model, 'amistad_olvido_tipo', 'percentil'),  "Criterio de olvido: percentil / promedio / fijo / ninguno")
    _reg_param("AMISTAD_OLVIDO_PERCENTIL",  getattr(model, 'amistad_olvido_percentil', 10),      "Percentil bajo bajo el cual la amistad se disuelve")
    _reg_param("AMISTAD_OLVIDO_TICKS",      getattr(model, 'amistad_olvido_ticks', 365),         "Ticks sin reencuentro (sólo si AMISTAD_OLVIDO_TIPO = fijo)")
    # 20260717 FIX-R9: registrar los parámetros del cupo Dunbar.
    _reg_param("CUPO_AMISTAD_ACTIVO",       getattr(model, 'cupo_amistad_activo', True),         "Activa el tope de amigos por agente (Dunbar emergente)")
    _reg_param("CUPO_AMISTAD_DECILES",      getattr(model, 'cupo_amistad_deciles', 10),          "Tramos por nivel de contactos para derivar el cupo")
    _reg_param("AMISTAD_GRACIA_TICKS",      getattr(model, 'amistad_gracia_ticks', 90),          "Piso del periodo de gracia inicial")
    _reg_param("AMISTAD_GRACIA_FRAC",       getattr(model, 'amistad_gracia_frac', 0.10),         "Fracción de MAX_TICKS para el periodo de gracia (se toma el mayor)")
    _reg_param("CUPO_RECORTE_POR_CICLO",    getattr(model, 'cupo_recorte_por_ciclo', 1),         "Amigos recortados por ciclo al exceder el cupo (recorte gradual)")
    _reg_param("ESCALA_CONSUMO_PIRAMIDE",   getattr(model, 'escala_consumo_piramide', 10.0),    "Escala del consumo de Seguridad Social y Estima: 10 = proporcion 5:4:3:2 de la piramide respecto de la Energia (0.18 en la linea base)")
    _reg_param("ESTIMA_DIAS_POR_CRUCE_UMBRAL", getattr(model, 'estima_dias_cruce', 30.0), "Valor FIJO de dias de metabolismo de estima (0.02 por dia) que suma la estima al cruzar un umbral; solo se usa si ESTIMA_BONO_ADAPTATIVO es False (0 apaga la regla)")
    _reg_param("ESTIMA_BONO_ADAPTATIVO", getattr(model, 'estima_bono_adaptativo', True), "Si True, el bono por cruce = agente-dias acumulados / cruces acumulados del GRUPO del agente (menores de 12 anos o adultos) x 0.02; mientras el grupo no tiene cruces previos se usa la cuenta conjunta")
    _reg_param("FACTOR_EMERGENTE", getattr(model, 'factor_emergente', True), "Un solo factor F emergente (ecuacion en diferencias) para el costo de la seguridad y la tecnologia; nivel tecnologico individual")
    _reg_param("REPOSICION_LOGISTICA", getattr(model, 'reposicion_logistica', True), "Reposicion logistica de los renovables con r0 = 4g/K y piso de 1 unidad; capacidad y reposicion constantes")
    _reg_param("PAQUETES_RENOVABLES", getattr(model, 'paquetes_renovables', False), "Paquetes k! de los renovables (retirados)")
    _reg_param("METABOLISMO_CRECE", getattr(model, 'metabolismo_crece', True), "El metabolismo de cada agente crece x(1+NeedsGrowthFactor) al cruzar hacia arriba cualquier umbral")
    _reg_param("REGLA_PARTO", model.regla_parto, "original o dote (lo que paga el progenitor es lo que recibe el hijo)")
    _reg_param("TECNOLOGIA_AGENTE_FIJA", model.tecnologia_agente_fija, "True = nadie adopta tecnologia y T = 1 siempre")
    _reg_param("TAU_PARCHES_FIJO", model.tau_parches_fijo, "True = tau de los parches no renovables se queda en 1 (y por tanto T = 1)")
    _reg_param("VELOCIDAD_MODO", model.velocidad_modo, "infancia = baja desde VELOCIDAD_EDAD_INICIO con NeedsGrowthFactor; vejez = desde los 65")
    _reg_param("VELOCIDAD_EDAD_INICIO", model.velocidad_edad_inicio_dias / 365, "Edad (anios) desde la que baja la velocidad en el modo infancia")
    _reg_param("RULETA_RUSA_ACTIVA", model.ruleta_rusa_activa, "Muerte extra diaria con prob_ruleta desde los 100 anios")
    _reg_param("REGALOS_MENORES_ACTIVOS", model.regalos_menores_activos, "Regalos de Energia y Seguridad a menores de 12 anios")
    _reg_param("PADRES_INICIALES_REGLA", getattr(model, 'padres_iniciales_regla', 'original'), "factible = padre de los fundadores menores con edad y diferencia de edad posibles; original = 1 o 2 hijos al azar")
    _reg_param("PADRES_INICIALES_EDAD", "-".join(str(x) for x in getattr(model, 'padres_iniciales_edad', (12, 55))), "Edad en anios de los fundadores que pueden ser padres (regla factible)")
    _reg_param("PADRES_INICIALES_DIF_MIN", getattr(model, 'padres_iniciales_dif_min', 0), "Anios minimos que el padre fundador le lleva al hijo (regla factible)")
    _reg_param("CASCADA_PARCHES_AL_FINAL", getattr(model, 'cascada_parches_al_final', False), "Menores: parches solo en el ultimo escalon, junto con los extranos")
    _reg_param("HERMANOS_RED_ESTIMA", getattr(model, 'hermanos_red_estima', False), "Sin efecto desde el 28 nov 2026: la Estima de un encuentro solo se da entre amigos")
    _reg_param("OTROS_FAMILIARES_RED", getattr(model, 'otros_familiares_red', False), "Abuelo, tios, primos, nietos y sobrinos cuentan en el termino de familia (desde el 28 nov 2026 ya no en la Estima)")
    _reg_param("HERENCIA_UMBRALES", getattr(model, 'herencia_umbrales', False), "True: el hijo copia al nacer los umbrales del progenitor; gradual: los adopta poco a poco hasta los 12 anos (w = edad/12); False: umbrales basicos")
    _reg_param("MUNDO_PLANO", getattr(model, 'mundo_plano', False), "Cuadricula plana en todo (sin bordes unidos); densidad junto al borde corregida por la parte de la ventana dentro del mundo")
    _reg_param("CASCADA_OTROS_FAMILIARES", getattr(model, 'cascada_otros_familiares', False), "Escalon de otros familiares (abuelo, tios, primos) entre hermanos y amigos en la cascada de menores")
    _reg_param("VINCULO_ACTIVO", model.vinculo_activo, "El parentesco y la amistad cambian transferencias y preferencia de destino")
    _reg_param("VINCULO_MODO", model.vinculo_modo, "emergente = por encuentros reales; parentesco = 0.2/0.175/0.15/0.1; ninguno = 0.1")
    _reg_param("VELOCIDAD_PISO", model.velocidad_piso, "Piso de la velocidad en el modo infancia (0 = sin piso)")
    _reg_param("TRANSMISION_TECNOLOGIA", "+".join(sorted(model.transmision_tecnologia)) or "ninguna", "Canales de transmision de tecnologia entre agentes")
    _reg_param("TECNOLOGIA_MODO", getattr(model, 'tecnologia_modo', 'tau'), "tau = factor tau por parche (tau*(1+gamma) al rellenar; gamma = X_nr / suma de umbrales de seguridad); F = factor global F")
    _reg_param("MOVIMIENTO_CRECE", getattr(model, 'movimiento_crece', True), "El costo de moverse usa el metabolismo de cada agente")
    _reg_param("ELECCION_COSTO_TOTAL", getattr(model, 'eleccion_costo_total', True), "Para Security el agente elige por unidades por energia total gastada")
    _reg_param("MERCADO_RECARGO", getattr(model, 'mercado_recargo', True), "Recargo de demanda mu = 1 + victorias/evaluaciones y costo de oportunidad del vendedor y del comprador")
    _reg_param("DESTINO_RENOVABLE_EXTRAIBLE", getattr(model, 'destino_renovable_extraible', True), "Un parche renovable es destino valido solo si tiene al menos 1 unidad entera por encima del piso (stock >= 2); False = stock > 0 (comportamiento anterior)")
    _reg_param("DENSIDAD_MODO", getattr(model, 'densidad_modo', 'relativo'), "Hacinamiento: relativo (radio 3 contra media + 1 DE de las celdas) o mismo_parche (regla de Sugarscape: un agente por celda; x = 1 - 1/n)")
    _reg_param("FORMULA_MENORES_BASICA", getattr(model, 'formula_menores_basica', True), "Menores de 12: la formula de muerte no usa Estima, amigos ni contactos con amigos")
    _reg_param("ANCLAJE_DEMOGRAFICO", getattr(model, 'anclaje_demografico', False), "True: motor anclado a datos humanos (calibrada); False: motor anterior (logistica /52, reproduccion simetrica)")
    _reg_param("TERMINO_MODO", getattr(model, 'termino_modo', 'log_piso'), "log_piso: log(max(1e-3, razon)); acotado: (r-1)/(r+1), de -1 a +1")
    _reg_param("PROTECCION_UMBRAL_PROPIO", getattr(model, 'proteccion_umbral_propio', False), "True: 4 terminos de proteccion satisfactor / umbral personal")
    _reg_param("LAPLACE_SATISFACTORES", getattr(model, 'laplace_satisfactores', False), "True: epsilon 1 en las razones de los satisfactores, (x+1)/(vara+1)")
    _reg_param("RAZON_LOCAL_ABSOLUTA", getattr(model, 'razon_local_absoluta', False), "global: Energia renovable del mundo / umbrales de todos; propio: Energia en 3x3 / umbral propio")
    _reg_param("ABUNDANCIA_LOCAL", getattr(model, 'abundancia_local', False), "True: termino de proteccion Energia renovable en 3x3 / umbrales de Energia de quienes viven ahi")
    _reg_param("CUIDADO_PADRES", getattr(model, 'cuidado_padres', False), "True: menor de 12 usa los terminos de umbral propio de sus padres vivos")
    _reg_param("PUNTO_NEUTRO_EDAD", getattr(model, 'punto_neutro_edad', False), "True: P = 2*max(0, sigma(D - mediana de D de vecinos de edad +-2) - 0.5)")
    _reg_param("DIVISION_SEMANAL_52", getattr(model, 'division_semanal_52', True), "True: probabilidad mapeada / 52 en el sorteo semanal; False: sin dividir")
    _reg_param("COETANEIDAD_MODO", getattr(model, 'coetaneidad_modo', None), "Vara: bandas_vecinas (comoda), promedio_vecinas, producto_vecinas; por omision segun el anclaje")
    _reg_param("MUERTE_PUNTO_CERO", getattr(model, 'muerte_punto_cero', 'logistica'), "logistica: P = 1/(1+e^-D); restar_mitad: P = max(0, logistica - 0.5); calibrada: P_semana = 1/(1+e^-(b*D - c)), sin /52")
    _reg_param("MUERTE_BASE_ANUAL", getattr(model, 'muerte_base_anual', 0.01), "Modo calibrada: probabilidad anual de morir con D = 0 (define c)")
    _reg_param("MUERTE_PENDIENTE_B", getattr(model, 'muerte_pendiente_b', 1.0), "Modo calibrada: pendiente b de la recta logit P = b*D - c")
    _reg_param("MUERTE_C", round(getattr(model, 'muerte_c', 0.0), 4), "Modo calibrada: c calculado de MUERTE_BASE_ANUAL (log-momios semanales)")
    _reg_param("REPRO_BASE_ANUAL", getattr(model, 'repro_base_anual', 0.0), "Modo calibrada: 0 = reproduccion simetrica con la muerte; >0 = probabilidad anual de reproducirse con D = 0")
    _reg_param("REPRO_C", getattr(model, 'repro_c', float('nan')), "Modo calibrada: ordenada al origen de la recta de reproduccion (logit semanal); dada o derivada")
    _reg_param("GESTACION_DIAS", getattr(model, 'gestacion_dias', 0), "Dias minimos entre dos partos del mismo agente (0 = sin gestacion)")
    _reg_param("COSTO_PARTO_EN_UMBRAL", getattr(model, 'costo_parto_en_umbral', False), "True: el costo diario del parto sube temporalmente los umbrales de la madre")
    _reg_param("COSTO_PARTO_REAL", getattr(model, 'costo_parto_real', False), "True: el excedente que no va a la dote se cobra diario como gestacion y lactancia")
    _reg_param("EXIGENCIA_CASCADA_MENORES", getattr(model, 'exigencia_cascada_menores', False), "True: el menor exige Energia y Seguridad a la cascada y el donador da lo que tenga")
    _reg_param("DEPENDENCIA_INFANTIL_ANIOS", (getattr(model, 'dependencia_infantil_dias', None) or 0) / 365 or None, "Edad de destete en anios: antes no usa parches. None: sin restriccion")
    _reg_param("UMBRAL_CRECE_PIB", getattr(model, 'umbral_crece_pib', False), "UMBRALES+PIB: la tasa del PIB per capita entra al crecimiento de los umbrales")
    _reg_param("METABOLISMO_CRECE_PIB", getattr(model, 'metabolismo_crece_pib', False), "True: el metabolismo crece x(1+tasa diaria del PIB per capita) por cruce de umbral")
    _reg_param("VELOCIDAD_TASA", getattr(model, 'velocidad_tasa', 1e-4), "Tasa diaria de baja de velocidad en el modo infancia (antes NeedsGrowthFactor)")
    _reg_param("TASA_OLVIDO", getattr(model, 'tasa_olvido', 1e-4), "Tasa diaria de desgaste de la memoria de intercambios (antes NeedsGrowthFactor)")
    _reg_param("GESTACION_REAL", getattr(model, 'gestacion_real', False), "True: sorteo = concepcion, nace tras la gestacion, costo exponencial en la lactancia")
    _reg_param("GESTACION_DOTE_APARTADA", getattr(model, 'gestacion_dote_apartada', False), "True: dote y costo se fijan al concebir; la dote se aparta de la madre y se entrega al nacer")
    _reg_param("MEMORIA_SIN_MUERTOS", getattr(model, 'memoria_sin_muertos', False), "True: el renglon de un muerto se borra de la memoria de todos los vivos")
    _reg_param("VALOR_DANO_COMPLETO", getattr(model, 'valor_dano_completo', False), "True: el valor neto anota el dano completo, sin recortarlo al piso 0 del satisfactor")
    _reg_param("VALOR_EN_ENERGIA", getattr(model, 'valor_en_energia', False), "True: Social x 0.06k y Estima x 0.04k antes de sumarse al valor neto")
    _reg_param("AMISTAD_CIERRE_POR_MUERTE", getattr(model, 'amistad_cierre_por_muerte', False), "True: la muerte cierra las amistades del muerto (examigo_muerte)")
    _reg_param("AMISTAD_SALE_VALOR_NEGATIVO", getattr(model, 'amistad_sale_valor_negativo', False), "True: un amigo con valor neto menor que 0 deja de serlo (examigo_valor_negativo)")
    _reg_param("REGISTRO_CUPO_SEMANAL", getattr(model, 'registro_cupo_semanal', False), "True: escribe cupo_semanal_S*.csv (cupo por decil, amigos, llenos, perdidas por cupo)")
    _reg_param("GESTACION_REAL_COLA", getattr(model, 'gestacion_real_cola', 0.01), "Pago del ultimo dia de lactancia / pago del dia del parto")
    _reg_param("REPRODUCCION_SIN_SORTEO", getattr(model, 'reproduccion_sin_sorteo', False), "True: tiene hijo quien tiene edad, pareja y dote, sin probabilidad (Sugarscape)")
    _reg_param("MONOANCLA_K", getattr(model, 'monoancla_k', None), "Rama monoanclada: muerte sigma(D - k), reproduccion sigma(D_repro - k). None: apagado")
    _reg_param("EDAD_MAXIMA_UNIFORME", getattr(model, 'edad_maxima_uniforme', None), "None: apagado; [a, b]: edad maxima uniforme en anios (Sugarscape 60-100)")
    _reg_param("PESO_FUNDADORES", getattr(model, 'peso_fundadores_modo', 'fijo'), "Peso de la vara de los fundadores en suma/promedio de varas: fijo o memoria_viva (fraccion de fundadores entre los vivos)")
    _reg_param("COHORTE_ANTERIOR_HISTORICA", getattr(model, 'cohorte_anterior_historica', False), "Vara de la generacion de los padres: lo que tenian a la edad del agente (True) o sus miembros vivos de esa edad hoy (False)")
    _reg_param("INFECUNDIDAD_POSPARTO_DIAS", getattr(model, 'infecundidad_posparto_dias', 0), "Dias de infertilidad por lactancia que se suman a la gestacion antes de volver al sorteo de reproduccion")
    _reg_param("DESTINO_ANTICIPA_CELDA", getattr(model, 'destino_anticipa_celda', False), "Al elegir destino el agente anticipa la extraccion cooperativa y el hacinamiento segun cuantos agentes hay hoy en esa celda")
    _reg_param("DENSIDAD_PENALIZA_SATISFACTORES", getattr(model, 'densidad_penaliza_satisfactores', True), "La penalizacion por hacinamiento resta de Security y Social (antes se escribia en un diccionario que solo leen los reportes)")
    _reg_param("DENSIDAD_UMBRAL_DINAMICO", getattr(model, 'densidad_umbral_dinamico', True), "Umbral de hacinamiento = media + 1 desviacion estandar de la densidad local de todos los parches (en vez del fijo density_threshold)")
    _reg_param("DENSIDAD_PENALIZACION_MULT", getattr(model, 'densidad_penalizacion_mult', 1.0), "Penalizacion maxima diaria por hacinamiento, en veces el consumo diario de Security y de Social del agente")
    _reg_param("RENOVABLE_POR_UNIDAD", getattr(model, 'renovable_por_unidad', True), "Renovables: se extraen solo las unidades necesarias para cubrir el deficit de energia (hasta energiaminima)")
    _reg_param("MERCADO_COSTO_LOCAL", getattr(model, 'mercado_costo_local', True), "Piso del precio de venta de seguridad = costo marginal de producir q unidades (las mas baratas del sistema); techo = lo que le cuesta al comprador extraerlas el mismo desde donde esta")
    _reg_param("RENOVABLES_FACTOR", getattr(model, 'renovables_factor', 1.0), "Multiplica el total inicial de renovables y la reposicion maxima g (r0 = 4g/K no cambia)")
    _reg_param("REPOSICION_RENOVABLE_G", getattr(model, 'g_renovable', 1.0), "g: reposicion maxima por tick de un renovable (unidades por parche por dia)")
    _reg_param("EXTRACCION_COOPERATIVA", getattr(model, 'extraccion_cooperativa', True), "Si True, lo que cada agente extrae de un parche se multiplica por el numero de agentes que extraen de ese parche el mismo dia, sin costo adicional (se liquida al final del dia)")
    _reg_param("ESCALA_RENOVABLES_POR_ERA", getattr(model, 'escala_renovables_por_era', 10.0), "Capacidad y reposición de los parches renovables se multiplican por esta base elevada a la era k (10 = 10^k)")
    # 20260721 FIX-W (interruptor de transmutación)
    _reg_param("TRANSMUTATION_SWITCH",      getattr(model, 'transmutation_switch', True),        "Transmutación (Security agente-a-agente): True=solo con no renov agotados; False=deshabilitada")
    # 20260804 (tarea 8, petición del usuario): ninguno de estos 7 parámetros
    # se registraba aquí ni en pantalla — cada réplica corría sin dejar
    # constancia de con qué configuración lo hizo. FLUSH_CADA_TICKS y
    # STOP_SIGNAL_FILE (FIX-X, 20260729) tampoco estaban registrados pese a
    # ser anteriores a esta sesión — no es un gap exclusivo de los
    # interruptores nuevos.
    _reg_param("FIX_Y_PROTECCION_ACTIVA",   getattr(model, 'fix_y_proteccion_activa', False),    "FIX-Y: protección de muerte activa (True) o apagada (False, default Tanda 1)")
    _reg_param("FACTOR_EDAD_CONSUMO", getattr(model, 'factor_edad_consumo', False), "Consumo diario de los 4 satisfactores y costo del paso multiplicados por el factor de edad (Schofield 1985, FAO/WHO/UNU 2004)")
    _reg_param("COSTO_MOVIMIENTO_VECTORIAL", getattr(model, 'costo_movimiento_vectorial', False), "Costo de movimiento sobre Security/Social/Esteem además de Energy (Tanda 1)")
    _reg_param("VECINDAD_INTERCAMBIO", getattr(model, 'vecindad_intercambio', 'moore'), "Vecindad para intercambiar con otra persona, contar como juntas y ser pareja: moore (8) / von_neumann (4) / moore2 (24)")
    _reg_param("HAZARD_DISPARO_MODO",       getattr(model, 'hazard_disparo_modo', 'directa'), "FIX-AC: disparo de muerte/reproducción — directa/determinista/acumulado/semanal")
    _reg_param("FIX_AD_REPRO_RESTRINGIDA_EDAD", getattr(model, 'fix_ad_repro_restringida_edad', False), "FIX-AD: sorteo de reproducción restringido a edad 12-55")
    _reg_param("FIX_AE_MORTALIDAD_LOGISTICA", getattr(model, 'fix_ae_mortalidad_logistica', False), "FIX-AE: mortalidad por logística sobre razones vs. semilla (en vez de ranking)")
    _reg_param("FIX_AF_REPRODUCCION_LOGISTICA", getattr(model, 'fix_af_reproduccion_logistica', False), "FIX-AF: reproducción por logística sobre razones vs. semilla (en vez de ranking)")
    _reg_param("FLUSH_CADA_TICKS",          getattr(model, 'flush_cada_ticks', 1000),            "FIX-X: cada cuántos ticks se vuelcan los buffers de I/O a disco (0=solo al final)")
    _reg_param("STOP_SIGNAL_FILE",          getattr(model, 'stop_signal_file', 'DETENER.txt'),   "FIX-X: nombre del archivo señal para detener la simulación limpiamente")
    _reg_param("normalizacion_tipo",        model.normalizacion_tipo,                          "Tipo de normalización (promedios/maximos/percentiles)")
    _reg_param("UMBRAL_MUERTES_KAPLAN_MEIER", getattr(model, 'UMBRAL_MUERTES_KAPLAN_MEIER', 15), "Umbral de muertes para Kaplan-Meier")
    _reg_param("edad_objetivo",             model.edad_objetivo,                               "Edad objetivo para promedio inicial (años)")
    _reg_param("DENSITY_RADIUS",            getattr(model, 'DENSITY_RADIUS', 3),               "Radio para cálculo de densidad (celdas)")
    _reg_param("density_threshold",         getattr(model, 'density_threshold', 0.25),         "Umbral máximo saludable de densidad (agentes/celda)")
    _reg_param("DENSITY_PENALTY_SECURITY_MAX", getattr(model, 'DENSITY_PENALTY_SECURITY_MAX', 30.0), "Penalización máxima por densidad alta en Security")
    _reg_param("DENSITY_PENALTY_SOCIAL_MAX",   getattr(model, 'DENSITY_PENALTY_SOCIAL_MAX', 20.0),   "Penalización máxima por densidad alta en Social")
    _reg_param("DENSITY_SPEED_REDUCTION_MAX",  getattr(model, 'DENSITY_SPEED_REDUCTION_MAX', 0.4),   "Factor de reducción de velocidad en áreas densas")
    # 20260710: Mostrar MAX_TICKS cuando LIMIT_BY_MAX_TICKS=True
    # ======================================================================
    # 20260716 FIX-C: registrar el MAX_TICKS EFECTIVO, no num_steps.
    # ----------------------------------------------------------------------
    # MOTIVO: _reg_param recibía num_steps, que main() pasa como 10_000_000
    #   (valor centinela). El CSV parametros_simulacion_* quedaba con
    #   MAX_TICKS=10000000 aunque la corrida realmente parara en otro valor.
    #   Verificado 20260715: corrida topada en 2000 registró 10000000.
    #   Consecuencia: el CSV de parámetros NO es fuente válida de MAX_TICKS en
    #   ninguna corrida previa al 20260716.
    # CAMBIO: se registra params_actualizados["MAX_TICKS"] (mismo valor que
    #   alimenta max_steps en la línea de FIX-D) y se añade el efectivo.
    # ======================================================================
    _max_ticks_efectivo = params_actualizados.get("MAX_TICKS", DEFAULT_PARAMS.get("MAX_TICKS", 10000))
    if getattr(model, 'LIMIT_BY_MAX_TICKS', False):
        _reg_param("MAX_TICKS",             _max_ticks_efectivo,     "Número máximo de ticks antes de terminar la simulación")
    else:
        _reg_param("MAX_TICKS",             "N/A (sin límite)",      "LIMIT_BY_MAX_TICKS=False: la simulación corre hasta extinción")

    # ======================================================================
    # 🆕 MODIFICACIÓN: REORDENAR MENSAJES DE INICIO - MOSTRAR ANTES DE LA TABLA
    # ======================================================================

    # Reporte de inicio - AGREGAR INFO SOBRE INTERVALOS
    print(f"\n{'=' * 120}")
    print(f"🚀 INICIANDO SIMULACIÓN {sim_id} - SISTEMA DE REFERENCIA FIJA")
    print(f"{'=' * 120}")
    print(f"| SIM {sim_id} | INICIO | Población inicial = {model.num_agents} | Normalización = {normalizacion_tipo}")
    print(f"| SIM {sim_id} | INICIO | Edad objetivo = {model.edad_objetivo} años")
    print(f"| SIM {sim_id} | INICIO | Edad promedio inicial = {model.edad_promedio_inicial / 365:.6f} años")

    # 🆕 REPORTAR SISTEMA DE REFERENCIA
    print(f"| SIM {sim_id} | INICIO | Sistema de referencia: REFERENCIA FIJA (P75 congelado)")

    if hasattr(model, 'cohortes_referencia'):
        p75 = model.cohortes_referencia['percentiles']['p75'] / 365
        p25 = model.cohortes_referencia['percentiles']['p25'] / 365
        p50 = model.cohortes_referencia['percentiles']['p50'] / 365
        print(f"| SIM {sim_id} | INICIO | Referencia fija: P25={p25:.1f} años, P50={p50:.1f} años, P75={p75:.1f} años")

        # Reportar cohortes de referencia
        cohorte_0_14 = len(model.cohortes_referencia['cohortes_etarias']['0_14'])
        cohorte_15_64 = len(model.cohortes_referencia['cohortes_etarias']['15_64'])
        cohorte_65_plus = len(model.cohortes_referencia['cohortes_etarias']['65_plus'])
        print(
            f"| SIM {sim_id} | INICIO | Cohortes referencia: 0-14={cohorte_0_14}, 15-64={cohorte_15_64}, 65+={cohorte_65_plus}")

    # NUEVO: Informar sobre intervalos de registro
    print(f"| SIM {sim_id} | INICIO | Intervalo registro datos: cada {model.data_collection_interval} ticks")
    print(f"| SIM {sim_id} | INICIO | Intervalo registro probabilidades: cada {model.data_collection_interval} ticks")

    # ======================================================================
    # 🆕 MODIFICACIÓN: MOSTRAR EL PERIODO DE REPORTE CORRECTO
    # ======================================================================
    # CORRECCIÓN: Mostrar la variable periodo_reporte que fue pasada como parámetro
    print(f"| SIM {sim_id} | INICIO | Periodo de reporte: cada {periodo_reporte} ticks")

    # Reportar Trucks y wrench (cambiado de Persons)
    print(f"| SIM {sim_id} | INICIO | Total Trucks inicial = {model.total_trucks}")
    print(f"| SIM {sim_id} | INICIO | Total wrench inicial = {model.total_wrench}")  # CAMBIADO

    # 🆕 REPORTAR RECURSOS INICIALES
    recursos_renovables_inicial = sum(model.recursos_renovables.values())
    recursos_no_renovables_inicial = sum(model.recursos_no_renovables.values())
    print(
        f"| SIM {sim_id} | INICIO | Recursos iniciales: Renovables = {recursos_renovables_inicial:.0f}, No Renovables = {recursos_no_renovables_inicial:.0f}")

    # 🆕 REPORTAR PARÁMETROS DE DENSIDAD
    density_radius = params_actualizados.get("DENSITY_RADIUS", 3)
    density_threshold = params_actualizados.get("density_threshold", 0.25)
    print(
        f"| SIM {sim_id} | INICIO | Parámetros de densidad: Radio={density_radius}, Umbral={density_threshold:.3f} agentes/celda")

    # Reportar variable independiente si existe
    if variable_independiente_nombre:
        print(
            f"| SIM {sim_id} | INICIO | Variable independiente: {variable_independiente_nombre} = {variable_independiente_valor}")

    print(f"{'=' * 120}\n")

    # ======================================================================
    # 20260710: Encabezado único de tabla (sin título por simulación)
    # Se añade columna "Sim" al inicio para identificar cada fila.
    # ======================================================================
    print("\n" + "=" * 260)
    print(
        f"{'Sim':>4} | {'Tick':>8} | {'Población':>10} | {'Muertes':>8} | {'Nacimientos':>12} | {'Sistema':>10} | {'Edad Prom':>10} | {'Edad Máx':>10} | "
        f"{'Trucks':>7} | {'Wrench':>7} | {'Gini':>6} | {'CV':>6} | {'Densidad':>9} | {'PenSec':>7} | {'PenSoc':>7} | "
        f"{'P(muerte)':>10} | {'P(repro)':>10} | {'Renov':>8} | {'No Renov':>9} | {'Ref P75':>8} | {'Desv Edad':>10} | "
        # 20260719 FIX-S3: totales de necesidades de la población
        f"{'Tot Energy':>11} | {'Tot Secur':>13} | {'Tot Social':>13} | {'Tot Esteem':>13}")
    print("-" * 320)

    limit_by_ticks = model.LIMIT_BY_MAX_TICKS
    # 20260711 FIX: usar MAX_TICKS de params (configurable) en lugar del num_steps hardcoded
    max_ticks_cfg = params_actualizados.get("MAX_TICKS", DEFAULT_PARAMS.get("MAX_TICKS", 10000))
    max_steps = max_ticks_cfg if limit_by_ticks else 1_000_000_000
    model._max_steps_configurado = max_ticks_cfg  # para display en bloque de parámetros

    # ======================================================================
    # 🆕 MODIFICACIÓN 3: MOSTRAR TICK 0 AL INICIO - ACTUALIZADO PARA REFERENCIA FIJA
    # ======================================================================
    # Mostrar reporte para el tick 0 (estado inicial)
    current_population = len(model.get_agentes_vivos())
    muertes_acumuladas = len(model.muertes_edad_acumuladas)
    sistema_referencia = "REF_FIJA" if hasattr(model, 'cohortes_referencia') else "ANTIGUO"
    nacimientos_acumulados = 0  # Al inicio no hay nacimientos

    # Calcular estadísticas iniciales
    agentes_vivos = model.get_agentes_vivos()

    # ======================================================================
    # 🆕 CORRECCIÓN: 2026-02-01 - FUNCIÓN PARA CALCULAR PROBABILIDADES CON SEGURIDAD
    # ======================================================================
    def calcular_probabilidades_promedio_seguro(agentes):
        """Calcula promedios de probabilidades de forma segura."""
        if not agentes:
            return 0.0, 0.0

        prob_muerte_list = []
        prob_repro_list = []

        for agente in agentes:
            # Usar getattr con valor por defecto 0.0 para evitar AttributeError
            prob_muerte = getattr(agente, 'probabilidad_muerte_actual', 0.0)
            prob_repro = getattr(agente, 'probabilidad_reproduccion_actual', 0.0)

            prob_muerte_list.append(prob_muerte)
            prob_repro_list.append(prob_repro)

        prob_muerte_prom = calcular_media(prob_muerte_list) if prob_muerte_list else 0.0
        prob_repro_prom = calcular_media(prob_repro_list) if prob_repro_list else 0.0

        return prob_muerte_prom, prob_repro_prom

    if agentes_vivos:
        # Calcular la edad promedio en días y convertir a años
        edad_promedio_dias = calcular_media([a.age for a in agentes_vivos])
        edad_promedio = edad_promedio_dias / 365.0
        edad_maxima = max([a.age for a in agentes_vivos]) / 365.0

        # 🆕 CORRECCIÓN: Usar función segura para calcular probabilidades
        prob_muerte_prom, prob_repro_prom = calcular_probabilidades_promedio_seguro(agentes_vivos)
    else:
        edad_promedio = 0.0
        edad_maxima = 0.0
        prob_muerte_prom = 0.0
        prob_repro_prom = 0.0

    # 🆕 OBTENER REFERENCIA P75
    referencia_p75 = 0.0
    if hasattr(model, 'cohortes_referencia') and 'percentiles' in model.cohortes_referencia:
        referencia_p75 = model.cohortes_referencia['percentiles']['p75'] / 365

    # 🆕 CALCULAR DESVIACIÓN DE EDAD VS REFERENCIA
    desviacion_edad = edad_promedio - referencia_p75 if referencia_p75 > 0 else 0.0

    # Calcular métricas adicionales para tick 0
    gini_actual = model.gini_material_historico[-1][1] if model.gini_material_historico else 0
    cv_actual = model.cv_relacional_historico[-1][1] if model.cv_relacional_historico else 0
    densidad_promedio = model.densidad_promedio_global if hasattr(model, 'densidad_promedio_global') else 0.0
    penalizacion_security = model.penalizacion_security_promedio if hasattr(model,
                                                                            'penalizacion_security_promedio') else 0.0
    penalizacion_social = model.penalizacion_social_promedio if hasattr(model,
                                                                        'penalizacion_social_promedio') else 0.0

    # Recursos actuales
    recursos_renovables = sum(model.recursos_renovables.values())
    recursos_no_renovables = sum(model.recursos_no_renovables.values())

    # Mostrar tick 0
    print(f"{sim_id:>4} | {0:>8} | {current_population:>10} | {muertes_acumuladas:>8} | {nacimientos_acumulados:>12} | "
          f"{sistema_referencia:>10} | {edad_promedio:>10.1f} | {edad_maxima:>10.1f} | "
          f"{model.total_trucks:>7} | {model.total_wrench:>7} | {gini_actual:>6.3f} | {cv_actual:>6.3f} | "
          f"{densidad_promedio:>9.3f} | {penalizacion_security:>7.1f} | {penalizacion_social:>7.1f} | "
          f"{prob_muerte_prom:>10.6f} | {prob_repro_prom:>10.6f} | "
          f"{recursos_renovables:>8.0f} | {recursos_no_renovables:>9.0f} | "
          f"{referencia_p75:>8.1f} | {desviacion_edad:>+10.2f}")

    # ======================================================================
    # 🆕 202602171900 - BLOQUE 2 DE 3: REGISTRAR FILA DEL TICK 0 EN CSV
    registrar_fila_tabla_tiempo_real(
        archivo=archivo_tabla_rt,
        sim_id=sim_id,
        sim_start_time=sim_start_time,
        step=0,
        current_population=current_population,
        muertes_acumuladas=muertes_acumuladas,
        nacimientos_acumulados=nacimientos_acumulados,
        sistema_referencia=sistema_referencia,
        edad_promedio=edad_promedio,
        edad_maxima=edad_maxima,
        total_trucks=model.total_trucks,
        total_wrench=model.total_wrench,
        gini_actual=gini_actual,
        cv_actual=cv_actual,
        densidad_promedio=densidad_promedio,
        penalizacion_security=penalizacion_security,
        penalizacion_social=penalizacion_social,
        prob_muerte_prom=prob_muerte_prom,
        prob_repro_prom=prob_repro_prom,
        recursos_renovables=recursos_renovables,
        recursos_no_renovables=recursos_no_renovables,
        referencia_p75=referencia_p75,
        desviacion_edad=desviacion_edad
    )
    # ======================================================================

    # Bucle principal de simulación
    for step in range(1, max_steps + 1):
        if not model.running:
            print(f"\n⚠️  SIMULACIÓN {sim_id} DETENIDA en tick {step - 1} - No quedan agentes vivos")
            break

        model.step()

        # ======================================================================
        # 20260729 FIX-X (volcado periódico y paro por archivo señal)
        # ----------------------------------------------------------------------
        # 1) Volcado periódico: cada FLUSH_CADA_TICKS ticks se escriben a disco
        #    las filas acumuladas en RAM. Así, un reinicio del equipo o un corte
        #    de energía solo cuesta el tramo posterior al último volcado.
        # 2) Paro por señal: si aparece el archivo STOP_SIGNAL_FILE en el
        #    directorio de trabajo, se vuelca todo y se termina la simulación de
        #    forma limpia (alternativa segura a Ctrl+C, que perdía el buffer).
        # ======================================================================
        _flush_cada = getattr(model, 'flush_cada_ticks', 0) or 0
        if _flush_cada > 0 and step % _flush_cada == 0:
            try:
                flush_io_buffers(model, verbose=False)
            except Exception as _e_fp:
                print(f"⚠️  Error en volcado periódico (sim {sim_id}, tick {step}): {_e_fp}")

        _senal = getattr(model, 'stop_signal_file', None)
        if _senal and step % 50 == 0 and os.path.exists(_senal):
            print(f"\n⏹️  SEÑAL DE PARO detectada ('{_senal}') en tick {step} "
                  f"— volcando datos y terminando simulación {sim_id} limpiamente.")
            try:
                flush_io_buffers(model, verbose=True)
            except Exception as _e_fs:
                print(f"⚠️  Error al volcar por señal de paro: {_e_fs}")
            break

        # ======================================================================
        # 🆕 MODIFICACIÓN: REPORTE PERIÓDICO CON NUEVAS MÉTRICAS DE REFERENCIA FIJA
        # ======================================================================
        if step % periodo_reporte == 0:
            current_population = len(model.get_agentes_vivos())
            muertes_acumuladas = len(model.muertes_edad_acumuladas)
            sistema_referencia = "REF_FIJA" if hasattr(model, 'cohortes_referencia') else "ANTIGUO"

            # 🆕 CONTAR NACIMIENTOS DESDE INICIO
            nacimientos_acumulados = model.num_crias_actual

            # Calcular estadísticas actuales
            agentes_vivos = model.get_agentes_vivos()
            if agentes_vivos:
                edad_promedio_dias = calcular_media([a.age for a in agentes_vivos])
                edad_promedio = edad_promedio_dias / 365.0
                edad_maxima = max([a.age for a in agentes_vivos]) / 365.0

                # 🆕 CORRECCIÓN: Usar función segura para calcular probabilidades
                prob_muerte_prom, prob_repro_prom = calcular_probabilidades_promedio_seguro(agentes_vivos)
            else:
                edad_promedio = 0.0
                edad_maxima = 0.0
                prob_muerte_prom = 0.0
                prob_repro_prom = 0.0

            # 🆕 OBTENER REFERENCIA P75 (siempre la misma)
            referencia_p75 = 0.0
            if hasattr(model, 'cohortes_referencia') and 'percentiles' in model.cohortes_referencia:
                referencia_p75 = model.cohortes_referencia['percentiles']['p75'] / 365

            # 🆕 CALCULAR DESVIACIÓN DE EDAD VS REFERENCIA
            desviacion_edad = edad_promedio - referencia_p75 if referencia_p75 > 0 else 0.0

            # Métricas de desigualdad
            gini_actual = model.gini_material_historico[-1][1] if model.gini_material_historico else 0
            cv_actual = model.cv_relacional_historico[-1][1] if model.cv_relacional_historico else 0

            # Métricas de densidad
            densidad_promedio = model.densidad_promedio_global if hasattr(model, 'densidad_promedio_global') else 0.0
            penalizacion_security = model.penalizacion_security_promedio if hasattr(model,
                                                                                    'penalizacion_security_promedio') else 0.0
            penalizacion_social = model.penalizacion_social_promedio if hasattr(model,
                                                                                'penalizacion_social_promedio') else 0.0

            # Recursos actuales
            recursos_renovables = sum(model.recursos_renovables.values())
            recursos_no_renovables = sum(model.recursos_no_renovables.values())

            # 🆕 ESTADÍSTICAS ADICIONALES PARA DIAGNÓSTICO
            agentes_mayores_65 = sum(1 for a in agentes_vivos if a.age >= 65 * 365) if agentes_vivos else 0

            # ======================================================================
            # 🆕 CORRECCIÓN: 2026-02-01 - CALCULAR VELOCIDAD REDUCIDA CON SEGURIDAD
            # ======================================================================
            agentes_velocidad_reducida = 0
            hazard_muerte_prom = 0.0
            hazard_repro_prom = 0.0

            if agentes_vivos:
                # Calcular agentes con velocidad reducida
                for a in agentes_vivos:
                    if hasattr(a, '_report_velocidad_ajustada'):
                        try:
                            velocidad = a._report_velocidad_ajustada()
                            if velocidad < 1.0:
                                agentes_velocidad_reducida += 1
                        except:
                            pass

                # Calcular hazards promedio
                hazard_muerte_list = [getattr(a, 'riesgo_acumulado_muerte', 0.0) for a in agentes_vivos]
                hazard_repro_list = [getattr(a, 'presion_acumulada_reproduccion', 0.0) for a in agentes_vivos]
                hazard_muerte_prom = calcular_media(hazard_muerte_list) if hazard_muerte_list else 0.0
                hazard_repro_prom = calcular_media(hazard_repro_list) if hazard_repro_list else 0.0

            # ==================================================================
            # 20260719 FIX-S3: totales agregados de necesidades de la población.
            # Suma sobre todos los agentes vivos de Energy (recursos), Security,
            # Social y Esteem. Permite verificar en vivo si la población está
            # acumulando o agotando cada necesidad (diagnóstico del no-consumo de
            # no renovables).
            # ==================================================================
            tot_energy = sum(getattr(a, 'recursos', 0.0) for a in agentes_vivos)
            tot_security = sum(a.satisfactores.get("Security", 0.0) for a in agentes_vivos)
            tot_social = sum(a.satisfactores.get("Social", 0.0) for a in agentes_vivos)
            tot_esteem = sum(a.satisfactores.get("Esteem", 0.0) for a in agentes_vivos)

            # Mostrar línea de reporte con columna Sim
            print(f"{sim_id:>4} | {step:>8} | {current_population:>10} | {muertes_acumuladas:>8} | {nacimientos_acumulados:>12} | "
                  f"{sistema_referencia:>10} | {edad_promedio:>10.1f} | {edad_maxima:>10.1f} | "
                  f"{model.total_trucks:>7} | {model.total_wrench:>7} | {gini_actual:>6.3f} | {cv_actual:>6.3f} | "
                  f"{densidad_promedio:>9.3f} | {penalizacion_security:>7.1f} | {penalizacion_social:>7.1f} | "
                  f"{prob_muerte_prom:>10.6f} | {prob_repro_prom:>10.6f} | "
                  f"{recursos_renovables:>8.0f} | {recursos_no_renovables:>9.0f} | "
                  f"{referencia_p75:>8.1f} | {desviacion_edad:>+10.2f} | "
                  # 20260719 FIX-S3: totales de necesidades de la población
                  f"E:{tot_energy:>9.0f} | Sec:{tot_security:>9.0f} | Soc:{tot_social:>9.0f} | Est:{tot_esteem:>9.0f}")

            # ==================================================================
            # 🆕 202602171900 - BLOQUE 3 DE 3: REGISTRAR FILA PERIÓDICA EN CSV
            registrar_fila_tabla_tiempo_real(
                archivo=archivo_tabla_rt,
                sim_id=sim_id,
                sim_start_time=sim_start_time,
                step=step,
                current_population=current_population,
                muertes_acumuladas=muertes_acumuladas,
                nacimientos_acumulados=nacimientos_acumulados,
                sistema_referencia=sistema_referencia,
                edad_promedio=edad_promedio,
                edad_maxima=edad_maxima,
                total_trucks=model.total_trucks,
                total_wrench=model.total_wrench,
                gini_actual=gini_actual,
                cv_actual=cv_actual,
                densidad_promedio=densidad_promedio,
                penalizacion_security=penalizacion_security,
                penalizacion_social=penalizacion_social,
                prob_muerte_prom=prob_muerte_prom,
                prob_repro_prom=prob_repro_prom,
                recursos_renovables=recursos_renovables,
                recursos_no_renovables=recursos_no_renovables,
                referencia_p75=referencia_p75,
                desviacion_edad=desviacion_edad,
                # 20260719 FIX-S4: totales de necesidades
                total_energy=tot_energy,
                total_security=tot_security,
                total_social=tot_social,
                total_esteem=tot_esteem
            )
            # ==================================================================

        # ======================================================================
        # 🆕 MODIFICACIÓN II: ELIMINAR GUARDADO PARCIAL DE CHECKPOINT
        # ======================================================================
        # Ya no se guardan archivos checkpoint_sim1_tick2000_*.csv
        # ======================================================================

    # ======================================================================
    # 🆕 MODIFICACIÓN: REPORTE FINAL MEJORADO
    # ======================================================================
    if model.schedule.steps >= max_steps and model.running:
        print(f"\n{'=' * 120}")
        print(f"🏁 SIMULACIÓN {sim_id} COMPLETADA - Límite de {max_steps} ticks alcanzado")
        print(f"{'=' * 120}")
    elif not model.running:
        print(f"\n{'=' * 120}")
        print(f"⏹️  SIMULACIÓN {sim_id} FINALIZADA ANTES DE TIEMPO - Sin agentes vivos")
        print(f"{'=' * 120}")

    # Guardar resultados finales (sin archivos individuales según requerimiento II)
    guardar_resultados_finales_optimizado(model, sim_start_time, sim_id)

    # ======================================================================
    # 🆕 MODIFICACIÓN II: ELIMINAR GUARDADO DE REFERENCIA FIJA INDIVIDUAL
    # ======================================================================
    # Ya no se guardan archivos referencia_fija_sim1_*.csv
    # ======================================================================

    # OPTIMIZACIÓN FASE 1: Volcar buffer de I/O al disco (escritura masiva única por simulación)
    # Se garantiza el flush incluso si ocurre un error, para no perder datos parciales.
    try:
        registrar_censo_final_agentes(model, sim_id)  # 20261007: solo escritura
        flush_io_buffers(model)
    except Exception as e_flush:
        print(f"⚠️  Error al volcar buffer de I/O (sim {sim_id}): {e_flush}")

    return obtener_resumen_optimizado(model), model

# ======================================================================
# 4. SISTEMA DE CONFIGURACIÓN DE SIMULACIONES
# ======================================================================

def mostrar_descripcion_parametros():
    """Muestra la descripción de todos los parámetros del modelo"""
    print("\n" + "=" * 80)
    print("DESCRIPCIÓN DE PARÁMETROS DEL MODELO")
    print("=" * 80)

    parametros_descripcion = {
        1: {"nombre": "N_AGENTS", "descripcion": "Número inicial de agentes en la simulación", "tipo": "numérico",
            "rango": "1-1000", "default": 100},
        2: {"nombre": "EsperanzaVida", "descripcion": "Vida promedio inicial en años", "tipo": "numérico",
            # CAMBIADO descripción
            "rango": "1-120", "default": 73},
        3: {"nombre": "SDVida", "descripcion": "Desviación estándar de la vida promedio en años",
            # CAMBIADO descripción
            "tipo": "numérico", "rango": "1-50", "default": 12},
        4: {"nombre": "Natalidad", "descripcion": "Tasa de natalidad por 1000 habitantes", "tipo": "numérico",
            "rango": "0-100", "default": 37.12},
        5: {"nombre": "MaxCrias", "descripcion": "Número máximo de crías por agente (0 = ilimitado)",
            "tipo": "numérico", "rango": "0-20", "default": 0},
        6: {"nombre": "MuerteNormal", "descripcion": "Usar distribución normal para muertes", "tipo": "booleano",
            "valores": "True/False", "default": False},
        7: {"nombre": "MuerteProb", "descripcion": "Usar probabilidad dinámica para muertes", "tipo": "booleano",
            "valores": "True/False", "default": True},
        8: {"nombre": "ConcentratedStart", "descripcion": "Agentes concentrados al inicio", "tipo": "booleano",
            "valores": "True/False", "default": False},
        9: {"nombre": "ConcentratedResources", "descripcion": "Recursos concentrados en el centro", "tipo": "booleano",
            "valores": "True/False", "default": False},
        10: {"nombre": "GenerateGraphs", "descripcion": "Generar gráficos de la simulación", "tipo": "booleano",
             "valores": "True/False", "default": False},
        11: {"nombre": "NeedsGrowthFactor", "descripcion": "Factor de crecimiento de necesidades", "tipo": "numérico",
             "rango": "1e-6 a 1e-3", "default": 1.0E-4},
        12: {"nombre": "vision", "descripcion": "Radio de visión de los agentes", "tipo": "numérico", "rango": "1-100",
             "default": 30},
        13: {"nombre": "GridSize", "descripcion": "Tamaño de la cuadrícula (NxN)", "tipo": "numérico",
             "rango": "10-100", "default": 30},
        14: {"nombre": "RecursosNoRenovables", "descripcion": "Cantidad total de recursos no renovables",
             "tipo": "numérico", "rango": "100-100000", "default": 10000},
        15: {"nombre": "ProbabilidadReproduccion", "descripcion": "Usar probabilidad para reproducción",
             "tipo": "booleano", "valores": "True/False", "default": True},
        16: {"nombre": "KillSwitch", "descripcion": "Activar robo total de energía", "tipo": "booleano",
             "valores": "True/False", "default": True},
        17: {"nombre": "UMBRAL_INTERACCIONES", "descripcion": "Umbral mínimo de interacciones", "tipo": "numérico",
             "rango": "1-100", "default": 5},
        18: {"nombre": "SocialBoost", "descripcion": "Boost social para interacciones", "tipo": "numérico",
             "rango": "1-100", "default": 20},
        19: {"nombre": "disminucion", "descripcion": "Tasa de disminución de recursos por tick", "tipo": "numérico",
             "rango": "0.01-0.5", "default": 0.05},
        20: {"nombre": "energiaminima", "descripcion": "Energía mínima para supervivencia", "tipo": "numérico",
             "rango": "1-100", "default": 10},
        21: {"nombre": "ReproduccionSexual", "descripcion": "Reproducción sexual (requiere pareja)", "tipo": "booleano",
             "valores": "True/False", "default": False},
        22: {"nombre": "prob_ruleta", "descripcion": "Probabilidad de muerte por ruleta rusa", "tipo": "numérico",
             "rango": "0-1", "default": 0.1},
        23: {"nombre": "LIMIT_BY_MAX_TICKS", "descripcion": "Limitar por número máximo de ticks", "tipo": "booleano",
             "valores": "True/False", "default": False},
        24: {"nombre": "MAX_CONTACTOS", "descripcion": "Máximo número de contactos por agente", "tipo": "numérico",
             "rango": "10-1000", "default": 100},
        # 20260716 FIX-M11: parámetros del umbral de amistad emergente en el menú.
        38: {"nombre": "UMBRAL_AMISTAD_TIPO", "descripcion": "Umbral de amistad: percentil (emergente) o fijo",
             "tipo": "categorico", "default": DEFAULT_PARAMS["UMBRAL_AMISTAD_TIPO"]},
        39: {"nombre": "UMBRAL_AMISTAD_PERCENTIL", "descripcion": "Percentil P sobre las frecuencias de contacto poblacionales",
             "tipo": "numerico", "default": DEFAULT_PARAMS["UMBRAL_AMISTAD_PERCENTIL"]},
        40: {"nombre": "UMBRAL_AMISTAD_MINIMO", "descripcion": "Piso del umbral emergente de amistad",
             "tipo": "numerico", "default": DEFAULT_PARAMS["UMBRAL_AMISTAD_MINIMO"]},
        # 20260717 FIX-P14/Q8: parámetros de olvido de amistades en el menú.
        41: {"nombre": "AMISTAD_OLVIDO_TIPO", "descripcion": "Criterio de olvido: percentil / promedio / fijo / ninguno",
             "tipo": "categorico", "default": DEFAULT_PARAMS["AMISTAD_OLVIDO_TIPO"]},
        42: {"nombre": "AMISTAD_OLVIDO_PERCENTIL", "descripcion": "Percentil bajo bajo el cual la amistad se disuelve",
             "tipo": "numerico", "default": DEFAULT_PARAMS["AMISTAD_OLVIDO_PERCENTIL"]},
        43: {"nombre": "AMISTAD_OLVIDO_TICKS", "descripcion": "Ticks sin reencuentro (sólo si AMISTAD_OLVIDO_TIPO = fijo)",
             "tipo": "numerico", "default": DEFAULT_PARAMS["AMISTAD_OLVIDO_TICKS"]},
        # 20260717 FIX-R11: parámetros del cupo Dunbar en el menú.
        44: {"nombre": "CUPO_AMISTAD_ACTIVO", "descripcion": "Activa el tope de amigos por agente (Dunbar emergente)",
             "tipo": "categorico", "default": DEFAULT_PARAMS["CUPO_AMISTAD_ACTIVO"]},
        45: {"nombre": "CUPO_AMISTAD_DECILES", "descripcion": "Tramos por nivel de contactos para derivar el cupo",
             "tipo": "numerico", "default": DEFAULT_PARAMS["CUPO_AMISTAD_DECILES"]},
        46: {"nombre": "AMISTAD_GRACIA_TICKS", "descripcion": "Piso del periodo de gracia inicial",
             "tipo": "numerico", "default": DEFAULT_PARAMS["AMISTAD_GRACIA_TICKS"]},
        47: {"nombre": "AMISTAD_GRACIA_FRAC", "descripcion": "Fracción de MAX_TICKS para la gracia (se toma el mayor)",
             "tipo": "numerico", "default": DEFAULT_PARAMS["AMISTAD_GRACIA_FRAC"]},
        48: {"nombre": "CUPO_RECORTE_POR_CICLO", "descripcion": "Amigos recortados por ciclo al exceder el cupo (gradual)",
             "tipo": "numerico", "default": DEFAULT_PARAMS["CUPO_RECORTE_POR_CICLO"]},
        # 20260721 FIX-W (interruptor de transmutación) en el menú
        49: {"nombre": "TRANSMUTATION_SWITCH", "descripcion": "Transmutación Security agente-a-agente (True=solo con no renov agotados; False=off)",
             "tipo": "categorico", "default": DEFAULT_PARAMS["TRANSMUTATION_SWITCH"]},
        25: {"nombre": "UMBRAL_AMISTAD_NETLOGO", "descripcion": "Umbral NetLogo original (superado por UMBRAL_AMISTAD_TIPO)",
             "tipo": "numérico", "rango": "1-100", "default": 30},
        26: {"nombre": "normalizacion_tipo", "descripcion": "Tipo de normalización (promedios/maximos/percentiles)",
             "tipo": "categórico", "valores": "promedios/maximos/percentiles", "default": "promedios"},
        27: {"nombre": "UMBRAL_MUERTES_KAPLAN_MEIER", "descripcion": "Umbral de muertes para Kaplan-Meier",
             "tipo": "numérico", "rango": "1-100", "default": 15},
        28: {"nombre": "edad_objetivo", "descripcion": "Edad objetivo para promedio inicial", "tipo": "numérico",
             "rango": "0-99", "default": 40.0},
        29: {"nombre": "DATA_COLLECTION_INTERVAL", "descripcion": "Intervalo de recolección de datos",
             "tipo": "numérico", "rango": "1-100", "default": 7},
        30: {"nombre": "GLOBAL_AVERAGES_INTERVAL", "descripcion": "Intervalo para promedios globales",
             "tipo": "numérico", "rango": "1-100", "default": 7},
        31: {"nombre": "PARTIAL_SAVE_INTERVAL", "descripcion": "Intervalo de guardado parcial", "tipo": "numérico",
             "rango": "100-10000", "default": 2000},
        # 🆕 NUEVOS PARÁMETROS DE DENSIDAD
        32: {"nombre": "DENSITY_RADIUS", "descripcion": "Radio para cálculo de densidad poblacional (celdas)",
             "tipo": "numérico", "rango": "1-10", "default": 3},
        33: {"nombre": "density_threshold",
             "descripcion": "Umbral máximo saludable de densidad (agentes/celda). Basado en Sphere Handbook 2018: 3.5 m²/persona",
             "tipo": "numérico", "rango": "0.1-1.0", "default": 0.25},
        34: {"nombre": "DENSITY_PENALTY_SECURITY_MAX",
             "descripcion": "Penalización máxima por densidad alta en Security (estrés psicológico)",
             "tipo": "numérico", "rango": "0-100", "default": 30.0},
        35: {"nombre": "DENSITY_PENALTY_SOCIAL_MAX",
             "descripcion": "Penalización máxima por densidad alta en Social (conflictos interpersonales)",
             "tipo": "numérico", "rango": "0-100", "default": 20.0},
        36: {"nombre": "DENSITY_SPEED_REDUCTION_MAX",
             "descripcion": "Reducción máxima de velocidad en áreas densas (0.1=lento, 1.0=normal)",
             "tipo": "numérico", "rango": "0.1-1.0", "default": 0.4},
        37: {"nombre": "MAX_TICKS",
             "descripcion": "Ticks máximos por simulación (aplica si LIMIT_BY_MAX_TICKS=True)",
             "tipo": "numérico", "rango": "100-10000000", "default": 10000},
    }

    for num, param in parametros_descripcion.items():
        # 20260711 FIX: leer el valor real de DEFAULT_PARAMS en lugar del hardcoded
        actual_default = DEFAULT_PARAMS.get(param['nombre'], param['default'])
        print(
            f"{num:2d}. {param['nombre']:35s} | {param['descripcion']:70s} | Tipo: {param['tipo']:10s} | Default: {actual_default}")

    print("=" * 80)
    return parametros_descripcion

def obtener_valores_variable_independiente(tipo_parametro, nombre_parametro):
    """Obtiene los valores para la variable independiente según su tipo"""
    valores = []

    if tipo_parametro == "booleano":
        print(f"\nSeleccione valores booleanos para {nombre_parametro}:")
        print("  1. True")
        print("  2. False")
        print("  3. Ambos (True y False)")

        try:
            opcion = int(input("Ingrese su elección (1-3): ").strip())
            if opcion == 1:
                valores = [True]
            elif opcion == 2:
                valores = [False]
            elif opcion == 3:
                valores = [True, False]
            else:
                print("Opción no válida. Usando ambos valores por defecto.")
                valores = [True, False]
        except ValueError:
            print("Entrada no válida. Usando ambos valores por defecto.")
            valores = [True, False]

    elif tipo_parametro in ["numérico", "categórico"]:
        print(f"\nSeleccione método para generar valores de {nombre_parametro}:")
        print("  1. Rango (mínimo, máximo, paso)")
        print("  2. Distribución normal (media, desviación estándar)")
        print("  3. Distribución uniforme (mínimo, máximo)")

        try:
            metodo = int(input("Ingrese el método (1-3): ").strip())

            if metodo == 1:  # Rango
                print("\nEspecificar rango para valores:")
                minimo = float(input("  Valor mínimo: "))
                maximo = float(input("  Valor máximo: "))
                paso = float(input("  Tamaño de paso: "))

                if paso <= 0:
                    print("⚠️  Paso debe ser positivo. Usando paso=1")
                    paso = 1.0

                # Generar valores en el rango
                valor_actual = minimo
                while valor_actual <= maximo:
                    if tipo_parametro == "numérico":
                        valores.append(valor_actual)
                    else:  # categórico - redondear si es necesario
                        valores.append(valor_actual)
                    valor_actual += paso

                # Asegurar que el máximo esté incluido
                if maximo not in valores:
                    valores.append(maximo)

            elif metodo == 2:  # Distribución normal
                print("\nEspecificar distribución normal:")
                media = float(input("  Media: "))
                desviacion = float(input("  Desviación estándar: "))
                n_valores = int(input("  Número de valores a generar: "))

                if n_valores <= 0:
                    print("⚠️  Número de valores debe ser positivo. Usando n=5")
                    n_valores = 5

                # Generar valores con distribución normal
                valores = list(np.random.normal(media, desviacion, n_valores))

                # Para parámetros categóricos, redondear a enteros
                if tipo_parametro == "categórico":
                    valores = [int(round(v)) for v in valores]

            elif metodo == 3:  # Distribución uniforme
                print("\nEspecificar distribución uniforme:")
                minimo = float(input("  Valor mínimo: "))
                maximo = float(input("  Valor máximo: "))
                n_valores = int(input("  Número de valores a generar: "))

                if n_valores <= 0:
                    print("⚠️  Número de valores debe ser positivo. Usando n=5")
                    n_valores = 5

                # Generar valores con distribución uniforme
                valores = list(np.random.uniform(minimo, maximo, n_valores))

                # Para parámetros categóricos, redondear a enteros
                if tipo_parametro == "categórico":
                    valores = [int(round(v)) for v in valores]

            else:
                print("Método no válida. Usando rango por defecto.")
                valores = [float(DEFAULT_PARAMS.get(nombre_parametro, 0))]

        except ValueError as e:
            print(f"⚠️  Error en entrada: {e}. Usando valor por defecto.")
            valores = [float(DEFAULT_PARAMS.get(nombre_parametro, 0))]

    return valores

def configurar_simulaciones():
    """Configura el sistema de simulaciones según los requerimientos del usuario"""
    print("\n" + "=" * 80)
    print("CONFIGURACIÓN DE SIMULACIONES MASLOW")
    print("=" * 80)

    # 1.1. Pedir número de simulaciones
    while True:
        try:
            num_simulaciones_input = input("\nIngrese el número de simulaciones a ejecutar: ").strip()
            NUM_SIMULACIONES = int(num_simulaciones_input)

            if NUM_SIMULACIONES < 0:
                print("⚠️  El número de simulaciones no puede ser negativo.")
                continue
            elif NUM_SIMULACIONES == 0:
                print("❌ Error: El número de simulaciones debe ser mayor que 0.")
                continue
            else:
                break

        except ValueError:
            print("❌ Entrada no válida. Ingrese un número entero positivo.")

    # 1.3. Si es mayor que uno, preguntar número de bloques
    NUM_BLOQUES = 1
    if NUM_SIMULACIONES > 1:
        while True:
            try:
                num_bloques_input = input(
                    f"\nIngrese el número de bloques para ejecutar {NUM_SIMULACIONES} simulaciones: ").strip()
                NUM_BLOQUES = int(num_bloques_input)

                if NUM_BLOQUES <= 0:
                    print("⚠️  El número de bloques debe ser positivo.")
                    continue
                elif NUM_BLOQUES > NUM_SIMULACIONES:
                    print(
                        f"⚠️  El número de bloques ({NUM_BLOQUES}) no puede ser mayor que el número de simulaciones ({NUM_SIMULACIONES}).")
                    continue
                else:
                    break

            except ValueError:
                print("❌ Entrada no válida. Ingrese un número entero positivo.")

    # 1.4. Mostrar listado de parámetros y pedir variable independiente
    parametros_descripcion = mostrar_descripcion_parametros()

    while True:
        try:
            param_num = int(input(
                f"\nIngrese el número del parámetro que será la variable independiente (1-{len(parametros_descripcion)}): ").strip())

            if 1 <= param_num <= len(parametros_descripcion):
                variable_independiente_nombre = parametros_descripcion[param_num]["nombre"]
                variable_independiente_tipo = parametros_descripcion[param_num]["tipo"]
                print(f"\n✓ Variable independiente seleccionada: {variable_independiente_nombre}")
                print(f"  Tipo: {variable_independiente_tipo}")
                break
            else:
                print(f"❌ Número fuera de rango. Ingrese un número entre 1 y {len(parametros_descripcion)}.")

        except ValueError:
            print("❌ Entrada no válida. Ingrese un número.")

    # 1.5. Obtener valores para la variable independiente
    valores_variable = obtener_valores_variable_independiente(variable_independiente_tipo,
                                                              variable_independiente_nombre)

    print(f"\n✓ Valores para {variable_independiente_nombre}:")
    for i, valor in enumerate(valores_variable):
        print(f"  {i + 1}. {valor}")

    # MODIFICACIÓN: Verificar si la variable independiente es "edad_objetivo"
    # Si es así, no preguntar por ella en la sección de parámetros constantes
    if variable_independiente_nombre == "edad_objetivo":
        # Usar el primer valor de valores_variable como referencia
        edad_objetivo = valores_variable[0] if valores_variable else DEFAULT_PARAMS["edad_objetivo"]
        print(f"\n✓ Edad objetivo definida como variable independiente: {edad_objetivo} años")
        # Saltar la pregunta de edad objetivo en la sección 1.6
        saltar_pregunta_edad_objetivo = True
    else:
        # La edad objetivo NO es la variable independiente, se preguntará normalmente
        saltar_pregunta_edad_objetivo = False
        # Inicializar edad_objetivo con valor por defecto (se actualizará después si el usuario lo cambia)
        edad_objetivo = DEFAULT_PARAMS["edad_objetivo"]

    # CORRECCIÓN: En lugar de modificar valores_variable, solo informar sobre distribución cíclica
    if len(valores_variable) < NUM_SIMULACIONES:
        print(f"\n⚠️  Solo hay {len(valores_variable)} valores para {NUM_SIMULACIONES} simulaciones.")
        print("   Se usarán en distribución cíclica (ej: [A, B] para 4 simulaciones → A, B, A, B).")
        # NO modificar valores_variable - se usará distribución cíclica en el bloque principal
    else:
        print(f"\n✓ Hay suficientes valores: {len(valores_variable)} valores para {NUM_SIMULACIONES} simulaciones.")

    # ======================================================================
    # 1.6. Pedir parámetros constantes para todas las simulaciones
    # ======================================================================
    print("\n" + "=" * 80)
    print("PARÁMETROS CONSTANTES PARA TODAS LAS SIMULACIONES")
    print("=" * 80)

    # Obtener parámetros base de DEFAULT_PARAMS
    params_constantes = DEFAULT_PARAMS.copy()

    # NUEVO: Preguntar por tipo de normalización con la nueva opción 3
    print("\nSeleccione tipo de normalización:")
    print("  1 = Promedios (método original)")
    print("  2 = Máximos (nuevo método)")
    print("  3 = Percentiles/Cuantiles (método no paramétrico)")

    tipo_input = input("Ingrese su elección (1, 2 o 3): ").strip().lower()

    if tipo_input in ["1", "promedios", "promedio"]:
        normalizacion_tipo = "promedios"
    elif tipo_input in ["2", "maximos", "maximo"]:
        normalizacion_tipo = "maximos"
    elif tipo_input in ["3", "percentiles", "cuantiles", "percentil", "cuantil"]:
        normalizacion_tipo = "percentiles"
    else:
        print("Entrada no válida. Usando método de percentiles por defecto.")
        normalizacion_tipo = "percentiles"

    print(f"✓ Tipo de normalización seleccionado: {normalizacion_tipo}")
    params_constantes["normalizacion_tipo"] = normalizacion_tipo

    # MODIFICACIÓN: Solo preguntar por edad objetivo si NO es la variable independiente
    if not saltar_pregunta_edad_objetivo:
        # Edad objetivo (solo si NO es la variable independiente)
        print("\nIngrese la edad objetivo para el promedio inicial (en años):")
        print("  - Debe ser un valor entre 0 y 99 años")
        print("  - Ejemplo: 40 (para promedio de 40 años)")

        try:
            edad_objetivo_input = input("Edad objetivo (presione Enter para usar 40 por defecto): ").strip()
            if edad_objetivo_input == "":
                edad_objetivo = DEFAULT_PARAMS["edad_objetivo"]
            else:
                edad_objetivo = float(edad_objetivo_input)
                # Validar rango
                if edad_objetivo < 0 or edad_objetivo > 99:
                    print(
                        f"⚠️  Advertencia: Edad objetivo {edad_objetivo} fuera de rango [0, 99]. Usando 40 por defecto.")
                    edad_objetivo = DEFAULT_PARAMS["edad_objetivo"]
        except ValueError:
            print("Entrada no válida. Usando 40 años por defecto.")
            edad_objetivo = DEFAULT_PARAMS["edad_objetivo"]
    else:
        # Si es la variable independiente, mostrar confirmación
        print(f"\n✓ Edad objetivo ya definida como variable independiente: {edad_objetivo} años")

    # ======================================================================
    # 🆕 MODIFICACIÓN 1: CONFIGURACIÓN DEL PERIODO DE REPORTE EN PANTALLA
    # ======================================================================
    print("\n" + "=" * 80)
    print("CONFIGURACIÓN DEL REPORTE EN PANTALLA")
    print("=" * 80)
    print("Periodo de reporte: cada cuántos ticks se mostrará información en pantalla")
    print("  - Valor actual por defecto: cada 1000 ticks")
    print("  - Valores más pequeños muestran más información (ej: 100)")
    print("  - Valores más grandes muestran menos información (ej: 5000)")

    try:
        periodo_reporte_input = input("\nIngrese el periodo de reporte en ticks (Enter para usar 1000): ").strip()
        if periodo_reporte_input == "":
            periodo_reporte = 1000
        else:
            periodo_reporte = int(periodo_reporte_input)
            if periodo_reporte <= 0:
                print(f"⚠️  Periodo {periodo_reporte} debe ser positivo. Usando 1000 por defecto.")
                periodo_reporte = 1000
    except ValueError:
        print("Entrada no válida. Usando 1000 por defecto.")
        periodo_reporte = 1000

    print(f"✓ Periodo de reporte configurado: cada {periodo_reporte} ticks")
    # ======================================================================

    # 🆕 CONFIGURACIÓN DE PARÁMETROS DE DENSIDAD
    print("\n" + "=" * 80)
    print("CONFIGURACIÓN DE PARÁMETROS DE DENSIDAD POBLACIONAL")
    print("=" * 80)
    print("Basado en Sphere Handbook 2018: 3.5 m² mínimo por persona")
    print("(Asumiendo cada celda = 4 m² de espacio vital básico)")

    # Radio de densidad
    print("\nRadio para cálculo de densidad (en celdas):")
    print("  - Recomendado: 3 (área local de aproximadamente 28 celdas)")
    print("  - Rango típico: 1-10")

    try:
        density_radius_input = input("Radio de densidad (presione Enter para usar 3): ").strip()
        if density_radius_input == "":
            density_radius = DEFAULT_PARAMS["DENSITY_RADIUS"]
        else:
            density_radius = int(density_radius_input)
            if density_radius < 1 or density_radius > 10:
                print(f"⚠️  Radio {density_radius} fuera de rango [1, 10]. Usando 3 por defecto.")
                density_radius = DEFAULT_PARAMS["DENSITY_RADIUS"]
    except ValueError:
        print("Entrada no válida. Usando 3 por defecto.")
        density_radius = DEFAULT_PARAMS["DENSITY_RADIUS"]

    # Umbral de densidad
    print("\nUmbral máximo saludable de densidad (agentes por celda):")
    print("  - Basado en Sphere Handbook: 0.25 agentes/celda ≈ 1 agente por 4 celdas ≈ 16 m²/agente")
    print("  - Valores más altos indican mayor hacinamiento")

    try:
        density_threshold_input = input("Umbral de densidad (presione Enter para usar 0.25): ").strip()
        if density_threshold_input == "":
            density_threshold = DEFAULT_PARAMS["density_threshold"]
        else:
            density_threshold = float(density_threshold_input)
            if density_threshold <= 0 or density_threshold > 1.0:
                print(f"⚠️  Umbral {density_threshold} fuera de rango (0, 1.0]. Usando 0.25 por defecto.")
                density_threshold = DEFAULT_PARAMS["density_threshold"]
    except ValueError:
        print("Entrada no válida. Usando 0.25 por defecto.")
        density_threshold = DEFAULT_PARAMS["density_threshold"]

    # Penalización máxima en Security
    print("\nPenalización máxima por densidad alta en Security (estrés psicológico):")
    print("  - 0 = sin efecto, 30 = efecto moderado, 100 = efecto severo")

    try:
        penalty_security_input = input("Penalización máxima Security (presione Enter para usar 30): ").strip()
        if penalty_security_input == "":
            penalty_security = DEFAULT_PARAMS["DENSITY_PENALTY_SECURITY_MAX"]
        else:
            penalty_security = float(penalty_security_input)
            if penalty_security < 0 or penalty_security > 100:
                print(f"⚠️  Penalización {penalty_security} fuera de rango [0, 100]. Usando 30 por defecto.")
                penalty_security = DEFAULT_PARAMS["DENSITY_PENALTY_SECURITY_MAX"]
    except ValueError:
        print("Entrada no válida. Usando 30 por defecto.")
        penalty_security = DEFAULT_PARAMS["DENSITY_PENALTY_SECURITY_MAX"]

    # Penalización máxima en Social
    print("\nPenalización máxima por densidad alta en Social (conflictos interpersonales):")
    print("  - Generalmente menor que Security porque el estrés social es menos directo")

    try:
        penalty_social_input = input("Penalización máxima Social (presione Enter para usar 20): ").strip()
        if penalty_social_input == "":
            penalty_social = DEFAULT_PARAMS["DENSITY_PENALTY_SOCIAL_MAX"]
        else:
            penalty_social = float(penalty_social_input)
            if penalty_social < 0 or penalty_social > 100:
                print(f"⚠️  Penalización {penalty_social} fuera de rango [0, 100]. Usando 20 por defecto.")
                penalty_social = DEFAULT_PARAMS["DENSITY_PENALTY_SOCIAL_MAX"]
    except ValueError:
        print("Entrada no válida. Usando 20 por defecto.")
        penalty_social = DEFAULT_PARAMS["DENSITY_PENALTY_SOCIAL_MAX"]

    print("\n" + "=" * 80)
    print("CONFIGURACIÓN COMPLETADA")
    print("=" * 80)
    print(f"Número de simulaciones: {NUM_SIMULACIONES}")
    print(f"Número de bloques: {NUM_BLOQUES}")
    print(f"Variable independiente: {variable_independiente_nombre}")
    print(f"Tipo de normalización: {normalizacion_tipo}")
    print(f"Edad objetivo: {edad_objetivo} años")
    print(f"Periodo de reporte: cada {periodo_reporte} ticks")
    print(f"Radio de densidad: {density_radius}")
    print(f"Umbral de densidad: {density_threshold:.3f} agentes/celda")
    print(f"Penalización máxima Security: {penalty_security}")
    print(f"Penalización máxima Social: {penalty_social}")

    # Diccionario para almacenar parámetros constantes adicionales
    # (aquellos que no son la variable independiente)
    otros_parametros = {}

    return {
        "NUM_SIMULACIONES": NUM_SIMULACIONES,
        "NUM_BLOQUES": NUM_BLOQUES,
        "variable_independiente_nombre": variable_independiente_nombre,
        "valores_variable": valores_variable,  # SOLO valores originales, no extendidos
        "variable_independiente_valores": valores_variable,
        "normalizacion_tipo": normalizacion_tipo,
        "edad_objetivo": edad_objetivo,
        "periodo_reporte": periodo_reporte,  # 🆕 NUEVO PARÁMETRO
        "density_radius": density_radius,
        "density_threshold": density_threshold,
        "penalty_security": penalty_security,
        "penalty_social": penalty_social,
        "otros_parametros": otros_parametros,
    }

# ======================================================================
# 5. BLOQUE DE EJECUCIÓN PRINCIPAL — FASES 2 Y 3: PARALELIZACIÓN
# ======================================================================
# FASE 2: Cada simulación se ejecuta en un proceso independiente usando
#         multiprocessing.Pool. El número de procesos paralelos (N_WORKERS)
#         se determina automáticamente según los CPUs disponibles.
# FASE 3: Al finalizar todas las simulaciones, merge_sim_files() combina
#         los archivos por-simulación en los archivos ACUMULADO_* finales.
# RESTRICCIÓN: No se modifica ninguna lógica medular de la simulación.
# ======================================================================

def _ejecutar_una_simulacion(args):
    """
    Función de nivel de módulo requerida por multiprocessing.
    Captura excepciones individualmente para que un fallo en una simulación
    NO cancele las demás del mismo bloque (pool.map aborta el bloque entero
    si cualquier worker lanza una excepción no capturada).
    """
    (sim_id, sim_start_time, variable_independiente_nombre,
     variable_independiente_valor, periodo_reporte, params_simulacion) = args

    print(f"\n[PID {os.getpid()}] ▶ INICIANDO SIMULACIÓN {sim_id}")
    print(f"   Variable independiente: {variable_independiente_nombre} = {variable_independiente_valor}")

    try:
        resultado, _ = run_simulation_optimizada(
            sim_id=sim_id,
            sim_start_time=sim_start_time,
            num_steps=10_000_000,
            variable_independiente_nombre=variable_independiente_nombre,
            variable_independiente_valor=variable_independiente_valor,
            periodo_reporte=periodo_reporte,
            **params_simulacion
        )
        print(f"[PID {os.getpid()}] ✓ SIMULACIÓN {sim_id} COMPLETADA")
        return resultado
    except Exception as e:
        import traceback
        print(f"[PID {os.getpid()}] ❌ ERROR EN SIMULACIÓN {sim_id}: {e}")
        traceback.print_exc()
        # Retornar resultado de error en lugar de propagar — evita cancelar el bloque
        return {
            'sim_id': sim_id,
            'error': str(e),
            'ticks_totales': 0,
            'poblacion_final': 0,
            variable_independiente_nombre: variable_independiente_valor,
        }

if __name__ == '__main__':
    import multiprocessing

    # Configurar las simulaciones
    config = configurar_simulaciones()

    if config is None:
        print("Programa terminado.")
        sys.exit(0)

    # Extraer configuración
    NUM_SIMULACIONES              = config["NUM_SIMULACIONES"]
    NUM_BLOQUES                   = config["NUM_BLOQUES"]
    variable_independiente_nombre = config["variable_independiente_nombre"]
    valores_variable              = config["valores_variable"]
    normalizacion_tipo            = config["normalizacion_tipo"]
    edad_objetivo                 = config["edad_objetivo"]
    periodo_reporte               = config.get("periodo_reporte", 1000)
    density_radius                = config["density_radius"]
    density_threshold             = config["density_threshold"]
    penalty_security              = config["penalty_security"]
    penalty_social                = config["penalty_social"]

    sim_start_time = datetime.now().strftime("%Y%m%d%H%M%S")

    # ======================================================================
    # DISTRIBUCIÓN DE VALORES DE VARIABLE INDEPENDIENTE
    # ======================================================================
    if len(valores_variable) < NUM_SIMULACIONES:
        valores_para_simulaciones = [
            valores_variable[i % len(valores_variable)]
            for i in range(NUM_SIMULACIONES)
        ]
    else:
        valores_para_simulaciones = valores_variable[:NUM_SIMULACIONES]

    print(f"\n✓ Distribución de valores para {NUM_SIMULACIONES} simulaciones:")
    for i, valor in enumerate(valores_para_simulaciones):
        print(f"  Simulación {i+1}: {variable_independiente_nombre} = {valor}")

    # ======================================================================
    # FASE 2 — CONFIGURAR PARALELISMO
    # ======================================================================
    cpus_disponibles = multiprocessing.cpu_count()
    # Usar todos los CPUs disponibles, dejando 1 libre para el SO
    N_WORKERS = max(1, cpus_disponibles - 1)
    print(f"\n{'='*80}")
    print(f"FASE 2 — PARALELIZACIÓN")
    print(f"  CPUs detectados : {cpus_disponibles}")
    print(f"  Workers activos : {N_WORKERS}")
    print(f"  Simulaciones    : {NUM_SIMULACIONES}")
    print(f"  Simulaciones/bloque : {ceil(NUM_SIMULACIONES / NUM_BLOQUES)}")
    print(f"{'='*80}")

    # ======================================================================
    # 20260708 BUG-FIX: PRE-GENERAR VECTORES COMPARTIDOS EN EL PROCESO PRINCIPAL
    # Los caches (EDADES_CACHE, _RESOURCE_POS_CACHE) no se comparten entre procesos
    # hijo (multiprocessing usa memoria independiente por proceso).
    # Solucion: generar vectores UNA SOLA VEZ aqui y pasarlos como parametros,
    # garantizando condiciones iniciales identicas en todas las simulaciones.
    # ======================================================================
    n_agents_base = DEFAULT_PARAMS["N_AGENTS"]
    if variable_independiente_nombre == "edad_objetivo":
        _edades_por_valor = {}
        for v in set(valores_para_simulaciones):
            _edades_por_valor[v] = generar_edades_ajustadas(n_agents_base, v, usar_cache=False)
        print(f"  Vector de edades pre-generado para {len(_edades_por_valor)} valor(es) unico(s)")
    else:
        _v0 = generar_edades_ajustadas(n_agents_base, edad_objetivo, usar_cache=False)
        _edades_por_valor = {edad_objetivo: _v0}
        print(f"  Vector de edades pre-generado (compartido entre {NUM_SIMULACIONES} sims)")

    grid_sz = DEFAULT_PARAMS["GridSize"]
    _nr_total = DEFAULT_PARAMS.get("RecursosNoRenovables", 1000)
    _np_r  = int(grid_sz * grid_sz * 0.1)
    _np_nr = int(grid_sz * grid_sz * 0.1)
    _all_c = [(x, y) for x in range(grid_sz) for y in range(grid_sz)]
    _sr    = random.sample(_all_c, min(_np_r, len(_all_c)))
    _sr_s  = set(_sr)
    _cnr   = [(x, y) for x in range(grid_sz) for y in range(grid_sz) if (x, y) not in _sr_s]
    _snr   = random.sample(_cnr, min(_np_nr, len(_cnr)))
    _RESOURCE_POS_CACHE[(grid_sz, _nr_total)] = (_sr_s, set(_snr))
    print(f"  Posiciones de recursos pre-generadas: {len(_sr_s)} renov, {len(_snr)} no-renov (compartidas)")
    # ======================================================================

    # CONSTRUCCION DE LISTA DE TAREAS
    # ======================================================================
    tareas = []
    bloque_size = ceil(NUM_SIMULACIONES / NUM_BLOQUES)

    for bloque_num in range(NUM_BLOQUES):
        inicio_bloque = bloque_num * bloque_size
        fin_bloque    = min((bloque_num + 1) * bloque_size, NUM_SIMULACIONES)

        for i in range(fin_bloque - inicio_bloque):
            sim_id = inicio_bloque + i + 1
            vi_valor = valores_para_simulaciones[inicio_bloque + i]

            # Vector de edades pre-generado para esta simulacion (BUG-FIX 20260708)
            _vi_val_local = valores_para_simulaciones[inicio_bloque + i]
            _edad_para_esta_sim = _vi_val_local if variable_independiente_nombre == "edad_objetivo" else edad_objetivo
            _vec_edades_sim = _edades_por_valor.get(_edad_para_esta_sim,
                list(_edades_por_valor.values())[0])

            params_simulacion = {
                "N_AGENTS":                    DEFAULT_PARAMS["N_AGENTS"],
                "_vector_edades_precalculado": _vec_edades_sim,  # BUG-FIX 20260708
                "_resource_pos_cache_key":     (DEFAULT_PARAMS["GridSize"],
                                                DEFAULT_PARAMS.get("RecursosNoRenovables",1000)),
                "_resource_positions_precalculadas": _RESOURCE_POS_CACHE.get(
                    (DEFAULT_PARAMS["GridSize"], DEFAULT_PARAMS.get("RecursosNoRenovables",1000))),
                "_resource_positions_precalculadas": _RESOURCE_POS_CACHE.get(
                    (DEFAULT_PARAMS["GridSize"], DEFAULT_PARAMS.get("RecursosNoRenovables",1000))),
                "EsperanzaVida":               DEFAULT_PARAMS["EsperanzaVida"],
                "SDVida":                      DEFAULT_PARAMS["SDVida"],
                "Natalidad":                   DEFAULT_PARAMS["Natalidad"],
                "MaxCrias":                    DEFAULT_PARAMS["MaxCrias"],
                "MuerteNormal":                DEFAULT_PARAMS["MuerteNormal"],
                "MuerteProb":                  DEFAULT_PARAMS["MuerteProb"],
                "ConcentratedStart":           DEFAULT_PARAMS["ConcentratedStart"],
                "ConcentratedResources":       DEFAULT_PARAMS["ConcentratedResources"],
                "GenerateGraphs":              DEFAULT_PARAMS["GenerateGraphs"],
                "NeedsGrowthFactor":           DEFAULT_PARAMS["NeedsGrowthFactor"],
                "LIMIT_BY_MAX_TICKS":          DEFAULT_PARAMS["LIMIT_BY_MAX_TICKS"],
                "MAX_TICKS":                   DEFAULT_PARAMS.get("MAX_TICKS", 10000),
                "normalizacion_tipo":          normalizacion_tipo,
                "edad_objetivo":               edad_objetivo,
                "DENSITY_RADIUS":              density_radius,
                "density_threshold":           density_threshold,
                "DENSITY_PENALTY_SECURITY_MAX": penalty_security,
                "DENSITY_PENALTY_SOCIAL_MAX":   penalty_social,
                "DENSITY_SPEED_REDUCTION_MAX":  DEFAULT_PARAMS["DENSITY_SPEED_REDUCTION_MAX"],
                variable_independiente_nombre: vi_valor,
            }

            tareas.append((
                sim_id,
                sim_start_time,
                variable_independiente_nombre,
                vi_valor,
                periodo_reporte,
                params_simulacion,
            ))

    # ======================================================================
    # FASE 2 — EJECUCIÓN PARALELA POR BLOQUES
    # ======================================================================
    resultados_totales = []
    ids_completados    = []

    for bloque_num in range(NUM_BLOQUES):
        inicio_bloque = bloque_num * bloque_size
        fin_bloque    = min((bloque_num + 1) * bloque_size, NUM_SIMULACIONES)
        tareas_bloque = tareas[inicio_bloque:fin_bloque]

        print(f"\n{'='*80}")
        print(f"EJECUTANDO BLOQUE {bloque_num + 1} DE {NUM_BLOQUES}  "
              f"({len(tareas_bloque)} simulaciones en {N_WORKERS} workers)")
        print(f"{'='*80}")

        # 20260708 BUG-FIX-B: pasar vectores compartidos via initializer
        _pos_ren_shared, _pos_nr_shared = _RESOURCE_POS_CACHE.get(
            (DEFAULT_PARAMS["GridSize"], DEFAULT_PARAMS.get("RecursosNoRenovables", 1000)),
            (set(), set()))
        _vec_edad_shared = list(_edades_por_valor.values())[0] if _edades_por_valor else []
        with multiprocessing.Pool(
                processes=N_WORKERS,
                initializer=_pool_initializer,
                initargs=(_vec_edad_shared, _pos_ren_shared, _pos_nr_shared)
        ) as pool:
            resultados_bloque = pool.map(_ejecutar_una_simulacion, tareas_bloque)

        resultados_totales.extend(resultados_bloque)
        ids_completados.extend([t[0] for t in tareas_bloque])
        print(f"\n✓ BLOQUE {bloque_num + 1} COMPLETADO  "
              f"({len(resultados_bloque)} simulaciones terminadas)")

    # ======================================================================
    # FASE 3 — FUSIONAR ARCHIVOS POR-SIMULACIÓN EN ARCHIVOS ACUMULADO_*
    # ======================================================================
    merge_sim_files(sim_start_time, ids_completados)

    # ======================================================================
    # RESULTADOS FINALES
    # ======================================================================
    print(f"\n{'='*80}")
    print("RESUMEN DE TODAS LAS SIMULACIONES")
    print(f"{'='*80}")

    df_resultados = pd.DataFrame(resultados_totales)
    print("\nTabla de resultados:")
    print(df_resultados.to_string(index=False))

    # Guardar resumen final
    archivo_resumen = f"resultados_totales_{sim_start_time}.csv"
    df_resultados.to_csv(archivo_resumen, index=False)
    print(f"\n✓ Resumen guardado en: {archivo_resumen}")

    print(f"\n{'='*80}")
    print("PROGRAMA COMPLETADO EXITOSAMENTE")
    print(f"{'='*80}")