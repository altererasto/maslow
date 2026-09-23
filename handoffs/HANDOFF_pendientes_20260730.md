# HANDOFF — Pendientes y decisiones al 30 jul 2026

**Edgar Erasto Rodríguez Martínez — MCC UACM**
**Sustituye a `HANDOFF_pendientes_20260729.md`.** Ese documento sigue siendo válido en todo lo que este no contradice; aquí se registran las decisiones tomadas el 30 de julio y el trabajo derivado de ellas.

---

## 0. Cómo usar este documento

Este archivo es el punto de entrada de la siguiente sesión de trabajo. Se escribió al cerrar una sesión de análisis en la que **no se operó ningún cambio de código**: todo lo que sigue está decidido pero no implementado.

Orden de lectura sugerido: §1 (estado), §2 (decisiones cerradas), §3 (cambios a operar), §4 (plan por tandas), §5 (documentos), §6 (lo que sigue abierto).

---

## 1. Estado del proyecto

### Archivos vigentes

| Archivo | Líneas | Estado |
|---|---|---|
| `20260729_MaslowSimulacion_optimizado.py` | 9,289 | Simulador. Incluye FIX-X sin probar. |
| `20260721_maslow_analytics_integrado.py` | 3,444 | Analytics. Sin cambios pendientes aplicados. |
| `main.tex` | 1,401 | Tesis. |
| `referencias.bib` | 359 | Bibliografía. |
| `Checklist_Simulaciones.md` | 72 | Por actualizar. |
| `Guia_Escenarios_Simulacion.md` | — | Versión 20260721. Por actualizar. |
| `Guia_Analytics.md` | 139 | Por actualizar. |
| `changelog_maslow_v3.md` | 229 | Por actualizar. |

Versiones NetLogo de referencia disponibles: `20250223_1837`, `20250503_1220`, `20250616_0500`, `20251109_2145`.

### FIX-X (volcado periódico + paro por archivo señal)

Presente y verificado por inspección en `DEFAULT_PARAMS` (líneas 733-742), constructor (5313-5314) y bucle principal (8325-8328). Parámetros: `FLUSH_CADA_TICKS: 1000`, `STOP_SIGNAL_FILE: "DETENER.txt"`.

**No se ha probado en corrida real.** Prueba pendiente: corrida corta con `FLUSH_CADA_TICKS=100`, creando `DETENER.txt` a media corrida. Se hará dentro de la Tanda 1 (§4).

---

## 2. Decisiones cerradas el 30 jul 2026

### 2.1 Malla de edades

**Recorte a 5/25/45 CONFIRMADO.** Propagar a `Checklist_Simulaciones.md`, `Guia_Escenarios_Simulacion.md` y `main.tex`.

### 2.2 Decisión A/B sobre las 20 réplicas OFAT

**Resuelta: se conservan.** Servirán para contrastar el comportamiento del modelo antes y después del paquete de cambios que maximiza el vector de satisfactores y apaga la protección de muerte.

Consecuencia metodológica: el contraste es **de paquete**, no de mecanismo individual. Debe declararse así en la tesis. No es posible atribuir un efecto observado a un cambio concreto con este diseño; para eso haría falta un OFAT sobre los cambios mismos.

### 2.3 FIX-Y — protección de muerte

**Apagar, no eliminar.** El bloque que invoca `_esta_protegido_de_muerte()` se comenta; la función y `_contar_familia_viva()` se conservan intactas.

Razones para conservarla: es el objeto exacto del contraste antes/después; `_contar_familia_viva` alimenta factores de Rm/Rr; y su justificación teórica (Holt-Lunstad et al. 2010) ya está en la tesis, de modo que el código apagado documenta la iteración de diseño.

No se toca la ruleta de mortalidad de agentes ≥100 años. No se añaden factores a Rm.

### 2.4 SISTEMA_ANTIGUO (FIX-AB)

