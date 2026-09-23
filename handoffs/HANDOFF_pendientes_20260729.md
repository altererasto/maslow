# HAND-OFF — Pendientes del proyecto MCC / ABM Maslow

**Para:** una nueva sesión de Claude
**De:** Edgar Erasto Rodríguez Martínez (MCC, UACM)
**Fecha de corte:** 29 de julio de 2026
**Instrucción de arranque:** pega este documento como primer mensaje de la nueva sesión, junto con los archivos que se listan en §2.

---

# 1. CONTEXTO DEL PROYECTO

## 1.1 Qué es

Tesis de Maestría en Ciencias de la Complejidad (UACM). Modelo basado en agentes (ABM) en **Python/Mesa** que operacionaliza la **jerarquía de necesidades de Maslow** como sistema complejo adaptativo. Grid toroidal 30×30, 1 tick = 1 día. Los agentes extraen recursos de parches (renovables y no renovables), intercambian entre sí, forman familias y amistades, se reproducen y mueren según hazards acumulados.

Cinco niveles implementados: **Energy → Security → Social → Esteem → SelfAct (autorrealización)**. La autorrealización es binaria y emergente: se activa cuando las cuatro necesidades base están simultáneamente sobre su umbral personal.

## 1.2 Preferencias del usuario (IMPORTANTES)

- **Respuestas SIEMPRE breves y concretas.** No procesa tanto texto como Claude; si hay duda, preguntar.
- Claridad sin verbosidad: no comprimir hasta lo criptográfico, tampoco desarrollar de más.
- Para instrucciones de ejecución ("qué debo hacer"): lista de pasos concisa, sin desarrollo.
- **Al citar una etiqueta FIX-X, anotar SIEMPRE entre paréntesis de qué trata** el fix. Se confunde con las etiquetas solas. Ejemplo correcto: "FIX-T (persistencia de destino)".
- Quiere **discutir cada cambio antes de aplicarlo**. No aplicar cambios en cadena sin confirmación.
- **Requisito de autoría:** sus comentarios y aportaciones conceptuales deben quedar en la tesis **tan explícitamente como sea posible** para garantizar su autoría. Ver §5 — hay material conceptual que es suyo y debe atribuirse.

## 1.3 Estado del experimento (datos existentes)

Se corrieron dos lotes que **quedaron truncos** porque las computadoras se reiniciaron:

| Lote (timestamp) | Escenario | Iniciadas | Completas (tick 9000) | Notas |
|---|---|---|---|---|
| `20260722160242` | E1 baseline | 20 | **16** | Edades cíclicas 5/15/25/35/45. Truncas: S17 (7000), S18 (6000), S19 (5000), S20 (5000) |
| `20260725153950` | E2 KillSwitch | 5 | **4** | Una réplica por edad. Trunca: S5 edad 45 (8000) |

Réplicas completas de E1 por edad: **edad 5 → 4; edad 15 → 3; edad 25 → 3; edad 35 → 3; edad 45 → 3.**

### Dos hallazgos de esos datos (relevantes para la tesis)

1. **La edad inicial 5 NO garantiza la extinción.** Las cuatro réplicas de edad 5 llegaron al tick 9000 con poblaciones de 217–305. Refuta el supuesto previo del usuario. Es un resultado, no un fallo: los agentes maduran antes de morir y la población arranca.
2. **Ninguna simulación se extinguió en ninguna edad.** Poblaciones finales de 217 a 631, en crecimiento. Confirma que el criterio de paro por `MAX_TICKS` fijo (y no por extinción) era la decisión correcta.

### ⚠️ ADVERTENCIA CRÍTICA

**Los pendientes §4.1 (filtro de muerte) y §4.2 (Postulado 5) modifican el núcleo del modelo e invalidan esas 20 réplicas completas.** El usuario lo sabe y aun así quiere implementarlos. Antes de ejecutar cualquiera de los dos, **confirmar con él** si prefiere:

- **(A)** Terminar el OFAT con el modelo actual y hacer los cambios como versión siguiente, quedándose con **la comparación entre ambas versiones** como resultado de tesis (esto fue la recomendación previa de Claude y el usuario no la descartó explícitamente); o
- **(B)** Descartar las corridas y re-ejecutar todo con el modelo ya corregido.

Esta decisión está **abierta**. No asumir ninguna.

---

# 2. ARCHIVOS

## 2.1 Que el usuario debe adjuntar a la nueva sesión

| Archivo | Qué es |
|---|---|
| `20260729_MaslowSimulacion_optimizado.py` | **Simulador vigente**, ~9,289 líneas. Incluye FIX-A…FIX-X. Es la base de todo trabajo de código. |
| `20260721_maslow_analytics_integrado.py` | Analizador vigente, ~3,450 líneas. |
| `main.tex` + `referencias.bib` | Tesis (86 páginas compiladas). |
| `Guia_Escenarios_Simulacion.md` | Guía de simulación. |
| `Guia_Analytics.md` | Guía de análisis. |
| `Checklist_Simulaciones.md` | Hoja de control de corridas. |
| `a-preface-to-motivation-theory-maslow.pdf` | **Maslow (1943), "A Preface to Motivation Theory"**, Psychosomatic Medicine 5(1):85-92. Fuente de los 12 postulados. Imprescindible para §5. |
| `changelog_maslow_v3.md` | Changelog reconstruido de todas las versiones. Insumo para §6.2. |

## 2.2 Nomenclatura

Los archivos llevan fecha `AAAAMMDD` en el nombre. Al entregar una versión nueva del simulador, usar la fecha del día. El usuario a veces renombra archivos solo para cambiar la fecha — verificar el contenido (por ejemplo con `grep -c "FIX-X"`), no confiar en el nombre.

---

# 3. HISTORIAL DE FIXES (contexto necesario)

El simulador trae un bloque `HISTORIAL DE CAMBIOS` en su encabezado, más un changelog completo embebido. Resumen de lo reciente:

