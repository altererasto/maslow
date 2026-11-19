# Guía para la fase de análisis de resultados

**Edgar Erasto Rodríguez Martínez — Maestría en Ciencias de la Computación, Universidad Autónoma de la Ciudad de México**
**Actualizada el 4 de octubre de 2026 (mercado de seguridad corregido: ver la Séptima parte). Reemplaza a la del 24 de septiembre (se conservaron las marcas y notas que añadió el autor). Al final se incluyen, en orden cronológico, las guías anteriores.**


---

> **Mapa de esta guía.**
> - **VIGENTE:** Partes 1 a 7 y el Anexo V (glosario). Es lo que describe el experimento actual.
> - **HISTÓRICO, NO VIGENTE:** Anexos H1 a H4, en orden cronológico. H1 a H3 describen el diseño anterior (cinco edades, escenarios E1 a E7). H4 es la versión previa de esta misma guía: usa el diseño actual, pero sin el estado al día ni las correcciones de fines de septiembre. Sirven solo como registro.
> - Cada tabla tiene un nombre (Tabla G1, V1, H1-1…) para poder citarla; el índice está justo debajo.

**Índice de tablas**

- **Tabla G1** — Comparaciones entre escenarios y preguntas que responde cada una
- **Tabla G2** — Qué cambia cada escenario respecto a la línea base (E1)
- **Tabla G3** — Preguntas de investigación: umbrales de decisión y escenarios donde se analiza cada una
- **Tabla G4** — Escenarios y combinaciones con sus parámetros reales y número de réplicas
- **Tabla G5** — Población final promedio por escenario y edad inicial
- **Tabla G6** — Muertes y nacimientos promedio por edad inicial, E1 contra E7
- **Tabla G7** — Ejemplo pequeño de Kruskal-Wallis: valores y lugares (rangos)
- **Tabla G8** — Variable del programa de simulación que corresponde a cada encabezado de la Tabla G4
- **Tabla G9** — Opciones del modo de coetaneidad (`COETANEIDAD_MODO`)
- **Tabla G10** — Otras opciones del programa que quedaron fijas en las 180 simulaciones
- **Tabla G11** — Efectos de la edad inicial que resisten el ajuste y no son esperados por construcción
- **Tabla G12** — Columnas del archivo `mercado_seguridad` (distribución de niveles de los parches y mercado de seguridad)
- **Tabla V1** — Parámetros experimentales (definen el escenario)
- **Tabla V2** — Hiperparámetros de calibración interna
- **Tabla V3** — Parámetros de infraestructura (ejecución y registro)
- **Tabla H1-1** — Novedades del analizador del 21 de julio de 2026 (histórica)
- **Tabla H1-2** — Correcciones heredadas del 16 de julio de 2026 (histórica)
- **Tabla H1-3** — Validez de cada pregunta de investigación en una carpeta individual, diseño anterior (histórica)
- **Tabla H1-4** — Combinaciones de carpetas (merges) y preguntas que responden, diseño anterior (histórica)
- **Tabla H1-5** — Métricas clave para comparar escenarios, diseño anterior (histórica)
- **Tabla H2-1** — Corridas del experimento anterior (E1 a E6) y sus parámetros (histórica)
- **Tabla H3-1** — Cambios clave de la versión del 21 de julio de 2026 (histórica)
- **Tabla H3-2** — Parámetros nuevos del mecanismo social, versión del 21 de julio (histórica)
- **Tabla H3-3** — Escenarios del experimento anterior: parámetros y réplicas (histórica)
- **Tabla H3-4** — Respuestas del menú interactivo para una corrida, diseño anterior (histórica)
- **Tabla H3-5** — Archivos de salida por carpeta y para qué sirve cada uno (histórica)
- **Tabla H4-1** — Escenarios vigentes al 10 de septiembre de 2026, copia de la Tabla G2 (histórica)

---

# ✅ ZONA VIGENTE — Partes 1 a 7

## Primera parte: qué se ha hecho hasta hoy

**Ya está hecho:**