**No eliminar.** Dejar la rama comentada, apagada. Verificar antes qué hace el analytics con la columna `Sistema_Referencia`.

### 2.5 Movimiento

| Aspecto | Decisión |
|---|---|
| Pasos por tick | **Uno**, para toda necesidad. No se restaura el multi-paso. |
| Geometría | **Diagonal**, no tipo torre. |
| Costo | Sobre **todo el vector** de satisfactores, no solo Energy. |
| Proporciones del costo | Las mismas del metabolismo: Energy 1.0, Security 0.08, Social 0.06, Esteem 0.04 (× `disminucion`). |
| Unidad de cobro | **Por parche**, no por tick. Con un paso por tick coinciden, salvo cuando el sorteo de velocidad falla y el agente no se mueve: ahí no debe haber costo. |
| Métrica de distancia | **Chebyshev**, `max(|dx|,|dy|)`. |

**Hallazgo que motiva lo anterior.** El NetLogo `20251109` tiene un bucle `while` con `pasos-max 3` en `buscar-energy` (línea 391) y `buscar-seguridad` (línea 622); Estima y Social nunca lo tuvieron. Además el movimiento NetLogo es diagonal (`face` + `fd` en coordenadas continuas). Ambas cosas se perdieron al traducir a Python, junto con FIX-T y FIX-O. Se decide **no** restaurar el multi-paso, pero sí la diagonal.

**Por qué Chebyshev.** Con paso diagonal, un tick avanza en ambos ejes simultáneamente: de (0,0) a (3,5) son 5 ticks, no 5.83. La euclidiana mide una recta continua que el agente no puede recorrer, y subestima sistemáticamente el costo de los destinos diagonales.

### 2.6 Extracción e interacción oportunistas en ruta (Postulado 5)

- El agente **evalúa en cada parche de tránsito** qué le conviene extraer o intercambiar allí, en lugar de ejecutar lo que evaluó al fijar el destino.
- Extracción: renovables y no renovables, aunque no sean su necesidad activa. Tope de una extracción por tick. Respetar FIX-U (transmutación condicionada).
- Interacción con agentes presentes en la celda: **solo con la red** (padre/hijo, hermanos, amigos). Afecta Social y Esteem.
- Debe encenderse `actuo_este_tick = True` en ambos casos (ver §3, punto 7).

**Verificado:** ninguna versión NetLogo recogía recursos en tránsito. Lo que hay tras el `fd` es `actualizar-visitas`, que solo registra el paso por el parche y alimenta `parches_transito_*.csv`. La extracción siempre estuvo dentro del `if distance destino <= 1`. Comprobado en `20250503`, `20250616` y `20251109`. Es decir, la extracción oportunista es una **adición nueva**, no una restauración.

### 2.7 Evaluación de destino

Procedimiento acordado:

1. El agente requiere un satisfactor.
2. Identifica destinos candidatos que lo tengan.
3. **Preselección barata:** los ordena por beneficio/costo del destino solo.
4. **Evaluación detallada** del trayecto completo, celda por celda, únicamente para los mejores `RUTAS_A_EVALUAR` candidatos. **Valor base: 3.** Parámetro de configuración.
5. Los satisfactores obtenibles en las celdas intermedias se suman con signo positivo.
6. Se cuenta el número de parches entre origen y destino y se calcula el costo del trayecto sobre el vector completo.
7. Se elige el destino con mayor (beneficio − costo).

**Ponderación:** se usa la **normalización por percentiles ya existente en el modelo**, aplicada a los cuatro satisfactores antes de sumarlos. Esto resuelve el problema de escalas — Energy se mide en múltiplos de `energiaminima` mientras Social y Esteem viven en 0-100, de modo que una suma "sin ponderar" en realidad ponderaría por la escala de cada variable.