| Fix | De qué trata |
|---|---|
| **FIX-A…E** (16 jul) | Registro de amistades iniciales, `MAX_TICKS` real, merge de archivos huérfanos. |
| **FIX-F…H** (16 jul, *analytics*) | Mapeo `tick`→`Tick` (rompía P7), criterio de extinción robusto (P12), P8 separa amistades iniciales de emergentes. |
| **FIX-I…M** (16 jul) | Contacto por **episodio de encuentro** (hay que separarse y reencontrarse); umbral de amistad **emergente por percentil**. |
| **FIX-N…O** (17 jul) | **Causa raíz histórica**: `_agentes_dict` se creaba vacío y nunca se poblaba, así que `_get_agent_by_id` devolvía siempre `None`. Consecuencia: cero amistades emergentes Y protección familiar muerta, desde enero de 2026. Corregido. |
| **FIX-P…R** (17 jul) | Olvido de amistad emergente (percentil bajo) + **cupo tipo Dunbar** emergente por deciles de **socios únicos** (FIX-R14 fue crítico: derivarlo de amigos creaba un círculo vicioso que colapsaba el cupo a 1). Disolución registrada por causa: `examigo_olvido` / `examigo_cupo`. |
| **FIX-S** (19 jul) | Condición de agotamiento de no renovables (comparaba contra el parámetro constante 1000, nunca era `True`); caché `_no_renovables_restantes`; totales de Energy/Security/Social/Esteem en la tabla de pantalla y en el CSV. |
| **FIX-T** (19 jul) | **Persistencia de destino**, restaurada del NetLogo original. Cada agente conserva su destino por necesidad y solo reelige si deja de ser válido. |
| **FIX-U** (19 jul) | **Transmutación condicionada**: un agente solo obtiene Security de otro agente cuando los no renovables se agotaron. |
| **FIX-V** (21 jul) | Apagar el print suelto de formación de amistades (se disparaba cada 100 ticks ignorando el interruptor de diagnóstico). |
| **FIX-W** (21 jul) | `TRANSMUTATION_SWITCH` para encender/apagar la transmutación. |
| **FIX-X** (29 jul) | **Volcado periódico + paro por archivo señal** (recién aplicado, ver §3.1). |

## 3.1 FIX-X, recién aplicado — verificar antes de seguir

Se agregaron dos parámetros a `DEFAULT_PARAMS`:

```python
"FLUSH_CADA_TICKS": 1000,        # 0 = solo al final (comportamiento anterior)
"STOP_SIGNAL_FILE": "DETENER.txt",
```

- `flush_io_buffers(model, verbose=True)` ahora acepta `verbose`; es seguro llamarla varias veces (abre en modo append y escribe encabezado solo si el archivo no existe).
- En el bucle principal de `run_simulation_optimizada`, tras `model.step()`: volcado cada `FLUSH_CADA_TICKS` ticks (silencioso) y comprobación del archivo señal cada 50 ticks; si existe, vuelca y termina limpiamente.

**Compila correctamente pero NO se ha probado en una corrida real.** Primera tarea sugerida: verificarlo con una corrida corta (ver §7 para el arnés de prueba) y confirmar que (a) se generan filas en disco antes del final, y (b) crear `DETENER.txt` detiene la simulación sin pérdida de datos.

---

# 4. PENDIENTES DE CÓDIGO (simulador)

## 4.1 Eliminar el filtro de protección absoluta de muerte

### Qué quiere el usuario (textual)

> "Me parece que el filtro de protección de muerte ya no debe existir en su forma absoluta pues en algún momento lo añadí porque había extinción desde el inicio y resultó ser un problema en otra parte del código, adicionalmente la existencia de redes de amistad y familiares ya inciden directamente en el cálculo de la probabilidad de muerte e, hipotéticamente, al estar autorrealizados, los agentes tienen sus necesidades satisfechas y por tanto, su probabilidad de muerte debe disminuir respecto al resto."

### ⚠️ Instrucción explícita del usuario

**NO convertir la protección en una reducción de probabilidad.** Sus palabras: *"NO CONVERTIRLA EN REDUCCIÓN DE PROBABILIDAD, EL MOTOR ACTUAL DEL CÓDIGO YA CONSIDERA LOS FACTORES QUE PROTEGEN DE LA MUERTE."*

Tiene razón, y está verificado en el código: el cálculo de $R_m$ (riesgo de mortalidad) ya incluye como factores **protectores** (con signo negativo):

```python
familia_factor  = -norm(mi_familiares, familiares_poblacion)   # ~línea 2381
amistad_factor  = -norm(len(self.amigos), amistad_poblacion)   # ~línea 2384
```

más los cuatro factores de necesidades satisfechas (`energia_factor`, `seguridad_factor`, `social_factor`, `estima_factor`), que ya hacen que un agente autorrealizado —el que tiene las cuatro sobre umbral— tenga un $R_m$ menor. **La protección ya está en el motor; el filtro absoluto era redundante y además excesivo.**

### Trabajo concreto

Simplemente **quitar el corto-circuito**. Anclas (verificar con `grep`, los números pueden haberse movido):

- `def _esta_protegido_de_muerte(self):` — ~línea 2935.
- El corto-circuito: `if self._esta_protegido_de_muerte():` seguido de `return` — ~línea 3419, dentro de la evaluación de muerte (`_check_death_hazard_acumulado` o equivalente; localizar con grep).

Pasos sugeridos:

1. Eliminar el bloque `if self._esta_protegido_de_muerte(): ... return`, de modo que **todos** los agentes pasen a la evaluación normal de muerte.
2. **Conservar la función** `_esta_protegido_de_muerte` y `_contar_familia_viva` — no borrarlas; pueden seguir siendo útiles como métrica/diagnóstico y su eliminación tocaría más superficie. Documentar que ya no gobierna la mortalidad.
3. **No añadir ningún factor nuevo a $R_m$.** El usuario fue explícito.
4. Revisar la interacción con la **ruleta rusa de edad ≥100 años**: hoy corre al inicio, **antes** y sin importar la protección (se movió ahí en 2026-02-13 precisamente porque los protegidos de ≥100 años eran inmortales). Al desaparecer la protección, esa precaución deja de ser necesaria, pero **no reubicar la ruleta sin consultar** — su posición actual es correcta y moverla cambiaría el comportamiento otra vez.
5. Etiquetar el cambio como **FIX-Y (eliminación del filtro absoluto de protección de muerte)** y documentar el motivo en el encabezado.

### Consecuencia esperada

Mortalidad mayor y probablemente poblaciones más chicas que las 217–631 observadas. **Esto puede reactivar la extinción**, que es justamente lo que el modelo necesita para que la hipótesis del colapso por recursos sea evaluable. Verificar con una corrida piloto antes de relanzar el OFAT.

### Contexto histórico útil (para la sección de iteración razonada, §6.2)

