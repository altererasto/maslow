# Guía para la fase de análisis de resultados

**Edgar Erasto Rodríguez Martínez — Maestría en Ciencias de la Computación, Universidad Autónoma de la Ciudad de México**
**Actualizada el 2 de octubre de 2026. Reemplaza a la del 24 de septiembre (se conservaron las marcas y notas que añadió el autor). Al final se incluyen, en orden cronológico, las guías anteriores.**


---

> **Mapa de esta guía.**
> - **VIGENTE:** Partes 1 a 5 y el Anexo V (glosario). Es lo que describe el experimento actual.
> - **HISTÓRICO, NO VIGENTE:** Anexos H1 a H4, en orden cronológico. H1 a H3 describen el diseño anterior (cinco edades, escenarios E1 a E7). H4 es la versión previa de esta misma guía: usa el diseño actual, pero sin el estado al día ni las correcciones de fines de septiembre. Sirven solo como registro.
> - Cada tabla tiene un nombre (Tabla G1, V1, H1-1…) para poder citarla; el índice está justo debajo.

**Índice de tablas**

- **Tabla G1** — Comparaciones entre escenarios y preguntas que responde cada una
- **Tabla G2** — Qué cambia cada escenario respecto a la línea base (E1)
- **Tabla G3** — Preguntas de investigación: umbrales de decisión y escenarios donde se analiza cada una
- **Tabla V1** — Parámetros experimentales (definen el escenario)
- **Tabla V2** — Hiperparámetros de calibración interna
- **Tabla V3** — Parámetros de infraestructura (ejecución y registro)
- **Tabla H1-1** — Novedades del analizador del 21 de julio de 2026 (histórica)
- **Tabla H1-2** — Correcciones heredadas del 16 de julio de 2026 (histórica)
- **Tabla H1-3** — Validez de cada pregunta de investigación en una carpeta individual, diseño anterior (histórica)
- **Tabla H1-4** — Combinaciones de carpetas (merges) y preguntas que responden, diseño anterior (histórica)
- **Tabla H1-5** — Métricas clave para comparar escenarios, diseño anterior (histórica)
- **Tabla H2-1** — Corridas del experimento anterior (E1 a E8) y sus parámetros (histórica)
- **Tabla H3-1** — Cambios clave de la versión del 21 de julio de 2026 (histórica)
- **Tabla H3-2** — Parámetros nuevos del mecanismo social, versión del 21 de julio (histórica)
- **Tabla H3-3** — Escenarios del experimento anterior: parámetros y réplicas (histórica)
- **Tabla H3-4** — Respuestas del menú interactivo para una corrida, diseño anterior (histórica)
- **Tabla H3-5** — Archivos de salida por carpeta y para qué sirve cada uno (histórica)
- **Tabla H4-1** — Escenarios vigentes al 10 de septiembre de 2026, copia de la Tabla G2 (histórica)

---

# ✅ ZONA VIGENTE — Partes 1 a 5

## Primera parte: qué se ha hecho hasta hoy

**Ya está hecho:**

