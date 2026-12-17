# Ideas y textos del autor para la tesis

Aquí van los textos de Edgar que vale la pena conservar para la tesis. Las citas son textuales (con su fecha). Debajo de cada una va dónde podría ir y qué cuidado de método pide. El texto final de la tesis lo escribe el autor.

---

## 1. El diseño del simulador como evolución (5 dic 2026)

> "En algún lugar de la tesis, quizá en la introducción, debemos señalar que el mecanismo de diseño del simulador ha sido análogo a la evolución: han prosperado los modelos que simultáneamente tienen más sobrevivencia y congruencia con las condiciones humanas y del entorno. Y para eso necesitamos añadir un diagrama como árbol de la vida que muestre los diversos brazos probados desde que inicie en Netlogo"

- **Dónde:** en la introducción (1.3 Descripción del Modelo) o en una sección nueva de Metodología sobre el proceso de diseño (cerca de 4.6 Dilema Epistemológico).
- **Figura:** `figuras/arbol_evolutivo_brazos.html`.
- **Cuidado de método:** es selección artificial, porque elige el diseñador y no la naturaleza. La viabilidad fue criterio de selección, así que no puede reportarse como resultado emergente.

## 2. La analogía del laboratorio (6 dic 2026)

> "'anclada', 'acotada', 'vara promedio' 'umbral propio' son el equivalente, en ratones de laboratorio (que no me encanta) o en muestras biológicas. Cada piloto es una muestra. Estamos haciendo experimentos no biológicos, pero experimentos. Sería discutible si estamos usando el método científico, pero también ha resultado ciencia desde lo puramente experimental. [...] El código usado en cada piloto es el 'ADN' que usarán sus 'descendientes'. Estamos iterando cambiando de un espacio a otro de las n-dimensiones del simulador"

- **Dónde:** junto a la idea 1.
- **Afinación sugerida:**
  - configuración = cepa;
  - semilla = individuo (un piloto = 4 individuos de la misma cepa);
  - ronda = generación.
- **Lectura:** el recorrido es una búsqueda en el espacio de parámetros.

## 3. La pizarra: una "matriz de matrices" como función objetivo (6 dic 2026)

> "creo que tendríamos que registrar esa 'puntuación de viabilidad' [...] pero sería una matriz de matrices [...] en un eje [...] el piloto [...] que sería la variable independiente, en otro eje la tabla [...] con la diferencia entre [las métricas] y los valores de referencia, entonces, en ese eje tendría qué tanto se acerca o se aleja de lo esperado y esa es la 'función objetivo a optimizar' [...] en otro eje estaría las diferentes configuraciones usadas."

> "un mecanismo de comunicación de la información de alto nivel, o sea, lo que quepa en una pizarra con postit en cuadrícula"

- **Dónde:** en Metodología (4.5 Estrategia de Validación Demográfica). Es el criterio con que se compararon los pilotos.
- **Implementación:** `--pizarra` en el Analytics y `figuras/pizarra_pilotos.html`. La distancia es el promedio de cuánto se aleja cada métrica de su referencia.
- **Cuidado de método:** si la distancia se usa para elegir la configuración, ya no sirve para validarla. Hay que separar las métricas de selección de las de validación.

## 4. La escala que "escupe" la dinámica (6 dic 2026)

> "¡la escala me la estoy cuchareando! ¡para que uno o más de los factores escupan la escala! Necesitamos un factor del inventario [...] que dé un número que haga que la curva de mapeo [...] 'mapee' al que está en su vara y/o al que está por encima de la vara a la vida y que al que está bajo su vara lo mapee a la muerte. Y que no se vea tan obvio que es una escala, que resulte de la dinámica. Sí! Lo sé! Es trampa!"

- **Dónde:** en la discusión (5.6) o en 4.6, como reflexión honesta sobre la calibración.
- **Respuesta de método:** elegir un factor porque da la escala deseada es calibrar, y se declara como tal (modelado orientado a patrones, Grimm et al. 2005). La única escala que no se calibra es la de los recursos: morir de hambre fija la capacidad de carga. Por eso existe la rama sin motor de muerte.