En el **NetLogo original** (`20260212_1212_filtros_duros_contra_muerte.nlogo`) la protección funcionaba distinto:

- La condición de red era **AND** (padre vivo **Y** hermano vivo **Y** amigo vivo) — línea ~1077: *"Protegido si cumple LAS TRES condiciones simultáneamente"*.
- **Todas** las vías de muerte, incluida la ruleta de ≥100 años, operaban solo sobre `agentes-a-evaluar` = los **no protegidos** (línea ~881). Es decir, la protección era **absoluta**, sin excepción por edad: un protegido de ≥100 años era inmortal.

Al portarlo a Python se hicieron dos cambios de signo opuesto: **AND → OR** (2026-02-13), que volvió la protección mucho más fácil de obtener; y **sacar la ruleta del filtro**, que la volvió menos absoluta. Fue un rebalanceo: se amplió quién se protege pero se cerró la fuga de inmortalidad que eso abría. Eliminar ahora el filtro cierra el ciclo completo de esa iteración.

---

## 4.2 Postulado 5 de Maslow — extracción oportunista en ruta

### Diseño definido por el USUARIO (es su aportación, atribuirla)

Sus palabras textuales:

> "YO SUGIERO QUE EL MANEJO ALTERNADO DE NECESIDADES DEBE CONTINUAR IGUAL. CUANDO UN AGENTE BUSQUE UNA NECESIDAD, DEBE CONSIDERAR EN SU EVALUACIÓN TODOS LOS RECURSOS QUE OBTENDRÁ EN EL TRAYECTO. ESO IMPLICA MODIFICAR EL CÓDIGO PARA QUE CUANDO UN AGENTE PASE POR UN PARCHE DONDE PUEDA OBTENER SATISFACTORES LOS EXTRAIGA."

Y antes, formulándolo conceptualmente:

> "el individuo buscará el satisfactor que maximice el rendimiento de todo el vector de necesidades; es decir, si necesita SATISFACTOR buscará obtenerlo de la fuente que le entregue la mayor cantidad de (ENERGIA, SEGURIDAD, SOCIAL, ESTIMA) al menor costo de (ENERGIA, SEGURIDAD, SOCIAL, ESTIMA)."

**Este diseño es mejor que el que Claude había propuesto** (reponderar todas las necesidades en cada evaluación de destino) porque preserva la jerarquía de prepotencia —que es el corazón de Maslow— y sin embargo hace que la conducta canalice varias necesidades a la vez, que es exactamente el Postulado 5.

### Por qué importa teóricamente

Maslow, Postulado 5: *"Motivated behavior, either preparatory or consummatory, must be understood to be a channel through which many needs may be expressed or satisfied. Usually acts have more than one motivation."*

Estado actual del modelo: cada tick el agente identifica **una** necesidad activa (jerárquica), elige **un** destino y extrae **un** satisfactor. La motivación es compleja *entre* ticks (los agentes oscilan; se midieron ~800 cambios de necesidad activa en 800 ticks) pero **simple dentro** de cada tick. Este cambio cierra esa brecha.

### Los dos componentes a implementar

**(a) Extracción oportunista en ruta.** Cuando el agente se mueve hacia su destino y **pasa por** (o queda sobre) un parche con satisfactores disponibles, debe extraerlos, aunque no sean de su necesidad activa y aunque no sea su destino.

**(b) Evaluación que contemple el trayecto.** Al puntuar un destino candidato, sumar los satisfactores que el agente espera obtener **en el camino**, no solo los del destino final. Esto puede hacer que un destino más lejano gane si la ruta es rica.

### Anclas de código (verificar con `grep`, post-FIX-X)

| Función | Línea aprox. | Papel |
|---|---|---|
| `_motor_busqueda_netlogo` | 4533 | Orquesta: identifica necesidad → conserva/elige destino (FIX-T) → llama a `_ejecutar_busqueda` |
| `_destino_sigue_valido` | 4588 | Añadida por FIX-T (persistencia de destino) |
| `_generar_destinos_candidatos` | 4089 | Lista parches y agentes candidatos por necesidad |
| `_evaluar_destino` | 4192 | **Aquí va el componente (b)**: beneficio/distancia por destino |
| `_seleccionar_mejor_destino` | 4283 | Elige el de mayor conveniencia |
| `_ejecutar_busqueda` | 4321 | Mueve y extrae; hoy solo extrae si `distancia <= 1.5` del destino elegido. **Aquí va el componente (a)** |
| `_move_towards_target` | 3761 | Da el paso de movimiento |

### Guía de implementación sugerida

Para **(a)**, dentro de `_ejecutar_busqueda`, después de `_move_towards_target` y **antes** de la comprobación de llegada al destino: revisar la celda donde quedó el agente y extraer de cualquier satisfactor disponible ahí. Reutilizar la lógica de extracción existente (hay ramas para Energy en `recursos_renovables` y para Security en `recursos_no_renovables`, en las líneas de extracción dentro de `_ejecutar_busqueda`; localizar con `grep -n 'recursos_no_renovables\[posicion\] -= consumo'`).

Cuidados:

- **No romper la contabilidad.** Cada extracción debe (i) sumar al satisfactor del agente, (ii) restar del parche, y (iii) registrar en los contadores correspondientes (`energy_extraida`, `security_extraida`). Ya se verificó que la extracción de no renovables está correctamente pareada (agente ↑ / parche ↓) — no descuadrar eso.
- **`actuo_este_tick`** debe ponerse en `True` si hubo extracción oportunista, porque de ello depende el registro de contactos por actividad (FIX-K/M) y por tanto la formación de amistades.
- **Respetar `TRANSMUTATION_SWITCH` y FIX-U** (transmutación condicionada): la extracción oportunista de un parche no renovable es legítima siempre; lo que sigue restringido es obtener Security **de otro agente** mientras haya no renovables.
- **No duplicar extracción** en el mismo tick sobre el mismo parche si el destino coincide con la celda actual.
- Considerar si hay **tope por tick** (un agente no debería vaciar cinco parches en un tick). Consultar al usuario: probablemente convenga limitar a una extracción oportunista por tick, o al consumo `energiaminima`.

Para **(b)**, en `_evaluar_destino`, añadir al beneficio los satisfactores esperados en la trayectoria. Enfoque simple y suficiente: muestrear las celdas de la línea recta entre `self.pos` y el destino (o los primeros N pasos) y sumar lo disponible, descontado por distancia. **Discutir el método con el usuario antes de codificar** — hay varias formas y él quiere decidir.