Nota: en una suma, el orden de los sumandos no altera el resultado. Recorrer "de Esteem hacia Energy" no cambia nada. Si se quisiera que la jerarquía de Maslow pesara en la evaluación, eso sería una ponderación adicional y habría que declararla como tal. **No se implementa por ahora.**

### 2.8 Factores de vínculo — unificación

Hay dos escalas distintas en el código:

| Vínculo | `interact()` (línea ~3953) | `_evaluar_destino` (línea ~4250) |
|---|---|---|
| padre/hijo | 0.4 | ×2.0 |
| hermanos | 0.3 | — |
| amigos | 0.2 | ×1.5 |
| ninguno | 0.1 | ×1.0 |

**Decisión: prevalecen los valores de `_evaluar_destino`.** Ajustar `interact()` a esa escala. Documentar el cambio y la razón.

Advertencia a conservar en la documentación: el factor escala también el cambio de Estima, cuyo signo es aleatorio. Un vínculo fuerte **amplifica también el daño** — interactuar con un familiar puede restar cuatro veces más Estima que hacerlo con un desconocido.

### 2.9 Estima

**Se queda como está.** Hoy proviene de cuatro fuentes: `interact()` (línea 4010, escalada por vínculo, pero un desconocido también la otorga), reproducción (línea 3590), dote al nacer (líneas 2033-2039) y el metabolismo la resta (línea 3907). No se restringe a la red.

### 2.10 Registro de trayectos

Nuevo archivo `trayectos_ACUMULADO_*.csv`. Guarda el vector esperado al fijar destino y el vector realmente obtenido al llegar, para medir el **error de anticipación**.

Columnas acordadas:

- `Tick`, `Agente_ID`
- `Num_Amigos`, `Padre_Vivo`, `Num_Hermanos`, `Num_Hijos`
- `Necesidad_Activa`
- `Tipo_Destino` (parche/agente), `Destino_ID`
- `Vector_Esperado_E`, `_S`, `_So`, `_Es`
- `Vector_Obtenido_E`, `_S`, `_So`, `_Es`
- `Costo_Esperado`, `Costo_Real`
- `Distancia_Chebyshev`, `Ticks_Reales`
- `Extracciones_Oportunistas`, `Interacciones_Oportunistas`
- `Trayecto_Completado` (bool), `Causa_Abandono`
- `Edad`, `Autorrealizado`, `Densidad_Local_Origen`
- `Candidatos_Evaluados`

Criterios de diseño detrás de esas columnas: el vector va desagregado en cuatro componentes, no como suma, porque el agente puede acertar en Energy y fallar en Social; el costo se separa del beneficio porque sobreestimar la ganancia no es lo mismo que subestimar el gasto; y los trayectos abortados se registran porque son los más informativos y son justamente los que se pierden si solo se registran llegadas.

---

## 3. Cambios a operar en el simulador

1. **FIX-Y** — comentar la invocación de `_esta_protegido_de_muerte()` (~línea 3419). Conservar la función.
2. **Movimiento diagonal** — sustituir el `if/elif` de eje único en `_move_towards_target` (~3789) por avance simultáneo en ambos ejes según el signo de `dx` y `dy`. Un paso por tick.
3. **Costo vectorial de movimiento** — extender el descuento a Security ×0.08, Social ×0.06, Esteem ×0.04 en los tres sitios de costo: ~3746, ~3756, ~3809.
4. **Distancia Chebyshev** en `_evaluar_destino` (~4213), en lugar de `euclidean_distance`.
5. **Extracción oportunista** en la celda de aterrizaje, tras `_move_towards_target` en `_ejecutar_busqueda` (~4321). Evaluación local en cada parche. No duplicar si la celda es el destino.
6. **Interacción oportunista** con agentes en esa celda, restringida a la red.
7. **`actuo_este_tick = True`** en ambas acciones oportunistas. Sin esto, el registro de contactos (línea 7305) no cuenta esos encuentros, porque solo los registra cuando **ambos** agentes actuaron. Como la formación de amistad depende del percentil 97 de frecuencia de contacto, omitir esta línea subestima la sociabilidad justo en el mecanismo que costó FIX-O reparar.
8. **Evaluación en dos etapas** en `_evaluar_destino` (~4192), con el parámetro `RUTAS_A_EVALUAR` (base 3) y normalización por percentiles del vector.
9. **Unificar factores de vínculo** en `interact()` según §2.8.
10. **Registro de trayectos** — nuevo buffer y CSV según §2.10.
11. **FIX-AA** — estandarización del formato de comentarios, por bloques, con un ejemplo aprobado previamente.
12. **FIX-AB** — comentar la rama `SISTEMA_ANTIGUO`.
13. **Probar FIX-X** — corrida corta con `FLUSH_CADA_TICKS=100` y `DETENER.txt` a media corrida.