## 5. Las tres loterías (6 dic 2026)

> "a lo mejor puede servir un sorteo [...] tres sorteos: de quienes están arriba de su vara, de quienes están en su vara, de quienes están bajo su vara. ¿cómo participan? tendrán tantos boletos en el sorteo como el resultado de multiplicar por 1000 la probabilidad que arroje el mapeo, ajá, ¿y cuántos premios hay? No, Edgar, si dices cuántos premios hay estás diciendo cuántas muertes hay y es justo el resultado que debe salir de la dinámica"

- **Dónde:** discusión (5.6). Es un buen ejemplo de razonamiento que se autocorrige.
- **Respuesta:**
  - sin un número fijo de premios, los boletos equivalen a sorteos independientes, que es lo que ya hace el simulador;
  - fijar los premios fija las muertes;
  - los premios solo pueden salir de la dinámica si los da la escasez de recursos, que es otra vez Sugarscape.

## 6. El recorte: volver a lo básico (6 dic 2026)

> "Downsizing sin motor de probabilidad, solo muerte por hambre ¿y por seguridad? ¿existen estudios al respecto? ¿y sobre los otros satisfactores? Uy, esto es básico y no lo ví!"

- **Dónde:** en 4.6 o en las conclusiones, como el giro que dio origen a la rama sin motor de muerte.
- **Antecedente:** Epstein y Axtell 1996 (Sugarscape).

## 7. Contención contra la optimización sin fin (6 dic 2026)

> "El reto será que yo mismo me contenga para evitar hacer optimizaciones recurrentes en la rama de vara cómoda en vez de correcciones."

- **Dónde:** en 4.6, sobre los límites del ajuste.
- **Regla vigente (7 dic):** las constantes de la rama anclada sí pueden moverse cuantas veces haga falta (ordenada al origen y pendiente). El aviso de optimización recurrente aplica a los mecanismos.

---

## Decisiones de diseño que deben mencionarse en la tesis

- **4.1.3 Coetaneidad: modos de comparación.**
  - La vara cómoda (la comparación más favorable de las tres) se adoptó en agosto de 2026 porque fue la primera sin extinción a 30 años, y se congeló el 6 de diciembre de 2026.
  - La vara suma se descartó el 7 de diciembre de 2026: en las rondas 18 y 19 dio peor ajuste que el promedio.
  - Queda la vara promedio.
  - Párrafo sugerido para que el autor lo reescriba: *"La comparación más favorable (vara cómoda) se adoptó por viabilidad y no por fundamento teórico. Tras probar el promedio y la suma de las tres varas, se conservó el promedio, que trata a los tres grupos de comparación por igual y dio el mejor ajuste demográfico de las dos."*
- **Proceso de diseño (idea 1):** el árbol de ramas y la razón de cada cierre.

---

## 8. Hipótesis de viabilidad de las ramas con motor de probabilidad (8 dic 2026)

Planteada por el autor antes de ver los resultados de la monoanclada:

> "Hipótesis: en las ramas con motor de probabilidad existen valores de sus constantes con los que la población evita la extinción."

**Monoanclada** (una sola constante, la escala k):
- Prueba: ronda 22, pilotos 129-133. Cinco niveles de k, fijados antes de correr, de 0.5 % a 10 % de muerte anual en la vara, con 4 semillas y 30 años cada uno.
- Resultado: confirmada en la rejilla probada. Ninguna de las 20 corridas se extinguió.
- Pendiente: encontrar los límites del rango viable ampliando la rejilla a 0.1 %, 0.25 %, 20 % y 30 % (ronda 25, pilotos 146-149, en curso).

**Bianclada** (antes "anclada": ordenada c, pendiente b y constante de reproducción):
- Prueba: rondas 18, 19 y 21, pilotos 106-108, 116-118 y 125-128. Combinaciones de b (1, 2 y 3) y de la constante de reproducción (−5 a −8), con 4 semillas y 30 años.
- Resultado: confirmada. Ninguna corrida se extinguió. Con b = 1 y REPRO_C −6 (piloto 116), la población queda prácticamente estable (−0.03 %/año).
- Diferencia con la monoanclada: aquí las constantes se buscan para acercarse a la literatura (1 %/año, Siler). En la monoanclada, k se recorre sin ajustarla.

