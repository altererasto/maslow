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