Etiquetar como **FIX-Z (extracción oportunista en ruta y evaluación de trayecto — Postulado 5)**.

### Verificación

Además de que compile, medir en una corrida de 800 ticks:

- Que la extracción total suba (más satisfactores obtenidos por tick).
- Que los no renovables se sigan agotando (no romper FIX-S/T/U).
- Que la población no explote de forma absurda: más recursos por trayecto = más supervivencia. **Combinado con la eliminación del filtro de muerte (§4.1), los dos efectos van en direcciones opuestas** — vale medir por separado antes de juntarlos.

---

## 4.3 Consolidar variables de usuario — **NO HACER**

Instrucción explícita del usuario: **"NO LO HAGAS."**

Razón técnica documentada (por si vuelve a surgir): las variables de configuración viven hoy en **cuatro** lugares —`DEFAULT_PARAMS` (líneas ~389-520), la firma del constructor `MaslowModel.__init__`, **34 llamadas** a `kwargs.get(...)` con sus propios defaults, y el menú interactivo (49 parámetros numerados)—. Hay **tres fuentes de verdad conviviendo** y consolidar obligaría a reconciliar 34+ posibles discrepancias una por una; un error cambiaría el comportamiento de una variable en silencio. El costo del riesgo supera el beneficio de comodidad. Queda archivado.

---

## 4.4 Estandarizar el formato de comentarios — **ADELANTE**

El usuario lo pidió así: *"hay varios tuyos muy bien plasmados y muchos más míos que son un desorden"*.

**Plantilla propuesta** (confirmar con él antes de aplicar masivamente):

```python
# ======================================================================
# AAAAMMDD FIX-X (de qué trata en una frase):
# MOTIVO: por qué existía el problema / qué se buscaba.
# CAMBIO: qué se hizo concretamente.
# (opcional) VERIFICADO: cómo se comprobó.
# ======================================================================
```

Reglas:

- Los comentarios ya estructurados (los de Claude, con `FIX-X` + MOTIVO/CAMBIO) sirven de modelo y en general no necesitan tocarse.
- Los comentarios libres del usuario (fechas sueltas, notas cortas, emojis `🆕`, `🚨`) se homogeneizan **preservando íntegro su contenido** — no reinterpretar ni resumir lo que él anotó; solo reformatear.
- **No borrar información** en el proceso. Si un comentario viejo es ambiguo, conservarlo textual y añadir la interpretación aparte marcada como tal.
- Hacerlo **por bloques**, mostrando al usuario un ejemplo antes de aplicar en masa.

Etiquetar como **FIX-AA (estandarización del formato de comentarios)**.

---

## 4.5 Eliminar `SISTEMA_ANTIGUO` — **ADELANTE**

Código muerto verificado. No afecta comportamiento.

Anclas: línea ~1542 (`sistema_referencia = "SISTEMA_ANTIGUO"`) y ~5636 (`else "SISTEMA_ANTIGUO"`). Buscar también `REF_FIJA` / `REFERENCIA_FIJA` y `cohortes_referencia`.

Por qué es muerto: la rama `SISTEMA_ANTIGUO` solo se activa **si el modelo no tiene `cohortes_referencia`**, pero el modelo **siempre** las crea al inicializar (se ve en consola: "REFERENCIA FIJA CREADA"). Y cuando cayera ahí, no calcula nada: pone todas las referencias en **0**. Sustituyó a un método previo que determinaba "fase según muertes acumuladas", ya inexistente; quedó solo la etiqueta y los ceros por compatibilidad.

Trabajo: eliminar la rama y dejar `REFERENCIA_FIJA` como único sistema, ajustando la columna `Sistema_Referencia` del CSV y de la tabla en pantalla. **Cuidado:** el analizador puede leer esa columna — verificar en `20260721_maslow_analytics_integrado.py` antes de cambiar el valor emitido, y actualizar ambos de forma consistente.

Etiquetar como **FIX-AB (eliminación de SISTEMA_ANTIGUO)**.

---

# 5. LOS POSTULADOS DE MASLOW FRENTE AL MODELO

Base: **Maslow, A. H. (1943). "A Preface to Motivation Theory." *Psychosomatic Medicine*, 5(1), 85-92.** El PDF está entre los adjuntos. Contiene 12 postulados numerados más un apéndice donde resume la jerarquía de cinco niveles. **Hay que añadir esta cita a `referencias.bib`** (hoy la tesis cita `dunbar1996grooming`, `Dunbar1996`, `CIPRES1990`, entre otras; verificar si Maslow 1943 ya está).

## 5.1 Mapeo verificado postulado por postulado

| # | Postulado (síntesis) | Estado en el modelo |
|---|---|---|
| 1 | El individuo es un todo integrado | ✅ **Cumple.** Los agentes son individuos, no necesidades sueltas. |
| 2 | No tomar un impulso somático parcial (el hambre) como paradigma | ✅ **Cumple.** Cuatro necesidades jerárquicas, no un impulso único. |
| 3 | Motivación inconsciente además de consciente | ⚠️ **Parcial.** Ver §5.2. |
| 4 | Distintos caminos culturales al mismo fin | ⚠️ **No implementado.** Cada necesidad tiene un satisfactor fijo. Candidato a la "capa cultural" (§5.3). |
| 5 | Una conducta canaliza múltiples necesidades | ❌ **No cumple hoy** → lo resuelve §4.2. |
| 6 | Casi todo estado del organismo es motivante | ⚠️ **Parcial.** Ver §5.2. |
| 7 | Animal perpetuamente deseante; jerarquía de prepotencia | ✅ **Cumple.** Es el corazón del modelo. |
| 8 | No listas atomistas de impulsos | ✅ **Cumple.** Categorías jerárquicas, no lista plana. |
| 9 | Clasificar por metas, no por impulsos instigadores | ✅ **Cumple.** Ver §5.3 — corrección importante. |
| 10 | Teoría antropocéntrica, no animalcéntrica | ✅ **Cumple.** Agentes humanos, con familia y cultura material. |
| 11 | El campo/entorno importa, con interpretación dinámica | ✅ **Cumple** (y bien): grid, parches, densidad, penalizaciones. |
| 12 | Considerar también respuestas parciales o segmentales | ⚠️ **Parcial.** No hay disociación ni respuestas segmentales. |
| — | Jerarquía de 5 niveles del apéndice | ✅ **Cumple los cinco**, incluida autorrealización (ver §5.4). |