**Avisos de método:**
- En la bianclada, sobrevivir fue un criterio para elegir las constantes, así que no puede reportarse como resultado emergente. En la monoanclada sí puede, porque la rejilla se fijó antes de correr.
- "Evitar la extinción" se probó solo en 30 años. Varios pilotos que sobreviven decrecen (129: −0.9 %/año; 108: −1.6 %/año). Con esa tasa no se extinguen en 30 años, pero sí más adelante. Conviene decir "no se extinguió en 30 años" o probar horizontes más largos.
- Hay otra rama, la desanclada acotada (120-122), que se extinguió siempre. Es la monoanclada con k = 0, así que sirve de contraejemplo: no cualquier valor de la constante evita la extinción.

---

## 9. Contexto: entre cazadores-recolectores y primeros agricultores (8 dic 2026)

> "A modo de contexto, conceptualmente, se puede entender que el conjunto de modelos desarrollados al realizar este trabajo situan a los agentes en una dinámica de transición entre grupos sociales de cazadores- recolectores y de los primeros agricultures, pues se estima que son sociedades complejas libres del conjunto de necesidades artificiales de las sociedades modernas. El desarrollo de un modelo exige del modelador identificar las diferentes "capas" del fenómeno que pretende "replicar", en este caso, el autor desmonta el complejo conjunto de necesidades culturalmente creadas y las simplifica usando la fácilmente comprensible "teoría de Maslow" del comportamiento humano. Con el reto adicional de identificar y programar las relaciones que cotidianamente se dan por ciertas en y entre los conjuntos "individuos" y "entorno"."

- **Dónde:** en 1.3 Descripción del Modelo, o al inicio de 3.6 (Metodología de Modelado Basado en Agentes) como justificación del alcance.
- **Por qué encaja:**
  - las referencias de validación ya son de cazadores-recolectores (Gurven y Kaplan 2007, Kaplan et al. 2000);
  - el simulador tiene renovables, no renovables, cultivo y eras tecnológicas, que se pueden leer como el paso a la agricultura.
- **Cuidado de método 1:** la idea de sociedades "libres de necesidades artificiales" tiene un antecedente que conviene citar: la "sociedad opulenta original" de Sahlins (1972). También tiene críticas, porque esas sociedades tenían prestigio, intercambio y desigualdad. Conviene decir "con menos necesidades creadas" en vez de "libres de ellas".
- **Cuidado de método 2:** el modelo no reproduce esas sociedades. Usa sus datos demográficos como referencia. Se puede decir "se sitúa en" o "toma como referencia", no "replica".
- **Estilo (R1-R4):** al redactar, partir la segunda frase y evitar las comillas de ironía en "replicar" y "capas".

---

## 10. El abaratamiento en esfuerzo y los bienes secundarios (10 dic 2026)

> "uuuuuuuuuf! eso tendría su paralelismo en las sociedades reales con la disminución continua del costo de los bienes secundarios con el avance tecnológico"

Comentario del usuario al resultado de la ronda 28: en la bianclada, todo se vuelve más barato medido en días de trabajo (energía −2.3 a −2.6 %/año, Seguridad −0.7 a −1.1 %/año).

- **Dónde:** en la discusión de resultados (Capítulo 5), junto a la productividad laboral.
- **Por qué encaja:** es el "trabajo comandado" de Adam Smith. Nordhaus (1996) midió el precio de la luz en horas de trabajo y encontró una caída enorme en dos siglos (cifra por verificar en la fuente). El modelo produce el mismo fenómeno sin haberlo programado: sale de la tecnología y del agotamiento.
- **Cuidado de método 1:** en el modelo no hay sector secundario. Energía y Seguridad se extraen de parches, así que las dos son actividades primarias (recolección y minería). El paralelismo es con el abaratamiento en esfuerzo en general, no con la manufactura.
- **Cuidado de método 2:** la Seguridad se abarata menos que la energía porque se agota. En las sociedades reales también se abaratan menos los bienes escasos. Ese contraste es más fuerte como hallazgo que el abaratamiento general.