1. **Las simulaciones del experimento están completas.** Ciento ochenta simulaciones: siete variantes del modelo ("escenarios" E1, E2, E3, E4, E5, E6 y E7), cada una con tres edades iniciales de la población, cada combinación repetida varias veces con distintas semillas de aleatoriedad (el número que arranca la secuencia de "azar" de la simulación — usar semillas distintas es como pedirle a diez personas que tiren los mismos dados, para ver qué tan parecido sale el resultado).
2. **Los resultados de cada simulación están guardados**, uno por carpeta, dentro de `resultados_simulacion/01_OFAT_agosto_codigo_congelado/simulaciones`.
3. **Existe un archivo resumen de las ciento ochenta simulaciones juntas** (una fila por simulación): `01_OFAT_agosto_codigo_congelado/resultados_totales_OFAT_20260819.csv`, dentro del conjunto de agosto.
4. **El análisis de "Población Mínima Viable" ya se corrió, con datos reales.** Pregunta: el número más bajo de habitantes que tocó cada simulación, ¿alcanza los umbrales que estudios externos de conservación de especies consideran seguros? Resultado: de las ciento ochenta simulaciones, ninguna se extinguió. El número más bajo que tocaron, tomando el valor de en medio (la mediana) de las ciento ochenta, fue de 47 habitantes.
5. **Ya se armó, por escenario, un conjunto de archivos que junta las simulaciones de ese escenario en uno solo.** Están en `resultados_simulacion\01_OFAT_agosto_codigo_congelado\consolidado_por_escenario\`, una subcarpeta por escenario.
6. **Las veinte preguntas de investigación ya se corrieron, con datos reales, para cada uno de los siete escenarios por separado.** Los reportes (texto, tablas y gráficas) están guardados en `resultados_simulacion\01_OFAT_agosto_codigo_congelado\Analisis_por_escenario\`, una subcarpeta por escenario.

**Aviso importante (4 de octubre de 2026): estas 180 simulaciones deben repetirse.** En ellas la compra de seguridad entre habitantes estaba mal programada (el precio actuaba al revés, el comprador recibía más de lo que el vendedor perdía y el precio podía subir sin freno). Por eso la seguridad promedio final superó un millón en 118 de las 180 simulaciones. Una corrida de control con esa compra apagada lo confirmó (seguridad promedio de unas 22 unidades). El programa ya se corrigió (versión 20261002, ver la Séptima parte). Mientras no se repitan, **ninguna conclusión que dependa de la seguridad, de la desigualdad (Gini) o de la transmutación es confiable**; las demás conclusiones de esta guía se conservan como exploración.

**Todavía no se ha hecho:**

1. Interpretar las comparaciones entre escenarios, que **ya se corrieron** (E1 con E2, E1 con E3, factorial E1/E3/E4/E5 y los siete juntos; están en `resultados_simulacion\01_OFAT_agosto_codigo_congelado\comparaciones_entre_escenarios\`). Falta releer las Preguntas 3 y 13 con muertes totales y esperanza de vida en lugar de duración.
2. Actualizar el capítulo de resultados de la tesis con estos números, **pero solo después de repetir las 180 simulaciones con el programa corregido**.
3. Agregar a la tesis (`referencias.bib`) las dos referencias bibliográficas que usa el análisis de Población Mínima Viable — hoy solo están mencionadas dentro del programa, no citadas formalmente.

---

## Segunda parte: cómo correr las comparaciones entre escenarios (ya corridas; se conserva por si hay que repetirlas)

### Paso 1 — Abrir el programa de análisis

```
C:\Users\alter\Desktop\.venv2\.venv\Scripts\python.exe programas\20261027_maslow_analytics_integrado.py
```

### Paso 2 — Elegir "Combinar dos o más escenarios"

El programa pregunta el modo de trabajo. Para comparar escenarios, se elige el modo de combinación — **no hay que copiar ni mover ningún archivo a mano**: el programa pide, una por una, la ubicación de cada escenario a comparar, con una etiqueta corta, y él mismo los junta por dentro. Formato exacto que pide:

```
etiqueta | ruta
```

Ejemplo real, para comparar E1 contra E2:

```
E1 | C:\Users\alter\Desktop\.venv2\resultados_simulacion\01_OFAT_agosto_codigo_congelado\consolidado_por_escenario\E1
E2 | C:\Users\alter\Desktop\.venv2\resultados_simulacion\01_OFAT_agosto_codigo_congelado\consolidado_por_escenario\E2
listo
```

Se escribe `listo` cuando ya se ingresaron todos los escenarios de esa comparación.

### Paso 3 — Qué comparar, con quién

**Tabla G1 — Comparaciones entre escenarios y preguntas que responde cada una.**

| Comparación | Para qué pregunta                                                                      |
|---|----------------------------------------------------------------------------------------|
| E1 con E2 | LISTO! Efecto del robo de energía entre agentes (Pregunta 13)                               |
| E1 con E3 | LISTO! Efecto de agrupar los recursos (Preguntas 15 y 19)                              |
| E1, E3, E4 y E5 juntos | LISTO! Efecto combinado de agrupar recursos y agrupar habitantes (Pregunta 3)          |
| Los siete escenarios juntos | LISTO! Qué condiciones producen más variedad de papeles entre habitantes (Pregunta 18) |

(El resto de las veinte preguntas ya están respondidas, escenario por escenario, en `resultados_simulacion\01_OFAT_agosto_codigo_congelado\Analisis_por_escenario\` — no requieren volver a correrse, salvo que se quiera revisar algo puntual.)

**Aviso (28 sep 2026) — "duración" ya no sirve para comparar escenarios.** Con el diseño actual, las 180 simulaciones llegan siempre al mismo límite fijo de 3650 pasos de tiempo (ninguna se extingue antes) — así que comparar "cuánto duró" da siempre el mismo número, sin importar el efecto real de lo que se está probando. Las Preguntas 13 y 3 usan "duración" como su resultado principal, y por eso salieron sin nada que reportar. **En cualquier comparación entre escenarios, hay que revisar en el reporte, en vez de duración: muertes totales y esperanza de vida media** (relevantes en todas), además de las variables propias de cada pregunta (población, Gini, etc. — esas sí varían entre escenarios).

### Recordatorio — qué es cada escenario

**Tabla G2 — Qué cambia cada escenario respecto a la línea base (E1).**

| Escenario | Qué tiene distinto respecto al Escenario 1 (la línea base) |
|---|---|
| **E1** | Ninguna diferencia — es la línea base |
| **E2** | Robo de energía entre agentes activado (un habitante puede quitarle recursos a otro) |
| **E3** | Recursos agrupados en pocos lugares, en vez de repartidos |
| **E4** | Habitantes agrupados en un solo lugar al inicio, en vez de repartidos |
| **E5** | Combina E3 y E4: recursos y habitantes agrupados |
| **E6** | Cambia contra qué grupo de referencia se compara cada habitante al calcular su probabilidad de morir o reproducirse |
| **E7** | Un habitante solo muere si se queda sin energía; se apagan la probabilidad semanal de muerte, la "ruleta" a los 100 años y la curva de supervivencia |

### Parámetros reales de cada escenario y de cada combinación

**Tabla G4 — Escenarios y combinaciones con sus parámetros reales y número de réplicas.**

| Unidad | Qué es | Robo de energía entre agentes | Recursos agrupados | Habitantes agrupados | Modo de coetaneidad | Muerte solo por energía | Réplicas con edad 12 | Réplicas con edad 33.5 | Réplicas con edad 55 | Simulaciones en total |
|---|---|---|---|---|---|---|---|---|---|---|
| **E1** | Línea base | No | No | No | bandas_comoda | No | 10 | 10 | 10 | 30 |
| **E2** | Escenario | Sí | No | No | bandas_comoda | No | 10 | 10 | 10 | 30 |
| **E3** | Escenario | No | Sí | No | bandas_comoda | No | 10 | 10 | 10 | 30 |
| **E4** | Escenario | No | No | Sí | bandas_comoda | No | 5 | 5 | 5 | 15 |
| **E5** | Escenario | No | Sí | Sí | bandas_comoda | No | 5 | 5 | 5 | 15 |
| **E6** | Escenario | No | No | No | comoda | No | 10 | 10 | 10 | 30 |
| **E7** | Escenario | No | No | No | bandas_comoda | Sí | 10 | 10 | 10 | 30 |
| **E1 con E2** | Combinación | No y Sí | No | No | bandas_comoda | No | 20 (10 + 10) | 20 (10 + 10) | 20 (10 + 10) | 60 |
| **E1 con E3** | Combinación | No | No y Sí | No | bandas_comoda | No | 20 (10 + 10) | 20 (10 + 10) | 20 (10 + 10) | 60 |
| **E1, E3, E4 y E5** | Combinación (factorial) | No | No y Sí | No y Sí | bandas_comoda | No | 30 (10 + 10 + 5 + 5) | 30 (10 + 10 + 5 + 5) | 30 (10 + 10 + 5 + 5) | 90 |
| **Los siete** | Combinación | No y Sí | No y Sí | No y Sí | bandas_comoda y comoda | No y Sí | 60 (10 + 10 + 10 + 5 + 5 + 10 + 10) | 60 (10 + 10 + 10 + 5 + 5 + 10 + 10) | 60 (10 + 10 + 10 + 5 + 5 + 10 + 10) | 180 |

*Lectura:* "No y Sí" significa que la combinación junta escenarios que difieren en ese parámetro. En las combinaciones, el número de réplicas de cada edad es la suma de las réplicas de los escenarios que la forman. Todo lo que no aparece en la tabla es igual en las 180 simulaciones (ver la Tabla G10). **Esta tabla reemplaza a las columnas "Normalización (menú)" y "Transmut." de la plantilla** (valían lo mismo en las 180 simulaciones) y no debe confundirse con las tablas H2-1 y H3-3, que son del diseño anterior.

*Nota de numeración (8 oct 2026):* los escenarios E6 y E7 se llamaban E8 y E9 en la versión de agosto de 2026 (los E6 y E7 originales eran del diseño anterior y se descartaron). El archivo `01_OFAT_agosto_codigo_congelado/resultados_totales_OFAT_20260819.csv` y las carpetas de esas 180 corridas conservan los nombres E8 y E9.

*Escenarios nuevos del OFAT (13 oct 2026):* E8 (`NeedsGrowthFactor` = 0), E9 (`NeedsGrowthFactor` = 0.001) y E10 (extracción de renovables por unidad, `RENOVABLE_POR_UNIDAD` = True), cada uno con 45 réplicas por edad y un solo parámetro distinto de E1. Pendiente de integrar en las tablas de esta guía.

### Qué variable del programa corresponde a cada encabezado, y qué significa cada opción

**Tabla G8 — Variable del programa de simulación que corresponde a cada encabezado de la Tabla G4.**

| Encabezado de la Tabla G4 | Variable en el programa | Valores posibles | Qué significa |
|---|---|---|---|
| Unidad | (ninguna: es una etiqueta) | E1 a E7 y sus combinaciones | Cada escenario se define con la combinación de las variables de abajo, en el diccionario `ESCENARIOS` de `programas/utilidades_ofat/OFAT_combo.py` |
| Robo de energía entre agentes | `KillSwitch` | `True` (Sí), `False` (No) | Si un habitante puede quitarle recursos a otro por la fuerza |
| Recursos agrupados | `ConcentratedResources` | `True` (Sí), `False` (No) | Si los recursos están en pocos lugares del mapa en vez de repartidos |
| Habitantes agrupados | `ConcentratedStart` | `True` (Sí), `False` (No) | Si los habitantes empiezan juntos en un solo lugar en vez de repartidos |
| Modo de coetaneidad | `COETANEIDAD_MODO` | Ocho opciones (Tabla G9) | Cómo se compara a cada habitante con los grupos de referencia para calcular su probabilidad de morir y de tener hijos |
| Muerte solo por energía | `MUERTE_SOLO_ENERGIA` | `True` (Sí), `False` (No) | Si es Sí, un habitante solo muere cuando se queda sin energía (recursos iguales o menores a cero). Se apagan la probabilidad semanal de muerte, la "ruleta" a los 100 años y la curva de supervivencia. No afecta a la reproducción |
| Réplicas con edad 12, 33.5 y 55 | `edad_objetivo` (edad) y la semilla de aleatoriedad (réplica) | Edades 12, 33.5 y 55 años; semillas 20260730, 999, 555, 42, 2024, 8675309, 13, 130, 1300 y 13000 | `edad_objetivo` es la edad promedio inicial de la población, en años. Cada réplica es una semilla distinta: E1, E2, E3, E6 y E7 usan las diez semillas por edad; E4 y E5 usan solo las primeras cinco |
| Simulaciones en total | (se calcula) | — | Suma de las réplicas de las tres edades |

**Qué es la coetaneidad.** Para calcular la probabilidad de que un habitante muera o tenga un hijo, el programa lo compara contra "lo típico" de tres grupos de referencia: los fundadores (la población del inicio, congelada), la generación de sus padres (la cohorte anterior) y la población viva en ese momento. Para cada factor (energía, seguridad, vida social, autoestima, familiares, amistades, entre otros) calcula una *razón*: lo que tiene el habitante dividido entre lo típico del grupo de referencia. Con esas razones, una fórmula logística (una curva en forma de S) da la probabilidad. El modo de coetaneidad define cómo se combinan los tres grupos.

**Tabla G9 — Opciones del modo de coetaneidad (`COETANEIDAD_MODO`).**

| Opción | Cómo compara a cada habitante | Qué pasó al probarla en agosto de 2026 (3 semillas, edad 25, tope de 30,000 pasos) | Dónde se usa |
|---|---|---|---|
| `comoda` | Para cada factor escoge, de los tres grupos de referencia, el que le resulta más favorable al habitante, y compara contra la mediana de todos | Se extinguió en las 3 (17,217 pasos en promedio). Fue la línea base hasta el 17 de agosto | E6 |
| `bandas_comoda` | Igual que `comoda`, pero compara contra la mediana de su propia franja de edad (8 franjas fijas) en vez de contra todos | Sobrevivió en las 3, con poblaciones de 280 a 1,408 habitantes todavía creciendo al llegar al tope | Línea base (todos los escenarios, salvo E6) |
| `producto_plano` | En vez de escoger un grupo, suma el resultado de comparar contra los tres, con la mediana de todos | Se extinguió en las 3 | No se usó en el experimento |
| `producto_bandas` | Igual que `producto_plano`, con las franjas de edad | Se extinguió en las 3 | No se usó |
| `promedio_plano` | Promedia el resultado de comparar contra los tres (una media geométrica de las razones), con la mediana de todos | Se extinguió en las 3 | No se usó |
| `promedio_bandas` | Igual que `promedio_plano`, con las franjas de edad | Se extinguió en las 3 | No se usó |
| `bandas_suavizadas` | Como `bandas_comoda`, pero las franjas con pocos habitantes se "suavizan": su mediana se acerca a la de todos, según el tamaño de la muestra | 1 se extinguió y 2 sobrevivieron muy frágiles (7 y 59 habitantes) | No se usó |
| `promedio_suavizadas` | Promedia contra los tres y además suaviza las franjas | Ninguna de las 18 simulaciones de su prueba sobrevivió (7,442 pasos en promedio) | No se usó |

*Nota:* la opción `bandas_comoda` fue la única que sobrevivió de forma consistente, a pesar de ser la menos defendible en el papel (escoge siempre la referencia más favorable). La decisión y su tensión metodológica están en el historial de cambios (`changelog_maslow_v3.md`, sección del 17 de agosto).

**Tabla G10 — Otras opciones del programa que quedaron fijas en las 180 simulaciones.**

| Variable en el programa | Opciones | Qué significa cada una | Valor usado |
|---|---|---|---|
| `normalizacion_tipo` | `promedios`, `maximos`, `percentiles` | Cómo se vuelven comparables los valores dentro de la población: dividir entre el promedio, dividir entre el máximo, o usar la posición relativa (percentil) | `percentiles` |
| `HAZARD_DISPARO_MODO` | `determinista`, `acumulado`, `semanal`, `directa` | Cómo se decide si ocurre una muerte o un nacimiento: `determinista`, cuando un riesgo acumulado cruza 1.0; `acumulado`, sorteo semanal usando el riesgo acumulado como probabilidad (adelanta los eventos); `semanal`, sorteo semanal con la probabilidad de esa semana; `directa`, sorteo independiente cada 7 pasos con la probabilidad completa que da la fórmula, sin acumular | `directa` |
| `FIX_AE_MORTALIDAD_LOGISTICA` | `False`, `True` | `False`, la mortalidad se calcula con el ranking de un índice de riesgo (método original); `True`, con la fórmula logística de razones contra los fundadores | `True` |
| `FIX_AF_REPRODUCCION_LOGISTICA` | `False`, `True` | Lo mismo que la anterior, para la reproducción | `True` |
| `TRANSMUTATION_SWITCH` | `True`, `False` | `True`, un habitante puede comprar seguridad a otro (pagando con energía) cuando el nivel promedio de los parches no renovables llega a 1; `False`, esa vía se desactiva | `True` |
| `TRANSMUTACION_FRACCION_VENDEDOR` | Número entre 0 y 1 | Fracción de la energía que cobra un vendedor de seguridad y que se convierte en seguridad propia (el resto queda como energía). 0.5 equivale a media jornada de trabajo. **Solo existe en el programa corregido (20261002)** | 0.5 |
| `N_AGENTS`, `GridSize`, `MAX_TICKS` | Números | 100 habitantes iniciales, mapa de 30 por 30 casillas y 3650 pasos de tiempo | 100, 30, 3650 |

---

## Tercera parte: cómo interpretar la prueba de comparación (Mann-Whitney)

Cuando se combinan escenarios, el programa usa la **prueba de Mann-Whitney**: responde "¿el grupo A tiende a dar números más altos que el grupo B, o es casualidad de la muestra?", sin necesitar que los datos sigan una campana perfecta (una distribución normal), algo que no se puede garantizar de antemano en un modelo tan complejo. Entrega dos números:

- **"U"**: resume la comparación, no se interpreta solo.
- **"Valor p"**: entre 0 y 1.

**Cuidado con una confusión muy común sobre el valor p** (corregida el 28 de sep, tras una revisión): el valor p **no** es "la probabilidad de que la diferencia sea real". Es una pregunta al revés de esa: *"si en realidad NO hubiera ninguna diferencia entre los grupos, ¿qué tan seguido vería, por puro azar, una diferencia tan grande como la que vi?"*. Un valor p menor a 0.05 se usa por convención como umbral para reportar un resultado como evidencia de un efecto — **no** significa "95% de probabilidad de que sea real". Saber qué tan probable es que el efecto sea real de verdad requeriría otra rama de la estadística (bayesiana), que el valor p solo no puede dar.

**Además, con cuántas repeticiones tenemos, la prueba es más débil de lo que parece.** Calculado directamente (no es una regla general): con 10 réplicas por grupo, ni siquiera una diferencia "grande" (según la convención de Cohen) se detecta de forma confiable — se detectaría solo el 39.5% de las veces. Hace falta una diferencia enorme (varias veces más grande que "grande") para tener una probabilidad razonable (80% o más) de detectarla. Con 5 réplicas (E4 y E5) la situación es todavía peor. **Esto significa que un resultado "sin diferencia significativa" en estas comparaciones no prueba que no haya diferencia — puede ser, igual de fácil, que la prueba simplemente no tenga suficientes datos para notarla.**

---

## Cuarta parte: lecciones de la primera revisión de los datos (24 sep 2026)

Al revisar los promedios de varias variables agrupados por edad inicial (pooleando los siete escenarios), salieron hallazgos y advertencias que vale la pena tener presentes antes de escribir conclusiones:

- **La variabilidad relativa importa tanto como el promedio.** Para juzgar si un promedio es confiable, divide la desviación estándar entre la media — a esto se le llama **coeficiente de variación**. Si da más de 1 (la desviación es más grande que el propio promedio), el promedio no es representativo del grupo — probablemente estás mezclando cosas muy distintas.
- **Ejemplo real de esto:** al pooler los 7 escenarios, `poblacion_final` a edad 55 años dio un coeficiente de variación de 1.19. La causa, verificada: el Escenario 9 (muerte solo por energía) promedia 255 habitantes a esa edad, contra 14 a 55 en los otros seis — un caso completamente distinto, no ruido. **No reportar promedios pooled de esta variable sin desglosar por escenario.**
- **Cuidado con nombres repetidos.** El modelo tiene una variable llamada `cv_relacional_final` (mide desigualdad en relaciones sociales) que **no es lo mismo** que el "coeficiente de variación" (CV) que se calcula como desviación entre media. Ambas se abrevian "CV" — hay que distinguirlas al escribir.
- **Cuidado con confundir columnas parecidas.** Ya ocurrió una vez: una tabla etiquetada "población final" en realidad contenía los valores de `poblacion_min_historico` (el piso, no el resultado final) — verificar siempre el nombre exacto de la columna fuente antes de interpretar una tabla armada a mano.
- **Patrón verificado con prueba estadística real** (no solo mirando promedios): la población mínima histórica baja conforme sube la edad inicial (59.6 → 51.6 → 44.9 habitantes, pooled). Prueba de Kruskal-Wallis (compara las tres edades a la vez): p=0.012. Mann-Whitney entre edad 12 y 55: p=0.0037. Sigue aplicando la advertencia de revisar por escenario antes de generalizar.
- **Patrón llamativo, aún sin explorar a fondo:** la edad máxima que alcanza alguien en la simulación (`edad_maxima_final`) tiene un coeficiente de variación que cae de 60% (edad inicial 12 años) a solo 7% (edades 33.5 y 55) — con población fundadora joven, el techo de longevidad varía mucho entre réplicas; con población fundadora adulta o mayor, casi todas las réplicas convergen al mismo techo (~87-97 años).
- **Valores explosivos de seguridad (hallazgo del 2 de octubre, verificado):** en 118 de las 180 simulaciones la seguridad promedio final supera un millón (máximo 5.8e11), contra valores normales de 25 a 90. En esas simulaciones el Gini final ronda 0.9 a 0.98; en las demás, 0.24 a 0.45. En E7 ocurre en las 30. Mientras no se aclare su origen, las medidas que dependen del Gini o de la seguridad deben leerse con reserva (por ejemplo, la Pregunta 15 da respuestas contradictorias según qué Gini se use). **Causa confirmada con un experimento de control (2 de octubre) y corregida el 4 de octubre:** la compra de seguridad con energía entre habitantes. **Comprobado en corridas:** con esa compra apagada, en las mismas semillas, la seguridad promedio bajó de entre 5×10⁸ y 2.6×10¹⁰ a unas 22 unidades y la supervivencia casi no cambió. **Leído en el código:** el precio actuaba al revés (más caro daba más seguridad), el vendedor perdía solo hasta quedar en cero mientras el comprador recibía la cantidad completa (se creaba seguridad de la nada) y el precio subía hasta 1.5 veces por cada venta ganada, con tope de 10¹². En las simulaciones explosivas, la seguridad promedio pasa de unos 30 a más de mil millones en 500 pasos de tiempo o menos.
- **El índice de Gini no sigue el patrón de las demás variables:** sube de edad 12 a 33.5, pero luego **baja** en 55, a diferencia de casi todo lo demás, que cambia en una sola dirección conforme sube la edad inicial.

Ninguno de estos hallazgos reemplaza correr las veinte preguntas formalmente — son observaciones de una revisión exploratoria de los promedios, señaladas aquí para no perderlas antes de escribir el capítulo de resultados.

---

## Quinta parte: las preguntas de investigación, sus umbrales y dónde se analiza cada una

**Cómo leer esta tabla:**
- **ID** es el número con el que cada pregunta aparece en los reportes del programa y en la tesis (`main.tex`). Ojo: no coincide con un conteo corrido de la 1 a la 21, porque la pregunta sobre amistades en el tiempo tiene su propio ID ("PI-red") y no desplaza a las demás.
- **Umbral para "sí" / "no"**: el corte que usa la tesis para decidir qué responde el dato. Vienen de la sección "Plan de Análisis por Pregunta de Investigación" de `main.tex`. Dónde dice "sin umbral fijo", la tesis compara medianas entre condiciones y no define un número de corte.
- **Dónde aplica**: en cuántos escenarios se puede responder. "Un escenario" significa que se lee del reporte de ese escenario por sí solo; los escenarios en **negritas** indican que la pregunta solo se contesta combinándolos (modo de combinación del programa).
- Abreviaturas usadas: **r** es el coeficiente de correlación (qué tanto dos cosas suben o bajan juntas, de −1 a +1); **CV** es el coeficiente de variación (desviación estándar entre media); **Gini** mide qué tan desigual está repartido algo (0 = parejo, 1 = todo en una sola persona).

**Tabla G3 — Preguntas de investigación: umbrales de decisión y escenarios donde se analiza cada una.**

| ID | Pregunta completa | Umbral para "sí" | Umbral para "no" | Dónde aplica |
|---|---|---|---|---|
| P1 | ¿Aparecen habitantes que se especializan en tener muchos hijos, mientras otros no tienen ninguno? | Más del 10% supera el percentil 90 de hijos | Menos del 5% | Un escenario (cualquiera) |
| P2 | ¿Hay familias fundadoras cuya descendencia domina a las demás con el paso del tiempo? | El 10% de fundadores con más descendencia concentra más del 50% | Concentra menos del 30% | Un escenario |
| P3 | ¿Qué efecto tiene, combinado, que los recursos y los habitantes estén agrupados o repartidos? | Sin umbral fijo (comparar medianas) | — | **E1 + E3 + E4 + E5** (cuatro combinaciones). Comparar con muertes totales, esperanza de vida, población máxima, Gini y autorrealización — no con duración |
| P4 | ¿Los papeles que juegan los habitantes dentro de la comunidad (por ejemplo, quién reparte recursos y quién los recibe) son estables en el tiempo, o cambian todo el tiempo? | CV menor a 0.5 (estables) | CV mayor a 0.5 (cambian) | Un escenario |
| P5 | ¿Hay habitantes que constantemente regalan su energía a otros, sin recibir nada a cambio? | Más del 0% con balance negativo | 0% | Un escenario; el umbral está pensado para E2, lo ideal es comparar **E1 contra E2** |
| P6 | ¿Tener hijos a edad temprana acorta la vida de quien los tuvo? | r negativa y significativa | r positiva (los que se reproducen jóvenes viven más) o sin correlación | Un escenario |
| P7 | ¿Las familias que se extinguen por completo muestran algún patrón en común en su fundador? | Sin umbral fijo (comparar edad y causa de muerte del fundador) | — | Un escenario |
| P8 | ¿Los habitantes con más amistades viven más tiempo? | r positiva y significativa | r cercana a 0 | Un escenario |
| PI-red | ¿Cómo se comporta, con el tiempo, la formación y la pérdida de amistades? | Descriptiva: razón entre amistades disueltas y formadas (cerca de 1 = equilibrio) | — | Un escenario |
| P9 | Cuando el modelo tiene recursos agrupados, ¿los lugares más visitados son los que se acaban (no renovables) o los que se regeneran solos (renovables)? | Sin umbral fijo (qué tipo domina entre los 5 lugares más visitados) | "Desconocido 100%" = no aplica | **Solo E3 o E5** (recursos agrupados) |
| P10 | ¿Aparece un "corredor" de paso frecuente entre zonas del mapa? | Gini de visitas mayor a 0.4 con recursos agrupados | Gini menor a 0.1 con recursos repartidos | Un escenario; el "sí" solo se espera en **E3 o E5**, el "no" en los demás |
| P11 | ¿Cuando se agotan los recursos que no se regeneran, la población empieza a caer? | r mayor a 0.6 con 100% de simulaciones significativas | r bajo | Un escenario |
| P12 | ¿El nivel de desigualdad material anticipa que una simulación vaya a extinguirse? | Gini mayor en las extintas, valor p menor a 0.05 | Sin diferencia | Un escenario **con extintas**. Hoy sin datos posibles: ninguna de las 180 se extinguió |
| P13 | ¿Activar el robo de energía entre habitantes hace que la simulación dure más, o hace que colapse antes? | Diferencia en muertes totales o esperanza de vida (ya no en duración) | Sin diferencia | **E1 contra E2** |
| P14 | ¿La desigualdad material y la desigualdad en las relaciones sociales van siempre de la mano, o pueden separarse? | Valor absoluto de r menor a 0.3 (se separan) | r mayor a 0.7 (van juntas) | Un escenario |
| P15 | ¿Cuando los recursos están agrupados en vez de repartidos, aumenta la desigualdad material? | Gini mayor con recursos agrupados | Gini similar | **E1 contra E3** |
| P16 | ¿Vivir en una zona muy poblada reduce la cantidad de nacimientos, como si la aglomeración actuara de anticonceptivo? | r negativa y significativa | Sin correlación | Un escenario |
| P17 | ¿La población y los recursos oscilan en ciclos repetidos, como sube y baja una población de presas y depredadores? | Pico significativo de autocorrelación (la serie se parece a sí misma con cierto retraso) | Sin estructura periódica | Un escenario con al menos 100 registros por corrida. Hoy sin datos suficientes |
| P18 | ¿Qué condiciones producen mayor variedad de papeles distintos entre los habitantes? | Diferencias de diversidad (índice de Shannon) mayores a 0.1 entre condiciones | Diferencias menores a 0.1 | **Los 7 escenarios juntos** (E1, E2, E3, E4, E5, E6, E7) |
| P19 | Cuando los recursos están agrupados, ¿los lugares más visitados concentran una porción mucho mayor de las visitas totales, comparado con cuando los recursos están repartidos? | Porcentaje mucho mayor con recursos agrupados | Porcentaje similar | **E1 contra E3** |
| P20 | ¿Las familias con más descendencia tienen menos muertes de bebés y niños pequeños? | r negativa | r cercana a 0 | Un escenario |
| PMV | ¿El punto más bajo de población que toca cada simulación está dentro de los rangos que la literatura de conservación considera viables? | Piso de 50 o más (corto plazo) y de 500 o más (largo plazo); referencia de 98 | Piso por debajo de esos valores | Las 180 simulaciones juntas (`resultados_totales`), o por escenario |

**Respuesta ya obtenida para PMV (180 simulaciones):** ninguna se extinguió, pero el piso mediano fue de 47 habitantes — por debajo del umbral de 50 en 95 de las 180 simulaciones, y en ninguna llega a 500. No es un "sí" limpio: sobreviven, pero pasan por niveles que la literatura de conservación considera riesgosos.

**Dos avisos de lectura:**
- En las comparaciones, **no usar "duración"** como resultado (ver el aviso de la Segunda parte): usar muertes totales y esperanza de vida media.
- Las preguntas P3, P13, P15, P18 y P19 **no se leen del reporte de un solo escenario** — ahí el programa compara contra un grupo vacío y da números sin sentido. Se leen de las carpetas de `01_OFAT_agosto_codigo_congelado/comparaciones_entre_escenarios`.

## Sexta parte: ¿cambian los resultados según la edad inicial? (vía rápida)

### Qué se quiere saber

Cada escenario se simuló con tres edades iniciales promedio: 12, 33.5 y 55 años. La pregunta es: **¿los resultados finales son distintos según la edad con la que arranca la población?** Se responde por separado dentro de cada escenario y dentro de cada combinación de la Tabla G4, usando el archivo resumen de las ciento ochenta simulaciones (`01_OFAT_agosto_codigo_congelado/resultados_totales_OFAT_20260819.csv`, una fila por simulación). Es la "vía rápida": no vuelve a correr las veinte preguntas por edad, solo compara los números finales de cada simulación.

### Por qué vale la pena: E7 invierte el efecto de la edad

En seis de los siete escenarios pasa lo mismo: **entre más vieja arranca la población, menos habitantes quedan al final.** En E7 pasa lo contrario: entre más vieja arranca, **más** habitantes quedan.

**Tabla G5 — Población final promedio por escenario y edad inicial.**

| Escenario | Edad 12 | Edad 33.5 | Edad 55 | Al subir la edad inicial |
|---|---|---|---|---|
| E1 | 45.3 | 37.5 | 28.1 | baja |
| E2 | 45.8 | 42.3 | 30.7 | baja |
| E3 | 80.7 | 66.1 | 55.4 | baja |
| E4 | 59.0 | 34.2 | 31.8 | baja |
| E5 | 75.0 | 67.4 | 54.6 | baja |
| E6 | 25.6 | 16.9 | 13.8 | baja |
| **E7** | **194.6** | **237.4** | **255.1** | **sube** |

Qué se verificó y qué no:

- **Verificado con los datos:** en E1, E2, E3, E4 y E6 las muertes aumentan con la edad inicial (en E1, de 141 a 165), mientras que en E7 casi no cambian (alrededor de 40). Los nacimientos de E7 sí aumentan con la edad (de 135 a 195). Además, en E7 la población nunca bajó de los 100 habitantes iniciales en ninguna de sus 30 simulaciones.
- **Hipótesis, no probada:** en E7 la única causa de muerte es quedarse sin energía; no hay muerte por probabilidad ni por vejez. Por eso la edad ya no aumenta las muertes (alrededor de 40 en las tres edades), y arrancar con más gente en edad de tener hijos (de 12 a 55 años) se traduce en más nacimientos y más población. En los demás escenarios pesa la muerte, que sube con la edad.

**Tabla G6 — Muertes y nacimientos promedio por edad inicial, E1 contra E7.**

| Medida | Escenario | Edad 12 | Edad 33.5 | Edad 55 |
|---|---|---|---|---|
| Muertes | E1 | 141.3 | 161.2 | 165.4 |
| Muertes | E7 | 40.6 | 44.7 | 39.7 |
| Nacimientos | E1 | 86.6 | 98.7 | 93.5 |
| Nacimientos | E7 | 135.2 | 182.1 | 194.8 |

**Consecuencia práctica:** si se mezclan escenarios en un solo promedio por edad (como en la combinación "los siete"), los efectos opuestos se compensan y el resultado engaña. Por eso primero se analiza cada escenario por separado, y las combinaciones se leen con cautela.

### Qué es la prueba de Kruskal-Wallis, paso a paso

Es la prueba que sirve para comparar **tres o más grupos** (aquí, las tres edades). Es la prima de la prueba de Mann-Whitney de la Tercera parte, que solo compara dos. Responde: *¿los grupos tienden a dar números distintos, o las diferencias que se ven podrían ser puro azar?*

1. **Se juntan todos los valores y se ordenan de menor a mayor.** A cada valor se le asigna su lugar en la fila: 1 para el más chico, 2 para el siguiente, y así. A ese lugar se le llama *rango*. Si hay empates, comparten el promedio de los lugares que ocuparían.
2. **Se promedian los lugares de cada grupo.** Si las edades no importaran, los tres grupos tendrían lugares parecidos entre sí, y cercanos al lugar promedio de todos.
3. **Se mide qué tan lejos queda cada grupo de ese lugar promedio.** Esa distancia, sumada y ponderada por el tamaño de cada grupo, da un número llamado *estadístico H*: entre más grande, más distintos son los grupos.
4. **Se compara H con lo que se esperaría solo por azar.** Eso produce un *valor p*, que se interpreta como se explicó en la Tercera parte (no es la probabilidad de que la diferencia sea real: es qué tan raro sería ver esta diferencia si en realidad no hubiera ninguna).

**Por qué usa lugares y no los números originales:** así no importa la forma de los datos (no exige una campana perfecta) y un valor extremo cuenta como "el último lugar", sin arrastrar todo el resultado. Esto es útil con escenarios como E7, que tiene valores muy altos.

**Tabla G7 — Ejemplo pequeño de Kruskal-Wallis: valores y lugares (rangos).**

| Valor | Grupo | Lugar (rango) |
|---|---|---|
| 1 | A | 1 |
| 2 | A | 2 |
| 3 | B | 3 |
| 4 | A | 4 |
| 5 | C | 5 |
| 6 | B | 6 |
| 7 | B | 7 |
| 8 | C | 8 |
| 9 | C | 9 |

Los lugares promedio son 2.3 para el grupo A, 5.3 para el B y 7.3 para el C, contra un promedio general de 5. Resultado: H = 5.07 y valor p = 0.079. **Aunque los grupos están claramente ordenados, con solo tres valores por grupo la prueba no alcanza a declarar diferencia** (0.079 es mayor que 0.05). Es la misma advertencia de la Tercera parte: con pocas réplicas, "no significativo" no significa "no hay diferencia".

**Ejemplo con datos reales (población final, valores sin ajustar):** en E1, H = 8.44 y valor p = 0.015; en E7, H = 20.85 y valor p = 0.00003. En ambos las tres edades dan resultados distintos; la prueba, por sí sola, no dice en qué dirección ni entre cuáles edades.

**Cómo leer el resultado y qué cuidar:**

- Un valor p menor a 0.05 dice que **al menos una** de las tres edades tiende a ser distinta. No dice cuál ni en qué dirección. Para eso se comparan las edades de dos en dos (12 con 33.5, 33.5 con 55 y 12 con 55) con Mann-Whitney, y se revisan los promedios y las medianas.
- **Tamaño de la diferencia:** el valor p no mide qué tan grande es el efecto. Se reporta además un tamaño del efecto (épsilon cuadrada, la fracción de la variación en los lugares que explica la edad; por convención, 0.01 es chico, 0.06 mediano y 0.14 grande).
- **Pocas réplicas:** con 10 simulaciones por edad (5 en E4 y E5), la prueba solo detecta diferencias grandes. Un resultado sin diferencia significativa no prueba que no la haya.
- **Muchas pruebas a la vez:** si se prueban 13 medidas en 11 unidades (143 pruebas), por puro azar se esperan unas 7 "diferencias significativas" aunque no hubiera ninguna. Por eso, junto al valor p se reporta un valor p ajustado (método de Holm), que lo vuelve más exigente.

### Plan de la vía rápida (ejecutado el 2 de octubre de 2026)

- **Datos:** `01_OFAT_agosto_codigo_congelado/resultados_totales_OFAT_20260819.csv` (180 filas) y, para esperanza de vida, los archivos `esperanza_vida_*.csv` de cada escenario.
- **Unidades:** los siete escenarios y las cuatro combinaciones de la Tabla G4.
- **Medidas:** población mínima, final y máxima; nacimientos y muertes totales; edad promedio y edad máxima al final; probabilidad promedio de morir y de reproducirse; cantidad de autorrealizados; Gini; desigualdad en las relaciones (cv_relacional); y esperanza de vida.
- **Resultado por cada unidad y medida:** valor p, valor p ajustado, tamaño del efecto, promedios por edad, dirección (sube, baja o sin patrón) y, si hay diferencia, las comparaciones de dos en dos.
- **Casos especiales:** si una medida no varía (por ejemplo, la población mínima de E7 vale 100 en todas), la prueba no se puede calcular y se reporta "sin variación".
- **Esperado por construcción:** la edad promedio al final, la edad máxima al final y la esperanza de vida dependen de la edad inicial (una población que arranca más vieja muere más vieja); se calculan, pero se marcan como "esperado, no hallazgo".
- **Interpretación:** exploratoria. Las combinaciones mezclan escenarios y se leen con la cautela de la Tabla G5.

### Resultados de la vía rápida

Se hicieron 143 pruebas (13 medidas por 11 unidades). Se pudieron calcular 141: en E7, la población mínima (vale 100 siempre) y la probabilidad promedio de morir (vale cero) no varían, así que la prueba no se puede calcular.

- **89 de las 141 dieron un valor p menor a 0.05 sin ajustar.** Por puro azar se esperarían unas 7 (el 5% de 141).
- **38 siguen siendo significativas tras el ajuste de Holm.** El ajuste es exigente a propósito: con tantas pruebas a la vez, una "diferencia" aislada tiene muchas oportunidades de aparecer por casualidad.
- **26 de esas 38 son esperadas por construcción:** edad promedio al final (9), edad máxima al final (9) y esperanza de vida (8). Una población que arranca más vieja termina más vieja y muere más vieja; que salgan significativas no es un descubrimiento.
- **Quedan 12 que sí son hallazgos** (Tabla G11).
- **Sensibilidad:** si el ajuste se hiciera solo dentro de cada unidad (13 pruebas en vez de 141), serían 52 las significativas. La cifra de 38 es la más conservadora.

**Tabla G11 — Efectos de la edad inicial que resisten el ajuste y no son esperados por construcción.**

| Unidad | Medida | Al subir la edad inicial | Valor p | Valor p ajustado | Tamaño del efecto |
|---|---|---|---|---|---|
| E3 | Población mínima | baja | 0.0002 | 0.0187 | 0.60 |
| E3 | Población final | baja | 0.0001 | 0.0146 | 0.62 |
| E3 | Muertes totales | sube | menor a 0.0001 | 0.0034 | 0.72 |
| E7 | Población final | sube | menor a 0.0001 | 0.0034 | 0.72 |
| E7 | Población máxima | sube | menor a 0.0001 | 0.0033 | 0.72 |
| E7 | Nacimientos totales | sube | 0.0001 | 0.0064 | 0.67 |
| E1 con E2 | Población mínima | baja | 0.0002 | 0.0239 | 0.28 |
| E1 con E2 | Población final | baja | 0.0002 | 0.0176 | 0.30 |
| E1 con E2 | Muertes totales | sube | menor a 0.0001 | 0.0043 | 0.34 |
| E1 con E2 | Autorrealizados | baja | 0.0004 | 0.0451 | 0.26 |
| E1, E3, E4 y E5 | Población mínima | baja | 0.0003 | 0.0263 | 0.19 |
| E1, E3, E4 y E5 | Población final | baja | 0.0001 | 0.0093 | 0.21 |

**Por qué E1 y E2 no aparecen solos.** En E1 y en E2, la población final y las muertes muestran la misma dirección que en E3 (baja y sube con la edad) y con tamaños de efecto grandes (de 0.29 a 0.37), pero su valor p ajustado queda entre 0.4 y 1. Con solo 30 simulaciones por escenario (10 por edad), la prueba no tiene fuerza suficiente para que un efecto de ese tamaño resista un ajuste por 141 pruebas. No significa que no haya efecto: significa que **no es concluyente**. Al juntar E1 con E2 (60 simulaciones) el mismo patrón sí resiste, lo que apoya que el efecto es real.

**Advertencia importante:** E3 y E7, los dos escenarios con efecto propio más claro, son justamente aquellos donde la seguridad explotó en casi todas las simulaciones (29 de 30 en E3 y 30 de 30 en E7; ver la Cuarta parte). Mientras no se aclare ese problema, estos hallazgos deben leerse con reserva.


---

## Séptima parte: el mercado de seguridad corregido (4 de octubre de 2026)

### Qué cambió, en lenguaje llano

Un habitante que necesita seguridad puede conseguirla de dos maneras: extrayéndola de un parche de recursos no renovables, o **comprándola a otro habitante**. Al que busca seguridad se le llama **comprador**; al que la entrega, **vendedor**; la **energía** es la moneda.

- **Parches.** Cada parche no renovable tiene un nivel (una "era"). Al agotarse, el parche se rellena y sube de nivel. En cualquier nivel, desde el 0, cada unidad de seguridad cuesta 10 elevado al nivel en energía (1, 10, 100, 1000…), más un gasto fijo de 0.05 por extracción (es un gasto, no una comisión: no se transfiere a nadie). Hasta el 5 de octubre el nivel 0 era gratis; ya no. La extracción puede ser parcial. El comprador evalúa cada parche con el costo de su era actual; el nivel 0 es el más barato y por eso en general se prefiere (resultado de la evaluación, no una regla).
- **Cuándo se abre el mercado entre habitantes.** Cuando el nivel promedio de los parches llega a 1 (en promedio, cada parche ya se agotó una vez).
- **Qué se vende.** Con `KillSwitch` apagado, solo el excedente de seguridad (lo que el habitante tiene por encima de su umbral personal); con `KillSwitch` activo, toda su seguridad.
- **Precio.** Es la energía que cuesta una unidad de seguridad. Cuando cambia la era, todos fijan el precio inicial en el costo promedio de los parches (ponderado por lo que les queda). Después cada vendedor ajusta el suyo por oferta y demanda: sube si es elegido, baja si no. El precio nunca baja del **costo del sistema vigente** (el mismo costo promedio ponderado de los parches), así que el piso se mueve con el sistema.
- **Transacción.** Si el comprador compra *q* unidades al precio *p*, paga *E = p × q* de energía. El vendedor entrega *q* de seguridad. El vendedor **produce** la seguridad que entrega: transmuta en seguridad la energía que cuesta crearla (el costo del sistema por unidad × q) y se queda con el resto de lo cobrado, que es su ganancia. Su propia seguridad no baja. Sin comisión entre habitantes; cada receptor paga el gasto fijo de 0.05.
- **Efecto en el sistema:** aparecen *q* unidades de seguridad (las que se entregan) y desaparece la energía *c × q*, con *c* el costo del sistema. La ganancia neta del vendedor en energía es *(p − c) × q*, no negativa porque el precio nunca baja del costo. Ya no existe el parámetro de la "mitad de lo cobrado" (0.5): se omitió.

**Cómo leer los resultados nuevos:** compare siempre contra la versión anterior sabiendo que **no son comparables** en seguridad, Gini ni transmutación (ver el aviso de la Primera parte).

### Qué archivo nuevo registra todo esto

Cada simulación guarda ahora `mercado_seguridad_S….csv` (una fila cada 10 pasos de tiempo), además de los totales en `resultado.json` (`mercado_ventas_total`, `mercado_security_entregada_total`, `mercado_energia_pagada_total`, `mercado_security_creada_total`, `nivel_parches_promedio_final`). La energía transmutada queda también en `cambios_energia` (destino `transmutacion_a_seguridad`).

**Tabla G12 — Columnas del archivo `mercado_seguridad`**

| Columna | Qué mide |
|---|---|
| `Tick` | Paso de tiempo (cada 10) |
| `Era` | Piso del nivel promedio de los parches (la "era" del sistema) |
| `Nivel_min`, `Nivel_prom`, `Nivel_max` | Nivel mínimo, promedio y máximo entre los parches no renovables |
| `Parches_nivel0`, `Parches_nivel1`, `Parches_nivel2`, `Parches_nivel3_o_mas` | Cuántos parches hay en cada nivel (el nivel 0 es el más barato: 1 de energía por unidad) |
| `Compuerta_abierta` | 1 si el mercado entre habitantes ya está habilitado (nivel promedio ≥ 1 y el interruptor encendido) |
| `Vendedores_activos` | Habitantes con seguridad vendible en ese momento |
| `Precio_parches` | Costo promedio de los parches, ponderado por lo que les queda |
| `Precio_min`, `Precio_prom`, `Precio_max`, `Precio_desv` | Precio de venta de los vendedores activos: mínimo, promedio, máximo y desviación |
| `Ventas_acum`, `Q_acum`, `E_acum`, `Seg_creada_acum` | Totales desde el inicio: número de ventas, seguridad entregada, energía pagada y seguridad creada por transmutación |

**Qué mostró la prueba de cinco corridas (4 de octubre, edad inicial 12):** el mercado funciona (53 a 232 ventas por corrida, abierto entre los pasos 1300 y 2260); la seguridad creada es exactamente la mitad de la energía pagada; la seguridad promedio final queda entre 24 y 29 (ya no explota) y el Gini entre 0.05 y 0.09. Tres de las cinco corridas se repitieron de forma independiente y dieron exactamente los mismos números. Cuando el mercado se abre ya casi no quedan parches gratis: en esas tres corridas había 0 o 1 parches en nivel 0 (de 90), así que el nivel promedio de 1 equivale en la práctica a "todos los parches se agotaron al menos una vez". Dos hallazgos para vigilar: (1) los precios de venta se dispersan muchísimo (de 0.0002 a más de 300,000, contra 10 a 100 en los parches) y el precio que realmente se paga es de apenas 1 a 2 de energía por unidad de seguridad; (2) en E7 la población final de las dos corridas (167 y 148) queda por debajo o en el borde del rango de las diez semillas anteriores (169 a 209); con solo dos corridas no se puede afirmar que sea un efecto.

**Cambios del 5 de octubre (a petición del usuario) y qué mostró su prueba:**
- El nivel 0 de los parches ya no es gratis: cuesta 1 de energía por unidad (más el gasto fijo de 0.05 por extracción). El 0.05 es un gasto, no una comisión: no se transfiere a nadie.
- Las cantidades de seguridad que se compran o extraen son siempre enteras.
- Al transferir energía o seguridad entre agentes, por cualquier modalidad, el que recibe paga el gasto fijo de 0.05 de energía (en la compraventa pagan los dos).
- Con KillSwitch activo, el comprador puede gastar hasta toda su energía y el vendedor ofrecer toda su seguridad.
- El precio de un vendedor nunca baja del precio del primer cambio de era, y solo se ajusta cuando quien lo evalúa puede comprar (un menor de 12 años con padre vivo no compra: recibe la seguridad como regalo).
- Ahorro dirigido: un agente con seguridad baja cuya energía no alcanza para pagar ni una unidad en la fuente más barata sigue juntando energía antes de salir a buscar seguridad.
- Prueba de cuatro corridas (resultados provisionales, no son el diseño final): sin extinción; ventas entre 3 y 110 por corrida; precio pagado de 12 a 19; seguridad promedio final de 24 a 30; Gini de 0.11 a 0.23. Las dos corridas de E7 llegan a la era 2 al final de los 10 años, con casi ningún dato de ventas en esa era. En la figura de precios y ventas (`figuras/precio_mercado_simulacion.png`), el precio mínimo se queda en el piso y el medio de los vendedores oscila muy por encima.

**Cambios del 6 de octubre (a petición del usuario):**
- El vendedor produce lo que entrega al costo del sistema; el piso del precio es el costo del sistema vigente (se mueve con él). Se quitó el 0.5 y el piso por excedente propio del agente.
- El precio se ajusta de nuevo para todos los candidatos evaluados (solo cuando quien evalúa tiene 12 años o más).
- Se corrigió un error: un vendedor elegido por un adulto se descartaba al día siguiente porque el programa lo trataba como un parche; ahora se conserva mientras viva y tenga seguridad vendible.
- Los menores de 12 años reciben también un regalo de energía al llegar a un familiar, y ya no pierden Social y Estima por un filtro (en una corrida original, 5,292 viajes de estima de menores con padre vivo dieron 3 ganancias).
- Prueba de cuatro corridas de 10 años: sin extinción; el precio pedido sigue al costo de los parches (en E7 s20260730, 66 a 74 contra 74 de los parches); ventas entre 0 y 16 (el mercado casi no opera en la era 1). Corridas de 20,000 días para ver las eras 2 y 3: carpeta `resultados_simulacion/02_pruebas_2_al_9_oct_mercado_seguridad/20261006_corrida_larga_20000`.

- Proporción de la pirámide (decisión del 6 de octubre): seguridad, social y estima se consumen ahora 10 veces más (0.04, 0.03 y 0.02 por día; la energía sigue en 0.05). Los recursos de los parches y las dotes no se escalaron, así que la seguridad promedio final baja a 0.5-1.2.
- El costo del sistema es el costo por unidad del parche con recurso de costo más bajo en ese momento. Con eso las ventas del mercado pasaron de 4-14 a 62-122 por corrida de 10 años.
- La meta del ahorro dirigido es una unidad de seguridad: el piso para salir a buscarla. Una vez que puede pagar una, compra o extrae lo que su energía permita, hasta lo que requiere. (El 6 de octubre era todas las unidades; con eso, entre 87% y 100% de los adultos quedaban con la energía como necesidad activa desde el día 1,000.)

**Renovables que escalan con la era (decisión del 7 de octubre):** la capacidad de cada parche renovable y su reposición diaria se multiplican por 10 elevado a la era k, igual que crece el costo de la seguridad; el costo de extraer renovables no cambia. En una prueba de 4 corridas de 10 años: la energía promedio por agente pasa de unos 50 a 400-700, el nivel de los parches llega a 2.8-3.1 (la era 3), las ventas del mercado suben a 114-266 (antes 62-122) y la población final es de 102-275. La estima promedio baja en varias corridas (3.7 a 19): posible efecto de que los agentes se queden con la necesidad de energía activa por la meta del ahorro dirigido.

**Estima por logro (decisión del 7 y 8 de octubre):** la estima de cualquier agente sube cuando cruza hacia arriba su umbral personal de energía, seguridad o social. Sube `d` días de metabolismo de estima (0.02 por día) por cruce. Desde el 8 de octubre `d` es **adaptativo y por grupo**: en el instante de cada cruce, `d` = agente-días vividos por el grupo del agente hasta ese momento / cruces del grupo hasta ese momento (incluido el actual). Dos grupos: menores de 12 años y adultos; mientras el grupo no tiene ningún cruce previo se usa la cuenta de todos juntos. Historia: 0.1 × el umbral (1.2 a 2 por cruce); 1 día (0.02, efecto despreciable); 30 días fijos (0.6); ventana de 365 días (descartada: la frecuencia de cruces no es constante, más de la mitad ocurren en los dos primeros años, el valor se disparaba a 30-54 y se congelaba). **Resultado de la prueba (E1 y E7, semilla 20260730, una corrida cada una):** el bono medio por cruce es ~2 puntos en los primeros años y sube hacia el final (~9 en E1 y ~20 en E7 en el último año), porque los cruces se vuelven raros y el cociente acumulado crece; en total se reparten 3,115 (E1) y 3,189 (E7) puntos en 10 años. En el archivo `cruces_umbral_S*.csv` cada cruce trae su bono, la base del cálculo (`menor`, `adulto`, `menor_conjunta`, `adulto_conjunta` o `fijo`) y `d`. Algunos agentes oscilan alrededor del umbral (hasta 56-60 cruces en su vida); decisión del usuario: no se corrige, que unos agentes tengan más logros que otros debe emerger de la simulación. Cuidado al comparar corridas: cualquier cambio altera la secuencia aleatoria y una semilla puede cambiar mucho (las muertes de menores de E1 con semilla 20260730 pasaron de 23 a 77 con un cambio que no tiene relación directa); por eso una sola semilla no sirve para atribuir una diferencia a un cambio.

**Extracción cooperativa (decisión del 8 de octubre):** lo que cada agente extrae de un parche (renovable o no renovable) se multiplica por el número de agentes que extraen de ese parche el mismo día, sin costo adicional (trabajo en equipo). Se liquida al final del día: cada agente recibe (n-1) veces su base adicional, limitado a lo que quede en el parche (si no alcanza, se reparte en proporción). Que un parche se agote de golpe por sobreexplotación es una consecuencia, no un defecto. En la prueba (E1 y E7, una corrida cada una) la cooperación ocurrió sobre todo en renovables (5,719 y 10,022 parche-días contra 36 y 42 en no renovables), con hasta 7 y 8 extractores, y solo en el 0.7% y el 0.5% de los parche-días el parche no alcanzó. Todas las extracciones (base y adicional) son en unidades enteras. Con ella E1 terminó con 140 habitantes (123 sin ella): una semilla, no atribuible. Parámetro `EXTRACCION_COOPERATIVA` (True por defecto).

**Bono al donador (sin cambios respecto al 13 de agosto de 2026):** quien dona energía o seguridad a un menor de 12 años gana Social y Estima (cantidad donada × factor de vínculo), un incentivo que se diseñó el 13 de agosto. Nota de interpretación: en la implementación el donador no decide donar (el regalo ocurre cuando el menor llega a su destino y el donador tiene excedente), así que el bono actúa sobre el estado de Social y Estima del donador y no sobre la decisión de donar. El 9 de octubre se programó un interruptor para apagarlo y comparar con y sin bono; en una prueba (E1, semilla 20260730, una corrida por versión) la ayuda no bajó al apagarlo; el usuario retiró el interruptor y el experimento, y el bono queda como estaba. El resumen de cada corrida trae `donador_bono_eventos_total` y `donador_bono_cantidad_total`.

**Archivos nuevos para vigilar la estructura social (7 de octubre, noche).** Cada simulación escribe ahora, además de los anteriores: `regalos_menores_S*.csv` (una fila por donación recibida por un menor: donante, receptor, tipo E=energía o S=seguridad con el camino por el que ocurrió, cantidad, factor de vínculo 0.2/0.175/0.15/0.1, si eran amigos, edades, si el receptor es huérfano), `cruces_umbral_S*.csv` (una fila por cruce con bono: agente, edad, necesidad, bono, base del cálculo y `d`), `censo_final_S*.csv` (una fila por agente vivo al terminar) y `extraccion_cooperativa_S*.csv` (una fila por parche y día con cooperación: número de extractores, base, adicional correspondiente y adicional aplicado). Las amistades se reconstruyen de `relaciones_S*.csv` (tipos `amigo`, `examigo_olvido`, `examigo_cupo`, con su tick) y las muertes de menores salen de `muertes_S*.csv`. Indicadores sugeridos para el análisis de las definitivas, por escenario y edad, con media y dispersión entre réplicas: duración de las amistades; donantes distintos por huérfano; reciprocidad; proporción de la ayuda por vínculo (amigo, hermano, desconocido) y por tipo; cruces por agente-día (menores y adultos); mortalidad de menores. Nota: el diagnóstico previo de la red de ayuda solo contaba el camino de búsqueda; el registro completo incluye también el camino de interacción.

**Qué se debe verificar en cada corrida nueva (comprobaciones, no supuestos):** que haya ventas (en la prueba anterior hubo cero), que la seguridad creada sea exactamente igual a la seguridad entregada, que el precio sí se mueva (con todos los precios iguales, el ajuste podría no hacer nada), y que la seguridad promedio y el Gini no vuelvan a explotar.

---

# ✅ ZONA VIGENTE — Material de apoyo

## Anexo V — Glosario de parámetros, hiperparámetros y variables (6 de septiembre de 2026) [VIGENTE]

*Origen: `docs/Glosario_Parametros_Hiperparametros.md`. Vigente como primer borrador. Copia al 6 de septiembre; la versión viva es `docs/Glosario_Parametros_Hiperparametros.md`.*

### Glosario de parámetros, hiperparámetros y variables — Simulador Maslow ABM

**Primer borrador — 6 sep 2026.** Cubre `DEFAULT_PARAMS` completo (`programas/20260729_MaslowSimulacion_optimizado.py`, líneas 637-1081) más los "hiperparámetros escondidos" (constantes fijas dentro de funciones, no expuestas como parámetro) que han salido en la investigación de esta sesión. No es exhaustivo para variables de estado (hay decenas por agente) — esas se listan solo como ejemplo en la categoría 4.

#### Cómo usar este glosario

- **Parámetro**: algo que decides antes de correr la simulación, para definir *qué experimento* estás corriendo (ej. cuántos agentes, si hay recursos concentrados). Cambiarlo cambia la pregunta que estás haciendo.
- **Hiperparámetro**: algo que decides antes de correr, pero que ajusta *cómo funciona por dentro* un mecanismo (ej. qué tan rápido crecen los umbrales de satisfacción). Cambiarlo no cambia la pregunta, cambia la respuesta que da el mismo mecanismo.
- La frontera entre ambos no siempre es nítida — algunos parámetros de diseño (los interruptores FIX-*) funcionan casi como hiperparámetros de "qué mecanismo usar", y se marcan como tal.

---

#### 1. Parámetros experimentales (definen el escenario)

**Tabla V1 — Parámetros experimentales (definen el escenario).**

| Nombre | Default | Qué define |
|---|---|---|
| `N_AGENTS` | 100 | Población fundadora inicial |
| `GridSize` | 30 | Tamaño del mundo (30×30 celdas) |
| `RecursosNoRenovables` | 1000 | Recursos totales no renovables al inicio |
| `MAX_TICKS` / `LIMIT_BY_MAX_TICKS` | 3000 / True | Límite de duración de la corrida |
| `edad_objetivo` (arg. de función, no en el dict) | 40.0 | Edad promedio inicial de la población |
| `KillSwitch` | True | Robo de energía entre agentes activado/desactivado |
| `ConcentratedStart` | False | Agentes concentrados o dispersos al iniciar |
| `ConcentratedResources` | False | Recursos concentrados o dispersos en el mapa |
| `normalizacion_tipo` (arg. de función) | "promedios" | Cómo se normalizan los factores: promedios / máximos / percentiles |
| `HAZARD_DISPARO_MODO` | "directa" | Cómo se sortea el evento de muerte/reproducción (4 modos, ver comentario en código) |
| `COETANEIDAD_MODO` | "bandas_comoda" | Cómo se combinan las 3 referencias (semilla/cohorte-anterior/población-actual) — 8 modos probados |
| `FIX_AE_MORTALIDAD_LOGISTICA` | False | Muerte por logística sobre razones (True) vs. ranking por cuantiles (False) |
| `FIX_AF_REPRODUCCION_LOGISTICA` | False | Igual que AE, para reproducción |
| `FIX_AD_REPRO_RESTRINGIDA_EDAD` | False | Restringir el sorteo de reproducción a agentes en edad reproductiva |
| `FIX_Y_PROTECCION_ACTIVA` | False | Protección de muerte activa (diseño experimental 2×2 de Tanda 1) |
| `COSTO_MOVIMIENTO_VECTORIAL` | True | Costo de movimiento vectorial vs. solo Energy (mismo experimento 2×2) |
| `MUERTE_SOLO_ENERGIA` | False | Si es True, un habitante solo muere al quedarse sin energía (recursos <= 0); se apagan la probabilidad semanal de muerte, la ruleta a los 100 años y la curva de supervivencia |
| `TRANSMUTATION_SWITCH` | True | Permite o no que un habitante compre seguridad a otro con energía (se abre cuando el nivel promedio de los parches no renovables llega a 1) |
| `TRANSMUTACION_FRACCION_VENDEDOR` | 0.5 | Fracción de la energía cobrada por un vendedor de seguridad que se transmuta en seguridad propia (0.5 = media jornada de trabajo). Nuevo en 20261002 |
| `MuerteNormal` / `MuerteProb` | False / True | Mecanismo de muerte: curva Kaplan-Meier fija vs. probabilidad dinámica |
| `ReproduccionSexual` | False | Reproducción sexual (inactivo por defecto — ver §5) |
| `MaxCrias` | 0 | Límite de hijos por agente (0 = sin límite) |
| `STOCK_INICIAL_FUNDADORES` | 1.0 | Multiplicador de la dote inicial de fundadores vs. nacidos (pensado para un OFAT futuro) |

#### 2. Hiperparámetros de calibración interna (ajustan cómo funciona un mecanismo)

**Tabla V2 — Hiperparámetros de calibración interna.**

| Nombre | Default | Mecanismo que calibra |
|---|---|---|
| `NeedsGrowthFactor` | 1.0E-4 | Qué tan rápido sube el umbral personal de satisfacción al satisfacerse (Escalada Hedónica) |
| `UMBRAL_INTERACCIONES` | 5 | Umbral fijo de interacciones (solo si `UMBRAL_AMISTAD_TIPO="fijo"`) |
| `SocialBoost` | 20 | Impulso social por interacción |
| `disminucion` | 0.05 | Tasa de disminución de recursos/costo |
| `energiaminima` | 10 | Energía mínima base (`e_min`), define los umbrales personales iniciales |
| `prob_ruleta` | 0.1 | Probabilidad de la "ruleta rusa" de muerte ≥100 años |
| `MAX_CONTACTOS` | 100 | Tamaño del buffer de memoria de contactos (ventana móvil, ver conversación sobre "memoria") |
| `UMBRAL_AMISTAD_PERCENTIL` / `_MINIMO` | 90 / 2 | Umbral emergente para formar amistad |
| `AMISTAD_OLVIDO_PERCENTIL` / `_TICKS` | 10 / 365 | Umbral para perder una amistad |
| `CUPO_AMISTAD_DECILES` | 10 | Tramos para calcular el cupo de amigos tipo Dunbar |
| `AMISTAD_GRACIA_TICKS` / `_FRAC` | 90 / 0.10 | Periodo de gracia antes de aplicar cupo/olvido |
| `CUPO_RECORTE_POR_CICLO` | 1 | Cuántos amigos se recortan por ciclo al exceder el cupo |
| `RUTAS_A_EVALUAR` | 3 | Cuántos destinos candidatos reciben evaluación detallada |
| `UMBRAL_MUERTES_KAPLAN_MEIER` | 15 | Muertes acumuladas para pasar de "Fase Inicial" a "Fase Dinámica" en `get_esperanza_vida_efectiva` (función ya no gobierna el comportamiento activo, ver nota abajo) |
| `DENSITY_RADIUS` | 3 | Radio para calcular densidad local |
| `DENSITY_PENALTY_SECURITY_MAX` / `_SOCIAL_MAX` | 30.0 / 20.0 | Penalización máxima por hacinamiento |
| `DENSITY_SPEED_REDUCTION_MAX` | 0.4 | Reducción máxima de velocidad por hacinamiento |
| **`peso_inicial` / `peso_muertes`** *(no está en `DEFAULT_PARAMS` — hardcoded en `get_esperanza_vida_efectiva`, línea ~8606)* | 0.3 / 0.7 | Mezcla entre referencia inicial y promedio histórico de muertes — el precedente de "memoria" discutido, hoy sin efecto real (función bypaseada) |
| **Factores de vínculo** *(hardcoded en `interact()` y `_evaluar_destino()`)* | ninguno=1.0×, amigos=1.5×, hermanos=1.75×, padre/hijo=2.0× | Cuánto pesa cada tipo de relación en transferencias e interacciones |

#### 3. Parámetros de infraestructura (no cambian el modelo, cambian cómo se ejecuta/registra)

**Tabla V3 — Parámetros de infraestructura (ejecución y registro).**

| Nombre | Default | Qué controla |
|---|---|---|
| `DATA_COLLECTION_INTERVAL` | 50 | Cada cuántos ticks se registran datos |
| `GLOBAL_AVERAGES_INTERVAL` | 50 | Cada cuántos ticks se recalculan promedios globales |
| `PARTIAL_SAVE_INTERVAL` | 2000 | Cada cuántos ticks se guarda un respaldo parcial |
| `FLUSH_CADA_TICKS` | 1000 | Cada cuántos ticks se vuelca el buffer de I/O a disco |
| `STOP_SIGNAL_FILE` | "DETENER.txt" | Nombre del archivo señal para detener limpiamente |
| `DIAG_CONTACTOS_INTERVAL` | 0 (apagado) | Diagnóstico de contactos, solo para calibración |
| `GenerateGraphs` | False | Si se generan gráficas al terminar |

#### 4. Variables de estado (cambian solas durante la corrida — ejemplos, no exhaustivo)

`age`, `recursos`, `satisfactores` (Energy/Security/Social/Esteem), `umbral_*_personal` (arrancan de una fórmula pero luego crecen con `NeedsGrowthFactor`), `episodio_activo`, `contactos_ticks`, `densidad_local`, `muertes_edad_acumuladas`, `cohortes_referencia` (se calcula una vez al inicio y se congela — ni parámetro ni variable de estado corriente, es una "foto" fija).

#### 5. Vestigios / rutas inactivas por defecto (existen en el código, no gobiernan el comportamiento actual)

- `self.hermanos` (lista, nunca se llena — hermanos se detecta por `.parent` compartido)
- `EsperanzaVida`, `SDVida`, `Natalidad`: heredados de una era anterior del modelo (NetLogo), inertes mientras `MuerteProb=True`
- `UMBRAL_AMISTAD_NETLOGO`: inerte mientras `UMBRAL_AMISTAD_TIPO="percentil"` (el default)
- `get_esperanza_vida_efectiva()` completa: reemplazada por la referencia fija (`cohortes_referencia`), solo *fallback* de compatibilidad
- `ReproduccionSexual=False`, `MuerteNormal=False`: rutas alternas no usadas en el comportamiento por defecto

---

*Pendiente: revisar si faltan hiperparámetros dentro de `_evaluar_destino`, `_motor_busqueda_netlogo` y las fórmulas de FIX-AE/AF que no quedaron capturados aquí — este borrador prioriza `DEFAULT_PARAMS` porque es la lista más fácil de auditar completa.*


---

# ⛔ ZONA HISTÓRICA — NO VIGENTE

> **A partir de aquí todo es material superado.** Los Anexos H1 a H3 son del diseño experimental anterior; el Anexo H4 es la versión previa de esta guía (mismo diseño que el actual, pero desactualizada). No usar para correr simulaciones ni análisis: en H1 a H3 las edades, los escenarios (E1 a E7), los nombres y los menús ya cambiaron. Por ejemplo, el "E8" de estos anexos (transmutación apagada) **no es** el E8 vigente (modo de coetaneidad alternativo). Se conservan completos, sin cambios de contenido, en orden cronológico.

## Anexo H1 — Guía de análisis del 21 de julio de 2026 [HISTÓRICO]

*Origen: `archivo/Guia_Analytics_superada_20260721.md`. Superada: describe el diseño experimental anterior (E1 a E7, código del 21 de julio). Sus propios reportes quedaron invalidados.*

### Guía de Análisis — 20261027_maslow_analytics_integrado.py

**Edgar Erasto Rodríguez Martínez — MCC UACM · versión 20260721**

---

#### ⚠️ Lea esto primero

Los reportes generados con códigos anteriores están **invalidados**. El mecanismo de amistad cambió por completo (ahora es emergente y produce miles de vínculos donde antes producía cero), la protección familiar revivió y los recursos no renovables vuelven a agotarse. El experimento OFAT se **re-ejecuta completo** bajo el simulador 20260721 (ver `Guia_Escenarios_Simulacion.md`). No analice carpetas de códigos viejos.

---

#### Novedades de esta versión del analizador (20260721)

Congruente con el simulador 20260721:

**Tabla H1-1 — Novedades del analizador del 21 de julio de 2026 (histórica).**

| Cambio | Qué trata |
|---|---|
| **Tipos de disolución** | El grafo de red distingue `examigo_olvido` (vínculo enfriado) y `examigo_cupo` (desplazado por cupo Dunbar), con estilo y leyenda propios. |
| **P8 congruente** | El análisis amigos↔longevidad cuenta **solo** vínculos vigentes (`tipo == 'amigo'`); las disoluciones no contaminan el conteo. |
| **PI-red nuevo** | `analizar_dinamica_amistades`: cuantifica formación vs. disolución por causa (olvido/cupo) y la razón disolución/formación como indicador de equilibrio. Genera `PIred_dinamica_amistades.png`. |

Correcciones heredadas de 20260716, aún vigentes:

**Tabla H1-2 — Correcciones heredadas del 16 de julio de 2026 (histórica).**

| Fix | Qué corrige |
|---|---|
| **F** | Mapeo `tick` → `Tick` (sin él, P7 fallaba siempre). |
| **G** | Criterio de extinción robusto al muestreo cada 50 ticks (P12). |
| **H** | P8 separa amistades iniciales (tick 0) de emergentes (tick > 0). |

---

#### Modo de ejecución

```bash
python 20261027_maslow_analytics_integrado.py --path "carpeta"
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