### Cambios en el analytics

14. Lectura de `trayectos_ACUMULADO_*.csv`.
15. Gráficas de error de anticipación: esperado vs. obtenido, por componente del vector y por necesidad activa.
16. Cruce rendimiento real contra estructura de red (tamaño de red vs. error y vs. satisfacción alcanzada).
17. Verificar el manejo de la columna `Sistema_Referencia` antes de apagar `SISTEMA_ANTIGUO`.

---

## 4. Plan por tandas

Se acordó **no operar todo de un golpe**. Precedente: FIX-O y el multi-paso fueron pérdidas silenciosas que tardaron meses en detectarse. Si se cambian ocho mecanismos a la vez y el comportamiento poblacional se descuadra, no habrá forma de atribuir la causa.

| Tanda | Contenido | Cierre |
|---|---|---|
| **1** | Puntos 1-4 y 13 (FIX-Y, movimiento, Chebyshev, prueba de FIX-X) | Piloto de 3,000 ticks |
| **2** | Puntos 5-7 y 10 (Postulado 5, `actuo_este_tick`, CSV de trayectos) | Piloto |
| **3** | Puntos 8-9 y 14-17 (dos etapas, percentiles, factores, analytics) | Piloto |
| **4** | Puntos 11-12 y documentos | — |

Verificación obligatoria tras cada piloto, según `Guia_Escenarios_Simulacion.md`: deben aparecer amistades emergentes (`amigo` con `tick > 0`), disoluciones (`examigo_olvido` / `examigo_cupo`), y `No_Renovables_Restantes` debe descender.

---

## 5. Documentos

### 5.1 Cambios metodológicos a incorporar en la tesis

1. Movimiento diagonal en retícula y distancia de Chebyshev como métrica de tiempo de viaje.
2. Un paso por tick, uniforme para todas las necesidades, con la nota de que el NetLogo `20251109` permitía tres en Energy y Security, y la razón para descartarlo.
3. Costo de desplazamiento sobre el vector completo, en las proporciones del metabolismo.
4. Extracción e interacción oportunistas en ruta (Postulado 5), con la analogía del comportamiento humano de aprovechar los desplazamientos para interactuar.
5. Interacción en tránsito restringida a la red familiar y de amistad.
6. Evaluación de destino en dos etapas como operacionalización de racionalidad limitada.
7. Vector esperado vs. obtenido como medida de error de anticipación.
8. Desactivación del filtro absoluto de protección de muerte y contraste antes/después con las 20 réplicas conservadas.
9. Recorte de la malla de edades a 5/25/45.
10. Escenario E8.
11. Sección de los 12 postulados.

### 5.2 Herbert Simon y la racionalidad limitada

**Estado actual: `referencias.bib` no contiene ninguna entrada de Simon.** En `main.tex`, la expresión "racionalidad limitada" aparece una sola vez, en la línea 506, citada a Wilensky y Epstein. El concepto está invocado sin su fuente.

Debe agregarse Simon 1955 (*A Behavioral Model of Rational Choice*, QJE), Simon 1956 (*Rational choice and the structure of the environment*, Psychological Review) y probablemente Gigerenzer & Todd 1999. Ampliar el párrafo de la línea 506.