## La suerte conspira para vivir (5 dic 2026)

> "Sobre la justificación, pensé justificar diciendo que, de alguna manera, la suerte conspira para vivir."
> "el punto neutro es la probabilidad de morir cuando eres un agente promedio respecto a todas las varas de todos los factores. Pensemos en sentido contrario, que valores extremos puede alcanzar D por construcción (por los valores de los factores que lo integran)? Identificando esos extremos buscamos su punto medio y lo usamos como punto neutro."

- **Dónde quedó:** main.tex, sección "Ramas del motor demográfico y líneas base", subsección "El punto neutro" (14 dic 2026).
- **Comentario:** con la forma acotada de los términos, los extremos de D son finitos y su punto medio es D = 0, el agente que está en la vara de cada factor. La frase sostiene que ese agente promedio tenga una probabilidad baja de morir (1 % anual en las ramas con motor). Cuidado de método: el 1 % sigue siendo una decisión de escala, no sale de la dinámica. Se declaró como tal en el cuadro de parámetros de diseño.

## 11. El costo de producir leche y de menstruar (16 dic 2026)

> "Es una demanda energética producir leche y menstruar. Generalmente se prioriza a la cría en lugar de la reproducción. Aunque hay gente bien fértil. Edgar Mixcoha Hernánez. 2026-12-16 Mixcoha, 2026, Whatsaapc"

- **Dónde quedó:** main.tex, junto a la infertilidad de la lactancia (capítulo de metodología), citado como comunicación personal (Mixcoha2026 en referencias.bib).
- **Por qué encaja:** justifica las dos pausas del ciclo reproductivo, la lactancia de 694 días y el ciclo de 28 días, y que la dote final se entregue al hijo antes de volver a ahorrar.
- **Cuidado de método 1:** una comunicación personal sostiene la idea, no las cifras. Los 694 días ya vienen de Bongaarts y Kaplan. Los 28 días quedaron declarados en main.tex como la convención de los libros de texto, usada como supuesto (decisión del usuario, 16 dic).
- **Cuidado de método 2:** "hay gente bien fértil" apunta a la variación entre individuos. En el modelo todos tienen la misma lactancia y el mismo ciclo, así que esa variación no está representada. Quedó declarado en main.tex (16 dic).
- **Nota:** en la cita el apellido aparece como "Hernánez" y el medio como "Whatsaapc". En la referencia se escribió "Hernández" y "WhatsApp". El usuario confirmó "Hernández" el 16 dic.

## Nuevo alcance y enfoque de la tesis (17 dic 2026)

Texto del autor, textual:

> "Con lo anterior, cambiamos el alcance y enfoque de la tesis. Ahora comprende el diseño "evolutivo" de una sociedad artificial basada en la teoría de necesidades de Maslow, usando modelado basado en agentes; la calibración aproximada de ese modelo con datos obtenidos de la literatura y su comparación con un dos modelos adicionales: el monoaclado también con motor de probabilidades de reproducción y muerte  y el sin_motor cuya dinámica poblacional resulta puramente de la relación entre satisfacción de necesidades y consumo de recursos."

- **Dónde va:** Introducción (objetivo y alcance), Resumen y el cierre del Capítulo 4.
- **Por qué encaja:** el "diseño evolutivo" lo documenta el árbol de diseño (anexo de diseños probados y descartados). La "calibración aproximada" es honesta, porque se ajustan pocos parámetros a pocas cifras de la literatura.
- **Cuidado de método:** la sin_motor no es "puramente" necesidades contra recursos. También la mueven reglas fijas, como la dote, la gestación, la lactancia y la edad fértil. Conviene decir "sin sorteo de probabilidades".
- **Nota:** el texto dice "un dos modelos" y "monoaclado". Al pasarlo a la tesis se escribe "dos modelos" y "monoanclado".