#### FASE 1 — Por carpeta

Correr Modo 1 en cada carpeta de escenario. Renombrar inmediatamente:

```
estadisticas_completas_*.csv  →  E1_25_estadisticas.csv
```

##### Validez de cada PI en carpeta individual

**Tabla H1-3 — Validez de cada pregunta de investigación en una carpeta individual, diseño anterior (histórica).**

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

#### FASE 2 — Merges (Modo 2)

**Tabla H1-4 — Combinaciones de carpetas (merges) y preguntas que responden, diseño anterior (histórica).**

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

#### FASE 3 — Mann-Whitney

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

##### Métricas clave

**Tabla H1-5 — Métricas clave para comparar escenarios, diseño anterior (histórica).**

| Columna | Mide |
|---|---|
| `ticks_totales` | Duración — depende ahora del criterio de paro (MAX_TICKS) |
| `nacimientos_totales` | Viabilidad reproductiva |
| `esperanza_vida_media` | Bienestar emergente |
| `gini_final` | Desigualdad material |
| `cv_relacional_final` | Desigualdad relacional |

---

#### Verificación antes de analizar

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

#### Notas

- **Dinámica de amistades:** en corridas largas, formación y disolución tienden al equilibrio (razón disol/form ≈ 1). Es el comportamiento esperado del mecanismo emergente; no es un defecto.
- **examigo_cupo puede ser 0:** si el olvido por frecuencia mantiene a los agentes por debajo de su cupo, el cupo Dunbar casi no actúa y no se registran `examigo_cupo`. Es un resultado real, no un fallo.
- **Criterio de paro:** `ticks_totales` ya no es una variable de resultado libre — depende del `MAX_TICKS` fijado. Compare solo corridas con el mismo horizonte.
- **ERP_Promedio**: calculado contra censo mock hardcodeado. Sin validez empírica. **No citar.**
- **Validación demográfica**: al completar E1(edad=25) y E7(edad=40), contrastar contra Isle Royale, ovejas Soay y gorilas del Virunga.