## 5.2 Postulados 3 y 6 — posición del usuario (atribuir)

Sus palabras:

> "el 3 no tiene sentido al ser un ABM, salvo que le metiera IA a cada agente lo que está ahora fuera de mi alcance; El Postulado 6 está amarrado con el Postulado 3 pues salvo su edad, ubicación, niveles de necesidades y satisfacción de cada agente, no hay más en el 'organismo' (agente) que pueda formar parte de su estado ¿o sí?"

**Respuesta verificada en el código: sí hay más.** Cada agente carga además:

- `riesgo_acumulado_muerte` y `presion_acumulada_reproduccion` (hazards acumulados)
- `autorealizada`
- red: `parent`, `children`, `hermanos`, `amigos`, `contactos` (frecuencias de reencuentro)
- historial de intercambio: `security_extraida`, `energy_recibida`
- rol emergente truck/wrench (donador/receptor)
- umbrales personales por necesidad
- `destinos_persistentes` (desde FIX-T)

**Distinción conceptual que conviene dejar clara en la tesis:**

- **Estado motivante** (lo que pide el Postulado 6): algo que *impulsa conducta de búsqueda*.
- **Modulador de resultados**: algo que altera probabilidades sin que el agente actúe por ello.

Los hazards acumulados son lo segundo. **Y aquí hay un argumento válido, aportado por el usuario:** son determinantes que operan sobre el organismo **sin estar representados para él** — funcionalmente, factores inconscientes. Eso permite sostener que el **Postulado 3 se cumple parcialmente**, no que está ausente. El matiz honesto: en Maslow lo inconsciente *motiva conducta*; aquí solo *condiciona desenlaces*.

**Sobre aislamiento relacional:** no existe como estado explícito. Hubo un `aislamiento_factor` en $R_m$ que se **eliminó el 2026-02-09** y se sustituyó por `amistad_factor`. Hoy el aislamiento entra **inversamente** (menos amigos → mayor riesgo de muerte) pero no motiva búsqueda. Mismo caso que los hazards. **Candidato natural para cumplir el Postulado 6**: convertir el aislamiento relacional o el rol de donador crónico en estados que motiven conducta — es el equivalente del "sentirse rechazado" que Maslow usa justamente como ejemplo de estado motivante en sí. Está al alcance, sin IA.

## 5.3 Postulados 9 y 10 — CORRECCIÓN IMPORTANTE

Claude había afirmado en la sesión que el modelo **violaba** estos postulados, clasificando por conducta/objeto-meta. **El usuario lo corrigió y tenía razón:**

> "No estoy clasificando ni la motivación ni la conducta, clasifico la necesidad y sus satisfactores, de forma genérica y conceptual a fin de operativizar la dinámica."

Maslow objeta clasificar por **impulsos, conductas u objetos-meta**, y prescribe clasificar por **metas fundamentales** (Postulado 9: *"Classifications of motivations must be based upon goals rather than upon instigating drives"*). El modelo clasifica **necesidades** —que son precisamente esas metas— y los satisfactores son la operacionalización del camino. Maslow mismo dice que *"los caminos hacia esos fines se determinan localmente en la cultura específica"*.

**Conclusión: el modelo CUMPLE los postulados 9 y 10.** Van en la columna de cumplidos, no en limitaciones. **No repetir el error en la redacción.**

El usuario añade que las cadenas interconectadas de metas serían inevitablemente costosas, aunque *"podría servir como una capa 'cultural'"* — anotarlo como línea futura, ligado también al Postulado 4.

## 5.4 Autorrealización — CORRECCIÓN IMPORTANTE

Claude afirmó que el nivel de autorrealización **no estaba** implementado. **Falso; el usuario lo corrigió.** Verificado en código:

- `_actualizar_autorealizacion_binaria` (~línea 3026), se recalcula **cada tick**.
- `self.autorealizada = base_satisfecha`, donde `base_satisfecha` = las cuatro necesidades simultáneamente sobre su umbral personal.
- `satisfactores["SelfAct"]` = 100.0 si autorrealizado, 0.0 si no. **Es binaria** (viene del NetLogo `20251014_1921_Autorrealización_binaria`, donde se descartaron versiones graduales previas).
- Hoy es la primera condición del filtro de protección de muerte — **eso desaparece con §4.1**, pero la autorrealización sigue existiendo y sigue influyendo vía los factores de necesidades en $R_m$.

**Matiz fiel a Maslow:** la autorrealización no se *busca* como las otras cuatro (no hay "recursos de autorrealización" que extraer); **emerge** cuando las inferiores están satisfechas. Eso es exactamente lo que Maslow describe. Redactarlo así.

## 5.5 "Constante, interminable, fluctuante y compleja"

Maslow, Postulado 6: *"motivation is constant, never ending, fluctuating and complex"*. Evaluación del modelo:

- **Constante e interminable** ✅ — el metabolismo decae cada tick; no hay estado terminal de satisfacción; la autorrealización se pierde en cuanto cae una necesidad.
- **Fluctuante** ✅ — medido: ~800 cambios de necesidad activa en 800 ticks (Social→Energy 227, Energy→Social 219, Energy→Security 136, Security→Social 84, Security→Energy 55, Social→Security 47, Energy→Esteem 3, Esteem→Energy 1).
- **Compleja** ⚠️ **parcial** — compleja *entre* ticks, simple *dentro* de cada tick. **§4.2 cierra esta brecha.** Es el argumento más fuerte para implementarlo.

## 5.6 Entregable de §5

Una **subsección nueva de la tesis** (sugerencia: en el capítulo de metodología o como sección propia antes de Limitaciones) que recorra los 12 postulados y su estado en el modelo, con:

- La cita a Maslow 1943 y citas textuales breves de los postulados relevantes.
- La tabla de §5.1.
- Las posiciones del usuario **atribuidas explícitamente** (§5.2, §5.3) — es su requisito de autoría.
- Lo no cumplido, en Limitaciones, con la formulación honesta de por qué (ABM sin IA por agente para el 3; costo computacional y capa cultural futura para el 4; ausencia de respuestas segmentales para el 12).

---

# 6. PENDIENTES DE DOCUMENTOS

## 6.1 Sección de postulados de Maslow → ver §5.6

## 6.2 Iteración de diseño razonada — sección de tesis y/o ensayo aparte

El usuario quiere desarrollar esto explícitamente:

