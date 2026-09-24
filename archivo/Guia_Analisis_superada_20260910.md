# Guía para la fase de análisis de resultados

**Edgar Erasto Rodríguez Martínez — Maestría en Ciencias de la Computación, Universidad Autónoma de la Ciudad de México**
**Escrita el 10 de septiembre de 2026. Reemplaza a la guía anterior, que describía un diseño de experimento ya superado.**

---

## Primera parte: qué se ha hecho hasta hoy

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

## Segunda parte: cómo correr el análisis, paso a paso

### Paso 1 — Abrir el programa de análisis

El programa se llama `20260721_maslow_analytics_integrado.py` y está guardado en la carpeta `programas`. Se corre así, desde una ventana de línea de comandos, parado dentro de esa carpeta:

```
C:\Users\alter\Desktop\.venv2\.venv\Scripts\python.exe 20260721_maslow_analytics_integrado.py
```

### Paso 2 — Elegir el modo de trabajo

Al arrancar, el programa pregunta cómo se quiere analizar la información. Hay dos maneras:

- **Analizar un solo escenario.** Sirve para las preguntas que se pueden responder mirando nada más un escenario a la vez (se explica cuáles son, más abajo).
- **Combinar dos o más escenarios y analizarlos juntos.** Sirve para las preguntas que requieren comparar un escenario contra otro (por ejemplo, "¿el escenario con extracción competitiva dura más o menos que el que no la tiene?"). El programa va a pedir, uno por uno, la ubicación de cada escenario que se quiera incluir en la comparación, y una etiqueta corta para identificarlo.

### Paso 3 — Indicar la ubicación de los archivos

Cuando el programa pregunte por la ubicación ("ruta") de los archivos, hay que escribir la ubicación de la carpeta del escenario correspondiente, dentro de:

```
C:\Users\alter\Desktop\.venv2\resultados_simulacion\consolidado_por_escenario\
```

seguido del nombre del escenario. Por ejemplo, para el Escenario 1:

```
C:\Users\alter\Desktop\.venv2\resultados_simulacion\consolidado_por_escenario\E1
```

**Importante:** no hay que apuntar el programa a la carpeta general `resultados_simulacion` completa, ni a las carpetas individuales de cada simulación (las que tienen la fecha, el nombre del escenario y el número de semilla en su nombre). El programa necesita los archivos ya juntados por escenario, que son los que están dentro de `consolidado_por_escenario`.

### Paso 4 — Qué significan los siete escenarios

Para entender las comparaciones que siguen, esto es lo que cambia entre un escenario y otro (todos parten del mismo escenario base, el Escenario 1, y cada uno de los demás le cambia una sola cosa):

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

## Tercera parte: las veinte preguntas de investigación, una por una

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

## Cuarta parte: cómo se comparan dos escenarios entre sí, en términos sencillos

Cuando una pregunta pide comparar escenarios (por ejemplo, la Pregunta 13, extracción competitiva sí o no), el programa usa una prueba llamada **prueba de Mann-Whitney**. En palabras simples: es una manera de responder "¿el grupo A tiende a dar números más altos que el grupo B, o es pura casualidad de la muestra que tomamos?", sin necesitar suponer que los números se comportan siguiendo una campana perfecta (lo que en estadística se llama una distribución normal) — algo que no se puede garantizar de antemano en un modelo tan complejo como este. La prueba entrega dos números:

- **Un número llamado "U"**, que resume la comparación (su valor exacto no se interpreta solo, sirve para el cálculo).
- **Un número llamado "valor p"**, que va de 0 a 1 y responde: "si en realidad no hubiera ninguna diferencia real entre los dos grupos, ¿qué tan probable sería ver, por pura casualidad, una diferencia tan grande como la que efectivamente vimos?". Si ese número es menor a 0.05 (es decir, menor al cinco por ciento), se acostumbra a decir que la diferencia observada probablemente sea real y no un accidente de la muestra.

Con siete y con cinco repeticiones por escenario y edad (el número de simulaciones que se corrieron por cada combinación), esta prueba puede detectar diferencias medianas o grandes entre escenarios, pero no está diseñada para detectar diferencias muy pequeñas — eso requeriría correr muchas más repeticiones de cada escenario.

---

## Nota importante de honestidad metodológica

Ninguna de estas veinte preguntas se ha corrido todavía con los datos actuales — esta guía describe cómo hacerlo, no reporta resultados ya obtenidos (la única excepción, ya corrida y con resultado real, es la de Población Mínima Viable, descrita en la primera parte). Cuando se corran, hay que anotar con cuidado, para cada resultado, si viene de comparar un solo escenario (una sola condición) o de comparar varios — porque una comparación entre pocos escenarios (como la de solo cinco repeticiones, en el caso de E4 y E5) no tiene la misma fuerza estadística que una con diez repeticiones, y eso hay que decirlo al reportar el resultado, no darlo como si tuviera el mismo peso.