---

## Anexo H2 — Checklist de simulaciones del 21 de julio de 2026 [HISTÓRICO]

*Origen: `docs/Checklist_Simulaciones.md`. Superado: es el plan de corridas del diseño anterior (cinco edades, 50 simulaciones por corrida).*

### Checklist de simulaciones OFAT — 20260721

**Marque `[x]` cada corrida al terminarla y verificarla.**

Cada corrida barre 5 edades (5/15/25/35/45), con 10 réplicas por edad = 50 simulaciones.

En el menú:
- Número de simulaciones: **50**
- Número de **bloques: 10** (= réplicas por edad)
- Variable independiente: **28** (edad_objetivo)
- Método: **1** (rango) → mín **5**, máx **45**, paso **10**
- Normalización: **3** percentiles (o **1** promedios en E6)

Fijo en TODAS: densidad Sec=30 / Soc=20 (Enter), `DIAG_CONTACTOS_INTERVAL=0`, `LIMIT_BY_MAX_TICKS=True`, `MAX_TICKS=9125`, `TRANSMUTATION_SWITCH=True` (salvo E8).

---

#### Las corridas

**Tabla H2-1 — Corridas del experimento anterior (E1 a E8) y sus parámetros (histórica).**

| # | Hecha | Escenario | KillSwitch | ConcResources | ConcStart | Normalización (menú) | Transmut. |
|---|-------|---|---|---|---|---|---|
| 1 | [ANT] | E1 baseline | False | False | False | percentiles (3) | True |
| 2 | [NVA] | E2 KillSwitch | **True** | False | False | percentiles (3) | True |
| 3 | [ ]   | E3 RecConc | False | **True** | False | percentiles (3) | True |
| 4 | [ ]   | E4 AgtConc | False | False | **True** | percentiles (3) | True |
| 5 | [ ]   | E5 Ambos | False | **True** | **True** | percentiles (3) | True |
| 6 | [ ]   | E6 normProm | False | False | False | **promedios (1)** | True |
| 7 | [ ]   | E8 TransmutOff | False | False | False | percentiles (3) | **False** |