Puntos de conexión con el modelo, para desarrollar en la tesis:

- **Racionalidad limitada.** El agente optimiza sobre un modelo simplificado del mundo, no sobre el mundo. En el simulador, `radio_vision` es ya un límite cognitivo explícito.
- **Satisficing.** El agente busca la primera opción que supere un nivel de aspiración y se detiene. El modelo ya lo hace sin nombrarlo: los `umbral_*_personal` **son** niveles de aspiración, y el agente deja de buscar Energy cuando `energy >= umbral_energia_personal`.
- **Heurística de preselección.** La evaluación en dos etapas con `RUTAS_A_EVALUAR = 3` está en la línea de *elimination by aspects* (Tversky 1972) y de las heurísticas rápidas y frugales de Gigerenzer. El agente filtra barato y luego examina unos pocos candidatos.
- **Las tijeras de Simon (1990).** El comportamiento se explica por dos hojas: los límites cognitivos del agente y la estructura del entorno. Ninguna basta por sí sola.
- **Evidencia interna.** El error de anticipación registrado en `trayectos_ACUMULADO_*.csv` es la medida empírica de la racionalidad limitada dentro del propio modelo: la brecha entre el modelo interno del agente y el mundo.
- **Variable experimental.** Como `RUTAS_A_EVALUAR` es parámetro, la racionalidad limitada se vuelve manipulable. Un OFAT sobre él (1, 3, 10, todos) mostraría qué le cuesta a la población ser más o menos deliberativa.

### 5.3 Referencia faltante

El PDF `a-preface-to-motivation-theory-maslow.pdf` es *A Preface to Motivation Theory*, Psychosomatic Medicine 5(1):85-92 — el de los 12 postulados. **No es la entrada `Maslow1943`** de `referencias.bib`, que corresponde a *A theory of human motivation*, Psychological Review 50(4):370-396. Agregar como entrada separada, p. ej. `Maslow1943preface`.

### 5.4 Otros documentos

- Sección de los 12 postulados en la tesis.
- E8 en tesis y guía de escenarios.
- Wikipedia en Apéndice A.
- Iteración de diseño razonada.
- **Guía express de corridas y análisis** (nueva): checklist condensado que integre configuración, verificación post-corrida y flujo de analytics.
- Actualizar `changelog_maslow_v3.md` con todo lo anterior.

---

## 6. Abierto

- **Ponderación jerárquica.** Se decidió normalizar por percentiles y sumar sin peso adicional. Queda pendiente decidir si la jerarquía de Maslow debe pesar explícitamente en la evaluación del vector; hoy no lo hace.
- **Resultados y conclusiones** de la tesis: bloqueados hasta re-ejecutar el OFAT con el modelo corregido.

---

## 7. Notas de contexto útiles para la siguiente sesión

- El modelo **no** elige el destino más cercano. `_obtener_destinos_posibles` arma la lista completa de candidatos —toda la cuadrícula si `usar_cuadricula_completa`, o el vecindario Moore de radio `radio_vision` si no— y `_evaluar_destino` los puntúa todos por beneficio/costo. El costo hoy es solo `distancia × disminucion`, es decir solo Energy.
- El costo de movimiento ya existe y es adicional al metabolismo, tanto en NetLogo (`registrar-cambio-energia who "movimiento" disminucion`) como en Python (`costo_movimiento = self.model.disminucion`). Lo que falta es extenderlo al resto del vector.
- La extracción de parches no tiene beneficio por red: los parches no tienen dueño. El vínculo solo opera en intercambios agente-a-agente.
- Preferencia de trabajo: respuestas breves y concretas; para instrucciones de ejecución, lista de pasos sin desarrollo; al referirse a un FIX por su etiqueta, anotar siempre entre paréntesis de qué trata.