1. **Las simulaciones del experimento están completas.** Ciento ochenta simulaciones: siete variantes del modelo ("escenarios" E1, E2, E3, E4, E5, E8 y E9), cada una con tres edades iniciales de la población, cada combinación repetida varias veces con distintas semillas de aleatoriedad (el número que arranca la secuencia de "azar" de la simulación — usar semillas distintas es como pedirle a diez personas que tiren los mismos dados, para ver qué tan parecido sale el resultado).
2. **Los resultados de cada simulación están guardados**, uno por carpeta, dentro de `resultados_simulacion`.
3. **Existe un archivo resumen de las ciento ochenta simulaciones juntas** (una fila por simulación): `resultados_totales_OFAT_20260819.csv`, directamente dentro de `resultados_simulacion`.
4. **El análisis de "Población Mínima Viable" ya se corrió, con datos reales.** Pregunta: el número más bajo de habitantes que tocó cada simulación, ¿alcanza los umbrales que estudios externos de conservación de especies consideran seguros? Resultado: de las ciento ochenta simulaciones, ninguna se extinguió. El número más bajo que tocaron, tomando el valor de en medio (la mediana) de las ciento ochenta, fue de 47 habitantes.
5. **Ya se armó, por escenario, un conjunto de archivos que junta las simulaciones de ese escenario en uno solo.** Están en `resultados_simulacion\consolidado_por_escenario\`, una subcarpeta por escenario.
6. **Las veinte preguntas de investigación ya se corrieron, con datos reales, para cada uno de los siete escenarios por separado.** Los reportes (texto, tablas y gráficas) están guardados en `resultados_simulacion\Analisis_por_escenario\`, una subcarpeta por escenario.

**Todavía no se ha hecho:**

1. Interpretar las comparaciones entre escenarios, que **ya se corrieron** (E1 con E2, E1 con E3, factorial E1/E3/E4/E5 y los siete juntos; están en `resultados_simulacion\comparaciones_entre_escenarios\`). Falta releer las Preguntas 3 y 13 con muertes totales y esperanza de vida en lugar de duración.
2. Actualizar el capítulo de resultados de la tesis con estos números.
3. Agregar a la tesis (`referencias.bib`) las dos referencias bibliográficas que usa el análisis de Población Mínima Viable — hoy solo están mencionadas dentro del programa, no citadas formalmente.

---

## Segunda parte: cómo correr las comparaciones entre escenarios (ya corridas; se conserva por si hay que repetirlas)

### Paso 1 — Abrir el programa de análisis

```
C:\Users\alter\Desktop\.venv2\.venv\Scripts\python.exe programas\20260721_maslow_analytics_integrado.py
```

### Paso 2 — Elegir "Combinar dos o más escenarios"

El programa pregunta el modo de trabajo. Para comparar escenarios, se elige el modo de combinación — **no hay que copiar ni mover ningún archivo a mano**: el programa pide, una por una, la ubicación de cada escenario a comparar, con una etiqueta corta, y él mismo los junta por dentro. Formato exacto que pide:

```
etiqueta | ruta
```

Ejemplo real, para comparar E1 contra E2:

```
E1 | C:\Users\alter\Desktop\.venv2\resultados_simulacion\consolidado_por_escenario\E1
E2 | C:\Users\alter\Desktop\.venv2\resultados_simulacion\consolidado_por_escenario\E2
listo
```

Se escribe `listo` cuando ya se ingresaron todos los escenarios de esa comparación.

### Paso 3 — Qué comparar, con quién

**Tabla G1 — Comparaciones entre escenarios y preguntas que responde cada una.**

| Comparación | Para qué pregunta                                                                      |
|---|----------------------------------------------------------------------------------------|
| E1 con E2 | LISTO! Efecto de la extracción competitiva (Pregunta 13)                               |
| E1 con E3 | LISTO! Efecto de agrupar los recursos (Preguntas 15 y 19)                              |
| E1, E3, E4 y E5 juntos | LISTO! Efecto combinado de agrupar recursos y agrupar habitantes (Pregunta 3)          |
| Los siete escenarios juntos | LISTO! Qué condiciones producen más variedad de papeles entre habitantes (Pregunta 18) |

(El resto de las veinte preguntas ya están respondidas, escenario por escenario, en `resultados_simulacion\Analisis_por_escenario\` — no requieren volver a correrse, salvo que se quiera revisar algo puntual.)

**Aviso (28 sep 2026) — "duración" ya no sirve para comparar escenarios.** Con el diseño actual, las 180 simulaciones llegan siempre al mismo límite fijo de 3650 pasos de tiempo (ninguna se extingue antes) — así que comparar "cuánto duró" da siempre el mismo número, sin importar el efecto real de lo que se está probando. Las Preguntas 13 y 3 usan "duración" como su resultado principal, y por eso salieron sin nada que reportar. **En cualquier comparación entre escenarios, hay que revisar en el reporte, en vez de duración: muertes totales y esperanza de vida media** (relevantes en todas), además de las variables propias de cada pregunta (población, Gini, etc. — esas sí varían entre escenarios).

### Recordatorio — qué es cada escenario

**Tabla G2 — Qué cambia cada escenario respecto a la línea base (E1).**

| Escenario | Qué tiene distinto respecto al Escenario 1 (la línea base) |
|---|---|
| **E1** | Ninguna diferencia — es la línea base |
| **E2** | Extracción competitiva activada (un habitante puede quitarle recursos a otro) |
| **E3** | Recursos agrupados en pocos lugares, en vez de repartidos |
| **E4** | Habitantes agrupados en un solo lugar al inicio, en vez de repartidos |
| **E5** | Combina E3 y E4: recursos y habitantes agrupados |
| **E8** | Cambia contra qué grupo de referencia se compara cada habitante al calcular su probabilidad de morir o reproducirse |
| **E9** | La probabilidad de morir depende solo de la energía, no de las otras tres necesidades |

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
| P13 | ¿Activar la extracción competitiva entre habitantes hace que la simulación dure más, o hace que colapse antes? | Diferencia en muertes totales o esperanza de vida (ya no en duración) | Sin diferencia | **E1 contra E2** |
| P14 | ¿La desigualdad material y la desigualdad en las relaciones sociales van siempre de la mano, o pueden separarse? | Valor absoluto de r menor a 0.3 (se separan) | r mayor a 0.7 (van juntas) | Un escenario |
| P15 | ¿Cuando los recursos están agrupados en vez de repartidos, aumenta la desigualdad material? | Gini mayor con recursos agrupados | Gini similar | **E1 contra E3** |
| P16 | ¿Vivir en una zona muy poblada reduce la cantidad de nacimientos, como si la aglomeración actuara de anticonceptivo? | r negativa y significativa | Sin correlación | Un escenario |
| P17 | ¿La población y los recursos oscilan en ciclos repetidos, como sube y baja una población de presas y depredadores? | Pico significativo de autocorrelación (la serie se parece a sí misma con cierto retraso) | Sin estructura periódica | Un escenario con al menos 100 registros por corrida. Hoy sin datos suficientes |
| P18 | ¿Qué condiciones producen mayor variedad de papeles distintos entre los habitantes? | Diferencias de diversidad (índice de Shannon) mayores a 0.1 entre condiciones | Diferencias menores a 0.1 | **Los 7 escenarios juntos** (E1, E2, E3, E4, E5, E8, E9) |
| P19 | Cuando los recursos están agrupados, ¿los lugares más visitados concentran una porción mucho mayor de las visitas totales, comparado con cuando los recursos están repartidos? | Porcentaje mucho mayor con recursos agrupados | Porcentaje similar | **E1 contra E3** |
| P20 | ¿Las familias con más descendencia tienen menos muertes de bebés y niños pequeños? | r negativa | r cercana a 0 | Un escenario |
| PMV | ¿El punto más bajo de población que toca cada simulación está dentro de los rangos que la literatura de conservación considera viables? | Piso de 50 o más (corto plazo) y de 500 o más (largo plazo); referencia de 98 | Piso por debajo de esos valores | Las 180 simulaciones juntas (`resultados_totales`), o por escenario |

**Respuesta ya obtenida para PMV (180 simulaciones):** ninguna se extinguió, pero el piso mediano fue de 47 habitantes — por debajo del umbral de 50 en 95 de las 180 simulaciones, y en ninguna llega a 500. No es un "sí" limpio: sobreviven, pero pasan por niveles que la literatura de conservación considera riesgosos.

**Dos avisos de lectura:**
- En las comparaciones, **no usar "duración"** como resultado (ver el aviso de la Segunda parte): usar muertes totales y esperanza de vida media.
- Las preguntas P3, P13, P15, P18 y P19 **no se leen del reporte de un solo escenario** — ahí el programa compara contra un grupo vacío y da números sin sentido. Se leen de las carpetas de `comparaciones_entre_escenarios`.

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
| `KillSwitch` | True | Extracción competitiva entre agentes activada/desactivada |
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
| `MUERTE_SOLO_ENERGIA` | False | Mortalidad depende únicamente de energía, no de los 4 satisfactores |
| `TRANSMUTATION_SWITCH` | True | Permite o no la vía de transmutación de Energy a Security |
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

### Guía de Análisis — 20260721_maslow_analytics_integrado.py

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
python 20260721_maslow_analytics_integrado.py --path "carpeta"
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
2. **Los resultados de cada simulación están guardados**, uno por carpeta, dentro de la carpeta `resultados_simulacion`.
3. **Existe un archivo con el resumen de las ciento ochenta simulaciones juntas** (una fila por simulación, con sus números finales: población final, población más baja que tocó, población más alta que alcanzó, cuántas muertes, cuántos nacimientos, etcétera). Este archivo se llama `resultados_totales_OFAT_20260819.csv` y está directamente dentro de `resultados_simulacion`.
4. **Ya se corrió, con datos reales, el análisis de "Población Mínima Viable"** — la pregunta de si el número más bajo de habitantes que tocó cada simulación (antes de recuperarse o de terminar) es un número que, según estudios científicos externos sobre conservación de especies, alcanzaría para que una población sobreviva a largo plazo sin problemas genéticos. Resultado obtenido: de las ciento ochenta simulaciones, ninguna se extinguió: las ciento ochenta terminaron con población viva. El número más bajo que tocaron, tomando la mitad de todas las simulaciones como referencia (la mediana), fue de 47 habitantes.
5. **Ya se armó, para cada uno de los siete escenarios por separado, un conjunto de archivos que junta las simulaciones de ese escenario en uno solo**, listos para que el programa de análisis los lea de corrido en vez de simulación por simulación. Estos conjuntos están guardados dentro de `resultados_simulacion`, en una carpeta llamada `consolidado_por_escenario`, con una subcarpeta para cada escenario (`E1`, `E2`, `E3`, `E4`, `E5`, `E8`, `E9`).

**Todavía no se ha hecho** (es el trabajo que falta, y es justo lo que explica esta guía):

1. Correr, con estos datos reales, cada una de las veinte preguntas de investigación planteadas en la tesis (más allá de la Población Mínima Viable, que ya se corrió).
2. Comparar estadísticamente pares o grupos de escenarios entre sí (por ejemplo, comparar el escenario con extracción competitiva contra el que no la tiene).
3. Actualizar el capítulo de resultados de la tesis con estos números — los que están ahí ahora son de una fase anterior y exploratoria del proyecto, con un modelo distinto al actual.

---

#### Segunda parte: cómo correr el análisis, paso a paso

##### Paso 1 — Abrir el programa de análisis

El programa se llama `20260721_maslow_analytics_integrado.py` y está guardado en la carpeta `programas`. Se corre así, desde una ventana de línea de comandos, parado dentro de esa carpeta:

```
C:\Users\alter\Desktop\.venv2\.venv\Scripts\python.exe 20260721_maslow_analytics_integrado.py
```

##### Paso 2 — Elegir el modo de trabajo

Al arrancar, el programa pregunta cómo se quiere analizar la información. Hay dos maneras:

- **Analizar un solo escenario.** Sirve para las preguntas que se pueden responder mirando nada más un escenario a la vez (se explica cuáles son, más abajo).
- **Combinar dos o más escenarios y analizarlos juntos.** Sirve para las preguntas que requieren comparar un escenario contra otro (por ejemplo, "¿el escenario con extracción competitiva dura más o menos que el que no la tiene?"). El programa va a pedir, uno por uno, la ubicación de cada escenario que se quiera incluir en la comparación, y una etiqueta corta para identificarlo.

##### Paso 3 — Indicar la ubicación de los archivos

Cuando el programa pregunte por la ubicación ("ruta") de los archivos, hay que escribir la ubicación de la carpeta del escenario correspondiente, dentro de:

```
C:\Users\alter\Desktop\.venv2\resultados_simulacion\consolidado_por_escenario\
```

seguido del nombre del escenario. Por ejemplo, para el Escenario 1:

```
C:\Users\alter\Desktop\.venv2\resultados_simulacion\consolidado_por_escenario\E1
```

**Importante:** no hay que apuntar el programa a la carpeta general `resultados_simulacion` completa, ni a las carpetas individuales de cada simulación (las que tienen la fecha, el nombre del escenario y el número de semilla en su nombre). El programa necesita los archivos ya juntados por escenario, que son los que están dentro de `consolidado_por_escenario`.

##### Paso 4 — Qué significan los siete escenarios

Para entender las comparaciones que siguen, esto es lo que cambia entre un escenario y otro (todos parten del mismo escenario base, el Escenario 1, y cada uno de los demás le cambia una sola cosa):

**Tabla H4-1 — Escenarios vigentes al 10 de septiembre de 2026, copia de la Tabla G2 (histórica).**

| Escenario | Qué tiene distinto respecto al Escenario 1 (la línea base) |
|---|---|
| **E1** | Ninguna diferencia — es la línea base contra la que se comparan los demás |
| **E2** | Se activa la extracción competitiva entre habitantes (un habitante puede quitarle recursos a otro por la fuerza) |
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
Se puede responder con un solo escenario. Es especialmente relevante compararlo entre E1 y E2, para ver si la extracción competitiva cambia este comportamiento — aunque cada uno se puede correr por separado primero.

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

**Pregunta 13 — ¿Activar la extracción competitiva entre habitantes hace que la simulación dure más, o hace que colapse antes?**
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

Cuando una pregunta pide comparar escenarios (por ejemplo, la Pregunta 13, extracción competitiva sí o no), el programa usa una prueba llamada **prueba de Mann-Whitney**. En palabras simples: es una manera de responder "¿el grupo A tiende a dar números más altos que el grupo B, o es pura casualidad de la muestra que tomamos?", sin necesitar suponer que los números se comportan siguiendo una campana perfecta (lo que en estadística se llama una distribución normal) — algo que no se puede garantizar de antemano en un modelo tan complejo como este. La prueba entrega dos números:

- **Un número llamado "U"**, que resume la comparación (su valor exacto no se interpreta solo, sirve para el cálculo).
- **Un número llamado "valor p"**, que va de 0 a 1 y responde: "si en realidad no hubiera ninguna diferencia real entre los dos grupos, ¿qué tan probable sería ver, por pura casualidad, una diferencia tan grande como la que efectivamente vimos?". Si ese número es menor a 0.05 (es decir, menor al cinco por ciento), se acostumbra a decir que la diferencia observada probablemente sea real y no un accidente de la muestra.

Con siete y con cinco repeticiones por escenario y edad (el número de simulaciones que se corrieron por cada combinación), esta prueba puede detectar diferencias medianas o grandes entre escenarios, pero no está diseñada para detectar diferencias muy pequeñas — eso requeriría correr muchas más repeticiones de cada escenario.

---

#### Nota importante de honestidad metodológica

Ninguna de estas veinte preguntas se ha corrido todavía con los datos actuales — esta guía describe cómo hacerlo, no reporta resultados ya obtenidos (la única excepción, ya corrida y con resultado real, es la de Población Mínima Viable, descrita en la primera parte). Cuando se corran, hay que anotar con cuidado, para cada resultado, si viene de comparar un solo escenario (una sola condición) o de comparar varios — porque una comparación entre pocos escenarios (como la de solo cinco repeticiones, en el caso de E4 y E5) no tiene la misma fuerza estadística que una con diez repeticiones, y eso hay que decirlo al reportar el resultado, no darlo como si tuviera el mismo peso.