Cada corrida = 5 edades × 10 réplicas = 50 simulaciones. E8 aísla la transmutación (idéntico a E1, transmutación apagada).

---

#### Qué cambiar en `DEFAULT_PARAMS` por corrida

```python
"KillSwitch":             <ver tabla>,
"ConcentratedResources":  <ver tabla>,
"ConcentratedStart":      <ver tabla>,
"TRANSMUTATION_SWITCH":   <True, salvo E8 = False>,
```

En el **menú**: normalización 3=percentiles, 1=promedios (solo E6). Todo lo demás Enter.

---

#### Secuencia exacta en el menú (todas las corridas)

1. Número de simulaciones: **50**
2. Número de bloques: **10**
3. Parámetro variable independiente: **28**
4. Método: **1** (rango)
5. Valor mínimo: **5**
6. Valor máximo: **45**
7. Tamaño de paso: **10**
8. Normalización: **3** (o **1** en E6)
9. Resto: **Enter**

> Reparto: las 50 simulaciones reciben las 5 edades de forma cíclica (sim1→5, sim2→15, …, sim6→5, …). Con 10 bloques, cada edad queda con 10 réplicas.

---

#### Verificación al terminar (antes de marcar [x])

Copie `verificar.py` a la carpeta y ejecútelo, o corra:

```python
import pandas as pd, glob
d = pd.read_csv(glob.glob("relaciones_ACUMULADO_*.csv")[0])
print(d['tipo'].value_counts())
```
Debe verse `amigo` con tick>0. `dir relaciones_S*.csv` debe salir vacío. Una carpeta por corrida.

---

## Anexo H3 — Guía de escenarios de simulación del 21 de julio de 2026 [HISTÓRICO]

*Origen: `archivo/Guia_Escenarios_Simulacion.md`. Superada: describe los escenarios E1 a E7 del diseño anterior; los vigentes son E1 a E5, E8 y E9.*

### Guía rápida de simulación — 20260721_MaslowSimulacion_optimizado.py

**Edgar Erasto Rodríguez Martínez — MCC UACM · versión 20260721**

---

#### ⚠️ Lea esto primero

Esta versión (20260721) incorpora una **refactorización profunda del mecanismo social** y corrige la **causa raíz** que impedía la formación de amistades desde enero de 2026 (FIX-O), además de restaurar el agotamiento de recursos no renovables (FIX-S/T/U). El comportamiento demográfico cambió de forma sustancial respecto a **cualquier** versión anterior.

**Todas las réplicas OFAT previas quedan invalidadas.** El experimento se re-ejecuta desde cero con esta versión. No mezcle carpetas de versiones distintas en ningún merge.