> "Me parece que debemos trabajar en la iteración de diseño razonada, pues tengo varios códigos con las iteraciones cargadas y me interesa que se desarrolle el punto, ya sea en la tesis o en un artículo/ensayo."

**Tesis del apartado:** el modelo no se diseñó de una vez; su forma actual es el resultado de una secuencia de decisiones documentadas, cada una motivada por un comportamiento observado que no cuadraba. Eso es metodológicamente valioso y raramente se publica.

**Casos ejemplares ya documentados y verificados** (materia prima del apartado):

1. **La protección de muerte: NetLogo → Python → eliminación.** AND absoluto → OR con fuga de inmortalidad → OR con techo de edad → eliminación por redundancia con $R_m$. Tres rebalanceos y un descarte. Ver §4.1 para el detalle verificado.
2. **La amistad: de umbral fijo a mecanismo emergente.** 5 contactos fijos → contacto por co-presencia → por actividad → por **episodio de encuentro**; umbral fijo → **percentil emergente**; permanente → con **olvido**; sin tope → **cupo Dunbar emergente por deciles**. Y dentro de eso, FIX-R14: derivar el cupo de amigos formados creaba un círculo vicioso que lo colapsaba a 1; derivarlo de **socios únicos** lo resolvió.
3. **Los seis meses de amistades en cero (FIX-N/O).** Un `_agentes_dict` que se creaba vacío y nunca se poblaba mantuvo inertes la formación de amistades **y** la protección familiar desde enero de 2026. Caso de estudio sobre validación de mecanismos en ABM: el modelo corría, producía series plausibles y publicables, y un mecanismo central estaba muerto.
4. **La persistencia de destino perdida en la traducción (FIX-T).** El NetLogo la tenía (variables `destino-energia`/`-seguridad`/`-estima`, recálculo solo si el destino deja de ser válido, bucle multi-paso). Al portar a Python quedó la variable `destino_elegido` pero se perdió la lógica: se sobrescribía cada tick. Consecuencia: los agentes nunca alcanzaban parches que requerían varios pasos. Caso de estudio sobre **pérdidas silenciosas en la migración entre plataformas de simulación**.
5. **El diagnóstico de los no renovables (FIX-S/T/U).** Cadena de hipótesis falsadas una tras otra: ¿parches inaccesibles? no (visión 30 en grid 30×30). ¿bloqueo jerárquico en Energy? no (98.8% pasaba). ¿bucle de intercambio? no. ¿extracción rota? no (40 de 40 extracciones correctas). ¿destino lejano? no (distancia media 1.58). **Causa real:** el 97.6% de las veces el destino elegido para Security era otro **agente**, no un parche — la "transmutación" volvía prescindibles los no renovables. Excelente material narrativo sobre depuración de un ABM: **cinco hipótesis plausibles descartadas con instrumentación antes de dar con la causa.**
6. **La condición de agotamiento que nunca era verdadera (FIX-S1).** `self.model.RecursosNoRenovables <= 0` comparaba contra el **parámetro constante** (1000), no contra el stock. Siempre `False`. Un carácter de diferencia conceptual, meses de comportamiento distorsionado.

**Insumo adicional:** `changelog_maslow_v3.md` tiene la genealogía completa reconstruida por diff, incluidas las versiones NetLogo (`20251014`, `20260212`) y la rama Python desde `20260317`. El usuario tiene además los códigos de las iteraciones cargados y puede aportar más.

**Decisión abierta:** ¿sección de tesis, ensayo/artículo aparte, o las dos cosas (sección corta en tesis + artículo extenso)? **Preguntarle.** Si es artículo, considerar que hay literatura afín donde encajaría (ver §8).

## 6.3 Reflejar E8 (transmutación off) en tesis y guía

`TRANSMUTATION_SWITCH` (FIX-W) ya existe en el código y **E8 ya está en la checklist** como corrida #7 (idéntica a E1 con `TRANSMUTATION_SWITCH=False`, para aislar el efecto de la transmutación).

**Falta:** en `main.tex`, la tabla de escenarios del capítulo de diseño experimental todavía no incluye E8; y en `Guia_Escenarios_Simulacion.md` la tabla de escenarios tampoco. En la tesis la transmutación aparece hoy solo como **línea futura**. Hay que promoverla a **factor del OFAT actual** en ambos documentos, con su justificación (aislar el efecto de la vía agente-a-agente sobre el agotamiento de no renovables).

Razonamiento OFAT que se acordó, para redactarlo: el baseline debe ser el comportamiento **pleno/recomendado** (transmutación condicionada activa, `True`), y el escenario de contraste **desactiva** el factor. En OFAT se parte del comportamiento completo y se apaga una cosa a la vez, no al revés. Por eso `True` sigue siendo el default del código.

## 6.4 Recorte de edades a 5/25/45 — confirmar y propagar

**Estado: propuesto por Claude, el usuario dijo "ADELANTE CON TODO" pero conviene confirmarlo explícitamente** porque cambia el diseño experimental.

Situación: el barrido original era 5/15/25/35/45 (paso 10) = 50 simulaciones por escenario, y está tomando demasiado tiempo. El usuario propuso o recortar edades o bajar la duración de 25 a 10 años.

**Recomendación dada (y su razón): recortar edades, NO la duración.** Los 9,125 ticks (25 años) son sustantivamente necesarios — en la corrida larga analizada, la inflexión de la curva logística caía cerca del tick 9,500; con 10 años se cortaría antes de que el sistema alcance su régimen. Las edades, en cambio, son puntos de una curva: con **5/25/45 (paso 20)** se conserva el gradiente completo (pre-reproductivo / fundacional / fértil tardío) y se baja a **30 simulaciones** por escenario, 40% menos tiempo. **Las 10 réplicas por edad NO se recortan** — es lo único que sostiene la prueba de Mann-Whitney; con n=5 el p mínimo alcanzable es ~0.008 y el ruido lo tapa.

Ventaja adicional: E1 **ya tiene 4+3+3 = 10 réplicas completas** en esas tres edades.

**Trabajo:** actualizar `Checklist_Simulaciones.md` (menú: mín 5, máx 45, **paso 20**; simulaciones 30; bloques 10) y las tablas de `Guia_Escenarios_Simulacion.md` y de `main.tex`.

