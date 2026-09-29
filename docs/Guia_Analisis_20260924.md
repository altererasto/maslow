# Guía para la fase de análisis de resultados

**Edgar Erasto Rodríguez Martínez — Maestría en Ciencias de la Computación, Universidad Autónoma de la Ciudad de México**
**Actualizada el 24 de septiembre de 2026. Reemplaza a la guía del 10 de septiembre.**

---

## Primera parte: qué se ha hecho hasta hoy

**Ya está hecho:**

1. **Las simulaciones del experimento están completas.** Ciento ochenta simulaciones: siete variantes del modelo ("escenarios" E1, E2, E3, E4, E5, E8 y E9), cada una con tres edades iniciales de la población, cada combinación repetida varias veces con distintas semillas de aleatoriedad (el número que arranca la secuencia de "azar" de la simulación — usar semillas distintas es como pedirle a diez personas que tiren los mismos dados, para ver qué tan parecido sale el resultado).
2. **Los resultados de cada simulación están guardados**, uno por carpeta, dentro de `resultados_simulacion`.
3. **Existe un archivo resumen de las ciento ochenta simulaciones juntas** (una fila por simulación): `resultados_totales_OFAT_20260819.csv`, directamente dentro de `resultados_simulacion`.
4. **El análisis de "Población Mínima Viable" ya se corrió, con datos reales.** Pregunta: el número más bajo de habitantes que tocó cada simulación, ¿alcanza los umbrales que estudios externos de conservación de especies consideran seguros? Resultado: de las ciento ochenta simulaciones, ninguna se extinguió. El número más bajo que tocaron, tomando el valor de en medio (la mediana) de las ciento ochenta, fue de 47 habitantes.
5. **Ya se armó, por escenario, un conjunto de archivos que junta las simulaciones de ese escenario en uno solo.** Están en `resultados_simulacion\consolidado_por_escenario\`, una subcarpeta por escenario.
6. **Las veinte preguntas de investigación ya se corrieron, con datos reales, para cada uno de los siete escenarios por separado.** Los reportes (texto, tablas y gráficas) están guardados en `resultados_simulacion\analisis_por_escenario\`, una subcarpeta por escenario.

**Todavía no se ha hecho:**

1. Comparar estadísticamente escenarios entre sí (por ejemplo, extracción competitiva sí contra no) — se explica cómo, en la Segunda parte de esta guía.
2. Actualizar el capítulo de resultados de la tesis con estos números.
3. Agregar a la tesis (`referencias.bib`) las dos referencias bibliográficas que usa el análisis de Población Mínima Viable — hoy solo están mencionadas dentro del programa, no citadas formalmente.

---

## Segunda parte: cómo correr las comparaciones entre escenarios (lo único que falta correr)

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

| Comparación | Para qué pregunta                                                                      |
|---|----------------------------------------------------------------------------------------|
| E1 con E2 | LISTO! Efecto de la extracción competitiva (Pregunta 13)                               |
| E1 con E3 | LISTO! Efecto de agrupar los recursos (Preguntas 15 y 19)                              |
| E1, E3, E4 y E5 juntos | LISTO! Efecto combinado de agrupar recursos y agrupar habitantes (Pregunta 3)          |
| Los siete escenarios juntos | LISTO! Qué condiciones producen más variedad de papeles entre habitantes (Pregunta 18) |

(El resto de las veinte preguntas ya están respondidas, escenario por escenario, en `resultados_simulacion\analisis_por_escenario\` — no requieren volver a correrse, salvo que se quiera revisar algo puntual.)

**Aviso (28 sep 2026) — "duración" ya no sirve para comparar escenarios.** Con el diseño actual, las 180 simulaciones llegan siempre al mismo límite fijo de 3650 pasos de tiempo (ninguna se extingue antes) — así que comparar "cuánto duró" da siempre el mismo número, sin importar el efecto real de lo que se está probando. Las Preguntas 13 y 3 usan "duración" como su resultado principal, y por eso salieron sin nada que reportar. **En cualquier comparación entre escenarios, hay que revisar en el reporte, en vez de duración: muertes totales y esperanza de vida media** (relevantes en todas), además de las variables propias de cada pregunta (población, Gini, etc. — esas sí varían entre escenarios).

### Recordatorio — qué es cada escenario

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