Razones del cambio demográfico:

- **FIX-O** revivió la protección OR familiar (padre/hermano/amigo vivo), que llevaba meses inerte: las poblaciones se sostienen más y mueren menos.
- **FIX-T/U** restauraron el consumo de recursos no renovables: la extinción por recursos vuelve a ser posible.
- El **mecanismo de amistad** es ahora enteramente emergente (antes producía cero amistades).

---

#### Cambios clave de esta versión (16–21 jul 2026)

**Tabla H3-1 — Cambios clave de la versión del 21 de julio de 2026 (histórica).**

| Bloque | Qué trata |
|---|---|
| **FIX-A…E** | Registro de amistades iniciales, MAX_TICKS real, merge de huérfanos. |
| **FIX-I…M** | Contacto por **episodio de encuentro**; umbral de amistad **emergente por percentil**. |
| **FIX-O** | **Causa raíz**: `_agentes_dict` se creaba vacío y nunca se poblaba → ningún agente era localizable → cero amistades y protección familiar muerta. Corregido. |
| **FIX-P…R** | Olvido emergente + **cupo Dunbar** por deciles de contactos, con gracia y recorte gradual. Disolución por causa: `examigo_olvido` / `examigo_cupo`. |
| **FIX-S** | Condición de agotamiento de no renovables (comparaba contra el parámetro constante); totales de necesidades en la tabla. |
| **FIX-T** | **Persistencia de destino** (restaurada del NetLogo original). |
| **FIX-U** | **Transmutación condicionada**: un agente solo obtiene Seguridad de otro cuando los no renovables se agotaron. |
| **FIX-W** | **`TRANSMUTATION_SWITCH`**: enciende/apaga la transmutación. |

---

#### Parámetros nuevos del mecanismo social

Todos viven en `DEFAULT_PARAMS` y están en el menú interactivo (params 38–49).

**Tabla H3-2 — Parámetros nuevos del mecanismo social, versión del 21 de julio (histórica).**

| Parámetro | Default | Qué controla |
|---|---|---|
| `UMBRAL_AMISTAD_TIPO` | `percentil` | `percentil` (emergente) o `fijo` (contraste OFAT) |
| `UMBRAL_AMISTAD_PERCENTIL` | 97 | Percentil alto para **formar** amistad |
| `AMISTAD_OLVIDO_TIPO` | `percentil` | `percentil` / `promedio` / `fijo` / `ninguno` |
| `AMISTAD_OLVIDO_PERCENTIL` | 10 | Percentil bajo para **olvidar** amistad |
| `CUPO_AMISTAD_ACTIVO` | `True` | Activa el tope Dunbar emergente |
| `CUPO_AMISTAD_DECILES` | 10 | Tramos por nivel de contactos para derivar el cupo |
| `AMISTAD_GRACIA_TICKS` / `_FRAC` | 90 / 0.10 | Gracia inicial = `max(90, 0.10·MAX_TICKS)` |
| `CUPO_RECORTE_POR_CICLO` | 1 | Recorte gradual (amigos/ciclo al exceder cupo) |
| `TRANSMUTATION_SWITCH` | `True` | Transmutación: `True` = solo con no renovables agotados; `False` = deshabilitada |

**Semántica del mecanismo:** se forma amistad si dos agentes se reencuentran más seguido que el P97 de la población; se olvida si caen por debajo del P10; y cada agente no sostiene más amigos que el promedio de socios únicos de agentes con su nivel de contactos (cupo Dunbar emergente).

---

#### Tabla de escenarios (OFAT, 100 simulaciones)

**Tabla H3-3 — Escenarios del experimento anterior: parámetros y réplicas (histórica).**

| Escenario | KillSwitch | ConcentratedResources | ConcentratedStart | normalizacion_tipo | Réplicas |
|---|---|---|---|---|---|
| E1 baseline | False | False | False | percentiles | 10 + 10 |
| E2 KillSwitch | **True** | False | False | percentiles | 10 + 10 |
| E3 RecConc | False | **True** | False | percentiles | 10 + 10 |
| E4 AgtConc | False | False | **True** | percentiles | 5 + 5 |
| E5 Ambos | False | **True** | **True** | percentiles | 5 + 5 |
| E6 normProm | False | False | False | **promedios** | 5 + 5 |
| E7 edad40 | False | False | False | percentiles | 10 |

Cada escenario E1–E6 se corre en `edad=25` (y `edad=5` si se conserva ese brazo; ver nota Macondo abajo). E7 solo en `edad=40`.

---

#### ⚠️ Criterio de paro: use MAX_TICKS, no extinción

**Cambio importante respecto a versiones previas.** Con la protección social/familiar funcionando, la población puede alcanzar un régimen sostenible que **no agota** los recursos y **no llega a la extinción en tiempo razonable** (corridas de semanas sin terminar). Se recomienda:

```python
"LIMIT_BY_MAX_TICKS": True,
"MAX_TICKS": 8000,     # o el horizonte fijo que se decida para el OFAT
```

Un horizonte fijo hace además que las corridas sean **comparables entre sí**, requisito de un diseño OFAT. Si se corre `LIMIT_BY_MAX_TICKS: False`, verifique que la corrida efectivamente termina antes de comprometer días de cómputo.

---

#### Configuración por corrida

**1. Editar `DEFAULT_PARAMS`** según la tabla de escenarios, más el criterio de paro de arriba.

**2. Menú interactivo:**

**Tabla H3-4 — Respuestas del menú interactivo para una corrida, diseño anterior (histórica).**

| Prompt | Valor |
|---|---|
| Número de simulaciones | 10 (o 5 según escenario) |
| Variable independiente | **28** (edad_objetivo) |
| Método | 1 (rango) |
| Mín = Máx | **25** o **40** |
| Paso | 1 |
| Normalización | **3** = percentiles · **1** = promedios (solo E6) |
| Periodo de reporte | Enter |
| Radio de densidad | Enter (→ 3) |
| Umbral de densidad | Enter (→ 0.25) |
| Penalización Security | Enter (→ 30) |
| Penalización Social | Enter (→ 20) |

---

#### Reglas irrompibles

1. **Penalizaciones de densidad: siempre Enter** (Sec=30, Soc=20). Nunca 0.
2. **Fije el criterio de paro** (MAX_TICKS) y no lo cambie entre réplicas de un mismo experimento.
3. **`DIAG_CONTACTOS_INTERVAL = 0` en producción.** Solo 50 en pilotos de calibración.
4. **E1 usa `KillSwitch=False`; E2 usa `True`.**
5. **Nunca `Ctrl+C`.** Los buffers de I/O se vuelcan al final; interrumpir pierde los datos en RAM.
6. **Una carpeta por escenario.** Nunca mezclar timestamps de corridas distintas.

---

#### Verificación post-corrida (obligatoria)

```python
import pandas as pd, glob
d = pd.read_csv(glob.glob("relaciones_ACUMULADO_*.csv")[0])
print(d['tipo'].value_counts())
print("iniciales (tick 0):", (d['tick'] == 0).sum())
print("emergentes (amigo, tick>0):", ((d['tick'] > 0) & (d['tipo'] == 'amigo')).sum())
print("disueltas por olvido:", (d['tipo'] == 'examigo_olvido').sum())
print("disueltas por cupo:", (d['tipo'] == 'examigo_cupo').sum())
```

**Debe aparecer `amigo` con `tick > 0`** (amistades emergentes). Si sale cero, algo del mecanismo no se activó. También deben verse `examigo_olvido` y/o `examigo_cupo` en corridas suficientemente largas.

`ls relaciones_S*.csv` debe salir **vacío** (el merge recogió todo).

---

#### Corrida piloto de calibración

Antes de las 100 de producción, para verificar el mecanismo:

```python
"DIAG_CONTACTOS_INTERVAL": 50,   # activa diagnóstico [DIAG-AMISTAD] y los mensajes de formación
"LIMIT_BY_MAX_TICKS": True,
"MAX_TICKS": 3000,
```

1 simulación, edad=25, percentiles, resto Enter. Vigile en consola:

- `[DIAG-AMISTAD]`: `FORMADAS` vs `PERDIDAS (olvido / cupo)` — deben tender al equilibrio.
- La columna `Umbral_amistad` del `diagnostico_contactos_*.csv`.
- El agotamiento de no renovables en la columna `No_Renovables_Restantes` de la tabla en tiempo real: **debe bajar** hacia 0.

**Volver a `DIAG_CONTACTOS_INTERVAL: 0` para producción.**

---

#### Salidas por carpeta

**Tabla H3-5 — Archivos de salida por carpeta y para qué sirve cada uno (histórica).**

| Archivo | Uso |
|---|---|
| `datos_simulacion_ACUMULADO_*.csv` | Series de tiempo — fuente principal |
| `tabla_tiempo_real_ACUMULADO_*.csv` | Estado por tick, ahora con **totales de Energy/Security/Social/Esteem** y `No_Renovables_Restantes` |
| `muertes_ACUMULADO_*.csv` | Edad y causa de muerte |
| `relaciones_ACUMULADO_*.csv` | Padre, amigo, y **examigo_olvido / examigo_cupo**, con tick |
| `cambios_energia_ACUMULADO_*.csv` | Intercambios |
| `parches_transito_ACUMULADO_*.csv` | Visitas espaciales |
| `parametros_simulacion_ACUMULADO_*.csv` | Parámetros efectivos (incluye los nuevos del mecanismo social) |
| `resultados_totales_*.csv` | Resumen por réplica |

---

#### Nota sobre edad_objetivo (Macondo)

`edad_objetivo` controla la **media** de la distribución de edades iniciales, no la estructura de cohortes. El régimen `edad=5` es incoherente con un asentamiento fundacional tipo Macondo (equivaldría a un orfanato en la selva); `edad=25` produce una estructura de partida fundadora plausible. Considérese esto al interpretar los escenarios y al decidir si se conserva el brazo `edad=5`.

---

#### Hardware

- LAPTOP1: AMD Ryzen 5 3500U · 24 GB RAM
- LAPTOP2: AMD Ryzen 7 PRO 5850U · 16 GB RAM

Estimación: variable según horizonte de ticks y tamaño poblacional.

---

## Anexo H4 — Guía para la fase de análisis del 10 de septiembre de 2026 [HISTÓRICO]

*Origen: `archivo/Guia_Analisis_superada_20260910.md`. Superada por esta guía: sus preguntas y escenarios siguen valiendo, pero no incluye el estado actual ni las correcciones de fines de septiembre.*

### Guía para la fase de análisis de resultados

**Edgar Erasto Rodríguez Martínez — Maestría en Ciencias de la Computación, Universidad Autónoma de la Ciudad de México**
**Escrita el 10 de septiembre de 2026. Reemplaza a la guía anterior, que describía un diseño de experimento ya superado.**

---

#### Primera parte: qué se ha hecho hasta hoy

Antes de explicar cómo analizar, esto es lo que ya está listo y lo que todavía falta, verificado revisando directamente los archivos de la carpeta del proyecto (no es un supuesto):

**Ya está hecho:**