**Nota sobre el menú:** el simulador pide *número de simulaciones*, *número de bloques* (= réplicas por valor de la variable independiente), y luego la variable independiente (**28** = `edad_objetivo`), método **1** (rango), mín/máx/paso. Los valores se reparten **cíclicamente** entre las simulaciones.

## 6.5 Justificar el uso de Wikipedia en el Apéndice A

Pendiente arrastrado. La tesis usa Wikipedia de forma intencional en el Apéndice A y hay que justificarlo explícitamente (por ejemplo: como fuente de definiciones operativas de dominio público, o como referencia de divulgación deliberada, no como autoridad científica). **Revisar el Apéndice A de `main.tex` y consultar al usuario cuál era su intención**, ya que la decisión fue suya.

## 6.6 Resultados y conclusiones — BLOQUEADO

Requiere el OFAT re-ejecutado. **No redactar hallazgos sin datos.** El capítulo actual de resultados describe corridas previas a FIX-O y por tanto **inválidas** (protección familiar muerta, cero amistades emergentes, no renovables sin agotarse).

Cuando haya datos, integrar además las ideas conceptuales del usuario (§7.2 de este documento), que ya están escritas y le pertenecen.

---

# 7. MATERIAL CONCEPTUAL DEL USUARIO (atribuir en la tesis)

Estas son aportaciones **suyas**, en sus palabras. Deben aparecer en la tesis atribuidas a él, con el desarrollo que corresponda. Ubicación sugerida entre paréntesis.

1. **(Marco teórico)** *"Es curioso que Maslow propone evaluar el fenómeno de la motivación (y por tanto, del comportamiento) desde una perspectiva integral del ser humano, del mismo modo que las ciencias de la complejidad en lo general y el modelado basado en agentes lo hacen. El propio Maslow prevé la motivación, a través de su parte visible, el comportamiento, como una propiedad emergente de la interacción de diferentes necesidades, sin mencionar explícitamente 'propiedad emergente'."*

2. **(Discusión / trabajo futuro; y fundamento de §4.2)** *"También dice que aislar 'algo importante' para estudiarlo no es correcto, porque un 'algo importante' tiene interacción dinámica con otros 'algo importante'. Puedo interpretarlo como una guía en la actualización del modelo, pues el individuo buscará el satisfactor que maximice el rendimiento de todo el vector de necesidades."*

3. **(Metodología)** *"En su segundo postulado, además, sugiere el uso de análisis (general a lo particular) además de síntesis (de lo particular a lo general), pues es la solución de problemas no triviales como son los sistemas dinámicos. Equipara los síntomas en una psicopatología a los deseos cotidianos, que a través de un análisis profundo, revelan objetivos. La motivación es la búsqueda de deseos finales"* (el ejemplo de Maslow: se quiere dinero para tener un auto, y el auto para no sentirse inferior a los vecinos, y eso para conservar el respeto propio y ser querido).

4. **(Conclusiones)** *"La motivación humana es el territorio natural de las ciencias de la complejidad. En el nivel interior y del exterior del individuo."*

**Reparto sugerido** (discutir): (1) y (3) en marco teórico y metodología, porque son la justificación de fondo del enfoque; (2) en discusión/trabajo futuro, porque es una directriz de rediseño; (4) en conclusiones, porque es la síntesis que solo se puede afirmar después de haber modelado.

---

# 8. ARNÉS DE PRUEBA (para verificar cambios de código)

Patrón que funcionó bien en la sesión: correr el simulador en proceso, silenciando su salida, e inspeccionar el estado final. Adaptar según el cambio.

```python
import importlib.util, sys, os
sys.stdout = open(os.devnull, 'w')          # silenciar la consola del simulador
spec = importlib.util.spec_from_file_location('sim', '/ruta/al/simulador.py')
m = importlib.util.module_from_spec(spec); sys.argv = ['x']; spec.loader.exec_module(m)

p = dict(m.DEFAULT_PARAMS)
p['MAX_TICKS'] = 800; p['LIMIT_BY_MAX_TICKS'] = True
p['edad_objetivo'] = 25.0; p['normalizacion_tipo'] = 'percentiles'
model = m.MaslowModel(**p); model._max_steps_configurado = 800
model.sim_start_time = 't'; model.sim_id_actual = 1; model._io_buf = {}

for i in range(800):
    model.step()

nr  = sum(model.recursos_no_renovables.values())
pob = len([a for a in model.schedule.agents if a.is_alive])
sys.stdout = sys.__stdout__
print('no renovables:', round(nr), '| poblacion:', pob)
```

Notas:

- **800 ticks tardan varios minutos.** Con 400 se detectan errores de ejecución; para efectos demográficos hacen falta más.
- Para instrumentar sin ensuciar el entregable: copiar el simulador a `/tmp/`, parchear la copia y medir ahí. **Nunca instrumentar el archivo de entrega.**
- Contadores de diagnóstico útiles ya presentes: `model._dbg_nren` (FIX-S5, extracción de no renovables). Se activan solo si el atributo existe; son inertes en producción.
- Para probar FIX-X: usar `FLUSH_CADA_TICKS` bajo (p. ej. 100) y verificar que aparecen filas en los CSV antes de terminar; y crear el archivo señal a mitad de corrida.
- Aplicar parches con un script Python que verifique que el `old_str` aparece **exactamente una vez** antes de reemplazar, y reportar fallos sin escribir. Ese patrón evitó varios errores en la sesión.
- **Compilar siempre** (`python3 -m py_compile`) tras cada tanda de cambios.
- Verificación de una corrida terminada, sobre `relaciones_ACUMULADO_*.csv`: debe haber `amigo` con `tick > 0` (amistades emergentes); `examigo_cupo` puede ser 0 legítimamente (si el olvido mantiene a los agentes bajo su cupo, el cupo casi no actúa); y `relaciones_S*.csv` debe quedar vacío (merge completo).

---

# 9. ANTECEDENTES EN LA LITERATURA (para situar el trabajo)

Búsqueda ya realizada. Trabajos afines confirmados, útiles para el marco teórico, el estado del arte y para ubicar dónde está la contribución:

**Casi idénticos al mecanismo de amistad:**