1. **Las simulaciones del experimento están completas.** Se corrieron ciento ochenta simulaciones en total: siete variantes distintas del modelo (llamadas "escenarios", numerados E1, E2, E3, E4, E5, E8 y E9), cada una repetida con tres edades iniciales distintas de la población, y cada combinación repetida varias veces con diferentes semillas de aleatoriedad (una semilla es el número que arranca la secuencia de números aleatorios; usar semillas distintas es como pedirle a diez personas distintas que tiren los mismos dados, para ver qué tan parecido sale el resultado).
2. **Los resultados de cada simulación están guardados**, uno por carpeta, dentro de la carpeta `resultados_simulacion/01_OFAT_agosto_codigo_congelado/simulaciones`.
3. **Existe un archivo con el resumen de las ciento ochenta simulaciones juntas** (una fila por simulación, con sus números finales: población final, población más baja que tocó, población más alta que alcanzó, cuántas muertes, cuántos nacimientos, etcétera). Este archivo se llama `01_OFAT_agosto_codigo_congelado/resultados_totales_OFAT_20260819.csv` y está dentro del conjunto de agosto.
4. **Ya se corrió, con datos reales, el análisis de "Población Mínima Viable"** — la pregunta de si el número más bajo de habitantes que tocó cada simulación (antes de recuperarse o de terminar) es un número que, según estudios científicos externos sobre conservación de especies, alcanzaría para que una población sobreviva a largo plazo sin problemas genéticos. Resultado obtenido: de las ciento ochenta simulaciones, ninguna se extinguió: las ciento ochenta terminaron con población viva. El número más bajo que tocaron, tomando la mitad de todas las simulaciones como referencia (la mediana), fue de 47 habitantes.
5. **Ya se armó, para cada uno de los siete escenarios por separado, un conjunto de archivos que junta las simulaciones de ese escenario en uno solo**, listos para que el programa de análisis los lea de corrido en vez de simulación por simulación. Estos conjuntos están guardados dentro de `resultados_simulacion`, en una carpeta llamada `01_OFAT_agosto_codigo_congelado/consolidado_por_escenario`, con una subcarpeta para cada escenario (`E1`, `E2`, `E3`, `E4`, `E5`, `E8`, `E9`).

**Todavía no se ha hecho** (es el trabajo que falta, y es justo lo que explica esta guía):

1. Correr, con estos datos reales, cada una de las veinte preguntas de investigación planteadas en la tesis (más allá de la Población Mínima Viable, que ya se corrió).
2. Comparar estadísticamente pares o grupos de escenarios entre sí (por ejemplo, comparar el escenario con robo de energía entre agentes contra el que no la tiene).
3. Actualizar el capítulo de resultados de la tesis con estos números — los que están ahí ahora son de una fase anterior y exploratoria del proyecto, con un modelo distinto al actual.

---

#### Segunda parte: cómo correr el análisis, paso a paso

##### Paso 1 — Abrir el programa de análisis

El programa se llama `20261027_maslow_analytics_integrado.py` y está guardado en la carpeta `programas`. Se corre así, desde una ventana de línea de comandos, parado dentro de esa carpeta:

```
C:\Users\alter\Desktop\.venv2\.venv\Scripts\python.exe 20261027_maslow_analytics_integrado.py
```

##### Paso 2 — Elegir el modo de trabajo

Al arrancar, el programa pregunta cómo se quiere analizar la información. Hay dos maneras:

- **Analizar un solo escenario.** Sirve para las preguntas que se pueden responder mirando nada más un escenario a la vez (se explica cuáles son, más abajo).
- **Combinar dos o más escenarios y analizarlos juntos.** Sirve para las preguntas que requieren comparar un escenario contra otro (por ejemplo, "¿el escenario con robo de energía entre agentes dura más o menos que el que no la tiene?"). El programa va a pedir, uno por uno, la ubicación de cada escenario que se quiera incluir en la comparación, y una etiqueta corta para identificarlo.

##### Paso 3 — Indicar la ubicación de los archivos

Cuando el programa pregunte por la ubicación ("ruta") de los archivos, hay que escribir la ubicación de la carpeta del escenario correspondiente, dentro de:

```
C:\Users\alter\Desktop\.venv2\resultados_simulacion\01_OFAT_agosto_codigo_congelado\consolidado_por_escenario\
```

seguido del nombre del escenario. Por ejemplo, para el Escenario 1:

```
C:\Users\alter\Desktop\.venv2\resultados_simulacion\01_OFAT_agosto_codigo_congelado\consolidado_por_escenario\E1
```

**Importante:** no hay que apuntar el programa a la carpeta general `resultados_simulacion` completa, ni a las carpetas individuales de cada simulación (las que tienen la fecha, el nombre del escenario y el número de semilla en su nombre). El programa necesita los archivos ya juntados por escenario, que son los que están dentro de `01_OFAT_agosto_codigo_congelado/consolidado_por_escenario`.

##### Paso 4 — Qué significan los siete escenarios

Para entender las comparaciones que siguen, esto es lo que cambia entre un escenario y otro (todos parten del mismo escenario base, el Escenario 1, y cada uno de los demás le cambia una sola cosa):

**Tabla H4-1 — Escenarios vigentes al 10 de septiembre de 2026, copia de la Tabla G2 (histórica).**

| Escenario | Qué tiene distinto respecto al Escenario 1 (la línea base) |
|---|---|
| **E1** | Ninguna diferencia — es la línea base contra la que se comparan los demás |
| **E2** | Se activa el robo de energía entre habitantes (un habitante puede quitarle recursos a otro por la fuerza) |
| **E3** | Los recursos del entorno están agrupados en pocos lugares, en vez de repartidos por todo el mapa |
| **E4** | Los habitantes empiezan agrupados en un solo lugar, en vez de repartidos por todo el mapa |
| **E5** | Combina E3 y E4 al mismo tiempo: recursos agrupados y habitantes agrupados |
| **E8** | Cambia la manera en que el modelo decide, para cada habitante, contra qué grupo de referencia comparar su situación al calcular su probabilidad de morir o de tener hijos |
| **E9** | La probabilidad de morir depende únicamente de si al habitante le falta energía, y ya no de las demás necesidades (seguridad, vida social, autoestima) |

---

#### Tercera parte: las veinte preguntas de investigación, una por una

Para cada pregunta se indica: qué archivos usa, si se puede responder con un solo escenario o si necesita comparar varios, y en ese segundo caso, cuáles escenarios hay que combinar.

**Pregunta 1 — ¿Aparecen habitantes que se especializan en tener muchos hijos, mientras otros no tienen ninguno?**
Se puede responder con un solo escenario. Usa el archivo de relaciones familiares. Se corre en cualquier escenario por separado.

**Pregunta 2 — ¿Hay familias fundadoras cuya descendencia domina a las demás con el paso del tiempo?**
Se puede responder con un solo escenario. Usa el archivo de relaciones familiares.

**Pregunta 3 — ¿Qué efecto tiene, combinado, que los recursos y los habitantes estén agrupados o repartidos?**
Necesita comparar cuatro escenarios a la vez: E1, E3, E4 y E5 (las cuatro combinaciones posibles de "recursos agrupados o no" cruzado con "habitantes agrupados o no").

**Pregunta 4 — ¿Los papeles que juegan los habitantes dentro de la comunidad (por ejemplo, quién reparte recursos y quién los recibe) son estables en el tiempo, o cambian todo el tiempo?**
Se puede responder con un solo escenario.

**Pregunta 5 — ¿Hay habitantes que constantemente regalan su energía a otros, sin recibir nada a cambio?**
Se puede responder con un solo escenario. Es especialmente relevante compararlo entre E1 y E2, para ver si el robo de energía entre agentes cambia este comportamiento — aunque cada uno se puede correr por separado primero.

**Pregunta 6 — ¿Tener hijos a edad temprana acorta la vida de quien los tuvo?**
Se puede responder con un solo escenario. Usa el archivo de relaciones familiares junto con el de muertes.

**Pregunta 7 — ¿Las familias que se extinguen por completo muestran algún patrón en común en su fundador?**
Se puede responder con un solo escenario.

**Pregunta 8 — ¿Los habitantes con más amistades viven más tiempo?**
Se puede responder con un solo escenario.

**Pregunta adicional sobre amistades — ¿Cómo se comporta, con el tiempo, la formación y la pérdida de amistades?**
Se puede responder con un solo escenario.

**Pregunta 9 — Cuando el modelo tiene recursos agrupados, ¿los lugares más visitados son los que se acaban (no renovables) o los que se regeneran solos (renovables)?**
Solo tiene sentido en los escenarios donde los recursos SÍ están agrupados: E3 o E5.

**Pregunta 10 — ¿Aparece un "corredor" de paso frecuente entre zonas del mapa?**
Se puede responder con un solo escenario, pero es más informativo en E3 o E5 (recursos agrupados), donde es más probable que aparezca un patrón así.

**Pregunta 11 — ¿Cuando se agotan los recursos que no se regeneran, la población empieza a caer?**
Se puede responder con un solo escenario.

**Pregunta 12 — ¿El nivel de desigualdad material anticipa que una simulación vaya a extinguirse?**
Se puede responder con un solo escenario, siempre que dentro de ese escenario haya al menos algunas simulaciones extintas y algunas que sobrevivieron, para poder comparar. Con el diseño actual, ninguna de las ciento ochenta simulaciones se extinguió, así que esta pregunta, con los datos actuales, no tiene manera de responderse — haría falta un escenario donde sí ocurran extinciones.

**Pregunta 13 — ¿Activar el robo de energía entre habitantes hace que la simulación dure más, o hace que colapse antes?**
Necesita comparar dos escenarios: E1 (sin extracción) contra E2 (con extracción).

**Pregunta 14 — ¿La desigualdad material y la desigualdad en las relaciones sociales van siempre de la mano, o pueden separarse?**
Se puede responder con un solo escenario.

**Pregunta 15 — ¿Cuando los recursos están agrupados en vez de repartidos, aumenta la desigualdad material?**
Necesita comparar dos escenarios: E1 (recursos repartidos) contra E3 (recursos agrupados).

**Pregunta 16 — ¿Vivir en una zona muy poblada reduce la cantidad de nacimientos, como si la aglomeración actuara de anticonceptivo?**
Se puede responder con un solo escenario.

**Pregunta 17 — ¿La población y los recursos oscilan en ciclos repetidos, como sube y baja una población de presas y depredadores?**
Se puede responder con un solo escenario, pero solo tiene sentido en simulaciones que hayan durado lo suficiente (al menos cinco mil pasos de tiempo simulado, llamados "ticks") para que un ciclo alcance a completarse más de una vez.

**Pregunta 18 — ¿Qué condiciones producen mayor variedad de papeles distintos entre los habitantes?**
Necesita comparar los siete escenarios juntos: E1, E2, E3, E4, E5, E8 y E9.

**Pregunta 19 — Cuando los recursos están agrupados, ¿los lugares más visitados concentran una porción mucho mayor de las visitas totales, comparado con cuando los recursos están repartidos?**
Necesita comparar dos escenarios: E1 (recursos repartidos) contra E3 (recursos agrupados).

**Pregunta 20 — ¿Las familias con más descendencia tienen menos muertes de bebés y niños pequeños?**
Se puede responder con un solo escenario.

---

#### Cuarta parte: cómo se comparan dos escenarios entre sí, en términos sencillos

Cuando una pregunta pide comparar escenarios (por ejemplo, la Pregunta 13, robo de energía entre agentes sí o no), el programa usa una prueba llamada **prueba de Mann-Whitney**. En palabras simples: es una manera de responder "¿el grupo A tiende a dar números más altos que el grupo B, o es pura casualidad de la muestra que tomamos?", sin necesitar suponer que los números se comportan siguiendo una campana perfecta (lo que en estadística se llama una distribución normal) — algo que no se puede garantizar de antemano en un modelo tan complejo como este. La prueba entrega dos números:

- **Un número llamado "U"**, que resume la comparación (su valor exacto no se interpreta solo, sirve para el cálculo).
- **Un número llamado "valor p"**, que va de 0 a 1 y responde: "si en realidad no hubiera ninguna diferencia real entre los dos grupos, ¿qué tan probable sería ver, por pura casualidad, una diferencia tan grande como la que efectivamente vimos?". Si ese número es menor a 0.05 (es decir, menor al cinco por ciento), se acostumbra a decir que la diferencia observada probablemente sea real y no un accidente de la muestra.

Con siete y con cinco repeticiones por escenario y edad (el número de simulaciones que se corrieron por cada combinación), esta prueba puede detectar diferencias medianas o grandes entre escenarios, pero no está diseñada para detectar diferencias muy pequeñas — eso requeriría correr muchas más repeticiones de cada escenario.

---

#### Nota importante de honestidad metodológica

Ninguna de estas veinte preguntas se ha corrido todavía con los datos actuales — esta guía describe cómo hacerlo, no reporta resultados ya obtenidos (la única excepción, ya corrida y con resultado real, es la de Población Mínima Viable, descrita en la primera parte). Cuando se corran, hay que anotar con cuidado, para cada resultado, si viene de comparar un solo escenario (una sola condición) o de comparar varios — porque una comparación entre pocos escenarios (como la de solo cinco repeticiones, en el caso de E4 y E5) no tiene la misma fuerza estadística que una con diez repeticiones, y eso hay que decirlo al reportar el resultado, no darlo como si tuviera el mismo peso.