- **Gray, Cintrón et al. (2009), "Agent-based model for friendship in social networks", Phys. Rev. E** — formación de amistades por frecuencia de encuentros e interés mutuo; reproduce clustering y distribución de grados. Antecedente directo del mecanismo por reencuentro.
- **"Social Network Analysis and Validation of an Agent-Based Model" (2023)** — mecanismo de olvido casi idéntico: requiere interacciones repetidas para hacerse amigos (barren umbrales de 1 a 8) y la fuerza decae si dejan de interactuar. **Su umbral es fijo; el de esta tesis es emergente por percentil — ahí está la diferencia.**
- **Cooke & Lutz (2024), "Dunbar's Number in Motion"** — ABM de formación de círculos de Dunbar por movimiento espacial, con presupuesto de tiempo social; compara Lévy flight vs. random walk.

**Maslow + ABM:**

- **ASSOCC (Dignum et al.)** — el marco más citado de necesidades tipo Maslow en ABM, construido para evaluar intervenciones de salud pública en pandemia. Es la rama Maslow-ABM que llegó más cerca del uso práctico.
- **AgentSociety (2026)** y modelos GABM con LLM — integran Maslow como capa motivacional; estado del arte actual.
- **Qin Yang, "Robot's Need Hierarchy" / SASS** — Maslow en robótica de enjambre; menos afín pero muestra la generalidad del enfoque.

**Clave para la validación demográfica:**

- **Stevenson (2021), "Agentization of Two Population-Driven Models"** — argumenta que el supuesto de mezcla homogénea impide predecir extinciones por **agotamiento local** de recursos. **Justifica por qué un ABM espacial captura algo que los modelos agregados (logístico, Lotka-Volterra) no pueden** — apoyo directo para la discusión sobre el ajuste logístico.
- **Soay sheep** (Clutton-Brock & Pemberton) y **mouflon θ-Caughley** — dinámica de dos fases (irrupción + inestabilidad por sobrepastoreo), análoga al crecimiento→colapso por agotamiento. El mouflon da parámetros concretos (rm=0.29, K=473).
- **"Resource and population dynamics in an agent-environment interaction model"** — agentes que recolectan de parches, con tamaño poblacional y distribución de recursos emergentes; hallazgo contraintuitivo: menos acceso a recursos o mayor gasto metabólico puede dar **mayor** población.

**Dónde está la contribución de esta tesis:** no en "Maslow en ABM" (existe), ni en "amistad por encuentros" (existe), ni en la validación demográfica (existe), sino en **la combinación de las tres con umbrales sociales enteramente emergentes por percentil** —formación, olvido y cupo derivados de la distribución poblacional del momento— en lugar de constantes fijas. En la literatura revisada, todos usan umbrales fijos.

**Sobre aplicaciones prácticas:** la rama aplicada (Covasim en Victoria, Australia, usado realmente para política pública; ASSOCC) demuestra que el enfoque puede informar decisiones. Los trabajos más afines a esta tesis (Gray, Cooke & Lutz, el de validación de 2023) **no reportan aplicaciones prácticas**: son teórico-exploratorios, igual que este. Dato de contexto: una revisión sistemática de ABMs de COVID encontró que solo ~2% describía un marco de validación completo y ~40% compartía código.

**Nota sobre monetización (interés declarado del usuario):** quiere volver el modelo aplicable y monetizable, y considera que puede ser predictivo explicitando probabilidades de un número estadísticamente representativo de simulaciones. **Advertencia que ya se le dio y conviene sostener:** más réplicas dan probabilidades estables *dentro del mundo del modelo*, no predicciones sobre el mundo real; el paso a predictivo requiere **calibración contra datos reales**. Tiene en mente **Isle Royale** (lobos y alces, lago Superior; censos anuales desde 1958, datos públicos). Ojo: Isle Royale es un sistema depredador-presa de dos especies y el modelo es de una sola población que extrae recursos — **el ángulo viable es calibrar contra la serie de alces sola**, tratando la depredación como mortalidad exógena, apoyándose en que el 46% de los alces examinados murió de desnutrición y que por cada alce matado por lobos entre uno y tres murieron de hambre. Eso sí es la mecánica del modelo.

---

# 10. ORDEN DE TRABAJO SUGERIDO

1. **Verificar FIX-X** (volcado periódico y paro por señal) con una corrida corta. Es lo que el usuario necesita para relanzar sin perder trabajo ante un reinicio. §3.1 y §8.
2. **Confirmar el recorte de edades** a 5/25/45 y propagarlo a checklist y guías (§6.4). Barato y desbloquea las corridas.
3. **Resolver la decisión abierta (A) o (B)** de §1.3 sobre invalidar las réplicas existentes. **No avanzar a los pasos 4 y 5 sin esto.**
4. **FIX-Y (eliminación del filtro absoluto de protección de muerte)** — §4.1. Sencillo de aplicar, fuerte en consecuencias. Medir en piloto.
5. **FIX-Z (extracción oportunista en ruta — Postulado 5)** — §4.2. El de mayor valor teórico. Discutir el método de evaluación del trayecto antes de codificar. Medir por separado del paso 4.
6. **FIX-AB (eliminar SISTEMA_ANTIGUO)** y **FIX-AA (estandarizar comentarios)** — §4.5 y §4.4. Sin riesgo de comportamiento; hacerlos cuando el modelo esté quieto, no en medio de cambios de motor.
7. **Documentos:** sección de postulados de Maslow (§5.6), E8 en tesis y guía (§6.3), Wikipedia en Apéndice A (§6.5).
8. **Iteración de diseño razonada** (§6.2) — decidir formato con el usuario.
9. **Resultados y conclusiones** (§6.6) — solo con el OFAT re-ejecutado.

---

# 11. RECORDATORIOS FINALES

- **Discutir cada cambio antes de aplicarlo.** El usuario interrumpió una tanda de cambios en cadena precisamente por esto.
- **Etiquetar cada fix con su descripción entre paréntesis**, siempre.
- **No inventar resultados.** Si falta un dato, decirlo y pedirlo.
- **Atribuir al usuario sus aportaciones conceptuales** (§7, §5.2, §5.3, §4.2). Es un requisito explícito suyo, ligado a la autoría de su tesis.
- **Claude se equivocó tres veces en la sesión** en afirmaciones sobre el código (dijo que la autorrealización no existía; que el modelo violaba los postulados 9-10; y sostuvo dos hipótesis falsas sobre la causa del no-consumo de recursos antes de instrumentar). El usuario corrigió las tres. **Verificar en el código antes de afirmar**, y no dar por buena ninguna afirmación de este documento sobre el código sin comprobarla con `grep`.
- Los **números de línea de este documento son aproximados** y se desplazan con cada cambio. Usar `grep` con los nombres de función como ancla.
