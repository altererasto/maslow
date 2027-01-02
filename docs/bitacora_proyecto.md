# Bitácora y pendientes del proyecto Maslow

Un solo archivo con tres partes: los pendientes (lista viva, arriba), la bitácora por día y las fuentes con que se reconstruyó.

Copias editables: el Claude Docs "Proyecto Maslow" (https://claude.ai/artifact/VcKiJcetX3BBGjdWWDoeGT), con una sola pestaña (este archivo, con mis textos, los factores del OFAT y la lista de variantes por día), y el Claude Sheets "Pizarra de pilotos Maslow" (https://claude.ai/artifact/G4a6AyLiMkmZcHjhek3axf). Antes de trabajar, los cambios hechos ahí se pasan a estos archivos.

# LÍNEAS BASE VIGENTES

Última actualización: 31 dic 2026. Se confirmó el desgaste dividido con la edad promedio. El 30 dic entraron todos los cambios probados, se apagó el premio a quien regala y se confirmaron las reglas del 26 dic. Definición completa en `programas/utilidades_ofat/lineas_base.json`.

- **159, sin motor de muerte:** nadie muere por sorteo, solo por falta de Energía. La reproducción no tiene sorteo.
- **166, monoanclada:** una sola constante k = 8.551 para morir y para reproducirse, que da 1 % de muerte al año en el punto neutro. Lleva protección del umbral propio y cuidado de los padres.
- **170, bianclada:** dos anclas, la de muerte (1 % al año en el punto neutro) y la de reproducción (−6), con pendiente b = 1. Las dos cifras son provisionales: están en recalibración desde el 31 dic, sin relleno de no renovables. También lleva protección del umbral propio y cuidado de los padres.

**Lo que comparten las tres:**

- **Precio de la Seguridad:** cada parche no renovable tiene su era local. Extraer 1 unidad de Seguridad cuesta e^era unidades de Energía (1, 2.7, 7.4, 20, 55). La cantidad de Seguridad en los parches es la original (×1, `RecursosNoRenovables` = 1,000).
- **Tecnología:** T es la era local más uno. Cada unidad de recurso renovable da T unidades de Energía (1, 2, 3, 4). Usarla cuesta, en cada extracción de Energía, (T − 1) × el consumo diario de Energía de la persona, y se paga con unidades de Seguridad.
- **Meta de Energía extendida:** la persona sale a comprar Seguridad cuando puede pagar 1 unidad de Seguridad en el parche que eligió, más la caminata y el metabolismo del camino. Si no cubrió su necesidad, antes de volver a salir junta la Energía para toda la Seguridad que le falta y para su parto.
- **Tolerancia:** desde los 12 años, busca cada satisfactor hasta su umbral y lo vuelve a buscar al bajar de 85 % (Energía), 70 % (Seguridad), 50 % (Social) o 40 % (Estima) de ese umbral. Los menores de 12 años lo buscan en cuanto baja de su umbral.
- **Movimiento:** la velocidad baja con la edad desde los 45 años. Quien tiene destino no da pasos al azar. El mundo es plano.
- **Mercado de Seguridad:** abre con cada cambio de era global y cierra cuando se vacía la lista de parches pendientes (regla «hasta la era global»). La venta solo ocurre con el mercado abierto y cada persona decide con información local. La donación de padres a hijos menores va aparte. Quien vende sin Seguridad la transmuta de la Energía que cobra: primero se crea la Seguridad de quien compra y la mitad de la Energía que queda se transmuta, al mismo costo, en Seguridad para quien vende; no es regalo y no sube su umbral. Confirmado en el JSON: las líneas base sí rellenan los parches agotados. La calibración y la ronda 58 van sin relleno, y ahí el mercado abre una sola vez, cuando se agotan todos los parches, y no cierra.
- **Reproducción:** gestación de 268 días, dote de los cuatro satisfactores que se entrega en el parto (desde el 26 dic, con topes de 10, 8, 6 y 4 unidades), concepción con más de 0 unidades sobre el umbral en los cuatro, ciclo menstrual, ahorro para el parto desde los 12 años, 694 días sin poder concebir después del parto y costo real del parto. El ahorro del parto no está protegido: se puede gastar en Seguridad. La dote y la meta de ahorro cuentan solo a los hijos vivos menores de 12 años. Lo que la lactancia sube el umbral del hijo se detiene en el umbral de su progenitor.
- **Vínculos:** amistad de un solo lado y sin cupo, memoria sin muertos y sin olvido, exigencia en la cascada de menores. Con KillSwitch encendido, solo los progenitores dan lo que está debajo de su umbral, en Energía y en Seguridad.
- **Crecimiento:** los umbrales crecen con el PIB por persona, y el metabolismo cambia cuando el PIB mueve el umbral de Energía, con piso de 0.18 unidades de Energía al día en un adulto. El umbral de una necesidad no se mueve mientras la persona busca necesidades superiores. Los regalos suben los umbrales y no el metabolismo.
- **Herencia:** al morir, la Energía y la Seguridad se reparten en partes iguales entre los hijos vivos. Sin hijos vivos, vuelven a los parches. En las corridas sin relleno, extraer esa Seguridad ya no permite subir a tecnología 2.
- **Dotación inicial:** desde el 26 dic, 25 unidades de Energía, 20 de Seguridad, 15 de Social y 10 de Estima para cada fundador de 12 años o más, y esos son sus umbrales iniciales. Los menores de 12 reciben la parte proporcional a su edad. Quien nace recibe solo la dote, y ese es su primer umbral.
- **Umbral de los menores fundadores (desde el 26 dic):** empieza en 25, 20, 15 y 10 unidades × edad / 12 y suma cada día el umbral de su progenitor / (12 × 365), hasta los 12 años.
- **Lactancia:** dura 694 días y se reparte solo entre los hijos en ese periodo. Desde el 26 dic la reciben también los fundadores con menos de 694 días de edad.
- **Comparación con los demás en las fórmulas de muerte y reproducción:** contra el promedio de las edades vecinas, con los fundadores como parte de la referencia. En la 166 y la 170 cada término se acota entre −1 y 1.
- **Intercambios (desde el 28 dic):** a lo más 5 unidades de Energía y 4 de Seguridad por regalo entre adultos, y 3 de Social y 2 de Estima por encuentro. Social y Estima se crean, no se traspasan. Cambian las dos personas, cada una con un solo signo. La dote de Social y Estima también se crea. El premio de Estima por cruzar un umbral pesa 1 en Energía, 2 en Seguridad, 3 en Social y 4 en Estima. Lo que pide un menor de 12 años no da Social ni Estima a quien se lo da. Desde el 29 dic, si se lo da uno de sus padres, el hijo gana o pierde 3 de Social y 2 de Estima × edad/12 × la menor entre 1 y lo recibido / 5 de Energía o / 4 de Seguridad. El parto da Estima solo al progenitor y no da Social.
- **Desde el 30 dic, en las tres:** 4 unidades de Estima por parto × número de hijo, un encuentro por pareja al extraer del mismo parche, factor de vínculo de 0 a 1 en los cuatro satisfactores (los 5, 4, 3 y 2 son máximos), hacinamiento que cuenta a la pareja y a los padres de un adulto, gasta también Energía y frena el paso a 1/n, hijos fuera del factor familia en las fórmulas, y desgaste acumulado con valor inicial según la edad, acotado con la edad promedio. El premio a quien regala está descartado y queda apagado.

# PENDIENTES

**Por decidir yo**

- **Segunda etapa de la recalibración de la bianclada:** pendiente 0.5 con constante −9.86, 32 corridas de 30 años, o elegir por menor distancia (pendiente 0.5 con constante −7). La primera etapa terminó el 1 de enero de 2027.
- **Valores de k de la monoanclada:** Claude propone los valores y el número de corridas al terminar la calibración.
- **Respaldo de resultados e imágenes:** GitHub tiene el código y los documentos, pero no los resultados de las simulaciones ni las imágenes. Necesitan otro respaldo.

**Simulador y corridas, en este orden**

1. Segunda etapa de la recalibración, si la apruebo.
2. Monoanclada con varios valores de k, su probabilidad de morir en el punto neutro.
3. OFAT nuevo: 26 configuraciones, tres ramas, 32 semillas y 30 años (2,496 corridas, unos 30 días de máquina, estimado). Con él reviso las muertes de menores de 12 años.
4. Corridas de 60 años y el caso curioso de los no renovables ×1,540, con las líneas base vigentes.
5. Para después: mi idea de que el aislamiento desgaste más entre la multitud.

**Tesis**

- Capítulo 5, resumen, conclusiones y limitaciones: describen el lote de 2,087 corridas, anterior a las reglas actuales. Se rehacen con el OFAT nuevo.
- Con los lotes finales, reportar tres situaciones vistas en la ronda 56: si con más no renovables el mercado de Seguridad dura más sin equilibrarse y bajan las muertes, si los renovables fijan el tamaño de la población y si la rama sin motor de muerte con la mitad de ambos recursos sigue siendo la más cercana a las referencias.
- Copiar de cada PDF la frase exacta que respalda los valores que queden en el OFAT.
- Árbol del diseño completo desde NetLogo, en un anexo. Hoy solo está la versión simplificada.
- Contrastar otra vez código y tesis cuando se cierren las líneas base. Las reglas del 26 dic ya están en la tesis. Si alguna se apaga, hay que corregirla ahí.

**Fuentes por leer antes de citar**

- Haberl y colegas (2011), Hotelling (1931) y Herfindahl (1967), sobre energía por persona y precio de los recursos no renovables. El archivo de Gaffney (1967) que subí no trae el capítulo de Herfindahl.
- Bohannon y Andrews (2011): solo se leyó una tabla que los cita.
- Stiglitz (1974) y el texto completo de Grassini, Eskridge y Cassman (2013), sobre si la tecnología puede ganarle a la escasez y sobre el crecimiento en línea recta de las cosechas.

**Al final**

- Diagrama de flujo o pseudocódigo, con el código definitivo.
- Optimización general del simulador, el Analytics y la tesis, cuando yo dé la señal.

Última actualización: 31 dic 2026. El detalle de algunos puntos está en ANEXOS, al final. Salieron de esta lista por estar resueltos: ronda 47, sociedad de referencia, contador de tecnología no pagada, destino que se puede pagar, información local y revisión línea por línea del código.

_____________________________________________________________________________

# ENTRADAS

## Dic 2026: motores de probabilidad, calibración y tres modelos

### 1 ene 2027: termina la primera etapa de la recalibración de la bianclada

**Resultado.** Terminaron 184 corridas de 30 años: las 96 previstas y 88 que el programa agregó con constantes de reproducción −9, −10 y −11. Son 23 combinaciones de 8 semillas. Ninguna población se extinguió.

- **Medido:** solo una combinación cumple el criterio que fijé antes de correr, pendiente 0.5 con constante −10. La población crece 0.89 % al año, contado desde el día 365, y termina con 127 personas en promedio. Contado desde el día 1, el crecimiento es de 0.80 % al año.
- **Problema de método que señaló Claude:** esa combinación cumple el crecimiento, pero se aleja de las referencias en otras medidas. Tiene 0.79 hijos por persona (referencia 2.85), 90 % llega a los 15 años (referencia 57.5 %) y el primer hijo llega a los 35.2 años (referencia 19.7). La edad promedio final es de 50 años. Crece porque casi nadie muere joven.
- **La menor distancia a las referencias** es la de pendiente 0.5 con constante −7: 0.54, contra 0.96 de los valores vigentes (pendiente 1, constante −6) y 0.88 de la que cumple. Tiene 3.37 hijos por persona, 67 % llega a los 15 años y el primer hijo llega a los 24.4 años. Con constantes −6 y −8 la distancia es casi igual (0.56 y 0.59).
- **Por qué no cumple:** con pendiente 0.5 y constante −7 la población pasa de 98 a 188 personas entre los años 1 y 15, y baja a 175 en el año 30. Alcanza un máximo local.
- **Por decidir yo:** la segunda etapa que propone el programa (pendiente 0.5 con constante −9.86, 32 corridas) o elegir por menor distancia. Lo segundo cambia el criterio después de ver los resultados, y la tesis tendría que decirlo.

---

### 31 dic 2026: desgaste con la edad promedio y recalibración de la bianclada en curso

**Resultado parcial de la recalibración de la bianclada (170), 18:42.** Iban 76 de 96 corridas, con 6 o 7 semillas de 8 por combinación.

- **Medido:** ninguna de las 12 combinaciones está en la meta de 0.8 a 1.2 % de crecimiento al año. Todas crecen de más, de 1.6 a 2.2 % al año en promedio de 30 años. La más cercana es pendiente 0.5 con constante −8. Ninguna población se extinguió. Las poblaciones finales promedio van de 161 a 195 personas.
- **Problema de método que señaló Claude:** en casi todas las combinaciones la población sube a entre 170 y 200 personas en los primeros 10 a 15 años y después casi no crece. Un promedio de 1 % en 30 años no probaría un crecimiento sostenido de 1 % al año.
- **Decidí seguir con el plan:** la calibración continúa como estaba fijada. Donde no se alcance la meta, el programa agrega las constantes −9, −10 y −11, hasta 96 corridas más. La segunda etapa sigue esperando mi aprobación.
- **Tesis:** ya tiene el resultado de la prueba del desgaste, en la sección «Desgaste acumulado».

**Documentos al día (mañana).** Pregunté si la Pizarra de pilotos y esta bitácora estaban actualizadas. No lo estaban del todo.

- **Pizarra de pilotos:** se actualizan las seis pestañas. Entran la prueba del factor de vínculo, la del desgaste y los pilotos 274 a 291 (rondas 47 y 48). Los pilotos 211, 224 a 234 y 244 a 273 se borraron en limpiezas anteriores, y de 235 a 243 no hay corridas con resultados.
- **Esta bitácora:** el 31 de diciembre tiene su propia entrada, se agregaron las líneas entre entradas que faltaban y se pusieron al día las líneas base y los pendientes.
- **Decidí llamar «reglas» a lo que decía «opciones».** Una regla dice cómo se comporta la persona o el entorno, y se enciende o se apaga. Los valores que se ajustan, como k, la constante de reproducción y la pendiente, van en un grupo aparte como parámetros. Los registros también van aparte.

**Tercer paso, en curso: recalibrar la bianclada (170), sin relleno de no renovables.** Uso el método que ya estaba fijado:

- **Qué se ajusta:** la pendiente b (0.5, 1, 1.5 y 2), que dice cuánto cambian las probabilidades de morir y de reproducirse con la situación de la persona, y la constante de reproducción (−8, −7 y −6). La vigente es b = 1 con constante −6.
- **Primera etapa:** 12 combinaciones por 8 semillas, 96 corridas de 30 años.
- **Criterio, fijado antes de correr:** crecimiento promedio de 0.8 a 1.2 % al año, población final mayor que 100 personas y ninguna semilla extinta. Entre las que cumplen gana la de menor distancia.
- **Cambio respecto a la calibración del 24 de diciembre:** salen las constantes −5 y −4. En la ronda 57 (primera etapa de esa calibración) el crecimiento ya no subía por encima de −6. Si con alguna pendiente ningún valor da 1 %, el programa agrega constantes de una en una.
- **Segunda etapa:** hasta 4 combinaciones con 32 semillas, 128 corridas. Espera mi aprobación con la tabla de la primera.

**Decisión (31 dic): el desgaste se queda dividido con la edad promedio en las tres líneas base** (159 sin motor de muerte, 166 monoanclada y 170 bianclada). Ya era el valor vigente.

**Resultado de la prueba del desgaste (31 dic, 00:02).** Terminaron las 12 corridas nuevas, sin extinciones. Las medianas de Social y Estima son de todas las edades, de los años 5 a 10.

| Medida | Referencia | 170 bianclada, edad promedio | 170 bianclada, persona más vieja | 166 monoanclada, edad promedio | 166 monoanclada, persona más vieja | 159 sin motor de muerte, edad promedio | 159 sin motor de muerte, persona más vieja |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mediana de Social (unidades) | sin referencia | 1.1 | 0.8 | 2.0 | 1.9 | 0.1 | 0.1 |
| Mediana de Estima (unidades) | sin referencia | 2.1 | 1.3 | 3.9 | 4.2 | 0.7 | 0.7 |
| Distancia (menor = mejor) | 0 | **1.62** | 1.63 | **1.64** | 1.66 | 1.63 | 1.63 |
| Distancia de calibración (7 cifras) | 0 | 1.30 | 1.30 | **1.32** | 1.33 | 1.29 | 1.29 |
| Puntaje Siler (menor = mejor) | 0 | 1.451 | **1.417** | 2.140 | **2.024** | 1.801 | 1.801 |
| Supervivencia a 15 años | 0.575 | **0.584** | 0.667 | **0.679** | 0.689 | 0.908 | 0.908 |
| Crecimiento de la población (% al año) | 1 | 8.77 | **8.75** | **8.26** | 8.71 | 8.49 | 8.49 |
| Fecundidad (hijos por persona) | 2.85 | 10.82 | **10.64** | **8.77** | 9.25 | 8.50 | 8.50 |
| Muerte antes del año (nacidos) | 0.2335 | 0.037 | **0.041** | **0.043** | 0.042 | 0.053 | 0.053 |
| Intervalo entre nacimientos tras hijo vivo (meses) | 82.6 | **41.4** | 41.3 | 40.6 | **42.7** | 48.3 | 48.3 |
| Edad media al primer hijo (años) | 19.7 | **29.1** | 29.2 | 30.3 | **29.8** | 29.0 | 29.0 |
| Edad media al último hijo (años) | 39.0 | **53.6** | 53.8 | **53.5** | 53.8 | 53.7 | 53.7 |
| Vara | sin referencia | promedio | promedio | promedio | promedio | no usa | no usa |
| Forma | sin referencia | acotada | acotada | acotada | acotada | no usa | no usa |
| Población final (inicio 100) | sin referencia | 200 | 200 | 192 | 200 | 227 | 227 |
| Semillas extintas | 0 | 0 de 4 | 0 de 4 | 0 de 4 | 0 de 4 | 0 de 4 | 0 de 4 |

Es un empate. La distancia cambia 0.01 en la bianclada y 0.02 en la monoanclada, menos que la diferencia entre semillas de una misma opción. Al comparar corridas con la misma semilla, la persona más vieja tiene menor distancia en 4 de 4 en la bianclada y en 1 de 4 en la monoanclada. En la rama sin motor de muerte el resultado es el mismo, porque el desgaste no interviene en quién muere ni en quién se reproduce.

Diez años son pocos para una cuenta que se acumula, así que el empate no prueba que las dos opciones den lo mismo a 30 años. Recomendación recibida: conservar la edad promedio, porque tiene la misma forma acotada que los demás factores y no depende de la edad de una sola persona. Falta mi decisión.

---

### 30 dic 2026 (última entrada): plan de trabajo y prueba del factor de vínculo

#### Plan, en este orden

1. **Factor de vínculo:** prueba de 10 años de 0 a 2 contra de 0 a 1, en las tres ramas. Con el resultado decido cuál queda en las líneas base.
2. **Desgaste:** acotado con la edad promedio de los vivos contra acotado con la edad de la persona más vieja, en las tres ramas. Con el resultado decido cuál queda.
3. **Corridas:** recalibrar la bianclada sin relleno, correr la monoanclada con varios valores de k (su probabilidad de morir en el punto neutro), correr el OFAT nuevo (2,496 corridas, unos 30 días de máquina, estimado) y revisar con él las muertes de menores, y al final las corridas de 60 años y el caso de los no renovables ×1,540.
4. **Tesis:** rehacer el Capítulo 5, el resumen, las conclusiones y las limitaciones con el OFAT nuevo, contrastar otra vez código y tesis, copiar las frases exactas de cada PDF, leer las fuentes que faltan y hacer el árbol completo desde NetLogo. Al final, el diagrama de flujo y, con mi señal, la optimización general.

#### Prueba 1, en curso: factor de vínculo

24 corridas: 3 ramas × 2 valores × 4 semillas, de 10 años y sin relleno de no renovables. Todo lo demás es igual a las líneas base.

| Opción | Fórmula | Qué son 5, 4, 3 y 2 unidades de Energía, Seguridad, Social y Estima | Interruptor |
| --- | --- | --- | --- |
| De 0 a 1 (vigente) | ½ + v / (2 × v máximo) | El máximo de un intercambio | `FACTOR_VINCULO_MAXIMO` = 1 |
| De 0 a 2 | 1 + v / v máximo | Lo que se intercambia con alguien sin historia. El máximo es el doble | `FACTOR_VINCULO_MAXIMO` = 2 |

v es el valor neto de Social y Estima recibido de esa persona, y v máximo es el mayor que se ha recibido de alguien.

**Resultado de la prueba del factor de vínculo (30 dic, 22:42).** Terminaron las 24 corridas: 3 ramas, 2 opciones y 4 semillas, de 10 años y sin relleno de no renovables. Las medianas de Social y Estima son de todas las edades, de los años 5 a 10.

| Medida | Referencia | 170 bianclada, 0 a 1 | 170 bianclada, 0 a 2 | 166 monoanclada, 0 a 1 | 166 monoanclada, 0 a 2 | 159 sin motor de muerte, 0 a 1 | 159 sin motor de muerte, 0 a 2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mediana de Social (unidades) | sin referencia | 1.1 | 3.4 | 2.0 | 5.4 | 0.1 | 1.6 |
| Mediana de Estima (unidades) | sin referencia | 2.1 | 2.6 | 3.9 | 4.2 | 0.7 | 1.3 |
| Distancia (menor = mejor) | 0 | **1.62** | 1.80 | **1.64** | 1.81 | **1.63** | 1.82 |
| Distancia de calibración (7 cifras) | 0 | **1.30** | 1.42 | **1.32** | 1.44 | **1.29** | 1.43 |
| Puntaje Siler (menor = mejor) | 0 | **1.451** | 2.238 | **2.140** | 2.399 | **1.801** | 2.652 |
| Supervivencia a 15 años | 0.575 | **0.584** | 0.764 | **0.679** | 0.808 | **0.908** | 0.965 |
| Crecimiento de la población (% al año) | 1 | **8.77** | 9.26 | **8.26** | 9.39 | 8.49 | **8.20** |
| Fecundidad (hijos por persona) | 2.85 | 10.82 | **9.80** | **8.77** | 9.40 | 8.50 | **7.98** |
| Muerte antes del año (nacidos) | 0.2335 | **0.037** | 0.005 | **0.043** | 0.012 | **0.053** | 0.010 |
| Intervalo entre nacimientos tras hijo vivo (meses) | 82.6 | **41.4** | 40.7 | 40.6 | 40.6 | **48.3** | 46.6 |
| Edad media al primer hijo (años) | 19.7 | 29.1 | **28.9** | 30.3 | **29.7** | 29.0 | 29.0 |
| Edad media al último hijo (años) | 39.0 | **53.6** | 53.7 | **53.5** | 53.7 | 53.7 | **53.5** |
| Vara | sin referencia | promedio | promedio | promedio | promedio | no usa | no usa |
| Forma | sin referencia | acotada | acotada | acotada | acotada | no usa | no usa |
| Población final (inicio 100) | sin referencia | 200 | 218 | 192 | 214 | 227 | 231 |
| Semillas extintas | 0 | 0 de 4 | 0 de 4 | 0 de 4 | 0 de 4 | 0 de 4 | 0 de 4 |

Con el factor de 0 a 1 la distancia es menor en las tres ramas y en las 12 parejas de corridas con la misma semilla. En las personas de 18 años o más, la mediana de Social pasa de 35 a 270 unidades en la bianclada, de 91 a 398 en la monoanclada y de 2.5 a 95 en la rama sin motor de muerte al cambiar de 0 a 1 a 0 a 2.

La prueba compara las dos opciones entre sí. No valida ninguna rama, porque el crecimiento sigue entre 8 y 9 % al año y falta recalibrar. En 10 años, la fecundidad, la supervivencia a 15 años y la edad al último hijo se estiman con pocos datos. Recomendación recibida: conservar de 0 a 1. Falta mi decisión.

**Decisión: el factor de vínculo se queda de 0 a 1 en las tres líneas base** (159 sin motor de muerte, 166 monoanclada y 170 bianclada). Quedó escrito en el archivo de líneas base como `FACTOR_VINCULO_MAXIMO` = 1.

**Segundo paso, en curso: cómo dividir el desgaste acumulado.** Comparo dos opciones, con d como los años de desgaste acumulado de un satisfactor (negativo si es reserva):

- **Edad promedio (vigente):** d / (edad promedio de los vivos + |d|). Cada año adicional de desgaste pesa menos que el anterior.
- **Persona más vieja:** d / edad de la persona más vieja viva. Cada año de desgaste pesa igual.

La prueba es de 10 años, sin relleno de no renovables, con las tres ramas y 4 semillas. Solo corro las 12 corridas de la persona más vieja. Las 12 de la edad promedio son las del factor de vínculo de 0 a 1 que ya terminaron, porque tienen el mismo código y la misma configuración.

---

### 30 dic 2026 (cierre del día): premio apagado, horizonte de 30 años e hijos separados

#### Decisiones

- **Premio a quien regala: apagado** en las tres líneas base (sin motor de muerte, monoanclada y bianclada). Queda solo el factor de vínculo de 0 a 1. Sustituye lo que decidí antes el mismo día, que era conservarlo.
- **Horizonte de la calibración: 30 años.** La calibración vale solo para ese periodo.
- **Hijos, familia y amigos en las fórmulas de muerte y reproducción: cerrado.** Quedan tres factores separados en las líneas base y en la prueba en curso.
- **Solo corren las pruebas que yo pido.** Detuve la prueba conjunta de 15 años con el premio encendido. Terminaron 7 de sus 16 corridas y se conservan.

| Factor | Quiénes cuentan | Qué hace con el riesgo de morir |
| --- | --- | --- |
| Hijos | Solo los hijos vivos | Tener más que la referencia lo sube |
| Familia | Padres, hermanos, abuelos, tíos, primos, sobrinos y nietos vivos, sin los hijos ni la pareja | Tener más que la referencia lo baja |
| Amigos | Los amigos | Tener más que la referencia lo baja |

#### Prueba sin premio, rama bianclada

15 años, sin relleno de no renovables, todas las edades juntas. Las medianas son de los años 10 a 15 y las muertes son de los 15 años completos. Ninguna corrida se extinguió.

| Medida | Con premio (semillas 1 y 2) | Sin premio (semillas 1 y 2) | Sin premio (semillas 1 a 4) |
| --- | --- | --- | --- |
| Población al año 15, promedio de las semillas | 178 personas | 178 personas | 184 personas |
| Mediana de Social | 0.8 unidades | 0.8 unidades | 0.9 unidades |
| Mediana de Estima | 3.4 unidades | 2.5 unidades | 3.5 unidades |
| Muertes por sorteo al año por cada 100 personas | 3.5 | 3.3 | 3.3 |
| Cruces del umbral de Estima que ocurren en bucle | 1.4 % | 1.0 % | 1.1 % |

Con dos semillas por lado no se ve un cambio grande al quitar el premio, pero la comparación no alcanza para afirmar que no influye. Las medianas de Social y Estima son bajas porque más de la mitad de las personas tiene menos de 12 años.

**En curso:** ninguna. Detuve la misma prueba en la monoanclada y en la rama sin motor de muerte, y se conservan las corridas terminadas. Descarto el premio a quien regala en las tres líneas base, porque en la bianclada no mostró un efecto relevante.

---

### 30 dic 2026 (noche): todos los cambios probados pasan a las líneas base

#### Cómo voy a trabajar desde hoy

✍ **Edgar, 30 dic: una prueba por cambio**

*“Estaríamos probando 3 veces el mismo mecanismo. Para mí, con la información que presentas de cada prueba puedo decidir si entra o no a la línea base salvo que los resultados no sean determinantes.”*

*“Además, como no los vas subiendo a las líneas base, se van quedando pendientes y como no se prueban todos juntos no detectamos que problemas emergen hasta que se vuelve a correr la calibración o los lotes.”*

- Cada cambio lleva una sola prueba corta. Con ella decido, y si lo acepto entra de inmediato a las tres líneas base, con interruptor.
- Los cambios se prueban juntos. La corrida larga es la de la calibración.
- Detuve los pilotos 387 (hacinamiento) y 388 (factor de vínculo de 0 a 1). No se relanzan.

#### Lo que entró a las líneas base 159, 166 y 170

| Cambio | Valor | Interruptor |
| --- | --- | --- |
| Estima por parto | 4 unidades × número de hijo, contando vivos y muertos | `ESTIMA_PARTO_UNIDADES` = 4 |
| Encuentro al extraer del mismo parche | uno por pareja y día | `ENCUENTRO_EXTRACCION_TODOS` |
| Factor de vínculo | ½ + v / (2 × v máximo), de 0 a 1, en los cuatro satisfactores | `FACTOR_VINCULO_INTERCAMBIO` |
| Hacinamiento: a quién se cuenta | también la pareja y los padres de un adulto | `HACINAMIENTO_FAMILIA_MENOR` |
| Hacinamiento: Energía | gasta x × el consumo diario de Energía, con x = 1 − 1/n y n = personas en la celda | `HACINAMIENTO_ENERGIA` |
| Hacinamiento: freno del paso | la velocidad baja a 1/n | `DENSITY_SPEED_REDUCTION_MAX` = 0 |
| Hijos en las fórmulas de muerte y reproducción | salen del factor familia y quedan solo en su propio factor | `HIJOS_SEPARADOS_FAMILIA` |
| Desgaste acumulado | acotado con la edad promedio de los vivos | `DESGASTE_ACUMULADO` = edad_promedio |
| Desgaste inicial de los fundadores | según su edad, con la tabla del piloto 386 | `DESGASTE_FUNDADORES` |

**Se quedan como estaban:** el premio a quien regala, las reglas del 26 de diciembre (todas), los tamaños 5, 4, 3 y 2 y la regla del hijo con tope.

#### Tres precisiones

- **Premio a quien regala:** lo conservo porque el Social de los adultos bajó en la última prueba. Antes el programa no dejaba usarlo con el factor de vínculo nuevo. Ahora conviven, y el premio sigue usando su factor de 0.1 a 0.2. Con el factor de 0 a 1, un regalo de 5 unidades daría hasta 5 de Social y 5 de Estima, más que el propio encuentro.
- **Desgaste:** las dos formas de acotarlo son excluyentes, porque son dos fórmulas para la misma cuenta. Quedó encendida la de la edad promedio y la de la edad de la persona más vieja es la variante. La prueba en curso corre las dos.
- **Rama 159 (sin motor de muerte):** no usa las fórmulas de probabilidad. Ahí el desgaste y la separación de los hijos quedan encendidos, pero no cambian quién muere ni quién se reproduce.

#### Cuánto pesan los hijos en la fórmula de muerte

**Leído en el código:** los hijos ya tenían un factor propio (más hijos que los demás de su edad, más riesgo de morir) y además contaban dentro de familia (más familiares, menos riesgo).

**Medido en el piloto 386,** bianclada, 30 años, 4 semillas, promedio de la aportación a D de las personas con hijos vivos:

| Edad | Riesgo que suma el factor hijos | Protección que resta el factor familia | Diferencia |
| --- | --- | --- | --- |
| 12 a 18 años | 0.16 | 0.25 | −0.10 |
| 18 a 30 años | 0.23 | 0.29 | −0.06 |
| 30 a 45 años | 0.34 | 0.36 | −0.02 |
| 45 años o más | 0.33 | 0.40 | −0.07 |

Los dos factores casi se anulaban. Al separarlos, tener más hijos que los demás solo sube el riesgo de morir.

#### Resultados de las pruebas

**Hacinamiento, piloto 387 contra el 386, primeros 26 años, 4 semillas:**

| Medida | 386, sin los cambios | 387, con hacinamiento |
| --- | --- | --- |
| Población al año 26, promedio de las semillas | 203 | 198 |
| Muertes por sorteo al año por cada 100 personas de 5 a 12 años | 3.5 | 4.2 |
| Muertes por sorteo al año por cada 100 personas de 12 a 18 años | 10.5 | 12.5 |
| Mediana de Social de 45 años o más, desde el año 10 | 117 unidades | 78 unidades |
| Mediana de Estima de 45 años o más, desde el año 10 | 37 unidades | 59 unidades |

**Factor de vínculo de 0 a 1:** la prueba de 15 años ya está en la entrada anterior. El piloto 388 llegó al año 8 y apunta a lo mismo: menos Social en los adultos.

**Desgaste:** los pilotos 379 y 380 nunca terminaron, así que todavía no hay resultados de ninguna de las dos formas.

**Prueba conjunta en curso:** las tres ramas con todos los cambios, más la bianclada con la otra forma de acotar el desgaste. 15 años, 4 semillas, sin relleno de no renovables.

#### Horizonte para calibrar

La calibración vale solo para el periodo en que se evalúa. No tiene por qué servir para cualquier duración.

- **Medido en los pilotos 386 y 387, sin relleno:** el mercado de Seguridad abre entre los días 61 y 82, y sin relleno solo abre cuando se agotan todos los parches no renovables. La población no cae después: alcanza un máximo local alrededor de los años 6 a 12 y oscila entre unas 180 y 220 personas hasta el año 30.
- **Propuesta de Claude:** 30 años. Es la duración del OFAT, cabe al menos una generación (el primer hijo llega cerca de los 20 años) e incluye el ascenso y lo que sigue después del máximo local. La corrida de 60 años sirve para declarar hasta dónde vale, no para recalibrar.

#### Vocabulario

En lugar de «la población se llenó» se dice «la población alcanzó un máximo local».

---

### 30 dic 2026: factor de vínculo de 0 a 1 y pilotos 386, 387 y 388 aprobados

#### Lo que decidí

- **Factor de vínculo:** ½ + v / (2 × v máximo), con mínimo 0, en los cuatro satisfactores. Va de 0 a 1. Sustituye al factor de 0 a 2 del 29 de diciembre, que queda descartado.
- **Si Social o Estima se acumulan:** el factor se aplica solo a los regalos de Energía y Seguridad y a la elección de destino.
- **Regla del hijo:** se queda la proporcional con tope. No aplican ni la ganancia fija (piloto 383) ni ninguna ganancia (piloto 385).
- **Pilotos 386, 387 y 388:** aprobados. El 388 corre después de una prueba de 15 años con el factor nuevo, porque la anterior usó el de 0 a 2.

| Con quién | Factor | Energía por regalo | Seguridad por regalo | Social por encuentro | Estima por encuentro con un amigo |
| --- | --- | --- | --- | --- | --- |
| Quien más me ha dado | 1 | hasta 5 unidades | hasta 4 unidades | 3 unidades | 2 unidades |
| Sin historia | 0.5 | hasta 2.5 | hasta 2 | 1.5 | 1 |
| Me ha quitado tanto como v máximo, o más | 0 | nada | nada | nada | nada |

#### Leído en el código

- Los regalos a menores no bajan a la mitad: quien pide Energía o Seguridad antes de los 12 años recibe todo lo que le falta, si al otro le sobra.
- Al comparar destinos para comprar Seguridad, un vendedor sin historia cuenta a la mitad, aunque la cantidad comprada no cambia. Eso puede inclinar la elección hacia los parches cuando hay Seguridad en ellos.

#### Estado

El piloto 386 y la prueba de 15 años están en curso. El 387 entra en cuanto se libere la computadora.

#### Prueba de 15 años del factor de vínculo de 0 a 1

Bianclada, 4 semillas por configuración, ninguna extinta. Las tres llevan la regla del hijo con tope.

| Medida | Sin factor nuevo | Factor de 0 a 1 | Factor de 0 a 2 (descartado) |
| --- | --- | --- | --- |
| Mediana de Social en adultos (18 años o más), año 15 | 90 unidades | 13 unidades | 236 unidades |
| Mediana de Estima en adultos, año 15 | 32 unidades | 69 unidades | 128 unidades |
| Muertes por sorteo al año por cada 100 personas de 5 a 12 años | 2.5 | 4.1 | 1.1 |
| Muertes por sorteo al año por cada 100 personas de 12 a 18 años | 10.6 | 14.4 | 9.6 |

- Social y Estima no se acumulan, así que el piloto 388 corre con los cuatro satisfactores, como decidí. Entra al terminar el 386.
- Aparece el problema contrario: Social baja de 78 unidades en el año 6 a 13 en el año 14 y sigue en 13 en el año 15.
- La mediana de Estima queda arriba de la de Social, al revés de la pirámide.
- La mortalidad de 5 a 18 años sale más alta que sin el factor. Falta ver si se sostiene en 30 años.

#### Recuento desde la última calibración (etapa 1, terminada el 26 dic)

**Por decidir yo**

- Si pasan a las líneas base los cambios que hoy solo están en los pilotos: 4 de Estima por parto, quitar el premio a quien regala, un encuentro por pareja al extraer, hacinamiento con sus tres cambios y factor de vínculo.
- Qué reglas del 26 dic se quedan, y si los hijos siguen en la fórmula de muerte.
- Con qué piloto como base se rehace la tabla del desgaste inicial, para poder correr los pilotos 379 y 380 (las dos formas de acotar el desgaste).

**Sin revisar o sin comprobar**

- La lectura que hizo Claude de la etapa 1 (sin ganadora, constante de reproducción cerca de −7 para crecer 1 % al año). Se hizo con reglas anteriores y con relleno de no renovables, así que solo sirve como punto de partida.
- Por qué muere más de 10 % al año entre los 12 y los 18 años.
- Si concebir con más de 0 unidades sobre el umbral es lo que llena la población en los primeros años (ronda 58).
- Cuánto pesan los hijos en la fórmula de muerte. El registro existe, falta medirlo.
- La elección de 5, 4, 3 y 2 se apoyó en pilotos que tenían la falla del resto de Seguridad en los parches (375 a 377, 381 y 382).
- La regla del hijo con tope entró a las líneas base sin una corrida de 30 años. La prueba es el piloto 386.
- El 383 cambió varias reglas a la vez, así que no se sabe cuánto aporta cada una.

#### Resultado del piloto 386 (regla del hijo con proporción y tope)

Bianclada, 30 años, 4 semillas, ninguna extinta. Lo comparo con el 385 (referencia, sin los cambios de Social y Estima) y con el 383 (los mismos cambios, con ganancia fija para el hijo).

| Medida | 385, referencia | 383, ganancia fija | 386, proporción y tope |
| --- | --- | --- | --- |
| Distancia (menor = mejor) | 1.055 | 0.750 | 1.102 |
| Supervivencia a 15 años (proporción de nacidos) | 0.483 | 0.767 | 0.490 |
| Probabilidad anual de morir, de 12 a 18 años (Siler: 0.013) | 0.135 | 0.021 | 0.099 |
| Mediana de Social de 12 a 18 años, desde el año 10 (unidades) | 32 | 1,985 | 23 |
| Mediana de Estima de 12 a 18 años, desde el año 10 (unidades) | 17 | 1,402 | 18 |
| Cruces de Estima que ocurren en bucle | 0.8 % | sin comparar aquí | 1.2 % |

- **Medido:** con la regla que ya está en las líneas base, Social y Estima no se acumulan en 30 años.
- **Medido:** el buen ajuste del 383 desaparece. La supervivencia a 15 años vuelve al nivel del 385.
- **Medido:** la mortalidad anual baja de 12 a 18 años (0.135 a 0.099), pero sube de 5 a 12 (0.031 a 0.041) y de 18 a 30 (0.040 a 0.063).
- **Deducido:** el ajuste del 383 venía de las reservas infladas de los menores.
- **Límite:** la diferencia de distancia entre 385 y 386 (0.047) no alcanza, con 4 semillas, para decir cuál ajusta mejor.
- **Medido:** la mediana de Seguridad es cero en todas las edades a partir de 1 año. No he comprobado si explica las muertes de 5 a 30 años.

---

### 29 dic 2026 (mediodía): Social y Estima del hijo con tope, y factor de vínculo nuevo

#### Regla del hijo: pasa a las líneas base

Decidí que solo el hijo gana Social y Estima cuando pide Energía o Seguridad a uno de sus padres y la recibe, y que la cantidad lleva tope. Ya está en las líneas base 159 (sin motor de muerte), 166 (monoanclada) y 170 (bianclada).

- **Social por encuentro** = 3 unidades × edad/12 × la menor entre 1 y lo recibido / 5 unidades de Energía (o / 4 de Seguridad)
- **Estima por encuentro** = 2 unidades × edad/12 × esa misma fracción
- El hijo puede ganar o perder esa cantidad. El padre o la madre no gana ni pierde.
- La Energía y la Seguridad que el hijo recibe siguen sin tope.

**Cuándo actúa el tope, medido en el piloto 383 (cambios de Social y Estima), 30 años, 4 semillas, todo lo que los menores de 12 años pidieron y recibieron, de sus padres o de otras personas:**

| Lo que recibe el menor | Entregas | Promedio por entrega | Entregas menores de 1 unidad | Entregas que pasan del tamaño completo |
| --- | --- | --- | --- | --- |
| Energía (tamaño completo: 5 unidades) | 1,530,569 | 0.30 unidades | 96.0 % | 0.09 % |
| Seguridad (tamaño completo: 4 unidades) | 61,450 | 1.32 unidades | 78.5 % | 11.0 % |

El tope casi no actúa en la Energía y sí actúa en una de cada nueve entregas de Seguridad.

#### Factor de vínculo nuevo: programado con interruptor, apagado, fuera de las líneas base

**factor = 1 + v / v máximo**, donde v es el valor neto de Social y Estima que he recibido de esa persona, en unidades de Energía (Social × 0.6 y Estima × 0.4), y v máximo es lo más que he recibido de alguien. Se quitan el 10 y los dos 0.1.

- Vale 2 con quien más me ha dado, 1 con quien no me ha dado nada o si nadie me ha dado nada, y 0 si me ha quitado tanto o más que v máximo.
- Se usa al elegir destino y en el intercambio: hasta 5 unidades de Energía y 4 de Seguridad por regalo, y 3 de Social y 2 de Estima por encuentro, todo × factor. Las pérdidas también se multiplican.
- Energía y Seguridad siguen sujetas a lo que le sobra a quien da, a lo que le falta a quien recibe y a KillSwitch.
- No aplica a la cantidad de Seguridad que se compra, a lo que un menor pide a la cascada ni al Social y la Estima del hijo con sus padres, que ya tienen tope.
- El premio extra de Social y Estima por haber regalado se apaga. Con este factor pagaría 10 veces lo de antes.
- En un encuentro cada persona usa su propio factor hacia la otra, así que las dos pueden mover cantidades distintas.
- Si Social o Estima se acumulan, la alternativa es aplicar el factor solo a Energía y Seguridad.

**Comprobado en el código:** la conversión a unidades de Energía ya está encendida en las tres líneas base. El factor anterior solo cambiaba el resultado en dos lugares: el premio a quien regala y la elección de destino al buscar Seguridad. Al buscar **Energía** no intervenía, aunque la tesis y mis notas decían que sí. Ya lo corregí en la tesis.

#### Pilotos propuestos (bianclada, 30 años, 4 semillas, sin relleno, pendiente 1, constante de reproducción −6)

| Piloto | Qué cambia | Estado |
| --- | --- | --- |
| 386 | El 383 con la regla del hijo en proporción y con tope | por aprobar |
| 387 | El 386 más los tres cambios de hacinamiento del 384 | por aprobar |
| 388 | El 386 más el factor de vínculo nuevo | por decidir: en la prueba de 15 años sube mucho Social y Estima |

#### Prueba de 15 años del factor de vínculo nuevo (29 dic, tarde)

Bianclada, 4 semillas por configuración, ninguna extinta. Las dos configuraciones llevan la regla del hijo con tope. Es una prueba corta, no un piloto.

| Medida | Sin factor nuevo | Con factor nuevo |
| --- | --- | --- |
| Mediana de Social en adultos (18 años o más), año 7 | 143 unidades | 340 unidades |
| Mediana de Social en adultos, año 15 | 90 unidades | 236 unidades |
| Mediana de Estima en adultos, año 15 | 32 unidades | 128 unidades |
| Social ganado por un adulto en cada encuentro con un amigo, promedio | 2.10 unidades | 3.81 unidades |
| Muertes por sorteo al año por cada 100 personas de 5 a 12 años | 2.5 | 1.1 |
| Muertes por sorteo al año por cada 100 personas de 12 a 18 años | 10.6 | 9.6 |

- Social y Estima no crecen sin límite: suben hasta el año 7 y luego bajan. Pero en el año 15 los adultos guardan 2.6 veces más Social y 4 veces más Estima.
- 236 unidades de Social equivalen a unos 6 años del consumo de un adulto (0.108 al día). Con reservas así, Social casi deja de presionar.
- La razón probable es que solo los amigos dan Estima y son también quienes tienen el factor más alto, así que casi todos sus encuentros van cerca del doble.
- La mortalidad de 12 a 18 años casi no cambia, así que el factor no resuelve ese problema.
- **Recomendación por decidir:** aplicar el factor solo a los regalos de Energía y Seguridad y a la elección de destino, y dejar Social en 3 y Estima en 2 por encuentro. Ese sería el piloto 388.

---

### 29 dic 2026: pilotos 382 a 385, reservas infladas de los menores y falla de los parches

#### Lo que decidí antes de correr

- **Estima por parto:** 4 unidades, el tope de Estima de la dote, por el número de hijos vivos y muertos.
- **Premio a quien regala:** se quita con interruptor. El factor de vínculo también se usa al elegir destino para Energía o Seguridad, y ese uso se queda. La tesis declara que sus valores, 0.1 y 0.2, son de diseño.
- **Menores:** los padres crean Social y Estima para el hijo que les pide, según su edad. En las pruebas de 5 años, si también ganaban los padres, los adultos acumulaban Social y Estima. Por eso gana solo el hijo.
- **Extracción:** un encuentro por pareja y por día entre quienes extraen del mismo parche.
- **Hacinamiento:** cuentan la pareja y los padres de un adulto, también gasta Energía y el paso se frena a 1/n. Quiero los dos frenos de velocidad, por edad y por hacinamiento, en las líneas base.

#### Falla corregida: el resto de Seguridad en los parches

La Seguridad de quien muere sin hijos vuelve al parche con decimales, y solo se extraen unidades enteras. Quedaba un resto menor que 1 unidad que nadie podía sacar. En 3 de 16 pruebas de 5 años el parche nunca se agotó, el mercado de Seguridad no abrió y la población casi desapareció (1, 38 y 32 personas). Ya está corregida. Los pilotos 375, 376, 377, 381 y 382 corrieron con la falla, y la elección de los intercambios de 5, 4, 3 y 2 se apoyó en ellos: hay que leerlos con reserva.

#### Resultados (bianclada, 30 años, 4 semillas, ninguna extinta)

| Piloto | Distancia a la referencia demográfica (menor es mejor) | Supervivencia a los 15 años | Probabilidad anual de morir, 12 a 18 años | Fecundidad, hijos por persona | Mediana de Social, 12 a 18 años, desde el año 10 | Mediana de Estima, 12 a 18 años, desde el año 10 |
| --- | --- | --- | --- | --- | --- | --- |
| Referencia | 0 | 0.575 (Gurven y Kaplan 2007) | 0.013 (Siler) | 2.85 (Kaplan et al. 2000) | sin dato | sin dato |
| 382: signo único, dote creada y premio nuevo, con la falla | 1.014 | 0.388 | 0.156 | 6.74 | 65 unidades | 8 unidades |
| 385: el 382 con la falla corregida | 1.055 | **0.483** | 0.135 | 5.84 | **32 unidades** | 17 unidades |
| 383: el 385 más los cambios de Social y Estima | **0.750** | 0.767 | 0.021 | **3.77** | 1,985 unidades | 1,402 unidades |
| 384: el 383 más hacinamiento | 0.773 | 0.748 | **0.013** | 4.21 | 1,612 unidades | 1,171 unidades |
| 386: el 383 con la ganancia del menor en proporción a lo que recibe | propuesto |  |  |  |  |  |
| 387: el 386 más hacinamiento | propuesto |  |  |  |  |  |

**El buen ajuste de los pilotos 383 y 384 es engañoso.** El hijo gana 3 de Social y 2 de Estima, por su edad entre 12, cada vez que uno de sus padres le da algo, sea 0.1 o 5 unidades de Energía. Llega a los 12 años con una reserva enorme que lo protege del sorteo de muerte.

#### Prueba del arreglo (15 años, 4 semillas, en una copia)

El Social y la Estima del hijo son proporcionales a lo que recibe: por 5 unidades de Energía o 4 de Seguridad gana 3 de Social y 2 de Estima, por su edad entre 12. No agrega constantes.

| Primeros 15 años | Piloto 385 | Piloto 383 | Prueba proporcional |
| --- | --- | --- | --- |
| Mediana de Social, 5 a 12 años, años 10 a 15 | 0 unidades | 1,002 unidades | 1.4 unidades |
| Menores de 5 a 12 años con Social en cero, años 10 a 15 | 62 % | 1 % | 21 % |
| Muertes por sorteo al año por cada 100 personas de 12 a 18 años, aproximado | 13.6 | 0.5 | 11.0 |

La acumulación desaparece y casi toda la mejora en la mortalidad también. Queda abierto por qué muere más de 10 % al año entre los 12 y los 18 años. En las tres versiones la mediana de Seguridad a esas edades es cero.

#### Hacinamiento (384 contra 383)

- La pérdida de Seguridad por hacinamiento pasa de 6 % a 10 % del consumo diario de Seguridad.
- La mediana de Social de los mayores de 45 años baja de 65 a 19 unidades.
- La distancia casi no cambia (0.750 y 0.773). Con 4 semillas no distingo esa diferencia. Los tres cambios de hacinamiento van juntos, así que este piloto no los separa.
- **Curiosidad:** la gente comparte celda con alguien fuera de su familia en 31 a 40 % de sus días en los pilotos 385 y 383, y en 42 a 45 % en el 384, que además cuenta a la pareja y a los padres de un adulto. En cerca de la mitad o más de esos días no hay ningún encuentro (48 a 69 %).

#### Bucles de Estima a 30 años

Bucle: la persona vuelve a cruzar su umbral de Estima mientras le queda premio del cruce anterior. Necesitó el premio si sin ese resto no habría cruzado.

| Piloto | Cruces del umbral de Estima | Cruces en bucle | Cruces que necesitaron el premio | Personas con bucle, % de quienes vivieron | Más cruces seguidos | Duración máxima, días |
| --- | --- | --- | --- | --- | --- | --- |
| 382 | 8,680 | 0.8 % | 8 | 3.6 % | 3 | 45 |
| 385 | 6,837 | 0.7 % | 5 | 2.6 % | 3 | 42 |
| 383 | 3,249 | 5.4 % | 50 | 7.8 % | 7 | 48 |
| 384 | 3,265 | 7.0 % | 80 | 9.7 % | 8 | 71 |

Quienes tienen bucle pasan autorrealizadas entre 8 y 16 % de los días dentro del bucle, contra 7 a 8 % de quienes cruzaron sin bucle. Son pocos casos y varían mucho entre semillas: no prueba que el bucle lleve a la autorrealización.

**Falta que decida:** si apruebo los pilotos 386 y 387. Las líneas base no cambiaron.

---

### 28 dic 2026: Social y Estima se crean, premio con la pirámide y líneas base con 5, 4, 3 y 2

#### Noche: decisiones sobre premios, menores y hacinamiento

**Decidí esa noche (la versión final está en la entrada del 29 dic):**

- **Estima por parto:** se modifica. Hoy son 10 unidades por el número de hijo. Claude propone 4 unidades por parto, el tope de Estima de la dote.
- **Premio a quien regala:** se ajusta. Hoy da lo mismo de Social que de Estima. Claude propone 0.6 de lo actual en Social y 0.4 en Estima.
- **Extracción:** se queda en un máximo de 10 unidades por vez, en Energía y en Seguridad.
- **Menores:** sus padres crean Social y Estima para ellos en proporción a su edad.
- **Hacinamiento:** no cuenta la familia inmediata menor de 12 años. Si la persona es menor de 12 años, tampoco cuentan sus padres. Se aplica también a la Energía con factor 1 y se activa el freno de velocidad con velocidad mínima 0, los dos con interruptor. El multiplicador se queda en 1 y se declara en la tesis.

**En discusión:** quien extrae de un parche convive con todas las personas que extrajeron ahí ese día, un encuentro por pareja. En el piloto 381 (intercambios de 5, 4, 3 y 2), el 93 % de las extracciones conjuntas de renovables fue de dos personas. Con esa regla los encuentros por extraer juntos bajarían cerca de 44 % (calculado, no simulado), porque hoy dos personas solas en un parche tienen dos encuentros el mismo día.

#### Fórmula del hacinamiento (vigente)

x = 1 − 1/n, donde n es el número de personas en la celda, contándose a sí misma y sin su familia inmediata. Cada día la persona pierde, además de su consumo, x × su consumo diario de Seguridad y x × su consumo diario de Social. También resta esa pérdida al elegir destino.

| Personas en la celda | x | Seguridad extra perdida al día, un adulto | Social extra perdido al día, un adulto |
| --- | --- | --- | --- |
| 2 | 0.50 | 0.072 unidades | 0.054 unidades |
| 3 | 0.67 | 0.096 unidades | 0.072 unidades |
| 5 | 0.80 | 0.115 unidades | 0.086 unidades |

#### Las dos ecuaciones de velocidad

- **Por edad, activa:** la velocidad es 1 hasta los 45 años y baja en línea recta entre estos puntos: 0.97 a los 54.5 años, 0.91 a los 64.5, 0.85 a los 74.5 y 0.68 a los 89.5. Sale de Bohannon y Andrews (2011).
- **Por hacinamiento, apagada:** factor = máximo entre v y 1 − x × (1 − v). La apagué el 17 dic con v = 1, porque el 0.4 anterior no tenía fuente y el dato de Weidmann (1993) está en personas por metro cuadrado, que el modelo no tiene. Con v = 0 el factor es 1/n y no hace falta esa constante.

#### Bucles de Estima por el premio de Estima

Posible bucle: una persona vuelve a cruzar su umbral de Estima mientras todavía le dura el premio del cruce anterior. Prueba de 5 años con las reglas nuevas.

| Medida | Semilla 1 | Semilla 2 |
| --- | --- | --- |
| Cruces del umbral de Estima | 365 | 360 |
| Cruces dentro de un posible bucle | 5 | 6 |
| Personas que cruzaron al menos una vez | 151 | 161 |
| Personas con algún posible bucle | 5 | 4 |
| Cruces seguidos por episodio | 2 | 2, y uno de 3 |
| Duración del episodio, días del primer al último cruce | 2 a 13 | 5 a 45 |
| Autorrealización de quienes tuvieron bucle, % de las observaciones desde los 12 años | 33 % (7 de 21) | 25 % (5 de 20) |
| Autorrealización de los demás, % de las observaciones desde los 12 años | 30 % | 33 % |

El modelo considera autorrealizada a la persona que está encima de sus cuatro umbrales. Esta medida solo muestra coincidencia en el tiempo. Para probar la causa hay que anotar en cada cruce la Estima y el umbral, y revisar si habría cruzado sin lo que queda del premio anterior.

**Decidí:** los intercambios de 5 unidades de Energía, 4 de Seguridad, 3 de Social y 2 de Estima son la base de los próximos pilotos. Ya están en las tres ramas.

✍ **Edgar, 28 dic: Social y Estima son intangibles**

*“Debieramos poder crear social y estima, además de intercambiarlos, por ser satisfactores (bienes) intangibles”.*

✍ **Edgar, 28 dic: la humillación existe**

*“Me parece que aumentar la propia estima a costa de disminiuir la estima de alguien más es una humillación, y existe en ‘la realidad’”.*

#### Premisas de Social y Estima

1. Son satisfactores intangibles. Se crean en los encuentros, no se traspasan de una persona a otra y no hay conservación de sus cantidades.
2. En cada encuentro cambian las dos personas, cada una con su propio signo y la misma cantidad (3 unidades de Social y 2 de Estima). Pueden ganar las dos, perder las dos, o ganar una y perder la otra.
3. Para una misma persona, Social y Estima llevan el mismo signo, y manda el de la Estima. Si no hay Estima en juego, porque no son amigos, el Social tiene su propio signo.
4. El Social y la Estima de la dote se crean. No se le descuentan al progenitor.
5. El premio de Estima por cruzar un umbral sigue la pirámide al revés: 1 Energía, 2 Seguridad, 3 Social, 4 Estima, y 5 queda para la autorrealización. Solo cuentan los días encima del umbral vigente.

#### Qué hacía el código y qué se corrigió

| Premisa | Antes (leído en el código) | Ahora |
| --- | --- | --- |
| Cambian las dos personas | ya era así | igual |
| Un solo signo por persona | dos sorteos separados | un sorteo, el de la Estima |
| La dote se crea | el progenitor perdía el Social y la Estima que entregaba | no los pierde |
| Premio según la pirámide | el mismo premio por Energía, Seguridad y Social, y nada por Estima | pesos 1/4, 2/4, 3/4 y 4/4 |
| Días encima del umbral | contaban todos los días | cada día cuenta la fracción de los cuatro umbrales que la persona tiene cubiertos |

**De dónde sale el signo de un encuentro:** es un sorteo cargado por la memoria. La probabilidad de recibir algo bueno de una persona es (recuerdos buenos + 1) / (recuerdos totales + 2). Con un desconocido es 1/2. Quien recibe un regalo, y las dos personas de una compraventa, guardan un recuerdo bueno seguro antes del sorteo, así que después de la primera compraventa sube a 2/3. La memoria no se olvida.

**Hacinamiento:** ya gasta Social y Seguridad cuando la persona comparte celda con quien no es su familia inmediata, hasta el doble del consumo diario. En las pruebas suma cerca de 5 % al consumo (medido en Seguridad, con la misma fórmula para Social). Mi idea de que el aislamiento desgaste más entre la multitud es distinta y queda para después.

#### Prueba de 5 años con las reglas nuevas (2 semillas)

| Medida en el año 5 | Piloto 381 (intercambios de 5, 4, 3 y 2) | Con las reglas nuevas |
| --- | --- | --- |
| Mediana de Social, 12 años o más | 175 y 196 | 229 y 198 |
| Mediana de Estima, 12 años o más | 178 y 200 | 95 y 102 |
| Menores de 1 a 11 años con Estima en cero | 0 % y 0 % | 61 % y 56 % |
| Premio por cruzar el umbral de Energía, unidades de Estima, 12 años o más, promedio de los 5 años | 1.82 y 1.89 | 0.31 y 0.34 |
| Premio por cruzar el umbral de Estima, unidades de Estima, 12 años o más, promedio de los 5 años | no había | 0.94 y 1.06 |

- La Estima de los adultos no se agota y sube más despacio.
- El premio de Estima quedó cerca de 1 unidad, no de 2.3, porque ya no cuentan los días debajo del umbral.
- Bucles: 5 de 365 y 6 de 360 cruces de Estima ocurrieron mientras duraba el premio de otro cruce de Estima.
- Son 5 años y dos semillas. No muestran qué pasa a 30 años.

#### Dónde más no se sigue la proporción de la pirámide

- **Estima por parto:** el progenitor gana 10 unidades por el número de hijo. En el piloto 381 fueron 19 por parto en promedio.
- **Premio a quien regala:** gana lo mismo de Social que de Estima.
- **Extracción:** el máximo es de 10 unidades por vez, igual en Energía y en Seguridad.
- Ya la siguen el consumo, los umbrales iniciales, la dote, los intercambios, el hacinamiento y el valor en unidades de Energía. Nada de esta lista se ha cambiado.

#### Por qué los menores están en cero de Social

Lo que un menor de 12 años pide a su familia no da Social ni Estima a nadie. Es mi regla del 23 dic. Por eso sus 86 encuentros al año con sus padres le dejan casi nada. Mi idea nueva, que los padres creen Social y Estima para el hijo según su edad, cambia esa regla. Falta decidirlo.

**Piloto 382, preparado y sin correr:** igual al 381 más las tres reglas nuevas.

---

### 26 dic 2026: reglas nuevas de la dote, piloto en curso y fin de la etapa 1 de la calibración

#### Noche: resultado del piloto 381 (bianclada con intercambios de 5, 4, 3 y 2)

Comparé el piloto 381 con el 377 (la misma bianclada, con intercambios de 10 unidades en los cuatro satisfactores). Las cuatro corridas de cada uno llegaron al día 10,950 y ninguna población se extinguió.

| Medida | Piloto 377 (intercambios de 10) | Piloto 381 (5 de Energía, 4 de Seguridad, 3 de Social, 2 de Estima) |
| --- | --- | --- |
| Mediana de Social, personas de 12 años o más, año 5 | 905 | 174 |
| Mediana de Social, personas de 12 años o más, año 30 | 2,056 | 147 |
| Mediana de Estima, personas de 12 años o más, año 5 | 580 | 184 |
| Mediana de Estima, personas de 12 años o más, año 30 | 1,032 | 438 |
| Menores de 5 a 11 años con Social en cero | 18 % | 59 % |
| Muertes por sorteo, cuatro semillas juntas | 191 | 339 |
| Muertes por falta de Energía, cuatro semillas juntas | 670 | 622 |
| Supervivencia a los 15 años | 0.555 | 0.452 |
| Distancia a la referencia (menor = mejor) | 0.776 | 0.904 |
| Crecimiento de la población por año | 2.27 % | 2.36 % |

- **Social:** dejó de acumularse a partir del año 5.
- **Estima:** sigue subiendo, unas 15 unidades por persona adulta y año. La causa es el premio por cruzar un umbral: el código lo calcula para que devuelva, en promedio, toda la Estima que se gasta a diario. Todo lo que se gana en los encuentros se suma encima, sin importar su tamaño.
- **Menores:** las muertes por sorteo suben en las cuatro semillas y en los tres grupos de edad (menores de 12 años, 12 a 17 y adultos). Entre los menores de 5 a 11 años que murieron por sorteo, el 86 % tenía Social en cero.
- **Tope de Energía:** el 58 % de las ayudas a quien busca Energía llegó al tope de 5 unidades. Las visitas a otras personas por Energía bajaron de 10.7 a 6.1 por persona de 12 años o más y por año. Las muertes por falta de Energía suben en menores de 12 años (de 190 a 253) y bajan en los demás (de 480 a 369).

#### Noche: intercambios de 5, 4, 3 y 2 en el piloto 381

**Decidí** que los intercambios sean de 5 unidades de Energía, 4 de Seguridad, 3 de Social y 2 de Estima, con los topes iguales a los tamaños, y que se corra solo ese piloto. Es la proporción 5:4:3:2 del consumo: cada intercambio completo equivale a 28 días de consumo de un adulto en los cuatro satisfactores. Este diseño sustituye al 381 que dejaba Energía y Seguridad en 10.

- **Energía y Seguridad:** 5 y 4 son lo más que se regala, sin pasar de lo que le falta a quien recibe ni de lo que le sobra a quien da.
- **Social y Estima:** 3 y 2 son lo que da o quita cada encuentro, la Estima solo entre amigos.
- **No cambian** la compraventa de Seguridad, la dote (hasta 10, 8, 6 y 4) ni la extracción de los parches.
- **Los menores de 12 años no tienen tope** cuando piden Energía o Seguridad a la cascada (padres, hermanos y demás personas). Reciben lo que les falta, si quien da lo tiene de sobra. El tope de 5 solo limita las ayudas de Energía entre adultos y los regalos de quien busca Social o Estima.

**Por qué cada encuentro deja 1.4 veces más Social en el 377 que en el 362** (deducido): hay muchas más compras de Seguridad, y cada compraventa deja cerca de 5.4 unidades de Social por persona, contra 0.6 en los demás encuentros. La probabilidad de que el encuentro salga bien es casi igual, 77 % y 76 %.

**Medido en una prueba corta** (configuración del 377, bianclada con las reglas del 26 dic, 4 años, semillas 1 y 2, personas de 12 años o más):

| Tamaño de los intercambios: Energía, Seguridad, Social y Estima, unidades | Social que entra por persona y año (gasto: 37) | Estima que entra por persona y año (gasto: 25) | Nacimientos en 4 años | Muertes por hambre en 4 años |
| --- | --- | --- | --- | --- |
| 10, 10, 10 y 10 (hoy) | 205 y 223 | 109 y 120 | 73 y 73 | 3 y 4 |
| 10, 10, 3 y 2 | 76 y 74 | 29 y 29 | 70 y 68 | 0 y 1 |
| 5, 4, 3 y 2 | 75 y 74 | 27 y 29 | 67 y 68 | 1 y 1 |

- **Bajar Energía y Seguridad casi no se notó en 4 años.** De las ayudas de Energía a quien la busca, 30 % y 28 % llegaron al tope de 5.
- **Registro nuevo:** cuántos regalos hay, cuántos llegan al tope y cuántas unidades suman (archivo ayudas_tope).

**Piloto 381 en curso:** igual al 377 salvo los intercambios, 30 años y 4 semillas. Se vigilan las muertes por hambre y por sorteo, las concepciones, quién supera cada umbral, los viajes a pedir Energía y las ayudas que llegan al tope.

#intercambios #social #estima #energia #piloto381

#### Noche: el asunto central es el tamaño y el número de los encuentros

**Señalé** que estábamos divagando: Social y Estima se disparan por el tamaño y también por el número de los intercambios de esos dos satisfactores. Sobre la distancia de 1.020 del piloto 378 (bianclada con relleno), dije que es de esperarse, porque la referencia no contempla cambios de era tecnológica.

**Medido, comparando el piloto 362** (bianclada con las reglas anteriores y con relleno) **y el 377** (bianclada con las reglas del 26 dic y sin relleno), 30 años, 4 semillas. No incluye los encuentros entre padres e hijos, que casi no mueven Social:

| Piloto | Encuentros por persona y año | Social neto por encuentro, unidades | Social neto por persona y año, unidades | Tamaño del encuentro, unidades |
| --- | --- | --- | --- | --- |
| 362 | 53 | 0.9 | 48 | 10 |
| 377 | 134 | 1.3 | 175 | 10 |

- **El número explica el salto:** hay 2.5 veces más encuentros. Cada uno deja además 1.4 veces más Social neto, con el mismo tamaño de 10.
- **El tamaño multiplica todo lo anterior,** y es lo que se puede ajustar sin tocar la regla de que la compraventa da Social y Estima.

**Se programó** el tamaño del encuentro con interruptor (ENCUENTRO_SOCIAL_UNIDADES y ENCUENTRO_ESTIMA_UNIDADES), apagado. Energía y Seguridad no cambian.

**Prueba con 3 unidades de Social y 2 de Estima** (4 años, semillas 1 y 2): entran 76 y 74 unidades de Social por persona y año contra un gasto de 38, y 29 de Estima contra 25. La mediana de Social al año 4 es 163 y 131 unidades, contra 675 y 691 con 10. Hay 70 y 68 nacimientos, contra 73 y 73.

**Piloto 381, por aprobar:** igual al 377 con encuentros de 3 y 2, 30 años y 4 semillas.

#social #estima #intercambios #piloto381

#### Noche: tamaño de los encuentros de Social y Estima, y resultado del piloto 378

**Decidí** que comprar y vender Seguridad sí da Social, y también Estima cuando es con un amigo. Es lo que ya hace el simulador, así que no se programa el cambio que proponía Claude.

**Pregunté:** ¿y si el intercambio baja de 10 a 1 unidad? ¿Sería coherente regresar el tamaño de los intercambios a la proporción 5:4:3:2?

**Medido en pruebas cortas** (configuración del 377, bianclada con las reglas del 26 dic, 4 años, semillas 1 y 2, personas de 12 años o más). Solo cambió el tamaño de lo que se da en un encuentro:

| Social y Estima por encuentro, unidades | Social que entra por persona y año (gasto: 37) | Estima que entra por persona y año (gasto: 25) | Mediana de Social al año 4 | Nacimientos en 4 años |
| --- | --- | --- | --- | --- |
| 10 y 10 (hoy) | 205 y 223 | 109 y 120 | 675 y 691 | 73 y 73 |
| 6 y 4 | 149 y 133 | 51 y 48 | 443 y 360 | 71 y 68 |
| 2 y 2 | 54 y 55 | 28 y 30 | 65 y 63 | 64 y 63 |
| 1 y 1 | 42 y 42 | 25 y 24 | 16 y 19 | 58 y 58 |
| 0.6 y 0.4 | 39 y 39 | 16 y 17 | 13 y 13 | 36 y 39 |

- **La proporción 6 y 4 es coherente con el consumo, pero sola no evita la acumulación.** Lo que más pesa es el tamaño.
- **Hubo un derrumbe con 1 y 1.** En otra versión de esa prueba, que solo cambió el encuentro y no lo que se espera regalar, la semilla 2 terminó con 8 personas. El mercado de Seguridad nunca abrió: abre cuando se agotan los 90 parches no renovables, y quedaron dos con 3.3 unidades en total. Falta averiguar por qué nadie los terminó.
- **Lo que recomienda Claude (yo no lo he decidido):** 3 unidades de Social y 2 de Estima. Cada una equivale a 28 días de consumo de su satisfactor. Energía y Seguridad no cambian. No se ha probado.

**Piloto 378** (ronda 59: bianclada con las reglas del 26 dic y con relleno de no renovables, 30 años, 4 semillas), comparado con el 377, que es igual pero sin relleno:

| Piloto | Distancia (menor = mejor) | Crecimiento, % al año | Población final promedio | Muertes por hambre | Concepciones por quinquenio, suma de 4 semillas |
| --- | --- | --- | --- | --- | --- |
| 377, sin relleno | **0.776** | 2.27 | 197 | 78 % | 463, 82, 96, 248, 217, 204 |
| 378, con relleno | 1.020 | −1.44 | 71 | 9 % | 259, 0, 4, 11, 8, 9 |

- **Con relleno casi no hay nacimientos después del año 5.** Para concebir se necesita superar el umbral en los cuatro satisfactores. De las personas de 12 a 55 años, solo 0.3 % supera el de Seguridad, contra 9.7 % sin relleno (medido después del año 5).
- **La poca hambre del 378 no es una mejora.** Hay menos gente para la misma comida.
- **La diferencia entre el 362 y el 377 mezcla las reglas y el relleno,** y el relleno pesa mucho con las reglas nuevas.

#social #estima #intercambios #piloto378 #relleno #reproduccion

#### Después: qué deja cada compra de Seguridad y si conviene quitar la proporción 5:4:3:2 del consumo

**Autoricé** subir el proyecto a GitHub aunque el repositorio sea público.

**Pregunté:** si a los intercambios de Social y Estima les quitamos la proporción 5:4:3:2, ¿debemos quitarla también del consumo metabólico?

**Medido en una prueba corta** (configuración del 377, bianclada con las reglas del 26 dic, primeros 4 años, semillas 1 y 2, personas de 12 años o más). Cada celda da las dos semillas:

| Por persona y año | Encuentros | Social que entra, unidades | Estima que entra, unidades |
| --- | --- | --- | --- |
| Al comprar Seguridad | 13.6 y 14.7 | 72 y 80 | 42 y 44 |
| Al vender Seguridad | 13.5 y 14.6 | 75 y 79 | 42 y 46 |
| En los demás encuentros | 95 y 102 | 58 y 65 | 25 y 30 |
| Gasto metabólico | No hay | 37 | 25 |

- **Quien compra y quien vende reciben casi lo mismo.** Entre los dos papeles suman cerca de 71 % del Social y 76 % de la Estima que entra por encuentros.
- **Cada compra deja al menos dos recuerdos en cada persona,** 2.4 en promedio: uno bueno seguro por la compraventa, otro según el sorteo de Social y un tercero si son amigos. Ocurre en las dos formas de venta.

**Lo que recomienda Claude (yo no lo he decidido):**

- **No quitar la proporción del consumo.** Los umbrales iniciales (25, 20, 15 y 10) y el consumo diario de un adulto (0.18, 0.144, 0.108 y 0.072 unidades) guardan la misma proporción, así que cada umbral dura 139 días. Sin ella durarían 139, 111, 83 y 56 días.
- **Tampoco resolvería la acumulación.** El gasto de Social subiría de 37 a 62 unidades por persona y año, y entran más de 200. Además subiría 25 % el gasto de Seguridad, que ya le falta a la mayoría.
- **Primero probar que la compraventa no dé Social ni Estima.** Quedarían de 58 a 65 unidades de Social contra 37 de gasto (estimado), así que podría seguir acumulándose, pero mucho más despacio.
- **Si no basta, devolver la proporción a los encuentros:** 6 unidades de Social y 4 de Estima en lugar de 10.

#social #estima #metabolismo #mercadoSeguridad #GitHub

#### Último turno: por qué se acumulan Social y Estima, y auditoría de la reproducción

**Decidí:** revisar por qué se acumulan Social y Estima antes de correr los pilotos 379 y 380 (bianclada con desgaste). Quedan en pausa, igual que la tabla del desgaste inicial, porque casi toda la reserva de los fundadores viene de esos dos satisfactores. También pedí subir el PDF de la tesis a GitHub.

**Social y Estima, medido (4 semillas, personas de 12 años o más):**

| Medida, por persona y año | 362, bianclada, reglas anteriores | 377, bianclada, reglas del 26 dic |
| --- | --- | --- |
| Compras de Seguridad | 0.07 | 6.8 |
| Social que entra por encuentros, unidades | 37 | 160 |
| Social que se gasta en vivir, unidades | 39 | 39 |
| Estima que entra por encuentros, unidades (neta) | 7 | 51 |
| Estima que se gasta en vivir, unidades | 26 | 26 |
| Mediana de Social en el año 30, unidades | 40 | 2,056 |
| Mediana de Estima en el año 30, unidades | 260 | 1,032 |

El gasto en vivir se calculó con la regla del código para un adulto. Lo demás se midió en los archivos. A la Estima se suma el bono por cubrir un umbral, de 12 a 29 unidades por persona y año.

**Cómo lo lee Claude (yo no lo he revisado):**

- **La causa principal es la compra de Seguridad.** Cada compra termina en un encuentro que da o quita 10 unidades de Social, y además se anota como buen recuerdo, lo que sube la probabilidad de que el siguiente encuentro sea bueno. Los viajes para comprar Seguridad dan 70 de las 108 unidades de Social que gana quien viaja.
- **Con las reglas anteriores casi no pasaba en Social,** porque el mercado de Seguridad cerraba el primer año. La Estima ya crecía, más despacio.
- **Pesa mucho en la muerte por sorteo.** En los adultos vivos del 377, la D promedio es −2.49, y Social y Estima aportan −3.04. Sin ellos sería +0.55.
- **Propuesta sin programar:** que comprar o vender Seguridad no dé Social ni Estima, como ya se decidió para lo que pide un menor. Quien vende ya recibe Energía a cambio.

**Auditoría de la reproducción (12 corridas de la ronda 58, 3,816 concepciones y 3,636 partos):**

- Nadie concibió antes de los 12 años ni después de los 55.
- Todos los partos ocurrieron 268 días después de concebir.
- Nadie volvió a concebir antes de 694 días. El mínimo fue 698.
- Las dotes de Energía y Seguridad coinciden con la regla en todos los partos.
- La condición de tener más de 0 unidades sobre el umbral no quedó registrada en estas corridas. En las pruebas cortas se cumplió en las 291 concepciones.

**Nacidos con 0 unidades de Energía:** 103 de 1,250 en el 377. En los 103 casos el progenitor estaba en su umbral de Energía o debajo al parir, así que lo que le sobraba al concebir se gastó durante la gestación.

**Las concepciones se juntan al inicio:** 56 por corrida en el primer año del 377, contra 34 en el 362.

#social #estima #mercadoSeguridad #reproduccion #desgaste #GitHub

#### Al cierre: desgaste inicial de los fundadores según su edad, y el equilibrio para otra etapa

**Decidí:**

- **El desgaste inicial de los fundadores va en los pilotos 379 y 380** (bianclada con desgaste, acotado con la edad promedio y con la edad de la persona más vieja). Añadirlo después cambiaría el resultado de todo lo demás. Sustituye el desgaste 0 que anoté más temprano.
- **El equilibrio entre el precio de la Seguridad y el rendimiento de la tecnología es para otra etapa,** como un doctorado. No es un pendiente de esta tesis.
- **El repositorio de GitHub ya es privado.**

**Cómo se calcula el desgaste inicial:** por cada año que ya vivió el fundador se suma el cambio anual de desgaste de una persona de esa edad, tomada al azar del piloto 377 (bianclada con las reglas del 26 dic, sin desgaste). Los cuatro satisfactores salen de la misma persona. Los dos pilotos usan los mismos valores.

| Edad del fundador (años) | Energía | Seguridad | Social | Estima |
| --- | --- | --- | --- | --- |
| 10 | 0.0 | 6.8 | −5.2 | −9.9 |
| 20 | −3.7 | 12.1 | −13.6 | −19.8 |
| 40 | −14.6 | 24.5 | −33.8 | −39.7 |
| 60 | −22.9 | 36.6 | −53.5 | −59.8 |
| 80 | −23.2 | 47.3 | −73.7 | −79.7 |

Promedios en años de desgaste. Positivo es daño y negativo es reserva.

**Cómo lo lee Claude (yo no lo he revisado):**

- **En conjunto domina la reserva.** Los fundadores de 30 a 50 años empezarían con un riesgo semanal de morir por sorteo de cerca de 0.64 veces el que tendrían sin desgaste, y los de 50 a 70, de 0.52 a 0.58 veces. Es lo contrario de empezar con algo de daño.
- **Social y Estima pesan mucho** porque les sobran a casi todos los adultos, así que suman casi un año de reserva por año vivido.
- **Límites:** solo cuenta a quienes seguían vivos en la foto anual, y sortea cada año por separado. En el 377, quien careció un año tendió a carecer el siguiente (correlación de 0.42 a 0.45), por lo que la dispersión real sería mayor.

**Estado:** los pilotos 379 y 380 se detuvieron cerca del día 1,200 y no se han relanzado. Esperan que yo apruebe esta tabla. El 378 (con relleno) sigue corriendo.

#desgaste #piloto #ronda60 #equilibrio #GitHub

#### Más noche: resultado de la ronda 58, las tres ramas con las reglas del 26 dic

Las 12 corridas llegaron al día 10,950, sin días repetidos y con balance de población correcto. Ninguna se extinguió. El 362 es la bianclada con las reglas anteriores y con relleno de no renovables (se usan sus semillas 1 a 4).

| Medida | Referencia | 362, bianclada, reglas anteriores | 377, bianclada | 376, monoanclada | 375, sin motor de muerte |
| --- | --- | --- | --- | --- | --- |
| Distancia (5 cifras, menor es mejor) | 0 | 1.025 | 0.776 | 0.723 | **0.579** |
| Distancia de calibración (7 cifras) | 0 | 0.794 | 0.605 | 0.567 | **0.473** |
| Crecimiento de la población, % al año, por década | 1 en promedio | 0.67 / 3.53 / 3.32 | 7.56 / −1.21 / 0.44 | 7.30 / −1.90 / 1.12 | 8.28 / −2.17 / 0.68 |
| Nacidos que mueren antes del año, % | 23.35 | 1.3 | 12.0 | 11.5 | **13.2** |
| Llegan a los 15 años, % | 57.5 | 67.8 | **55.5** | 61.0 | 62.9 |
| Hijos por persona | 2.85 | 6.46 | 5.17 | 4.68 | **4.52** |
| Muertes por falta de Energía, % de todas las muertes | No hay | 11 | 78 | 81 | 100 |
| Personas vivas al final, promedio | No hay | 212.5 | 197.3 | 191.8 | 197.3 |

**Cómo lo lee Claude (yo no lo he revisado):**

- **La población llega a su tope de Energía en 10 años.** En las cuatro configuraciones se extraen de 59 a 63 unidades de Energía al día desde el año 10, sin importar cuánta gente haya. Con unas 200 personas tocan cerca de 0.3 unidades de Energía por persona y día, casi lo que se gasta en metabolismo y en caminar. Desde ahí el hambre decide quién muere.
- **Por eso las tres ramas se parecen.** Las muertes por sorteo son 19 a 22 % en la monoanclada y la bianclada. Así no se puede juzgar qué motor de muerte es mejor.
- **El llenado viene de los nacimientos:** de 89 a 100 por corrida en los primeros 5 años, contra 50 en el 362. La sospecha es que ahora basta tener más de 0 unidades sobre el umbral para concebir. Falta probarlo.
- **El 1 % promedio puede engañar.** El 362 y el 377 crecen 2.27 % al año en promedio, pero uno sube al final y el otro se llena en 10 años y se detiene. Con la población en su tope, el promedio depende sobre todo de cuántas personas caben.
- **Muertes antes del año:** de 86 a 121 nacidos por piloto mueren el primer día, casi los mismos que nacen con 0 unidades de Energía de dote (7 a 9 % de los partos). La cifra se acerca a la referencia por esa regla, no por una enfermedad ni otra causa médica.
- **Desde los 12 años el hambre sube de golpe.** En el 377 mueren de hambre 48 personas de 12 años contra 14 de 13. Quienes mueren de hambre no compraron Seguridad en sus últimos 30 días, y casi ninguno había parido en ese tiempo.
- **El mercado de Seguridad ya no se apaga.** Hay ventas hasta el último día. En el 362 la última venta fue antes del día 365. Aun así, de 56 a 93 % de las personas de 12 años o más tiene 0 unidades de Seguridad en las fotos anuales de los años 10 a 30.
- **Social y Estima sobran** desde los 12 años: cientos de unidades contra umbrales de 4 a 15. Por eso casi no se buscan.

**Límite:** entre el 362 y el 377 cambian las reglas del 26 dic y también el relleno. El 378 los separa.

**Pilotos 378, 379 y 380:** el 378 no arrancó por un error de Claude en la espera. Ya corren los tres juntos (12 corridas, 6 a la vez).

#ronda58 #piloto #hambre #capacidad #calibracion

#### Por la noche: desgaste programado, dos pilotos en cola y respaldo en GitHub

**Decidí:**

- **El desgaste se programa y se prueba con un piloto.** No tiene sentido seguir estimando si se puede correr. Sustituye la decisión de repetir antes la estimación.
- **Un piloto por cada manera de acotar.** Las dos quedan entre −1 y +1 sin un tope aparte y sin un número de años fijo. Descarté el 1 de la fórmula del 26 dic, porque era un número de años escondido, y también los 70 años y el decil más viejo.
- **Los fundadores empiezan con desgaste 0.** Sustituye lo del 25 dic, que era empezar con algo de desgaste según su edad.
- **Que la reserva proteja a los mayores no es un error.** La protección es parte del diseño y se reporta como resultado.
- **El 1 % de crecimiento al año es un promedio** de todo el periodo y de las semillas. No se exige en cada década.
- **Las tres preguntas del equilibrio entre precio y rendimiento** quedan en la tesis como pendiente, con su contexto.

| Piloto | Desgaste | Cómo se acota cada cuenta |
| --- | --- | --- |
| 377 (base) | Apagado | No aplica |
| 379 | Encendido | desgaste / (edad promedio de los vivos + desgaste sin signo) |
| 380 | Encendido | desgaste / edad de la persona viva más vieja |

Los tres son la bianclada con las reglas del 26 dic, sin relleno de no renovables, pendiente 1, constante de reproducción −6, semillas 1 a 4 y 30 años. La edad de referencia se recalcula cada 7 días. Los pilotos 379 y 380 (ronda 60) empiezan cuando termine el 378.

**Cómo funciona la cuenta:** cada persona lleva una por satisfactor, en años, contra su umbral propio y desde el segundo día seguido. Suma daño bajo la tolerancia y resta sobre el margen espejo, a lo más 1 día por día. Cada cuenta acotada se multiplica por su tolerancia (0.85, 0.70, 0.50 y 0.40). La suma sube la D de la muerte y baja la de la reproducción. Con un umbral de 0 no hay carencia ni sobra, y ese día no cuenta.

**Comprobado por Claude en pruebas cortas (370 días, una semilla), no son pilotos:** con el desgaste apagado la corrida es idéntica a la del código anterior. Encendido, la suma registrada coincide con la fórmula en las 100 personas vivas y ninguna cuenta pasa de los años vividos. En ese primer año domina la reserva en los cuatro satisfactores, porque los fundadores empiezan con sus umbrales cubiertos.

**Límites (los señala Claude):**

- En 30 años ningún fundador puede acumular más de 30 años de desgaste, y las dos maneras de acotar se parecen. Si salen iguales no prueba que sean equivalentes.
- En el 379, si nacen muchos niños la edad promedio baja y el mismo desgaste pesa más. En el 380, la muerte de una sola persona cambia el peso del desgaste de todas.
- Son 4 semillas por piloto. Una diferencia chica no se distingue del azar.

**Fuerza muscular en la juventud (Claude ya leyó los dos artículos completos, están en docs/literatura):** la asociación basta para justificar que la hipótesis se pruebe, no para darla por cierta. Los dos apoyan que la debilidad temprana se asocia con más muertes. Que una reserva cada vez mayor proteja cada vez más no tiene apoyo: en Ortega y colegas (2012) la ventaja llega a cerca de 20 % y se detiene cerca de la fuerza intermedia, y en Timpka y colegas (2014) los más fuertes tuvieron menos eventos cardiovasculares pero no menos muertes por esa causa.

**Tesis:** sección nueva del desgaste con sus ecuaciones, pendiente del equilibrio en trabajo futuro, criterio del 1 % en el apéndice de calibración y una corrección: en la descripción de la bianclada, D es riesgo menos protección para la muerte, y estaba al revés.

**GitHub:** creé el repositorio altererasto/maslow. Está vacío y es público, así que Claude no subió nada. Falta cambiarlo a privado.

#piloto #ronda60 #desgaste #calibracion #equilibrio #GitHub

#### Por la tarde, cuarta vuelta: piloto con relleno y la tesis con las reglas del 26 dic

- **Pedí un piloto que sí rellene los no renovables.** Es el 378 (ronda 59): bianclada, igual al 377 salvo el relleno, semillas 1 a 4, 30 años. Está en cola y empieza cuando termine la ronda 58.
- **Por qué solo la bianclada (lo propuso Claude):** es la única rama con un piloto comparable de las reglas anteriores, el 362.
- **La tesis ya describe las reglas del 26 dic,** en una sección propia dentro de las tres ramas: fundadores, concepción, dote, primer umbral, lactancia, cascada y venta de Seguridad. Incluye la entrega de Social y Estima como vínculo del cuidado.
- **El desgaste entró a la tesis como trabajo futuro,** con el músculo de la juventud como analogía y con la estimación de Claude en contra.

| Comparación | Qué mide |
| --- | --- |
| 377 contra 378 | El efecto del relleno, con las reglas del 26 dic |
| 362 contra 378, semillas 1 a 4 | El efecto conjunto de las reglas del 26 dic, con relleno |

**Límite:** son 4 semillas por piloto. Una diferencia chica no se distingue del azar.

**Fuentes del músculo (Claude leyó los resúmenes, no los artículos completos):** Timpka y colegas (2014) y Ortega y colegas (2012). Miden fuerza y no cantidad de músculo, solo en hombres suecos, y muestran una asociación, no una causa.

#piloto #ronda59 #tesis #desgaste

#### Por la tarde, tercera vuelta: piloto con las reglas nuevas y OFAT de 26 configuraciones

- **Quité del OFAT los niveles «nacidos por 3» y «nacidos por 0.33».** Ya no hacían nada, porque quien nace recibe solo la dote de su progenitor. No acepté cambiarlos por topes de dote más altos y más bajos, como recomendaba Claude. El OFAT queda en 26 configuraciones × 3 ramas × 32 semillas = 2,496 corridas (antes 28 y 2,688). Claude ya corrigió el lanzador y la tesis.
- **Aprobé el primer piloto con todas las reglas del 26 dic (ronda 58, en curso).** Se compara el conjunto, no cada regla por separado.
- **Qué sigue:** esperamos los resultados y, según lo que resulte, encendemos o apagamos los cambios por partes.

| Piloto | Rama | Constantes | Corridas |
| --- | --- | --- | --- |
| 375 | Sin motor de muerte (159) | No usa sorteo de reproducción | 4 semillas, 30 años |
| 376 | Monoanclada (166) | k = 8.551 | 4 semillas, 30 años |
| 377 | Bianclada (170) | pendiente b = 1, constante de reproducción −6 | 4 semillas, 30 años |

Las tres empiezan con edad promedio de 33.5 años y no rellenan los no renovables.

**Cuidado al comparar (lo señala Claude):** el piloto 362, bianclada con las mismas constantes, sí rellenaba los no renovables. Entre el 362 y el 377 cambian las reglas del 26 dic y también el relleno, así que la diferencia no se puede atribuir solo a las reglas.

**Orden de la bitácora:** pedí revisarla y ponerla al día. Dentro de cada día, lo más reciente quedó arriba, y las horas mal rotuladas del 21 al 26 dic se corrigieron con las horas de los commits.

#piloto #ronda58 #OFAT

#### Por la tarde, segunda vuelta: regla completa de la dote, el ahorro y los menores fundadores

**Decidí, y Claude ya lo programó en las tres ramas:**

| Momento | KillSwitch apagado | KillSwitch encendido |
| --- | --- | --- |
| Concebir | Más de 0 unidades sobre su umbral en los cuatro satisfactores | Más de 0 unidades en los cuatro |
| Ahorrar para el parto | Energía: umbral + 10 × (hijos vivos menores de 12 años + 2). Seguridad: umbral + 8 × (lo mismo) | Las mismas metas, sin sumar el umbral |
| Parto: qué se reparte | Lo que sobra de su umbral, en los cuatro | Todo lo que tiene, en los cuatro |

- **La meta de ahorro ya no es requisito para concebir.** Solo guía cuánto junta, también durante la gestación. Primero junta la Energía y después la Seguridad.
- **Dote:** lo que se reparte, entre (hijos vivos menores de 12 años, incluido el que nace, + 1). Topes de 10 unidades de Energía, 8 de Seguridad, 6 de Social y 4 de Estima. El progenitor pierde lo que entrega. La tesis debe justificar la entrega de Social y Estima como vínculo del cuidado.
- **Primer umbral de quien nace:** exactamente lo que recibió. Así habrá recién nacidos acostumbrados a la escasez. Con 0 unidades de Energía, muere. No acepté que los umbrales iniciales fueran 10, 8, 6 y 4 ni que el umbral de quien nace suba con la edad.
- **No acepté una dote mínima de 1 unidad:** se vuelve un valor arbitrario.
- **Menores fundadores:** su umbral empieza en 25, 20, 15 y 10 unidades × edad / 12. Hasta los 12 años suma cada día el umbral actual de su progenitor / (12 × 365). Sin progenitor vivo se usan 25, 20, 15 y 10. El PIB por persona y los regalos también lo mueven, y eso da variabilidad.
- **Lactancia de los menores fundadores:** la reciben los que empiezan con menos de 694 días de edad, desde el día que les toca. Su progenitor no concibe hasta que termina.
- **Reparto de la lactancia:** solo entre los hijos que están en periodo de lactancia.
- **Desgaste, muertes de adultos jóvenes, crecimiento por década, constante de reproducción y búsqueda de Social y Estima:** veamos cómo funcionan las reglas nuevas.

**Sustituye:** la meta de ahorro como requisito para concebir, la dote de solo Energía y Seguridad, el tope de 10 unidades de Seguridad, la pregunta sobre el primer umbral y la recomendación de repartir la lactancia entre los menores de 12 años.

**Resolvió Claude al programar (yo no lo he revisado):**

- Los partos de la corrida fijan el total de la lactancia el día del parto. Un fundador no tiene ese día y su progenitor empieza sin sobrante, así que el total saldría 0. Por eso, en los fundadores, cada día se entrega el peso de ese día × lo que al progenitor le sobra ese día. El peso es el mismo de los demás.
- El progenitor junta Seguridad para el parto solo cuando le falta al menos 1 unidad entera, y no vende de lo que junta.

**Comprobado por Claude en pruebas cortas del código, no son pilotos** (sin relleno de no renovables, 1,095 días; con KillSwitch, 730 días):

| Corrida | Partos | Dote de Energía completa, partos | Dote de Seguridad de 0, partos | Muertos por nacer con 0 de Energía |
| --- | --- | --- | --- | --- |
| Bianclada, semilla 1 | 64 | 50 | 2 | 0 |
| Bianclada, semilla 2 | 62 | 43 | 1 | 1 |
| Monoanclada, semilla 1 | 52 | 44 | 0 | 0 |
| Sin motor de muerte, semilla 1 | 64 | 54 | 1 | 1 |
| Bianclada con KillSwitch, semilla 1 | 13 | 12 | 10 | 0 |

- En los 255 partos, la dote, el primer umbral y lo que pierde el progenitor son exactamente los de la regla. Nadie concibió sin cumplir la condición.
- La dote de Seguridad de 0 casi desapareció sin KillSwitch: antes, 16 de 17 partos. Con KillSwitch sigue: 10 de 13.
- Los nacimientos no se desplomaron. En la bianclada con semilla 1 hubo 62 partos en unos 1,000 días con la regla de la primera vuelta y 64 en 1,095 días con la de la segunda.
- Los menores fundadores que cumplieron 12 años llegaron con 25, 20, 15 y 10 unidades de umbral o muy cerca. El PIB por persona movió esos umbrales siempre hacia abajo y muy poco.
- **La lactancia de los fundadores casi no tiene efecto.** En la semilla 1 había un solo niño en edad de lactancia: en 78 días recibió 0.02 unidades de Energía. En la semilla 2 no había ninguno. Al final de la lactancia el peso diario es muy chico y a los progenitores casi no les sobra.
- Como los partos se separan al menos 694 días, casi siempre hay un solo lactante y recibe todo lo que se reparte.
- Con las reglas apagadas, la corrida es idéntica (400 días, una semilla).

**Límite:** una o dos semillas y 3 años. No dicen nada todavía sobre crecimiento, mortalidad por edad ni distancia a las referencias. Los resultados anteriores ya no son comparables y hay que recalibrar.

**Hijos en la fórmula de muerte:** el registro de los términos por separado ya está programado desde el 25 dic. Falta medir, porque ninguna corrida larga lo tiene.

✍ **Edgar, 26 dic: recién nacidos y escasez**

*~~“El umbral dependerá de la dote recibida al nacer que siempre debe ser mayor que cero. Así habrá recien nacidos acostumbrados a la escasez”.~~*

Ya está en la tesis, en la sección de reglas del 26 dic. Cuidado: la dote de Energía puede llegar en 0, y entonces el recién nacido muere.

#dote #umbral #lactancia #ahorro #fundadores

#### Por la tarde: reglas de inicio, dote, cascada, transmutación y desgaste

**Decidí, y Claude ya lo programó:**

- **Fundadores de 12 años o más:** empiezan con 25 unidades de Energía, 20 de Seguridad, 15 de Social y 10 de Estima. Esas cantidades son también sus umbrales iniciales.
- **Fundadores menores de 12 años:** reciben la parte proporcional a su edad, en cantidad y en umbral. A los 6 años, 12.5, 10, 7.5 y 5 unidades.
- **Dote:** nada se aparta al concebir. En el parto, el progenitor entrega lo menor entre 10 unidades y su parte, en Energía y en Seguridad. La dote y la meta de ahorro cuentan solo a los hijos vivos menores de 12 años. Sobre los partos con dote incompleta y los de 45 años o más: es un riesgo, veamos qué sucede.
- **Regla de los regalos:** se queda, y la lactancia sigue contando como regalo. Lo que la lactancia sube el umbral del hijo se detiene en el umbral de su progenitor. Sustituye mi decisión del 25 dic de que la lactancia dejara de contar y el piloto que la medía.
- **Cascada con KillSwitch encendido:** solo los progenitores dan lo que está debajo de su umbral, en Energía y en Seguridad.
- **Transmutación al vender Seguridad** (idea mía del inicio que no había anotado): quien tiene 0 unidades de Seguridad también puede vender, porque la transmuta de la Energía que cobra. Primero se crea la Seguridad de quien compra. La mitad de la Energía que queda se transmuta, al mismo costo por unidad, en Seguridad para quien vende. La otra mitad se queda como Energía. Esa Seguridad no es regalo y no sube el umbral. No aplica a lo que se vende de existencias.
- **Fuga de tecnología sin relleno:** corregida. La Seguridad que deja quien muere sin herederos ya no permite subir a tecnología 2.

**Decidí el primer umbral de quien nace, y falta un detalle:** los menores reciben únicamente la dote, y ese es su primer umbral. Ya no reciben 25 unidades de Social y 25 de Estima. **Faltaba que yo eligiera (resuelto en la segunda vuelta: solo lo recibido)** qué pasa con lo que no reciben:

| Opción | Umbral inicial de Energía / Seguridad / Social / Estima, unidades | Consecuencia |
| --- | --- | --- |
| Dote completa (recomienda Claude) | 10 / 8 / 6 / 4 | Quien nace necesita los cuatro satisfactores desde el principio |
| Solo lo recibido (lectura literal) | Lo que recibió / lo que recibió / 0 / 0 | Un umbral de 0 no crece solo. En una prueba de 500 días, 16 de 17 nacidos recibieron 0 de Seguridad: no la buscarían hasta que un regalo suba su umbral |

**Decidí, desgaste (texto acordado):** margen espejo. Cuenta desde el segundo día seguido, en daño y en reparación, con un máximo de 1 por satisfactor y día en ambos sentidos. Una cuenta por satisfactor, en años, que puede bajar de cero. Cada cuenta se acota con acumulado / (1 + acumulado sin signo) y se multiplica por su tolerancia, justificada con Maslow. Sin fracción de 0.1. Entra en la D de la muerte y en la de la reproducción. Sustituye mis decisiones de que nunca baje de cero y de no acotarlo.

- Margen espejo: Energía daña bajo 85 % de su umbral y repara sobre 115 %. Seguridad, 70 y 130 %. Social, 50 y 150 %. Estima, 40 y 160 %.
- Mi argumento: la reserva que se forma en la juventud protege después, como el músculo. Falta la fuente. Que el desgaste funcione o no como reloj sería un hallazgo. Dudo que haya una cancelación absoluta entre satisfactores.

**Estimado por Claude, no simulado** (40 corridas de la calibración con pendiente 1, personas de los años 10 a 30, una foto al año, contra el umbral promedio de su franja de edad, sin contar el segundo día seguido):

| Edad, años | Suma del desgaste en D, promedio (máximo posible ±2.45) | Por cuánto multiplica el riesgo semanal de morir, mediana | Personas con daño de Seguridad a quienes la reserva de Energía se lo tapa por completo, % |
| --- | --- | --- | --- |
| Menos de 1 | −0.02 | 0.98 | 11 |
| 1 a 5 | 0.11 | 1.08 | 18 |
| 5 a 12 | 0.17 | 1.09 | 24 |
| 12 a 18 | −0.02 | 0.96 | 37 |
| 18 a 30 | −0.34 | 0.79 | 74 |
| 30 a 45 | −0.84 | 0.39 | 100 |
| 45 a 65 | −0.88 | 0.38 | 100 |
| 65 o más | −0.91 | 0.38 | 100 |

**Cómo lo lee Claude (yo no lo he revisado):**

- El desgaste saldría al revés de lo esperado: protege a los mayores y casi no toca a los niños.
- Hay dos causas. Los mayores tienen Energía, Social y Estima de sobra durante años, y esa reserva tapa la Seguridad en 0. Además, con el 1 de la fórmula cada cuenta llega a la mitad de su tope en un año y a 91 % en 10 años: después ya casi no distingue edades.
- Si no bajara de cero, multiplicaría el riesgo por 2 a 3 desde el primer año de edad hasta el final, sin crecer con la vejez.
- Límite: esas corridas usan las reglas anteriores. Las de hoy cambian los umbrales de los menores y la Seguridad, así que hay que repetir la cuenta.
- Recomienda no programarlo todavía: primero correr las reglas de hoy, repetir la estimación y revisar entonces el 1 de la fórmula, que es un número de años escondido.

**Comprobado por Claude en pruebas cortas del código, no son pilotos:**

- Con las reglas nuevas apagadas, la corrida es idéntica (740 días, una semilla).
- Dos corridas de 500 días, con KillSwitch apagado y encendido: en los 37 partos la dote es exactamente la de la regla. Nadie que no sea progenitor dio bajo su umbral. La lactancia nunca subió un umbral arriba del umbral del progenitor.
- Sin relleno, el mercado de Seguridad ya no se apaga: antes la última venta era el día 620 y ahora hay ventas hasta el día 1,824, en corridas de 1,825 días con una semilla. En ellas las personas de 12 años o más tienen de 13.7 a 18.1 unidades de Seguridad (mediana), cuando en la calibración casi todas tenían 0. Los menores de 12 siguen en 0. Con las reglas nuevas murieron 6 menores de 12 años en 5 años, y sin ellas ninguno: es una sola semilla, no prueba nada todavía. En todas las ventas revisadas, la mitad que se queda quien vende cumple la regla. La tecnología se queda en 1.

**Alimentación de los menores fundadores, leído en el código y medido en 40 corridas:** no tienen lactancia, porque solo empieza con un parto de la corrida. Son 17.75 por corrida en promedio (12 a 25). Reciben su dotación inicial, se les asigna un progenitor posible por edad y piden a la cascada: progenitor, hermanos, otros familiares, amigos y al final extraños junto con los parches. En el primer año reciben 38.6 unidades de Energía y extraen 36 (medianas). En las 40 corridas solo 1 murió por falta de Energía antes de los 12 años.

**Defecto por decidir (resuelto en la segunda vuelta, solo para los menores fundadores):** el umbral de quien empieza de niño no crece con su edad. Un fundador de 1 año empieza con un umbral de unas 2 unidades de Energía y puede llegar a adulto con un umbral mucho menor que las 25 de los demás. Lo mismo pasa con quien nace con 10. Claude recomienda que el umbral suba cada día en proporción a la edad hasta los 12 años.

✍ **Edgar, 26 dic: la reserva de la juventud**

*~~“No me parece tan mal que haya acumulación de reparación, porque entiendo que hay estudios que demuestran, por ejemplo, que el músculo generado en la juventud puede proteger de enfermedades cardiacas en la edad adulta: la generación de músculo puede entenderse como resultado de la reparación acumulada de energía y seguridad. […] La abundancia ya protege hoy, pero el desgaste/reparación tienen efecto sobre el futuro”.~~*

Ya está en la tesis, en el trabajo futuro, con dos fuentes.

#dote #umbral #transmutacion #cascada #desgaste

#### Al mediodía: terminó la etapa 1 de la calibración de la bianclada

**Terminó sola:** las 160 corridas de 30 años (ronda 57, pilotos 355 a 374, 8 semillas por combinación, 100 personas al inicio). Ninguna semilla se extinguió y ninguna corrida tuvo problemas. La hoja de pilotos ya las tiene.

**Medido por Claude.** El crecimiento del criterio se mide del final del año 1 al año 30. El de cada década se mide desde el día 1. Los dos son de la población total, en % al año.

| Combinación (pendiente b, constante de reproducción) | Crecimiento del criterio (% al año) | Años 0 a 10 | Años 10 a 20 | Años 20 a 30 | Población final por semilla (personas) | Distancia (7 medidas) | ¿Cumple? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Referencia** | 1 (Gurven y Kaplan 2007) | 1 | 1 | 1 | más de 100 | 0 |  |
| b 1, −7 | 0.82 | −1.87 | **1.61** | 2.95 | 90 a 228 | **0.57** | sí |
| b 2, −7 | **0.94** | −2.26 | 2.54 | 4.78 | 67 a 242 | 0.84 | sí |
| b 0.5, −7 | 0.65 | **0.48** | 0.16 | **1.29** | 79 a 220 | 0.58 | no |

**Lo que sí muestra:**

- La constante que daría 1 % de crecimiento al año queda cerca de −7 con las cuatro pendientes: −6.80 (b 0.5), −6.89 (b 1), −7.17 (b 1.5) y −7.12 (b 2). La provisional de la línea base bianclada es −6, que con b 1 da 2.53 % al año.
- Las dos que cumplen promedian una caída en la primera década con un crecimiento rápido en la tercera. Ninguna crece parejo.
- Con 8 semillas el margen es ancho. En b 1 y −7, el promedio de los 30 años va de cerca de 0 a 1.8 % al año (95 % de confianza).
- En ninguna de las 20 combinaciones muere antes del año más de 2.2 % de los nacidos. La referencia es 23.35 % (Siler, Gurven y Kaplan 2007). Mover b y la constante no corrige esa diferencia.

**Cómo lo lee Claude (yo no lo he revisado):** no hay ganadora. La etapa 2 sigue en espera, y esta calibración se repite cuando entren el desgaste, la dote al parto, los no renovables sin relleno y lo demás que apruebe. Sirve como punto de partida para la constante.

---

### 25 dic 2026: defectos vistos en la calibración de la bianclada

#### Más noche: reglas del desgaste, la dote, la cascada y el mercado

**Decidí, desgaste** (en diseño, sin programar, entra en la D de la muerte y en la de la reproducción):

- La carencia se mide contra el **umbral propio** de cada persona, no contra su banda de edad. No habrá variante relativa, ni con interruptor ni en el OFAT. Con promedios de la calibración (pendiente 1) y solo con Energía sale al revés de lo esperado: +0.4 al día de 1 a 12 años y −2.4 al día en los de 65 años o más. Por eso pregunté si convenía la banda.
- Razones, deducidas y sin probar: el desgaste responde a «¿me alcanza?», no a «¿tengo menos que mis pares?». Contra la banda, cerca de la mitad de cada edad se desgastaría y la otra mitad se repararía, y casi se borraría el efecto de la edad. La comparación con edades vecinas ya está en D y se contaría dos veces.
- El desgaste nunca baja de cero.
- Regla diaria por satisfactor: sobre el umbral, repara. Entre la tolerancia y el umbral, nada. Bajo la tolerancia, el primer día nada y desde el segundo día seguido desgasta. La tolerancia es 85 % del umbral en Energía, 70 % en Seguridad, 50 % en Social y 40 % en Estima. Los menores de 12 años usan los mismos porcentajes, solo para el desgaste.
- No se ortogonaliza ni se calculan residuos, salvo que sea indispensable.
- No importa que el desgaste no baje por sí solo la mortalidad de los adultos jóvenes. Lo que ocurra con ella por la dinámica de la población se mide.

**Decidí, umbral de los menores:** la lactancia deja de contar como regalo, porque es alimento que se consume. Acepté un piloto que lo compare contra lo vigente. Claude me lo presenta completo antes de correrlo.

**Decidí, dote al nacer:** el progenitor ya no aparta 10 unidades de Energía al concebir. En el parto entrega lo menor entre 10 unidades de Energía y su parte:

- KillSwitch apagado: lo que tiene sobre su umbral / (hijos + 1).
- KillSwitch encendido: todo lo que tiene / (hijos + 1).
- «Hijos» son los vivos y menores de 12 años, incluido el que nace.
- La meta de ahorro para concebir usa la misma cuenta: 10 unidades de Energía × (hijos vivos menores de 12 años ya nacidos + 2) sobre el umbral.
- Se prueba separado del desgaste, para saber qué causa cada cambio.

**Decidí, cascada de los menores de 12 años, para Energía y Seguridad:**

- Se mantiene completa aunque el progenitor viva.
- KillSwitch apagado: todos dan solo lo que tienen sobre su umbral.
- KillSwitch encendido: los únicos obligados son los progenitores, que dan también lo de abajo. Los demás dan solo lo que tienen sobre su umbral.
- Con cada nueva necesidad, el menor empieza otra vez por el progenitor.

**Decidí, calibración:** no renovables sin relleno y mercado de Seguridad que abre cuando se agotan todos.

**Verificado por Claude en el código:**

| Regla | ¿Ya funciona así? | Qué cambiaría |
| --- | --- | --- |
| Orden de la cascada | Sí: progenitor, hermanos, otros familiares, amigos y al final extraños, estos junto con los parches. Se elige el primer escalón donde alguien tiene algo que dar | Nada |
| Reinicio con cada necesidad | Sí. Mientras va en camino conserva a la persona elegida y, al recibir o si ya no puede darle, empieza otra vez por el progenitor | Nada |
| KillSwitch apagado, Energía y Seguridad | Sí: dan lo que tienen sobre su umbral, hasta lo que le falta al menor | Nada, las líneas base quedan igual |
| KillSwitch encendido | No: hoy todos dan también lo de abajo del umbral | Solo los progenitores darían lo de abajo |
| Dote | No: aparta 10 al concebir | Regla nueva |
| Hijos en la dote y en la meta de ahorro | No: cuentan todos los vivos, de cualquier edad | Solo los menores de 12 años |
| Mercado sin relleno | Sí: abre una vez, cuando todos los parches se agotaron, y ya no cierra | Nada. Claude se había equivocado al decir que no abriría |

**Medido por Claude, la sobra es enorme** (pendiente 1, personas de los años 10 a 30, contra el umbral mediano de su franja de edad): la Estima típica de 18 a 30 años es unas 40 veces su umbral de 8 unidades. Si esa sobra repara sin tope, aunque solo cuente la décima parte, desde los 5 años el promedio de cada edad se repara en vez de desgastarse. Limitando la sobra de cada satisfactor a 1 por día y contando la décima parte, el desgaste avanza de 0.23 a 0.32 por día a cualquier edad. Casi todo viene de la Seguridad en 0, así que funciona casi como un reloj de edad. **Me falta aceptar ese tope (resuelto el 26 dic: máximo de 1 por satisfactor y día, sin la décima parte).**

**Medido por Claude, partos** (110 corridas de la calibración, 29,085 partos):

- Con la regla nueva y el ahorro actual, 13.2 % de los recién nacidos recibiría menos de 10 unidades de Energía, 6.4 % menos de 5 y 1.3 % nada. Con KillSwitch encendido, 2.4 % recibiría menos de 10. Es un cálculo sobre corridas ya hechas, no un piloto.
- Partos desde los 45 años: 18.1 % (mediana entre corridas, de 9.0 a 34.3 %).

**Medido por Claude, hijos y muerte** (mismas corridas, hijos vivos en la foto anual, muertes en el año siguiente, personas de 30 a 45 años, todas las corridas juntas):

| Hijos vivos | Mueren por sorteo, % anual | Mueren por falta de Energía, % anual | Total, % anual |
| --- | --- | --- | --- |
| 0 | 8.08 | 0.09 | 8.17 |
| 1 a 2 | 4.06 | 0.99 | 5.05 |
| 3 o más | 0.55 | 5.13 | 5.68 |

- Con más hijos hay menos muertes por sorteo y más por hambre. Comparando dentro de cada corrida, quienes tienen 3 o más hijos mueren menos en total que quienes no tienen en 37 de 55 corridas.
- Quien tiene más hijos tiene más Social y mucha más Estima (mediana de 17 unidades de Estima sin hijos y 584 con 5 o más). La Energía no baja: 74 contra 106 unidades.
- No prueba que los hijos protejan. Para tener hijos hace falta que sobre Energía, así que pudieron estar mejor desde antes.
- En el código, el parto da Estima: 10 unidades por el número de hijos nacidos (10 el primero, 20 el segundo, 30 el tercero). No da Social. Lo que el menor pide a la cascada y la lactancia no dan Social ni Estima. Los regalos que hace quien busca Social o Estima sí dan ambas.

**Registros nuevos en el simulador:** los cuatro términos contra el umbral propio van por separado al morir, y una vez al año se guardan todos los términos de la fórmula de cada persona viva, con sus cuatro umbrales y sus hijos. Las corridas en curso no los tienen.

**Prueba corta del código, sin relleno** (bianclada, una semilla, 740 días, no es un piloto):

- Los no renovables se agotan y el mercado abre el día 122. Hay 804 ventas, con 5,295 unidades de Seguridad, a unas 1.5 unidades de Energía por unidad de Seguridad. El 96 % de esa Seguridad es transmutada.
- La última venta es el día 620. Después casi nadie tiene Seguridad sobre su umbral, que es el requisito para vender. A los dos años, 81 de 84 personas de 12 años o más tienen 0 de Seguridad.
- **Fuga encontrada:** cuando alguien muere sin herederos, su Seguridad vuelve a un parche agotado, que ya está marcado con nivel 1. Quien la extrae sube a tecnología 2 y la contagia: al final la tecnología promedio es 1.5, cuando debía quedarse en 1. Claude recomienda corregirlo antes de calibrar.

**Comprobado por Claude, registros nuevos:** en 740 días y una semilla, la corrida queda idéntica. Solo cambian las columnas y el archivo que se agregaron.

#### Por la noche: desgaste, enfermedad y calibración sin relleno

**Conclusión:** con la construcción actual del motor de la bianclada, ningún par probado de pendiente (0.5 a 2) y constante de reproducción (−8 a −4) acerca a la vez el crecimiento y la mortalidad por edad a la referencia (94 de 160 corridas). Falta un mecanismo, no un mejor número.

**Decidí:**

- La etapa 2 de la calibración espera.
- No se imponen curvas de mortalidad por edad, ni la de Siler ni otras parecidas.
- Se diseña un término de **desgaste** dentro de D, sin acotarlo a ±1 y con exploración de valores amplios. También entra en la D de la reproducción. Después de incluirlo se vuelve a calibrar.
- La carencia de cada día es lo que falta o sobra respecto del umbral, entre el umbral. Si sobra, es negativa y de ahí sale la reparación.
- Los fundadores empiezan con algo de desgaste según su edad, con dispersión entre ellos. Es factor del OFAT.
- La enfermedad y la inmunidad quedan como línea de trabajo futuro.
- La reproducción es asexual porque la sexual implicaría definir reglas de relaciones de pareja. Queda fuera del alcance. No hay manera de aislar un valor de reproducción asexual desde las referencias, que son de reproducción sexual.
- Lo que se implemente en la bianclada pasa después a la monoanclada y a la rama sin motor de muerte.

**Propuse, por discutir:** calibrar con los no renovables sin relleno, sin precios crecientes y sin mercado de Seguridad. Sospecho que la linealidad que espero solo se da cuando los recursos son estables, y eso incluye el agotamiento de uno.

**Para recordar (antes de trabajar con Claude):** reduje la cantidad de recursos para apreciar la dinámica más rápido. Esperaba una extinción por el agotamiento de los no renovables. Con las eras sucede lo mismo, solo prolongo la agonía para que emerja el mercado de Seguridad. La Seguridad en cero no es un defecto.

**Medido por Claude, recursos altos** (ronda 49, 4 semillas, año 10, personas de 12 años o más, promedio entre semillas de la mediana, en orden 159 sin motor de muerte / 166 monoanclada / 170 bianclada):

| Unidades de Seguridad en los parches | Seguridad por persona, unidades | Energía por persona, unidades |
| --- | --- | --- |
| 1,000 | 0 / 0 / 0 | 20.8 / 37.3 / 38.8 |
| 1,540,000 | 12.7 / 18.2 / 16.6 | 23.0 / 45.0 / 41.3 |

**Medido por Claude, términos de la fórmula de muerte** (106 corridas, muertes de personas de 12 años o más desde el día 365, correlación de Spearman, mediana entre corridas):

- Riesgo por hijos con protección de la familia: 0.72. De 30 a 65 años, 0.97. Un hijo suma riesgo y también protección, y casi se cancelan.
- Riesgo por hijos con amigos: 0.74. Amigos con Seguridad: −0.64.
- Energía con Seguridad −0.16, con Social −0.17 y con Estima −0.34. La cadena «poca Energía, luego poca Seguridad, Social y Estima» no aparece entre quienes murieron.
- La suma de los cuatro términos contra el umbral propio se relaciona con Social (0.56) y Estima (0.55), y casi nada con Energía (0.07).
- Límite: solo se registran términos de quienes mueren, no de los vivos, y los cuatro del umbral propio vienen sumados.

**Corrección de Claude:** la comparación con los pares sí nota una escasez general, porque promedia tres referencias y una son los fundadores. Al morir, el término de Seguridad vale −0.55 en promedio aunque casi todos estén en cero.

**Medido por Claude, umbral de los menores:** en 106 corridas, el 80 % de la Energía que sube umbrales llega por la lactancia y el 20 % por la dote. La lactancia pasa 42.7 unidades de Energía por hijo en promedio, con mediana de 23.9 y un máximo de 686.

**Arreglado por Claude, sin efecto en la dinámica** (380 días, una semilla, todo idéntico salvo lo corregido): dos registros guardaban D sin los términos del umbral propio, el factor tecnológico final salía siempre en 1.0, había columnas repetidas y la etiqueta de fecundidad decía «por mujer» cuando es por persona.

**Enfermedad, línea futura (mi idea y las propuestas de Claude):** la enfermedad impacta la manera de obtener los satisfactores y así cambia la probabilidad de morir. Se contagia en encuentros e intercambios, como la tecnología. El enfermo gasta más Energía y extrae menos. Se recupera antes quien tiene más reservas y menos desgaste, y le queda inmunidad, que puede perderse. La mortalidad y el número de contagios se miden, no se ponen. Quedan por definir el inicio, la duración, la probabilidad de contagio y cómo se reintroduce. La mortalidad del primer año queda como limitación declarada en la tesis.

✍ **Edgar, 25 dic: por qué hay tan pocos recursos** (tachado: ya está en la tesis, en la descripción de los recursos no renovables)

*~~“decidí reducir la cantidad de recursos para poder apreciar la dinámica más rápidamente, pues en términos generales esperaba que hubiera una extinción por el agotamiento de los recursos no renovables. Con las eras y demás esta sucediendo lo mismo, solo estoy ‘prolongando la agonía’ para que emerja el mercado de seguridad”.~~*

✍ **Edgar, 25 dic: la enfermedad como mecanismo** (tachado: ya está en la tesis, en el trabajo futuro)

*~~“también podría ser que la enfermedad impacte los mecanismos de obtención de los satisfactores de los agentes de modo que se afecten sus probabilidades de morir, habría que definir también los periodos de activación y término de la enfermedad y los mecanismos de contagio (como con la tecnología)”.~~*

#### Por la tarde: defectos vistos en las 94 corridas terminadas

**Lo que pedí:** revisar el código y los resultados parciales de la calibración de la bianclada (ronda 57, 94 de 160 corridas de 30 años) para encontrar defectos que no se hubieran visto antes. Claude no cambió nada del simulador.

**Medido por Claude:**

- **Mortalidad por edad.** Con pendiente 1, muere al año el 1.0 % de los menores de un año, el 6.2 % de quienes tienen de 18 a 30 años y el 4.3 % de los mayores de 65. La referencia de Siler es 23.3 %, 1.4 % y 23.3 %. Las cuatro pendientes dan la misma forma.
- **El crecimiento promedio esconde un tope.** De 38 corridas que pasaron de 250 personas vivas, la mitad tuvo 54 o más muertes por falta de Energía. En las 25 que nunca llegaron a 150 personas la mediana es 0. Con pendiente 2 y constante de reproducción −5, el crecimiento anual es 0.93 % del año 1 al 10, 1.99 % del 10 al 20 y 0.30 % del 20 al 30 (4 semillas).
- **La constante de reproducción no controla el crecimiento con pendiente 2.** Con −4, −5, −6, −7 y −8, el crecimiento anual es 1.08, 1.08, 1.59, 1.41 y 1.17 % (4 semillas cada una).
- **Umbral de Energía de los menores.** En los años 25 a 30, con pendiente 1, el umbral promedio es de 92 a 94 unidades de Energía entre 1 y 12 años, 86 entre 12 y 18, y 20 desde los 30 años.
- **Partos.** El 16 % ocurre antes de los 15 años y el 17 % desde los 45. Quienes nacieron en la corrida tienen su primer hijo a los 13.9 años (mediana, solo entre quienes tuvieron hijos). La referencia es 19.7.
- **Seguridad.** El 99 % de las personas de 12 años o más tiene menos de 0.05 unidades de Seguridad desde el año 10. El 89 % de los partos entrega una dote de Seguridad de cero.
- **Tecnología.** Solo del 0.7 al 2.6 % de las extracciones de renovables usa tecnología mayor que 1.

**Leído en el código:** la fórmula de muerte no usa la edad y compara a cada persona con otras de edades vecinas. Corregido por la noche: la Energía que el menor pide y recibe NO sube su umbral. Lo suben la dote al nacer (10 unidades de Energía), la lactancia y los regalos de quien busca Social o Estima. La fórmula de reproducción pesa igual todas las edades de 12 a 55 años.

**Deducido, sin probar:** ni la pendiente ni la constante de reproducción pueden corregir la mortalidad por edad. La relación entre población y falta de Energía es una asociación, no una prueba de causa.

**Por decidir yo:** nada de este punto. Ya decidí que la etapa 2 de la calibración espera.

#ronda57 #calibracion #mortalidad #umbral #tecnologia

---

### 24 dic 2026: base de equilibrio, intercambios de 10 y caso curioso

#### Decisión: la era es un nivel de agotamiento, y la tesis queda al día

Estuve de acuerdo en presentar la era como un *nivel de agotamiento* del recurso y no como una época histórica, y pedí actualizar la tesis con lo más reciente.

**Qué cambió en la tesis (Claude):**

- **Capítulo 4, párrafo nuevo sobre la era.** La era 3 de un parche significa que ese parche se agotó tres veces. Wilkinson respalda que costo y tecnología suban juntos, con sus tres diferencias. Pérez y Herfindahl (según Gaffney) quedan como contraste.
- **Capítulo 4, párrafo nuevo sobre los precios reales.** Jacks (2013) y Schwerhoff y Stuermer (2019) no coinciden, y ninguno apoya un aumento exponencial sostenido. La base e se declara como supuesto.
- **Tamaño del escalón.** Se agregó el contraste con Krausmann: ×4.3 con tres regímenes, contra ×2.58 con las seis etapas de Cook.
- **Escenarios del OFAT nuevo.** La lista de la tesis no coincidía con el lanzador. Ahora son las 28 configuraciones del programa, 2,688 corridas. Salieron de la lista siete contrastes que el lanzador no incluye: hacinamiento sin penalización, vecindades de 4 y 24 celdas, extracción por bloque, extracción individual, vendedor por distancia, sin regalos a menores o sin herencia, e infecundidad de 581 y 810 días.
- **Parámetros y limitaciones.** Se anotó que el rendimiento en línea recta está confirmado y que los precios reales a veces bajan.

**Archivos guardados en `docs/literatura`:** Wilkinson1973.pdf, Perez2004.pdf (edición en español del libro de 2002) y Gaffney1967.pdf (solo introducción y conclusión del editor). Krausmann2011.pdf ya estaba y es idéntico. No van a git, por derechos de autor.

**Decidí: la infecundidad después del parto no entra al OFAT.** Vale 694 días en todas las configuraciones. Los 581 días (Ache) y los 810 (Hiwi) se mencionan en la tesis solo como rango observado. De paso se corrigió el cuadro de parámetros, que decía «calibrada en pilotos»: los 694 días salen de la literatura, (41.3 − 18.5) meses × 30.44 días.

#### Lectura de los libros sobre las eras: Wilkinson, Pérez, Krausmann y Gaffney

Le pasé a Claude cuatro archivos. **La conclusión se mantiene: ninguno clasifica las eras como yo.** Wilkinson es el antecedente más cercano, y dos renglones de la tabla anterior se corrigen.

| Obra | Qué se leyó | Qué dice sobre las eras | Efecto en mi modelo |
| --- | --- | --- | --- |
| Wilkinson (1973) | Capítulos 1, 5 y 6, posfacio y pp. 189 a 194 | La población rebasa sus recursos, pasa a otros más abundantes y más difíciles de usar, y la tecnología cambia con ellos (pp. 4, 99 a 105 y 109) | Apoya que el costo y la tecnología suban juntos |
| Pérez (2002, edición en español de 2004) | Capítulo 2 en parte y páginas sobre el agotamiento | Cinco revoluciones, con inicio en 1771, 1829, 1875, 1908 y 1971 (p. 35). Se agota el potencial de la tecnología, no un recurso (p. 57) | Apoya la tecnología por escalones, no el precio que sube: cada revolución suele traer un insumo barato (p. 32) |
| Krausmann (2011) | Es el mismo archivo ya guardado | Tres regímenes según su fuente de energía | Sin cambio |
| Gaffney, editor (1967) | Introducción, pp. 7 a 9 | El archivo solo trae la introducción y la conclusión del editor. No incluye el capítulo de Herfindahl | Corrige lo dicho de Herfindahl |

**Tres diferencias entre Wilkinson y mi modelo.**

- **Causa.** En Wilkinson el motor es el crecimiento de la población. En mi modelo la era de un parche sube cuando ese parche se agota.
- **Recurso.** En su caso principal, la Revolución industrial inglesa, escasean la tierra y la leña, que son renovables, y se sustituyen con carbón, que no lo es. En mi modelo se agota el no renovable.
- **Tamaño.** No da un factor por era. Dice que el trabajo total no puede crecer sin límite (p. 102).

**Un dato de precio.** Hacia 1630 la leña inglesa costaba unas 2.5 veces más, en relación con los demás precios, que a fines del siglo XV y principios del XVI (pp. 114 y 115). Se parece a e, pero es un solo caso, de un recurso renovable y sin cambio de era. No sirve como prueba de la base e.

**Corrección sobre Herfindahl.** Según el editor, Herfindahl sostiene que primero se usan los mejores depósitos, pero no espera materias primas más caras: las mejoras técnicas abaratan los minerales pobres. Sirve como contraste, no como apoyo del precio que sube.

**Propuesta de Claude para la tesis:** un párrafo que llame a la era *nivel de agotamiento*, cite a Wilkinson por el mecanismo con sus diferencias, a Cook por el tamaño del escalón y a Pérez y Herfindahl como contraste. Lo aprobé el mismo día.

#### ¿Alguien ha clasificado las eras como yo?

Pregunté: *“Hay algún estudio o texto serio que clasifique las eras como lo he hecho?”*

**Respuesta de Claude.** No encontró ninguno igual. En mi modelo la era de un parche sube cuando se agota y se rellena, y con ella suben juntos el precio de la Seguridad y la tecnología. Cada pieza sí tiene antecedentes por separado:

| Autor | Cómo separa las eras | En qué se parece | En qué difiere | Qué se leyó |
| --- | --- | --- | --- | --- |
| Wilkinson (1973), *Poverty and Progress* | Una sociedad agota un recurso y tiene que pasar a otro | El agotamiento dispara el cambio, y lo nuevo exige más trabajo | No numera eras ni da un factor de precio | Primero una reseña, después capítulos del libro (ver abajo) |
| Cook (1971) | Seis etapas según la energía que usa una persona al día | Etapas en escalera, ×2.58 en promedio | Mide consumo, no precio | Completo |
| Krausmann (2011) | Tres regímenes según su fuente de energía | Cada régimen usa varias veces más energía por persona | Son tres, y los define la fuente y no el agotamiento | Introducción y Tabla 2 |
| Herfindahl (1967) | Primero se extraen los depósitos baratos y después los caros | El orden de extracción, del mejor depósito al peor. No espera que el precio suba (corregido tras leer a Gaffney) | No habla de eras históricas | Citado por otros |
| Pérez (2002) | Cinco revoluciones tecnológicas desde la industrial | Eras definidas por la tecnología | Solo la época industrial | Resúmenes |

**Cuidado con la base e.** El factor entre eras depende de en cuántas se divida la historia. Con las seis etapas de Cook es 2.58. Con los tres regímenes de Krausmann (10 a 20, 40 a 70 y 150 a 400 gigajulios por persona al año) es cerca de 4.3, calculado con los puntos medios. La base e corresponde a una división como la de Cook.

**Propuesta de Claude para la tesis:** llamar a la era un *nivel de agotamiento* y no una época histórica, y citar a Wilkinson por el mecanismo y a Cook por el tamaño del escalón.

#### Decisión: el rendimiento de los renovables se queda en línea recta

Claude me preguntó si dejaba el rendimiento de los renovables en línea recta (era + 1) o lo pasaba a exponencial. Respondí *“Sí”*, y Claude lo tomó como un sí a su recomendación: dejarlo en línea recta. Las líneas base no cambian y la calibración sigue siendo válida.

#### Estudios serios sobre el precio de renovables y no renovables

Pregunté: *“Hay algún estudio o texto que evalúe de forma sería el precio de renovables y no renovables?”*

**Respuesta de Claude.** Sí. Todos usan precios sin inflación:

| Estudio | Qué compara | Qué encuentra | Qué se leyó |
| --- | --- | --- | --- |
| Jacks (2013) | 30 productos cultivados y del subsuelo, 1850 a 2012 | Los cultivados tienden a bajar y los del subsuelo a subir | Tabla 2 y partes del texto |
| Barnett y Morse (1963), *Scarcity and Growth* | Agrícolas, minerales y forestales en Estados Unidos, 1870 a 1957 | En general no se volvieron más escasos. La madera es la excepción | Citado por otros |
| Schwerhoff y Stuermer (2019) | 65 no renovables, 1700 a 2018 | Casi todos sin tendencia, aunque se extrae mucho más | Resumen y sección de precios |
| Harvey y otros (2010) | 25 productos primarios, siglos XVII a XXI | 11 bajan en todo o parte del periodo | Solo el resumen |
| Krautkraemer (1998) | Revisión de estudios, sobre todo no renovables | Fluctuaciones sin aumento sostenido | Pp. 2065-2067 y 2089-2096 |

**Dónde no coinciden.** Jacks compara el precio inicial con el final. Schwerhoff y Stuermer prueban si el crecimiento medio es distinto de cero. Un precio que sube a saltos puede terminar más alto y aun así no mostrar una tendencia clara.

**Consecuencia para la tesis.** Ninguno apoya un precio exponencial sostenido para todos los no renovables. La base e del modelo se declara como supuesto.

#### Calibración automática de la bianclada

Pedí: *“necesito que el procedimiento esté en la tesis, el proceso debe ser automático en el simulador, cómo una opción del mismo. El simulador o el Analytics deben mostrar una tabla resumen de los resultados”*

- **Simulador:** al empezar pregunta si quiero correr simulaciones, calibrar la bianclada o ver la tabla. La calibración corre sola las dos etapas, amplía los valores si hace falta y elige. No cambia la línea base sin mi aprobación.
- **Analytics:** calcula y muestra la tabla, con las referencias en el primer renglón y una combinación por renglón.
- **Tesis:** el Capítulo 4 lo resume y el apéndice da los pasos, las ecuaciones, las siete medidas y los límites.
- **Criterio agregado:** una combinación con alguna semilla extinta no puede ganar. Se fijó antes de que terminara la primera corrida.
- **Límite que se declara:** en la bianclada, las siete medidas que ayudan a elegir ya no sirven para validar el modelo. En las otras dos ramas sí.

#### ¿Cómo han subido los precios de los no renovables?

Pregunté: *“El precio exponencial tampoco se ha observado, cómo han subido?”*

**Respuesta de Claude, con una corrección a lo que me había dicho.** Krautkraemer (1998) no encontró un aumento sostenido, pero sus datos terminan a mediados de los noventa. Jacks (2013) llega a 2012 y sí encuentra que varios suben, sobre todo el petróleo. Suben a saltos y con ciclos de décadas, no a un ritmo fijo. Cambio del precio, descontada la inflación:

| Producto | De 1900 a 2012 | De 1950 a 2012 |
| --- | --- | --- |
| Petróleo | +614 % | +356 % |
| Oro | +186 % | +325 % |
| Mineral de hierro | +40 % | +98 % |
| Gas natural | +29 % | +293 % |
| Cobre | −18 % | +84 % |
| Plomo | −22 % | −24 % |
| Aluminio | −90 % | −43 % |
| Trigo (renovable) | −70 % | −72 % |
| Arroz (renovable) | −72 % | −56 % |
| Maíz (renovable) | −41 % | −56 % |

- **De los 16 no renovables de su tabla, 9 subieron desde 1900 y 7 bajaron.**
- **El petróleo se multiplicó por 7.1 en 112 años.** Equivale a 1.8 % al año (calculado), pero con altibajos: cayó de 1860 a 1890, osciló sin subir entre 1920 y 1970 y se disparó en los setenta y en los 2000.
- **Los cereales bajaron.** La tecnología de los renovables le ganó a la demanda, aunque las cosechas crecieron en línea recta.

**Cuidado:** el precio del modelo crece por era, no por año. Estos datos no confirman ni descartan la base e. Lo que apoyan es que lo que sale del suelo tiende a encarecerse frente a lo que se cultiva.

**Fuente leída:** Jacks (2013), “From Boom to Bust”, documento de trabajo de la Universidad Nacional Australiana, Tabla 2, p. 31. El PDF está en `docs/literatura`.

#### ¿Puede el rendimiento de los renovables crecer a la par del precio de los no renovables?

Pregunté: *“Tendría sentido y sustento en la literatura que el rendimiento de los renovables crezca a la par del precio de los no renovables, exponencialmente?”*

**Respuesta de Claude:** como supuesto teórico tiene sentido. Como descripción de lo observado tiene sustento parcial, y «a la par» es justo el caso que no da equilibrio en este modelo.

**A favor**

- **Teoría económica.** Con un recurso que se agota, una economía puede sostener su consumo si el progreso técnico, dividido entre el crecimiento de la población, es al menos igual a la parte del producto que se paga al recurso (Stiglitz 1974, según Krautkraemer 1998, pp. 2091 y 2092). La idea es la misma que la del paso 12: la tecnología tiene que ganarle a la escasez.
- **Energía por persona.** Las etapas de Cook (1971) crecen ×2.58 en promedio. En las cuatro primeras, anteriores al uso masivo del carbón, crecen ×2.35 (calculado).
- **Tecnología solar.** El costo de los módulos solares bajó cerca de 10 % al año desde 1980 (Farmer y Lafond, prepublicación arXiv 1502.05274, p. 2). Es el costo por watt de capacidad, no la energía que da cada unidad de sol.

**En contra**

- **Cosechas.** El rendimiento histórico de los cereales creció en línea recta y no a tasa compuesta. Ya hay estancamiento en zonas con 31 % de la producción mundial de arroz, trigo y maíz (Grassini, Eskridge y Cassman 2013; solo se leyó el resumen). Apoya más a T = τ + 1.
- **Límite físico.** La cantidad de sustituto renovable que se puede obtener por periodo tiene un tope (Krautkraemer 1998, p. 2093).
- **Precio de los no renovables.** Krautkraemer (1998, p. 2066) no encontró un aumento sostenido en 125 años. Con datos hasta 2012, Jacks (2013) sí lo encuentra en algunos, sobre todo el petróleo, pero a saltos (detalle más arriba, en este mismo día). El precio exponencial del modelo es un supuesto y así se declara en la tesis.

**Lo que pasaría en el modelo**

- Si los dos crecen igual, 1 unidad de Seguridad cuesta siempre 1 unidad de renovable. Desaparece el encarecimiento que quise representar el 20 de diciembre, cuando separé el ritmo del costo y el de la tecnología.
- Aun así no hay equilibrio permanente, porque el cobro de la tecnología sigue subiendo. La cuenta da que falla en la era 25 y en los pilotos 331 a 333 ocurrió entre la 8 y la 11.
- Usar a Cook para la base del precio y también para la del rendimiento sería apoyar dos supuestos en un mismo dato.

**Decidido el 24 de diciembre, como recomendó Claude:** conservar T = τ + 1 en las líneas base y presentar el rendimiento exponencial en la sección del equilibrio, como el caso teórico en que la tecnología le gana a la escasez.

**Fuentes leídas:** Krautkraemer (1998), páginas 2065 a 2067 y 2089 a 2096. Farmer y Lafond, páginas 1 a 4. Ambos PDF están en `docs/literatura`. A Stiglitz (1974) no se le ha leído directamente.

#### Deducción del equilibrio, paso a paso (para estudiarla)

Pedí esta versión detallada para estudiar la deducción antes de decidir si se corren experimentos. La hizo Claude. Todo lo de esta parte es cuenta, no simulación, salvo donde dice «medido».

**La pregunta.** El precio de la Seguridad sube en cada era y el rendimiento de la tecnología también. ¿Con qué base del precio alcanza la Energía para seguir pagando la Seguridad?

**Paso 1. Los símbolos**

| Símbolo | Qué es | Unidad | Valor | De dónde sale |
| --- | --- | --- | --- | --- |
| τ | Era | número de era | 0, 1, 2… | variable |
| b | Base del precio de la Seguridad | sin unidad | e = 2.718 en las líneas base | lo que se busca |
| b^τ | Precio de la Seguridad | unidades de Energía por 1 unidad de Seguridad | 1, 2.7, 7.4, 20.1… | regla del modelo |
| y(τ) | Rendimiento de la tecnología | unidades de Energía por 1 unidad de renovable | τ + 1 | regla del modelo |
| G | Renovable que se repone al día en todo el terreno, como máximo | unidades de renovable al día | 90 | 90 parches por 1 unidad al día cada uno |
| N | Personas vivas | personas | 100 | población inicial |
| m | Metabolismo | unidades de Energía al día por persona | 0.16 | medido, promedio redondeado del primer año |
| v | Caminar | unidades de Energía al día por persona | 0.14 | medido, promedio redondeado del primer año |
| s | Consumo de Seguridad | unidades de Seguridad al día por persona | 0.128 | 0.8 × m, por la proporción 5:4 entre Energía y Seguridad |
| f | Extracciones de Energía | extracciones al día por persona | 0.2 | medido, promedio redondeado del primer año |

**Paso 2. La Energía que entra.** Se reponen G unidades de renovable al día y se reparten entre N personas. Cada unidad rinde y(τ) unidades de Energía. A cada persona le tocan al día:

entra = y(τ) × G ÷ N = (τ + 1) × 0.9 unidades de Energía

**Paso 3. La Energía que sobra.** De ahí se paga el metabolismo y la caminata:

sobra = (τ + 1) × G ÷ N − m − v = (τ + 1) × 0.9 − 0.30 unidades de Energía al día por persona

**Paso 4. La Seguridad que hay que reponer.** Una persona gasta Seguridad en dos cosas: su consumo diario, s, y el uso de la tecnología. Cada extracción de Energía cobra (T − 1) × m = τ × m unidades de Seguridad, porque T = τ + 1. Con f extracciones al día:

gasta = s + τ × m × f = 0.128 + 0.032 × τ unidades de Seguridad al día por persona

Aquí está el punto importante: **la tecnología rinde más en cada era, pero también cuesta más Seguridad en cada era.**

**Paso 5. La condición de equilibrio.** Reponer esa Seguridad cuesta su cantidad por su precio. Hay equilibrio si la Energía que sobra alcanza:

**(τ + 1) × G ÷ N − m − v ≥ b^τ × (s + τ × m × f)**

**Paso 6. Dos ejemplos con base e**

| Cuenta por persona y día | Era 2 | Era 3 |
| --- | --- | --- |
| Energía que sobra (unidades de Energía) | 3 × 0.9 − 0.30 = 2.40 | 4 × 0.9 − 0.30 = 3.30 |
| Seguridad que gasta (unidades de Seguridad) | 0.128 + 0.064 = 0.192 | 0.128 + 0.096 = 0.224 |
| Precio (unidades de Energía por 1 de Seguridad) | e² = 7.39 | e³ = 20.09 |
| Costo de reponerla (unidades de Energía) | 0.192 × 7.39 = 1.42 | 0.224 × 20.09 = 4.50 |
| Resultado | alcanza, sobran 0.98 | no alcanza, faltan 1.20 |

Con base e la última era que se sostiene es la 2.

**Paso 7. El precio máximo que se puede pagar.** Se despeja el precio en la condición del paso 5, dividiendo entre la Seguridad que se gasta:

P\*(τ) = [(τ + 1) × G ÷ N − m − v] ÷ (s + τ × m × f)

La era τ se sostiene si b^τ ≤ P\*(τ).

**Paso 8. La base máxima para llegar a una era.** Se saca la raíz τ en los dos lados:

b\*(τ) = P\*(τ)^(1/τ)

| Era τ | Energía que sobra (unidades al día por persona) | Seguridad que gasta (unidades al día por persona) | Precio máximo P\* (unidades de Energía por 1 de Seguridad) | Base máxima b\* | Precio con base e | Precio con base de Fibonacci (1.618) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | 0.160 | 9.4 | 9.38 | 2.7 | 1.6 |
| 2 | 2.4 | 0.192 | 12.5 | 3.54 | 7.4 | 2.6 |
| 3 | 3.3 | 0.224 | 14.7 | 2.45 | **20.1, no alcanza** | 4.2 |
| 4 | 4.2 | 0.256 | 16.4 | 2.01 | 54.6 | 6.9 |
| 5 | 5.1 | 0.288 | 17.7 | 1.78 | 148 | 11.1 |
| 6 | 6.0 | 0.320 | 18.8 | 1.63 | 403 | 17.9 |
| 7 | 6.9 | 0.352 | 19.6 | 1.53 | 1,097 | **29.0, no alcanza** |
| 10 | 9.6 | 0.448 | 21.4 | 1.36 | 22,026 | 123 |
| 20 | 18.6 | 0.768 | 24.2 | 1.17 | 4.9 × 10^8 | 15,127 |
| 46 | 42.0 | 1.600 | 26.3 | 1.07 | 9.5 × 10^19 | 4.1 × 10^9 |

Con base 10 no alcanza ni en la era 1, porque 10 es mayor que 9.4.

**Paso 9. Por qué el precio máximo tiene un techo.** Cuando τ es muy grande, m, v y s pesan cada vez menos. Arriba queda τ × G ÷ N y abajo τ × m × f. La τ se cancela:

límite de P\* = (G ÷ N) ÷ (m × f) = 0.9 ÷ 0.032 = 28.1 unidades de Energía por 1 unidad de Seguridad

El techo existe porque el cobro de la tecnología crece al mismo ritmo que su rendimiento, los dos en línea recta con τ.

**Paso 10. Por qué no hay una base única para siempre.** Si b es mayor que 1, b^τ crece sin límite y tarde o temprano pasa de 28.1. Entonces toda base mayor que 1 falla en alguna era. La base máxima baja hacia 1 conforme se piden más eras. Con b = 1 el precio sería siempre 1 y no habría escasez creciente.

**Paso 11. Mi idea original: precio igual al rendimiento.** Hay dos maneras de igualarlos:

- **Dejar el rendimiento en τ + 1 y buscar la base.** Se pide b^τ = τ + 1, así que b = (τ + 1)^(1/τ). Vale 2 en la era 1, 1.73 en la 2, 1.59 en la 3, 1.50 en la 4, 1.27 en la 10 y 1.16 en la 20. Cambia en cada era, así que no es una base. En la práctica equivale a que el precio sea τ + 1 en lugar de b^τ. Ese precio tampoco se sostiene siempre, porque pasa del techo de 28.1.
- **Dejar el precio en b^τ y hacer que el rendimiento también sea b^τ** (los pilotos 331 a 333, rendimiento igual al precio). Al dividir la condición entre b^τ queda G ÷ N − (m + v) ÷ b^τ ≥ s + τ × m × f. El lado izquierdo nunca pasa de 0.9 y el derecho sube 0.032 en cada era. Con base e falla en la era 25.

**Paso 12. Cómo sí se alcanza un equilibrio permanente.** Sea el rendimiento ρ^τ, con ρ como base del rendimiento. La condición es:

ρ^τ × G ÷ N − m − v ≥ b^τ × (s + τ × m × f)

Al dividir entre b^τ aparece (ρ ÷ b)^τ. Si ρ es mayor que b, ese cociente crece de forma exponencial y le gana al cobro de la tecnología, que crece en línea recta. **El rendimiento tiene que crecer más rápido que el precio.** Con los valores del paso 1, basta con que ρ sea 1.4 % mayor que b para que alcance en todas las eras (calculado hasta la 599). Con ρ solo 1 % mayor que b no alcanza entre las eras 37 y 198, y después vuelve a alcanzar.

Hay otras tres maneras de llegar a un equilibrio, y cada una cambia una regla del modelo:

- **Que el precio deje de subir** en un valor que ya se pueda pagar en esa era (columna P\* del paso 8), siempre menor que 28.1 unidades de Energía por 1 de Seguridad.
- **Que el cobro de la tecnología no crezca con la era.** Con rendimiento τ + 1 esto quita el techo, pero el precio exponencial de todos modos rebasa a un rendimiento en línea recta. Solo aplaza la caída.
- **Que la población baje** conforme sube la era, para que a cada persona le toque más renovable. También solo aplaza la caída si el precio sigue subiendo.

**Paso 13. Qué tanto dependen las cifras de los valores.** Se cambió un valor a la vez y se dejaron los demás igual. La base máxima es la que permite llegar a la era 5 (con los valores del paso 1 es 1.78):

| Valor que cambia | Base máxima con la mitad | Base máxima con el doble | Era en que deja de alcanzar con base e: mitad → doble (con los valores del paso 1 es la 3) |
| --- | --- | --- | --- |
| G, renovable que se repone al día | 1.53 | 2.05 | 2 → 4 |
| N, personas vivas | 2.05 | 1.53 | 4 → 2 |
| m, metabolismo | 1.90 | 1.62 | 3 → 3 |
| v, caminar | 1.78 | 1.77 | 3 → 3 |
| s, consumo de Seguridad | 1.87 | 1.65 | 4 → 3 |
| f, extracciones de Energía | 1.90 | 1.63 | 3 → 3 |

Lo que más pesa es el renovable que le toca a cada persona, G ÷ N. Aun así, duplicarlo o partirlo a la mitad mueve la caída una sola era.

**Paso 14. Lo que la cuenta supone y el modelo no cumple**

- **Población fija de 100 personas.** En el modelo cambia, y además depende de cuánta Energía hay.
- **Reparto parejo.** Todos reciben el mismo renovable y usan la misma tecnología. En el modelo hay quien va varias eras atrás.
- **Todo el renovable se aprovecha.** G es el máximo. Un parche lleno no repone nada, así que la cantidad real es menor.
- **La Energía solo se gasta en metabolismo, caminar y Seguridad.** Se dejaron fuera los partos, la Energía regalada a los menores y lo que cada quien guarda.
- **No hay compraventa.** Comprarle Seguridad a otra persona no crea Seguridad nueva, solo la cambia de manos.
- **m, v y f no cambian con la era.** Se midieron en el primer año.

Por eso la cuenta da un límite superior y no una predicción exacta. El contraste con las 120 corridas está arriba, en esta misma entrada.

**Preguntas para mi estudio**

1. ¿Quiero un equilibrio permanente o basta con saber cuántas eras se sostienen con cada base?
2. Si lo quiero permanente, ¿tiene sentido para la tesis que el rendimiento crezca más rápido que el precio de la Seguridad?
3. ¿El cobro de la tecnología debe seguir creciendo con la era?

#### Al mediodía: base de equilibrio, intercambios de 10 y caso curioso

**Decidí:**

- **Intercambios de 10 unidades:** pasan a las tres líneas base. El 10 es un tope: si algo impide completar las 10 unidades, se pasa lo que se pueda. Claude revisó el código y ya funcionaba así en Energía y Seguridad.
- **Rendimiento de la tecnología igual al precio de la Seguridad:** no es OFAT. Es un conjunto de experimentos aparte, y lo que me interesa es deducir el equilibrio con ecuaciones para la tesis.
- **OFAT:** entra «sin compraventa de Seguridad» y sale «vendedor por distancia». Menos no renovables es ×0.5 y más renovables es ×2.
- **No renovables ×1,540:** se queda como caso curioso, fuera del OFAT, con el cálculo y sus referencias en la tesis.
- **Punto neutro:** propuse que es lo mismo que la familia de k. En la monoanclada es cierto: k = 8.551 equivale a 1 % de muerte al año en el punto neutro. Los dos pendientes se juntan.
- **Calibración de la bianclada:** aprobé empezarla. Son 160 corridas de 30 años, pilotos 355 a 374 (ronda 57): pendiente b de 0.5, 1, 1.5 y 2 por constante de reproducción de −8 a −4, con las semillas 1 a 8. El criterio quedó fijado antes de correr: crecimiento de la población entre 0.8 y 1.2 % al año, población final mayor que la inicial y, entre las que cumplan, la de menor distancia a las referencias.

**La cuenta del equilibrio.** La Energía que le sobra al día a una persona debe alcanzar para reponer la Seguridad que gasta:

(τ + 1) × G ÷ N − m − v ≥ b^τ × (s + τ × m × f)

- τ es la era y b la base del precio, así que 1 unidad de Seguridad cuesta b^τ unidades de Energía.
- G = 90 unidades de renovable que se reponen al día en todo el terreno, como máximo. N = 100 personas.
- m = 0.16 unidades de Energía al día por persona en metabolismo y v = 0.14 en caminar.
- s = 0.128 unidades de Seguridad al día por persona en consumo. f = 0.2 extracciones de Energía al día por persona, y cada una cobra τ × m unidades de Seguridad por usar la tecnología.

El precio máximo pagable es P\*(τ) = [(τ + 1) × G ÷ N − m − v] ÷ (s + τ × m × f), y la base máxima es P\*(τ) elevado a 1/τ.

| Última era que se sostiene | Precio máximo (unidades de Energía por 1 de Seguridad) | Base máxima |
| --- | --- | --- |
| 3 | 14.7 | 2.45 |
| 5 | 17.7 | 1.78 |
| 10 | 21.4 | 1.36 |
| 20 | 24.2 | 1.17 |
| 46 | 26.3 | 1.07 |

**No hay una base mayor que 1 que sirva para siempre.** El precio pagable nunca pasa de G ÷ (N × m × f) = 28.1 unidades de Energía por unidad de Seguridad, y b^τ crece sin límite. Para un equilibrio permanente el rendimiento también tiene que crecer de forma exponencial y más rápido que el precio.

**Contraste con las rondas 55 y 56 (120 corridas de 10 años).** En las 108 corridas con rendimiento T, la era en que la población deja de reponer su Seguridad coincide con la calculada en 73 y difiere en una era en 35. El corte es extraer menos de la cuarta parte de la Seguridad que se necesita, y Claude lo eligió después de ver los datos. Con un corte de la mitad solo coinciden 7. En las 12 corridas de rendimiento igual al precio la cuenta falla: da la era 25 y ocurrió entre la 8 y la 11. Es un límite superior, no una predicción exacta.

**Experimentos de equilibrio, pospuestos por mí:** Claude propuso base 1.77, 1.35, 1.17 y 1.07 en las tres ramas (48 corridas). No se corren. Primero estudio la deducción, que está paso a paso al final de esta entrada.

**Caso curioso ×1,540, fuentes revisadas:** van den Bergh y Rietveld (2004, BioScience 54, pp. 195 a 204) dan 7,700 millones de personas, con un rango de 650 a 98,000 millones. La Oficina del Censo de Estados Unidos da de 1 a 10 millones de personas hacia 10,000 a. C. Con 5 millones, 7,700 ÷ 5 = 1,540.

#### Resultado de la ronda 56: equilibrio del mercado de Seguridad y combinaciones de recursos (pilotos 331 a 354)

**Qué se comparó:** ocho cambios, uno por grupo de tres pilotos, contra las líneas base de la ronda 55 (pilotos 325 a 327). Son 96 corridas de 10 años, 4 semillas por piloto y 100 personas al inicio. Terminaron la madrugada del 24 de diciembre y ninguna población se extinguió.

**Mercado de Seguridad, medido, media de 4 semillas. En cada celda: sin motor de muerte (159) / monoanclada (166) / bianclada (170):**

| Cambio | Día de la última venta de Seguridad | Personas-día con Seguridad mayor que cero, % en el año 3 | Lo mismo, % en el año 10 |
| --- | --- | --- | --- |
| Línea base (325 a 327) | 298 / 368 / 351 | 2 / 6 / 5 | 0 / 2 / 1 |
| Rendimiento de la tecnología igual al precio, e^era (331 a 333) | 464 / 822 / 630 | 6 / 26 / 18 | 0 / 0 / 0 |
| Costo y precio en base Fibonacci, 1.618 (334 a 336) | 353 / 518 / 476 | 5 / 9 / 9 | 0 / 3 / 1 |
| No renovables ×10 (337 a 339) | 1,278 / 1,951 / 1,320 | 94 / 100 / 100 | 2 / 11 / 6 |
| No renovables ×0.5 (340 a 342) | 182 / 244 / 243 | 1 / 3 / 2 | 0 / 1 / 0 |
| Renovables ×2 (343 a 345) | 307 / 382 / 369 | 2 / 4 / 4 | 0 / 2 / 1 |
| Renovables ×0.5 (346 a 348) | 250 / 305 / 301 | 2 / 9 / 7 | 0 / 5 / 2 |
| Renovables ×2 y no renovables ×10 (349 a 351) | 1,442 / 1,753 / 1,587 | 95 / 100 / 100 | 2 / 6 / 4 |
| Renovables ×0.5 y no renovables ×0.5 (352 a 354) | 188 / 210 / 206 | 1 / 4 / 3 | 0 / 2 / 1 |

**Población, medido, media de 4 semillas, mismo orden de ramas:**

| Cambio | Personas vivas al final | Muertes en 10 años, por corrida | Distancia a las referencias (menor es mejor) |
| --- | --- | --- | --- |
| Línea base (325 a 327) | 253 / 77 / 141 | 38 / 66 / 58 | 1.77 / 1.52 / 1.63 |
| Rendimiento igual al precio (331 a 333) | 325 / 96 / 156 | 21 / 64 / 57 | 1.79 / 1.16 / 1.59 |
| Base Fibonacci (334 a 336) | 238 / 82 / 153 | 38 / 62 / 53 | 1.71 / 1.36 / 1.71 |
| No renovables ×10 (337 a 339) | 227 / 134 / 169 | 44 / 34 / 37 | 1.75 / 1.33 / 1.63 |
| No renovables ×0.5 (340 a 342) | 259 / 79 / 141 | 36 / 66 / 59 | 1.90 / 1.46 / 1.65 |
| Renovables ×2 (343 a 345) | 359 / 97 / 163 | 2 / 64 / 54 | 1.88 / 1.31 / 1.86 |
| Renovables ×0.5 (346 a 348) | 135 / 41 / 79 | 51 / 72 / 69 | 1.11 / 1.28 / 1.47 |
| Renovables ×2 y no renovables ×10 (349 a 351) | 327 / 184 / 257 | 10 / 16 / 13 | 1.65 / 1.69 / 1.92 |
| Renovables ×0.5 y no renovables ×0.5 (352 a 354) | 131 / 45 / 84 | 58 / 73 / 68 | 0.91 / 1.24 / 1.51 |

- **Ningún cambio sostiene el mercado de Seguridad 10 años.** Todos los pilotos dejan de vender antes. El que más lo aplaza es ×10 en los no renovables, porque la primera era dura más, no porque haya equilibrio.
- **El rendimiento igual al precio, que propuso Claude, no da el equilibrio esperado.** La era global sube a cerca de 10 y el precio con ella: en la era 10, una unidad de Seguridad cuesta e^10, unas 22,000 unidades de Energía. En la monoanclada (piloto 332), la mediana de Energía de las personas de 12 años o más, desde el día 900, fue de unas 3,900, 1,800, 12,100 y 2,800 unidades en las cuatro semillas: la mayoría no puede pagarla. La cuenta analítica solo compara el rendimiento por unidad extraída con el precio. No toma en cuenta cuánto extrae cada persona ni lo desigual del reparto.
- **Más no renovables bajan las muertes con motor de muerte:** con ×10, de 66 a 34 en la monoanclada y de 58 a 37 en la bianclada. Con ×0.5 casi no cambian.
- **Los renovables fijan el tamaño de la población.** Con la mitad, la población final baja a cerca de la mitad en las tres ramas. En la rama sin motor de muerte, la mitad de ambos recursos da la menor distancia de las dos rondas (0.91) y un crecimiento de 0.6 % por año.
- **Límite:** son 4 semillas por piloto, con intercambios de Social y Estima sin el tope de 10 unidades. Con los intercambios de 10 las muertes pueden cambiar.

#equilibrio #precio #tecnologia #intercambios #OFAT #capacidadTierra #puntoNeutro

---

### 23 dic 2026 (noche, cuarta vuelta): tolerancia en las líneas base, piloto con k! y Social sin cascada ni parto

#### Resultado de la ronda 55: intercambios de 10 unidades a 10 años (pilotos 325 a 330)

**Qué se comparó:** las líneas base (pilotos 325 a 327) contra las mismas con los tres interruptores de los intercambios de 10 encendidos a la vez (328 a 330): intercambio parejo de 10 unidades, sin Social por pedidos de menores de 12 años ni por el parto, y sin Estima por pedidos de menores de 12 años. Son 24 corridas de 3,650 días, 4 semillas por piloto y 100 personas al inicio. Ninguna población se extinguió.

**Medido, media de 4 semillas. En cada celda, línea base → intercambios de 10:**

| Medida | Sin motor de muerte (159) | Monoanclada (166) | Bianclada (170) |
| --- | --- | --- | --- |
| Personas vivas al final de los 10 años | 253 → 254 | 77 → 52 | 141 → 91 |
| Crecimiento de la población desde el día 365, % por año | 4.8 → 4.8 | −2.8 → −8.3 | 2.9 → −1.8 |
| Nacimientos en 10 años, por corrida | 191 → 208 | 43 → 19 | 99 → 68 |
| Muertes en 10 años, por corrida | 38 → 54 | 66 → 67 | 58 → 77 |
| Muertes de menores de 12 años en 10 años, por corrida | 0 → 1 | 1 → 8 | 2 → 21 |
| Muertes de todas las edades por cada 1,000 personas-año, años 8 a 10 | no calculado | 12 → 109 | 3 → 98 |
| Supervivencia a los 15 años (referencia 0.575) | 0.73 → 0.64 | 0.79 → 0.42 | 0.76 → 0.44 |
| Hijos por mujer (referencia 2.85) | 10.7 → 11.3 | 5.7 → 1.6 | 10.6 → 5.6 |
| Distancia a las referencias (menor es mejor) | 1.77 → 1.78 | 1.52 → 1.23 | 1.63 → 1.31 |
| Social medio por persona en el año 10, unidades | 818 → 37 | 1,125 → 34 | 1,280 → 21 |
| Estima media por persona en el año 10, unidades | 745 → 142 | 881 → 100 | 1,003 → 126 |
| Día de la última venta de Seguridad | 298 → 258 | 368 → 352 | 351 → 344 |

- **A 1,000 días los intercambios de 10 bajaban las muertes. A 10 años ya no.** En la monoanclada y la bianclada las muertes empiezan más tarde, pero luego no se detienen: entre 6 y 10 por corrida cada año. En la línea base se concentran en los años 2 a 5 y después casi desaparecen.
- **Corrección a la sección sobre el Social acumulado.** Ahí concluí que no apaga a las demás necesidades. Es cierto que la Seguridad sigue pesando en contra, pero con cerca de mil unidades de Social y de Estima por persona casi nadie muere entre los años 8 y 10. Con los intercambios de 10, el término promedio de Social de los años 6 a 10 pasa de positivo a negativo (0.32 a −0.21 y 0.33 a −0.29), y la mortalidad se mantiene. La acumulación sí protegía a la mayoría.
- **Se acerca más a las referencias, pero la población baja.** La distancia mejora en las dos ramas con motor de muerte. En la bianclada la constante de reproducción se calibró con las reglas anteriores, así que su descenso no descarta el cambio: falta recalibrarla.
- **El mercado de Seguridad se detiene igual,** hacia el final del primer año, con o sin intercambios de 10.
- **Límite:** los tres interruptores cambian juntos, por lo que no se sabe cuánto aporta cada uno. Son 4 semillas por piloto.

#### Tasa de extracción k! (factorial de la era): dónde se detiene

En una corrida de la monoanclada, el último día completo fue el 1,328, con 126 personas vivas. La Energía media era de unas 10^287 unidades por persona, y la de Social y la de Estima, de unas 10^167. El programa ahora guarda los resultados y anota el día en que se detuvo. Se compara con la línea base en los mismos días.

#### ¿El Social acumulado apaga a las demás necesidades en la fórmula de muerte?

- **No las apaga (medido en los pilotos 311, monoanclada, y 312, bianclada, 10 años, reglas anteriores a la dotación de 25).** Entre los años 2 y 10 el término promedio de Social sube de −0.20 a 0.35 y de −0.16 a 0.34. Es el que más crece, pero el de Seguridad sigue pesando en contra: −0.51 y −0.45 en el año 10.
- **Lo que distingue a quienes mueren:** en las 59 y 46 muertes de los años 6 a 10, el término promedio de Social es de −0.91 y −0.93, contra un promedio positivo en la población. El de Energía de quienes mueren es positivo (0.17 y 0.18). En estas dos ramas las muertes van con falta de Social, no con falta de Energía.
- **Límite:** es una asociación en dos pilotos de 4 semillas. **La ronda 55 corrige esta conclusión:** el Social y la Estima acumulados sí protegen a la mayoría (ver «Resultado de la ronda 55», arriba).

#### Por qué se detienen las ventas de Seguridad, equilibrio y pilotos de la noche

- **Por qué se detienen las ventas (medido en los pilotos 319 a 321, líneas base con la dotación de 25, 1,000 días):** entre los días 100 y 300 hay de 35 a 46 ventas cada 50 días, a un precio medio de 1.3 a 2.4 unidades de Energía por unidad de Seguridad. Al llegar la era 3 (días 300 a 400) el precio sube a 8 o 9 y luego a 20 unidades de Energía, y las ventas caen a cero.
- **El círculo que se cierra:** sin Energía suficiente no se compra Seguridad, sin Seguridad no se paga la tecnología y sin tecnología cada unidad de renovable da menos Energía. La Energía por unidad de renovable baja de 2.4 a 3.0 unidades (días 200 a 400) a 1.1 (desde el día 500), aunque la población ya conoce una tecnología T = 5.
- **Equilibrio, cuenta analítica de Claude (estimado, no simulado):** compara la Energía que sobra después del metabolismo con la que hace falta para pagar la Seguridad.
  - T con precio e: deja de alcanzar en la era 3.
  - T con precio de Fibonacci: deja de alcanzar en la era 6.
  - k!: la Energía sobra y crece sin freno.
  - Conclusión: si la Energía crece en línea recta y el precio se multiplica en cada era, cambiar la base solo retrasa el cierre. El equilibrio duradero pide que los dos crezcan al mismo ritmo.
- **Advertencia de método:** elegir ese rendimiento es poner el equilibrio como supuesto. Sirve como escenario y no como prueba de que el sistema se equilibra solo.
- **Rendimiento igual que el precio, programado y apagado por omisión:** cada unidad de renovable da e^era unidades de Energía (EXTRACCION_TECNOLOGIA_MODO = Extraccion_Igual_Que_Precio).
- **k! ya guarda sus resultados:** al rebasar el número más grande que maneja la computadora, la corrida se detiene, guarda lo que lleva y anota el día.
- **Lanzador nuevo del OFAT (`OFAT_lanzador_tres_ramas.py`):** 27 configuraciones, contando la línea base, por 3 ramas y 32 semillas: 2,592 corridas de 30 años, unos 31 días de máquina (estimado con el ritmo de la ronda 39). Hay cuatro niveles por decidir que no entran por omisión. No se ha lanzado.
- **Autoricé a Claude a correr pilotos esta noche sin mi aprobación previa, con el detalle claro de cada uno.** Ronda 56: 10 años, 4 semillas (1011201 a 1011204), reglas vigentes de las líneas base. Se compara con los pilotos 325 a 327 (líneas base sin cambios).

| Pilotos (sin motor de muerte, monoanclada, bianclada) | Qué cambia | Valor en la línea base | Valor en el piloto |
| --- | --- | --- | --- |
| 331, 332, 333 | Energía que da cada unidad de renovable | T (1, 2, 3, 4...) | e^era (1, 2.7, 7.4, 20.1...) |
| 334, 335, 336 | Precio de la Seguridad por era | e^era | 1.618^era (Fibonacci) |
| 337, 338, 339 | Más no renovables, mismos renovables | 1,000 unidades de Seguridad en los parches | 10,000 |
| 340, 341, 342 | Menos no renovables, mismos renovables | 1,000 unidades de Seguridad en los parches | 500 |
| 343, 344, 345 | Más renovables, mismos no renovables | Factor 1 | Factor 2 |
| 346, 347, 348 | Menos renovables, mismos no renovables | Factor 1 | Factor 0.5 |
| 349, 350, 351 | Más de ambos | Factores 1 y 1 | Renovables 2, no renovables 10 |
| 352, 353, 354 | Menos de ambos | Factores 1 y 1 | Renovables 0.5, no renovables 0.5 |

#### Decisiones sobre lo que faltaba y revisión de la Seguridad

- **Aprobé los pilotos a 10 años:** ronda 55, 4 semillas. Pilotos 325 a 327, control con las líneas base. Pilotos 328 a 330, con intercambios de 10 unidades y sin Social ni Estima para nadie cuando pide un menor de 12 años.
- **Cantidad inicial de Seguridad en los parches para el OFAT:** ×1, ×10 y ×1,540.
- **Combinaciones de renovables y no renovables en el OFAT (definidas por mí):** más y menos renovables con los mismos no renovables, los mismos renovables con más y menos no renovables, más de ambos y menos de ambos. Son seis, más la línea base. Niveles propuestos por Claude: renovables ×2 y ×0.5, no renovables ×10 y ×0.5. El ×1,540 queda como nivel aparte. Las dos que mueven ambos recursos se reportan aparte de los efectos de un solo factor.
- **Descarté** los precios con curvas de oferta y demanda, el punto neutro con la mediana de las edades vecinas y repetir 10 veces una misma semilla. Cada prueba de identidad ya compara dos corridas con la misma semilla.
- **Respaldo:** repositorio privado en GitHub.
- **Estima por el parto:** solo la gana el progenitor. Claude lo comprobó en el código: 10 unidades de Estima por el número de hijo (10 por el primero, 20 por el segundo). El recién nacido no gana Estima por el parto, aunque nace con su dotación inicial de 25 unidades.
- **Revisión de la Seguridad, leído en el código:** mis decisiones sobre Seguridad están aplicadas en las tres líneas base: precio e^era sin comisión, extracción por unidad y sin tope, mercado hasta la era global con información local, uso de la tecnología pagado con (T − 1) días de consumo de Energía sin el 4/5, meta de Energía extendida y herencia.
- **Medido, ronda 54, 1,000 días y 4 semillas:** en los seis pilotos no hubo ninguna venta de Seguridad entre personas después del día 500. En la ronda 51, de 10 años, tampoco después del día 423 en la bianclada (piloto 312). El mercado puede estar abierto, pero nadie vende.
- **Por qué casi nadie tiene Seguridad (corrección mía):** lo que no alcanza es la Energía para pagarla, no la Seguridad de los parches. En la era 3 cada unidad de Seguridad cuesta 20 unidades de Energía. Con k! la Energía sí alcanza, pero crece sin freno.

#### Intercambios de 10 unidades en prueba y revisión de lo que falta

- **Quién gana Social y Estima en la cascada (decisión mía):** cuando un menor de 12 años pide Energía o Seguridad, nadie gana Social ni Estima. Cuando pide una persona de 12 años o más, sí se ganan las dos. El parto da Estima y no da Social.
- **Interruptores nuevos, fuera de las líneas base:** `INTERCAMBIO_PAREJO` (cada intercambio mueve 10 unidades del satisfactor) y `ESTIMA_SIN_CASCADA`. Se prueban junto con `SOCIAL_SIN_CASCADA_NI_PARTO`.
- **Medido en una prueba de código, 1,000 días y una semilla** (sin motor de muerte / monoanclada / bianclada). Social medio por persona: de 170.4 / 173.5 / 215.6 a 16.6 / 17.9 / 21.2 unidades. Estima media por persona: de 180.0 / 168.8 / 205.2 a 53.7 / 43.1 / 52.1 unidades. Una semilla no separa el efecto del azar.
- **Ronda 54, terminada:** 4 semillas y 1,000 días. Pilotos 319 a 321, control con las líneas base y dotación de 25 unidades. Pilotos 322 a 324, con los tres interruptores.
- **Resultado medido, promedio de 4 semillas en 1,000 días, de control a intercambios de 10** (sin motor de muerte / monoanclada / bianclada). Personas vivas: de 161 / 78 / 96 a 168 / 97 / 127. Muertes: de 6.5 / 32.5 / 31.3 a 0 / 11.0 / 9.5 personas. Nacimientos: de 68 / 11 / 28 a 68 / 8 / 37. Social medio por persona: de 168 / 183 / 200 a 23 / 28 / 26 unidades. Estima media por persona: de 180 / 175 / 193 a 57 / 46 / 54 unidades. Seguridad media por persona: entre 0 y 0.1 unidades en los seis pilotos.
- **El Social queda mejor repartido en las dos ramas con motor de muerte.** En el día 730, las personas de 12 años o más con menos de 1 unidad de Social pasan de 64 % a 14 % (monoanclada) y de 55 % a 17 % (bianclada). En la rama sin motor de muerte suben de 16 % a 24 %.
- **La Energía que una persona de 12 años o más ha recibido de otras hasta el día 730** pasa de 8 / 8 / 9 a 49 / 57 / 53 unidades (mediana).
- **Explicación deducida, no probada:** con más ayuda en Energía nadie llega a cero, y con el Social mejor repartido menos personas quedan muy por debajo de las demás en la fórmula de muerte. Los tres interruptores se encendieron juntos, así que no sé cuál produce cada efecto.
- **Revisión de lo que falta:** Claude revisó mis mensajes desde el 18 de noviembre, la bitácora, la tesis, el código y los demás documentos. Agregó a PENDIENTES lo que solo estaba en anexos o en conversaciones.
- **Ya estaba hecho aunque la bitácora lo daba por pendiente:** la tabla del día de un agente con el código y las ecuaciones, la causa principal de muerte y la inflación ya están en la tesis. La herencia de Seguridad según la vida que le resta al heredero ya está en el código.
- **Maslow sobre dar y recibir amor:** Claude comprobó en el PDF de 1943 que las necesidades de amor incluyen ambas cosas, así que ya se puede citar. Falta anotar la página.
- **Documentos corregidos:** la narrativa del 15 de octubre y el checklist de julio quedaron marcados como históricos. El método de calibración y la tabla del OFAT ya dicen lo vigente.

#### Dotación inicial pareja y la idea de intercambiar 10 unidades

- **Decisión:** la dotación inicial es de 25 unidades de cada satisfactor, en las tres líneas base. El factor de los fundadores la puede escalar. Quien nace recibe 25 de Social y 25 de Estima, y su Energía y su Seguridad salen de la dote de sus progenitores.
- **Medido con una semilla y 1,000 días, antes y después (de 40, 30, 20 y 10 a 25 pareja):** personas vivas al final 161 y 160 (sin motor de muerte), 75 y 79 (monoanclada), 89 y 98 (bianclada). Con una semilla no se distingue el efecto del azar.
- **Mi idea:** usar las mismas 10 unidades en los intercambios y en las extracciones.
- **Leído en el código por Claude:** 10 es el máximo de unidades que alguien saca de un parche renovable. Entre adultos, un intercambio de Energía mueve a lo más de 1 a 2 unidades, porque el 10 se multiplica por el factor de vínculo (de 0.1 a 0.2). Los pedidos de los menores y las compras de Seguridad no tienen ese máximo.
- **Estimado, sin contar la cascada ni el parto:** con encuentros de 10 unidades cada persona ganaría 0.135 (sin motor), 0.268 (monoanclada) y 0.267 (bianclada) unidades de Social al día. Un adulto consume 0.108 al inicio. Mi idea alcanzaría sin necesidad de un tope.
- **Por decidir:** el piloto de 1,000 días con intercambios de 10 unidades.

#### Quito el factor de privilegio y propongo intercambios del mismo tamaño

- **Decisión:** eliminé el factor de privilegio, el 1.2 que multiplicaba la dotación inicial. Los fundadores empiezan con 40 unidades de Energía, 30 de Seguridad, 20 de Social y 10 de Estima. Antes eran 48, 36, 24 y 12. Quien nace recibe las mismas 20 de Social y 10 de Estima.
- **Medido con una semilla y 1,000 días, antes y después de quitarlo:** personas vivas al final 164 y 161 (sin motor de muerte), 73 y 75 (monoanclada), 76 y 89 (bianclada). Con una semilla no se distingue el efecto del azar.
- **Mi idea:** el problema de fondo está en el tamaño de los intercambios. Apliqué mal la proporción de la pirámide a las cantidades. Quiero que el tamaño del intercambio sea el mismo para todos los satisfactores.
- **Leído en el código por Claude:** los intercambios y la extracción de Energía y Seguridad ya no llevan ese peso. Sí lo llevan el encuentro social (0.6 en Social y 0.4 en Estima), la dote de Seguridad al nacer (8 unidades contra 10 de Energía) y la dotación inicial (4, 3, 2 y 1).
- **Medido (una semilla, 1,000 días, ramas sin motor, monoanclada y bianclada):** sin contar la cascada ni el parto, los encuentros dejan 0.011, 0.023 y 0.023 unidades de Social por persona al día. Un adulto consume 0.108 al día al inicio.
- **Estimado:** sin el peso de 0.6 y sumando los regalos serían 0.020, 0.039 y 0.039. El cambio ayuda, pero solo no alcanza.
- **Por decidir:** el piloto de 1,000 días con intercambios del mismo tamaño, con y sin el tope al umbral en la cascada y el parto.

#### Tolerancia, piloto con k! y Social sin cascada ni parto

**Decidí:**

- La tolerancia desde los 12 años pasa a las tres líneas base.
- La falta de Seguridad se reporta como un resultado condicionado al supuesto sobre la tecnología.
- k! se queda en el OFAT, hasta donde corra. Claude había propuesto sacarlo de las corridas de 30 años.
- La comparación de lo Social de este piloto no va en el Analytics.

**Piloto con k! (pilotos 313 a 315):** ninguna de las 12 corridas llegó a 10 años. Se detuvieron entre los días 1,298 y 1,506, porque la Energía por persona rebasó el número más grande que el programa puede representar. Medido hasta el día 1,000, media de 4 semillas, con T → con k!:

| Medida | Sin motor de muerte (159) | Monoanclada (166) | Bianclada (170) |
| --- | --- | --- | --- |
| Personas vivas con Seguridad mayor que cero, % en los días 901 a 1,000 | 1.8 → 72.1 | 5.9 → 94.7 | 5.5 → 93.4 |
| Era global en el día 1,000 | 3 → 18.5 | 4 → 15.8 | 4 → 17.3 |
| Personas vivas en el día 1,000 (inicio 100) | 162 → 168 | 77 → 115 | 90 → 138 |

**Social sin cascada ni parto (pilotos 316 a 318):** pedí que los contactos de y con menores a causa de la cascada y del parto no cuenten para lo Social. Claude lo programó con un interruptor (`SOCIAL_SIN_CASCADA_NI_PARTO`). La Estima, la memoria y las amistades no cambian. Medido en el día 1,000, media de 4 semillas, ronda 51 → regla nueva:

| Medida | Sin motor de muerte (159) | Monoanclada (166) | Bianclada (170) |
| --- | --- | --- | --- |
| Social por persona viva, unidades | 158.9 → 0.2 | 147.7 → 0.2 | 164.4 → 1.0 |
| Personas vivas (inicio 100) | 162 → 165 | 77 → 71 | 90 → 83 |
| Nacimientos en 1,000 días, por corrida | 68 → 68 | 8 → 2 | 22 → 16 |
| Muertes en 1,000 días, por corrida | 6.5 → 3.5 | 31 → 31 | 33 → 32 |

- **Casi todo lo Social venía de la cascada y del parto.** Sin ellos, lo Social se queda casi en cero, aunque se hacen más viajes para buscarlo.
- **Los nacimientos bajan en las dos ramas con motor de muerte,** en las 4 semillas de cada una. Las muertes no cambian en 1,000 días.
- **Riesgo deducido:** con la tolerancia a todas las edades lo Social también quedó casi en cero, y a 10 años esas dos ramas se desplomaron. Hay que probar la regla a 10 años antes de decidir si pasa a las líneas base.

**Pregunté por qué lo Social queda tan bajo y si conviene acotar la Estima de forma análoga.** Medido por Claude con la regla nueva, 1,000 días y una semilla:

| Medida | Sin motor de muerte (159) | Monoanclada (166) | Bianclada (170) |
| --- | --- | --- | --- |
| Días-persona dedicados a buscar Social, % | 3.7 | 6.6 | 7.0 |
| Días-persona dedicados a buscar Energía, % | 72 | 66 | 67 |
| Encuentros por extraer juntos del mismo parche, en 1,000 días | 1,587 | 1,344 | 1,491 |
| Regalos entre personas de 12 años o más, en 1,000 días | 437 | 583 | 527 |
| Parte de la Estima ganada que viene de la cascada, % | 56 | 45 | 45 |

- Sí hay búsqueda, extracción cooperativa e intercambios, pero cada encuentro mueve solo de 0.6 a 1.2 unidades de Social, a favor o en contra, y el umbral es de 12 unidades.
- **Propuesta de Claude, por decidir yo:** que la cascada y el parto sí den Social y Estima, pero solo hasta el umbral de cada persona.

---

### 23 dic 2026 (noche, tercera vuelta): resultados de la ronda 51, tolerancia a todas las edades contra desde los 12 años

**Qué se comparó:** las líneas base nuevas de las tres ramas. Lo único que cambia es la edad desde la que se tolera que una necesidad baje de su umbral antes de buscarla: todas las edades (pilotos 307 a 309) o desde los 12 años (310 a 312). 24 corridas de 10 años, 4 semillas por piloto, 100 personas al inicio y 1,000 unidades de Seguridad en los parches. Terminaron todas y ninguna población se extinguió.

**Medido, media de 4 semillas. En cada celda, tolerancia a todas las edades → desde los 12 años:**

| Medida | Sin motor de muerte (159) | Monoanclada (166) | Bianclada (170) |
| --- | --- | --- | --- |
| Personas vivas al final de los 10 años | 250 → 246 | 14 → 72 | 26 → 132 |
| Crecimiento de la población, % por año | 4.6 → 4.5 | −22.0 → −3.5 | −15.1 → 2.9 |
| Nacimientos en 10 años, suma de las 4 semillas | 732 → 739 | 7 → 147 | 69 → 364 |
| Muertes por cada 1,000 personas-año, con igual mezcla de edades | 22.3 → 27.8 | 181.4 → 75.9 | 156.5 → 64.4 |
| Muertes de menores de 12 años por cada 1,000 personas-año de menores de 12 | 0 → 0 | 131.3 → 3.1 | 105.8 → 2.5 |
| Social de una persona de 12 años o más en el año 10, mediana en unidades | 8 → 1,748 | 0 → 1,244 | 0 → 2,394 |
| Personas vivas con Seguridad mayor que cero, % en el último año | 0.0 → 0.1 | 7.9 → 2.8 | 8.2 → 1.5 |
| Días con el mercado de Seguridad abierto, % de la corrida | 96 → 89 | 76 → 65 | 61 → 78 |

- **La tolerancia en los menores de 12 años explica el desplome de la monoanclada y la bianclada.** En las dos ramas, las 4 semillas con tolerancia desde los 12 terminan con más personas que cualquiera de las 4 con tolerancia a todas las edades. Confirma a 10 años lo que se había deducido en la ronda 50.
- **Mecanismo, en parte deducido:** los menores piden Energía más seguido, hay más encuentros y se gana más Social. Lo medido es el Social y las muertes por sorteo. Que lo primero cause lo segundo se deduce de la fórmula de muerte.
- **La Seguridad sigue faltando con cualquiera de las dos opciones.** En los episodios del mercado que empiezan en la era global 4 o 5 no se vendió ninguna unidad de Seguridad. El mercado terminó abierto en 19 de las 24 corridas.

**Lo que no resuelve:**

- **Mueren muy pocos menores.** Con la tolerancia desde los 12, sobrevive hasta los 15 años el 73 % (166) y el 80 % (170). La referencia es de 55 a 60 %. Con la tolerancia a todas las edades era 12 y 15 %, demasiado bajo.
- **La distancia de la bianclada a la referencia empeora, de 1.404 a 1.638,** porque la fecundidad sube a 10.3 hijos por mujer (referencia: 2.85). La constante de reproducción se calibró con otras reglas y hay que recalibrarla.
- **El Social se acumula sin que nada lo frene.** Falta revisar si apaga el efecto de las demás necesidades en la fórmula de muerte.
- 10 años y 4 semillas no bastan para afirmar que la población es estable.

**Recomendación de Claude, por decidir yo:** pasar a las tres líneas base la tolerancia desde los 12 años y recalibrar después la bianclada. El piloto con k! se correría con la tolerancia que elija.

---

### 23 dic 2026 (noche, segunda vuelta): ronda 51 en curso, mercado y muertes por rama en el Analytics

**Qué pedí:** que la apertura y el cierre del mercado de Seguridad y el comparativo de muertes por rama salgan del simulador y se procesen en el Analytics, y que se actualice la tesis salvo los resultados. Aprobé la ronda 51. Para decidir cómo reportar la falta de Seguridad, quiero ver antes qué sucede con k!.

**Ronda 51 en curso:** pilotos 307 a 312, líneas base nuevas de las tres ramas, con la tolerancia a todas las edades (307 a 309) contra la tolerancia desde los 12 años (310 a 312). 4 semillas por piloto y 10 años.

**Analytics:** Claude agregó los dos análisis (`--mercado-aperturas` y `--muertes-por-rama`) y los probó con la ronda 50, que usaba las reglas anteriores (k! y la meta de Energía anterior). Medido, 4 semillas y 10 años, con 1,000 unidades de Seguridad en los parches:

| Medida | Sin motor de muerte (159) | Monoanclada (166) | Bianclada (170) |
| --- | --- | --- | --- |
| Aperturas del mercado por corrida, media | 3.25 | 3.5 | 3.5 |
| Cierres del mercado por corrida, media | 2.25 | 2.5 | 2.5 |
| Días con el mercado abierto, % de los días de la corrida | 93 | 81 | 83 |
| Corridas que terminan con el mercado abierto, de 4 | 4 | 4 | 4 |
| Muertes por cada 1,000 personas-año, desde el día 365 | 17.9 | 188.9 | 184.1 |
| Las mismas, con igual mezcla de edades en las tres ramas | 25.1 | 157.2 | 162.6 |
| De ellas, por falta de Energía, por cada 1,000 personas-año (sin igualar edades) | 17.9 | 1.7 | 0.6 |

- **El mercado abierto no significa que haya comercio.** En los episodios que empiezan en la era global 4 o 5 no se vendió ninguna unidad de Seguridad en las 12 corridas.
- **Cuidado de método:** la diferencia de muertes entre ramas no mide solo el motor de muerte. En la rama sin motor la población crece más y compite por los mismos parches.

**k! y la falta de Seguridad, medido en pruebas de 1,000 días con una semilla:** con k! y la meta de Energía extendida, 91.5, 99.0 y 96.7 % de las personas vivas tiene Seguridad en los últimos 100 días (159, 166 y 170). Con T son 1.4, 5.2 y 9.5 %. Las pruebas de k! son anteriores a la corrección de los pasos al azar. La abundancia viene del crecimiento sin freno: la era global llegó a 20, 16 y 17, contra 3, 4 y 4 con T.

- **Interpretación de Claude, por discutir:** la falta de Seguridad depende de qué crece más rápido, el rendimiento de la tecnología o el precio. Con T gana el precio y con k! gana el rendimiento. Se reportaría como un resultado condicionado a ese supuesto.
- **Por aprobar:** un piloto de 10 años con k! en las tres ramas.

**Tesis, sin tocar resultados:** cuadro de parámetros declarados al 23 de diciembre, medidas económicas (PIB por persona, precios, inflación y productividad), tabla del día de una persona junto al código, las ecuaciones y las referencias, cuadro de lo probado y descartado, los dos análisis nuevos, el OFAT de las tres ramas como diseño previsto, y limitaciones y trabajo futuro al día. Las ovejas y los gorilas quedan como una estrategia inicial que se abandonó por los cazadores-recolectores. Se corrigió un error: la tesis decía que en la rama sin motor de muerte hace falta pareja para reproducirse, y no es así.

---

### 23 dic 2026 (noche): documentos al día y revisión de pendientes

Pedí actualizar los documentos y revisar el historial, los documentos y las fuentes para saber qué falta.

**Claude encontró pedidos míos que no se habían hecho y los atendió:**

- Citar a Kemp (1971) y Rappaport (1971) en la justificación del cobro de la tecnología (pedido el 20 dic).
- Corregir «toroidal» en la tesis: el mundo es plano desde el 26 de noviembre (pedido el 27 nov).
- Poner la dinámica de opiniones como trabajo futuro (pedido el 17 dic).

**También actualizó** la descripción de las líneas base en la tesis y en esta bitácora, el glosario y la lista de PENDIENTES. La tabla del OFAT lleva ahora un aviso: ella y el lanzador siguen el diseño de noviembre.

**Pregunté por qué casi nadie conserva Seguridad.** Medido en las líneas base nuevas (1,000 días, una semilla), días 601 a 1,000, en orden 159 / 166 / 170: para cubrir su consumo diario cada persona necesita 0.102 / 0.129 / 0.122 unidades de Seguridad al día y solo entran 0.003 / 0.011 / 0.012. De la Seguridad que gastaron los vivos hasta el día 730, 73 a 75 % fue consumo diario y 11 a 15 % fue pago de tecnología. En los primeros 300 días todos tienen Seguridad porque gastan la inicial. Después, a 20 unidades de Energía por unidad de Seguridad (era 3), la Energía que juntan no alcanza para reponerla.

---

### 23 dic 2026 (tarde, segunda vuelta): líneas base con la meta extendida y T

**Decidí:**

- La meta de Energía extendida entra a las tres líneas base.
- Se descarta la previsión de Seguridad para la tecnología. El interruptor queda en el código, apagado.
- Cada unidad de recurso renovable da T unidades de Energía (1, 2, 3, 4...) en las líneas base. k! queda solo como escenario del OFAT.
- Una persona que tiene destino no da pasos al azar.

**Corrección comprobada.** En 1,000 días, con una semilla y las tres ramas, hubo 3,310 días en que alguien no avanzó por su velocidad. En ninguno dio después un paso al azar. La misma corrección aplica a quien llega a su destino y no obtiene nada: se queda ahí y al día siguiente revisa su destino.

**Las líneas base nuevas, con los dos tipos de tolerancia.** Pruebas de 1,000 días, una semilla, 1,000 unidades de Seguridad en los parches. Cada celda va en orden: sin motor de muerte (159) / monoanclada (166) / bianclada (170).

| Qué se midió | Tolerancia a todas las edades | Solo desde los 12 años |
| --- | --- | --- |
| Muertes en 1,000 días (número) | 2 / 28 / 35 | 1 / 35 / 43 |
| Nacimientos en 1,000 días (número) | 66 / 1 / 10 | 65 / 8 / 19 |
| Personas vivas al día 1,000 | 164 / 73 / 75 | 164 / 73 / 76 |
| Social promedio por persona viva al final (unidades de Social) | 1.3 / 0.4 / 1.7 | 151 / 144 / 214 |
| Vivos con Seguridad mayor que cero, días 901 a 1,000 (%) | 1.4 / 5.2 / 9.5 | 2.0 / 4.4 / 7.0 |

La meta extendida corrige las llegadas sin poder pagar, pero no la falta de Seguridad: casi nadie la conserva después del segundo año.

**Pendiente:** mi aprobación de la ronda 51 y agregar k! al lanzador del OFAT definitivo.

---

### 23 dic 2026 (tarde): nueva meta de Energía, previsión para la tecnología y un crecimiento sin freno

**Descuentos en unidades enteras.** Pregunté si en algún lugar se descuentan unidades enteras de Energía o de Seguridad a las personas. Claude lo leyó en el código: sí en la Seguridad que una persona vende de la que ya tenía, y en la dote del parto (10 unidades de Energía y hasta 8 de Seguridad). Quien extrae Seguridad en la era 0 paga 1 unidad entera de Energía por cada unidad de Seguridad. El metabolismo, la caminata, la tecnología, el hacinamiento, los regalos y la lactancia se descuentan en fracciones.

**Lo que decidí:**

- La persona sale a comprar Seguridad cuando su Energía alcanza para su umbral, el precio de 1 unidad de Seguridad en el parche que eligió, la caminata y el metabolismo de los días de camino. Si no cubre su necesidad, antes de volver a salir junta la meta completa.
- La tecnología entra en la meta desde la era 0, para tener un solo mecanismo.
- Los regalos siguen con la regla actual. Solo los padres están obligados a dar satisfactores a los menores. La cascada sigue en sus propios términos.
- El ahorro del parto queda sin protección en las tres líneas base.
- El Social alto de los menores se queda así.
- El precio e^τ se queda así, a falta de un mecanismo o parámetro válido y congruente.
- La Seguridad transmutada se explica en la tesis como un servicio que no reduce los parches.

**Curiosidad que quiero conservar.** Proteger el ahorro del parto debiera aumentar la población y sucedió lo contrario. La misma Energía paga la Seguridad que mantiene viva a la persona. *Primum vivere* (primero, vivir).

**La meta funciona, pero destapó un problema.** Pruebas de 1,000 días, una semilla, 1,000 unidades de Seguridad en los parches. Cada celda va en orden: sin motor de muerte (159) / monoanclada (166) / bianclada (170).

| Qué se midió | Meta anterior, con k! | Meta nueva, con k! | Meta anterior, con T | Meta nueva, con T |
| --- | --- | --- | --- | --- |
| Llegadas a un parche sin poder pagar 1 unidad de Seguridad (número) | 219 / 99 / 108 | 58 / 29 / 26 | 207 / 96 / 103 | 63 / 12 / 11 |
| De ellas, por el gasto del trayecto (número) | 146 / 55 / 65 | 9 / 4 / 7 | 151 / 54 / 69 | 7 / 2 / 1 |
| Muertes en 1,000 días (número) | 9 / 20 / 28 | 0 / 3 / 10 | 10 / 23 / 28 | 3 / 27 / 32 |
| Energía por adulto al día 730 (mediana, unidades de Energía) | 25 / 48 / 42 | 1,430 / 200 / 397 millones | 24 / 44 / 31 | 45 / 50 / 56 |
| Era global al día 1,000 | 3 / 4 / 4 | 20 / 16 / 17 | 3 / 4 / 3 | 3 / 4 / 4 |

Con k!, las pocas muertes no son una mejora. Desde la era 6, una unidad de recurso renovable da 720 unidades de Energía (6!) y una unidad de Seguridad cuesta 403 (e^6). Cada era abarata la siguiente y la Energía crece sin freno. La meta anterior lo ocultaba, porque nadie juntaba Energía suficiente para llegar a la era 6. Con un rendimiento igual a T (2, 3, 4...) no ocurre.

**Previsión para la tecnología.** Sola cambia poco: provocó de 23 a 39 extracciones de Seguridad por corrida, y las extracciones de Energía hechas con tecnología subieron medio punto porcentual o menos. Junto con la meta nueva no se puede separar del crecimiento sin freno.

**Personas con destino que no se mueven.** Señalé que eso no debiera suceder. La causa es la velocidad por edad: desde los 45 años no siempre dan el paso del día. No avanzaron en 4.0 % de los intentos entre 45 y 64 años y en 9.3 % desde los 65, casi lo esperado. Ningún menor de 45 años dejó de avanzar. Apareció un defecto: en 94 % de esos casos la persona da después un paso al azar y gasta Energía en él. Claude propone quitar ese paso. Está sin corregir, en espera de mi aprobación.

**Extraer juntos da Social.** Confirmado: quienes extraen del mismo parche el mismo día tienen un encuentro social. Hubo de 1,842 a 2,261 encuentros así por corrida de 1,000 días. Lo Social recibido puede ser positivo o negativo, según la memoria de cada par.

**Pendiente:** decidir si el rendimiento de la tecnología deja de ser k!. La ronda 51 no se ha corrido.

---

### 23 dic 2026 (mediodía): tolerancia desde los 12 años, Gini según la abundancia y dudas de la nueva meta de Energía

**Decidí:**

- Conservar la tolerancia (no volver a buscar una necesidad apenas baja de su umbral), pero solo desde los 12 años. Un niño come varias veces al día y depende de otros.
- Conservar k! como la Energía que rinde cada unidad de renovable, declarado como supuesto.
- Conservar la base e para el precio de la Seguridad y usar la de Fibonacci como contraste en el OFAT.
- El Gini debe reportarse según la abundancia de recursos en el medio e ir a la tesis.
- Describir el precio de la Seguridad como costo más recargo con respuesta a la demanda, no como equilibrio de oferta y demanda.
- No correr la ronda 51 hasta ver la prueba de la nueva meta de Energía y aprobarla.

**Tolerancia desde los 12 años, medido.** Interruptor `TOLERANCIA_EDAD_MINIMA`, prueba de 1,000 días con una semilla, 100 personas al inicio y 1,000 unidades de Seguridad en los parches. Sirve para ver el mecanismo, no para concluir sobre la población.

| Rama | Regalos de Energía a menores de 12 años que ellos buscaron (número en 1,000 días), tolerancia a todas las edades → desde los 12 | Social promedio por persona viva al final (unidades de Social) | Personas vivas al día 1,000 |
| --- | --- | --- | --- |
| Sin motor de muerte (159) | 1,246 → 15,652 | 0.7 → 98.5 | 156 → 152 |
| Monoanclada (166) | 414 → 7,907 | 0.7 → 150.1 | 82 → 80 |
| Bianclada (170) | 380 → 10,569 | 1.0 → 161.9 | 78 → 101 |

- **El mecanismo se confirmó:** los menores vuelven a pedir a diario y lo Social reaparece.
- **Falta saber si salva a la población.** Eso solo lo dicen las corridas de 10 años.
- **Problema que queda:** el Social pasa de casi 0 a cientos de unidades en los menores, contra un umbral de unas 12. Ninguno de los dos extremos es realista.

**Por qué hay días en que se busca Energía y no se extrae, medido en las mismas pruebas.** De 64 a 71 % de los días en que un adulto busca Energía terminan sin extraer. De esos días, 84 a 85 % la persona va en camino al parche, 13 a 14 % llega y el parche no tiene una unidad disponible, y cerca de 2 % tiene destino pero no se mueve.

**Llegadas a un parche sin poder pagar 1 unidad de Seguridad, medido en 10 años.** Yo propuse que lo que falta corregir es el gasto del trayecto. En la ronda 49 fue la causa de 76 a 96 % de esas llegadas. En la ronda 50 fue la causa de 60 a 90 %, salvo en la bianclada con 1,000 unidades de Seguridad, donde pesó más el precio (64 % contra 36 %).

**Gini según la Seguridad de los parches, medido en la ronda 49.** Último año de corridas de 10 años, 4 semillas por celda, en el orden sin motor de muerte (159) / monoanclada (166) / bianclada (170).

| Unidades de Seguridad en los parches, al inicio y en cada relleno | Gini de la Seguridad, solo días en que alguien tiene | Gini de la Energía | Personas vivas con Seguridad mayor que cero (%) |
| --- | --- | --- | --- |
| 1,000 | No interpretable: casi nadie tiene | 0.18 / 0.18 / 0.16 | 0.1 / 0.7 / 0.5 |
| 10,000 | 0.97 / 0.93 / 0.96 | 0.16 / 0.20 / 0.18 | 4.4 / 9.5 / 6.4 |
| 1,540,000 | 0.88 / 0.28 / 0.54 | 0.15 / 0.17 / 0.17 | 16.2 / 89.1 / 59.0 |

La abundancia de Seguridad en el medio baja la desigualdad de Seguridad entre las personas, sobre todo en 166 y 170. La de Energía casi no cambia. El 21 de diciembre dejé fuera el Gini material como dato de validación. Eso no cambia: aquí es un resultado del modelo, no una comparación con sociedades reales.

**Lo que recupero de mis conversaciones laterales sobre la Seguridad:**

- La escasez del medio causa escasez en las personas, y actúa a través del precio. Un parche agotado se rellena al instante, pero sube de era y cada unidad de Seguridad cuesta más Energía.
- El precio depende de la cantidad por escalones: sube al agotarse el parche y no cambia dentro de una misma era.
- Se vende poca Seguridad entre personas: de 75 a 88 ventas en 1,000 días, y la mayoría es Seguridad transmutada (el vendedor la produce con Energía).
- Aun con 1,540,000 unidades de Seguridad en los parches, 84 % de las personas vivas en 159 y 41 % en 170 no tienen Seguridad en el año 10. La causa no está comprobada.

**De dónde sale la base e del precio.** En una conversación lateral Claude dijo que no conocía ninguna fuente para el 2.7. Fue un error: la referencia ya estaba en esta bitácora desde el 20 de diciembre. Cook (1971, p. 136) da la energía total que usa una persona al día en seis etapas históricas: 2, 5, 12, 26, 77 y 230 miles de kilocalorías. De una etapa a la siguiente se multiplica por 2.58 (media geométrica) o por 2.55 (recta ajustada al logaritmo, con un intervalo de 95 % de 2.35 a 2.75). El valor de e, 2.72, cae dentro. El de Fibonacci, 1.618, queda fuera. Tres cuidados:

- Son solo seis cifras de un autor, así que el intervalo es orientativo.
- Cook mide consumo de energía por persona, no el precio de un recurso. Es una analogía.
- El número depende de en cuántas etapas se divida la historia. Haberl y colegas (2011) usan tres: 10 a 20 gigajoules por persona al año en cazadores-recolectores, 40 a 70 en sociedades agrarias y 150 a 400 en industriales. Con los puntos medios, cada paso multiplica por unas 4. Falta leer ese artículo completo antes de citarlo en la tesis.

**Cómo se calcula el factor ×1,540 de la capacidad de la Tierra.**

1. **Cuántas personas podría sostener la Tierra.** Un metaanálisis (un estudio que combina muchas estimaciones) da 7,700 millones de personas como mejor cifra, con un rango de 650 millones a 98,000 millones de personas.
2. **Cuántas personas había al inicio.** El modelo empieza en la era 0. La comparo con la población mundial hacia el año 10,000 a. C., estimada entre 1 y 10 millones de personas. Uso 5 millones.
3. **La división.** 7,700 millones ÷ 5 millones = 1,540 veces. La Tierra podría sostener 1,540 veces la población de entonces.
4. **Aplicarlo al modelo.** 1,000 unidades de Seguridad en los parches × 1,540 = 1,540,000 unidades de Seguridad, al inicio y en cada relleno. Es `NO_RENOVABLES_FACTOR` = 1,540.
5. **Si cambia el supuesto.** Con 10 millones de personas iniciales el factor es ×770. Con 1 millón es ×7,700. Con la población mundial de hoy, unos 8,200 millones, sería 7,700 ÷ 8,200 = 0.94, casi ×1.

Es una analogía, no una medición. La capacidad de la Tierra se mide en personas y aquí se usa como proporción para la Seguridad. Las 100 personas iniciales del modelo hacen el papel de toda la humanidad de entonces.

**Propuse una nueva meta de Energía** (cuánta Energía junta una persona antes de dejar de buscarla) que sume su umbral de Energía, el ahorro para el parto, toda la Seguridad que le falta y el gasto del trayecto. Todavía no se programa: Claude expuso primero sus dudas. También quedó por programar la previsión de Seguridad para pagar la tecnología.

#tolerancia #gini #precio #Cook #capacidadTierra #metaEnergia

---

### 23 dic 2026 (mañana): ronda 50, sin proteger el ahorro del parto

**Qué corrió:** pilotos 301 a 306, 24 corridas de 10 años con 100 personas al inicio y 4 semillas por piloto. Todas terminaron sin errores. Son iguales a la ronda 49, salvo que la Energía ahorrada para el parto sí se puede gastar en Seguridad.

Cada celda es la media de 4 semillas, en este orden: sin motor de muerte (159) / monoanclada (166) / bianclada (170).

| Unidades de Seguridad en los parches, al inicio y en cada relleno | Personas vivas al final, con el ahorro del parto protegido (ronda 49) | Personas vivas al final, sin protegerlo (ronda 50) |
| --- | --- | --- |
| 1,000 | 242 / 8 / 21 | 235 / 19 / 22 |
| 10,000 | 221 / 30 / 58 | 240 / 83 / 112 |

- **La protección del parto no explica el desplome con 1,000 unidades de Seguridad.** Claude había propuesto esa causa y la ronda la descartó. Con 10,000 unidades de Seguridad la protección sí hace daño.
- **Pista nueva, medida:** las personas mayores de 12 años casi se quedan sin lo Social. En el año 10 la mediana es de 0.4 unidades de Social en 166 y de 2.8 en 170. En la ronda 48 era de 420 y 558.
- **De dónde viene, medido en las pruebas de la tolerancia (1,000 días, una semilla):** con la tolerancia, los menores piden Energía muchas menos veces (de 7,881 a 440 peticiones atendidas en 166). Reciben casi la misma Energía, pero hay menos de la mitad de los encuentros, y en los encuentros se gana lo Social.
- **Falta probar a 10 años** que ese cambio es el que sube las muertes y baja los nacimientos.

#ronda50 #parto #tolerancia #social

---

### 23 dic 2026 (madrugada): resultados de la ronda 49

**Qué corrió:** pilotos 292 a 300, 36 corridas de 10 años con 100 personas al inicio y 4 semillas por piloto. Todas terminaron sin errores. Llevan todos los cambios del 22 y 23 de diciembre, sin tope por necesidad y con el ahorro del parto protegido.

Cada celda es la media de 4 semillas, en este orden: sin motor de muerte (159) / monoanclada (166) / bianclada (170).

| Unidades de Seguridad en los parches, al inicio y en cada relleno | Personas vivas al final | Vivos con Seguridad mayor que cero en el año 10, en % | Cambios de era global en 10 años |
| --- | --- | --- | --- |
| 1,000 (línea base) | 242 / 8 / 21 | 0.1 / 0.7 / 0.5 | 3.8 / 2 / 2 |
| 10,000 | 221 / 30 / 58 | 4.4 / 9.5 / 6.4 | 1.5 / 1 / 1 |
| 1,540,000 (capacidad de la Tierra) | 231 / 115 / 186 | 16.2 / 89.1 / 59.0 | 0 / 0 / 0 |

- **Con 1,000 unidades de Seguridad, 166 y 170 casi se extinguen.** En la ronda 48 terminaban con 71 y 122 personas. La causa más probable es proteger el ahorro del parto, porque en las pruebas de 1,000 días ese cambio subió las muertes a más del doble. La ronda no lo prueba, porque mezcla varios cambios.
- **Casi nadie usó tecnología:** 0.01 % o menos de las extracciones de Energía en los nueve pilotos.
- **Con 1,540,000 unidades de Seguridad** la población crece 1.9 % al año en 166 y 6.9 % en 170, contra una referencia de 1 % al año.

#ronda49 #seguridad #parto #ofat

---

### 23 dic 2026 (madrugada): Seguridad sin tope por necesidad y ahorro del parto protegido

**Decisiones mías.**

- Quito el tope por necesidad al extraer Seguridad, en todas las eras y con interruptor. La persona puede sacar de un parche más unidades de Seguridad que las que le faltan para su umbral.
- Protejo la Energía ahorrada para el parto: con ella no se compra Seguridad.
- Al volver a buscar Seguridad después de atender otra necesidad, la persona elige parche o vendedor de nuevo, con los precios de ese día.
- La ronda 49 corre sin el tope.

**Medido por Claude (1,000 días, una semilla, no es piloto).** En orden: sin motor de muerte (159), monoanclada (166) y bianclada (170).

| Versión probada | Muertes en 1,000 días (159 / 166 / 170) | Extracciones de Energía hechas con tecnología, en % (159 / 166 / 170) |
| --- | --- | --- |
| Antes de los cambios, con tope | 3 / 19 / 24 | 1.9 / 5.6 / 5.4 |
| Solo sin tope | 4 / 24 / 24 | 6.9 / 10.8 / 10.2 |
| Sin tope y con el ahorro del parto protegido | 5 / 53 / 50 | 0 / 0 / 0 |
| Los tres cambios, sin tope | 12 / 48 / 51 | 0 / 0 / 0 |
| Los tres cambios, con tope | 13 / 48 / 54 | 0 / 0 / 0 |

- **Quitar el tope** casi duplica el uso de tecnología en 166 y 170.
- **Proteger el ahorro del parto** sube las muertes a más del doble en 166 y 170, porque queda menos Energía para comprar Seguridad. Está por decidir si se conserva.
- **La reserva de Seguridad para la tecnología** ya no interviene al extraer. Solo la usa el vendedor, que la conserva antes de vender.

**Ronda 49 lanzada:** pilotos 292 a 300, tres ramas por tres cantidades de Seguridad en los parches (1,000, 10,000 y 1,540,000 unidades de Seguridad), 4 semillas y 10 años.

#seguridad #parto #tecnologia #ronda49

---

### 23 dic 2026 (medianoche): qué es la Energía, recursos iniciales en el OFAT y por qué no alcanza para la Seguridad

**Decisiones mías.**

- La Energía es comida, grasa corporal y riqueza juntas. El modelo no las distingue. Los 105 días de reserva no se comparan con la comida almacenada de los hadza.
- Sustituir el umbral de Energía por tasas de consumo queda como trabajo futuro.
- Que la Seguridad se encarezca es correcto: cuesta más extraer y refinar petróleo para hacer ropa de nylon que usar lino o pieles. No busco abaratarla.
- La cantidad inicial de no renovables es factor del OFAT. Parámetro nuevo: `NO_RENOVABLES_FACTOR`, línea base ×1. Los demás niveles están por decidir.
- Las tolerancias son línea base.
- Aprobé la regla de prever la reserva de Seguridad para la tecnología. Falta resolver sus dudas antes de programarla.

**Medido (1,000 días, una semilla, no es piloto).** En orden: sin motor de muerte (159), monoanclada (166) y bianclada (170).

- **Por qué no alcanza para pagar:** el precio subió después de elegir el destino en 85, 81 y 87 % de los casos. Solo el gasto del camino explica 15, 19 y 13 %. El destino se había elegido 31, 17 y 25 días antes (mediana).
- **La reserva no se redondea a cero.** Casi nunca se compra porque no alcanza: entre quienes tienen tecnología t = 4, solo en 1.5, 5.5 y 4.6 % de las extracciones de Seguridad la persona tenía Energía para pagar más unidades de Seguridad que las que le faltaban para su umbral.
- **Energía extraída por día de búsqueda** de un adulto que ahorra para comprar Seguridad: 0.82, 0.92 y 0.91 unidades de Energía por día de búsqueda, incluidos los días en que no extrajo nada.
- **50 veces más no renovables:** ningún cambio de era en 1,000 días (antes tres), y del 97 al 100 % de los vivos con Seguridad (antes del 4 al 6 %). Los parches y las extracciones funcionan. Lo que frena es el precio.
- **Efecto por revisar:** en la era 0 la extracción de Seguridad no tiene tope por necesidad, y con 50 veces más recursos cada persona viva tiene al final, en promedio, de 42 a 199 unidades de Seguridad, contra un umbral de unas 16 unidades de Seguridad por adulto.

#energia #seguridad #ofat #eras #tolerancia

---

### 22 dic 2026 (noche): tolerancia de Maslow y para qué sirve el simulador

**El problema.** Estar un poco debajo del umbral no es pasar hambre, pero el modelo lo trataba como urgencia. Pedí confirmar en Maslow (1943) si hay tolerancia y, si coincidía, aplicarla a todas las necesidades.

**Lo que dice Maslow (leído en el artículo, pp. 388-389).** Una necesidad no tiene que cubrirse al 100 % para que aparezca la siguiente. Da un ejemplo: 85 % fisiológicas, 70 % seguridad, 50 % afecto, 40 % autoestima y 10 % autorrealización. Él mismo llama arbitrarias a esas cifras. No dice nada de esperar a bajar de un porcentaje para volver a buscar: esa regla es de este trabajo.

**Lo que se aplicó.** `TOLERANCIA_NECESIDADES` = 0.85, 0.70, 0.50 y 0.40 (Energía, Seguridad, Social, Estima). La persona llena la necesidad hasta su umbral y no vuelve a buscarla hasta que baja de esa fracción. Es línea base en la rama sin motor de muerte (159), la monoanclada (166) y la bianclada (170).

**Prueba de código (1,000 días, una semilla, no es piloto).** Días-persona dedicados a buscar Energía: de 70 a 46 % (159), de 63 a 53 % (166) y de 64 a 47 % (170). Días con todo cubierto: de 5 a 11 %, de 9 a 19 % y de 9 a 19 %. La Seguridad no mejora: en los últimos 100 días solo la tiene del 4 al 6 % de los vivos, casi igual que antes (5 a 7 %). Apagada, la opción da los mismos resultados que el código anterior.

**Mi postura.** El objetivo no es abaratar la Seguridad ni balancear los flujos, es apegar el simulador a la realidad: lo que da seguridad cambia con el tiempo y es cada vez más caro. Claude coincide y propone revisar la velocidad de las eras, no el precio. Queda por decidir.

**Literatura.** Se bajaron de la carpeta Maslow/Artículos de Drive 16 PDF a `docs/literatura/`. Tres pasan del límite de 10 MB de la conexión y faltan: Epstein y Axtell (1996), AgentSociety (2025) y el manual de técnicas demográficas.

#maslow #tolerancia #seguridad #eras #literatura

---

### 22 dic (tarde): paquetes de Kurzweil, umbral congelado y piso del metabolismo

Decidí cuatro cambios. Los tres primeros aplican en las tres ramas vigentes.

- **Extracción con paquetes de Kurzweil, nueva línea base.** Cada unidad que se extrae de un renovable da k! de Energía, donde k es la era de la persona que puede pagar. No se extraen más unidades, así que el parche no se agota más rápido. Se paga con Seguridad: k días del consumo metabólico de Energía, ya sin el 4/5. Sustituye a la multiplicación por T, y nunca operan las dos a la vez.
- **Umbral congelado.** Encontré un error: el umbral cambiaba todos los días en que la necesidad seguía cubierta. Lo correcto es que cambie una sola vez y se quede quieto mientras la persona busca una necesidad superior. Vuelve a poder cambiar cuando la necesidad cae bajo su umbral por el gasto. El propio aumento no habilita otro.
- **Metabolismo.** Cambia solo cuando esa regla cambia el umbral de Energía. Los regalos mueven los umbrales, 1 a 1, pero no el metabolismo. Nunca baja de 0.18.
- **Descartado: k = t (1, 2, 3...).** En una prueba de código de 1,000 días la economía se disparó: hasta 38 eras, precios enormes y 78 muertes por hambre en la rama sin motor de muerte.

Prueba de código con todo junto (1,000 días, una semilla, no es piloto):

| Rama | Vivos, multiplicación por T | Vivos, Kurzweil | Era máxima, ambas |
| --- | --- | --- | --- |
| 159, sin motor de muerte | 158 | 156 | 4 |
| 166, monoanclada | 78 | 78 | 4 |
| 170, bianclada | 103 | 95 | 4 |

Con k = era ya no se dispara en 1,000 días. El umbral de Energía cambia ahora una vez cada 19 a 33 días por persona. La Seguridad sigue faltando: en los últimos 100 días solo entre 5 y 7 % de los vivos tiene algo. Falta comprobar a 10 años si el desplome de la ronda 48 desapareció.

---

### 22 dic (mediodía): tecnología pagada con Seguridad y ronda 48

Corregí mi decisión de la mañana: usar la tecnología se paga con Seguridad, no con Energía. El costo es el consumo metabólico diario de Energía, por la era tecnológica, por 4/5. La reserva de Seguridad vuelve a estar activa. Aprobé la ronda 48: pilotos 286 a 291, las tres ramas con base e y con base Fibonacci, 4 semillas, 10 años. Terminó completa, sin días duplicados.

Claude encontró dos cosas:

- **La Seguridad se acaba desde el segundo año, porque no se puede pagar.** Con base e, el precio medio por unidad en los parches pasa de unas 3 de Energía en el primer año a entre 50 y 71 desde el quinto. Una persona obtiene entre 0.2 y 0.8 de Energía al día en los primeros cinco años. En el décimo año, entre 0 y 2 % de los vivos tiene algo de Seguridad. En la ronda 47 pasaba lo mismo.
- **La economía se desploma en la monoanclada y en la bianclada.** Con base e, el metabolismo mediano baja de 0.18 a cerca de 0.01 y la Energía obtenida por persona cae de unas 0.7 a unas 0.03 al día. En la ronda 47 el metabolismo se quedó en 0.18. Claude deduce que viene de la regla nueva: el metabolismo cambia con el PIB cada día que cambia el umbral de Energía. Si baja el PIB, la gente necesita menos, extrae menos y el PIB baja más. Falta probarlo aislando ese cambio.

---

### 22 dic (madrugada): correcciones de la revisión y tecnología pagada con Energía

Le pedí a Claude corregir los puntos de la revisión. Todo va directo, sin interruptor.

- **Paso por edad:** no cambia. El costo del paso ya se multiplica por el factor de edad, así que se puede asumir que a los bebés los cargan.
- **Comisión:** quitada en todo el código. No había justificación en los textos del proyecto.
- **Herencia:** Energía y Seguridad completas, en partes iguales entre los hijos vivos. Sin hijos vivos, a los parches. Social y Estima se pierden.
- **Hacinamiento:** la familia inmediata no cuenta: padres, pareja, hijos menores y hermanos menores.
- **Metabolismo:** ya no crece por cruce de umbral. Cambia, según el PIB, el día que cambia el umbral de Energía, y los otros tres satisfactores cambian en proporción.
- **Herencia y umbral:** la Energía heredada no sube el umbral. La Seguridad heredada lo sube en la fracción de vida que le falta al heredero si viviera tanto como el fallecido.
- **Tecnología:** decidí que el costo de usarla sea el consumo metabólico diario de Energía multiplicado por la era tecnológica. Ya no se paga con Seguridad, así que la reserva de Seguridad deja de hacer falta.
- **Contador del paso:** ahora suma solo lo que de verdad se gastó.

Claude midió con una prueba de código de 1,000 días y una semilla (no es piloto), comparando el código de la mañana con todos los cambios juntos.

| Rama | Vivos al final, antes | Vivos al final, todo junto | Muertes, antes | Muertes, todo junto | Era máxima, antes | Era máxima, todo junto |
| --- | --- | --- | --- | --- | --- | --- |
| 159, sin motor de muerte | 166 | 165 | 0 | 1 | 3 | 5 |
| 166, monoanclada | 79 | 89 | 25 | 15 | 4 | 5 |
| 170, bianclada | 94 | 106 | 27 | 16 | 4 | 5 |

La Seguridad media de los vivos al final sigue entre 0.00 y 0.05 en las tres ramas, igual que antes. La falta de Seguridad no venía de la tecnología. Entre 61 y 73 % de las extracciones usan una tecnología menor que la propia, pero ahora es por elección: la tecnología más alta no les da Energía útil extra, porque solo sacan lo que les falta. Con una sola semilla, las diferencias no se atribuyen a los cambios. Los pilotos anteriores, incluida la ronda 47, ya no representan al código.

---

### 21 dic (noche, 6): la reserva de Seguridad también en la extracción

Aprobé corregir el error principal de la revisión. Ahora, al extraer Seguridad, la persona saca también las unidades que cobra su tecnología (T−1), igual que cuando elige el parche. Claude midió antes y después con una prueba de código de 1,000 días y una semilla (no es piloto).

| Rama | Tecnología no pagada antes | Tecnología no pagada después | Vivos al final antes | Vivos al final después |
| --- | --- | --- | --- | --- |
| 159, sin motor de muerte | 77 % | 77 % | 165 | 166 |
| 166, monoanclada | 68 % | 69 % | 76 | 79 |
| 170, bianclada | 71 % | 69 % | 86 | 94 |

La corrección era necesaria pero casi no mueve la cifra. En 1,000 días se extraen de 3,000 a 4,000 unidades de Seguridad, mientras que hay de 18,000 a 25,000 extracciones de Energía que cobran tecnología. El cuello de botella no es el tope: es que nadie sale a buscar Seguridad para pagar la tecnología, porque la reserva no es una necesidad. Eso es el hueco número 6 de la revisión y requiere decisión de diseño.

---

### 21 dic (noche, 5): revisión línea por línea del simulador

Le pedí a Claude revisar todo el código, línea por línea. Leyó el simulador completo (17,520 líneas) buscando errores, huecos de diseño, diferencias entre el diseño y el código y casos raros. Encontró un error importante, ocho puntos de diseño que cambian resultados y unos veinte detalles menores. No programó ningún arreglo. Solo limpió los comentarios que todavía decían «0.08·κ», sin cambio de comportamiento. (L) significa leído en el código y (M) medido en una corrida.

#### Lo que cambia resultados, del más grave al menos grave

| Número | Qué pasa | Tipo | Fuente | Lo que recomienda Claude |
| --- | --- | --- | --- | --- |
| 1 | La reserva de Seguridad para pagar la tecnología (T−1 unidades) se cuenta al elegir el parche, pero al extraer el código recalcula su propio tope sin la reserva y recorta. El destino promete más de lo que da. Explica por qué la tecnología no pagada bajó solo de 78 % a 77 %. | Error | L y M | Sumar la reserva también al tope de la extracción. Es una línea y va directa, sin interruptor, porque es corrección. |
| 2 | Las tres ramas usan velocidad «marcha», que vale 1 desde el nacimiento hasta los 45 años. Un bebé camina solo, a la velocidad de un adulto, y extrae por su cuenta. Nadie lo lleva. | Hueco | L y M | Decidir cómo se mueven los menores: seguir a la madre hasta cierta edad o velocidad reducida en la infancia. Es diseño, con interruptor. |
| 3 | La comisión por recibir, por extraer y del mercado es la misma variable que el metabolismo (0.18). Al calibrar el metabolismo a 0.18, las comisiones se triplicaron (el comentario dice 0.05). | Acople | L | Separar la comisión del metabolismo o declararlo en la tesis. |
| 4 | Herencia: sin KillSwitch solo se hereda lo que está sobre el umbral. Hasta 20 de Energía y 16 de Seguridad del muerto desaparecen. | Hueco | L | Confirmar si es lo deseado. Si no, heredar todo. |
| 5 | Al parir, la madre gana Social y Estima igual a (hijos que ha tenido + 1) × 10, contando a los hijos muertos. Con el sexto hijo gana 60. | Diseño por confirmar | L | Contar solo hijos vivos, como ya hace la dote. |
| 6 | La necesidad de Seguridad se activa solo bajo el umbral. Quien está en su umbral pero no tiene la reserva para su tecnología no sale a buscarla. La meta de ahorro tampoco incluye la reserva. | Hueco | L | Va junto con el número 1. |
| 7 | Hacinamiento «mismo parche»: dos personas en la misma celda pierden Seguridad. Una madre con su bebé en la misma celda se castiga a sí misma. | Hueco por confirmar | L | Medir con el Analytics cuánta Seguridad pierden las familias por esto. |
| 8 | Cruces de umbral: cada cruce hacia arriba da Estima y sube el metabolismo. Medido en la ronda 47 a 10 años: 4 a 9 cruces por adulto al año y 13 a 16 por menor al año. No es un vaivén diario. | Diseño | M | Sin urgencia. |
| 9 | Con UMBRAL_SUMA_REGALOS, la herencia y la dote también suben el umbral, para siempre. Quien hereda 30 de Energía queda con umbral 30 más alto. | Diseño por confirmar | L | Confirmar si la herencia debe contar como regalo. |

#### Casos raros que no ocurren en las líneas base

- Con KillSwitch encendido, el costo del parto puede dejar la Energía negativa.
- Con TAU_PARCHES_FIJO y ESCASEZ_ERAS juntos, el mercado entre personas nunca vuelve a cerrar.
- Con MuerteProb encendido y ProbabilidadReproduccion apagado aparece una variable sin valor.

#### Detalles menores

- Cálculos que corren y nadie usa: el multiplicador población contra semilla, Rm y Rr emergentes cada 7 días, el umbral de densidad en modo «mismo parche» y dos funciones que nunca se llaman.
- El registro de términos de la fórmula solo guarda 7 de los términos vigentes.
- El paso al azar no aplica la velocidad por edad ni el hacinamiento.
- El contador de Energía gastada al caminar suma el paso completo aunque la persona tenga menos. Por eso los días sin comer del Analytics salen un poco cortos, en contra de lo que se quiere probar.
- Los paquetes de renovables valoran la tecnología con una regla distinta a la de la extracción normal.
- Cuatro parámetros tienen un valor por omisión distinto dentro del modelo y en la lista general. Hoy no afecta porque la corrida parte de la lista general.
- El registro de rachas de destino crece sin límite y el conteo de fértiles es cuadrático.

#### Lo que Claude comprobó que está bien

- El orden diario: los recién nacidos no actúan el día que nacen y los muertos no actúan después de morir.
- El umbral solo crece si la necesidad estuvo cubierta ayer y hoy.
- El presupuesto de compra no deja al comprador bajo su umbral.
- La extracción no renovable no deja Energía negativa.
- La regeneración de renovables no pasa de la capacidad de su era.
- Padres iniciales con al menos 15 años de diferencia.
- El peso 0.64 del costo vectorial (0.8 de Seguridad gastada por su peso 0.8) es el mismo de antes de quitar κ.

---

**21 dic (noche, 4): revisión nocturna del código (Claude).**

- **Errores escondidos: no hay (medido).** Claude corrió una copia del simulador que cuenta cada vez que se atrapa un error, en las tres ramas a 1,000 días. Ninguno saltó durante la simulación. La población quedó igual que en la corrida normal: 165, 76 y 86.
- **Un error de Claude, ya corregido.** Al quitar κ quedó una línea que usaba una variable borrada. Solo se ejecuta con el costo vectorial de caminar, que está apagado en las tres ramas y en el OFAT, así que no cambió ningún resultado. Lo encontró una revisión automática del código.
- **Detalles sin efecto en las líneas base (leídos en el código):** nombres con subíndices (Rₘ) que Python guarda distinto y que solo usa la ruta vieja por cuantiles; una combinación de interruptores (muerte sí, reproducción no) que tronaría y nadie usa; y un parámetro de Kaplan-Meier que no se asigna en una ruta que no ocurre. Quedan anotados en el changelog. Arreglarlos sería parte de la optimización general.

---

**21 dic (noche, 3): consumo metabólico, base de las eras y limpieza.**

✍ **Edgar, 21 dic: consumo de Seguridad**

*“No hay información en la literatura para calcular el consumo de seguridad, por eso usé mi interpretación del consumo con base en maslow (así debe quedar en la tesis)”*

✍ **Edgar, 21 dic: el 0.18 y el 0.144**

*“El 0.18 se confirma como consumo energético metabólico, los demás satisfactores deben consumirse metabólicamente en proporción 5:4:3:2 (o sea, la seguridad se consumo en 0.144 metabólicamente por día).”*

✍ **Edgar, 21 dic: base de las eras**

*“Conservemos la base e en todas las líneas base y Fibonacci para comparar en el OFAT”*

- **Días sin comer en el Analytics.** Sin pilotos especiales: el Analytics calcula el gasto de Energía por persona al día y cuántos días tarda la reserva de 20 en llegar a cero. Ronda 47 a 1,000 días: 80 días en la rama sin motor de muerte (tiene muchos niños), 64 en la monoanclada y 68 en la bianclada. La referencia es de unos 60.
- **Tesis.** Dice que el consumo de Seguridad, Social y Estima es mi interpretación de la pirámide porque la literatura no da con qué calcularlo. El código ya consumía 0.18 y 0.144, así que no cambia nada.
- **Base de las eras.** e en las tres líneas base y Fibonacci como E16 del OFAT. Ya estaba así.
- **Limpieza.** Pilotos 22 a 41, calibraciones 235 a 243 y OFAT definitivo (cuyos resultados ya no valen) se quedan solo con sus resúmenes. resultados_simulacion bajó de 8.9 GB a 1.4 GB.
- **Ronda 47 a 10 años:** todavía no la apruebo.

---

**21 dic (noche, 2): revisión del 0.18 y aprobación de pilotos.**

✍ **Edgar, 21 dic: pilotos**

*“En lo sucesivo, antes de correr un piloto, debes indicarme el detalle del mismo incluyendo sus otras opciones y el valor modificado y yo debo aprobarlo”*

✍ **Edgar, 21 dic: el 0.18**

*“Recupera ese cálculo para ver si el 0.18 es correcto.”*

- **De dónde salió el 0.18.** Una persona que bebe agua pero no come sobrevive unos dos meses (Kottusch 2009; huelga de hambre de 1981, de 46 a 73 días). El umbral de Energía (20) es la reserva del cuerpo. Con 0.18, el gasto diario de un adulto (metabolismo más caminar) era de 0.32, y 20 / 0.32 ≈ 62 días.
- **Revisión con la ronda 47 a 1,000 días (medido).** Gasto de Energía por persona al día: 0.25 a 0.26 en la rama sin motor de muerte (77 días), 0.32 a 0.34 en la monoanclada (60 a 63 días) y 0.30 a 0.32 en la bianclada (63 a 67 días). La rama sin motor de muerte da más días porque tiene muchos niños, que gastan menos. Para adultos el 0.18 sigue dando unos dos meses: es correcto.
- **Lo que no dice.** El 0.18 calibra solo la Energía. El 0.144 de Seguridad sale de la proporción 5:4:3:2, no de esta cuenta.

---

**21 dic (noche): κ fuera y limpieza de resultados.**

✍ **Edgar, 21 dic: κ y la pirámide**

*“Quita κ y escribe directo las proporciones 0.8, 0.6 y 0.4, no dará lo mismo. Leer el área de cada nivel de la pirámide como ritmo de consumo es una decisión de diseño mía, y en la tesis hay que presentarla así. No escales”*

✍ **Edgar, 21 dic: limpieza**

*“Borra las carpetas crudas de las rondas 1 a 45, los pilotos 07 a 20 y las calibraciones 224 a 234 y los zip.”*

- **De dónde salió κ (según el changelog).** El 6 oct fijé la proporción 5:4:3:2. El código gastaba una décima parte de eso (0.004, 0.003 y 0.002), y en vez de cambiar los coeficientes se agregó un multiplicador κ = 10. Los parches y las dotes no se escalaron. κ no medía nada.
- **Hecho.** El código usa directo 0.8, 0.6 y 0.4 por cada unidad de Energía. La tesis ya no tiene κ y presenta el 5:4:3:2 como decisión de diseño mía. La oferta no se escala. Claude está comparando el código nuevo con el anterior a 1,000 días en las tres ramas.
- **Limpieza.** Se borraron 220 carpetas y `resultados_simulacion` bajó de 135 GB a 8 GB. Se conservan el OFAT definitivo, las carpetas de resumen, los pilotos 22 a 41, las calibraciones 235 a 243 y la ronda 47.
- **Gini material.** Lo quité como dato de validación.

---

**21 dic (noche): tabla de validación, primera versión, y causa de la falta de Seguridad (Claude).** Decidí quitar el Gini material como dato de validación. Los valores del modelo salen de la ronda 47 a 1,000 días, con las bases nuevas, base e y 4 semillas.

| Dato | Hadza (Blurton Jones 2016) | 159 sin motor de muerte | 166 monoanclada | 170 bianclada | Ancla o validación |
| --- | --- | --- | --- | --- | --- |
| Crecimiento anual | 1.2 a 1.8 % | −0.1 % | −13.1 % | −8.7 % | Ancla (solo en la 170) |
| Supervivencia a los 15 | 0.56 | 0.95 | 0.51 | 0.40 | Validación |
| Nacimientos en 1,000 días (4 semillas) | sin referencia | 274 | 15 | 69 | Solo descriptivo |
| Edad al primer hijo | 19 | 33.6 | 21.4 | 36.7 | Validación (no sirve a 1,000 días) |
| Edad al último hijo | 38 | 54.4 | sin dato | 54.4 | Validación (no sirve a 1,000 días) |
| Intervalo entre nacimientos | 2.81 años | sin dato | sin dato | sin dato | Validación (no sirve a 1,000 días) |
| Mortalidad infantil | 21.8 % | por calcular | por calcular | por calcular | Validación |
| Esperanza de vida al nacer | 32.7 años | por calcular | por calcular | por calcular | Validación |

- **Problema de método.** A 1,000 días solo pueden tener hijos los fundadores, que empiezan con 33.5 años en promedio. Por eso la edad al primer hijo sale en 33 a 37 años y no hay intervalos completos entre nacimientos. Estas filas solo valen con la corrida de 10 años. El crecimiento negativo de la 166 y la 170 sí es una señal: con las bases nuevas, la población con motor de muerte baja.
- **Causa de la falta de Seguridad (medido en el código y en la corrida).** El consumo diario de Seguridad es 0.08 × κ × metabolismo, con κ = 10 y metabolismo 0.18. Eso da 0.144 por día para un adulto: 0.8 de Seguridad por cada 1 de Energía que gasta, que es la proporción 5:4 de la pirámide. Con 36 unidades al nacer, un adulto se queda sin Seguridad en unos 250 días si no repone. La Energía se repone en parches renovables, pero la Seguridad sale de parches finitos que se encarecen con cada era. Por eso la necesidad se gasta casi tan rápido como la Energía mientras la oferta se encarece.
- **El Analytics ya no falla** cuando una semilla no tiene muertes; el simulador no escribe ese archivo en ese caso.

---

**21 dic (noche): reserva de Seguridad para la tecnología y ronda 47 (Claude).**

- **Programada como corrección, sin interruptor.** Cuando la persona extrae Seguridad de un parche, saca también T − 1 unidades para su próxima extracción de Energía, y esa reserva no la vende. Los regalos a menores no cambian.
- **Medido a 1,000 días, con una semilla, sin reserva y con reserva:** las extracciones con tecnología mayor a 1 en las que no alcanzaba la Seguridad para pagar toda la T fueron 78 → 77 % en la 159 (sin motor de muerte), 70 → 68 % en la 166 (monoanclada) y 68 → 71 % en la 170 (bianclada). **La reserva casi no cambia nada.** La razón es que la mayoría no tiene Seguridad: solo entre 3 y 16 % de los vivos tiene más de 0, y casi nadie va a extraerla.
- **Ronda 47:** es la ronda 46 con las bases nuevas, pilotos 274 a 279. Se lanzó primero a 1,000 días y la de 10 años va después. Pedí borrar las carpetas inconclusas de la ronda 46 y se borraron. Queda la 269 (monoanclada), que terminó sus 4 semillas con las bases anteriores.

---

**21 dic (noche): cifras verificadas en los libros de docs/literatura (Claude).** Claude verificó en los libros que subí lo que antes estaba sin verificar. Lo principal no es la sociedad de referencia sino la tabla de validación: los datos que no se usaron para calibrar. La sociedad solo da de dónde salen esos datos.

| Dato | Hadza (Blurton Jones 2016) | Aché, bosque (Hill y Hurtado 1996) | !Kung (Howell 1979) | Uso en el modelo |
| --- | --- | --- | --- | --- |
| Crecimiento anual | 1.56 % predicho (0.0156); observado 1.23 % de 1985 a 2000 y 1.76 % de 1987 a 2000 (p. 173) | cerca de 2 % antes del contacto (p. 123 del PDF) | 0.26 % (r = .0026, antes de 1950, Tabla 11.1) | Ancla |
| Hijos por mujer (TFR) | 6.17 (p. 181) | 8.08 (Tabla 8.1, citado por Blurton Jones) | 4.69 (Tabla 6.1) | Validación |
| Edad al primer hijo (mediana) | 19 (p. 181) | 19.5 (Kaplan et al. 2000) | 19.2 (Kaplan et al. 2000) | Validación |
| Edad al último hijo (mediana) | 38 (p. 181) | 42.1 (Kaplan et al. 2000) | 37.0 (Kaplan et al. 2000) | Validación |
| Intervalo entre nacimientos | 2.81 años de media, 2.45 de mediana (p. 335) | 37.6 meses (Kaplan et al. 2000) | 41.3 meses (Kaplan et al. 2000) | Validación |
| Mortalidad infantil | 21.8 % (p. 181) | sin buscar | sin buscar | Validación |
| Supervivencia a los 15 | 0.5565 (p. 181) | 0.61 (Kaplan et al. 2000) | 0.60 (Kaplan et al. 2000) | Validación |
| Esperanza de vida al nacer | 32.7 años (p. 181) | 37.1 mujeres, 37.8 hombres (citado por Blurton Jones) | 30.0 mujeres, 27.7 hombres (citado por Blurton Jones) | Validación |

- **Los Hadza confirman el ancla.** Su crecimiento, 1.2 a 1.8 % al año, está cerca del 1 % que usa la bianclada. Blurton Jones los llama «close to the median for huntergatherer populations» (p. 179).
- **Problema de método con la desigualdad material.** El 0.36 de Borgerhoff Mulder et al. (2009) para cazadores-recolectores sale de los Lamalera (balleneros con botes y casas) y los Meriam, no de cazadores móviles. Smith et al. (2010, Tabla 5) solo tienen riqueza material de los Lamalera. Para los Hadza no hay Gini material publicado, porque casi no acumulan bienes. Así que la comparación del Gini de Seguridad del modelo con 0.36 es débil y hay que decirlo en la tesis.
- **Kaplan et al. (2015), capítulo de los Tsimane:** Claude lo bajó de la página de Gurven (UCSB) y lo copió a docs/literatura como Kaplan2015_Tsimane_cap12.pdf.

---

**21 dic (noche): mis decisiones.**

✍ **Edgar, 21 dic: ahorro de Seguridad para la tecnología**

*“Simplifiquemos: cuando el agente esté extrayendo seguridad, debe extraer siempre el adicional necesario para su pagar con seguridad el uso de tecnología cuando extraiga energía”*

✍ **Edgar, 21 dic: decisiones pendientes**

*“parches impagables: se queda como parte del modelo. el destino válido como extracción: es corrección, va a todas las líneas base. La información local es la linea base, la información global va para el OFAT. Estima: se queda como está actualmente”*

- **Sociedad de referencia: Hadza.** Lo decidí el 21 dic.
- **Destino válido.** Quedó como corrección permanente en el código, sin interruptor, para todas las ramas.
- **Información local.** Ya es la de las líneas base 159, 166 y 170. La información plena pasa a ser la prueba del OFAT.
- **Ronda 46.** Se detuvo porque corría con las bases anteriores. Se relanza a 10 años con las bases nuevas.
- **Ahorro de Seguridad para la tecnología.** Claude me pregunta cómo lo entendió antes de programarlo.

---

**21 dic (noche): sociedad de referencia, anclas y validación (Claude).** Pedí cambiar los lobos de Isla Royale por una sola sociedad humana de referencia, porque coincidir con las anclas no prueba nada. Claude revisó la literatura. Lo verificado lo comprobó contra el PDF original; lo demás está marcado como sin verificar.

| Dato | Hadza | Aché (bosque) | !Kung | Tsimane | Fuente verificada |
| --- | --- | --- | --- | --- | --- |
| Crecimiento anual | 1.4 a 1.6 % (sin verificar) | sin dato | sin dato | cerca de 3 % (sin verificar; Kaplan et al. 2015 da 3 a 5 % para pueblos amerindios en contacto) | Gurven y Kaplan 2007: promedio de cazadores-recolectores, cerca de 1 % |
| Hijos por mujer (TFR) | 6.1 a 6.2 (sin verificar) | 8 (sin verificar) | 4.7 (sin verificar) | 8.8 (2002-2010) | Kaplan et al. 2015 (Tsimane) |
| Supervivencia a los 15 (mujeres) | 0.58 | 0.61 | 0.60 | sin dato limpio | Kaplan et al. 2000, Tabla 1 |
| Edad al primer hijo | sin dato | 19.5 | 19.2 | sin dato | Kaplan et al. 2000, Tabla 1 |
| Edad al último hijo | sin dato | 42.1 | 37.0 | sin dato | Kaplan et al. 2000, Tabla 1 |
| Intervalo entre nacimientos (meses) | sin dato | 37.6 | 41.3 | sin dato | Kaplan et al. 2000, Tabla 1 |
| Gini de riqueza material | sin dato propio | sin dato propio | sin dato propio | 0.33 (riqueza del hogar) | Borgerhoff Mulder et al. 2009, material suplementario, Tablas S4 y S5. El promedio de cazadores-recolectores es 0.36 |

- **Recomendación de Claude: Hadza.** Su crecimiento ronda el 1 % del ancla. Son cazadores-recolectores sin agricultura, como los parches del modelo. Tienen la demografía publicada más completa, en el libro de Blurton Jones (2016). Lo que falta: el libro es de pago y hay que conseguirlo para verificar las cifras. No tienen Gini material propio, así que se usaría el promedio de los cazadores-recolectores, 0.36.
- **Por qué no los Tsimane.** Crecen cerca de 3 % porque están en transición: tienen contacto con el mercado y con la medicina, y además cultivan. Para usarlos habría que recalibrar la constante de reproducción a 3 %, y el modelo no tiene ninguno de esos mecanismos.
- **Lo que implica para la calibración.** El ancla de 1 % ya es el promedio de los cazadores-recolectores según Gurven y Kaplan (2007). Con los Hadza la constante de reproducción se queda como está mientras no se verifiquen sus cifras. Si el libro confirma 1.6 %, se propone recalibrar.
- **Qué pasa hoy si alguien no puede pagar T − 1 (leído en el código, no medido).** La persona no se queda sin extraer. Usa la tecnología más alta que sí puede pagar, que es 1 más su Seguridad redondeada hacia abajo (`_T_usable`). Con menos de 1 de Seguridad extrae sin tecnología y no paga nada. Entre las T que puede pagar, `_mejor_T` elige la que le deja más ganancia. Hoy no se cuenta cuántas veces una persona usa menos tecnología de la que tiene, así que todavía no se puede medir si el ahorro de Seguridad para la tecnología hace falta.

---

**21 dic (noche): lo que se quitó de la tesis sobre Isla Royale (Claude).** Pedí quitar los lobos de Isla Royale porque no son una sociedad humana ni tienen la jerarquía de Maslow, así que no sirven para validar el modelo. Lo confirmé el 21 dic. Esto es lo que se borró, textual:

- **`main.tex`, sección «Estrategia de Validación Demográfica», párrafo completo:** «El sistema de referencia principal es la población de lobos (Canis lupus) de la isla Isle Royale, Michigan (EUA): una isla de 544 km² en el Lago Superior, aislada desde 1949, con registro demográfico anual ininterrumpido desde 1959 [IsleRoyale2024, Vucetich2012]. Sus dinámicas de mortalidad, natalidad, estructura social y dependencia de los recursos (principalmente alce) comparten con el modelo la escala pequeña, el aislamiento, la jerarquía social y la variabilidad estocástica interanual.»
- **`main.tex`, trabajo futuro, se quitó la mención a Isla Royale de este renglón:** «Contrastar con datos de Isle Royale y otras poblaciones de referencia. Sistematizar la comparación de los indicadores demográficos emergentes del modelo (ya completo, 2,087 corridas) con los registros anuales de Isle Royale (lobos, 1959-presente), las ovejas Soay de St. Kilda y los gorilas del Virunga, como referencia empírica de mamíferos sociales en sistemas aislados.»
- **`referencias.bib`:** IsleRoyale2024 (Vucetich y Peterson, *The Wolves and Moose of Isle Royale: Annual Report 2022-2023*, Michigan Technological University, 2024, https://isleroyalewolf.org/) y Vucetich2012 (Vucetich y Peterson, *The Population Biology of Isle Royale Wolves and Moose: An Overview*, Isle Royale Wolf-Moose Project, 2012, https://www.isleroyalewolf.org/population-dynamics, consultada el 18 dic 2026).
- **`docs/literatura`:** IsleRoyale_InsightMaker_apendiceA.docx (48 KB), Vucetich2012_reconstruccion_DeepSeek.pdf (328 KB), Vucetich2012_web_biologia_poblacional.pdf (11.6 MB) y Vucetich2012_web_el_estudio.pdf (20.2 MB). Esa carpeta no está en git, así que el borrado de estos archivos no se puede deshacer.
- **Figuras y anexos:** no había ninguna figura ni anexo de Isla Royale en `main.tex`.

---

**21 dic (tarde): ahorro para Seguridad, extracción por unidad en las bases, información local y E16 de Fibonacci (Claude).**

- **Decidí:** las correcciones van sin interruptor (ahorro para Seguridad, extracción por unidad en las tres líneas base, lista única de pendientes). Llegada fallida quiere decir que el intercambio no ocurrió o fue cero. Un intercambio negativo no es fallido. La base e queda como línea base y Fibonacci entra como comparativo del OFAT (E16). La base 1 se descarta.
- **Corrección de Claude:** el ahorro para Seguridad sí existía desde el 5 oct (ahorro dirigido). Tenía dos huecos. Su meta no contaba el camino al parche, y con la extracción por unidad solo sacaba una unidad por viaje. Los dos quedaron corregidos.
- **Leído en el código:** no existe un parámetro de información plena o local. El más cercano es el radio de visión (30), que en un mapa de 30 por 30 cubre todo. Por eso la información local usa la vecindad de intercambio y no la de búsqueda.
- **Comprobado (identidad, 1,000 días, una semilla, las tres ramas):** la nueva definición de llegada fallida, la lista única, los tres Gini y el interruptor de información apagado no cambian la corrida.
- **Medido (1,000 días, una semilla, extracción por unidad):** con información local, las llegadas fallidas a parches de Seguridad suben del 11 % a entre 29 y 32 %, y las de Energía de 0 % a entre 13 y 23 %. En cambio, se abandonan muchos menos destinos. Los pasos desperdiciados en Energía bajan (en la monoanclada, de 21,209 a 8,472) y en Seguridad suben un poco. Social ya no tiene llegadas fallidas. En la Estima fallan del 39 al 55 %, porque la otra persona no la considera amiga.
- **Tres Gini:** de Energía más Seguridad, de Energía y de Seguridad, diarios. A 1,000 días, el de Seguridad sale entre 0.89 y 0.98 y el de Energía entre 0.16 y 0.23. El Gini material casi copia al de Energía.
- **Tesis:** párrafo «Justificación del mercado de Seguridad» con Wittfogel (1957), Olson (1993) y Tilly (1985) como analogía. Referencias verificadas y en el .bib. Tilly y Olson (traducción autorizada) descargados en `docs/literatura`.
- **Anclas de la bianclada:** la constante de muerte, fijada para 1 % de muerte al año en el punto neutro, y la de reproducción, calibrada para 1 % de crecimiento al año. La distancia a la literatura sirve de referencia.
- **Corridas:** detuve las de base 1 de la ronda 45 (carpetas en `_detenidas_E16_base1`). Ronda 46 en curso (268 a 273): la base nueva de las tres ramas contra E16 de Fibonacci, 4 semillas, 30 años.

✍ **Edgar, 21 dic (tarde): mis respuestas**

*“Lo correcto es que fallida significa que el intercambio no ocurrió o fue cero. Ser negativo no lo hace fallido. Solo se registran las fallidas y su causa”.*

*“Si el problema es el precio por extraer, definitivamente la lista única no lo resuelve. Sin embargo, la lista única hace más claro el proceso. Implementémosla. Es una corrección, no un diseño”.*

*“Debe haber mecanismo de ahorro para que los agentes a quienes no les alcance su energía para pagar seguridad, ahorren para conseguirla. Esto es una corrección, no un cambio de diseño”.*

*“Todas las líneas base deben ser extracción por unidad. Es una corrección, no un cambio de diseño”.*

*“Me parece que 1 no es la base correcta ni para comparación porque el T-1 sigue creciendo sin que crezca la capacidad de extraer más energía. La base e debe ser la línea base y como comparativo OFAT debe añadirse fibonacci”.*

*Justificación del mercado de Seguridad: “En el modelo no hay cuidado entre agentes, salvo la transferencia de padres a hijos. [...] El intercambio es voluntario, pero la necesidad lo impone. Quien controla un recurso indispensable tiene poder”.*

---

**21 dic: correcciones de la revisión, validez de los destinos y por qué el mercado no cierra (Claude).**

- **Lo que pedí:** que el destino que se puede pagar sea una corrección permanente y no un interruptor. Revisar la validez de los destinos de cada satisfactor y corregir los huecos con un interruptor apagado. Medir las llegadas fallidas. Medir por qué el mercado no cierra con la regla «hasta la era global» antes de corregirla. Agregar al Analytics el porcentaje de vivos con Seguridad mayor que cero y su mediana. El escenario E16. La revisión línea por línea de todo el código, para la noche.
- **Decidí:** la ronda 43 (valor de reposición con la regla «hasta la era global») es la línea base de las tres ramas. La regla «primera» queda obsoleta. Las correcciones no llevan interruptor. La venta de Seguridad solo ocurre con el mercado abierto y la donación a los hijos es independiente del mercado. La T se hereda y pasa por regalo y comercio. El efecto postapocalipsis va a la tesis.
- **Correcciones programadas (sin interruptor):** destino que se puede pagar, permanente. Venta solo con el mercado abierto (medido en la ronda 43: antes ocurría de 0 a 2 veces por corrida). Donación al menor sin pasar por el mercado, también sin la exigencia (leído: con la exigencia encendida, como en las líneas base, ya era independiente; la revisión del 20 dic se equivocó en eso). Orden de los parches con el mismo costo de camino con que se cobra. Contador de Seguridad creada solo con lo transmutado. Error de la formación de amistades ya no se ignora. Notas viejas del código con su nota actualizada al lado.
- **Comprobado (identidad, 1,000 días, una semilla, las tres ramas con la configuración de la ronda 43):** con el interruptor nuevo apagado y sin la corrección del orden de parches, los archivos salen iguales al código anterior salvo el contador corregido. Con la corrección del orden, la rama sin motor de muerte (159) y la monoanclada (166) no cambian. La bianclada (170) se aparta un poco: 101 vivos contra 102.
- **Leído en el código, validez de los destinos.** Energía en parche: se pregunta si queda una unidad sobre el piso, y eso basta en las líneas base (medido: 0 llegadas fallidas). Seguridad en parche: antes «le queda algo», ahora «puede pagar una unidad». Seguridad con otra persona: se preguntaba solo si tiene algo vendible, no si el mercado está abierto ni si al comprador le alcanza. Energía con otra persona: se preguntaba si tiene más de 20, no si tiene sobrante sobre su umbral ni si el que busca lo necesita. Social y Estima: solo si sigue viva, y el resultado depende del azar de la reciprocidad. La Estima solo la da quien te considera amigo.
- **Medido, llegadas fallidas (1,000 días, una semilla):** Seguridad en parche, del 6 al 7 %. Seguridad con otra persona, del 5 al 8 %. Energía con otra persona, del 6 al 8 %, casi todas de menores cuyo donador ya no tenía sobrante. Social sin ganancia, del 22 al 34 %, y Estima, del 50 al 63 %. Con el interruptor DESTINO_VALIDO_COMO_EXTRACCION encendido bajan sobre todo las rechazadas por el techo del comprador (de 17 a 4, de 45 a 7 y de 27 a 9). Las demás casi no cambian, porque vienen de destinos recién elegidos o de lo que cambia entre elegir y llegar.
- **Medido, por qué el mercado no cierra (rondas 42 a 44, 36 corridas de 30 años):** en 28 quedó abierto después de su última apertura. Los parches pendientes son de la misma era que la era global, cuestan 55, 148 o 403 de Energía por unidad (lo mismo que el parche más barato del mapa), nadie extrajo de ellos desde la apertura y hubo de cientos a 125,000 intentos fallidos con la persona más cercana a 1 o 2 casillas. Causa: nadie puede pagarlos. No es un error del código. Me avisó antes de programar la lista acumulada.
- **Medido, efecto piso (rondas 41 a 44, fotos anuales):** solo del 2 al 6 % de los vivos tiene Seguridad mayor que cero. El valor de reposición sí se nota ahí aunque no en las muertes: la mediana entre quienes tienen Seguridad sube de 3.5 a 5.4 (sin motor), de 2.2 a 12.4 (monoanclada) y de 1.0 a 10.2 (bianclada). Tasa de muerte por mil personas-año: unas 52 sin motor, de 31 a 41 en la monoanclada y de 36 a 38 en la bianclada. Comprobado en el código: el Gini material mide Energía más Seguridad, no la Seguridad sola.
- **Corrijo una premisa mía:** la extracción de renovables nunca fue fraccionaria. Las dos opciones son en unidades enteras. Por bloque saca hasta 10 en cada viaje y por unidad saca solo lo que le falta para su umbral o para el ahorro del parto. El único ahorro que existe es el del parto.
- **En curso:** ronda 45 (262 a 267): la base nueva de las tres ramas contra E16 (BASE_ERA = 1), 4 semillas, 30 años.
- **Tesis:** párrafo «Efecto postapocalipsis» después de la lista del mercado de Seguridad. La herencia de la T ya estaba declarada en «Extracción de renovables y nivel tecnológico».

✍ **Edgar, 21 dic: respuestas a la revisión del código**

*“No debe ser un interruptor porque es una corrección y no pretendo apagarlo”.*

*“La venta solo debe darse en el mercado abierto”.*

*“Hay un error de concepto. Una cosa es la venta de seguridad que se habilita con el mercado abierto y otra cosa es el embutido/donación de seguridad de los padres a los hijos, y por tanto, ambas situaciones deben manejarse de manera independiente”.*

*“Sí, es heredable por herencia, regalo y comercio. Decláralo”.*

*“Primero debe venderse la seguridad que se tiene por arriba del umbral, antes de transmutar. Llamémosle el ‘efecto postapocalipsis’: un colapso civilizatorio por agotamiento de recursos no renovables causa que el que tiene más recursos renovables (energía) le pague al que tiene más poder/potencial de otorgar seguridad. Un policía, un militar, un millonario o un ‘prepper’ tienen seguridad reservada y están en posibilidad de intercambiarla al iniciar la escasez. Eventualmente pueden convertirse en los guardaespaldas o señores de la guerra que protegen a otros a cambio de un pago”.*

*“Si hay un traslape de periodos de escasez pero está dentro de las reglas, está bien. No está mal”.*

*“La regla ‘primera’ […] debe dejarse obsoleta. La correcta es la regla más reciente, la que sigue a la era global”.*

*Ronda 43 (valor de reposición): “Esto es línea base para las tres ramas”.*

*“En el Analytics, agregar por día el porcentaje de vivos con Seguridad > 0 y, entre ellos, su mediana. Justificación: con efecto piso, la media y el Gini no distinguen entre ‘pocos tienen algo’ y ‘nadie tiene nada’”.*

*“E16: BASE_ERA = 1, en lugar de e. Todo lo demás igual que en E1. […] Qué se busca comprobar: que con esa disponibilidad no hay colapso ni caída de la población. Por qué solo base 1: es el único extremo con significado propio, sin encarecimiento. Otra base sería arbitraria”.*

---

**19-20 dic [CL]: lo que estamos trabajando ahora.** La tabla de decisiones sobre la escasez entre eras quedó cerrada el 20 dic. Claude pasó sus renglones a la narrativa «Cómo debe funcionar» y al registro «Renglones cerrados» que sigue, y borró la tabla.

**Narrativa: el mercado de Seguridad y los no renovables (borrador de Claude en mi voz, para que yo lo revise).**

*Cómo funciona hoy.* La Seguridad sale de los parches no renovables. Cuando una persona vacía un parche, el parche se rellena en ese mismo instante a su capacidad inicial y sube de era, así que nunca hay un tiempo sin Seguridad que extraer. Al principio quise que cada era costara diez veces más que la anterior (10, 100, 1,000 de energía por unidad), y del 10 de agosto al 5 de octubre la era 0 fue gratis. Ese esquema no fue lo que falló. Lo que falló fue que el 10 de octubre ligué la tecnología al mismo factor del costo, de modo que la comida también se multiplicaba, y la energía se infló hasta producir una población que era un artefacto. Desde el 11 de octubre cada parche lleva su propio factor τ, que empieza en 1 y crece un poco cada vez que el parche se rellena, en proporción a lo que la sociedad extrajo el día anterior respecto de la Seguridad que todos necesitan. En 55 años simulados τ apenas llega a 2, así que el costo sube como una rampa suave. Quien extrae de un parche adopta su τ como tecnología T: cada unidad que saca de un renovable le rinde T de energía, y usar esa tecnología le cuesta T − 1 de Seguridad. La extracción cooperativa solo junta a quienes extraen del mismo parche el mismo día, y cada uno paga lo suyo. El mercado de Seguridad entre personas se abre cuando el nivel promedio de los parches llega a 1 y ya no se cierra. Quien vende no entrega Seguridad que ya tenga. La fabrica en el momento, paga por ella el costo de las unidades más baratas del sistema y se queda con lo que sobra del cobro. Su propia Seguridad nunca baja, así que su excedente le sirve de permiso para vender, no de mercancía. Cobra el costo de fabricar más lo que deja de ganar, multiplicado por un recargo que sube con la demanda que recibe, y ese precio no se regatea. El vendedor no busca compradores: espera a que lo elijan. El comprador paga solo con la energía que le sobra sobre su umbral y compra solo si le sale más barato que ir él mismo a un parche. Ve a todos los vendedores del mundo y conoce sus precios. El PIB cuenta solo lo extraído, no lo que se intercambia.

*Cómo debe funcionar (al día el 20 dic, ya programado).* Los no renovables se agotan de verdad. Cada parche empieza en la era 0, donde extraer cuesta e^0 = 1, como hoy. La base 10 (10^τ) queda como nivel del OFAT. Cuando un parche se vacía se rellena al instante con la era siguiente, a su precio nuevo, para que todos lo vean como destino: el agotamiento de cada parche es lo que dispara su cambio de era, y el parche rellenado queda abierto para todos. El costo por unidad de la era nueva es e^τ. Quien necesita Seguridad y no le alcanza sigue extrayendo energía hasta juntar ese costo, y la primera extracción a ese precio reactiva el parche. La extracción cooperativa sigue como está. Que un parche suba de era es un cambio de era local. Cuando sube la parte entera del promedio de las eras hay un cambio de era global. Quien extrae de un parche adopta su tecnología T = τ + 1, como las edades del cobre, el bronce y el hierro, y su T nunca baja. Con ella cada unidad que saca de un renovable le rinde hasta T unidades de energía. La tecnología crece de uno en uno mientras el costo se multiplica por e (unas 2.7 veces) en cada era, el mismo paso con que creció la energía total por persona en la historia según Cook (1971), igual que en Malthus la comida crece más despacio que la población. Así cada era es más cara en términos reales, y la tecnología alivia la escasez sin anularla. Usar la tecnología cuesta T − 1 de Seguridad por cada extracción, no por unidad. Ese cobro representa los no renovables que se gastan para sacar más de los renovables, como la gasolina y las balas con que cazan los esquimales de la isla de Baffin (Kemp, 1971), o el esfuerzo que exige un huerto según lo lejos que quede de la casa (Rappaport, 1971). La persona elige qué T usar: compara cada T entera, de 1 a la más alta que puede pagar con su Seguridad, y se queda con la de mayor beneficio neto, que es la energía que de verdad le sirve (hasta lo que le falta para su umbral) menos el costo de la tecnología. Así nadie queda atrapado sin poder sacar energía por falta de Seguridad, y nadie gasta Seguridad en tecnología que no necesita. Al elegir a dónde ir por energía cuenta ese mismo rendimiento con su T. Con cada cambio de era global se abre el mercado de Seguridad. Espero que al principio los cambios de era sean rápidos y se espacien con el tiempo, por el costo creciente, y que con ellos se alargue el tiempo de escasez y de mercado abierto. La regla de cierre está a prueba (ver el registro del 20 dic). Mientras el mercado está abierto, las personas proveen la Seguridad a cambio de energía, con dos reglas que se aplican una después de otra. Primero, quien tiene Seguridad la vende de sus existencias, y lo vendido se le resta: con KillSwitch apagado solo vende lo que tiene por encima de su umbral, y con KillSwitch encendido también lo de abajo. Después, cuando se le acaban, transmuta en Seguridad una parte de la energía que cobra y se queda con el resto. El costo por unidad de transmutar es el mismo que reabrir el parche más barato, e^τ. Como transmutar y reabrir cuestan lo mismo, quien necesita Seguridad elige lo que tenga más cerca. El vendedor acepta si con la venta obtiene más energía de la que ganaría en el parche de energía más cercano, descontado el camino, y puede subir el precio con el recargo de demanda. El comprador acepta si obtiene la Seguridad que necesita al mejor precio posible. Con KillSwitch apagado nunca paga por debajo de su umbral de Energía, porque primero va lo fisiológico, y con KillSwitch encendido puede usar toda su energía. El precio se forma como hoy: el vendedor cobra el costo más lo que deja de ganar, con el recargo de demanda, y el comprador lo toma o lo deja. La base es un mercado con información plena, y su contraste es conocer solo la vecindad cercana, con caminata al azar si no encuentra nada. No programo que nadie extraiga para revender: las etiquetas de comerciante y productor dirán si eso aparece. Quien necesita energía sí puede vender su sobrante de Seguridad a quien la necesite. Los regalos a menores siguen activos en todas las líneas base y no son un factor del OFAT. Cada compra se anota en un diario con quién compra, quién vende, cuánto, de dónde salió y a qué precio, para poder reconstruir las redes comerciales. Cada día se registra cuánta Seguridad se extrajo, cuánta se creó al transmutar, cuánta se vendió de existencias y cuánta energía se consumió, para comprobar que nada sale de la nada. El PIB suma solo el valor agregado de la Seguridad transmutada: lo cobrado menos la energía que se destruye al transmutar, que ya se había contado al extraerse. La reventa de existencias no suma, porque solo cambia de dueño. Este diseño está encendido por omisión y en las tres líneas base vigentes. Las líneas base llevan encendido METABOLISMO_CRECE_PIB (el metabolismo sube con el PIB), y en el OFAT apagarlo es un nivel. Los paquetes de renovables de Kurzweil, ya al día, son otro nivel del OFAT. El vendedor por distancia sale del OFAT. La calibración se repite cuando yo acepte la implementación.

**Renglones cerrados de la tabla (20 dic). Lo que no cabe en la narrativa:**

- **Era, τ y costo.** Ya se había pasado antes a la entrada del 20 dic sobre la base e.
- **Tecnología T.** Antes T era el τ continuo del parche, la rampa τ·(1 + γ). Rechacé que T siguiera la regla γ que recomendaba Claude: costo y tecnología crecen a ritmos distintos, como en Malthus. Con base e, una unidad de Seguridad cuesta, en unidades de renovable, costo ÷ T: 1, 1.4, 2.5 y 5 hasta la era 3. Con base 10 serían 1, 5, 33 y 250. Con el mismo factor para los dos, como en octubre, la Seguridad nunca se encarecía de verdad. El código usaba una T fraccionaria cuando no alcanzaba la Seguridad (con 0.5 usaba T = 1.5). Lo cambié por la T entera que alcanza a pagar, y luego por la T que la persona elige. El cobro sigue siendo por extracción, y lo justifican Kemp (1971) y Rappaport (1971). El extra de la extracción cooperativa no paga Seguridad.
- **Apertura.** Primero acepté una apertura igual al contenido del parche × 10^τ, pagada por una persona que se quedaba con el parche. Claude advirtió que la meta de ahorro tendría que subir a ese monto y que quizá nadie la alcanzara. El 19 dic (noche) lo corregí: basta con una unidad. Rechacé la alcancía y la cooperación coordinada. El relleno instantáneo resolvió para quién queda el parche reabierto: para todos.
- **Mercado.** Antes abría cuando el nivel promedio de los parches llegaba a 1 y no se cerraba. Claude propuso que, una vez abierto, no cerrara. Yo decidí que cerrara con la primera extracción al precio nuevo. En el piloto así duró 1 o 2 días, y el 20 dic pedí otra regla (ver abajo).
- **Venta de existencias y transmutación.** La fracción transmutada no es fija. Ejemplo: costo 10, deja de ganar 2 y recargo 1.5: cobra 18, transmuta 10 (el 56 %) y se queda con 8. Estuve de acuerdo en que la elección entre comprar y reabrir quede en la cercanía.
- **Precio.** Se conserva la formación del código actual. Rechacé que el costo del vendedor saliera de la apertura más barata dentro de su visión.
- **Vender Seguridad.** No se programa extraer para revender. Las etiquetas de comerciante y productor solo describen.
- **Información.** Plena en la base. El vendedor por distancia (ELECCION_COSTO_TOTAL apagado: el comprador elige casi solo por cercanía) sale del OFAT.
- **PIB.** Decidido el 19 dic (noche) y corregido el 20 dic con el valor agregado.
- **Cadena del OFAT.** Rechacé el nivel de relleno instantáneo que recomendaba Claude. Los regalos a menores salen del OFAT (23 niveles).
- **Kurzweil.** Paquete k: se pagan k de energía y se reciben hasta k! unidades, uno por cada era global cruzada. Diseñados el 10 ago y apagados el 10 oct. Quedan como nivel del OFAT.

**20 dic: lo que Claude programó y midió.**

- **Programado** (respaldo del código previo en el scratchpad de la sesión): interruptor ESCASEZ_ERAS, encendido por omisión y en las líneas base 159, 166 y 170. Los pilotos viejos se reproducen pasándolo en False. Base del costo BASE_ERA = e. Contiene era entera por parche, costo e^τ, T = τ + 1, elección de T, venta de existencias antes de transmutar, venta del sobrante a quien busca energía, PIB con valor agregado, diario `transacciones_seguridad_S*.csv`, registro diario `seguridad_diaria_S*.csv` y los paquetes de Kurzweil al día (respetan el piso, multiplican por T, cobran T − 1 y quedan en los registros).
- **Comprobado** (prueba de identidad): con ESCASEZ_ERAS en False, 1,000 días, semilla 1011201, líneas 159, 166 y 170, los archivos salen idénticos al código anterior salvo los renglones nuevos de parámetros.
- **Comprobado en los parámetros del piloto:** el intercambio con otra persona usa la vecindad de Moore (VECINDAD_INTERCAMBIO = moore: las 8 celdas vecinas más la propia, 9 en total). El hacinamiento cuenta solo a quienes están en el mismo parche (DENSIDAD_MODO = mismo_parche), y la visión es 30, todo el mundo.
- **Leído en el código:** las líneas base extraen los renovables en bloques de hasta energiaminima unidades (RENOVABLE_POR_UNIDAD apagado), no solo lo que falta. La elección de T cuenta como beneficio solo lo que hace falta, pero la extracción sigue siendo en bloque.
- **Medido** (1,000 días, una semilla, edad 33.5): las eras avanzan. Los cambios de era global llegan cada 70 a 90 días hasta la era 3, y la cuarta tarda unos 500 días más. Con la regla «primera extracción» el mercado abrió 3 o 4 veces, duró 8 días en total y casi no vendió. La propuesta de Claude de cerrar cuando se reactiven todos los parches que esperaban al abrir dejó el mercado abierto 830 días de corrido: siempre queda algún parche sin reactivar. La variante que cierra cuando se reactiva la mitad abrió 3 o 4 veces y duró de 171 a 222 días en total, con ventas de existencias y transmutación. Muertes en 1,000 días, código anterior → primera extracción → mitad: 166: 6 → 43 → 34; 170: 4 → 23 → 34. La 159 casi no tiene muertes en ningún caso (solo muere por falta de Energía). No hubo ninguna venta del sobrante a quien busca energía.
- **Cuidado de método:** una semilla y 1,000 días no prueban nada estable, y la causa de las muertes sigue sin medir. Mi sospecha (de Claude, sin medir) es la falta de Seguridad: la 159, que solo muere por Energía, no cambia.
- **En curso:** ronda 41 (pilotos 244 a 249). Las tres líneas, regla «primera» contra «mitad» (MERCADO_CIERRE_MODO = todos_al_abrir con MERCADO_CIERRE_FRACCION = 0.5), 4 semillas, 30 años, edad 33.5. Servirá para elegir la regla de cierre y buscar la causa de las muertes.

**Rechazado (20 dic, noche): la regla de cerrar el mercado cuando se reactiva la mitad de los parches que esperaban al abrir (MERCADO_CIERRE_FRACCION = 0.5).** El 50 % es arbitrario: no sale de ninguna teoría ni de ningún dato. Sus corridas en la ronda 41 (245, 247 y 249) quedan solo como comparación del tiempo abierto y de las muertes, no como candidata. **[Por decidir: la regla de cierre. Antes, Claude diagnostica por qué la regla de «todos los parches que esperaban al abrir» nunca cerró y propone una sin parámetros elegidos a mano.]**

**20 dic (noche): diagnóstico del cierre del mercado y regla nueva (Claude).**

- **Cómo se midió.** Se agregó un registro diario que solo anota (REGISTRO_MERCADO_ERAS): cuántos parches siguen pendientes de reactivarse y, para cada uno, su era, su costo, su distancia a la gente y cuántas veces alguien llegó a extraer y falló. Se repitieron las tres corridas de 1,000 días con la regla «todos los que esperaban al abrir».
- **Medido, eras 1 y 2:** la lista baja de 37 a 61 parches a entre 1 y 11 en unos 100 días, pero llega la era global siguiente (días 268 a 299 y 371 a 397) antes de que se vacíe y la renueva. Es el traslape que yo temía.
- **Medido, era 3:** dura de 460 a 640 días, y en ella quedan de 5 a 8 parches pendientes durante cientos de días. Todos son de la era 4 (costo e^4 ≈ 55) cuando la era global es 3 y hay parches de costo 20. No están lejos: la persona más cercana está a entre 0 y 5 casillas, y la distancia media es de 10 a 18. La gente sí llega a ellos, pero entre el 85 y el 90 % de las llegadas no extrae nada.
- **Qué pesó más:** de los 830 días abiertos, los parches caros pesan más, porque la era 3 sola suma de 460 a 640 días. El traslape explica los primeros 200 días. Deducido, sin medir: nadie paga esos parches porque van por delante de la sociedad. Cuestan casi el triple que los de la era global y hay otros más baratos. Las llegadas fallidas sugieren que algunas personas eligen un parche que no pueden pagar; hay que revisarlo, porque son viajes perdidos.
- **Regla propuesta, sin parámetros elegidos a mano (MERCADO_CIERRE_MODO = hasta_era_global).** El mercado abre con cada cambio de era global y cierra cuando se reactivan todos los parches pendientes al abrir cuya era no pasa de la era global. Los que van por delante de la sociedad, más caros que el promedio, no detienen el cierre. El único número es la era global, que produce el modelo. Si llega otra era global con el mercado abierto, sigue abierto y la lista se renueva, así que nunca abre y cierra el mismo día. Costo en código: unas 6 líneas.
- **Medido con la regla nueva (1,000 días, una semilla):** sí cierra. Primer periodo de 164 a 202 días (eras 1 y 2 juntas), segundo de 391 a 579 días (era 3), y en la era 4 seguía abierto al terminar. El tiempo abierto crece con las eras, como espero. Por ahora el mercado está abierto cerca de tres cuartas partes del tiempo. Muertes: 1 (159), 34 (166) y 27 (170).
- **Causa de las muertes (medido en las mismas corridas, día 730 y perfil de muerte).** Con la escasez, la Seguridad media de los vivos cae de 20 a 0.1, y los días-persona con Seguridad en cero suben de 18 a 227 a entre 22,700 y 32,800. Quienes mueren lo hacen con Seguridad de 0.1 a 0.9 (antes 18 a 20), y el término de Seguridad de la fórmula de muerte baja de −0.2 a −0.6. La Seguridad extraída cae a casi la mitad, y lo que se va en tecnología sube de 400-500 a 1,500-2,600: entre el 40 y el 60 % de lo extraído.
- **Deducido, sin medir: por qué se gasta tanto en tecnología.** Al elegir su T, la persona valora la Seguridad con el peso fijo 0.08·κ (el de la pirámide), no con lo que cuesta reponerla (e^τ, de 20 a 55 de energía). La subestima, así que la gasta en tecnología. **[Por decidir: valorar la Seguridad, al elegir T, con su costo de reposición e^τ de la era más barata. Claude lo recomienda porque el precio ya lo da el modelo; no lo programó sin tu visto bueno.]**
- **En curso: ronda 42 (250 a 255).** Regla «hasta_era_global» en las tres líneas, y aparte RENOVABLE_POR_UNIDAD encendido con la regla «primera», para comparar con 244, 246 y 248 de la ronda 41. 4 semillas, 30 años, edad 33.5, con el registro del mercado. Corre a la vez que la ronda 41.

**20 dic (noche, tarde): valor de reposición, destino que se puede pagar y revisión del código (Claude).**

- **Lo que pedí:** que al elegir su T la persona valore la Seguridad con lo que le cuesta reponerla desde donde está, con interruptor y prueba de identidad, y un piloto contra la ronda 42. También revisar por qué hay gente que llega a parches que no puede pagar, y una revisión completa del código.
- **Programado:** TECNOLOGIA_VALOR_REPOSICION (apagado por omisión). La identidad con el interruptor apagado salió igual.
- **Por qué la gente llegaba a parches que no podía pagar (leído en el código y medido):** el destino elegido se guarda y solo se soltaba si el parche se vaciaba. Con la escasez entre eras el parche se rellena al instante, así que nunca se soltaba, y la persona volvía cada día a un parche que ya no podía pagar. Se corrigió con un interruptor nuevo, DESTINO_NR_PAGABLE (apagado por omisión): el destino se suelta si la persona ya no puede pagar ni una unidad ahí. Las llegadas fallidas al destino bajaron de unas 9,000-10,000 a unas 40-50 en 1,000 días.
- **Medido (1,000 días, una semilla):** con el valor de reposición, la parte de la Seguridad que se va en tecnología baja de tres cuartos a un tercio. Muertes en la 166: 34, luego 18 con el valor y 17 con el destino. En la 170: 27, luego 26 y 19. La Seguridad media de los vivos sigue cerca de cero.
- **En curso:** ronda 43 (256 a 258, valor de reposición) y ronda 44 (259 a 261, más el destino que se puede pagar). Las dos con la regla «hasta la era global», 4 semillas y 30 años.
- **Glosario:** sección 8 nueva con mis términos (era, era local, era global, T, reglas de cierre, parche adelantado).
- **Revisión del código:** el informe está en el chat del 20 dic. Los puntos que piden mi decisión quedan en Pendientes.

✍ **Edgar, 20 dic (noche): cierre del mercado y extracción por unidad**

*“Me gustaría ver un piloto con RENOVABLE_POR_UNIDAD encendido para comparar con lo que resulte de 41”.*

*Rechazo la regla de la mitad (MERCADO_CIERRE_FRACCION = 0.5) porque el 50 % es arbitrario: no sale de ninguna teoría ni de ningún dato. Las corridas de la ronda 41 con esa regla sirven solo como comparación, no como candidata.*

*Primero diagnostica por qué la regla de “todos los parches que esperaban al abrir” nunca cerró: día por día, cuántos parches seguían pendientes, cuáles eran (costo, distancia a la gente, si alguien los eligió como destino) y en qué días llegó una era global nueva y renovó la lista. Dime qué pesó más: parches que nadie reactiva por caros o lejanos, o eras nuevas que renuevan la lista antes de que se vacíe.*

*Con ese diagnóstico, propón una regla de cierre sin parámetros elegidos a mano, que dependa de algo que pase en el modelo: que no se encimen aperturas y cierres, que no quede abierto para siempre y que el tiempo abierto pueda crecer con las eras. Si cualquier regla necesita un número, dime cuál es el menos arbitrario y cómo se justificaría en la tesis.*

*Después, pilótala igual que la ronda 41 (tres líneas base, 4 semillas, 30 años) y mídela junto con la causa de las muertes que subieron en la 166 y la 170.*

✍ **Edgar, 20 dic (tarde): mis respuestas a Claude**

*Sobre Kemp: “Debe ser parte de la justificación, con su referencia”.*

*Sobre Rappaport: “También va a la justificación de T-1”. Sobre usar su retorno para calibrar: “Solo se cita”.*

*Sobre METABOLISMO_CRECE_PIB: “Las líneas base lo llevan encendido y en el OFAT se apaga”.*

*Sobre lo que quedaba por decidir en la tabla: “ya quedó”. Programar, pilotear y hacer commit: “Adelante”.*

*“En la evaluación de destinos de energía, la ganancia esperada debe usar n·T con la T actual del agente”.*

*Sobre si el agente elige su T: “De acuerdo, beneficio neto debe considerar lo que requiere para incrementar su umbral, o sea, sacar solo lo que necesita”.*

*Sobre el interruptor: “Debe estar encendido por omisión” y debe aplicarse en las líneas base. La calibración se repite “después de la implementación aceptada de la escasez” y de lo que faltaba programar.*

*Sobre la vecindad: “supongo que debe ser la vecindad de Moore de 9”.*

*Sobre el cierre del mercado: “Al avanzar el tiempo, el periodo de escasez y por tanto de apertura del mercado debieran ampliarse”. “Pienso que si lo cerramos cuando todos los parches están reactivados, corremos el riesgo de superponer cierres con aperturas”.*

*Sobre la recomendación de un piloto largo antes de seguir: “Nop, atiende primero los comentarios anteriores y lo que indico”.*

**20 dic: subí los tres artículos sobre energía de Scientific American (septiembre de 1971).** Son Cook, Kemp y Rappaport. Los PDF están en `docs/literatura` (Cook1971.pdf, Kemp1971.pdf y Rappaport1971.pdf), fuera de git como los demás, y sus entradas están en `referencias.bib`. Claude los leyó completos.

- **Cook (1971), “The Flow of Energy in an Industrial Society”, pp. 134-147.** Verificado: la tabla de consumo por etapa que Claude dio de memoria coincide renglón por renglón con la figura de la página 136. Las etapas y sus ejemplos son: primitiva (África oriental, hace un millón de años, sin fuego), cazadora (Europa, hace 100,000 años, con fuego para cocinar y calentarse), agrícola primitiva (Creciente Fértil, 5000 a. C.), agrícola avanzada (noroeste de Europa, 1400 d. C.), industrial (Inglaterra, 1875) y tecnológica (Estados Unidos, 1970). El autor advierte que la precisión baja con la antigüedad. La comida incluye la vegetal y la animal, o la que se da a los animales. Pasos entre etapas, calculados por Claude: ×2.5, ×2.4, ×2.2, ×3.0 y ×3.0; media geométrica 2.58, cerca de e (2.72).
- **Kemp (1971), “The Flow of Energy in a Hunting Society”, pp. 104-115.** Un pueblo esquimal de la isla de Baffin, de 26 a 29 personas, medido 54 semanas en 1967-1968. Gastaron 12.8 millones de kcal de esfuerzo humano, más 10,900 balas y 885 galones de gasolina, y obtuvieron 12.8 millones de kcal de comida comestible y 7 millones de vísceras para los perros. Con 7.5 millones de kcal de comida comprada llegaron a unas 3,000 kcal por persona al día. La comida se comparte entre hogares y se almacena para el invierno.
- **Rappaport (1971), “The Flow of Energy in an Agricultural Society”, pp. 116-133.** Los tsembaga de Nueva Guinea, 204 personas con huertos de roza y quema. El huerto devuelve unas 16.5 kcal por cada kcal de trabajo humano (taro y ñame) y 15.9 (camote). Con las casas a la distancia de siempre, y no agrupadas como en el año de fiesta que midió, serían 20.1 y 18.4. Criar cerdos devuelve 2 a 1 como mucho, y probablemente menos de 1 a 1. Los hombres comen unas 2,600 kcal al día y las mujeres 2,200. Cita a Leslie White: la evolución cultural se mide por la energía aprovechada por persona, en una retroalimentación positiva entre energía y complejidad social.

**Qué sirve para el modelo (comentario de Claude):**

- Cook respalda la base e, leída por etapa y no por tiempo. Sus etapas duran desde un millón de años hasta 95, y en el modelo τ también cuenta eras, no días.
- Kemp muestra que hasta los cazadores pagan con energía externa (gasolina y balas, que vienen de no renovables) para cosechar más. Es la misma idea del cobro de T − 1 de Seguridad por usar la tecnología.
- En Rappaport, la distancia entre la casa y el huerto baja el retorno. El modelo ya descuenta el camino. El retorno de 16 a 20 por 1 podría servir de referencia empírica para el rendimiento de los renovables frente al metabolismo. **[Por decidir: usarlo como referencia de calibración o solo citarlo.]**
- La idea de White, citada por Rappaport, sirve de marco en la tesis para medir el avance de la sociedad por la energía aprovechada por persona.

✍ **Edgar, 20 dic: consumo de energía y base e**

**Contexto:** pregunté en un chat aparte si las cifras de Cook (1971) eran de uso metabólico. Claude respondió que no: son la energía total por persona, en cuatro rubros. Cifras de memoria de Claude, verificadas después, el mismo 20 dic, contra la figura de la página 136 (coinciden todas):

| Sociedad | Comida | Casa y comercio | Industria y agricultura | Transporte | Total (kcal por persona al día) |
| --- | --- | --- | --- | --- | --- |
| Primitiva | 2,000 | — | — | — | 2,000 |
| Cazadora | 3,000 | 2,000 | — | — | 5,000 |
| Agrícola primitiva | 4,000 | 4,000 | 4,000 | — | 12,000 |
| Agrícola avanzada | 6,000 | 12,000 | 7,000 | 1,000 | 26,000 |
| Industrial | 7,000 | 32,000 | 24,000 | 14,000 | 77,000 |
| Tecnológica | 10,000 | 66,000 | 91,000 | 63,000 | 230,000 |

El total crece unas ×2.6 por etapa, cerca de e. La comida (que incluye la de los animales) crece unas ×1.4 por etapa. El crecimiento parejo viene de la energía externa al cuerpo.

*“Entiendo que el consumo energético total crece casi exponencialmente conforme avanza la sociedad con la tecnología. Eso podría llevar a concluir que debiera obtenerse exponencialmente más energía y no estoy seguro de que deba programar eso. Dado que el único consumo programado de energía es metabólico, en el modelo busco que el consumo adicional energético se haga usando energía para pagar los no renovables. Es decir, obligo a que la demanda energética crezca conforme crece el precio de los no renovables, sin necesariamente subir los umbrales metabólicos de energía de los agentes. ¿Es razonable? Responde sí o no.”*

*“De ser sí la respuesta, Me parece que una vez verificado, los datos Cook podrían ser parte de la tesis y la justificación para usar la base e. Añadelo y responde “añadido”.”*

**Respuesta de Claude:** sí. En Cook la parte metabólica crece poco y lo que crece de forma pareja es la energía externa al cuerpo. En el modelo esa energía externa es la que se paga por la Seguridad de los no renovables, así que la demanda adicional puede entrar por el precio, sin inventar consumos nuevos.

**Decidido:** una vez verificadas en el artículo de Cook (1971), estas cifras van a la tesis como justificación de la base e. La base e pasa a las líneas base y la base 10 queda como nivel del OFAT (antes era al revés). Actualicé la tabla y la narrativa.

**Cerrado (20 dic): era, τ y costo.** Las líneas base quedan con base e; el diseño está en la narrativa “Cómo debe funcionar” del 19 dic. **Discusión (19 dic):** propuse τ = 0 con costo 0. Claude explicó que τ·(1 + γ) se queda en 0 si empieza en 0; por eso τ pasó a ser el número de era. De memoria, sin verificarlo en las fuentes: Hotelling (1931) respalda un precio que sube de forma exponencial; Barnett y Morse (1963) midieron costos reales que bajaron porque la tecnología le ganó al agotamiento; la tasa de retorno energético del petróleo cae con el tiempo. En la historia de las puntas de flecha el costo por unidad da un solo salto grande (al pasar a la metalurgia) y luego se queda parejo; lo que crece de forma pareja es la energía total por persona. El costo nunca fue logístico y no hubo ninguna prueba con base e. Antes de este cambio, medido en corridas viejas: τ medio de 2.0 a 2.3 en 20,000 días.

**Cuidado de método (leído en el código y en las líneas base):** hoy las tres líneas base tienen encendido METABOLISMO_CRECE_PIB. Con él, el metabolismo de cada persona crece ×(1 + r) cada vez que cruza hacia arriba un umbral, con r la tasa diaria del PIB per cápita. O sea, los umbrales metabólicos sí suben con el PIB. Es compatible con Cook si ese crecimiento es pequeño (la comida crece ×1.4 por etapa), pero hay que medir en pilotos cuánto sube el metabolismo, para que no se vuelva la vía principal de la demanda. **[Por decidir: mantenerlo, o apagarlo para que toda la demanda adicional pase por el precio de los no renovables.]**

✍ **Edgar, 19 dic (noche, segunda vuelta): mis respuestas a las citas de Claude**

**Cita de Claude:** “PIB: sí, hoy solo cuenta lo extraído. Recomiendo sumar la Seguridad transmutada, porque es producción nueva, y no sumar la reventa, porque solo cambia de dueño.”

*“De acuerdo.”*

**Qué queda:** el PIB suma la Seguridad transmutada y no la reventa (renglón del PIB en la tabla).

**Cita de Claude:** “Cuidado de método: con tu regla, transmutar cuesta por unidad lo mismo que abrir la era. Entonces a nadie le conviene juntar la apertura, porque lo que se gana al abrir (la tecnología) no entra en lo que los agentes comparan. Antes de calibrar hay que comprobar en pilotos que las eras sí avanzan.”

*“Efectivamente, lo que se gana al abrir la tecnología no entra en la comparativa. Al ser el mismo costo de transmutar que de reactivar, la elección quedará en lo que quede más cerca. Sí, hay que revisar que las eras avancen”*

**Qué queda:** quien necesita Seguridad elige entre transmutar y reabrir por cercanía. Los pilotos del diseño nuevo deben medir cuántos días dura cada era y si alguna se queda sin abrir.

**Cita de Claude:** “Contradicción: aceptaste ‘costo 0 en la era 0’, pero tu ejemplo usa 10^0 = 1. Lo marqué como ‘[Aclarar]’. Recomiendo 10^τ, que da 1 en la era 0, igual que hoy.”

*“De acuerdo”*

**Cita de Claude:** “Recomiendo 10^τ, que da 1 en la era 0, igual que hoy.”

*“De acuerdo”*

**Qué queda:** la era 0 cuesta 10^0 = 1, como hoy. Se quitó el [Aclarar] del renglón de la era.

**Cita de Claude:** “Cuidado de método: hoy cada persona ahorra solo lo que cuesta una unidad, así que esa meta tiene que subir a la apertura entera. Además, la apertura se multiplica por diez en cada era, y una sola persona puede no alcanzarla nunca. Si nadie abre, la Seguridad solo sale de la venta y la transmutación. Hay que medir en pilotos en qué era se detiene la sociedad.”

*“No. Para que el parche se reactive basta con que un solo agente haya juntado energía suficiente para extraer una unidad de seguridad al costo del parche. Es decir, no es necesario que un solo agente pague toda la seguridad contenida en el parche no renovable.”*

**Qué queda:** reabrir cuesta una unidad al precio de la era nueva (10^τ). La meta de ahorro de hoy ya sirve y el aviso de Claude queda retirado. Como reabrir y transmutar cuestan ahora lo mismo por unidad, el costo de transmutar dejó de ser “la apertura entre la Seguridad del parche” y pasó a ser 10^τ. Cambiaron los renglones de apertura, mercado y transmutación, y la narrativa. Queda por decidir si el parche reabierto es para todos o solo para quien lo abrió; Claude recomienda que sea para todos.

**Paquetes de Kurzweil:** pedí evaluar si en el código existen los paquetes de renovables (pagar k de energía para recibir hasta k!). Existen y están apagados. El resumen y la recomendación de Claude están en el último renglón de la tabla.

**Orden de la bitácora:** pedí los pendientes brevísimos arriba, bajo PENDIENTES, y las entradas bajo ENTRADAS en orden cronológico estricto, lo más reciente primero y con una línea entre días. Claude movió las entradas del 17 dic (literatura y factores del OFAT) y la lista viva de variantes (8 y 14-15 dic) a su día, intercaló las entradas de marzo de 2026 de las dos fuentes, y pasó a ANEXOS, al final, el detalle de los pendientes, los cerrados, la guía de lectura, las ramas vivas y las fuentes.

✍ **Edgar, 19 dic (noche): mis comentarios a la tabla del mercado de Seguridad**

*Sobre el factor τ: “Me parece que debe empezar en cero, y que ese valor tau debe estar asociado al costo de extracción de la seguridad de los parches no renovables, de modo que con el valor tau=0, el costo de extracción sea cero para ese nivel. Así, al aumentar el nivel, aumenta el costo de extracción en proporción.”*

*Sobre la reposición: “El relleno, el cambio de era y el aumento del costo de extracción deben ocurrir cuando los agentes ahorren suficiente energía para realizar el pago único de apertura y extraer la seguridad que necesiten, el pago único de apertura funciona tanto para reactivar el parche no renovable como para que los agentes reciban del parche no renovable tanta seguridad como hayan pagado, al nuevo costo de extracción. Se puede decir que cuando tau sube de nivel en un parche, hay un cambio de era local para el parche. Y cuando el promedio de tau de todos parches no-renovables cambie al siguiente entero (ahí aplica una división entera mod) se da el cambio de era global, me parece que solo para efectos de registro. El objetivo es que al aumentar tau, el agente que extrae del nuevo tau adopta automáticamente la tecnología T al nivel tau, ese nivel de tecnología le debe permitir multiplicar la cantidad de energía que extrae por parche renovable, es decir, si le resta n unidades al parche de renovables, recibe en realidad n\*T unidades de enegía. Sobre el crecimiento del costo de extracción, me parece que debe ser exponencialmente, ¿qué piensas, qué dice la literatura?, por eso propuse con base 10, pensando de forma análoga a Kurweiz; si no recuerdo mal, el modelo definido para el crecimiento del costo de extracción es logístico y por tanto, suavizado, no debiera ser así, probablemente tengamos otro modelo, creo que en algún momento probamos con la base e. No me queda claro si con lo anterior el costo de extracción de seguridad y la extracción de energía crecen al mismo ritmo, me parece que no, uno es exponencial y el otro no, de forma análoga a este autor que dice que la población crece a un ritmo distinto que la comida. Esto debe estar en todas las líneas base vigentes.”*

*Sobre cómo sube el costo: “Una parte ya la comenté en el comentario anterior. Justamente, la idea es que un costo alto de extracción por unidad recurso no renovable aplique para siempre a quienes necesitan la seguridad con un costo creciente de extracción, y que a la vez se vean beneficiados por el incremento en nivel tecnológico que redunda en una mayor obtención de energía de los parches renovables. Coincido en que debe haber un costo de apertura para la extracción de seguridad desde los parches no renovables en las eras subsecuentes. ¿De cuánto es ese costo de apertura? No lo sé. Me encantaría que emergiera del modelo y que fuese exponencial.”*

*Sobre la extracción cooperativa: “En este momento, la extracción cooperativa es casual: varios agentes coinciden en un solo parche (renovable o no) para extraer sin ponerse de acuerdo previamente. Sospecho que las reglas actuales del simulador no bastan para que los agentes casualmente coincidan con suficiente energía para reactivar el parche pagando entre todos pago_unico_apertura. Revísalo y comenta.”*

*Sobre cuándo abre el mercado: “El mercado abre cada vez que se agotan todos los parches no renovables. El mercado se cierra cada vez que al menos un parche aumenta de nivel. Me queda claro que la apertura y cierre tendrán intermitencias, pues cuando se haga el primero pago_único_apertura de la era, el mercado se cerrará y se volverá a abrir cuando, quizá, ese único parche_no_renovable se agote por no haber, quizá, otro parche_no_renovable reniciado. Para cerrar el ciclo, sucederá que los agentes con mayor T puedan extraer seguridad adicional para vender cuando necesiten energía, porque la seguridad que tengan por encima de su umbral pueden venderla con mayor beneficio que yendo ellos mismos a extraerla de un parche renovable, no me queda claro exactamente como hacerlo, me parece que una opción adicional para que agente evalúe para extraer energía debe ser vender la seguridad que tiene encima y bajo su umbral (bajo su umbral con Killswitch encendido), así el agente vendedor y el agente comprador pueden coincidir (no necesariamente deben) en un punto medio para entregar la transacción. Esto implica que además de lo actual, si un agente_necesita_energía tiene mas cerca a un agente_buscando_seguridad que a un parche_renovable y hay suficiente seguridad y energía en los correspondientes agentes. No sé si con las reglas actuales del simulador los agentes hagan lo anterior sin tener que programarlo explícitamente, ¿que piensas? Esto me lleva a pensar si es necesario programar también que los agentes se dediquen a extraer seguridad para revenderla. Yo creo que no se debe programar pues ya está para eso el indicativo de identificar extractores y comerciales (eso viene desde netlogo). Y también me lleva a pensar si es necesario considerar el comercio en el mercado como parte del PIB. Según recuerdo que está ahora definido el PIB, se cuenta solo la extracción, no el intercambio. ¿ES así?”*

*Sobre la transmutación: “La facultad de transmutar se debe activar durante la escasez como se definió antes: desde que se agota contenido de TODOS los parche_no_renovable y hasta que se reactiva al menos un parches_no_renovable.” “Por una parte, la cantidad que se vende del haber de los agentes por encima de su umbral con killswitch apagado y por debajo de su umbral con killswitch encendido. Por otra parte, la cantidad que se transmuta estará sujeta a la duración de la escasez, pues la facultad de transmutar se apaga al reiniciarse al menos un parche con pago_unico_apertura.” “Va a ser el pago_unico_apertura más bajo vigente, dividido entre la cantidad de seguridad contenida en el parche del que se tomó el valor de pago_unico_apertura.” “El precio_oferta debe ser local, para que el vendedor/transmutador sea comparable (por el agente comprador) con los parches y agentes vendedores/transmutadores a su alrededor.”*

*Sobre la información del mercado: “Según entiendo, para este punto se conserva la versión actual. El contraste sin_información_plena es con la información de los agentes más cercanos en la vecindad_de_moore_extendida. Si el agente no encuentra lo que requiere en esa vecindad, camina aleatoriamente para salir de ella.” Y sobre los regalos: “Regalos a menores debe estar activo en las líneas base vigentes y no es un factor de OFAT.”*

Dónde va: Capítulo 4, en la descripción de los no renovables, la tecnología y el mercado de Seguridad, cuando el diseño esté programado. Las respuestas de Claude están en los hilos de comentarios de la tabla.

Cuidado de método: si transmutar cuesta por unidad lo mismo que abrir la era, nadie tiene motivo para juntar la apertura, porque la ganancia de abrir (la tecnología) no entra en lo que los agentes comparan. Hay que comprobar en pilotos que las eras sí avanzan antes de calibrar.

- **19 dic [CL]:** escribí cómo debe ser el agotamiento de los no renovables y el mercado de Seguridad entre eras. Pedí comparar, punto por punto, lo que hoy hace el simulador con lo que debe hacer según mi texto. La comparación sigue a mi revisión del 18 dic sobre el nivel "τ fijo" del OFAT (interruptor TAU_PARCHES_FIJO). La columna izquierda la leyó Claude en el código y el changelog, no en una corrida nueva. La derecha es mi texto con las preguntas y comentarios de Claude. No se cambió código. La calibración etapa 1 está detenida. Por la noche comenté la tabla. Claude respondió en cada hilo, quitó los renglones que mis comentarios resolvieron (reposición, venta de existencias, condiciones del vendedor y del comprador, regalos a menores, cuentas y calibración), agregó los que surgieron y actualizó las dos narrativas.

✍ **Edgar, 19 dic: La escasez entre eras y el mercado de Seguridad**

*“Sobre el agotamiento absoluto de los no renovables: la intención era que el costo de los no renovables fuera tan alto inicialmente, que obligará a juntar suficiente energía para volver a extraer nuevamente no renovables, replicando de forma efectiva una transición tecnologica. Si recuerdo bien, probamos con elevar el costo con 10 a una potencia. Algo grave paso, de modo que cambiamos al esquema actual de crecimiento de costo (recuérdame cuál es). Adicionalmente, la intención es que, mientras el agotamiento durara (escasez inter eras) la seguridad fuera: a) provista por los agentes a cambio de un pago en unidades de energía. Los agentes vendedores de seguridad “transmutan” en seguridad una parte de la energía que reciben como cobro y se quedan con el resto en su haber de energía. b) Los agentes que tienen seguridad en su haber pueden venderla a otros agentes cobrando energía a cambio. Es decir, a) transmuta y b) vende sus existencias, y ambas reglas son de aplicación simultánea y consecutiva, si el agente se termina sus existencias puede transmutar. ¿De qué debe depender que la compra venta y/o transmutación (además del agotamiento/escasez)? depende del beneficio obtenido para las partes: para el vendedor/transmutador, que obtengan más energía de la transacción que de la búsqueda de energía en el parche más cercano, y podrá subir el precio como ya definimos. Para el comprador, que obtenga la seguridad que necesita al beneficio posible. Qué me falta considerar?”*

**Dónde va:** Capítulo 4, en el párrafo “Tecnología, encarecimiento y agotamiento van ligados por diseño” y en la descripción del mercado de Seguridad.

**Cuidado de método:** si este diseño pasa a ser la base, cambia la base de la calibración. Ver el último renglón de la tabla.

**Calibración detenida (19 dic, por decisión mía).** La detuve para revisar primero este diseño. Habían terminado 87 de 160 corridas (pilotos 224 a 233 completos, 7 de 8 en el 234). Quedaron 7 corridas a medias en el 234 y el 235, sin resultado.json, y del 236 al 243 no se empezó nada. Si el diseño de la escasez entre eras pasa a la base, la calibración se repite completa. Esa misma noche decidí que sí entra a todas las líneas base vigentes.

**Mi decisión (19 dic): la regla de los regalos entra a las líneas base** (UMBRAL_SUMA_REGALOS en la 159, la 166 y la 170). Comprobado: las líneas base quedan iguales a los pilotos 219, 221 y 223 de la ronda 40. Lo que recomendó Claude era dejarla fuera, porque cambia muertes de niños por muertes de adultos de 30 a 45 años y empeora la distancia a Siler. La calibración se relanza con la regla.

#recursos #economia #seguridad #ofat #calibracion #autor

---

- **18 dic [CL]:** terminó el piloto de la regla de los regalos (ronda 39). Ninguna semilla se extinguió. Con la regla mejora la supervivencia a 15 años (0.35→0.51 en la 159, 0.47→0.57 en la 170, casi igual en la 166). Pero la herencia de Social y Estima se come la regla: cada herencia sube el umbral del heredero entre 20 y 75 veces, y los de 18 a 30 años terminan con umbrales de Estima de 245 a 464 (7 a 30 sin la regla).
  - **Mi decisión:** descarto la herencia de umbrales (HERENCIA_UMBRALES), gradual o no, y la apago en todas las líneas base. La herencia al morir es solo de la Energía y la Seguridad que deja quien muere (excluyo de forma explícita Social y Estima), solo cuando mueren los padres, en partes iguales entre los hijos vivos sin importar su edad (interruptor HERENCIA_SOLO_ENERGIA_SEGURIDAD, identidad verificada).
  - Al revisar qué opciones pedí apagar o encender sin que se atendiera, solo apareció una: el apagado de HERENCIA_UMBRALES en las líneas base, que pedí al cerrar D4 y solo se aplicó en los pilotos con regalos. Por eso la comparación de la ronda 39 mezcla dos cambios.
  - Ronda 40 (218-223) lanzada: las tres ramas con la línea base nueva, con y sin la regla de los regalos, mismas 4 semillas que la ronda 39.
  - **Referencias faltantes, cerradas.** Subí reconstrucciones hechas con DeepSeek de las 6 referencias sin acceso abierto, más las páginas web del proyecto Isle Royale y un texto del artículo de Holland y Miller sacado del escaneo. Las renombré al estándar `AutorAño_reconstruccion_DeepSeek.pdf`. Se citan sin texto textual (decisión mía). Comprobado en Crossref, el registro público de DOI: Capen, Spitz y Leiter existen con esos datos. Robbins 2017 no existe: su DOI es de otro artículo (Ramesh et al., sobre modelos de distribución de especies). Lo sustituí en la tesis por Granjon et al. 2020 (Animal Conservation), que sí existe. El PDF de Robbins 2011 que subí era idéntico al que ya estaba: lo moví a `docs/literatura/_duplicados`.
  - **MiKTeX funciona.** El aviso de “versión de Windows no soportada” no impide compilar. La tesis compiló con su bibliografía: 191 páginas, sin citas rotas. Corregí dos cosas de la bibliografía: las entradas comentadas con @ rompían BibTeX, y a Gompertz 1825 le faltaba la revista.
  - **Pizarra HTML:** hice el commit de la versión que el Analytics regeneró el 18 dic (ronda 39).
  - **Plan de corridas y lotes** (C3 en los pendientes): unas 2,950 corridas y unos 35 días de máquina, de los cuales 29 son del OFAT. La recalibración de la bianclada empieza al terminar la ronda 40.
  - **Por la tarde revisé el OFAT.** La base pasa a edad de inicio 33.5 (con 12 la extinción es casi segura) y la calibración se hace con 33.5. Quito del OFAT, por ser condiciones de diseño: extracción solo de lo que falta, hacinamiento, extracción individual y herencia al morir. Agrego no renovables ×0.5 y ×2 y “misma celda” en lugar de las vecindades de 4 y 24. Necesidades sin crecimiento suma un solo nivel. Sin compraventa y sin recargo se quedan.
  - **τ fijo no probaba lo que dice su nombre.** Leído en el código: un parche no renovable que se vacía SIEMPRE se rellena a su capacidad inicial, con τ fijo o sin él; lo que hace τ fijo es que no se encarezca. Con τ fijo, el no renovable se vuelve renovable a costo constante. Creé NO_RENOVABLES_SIN_REPOSICION (el parche se agota y no vuelve) y entra como nivel aparte. En la tesis declaro que tecnología y encarecimiento van ligados por diseño.
  - Borré la copia duplicada de Robbins 2011.
  - **Ronda 40 terminada.** Supervivencia a 15 años, base contra regla de los regalos: 0.31→0.43 (159), 0.59→0.66 (166), 0.42→0.56 (170). Crecimiento anual 0.5→0.4 %, −0.3→0.3 %, 0.3→1.0 %. Distancia a Siler (menor es mejor) 1.48→1.94, 1.77→2.11, 1.88→2.20. Ninguna semilla se extinguió. Sin herencia de Social y Estima desaparece la explosión de umbrales de la ronda 39 (Estima de 18 a 30 años: 6 a 12). Con la regla sube el umbral de Energía de 18 a 30 años (69→193 en la 159), sobre todo por la lactancia.
  - Lancé la calibración, etapa 1 (pilotos 224-243, 160 corridas, edad 33.5). NO_RENOVABLES_SIN_REPOSICION no es nuevo: así era el modelo hasta el 10 ago 2026, cuando al crear las eras se cambió al relleno sin dejar interruptor.

  #ramas #calibracion #reproduccion

---

- **17 dic [CL]:**
  - **regla de los regalos** (UMBRAL_SUMA_REGALOS): lo regalado sube el umbral 1 a 1; cierra D3 y D4; identidad verificada con el interruptor apagado; piloto de la ronda 39 (212-217) lanzado;
  - frenado por hacinamiento quitado de las bases; semillas del OFAT: 32, sin confirmación;
  - columnas de hijos vivos y muertos en el perfil por edad;
  - 22 PDF de la literatura en disco (faltan 6);
  - gestación de 273 a 268 días (de la concepción u ovulación al parto, Jukic 2013); Bongaarts 1978 en disco y comprobado;
  - **nuevo enfoque de tres modelos** (bianclada calibrada a 1 % de crecimiento, monoanclada por k, sin motor) con OFAT en las tres;
  - limpieza de corridas;
  - edad al último hijo (corte en 55, solo para validar);
  - literatura descargada;
  - borrador del OFAT;
  - esta bitácora.
  - **Criterio (salió de pendientes el 19 dic): validar** quiere decir comparar los resultados contra las cifras de la literatura. La distancia sirve para validar rápido y, al mismo tiempo, para buscar algo cercano al óptimo. Las tres ramas se comparan contra la distancia y contra cada cifra que la forma.
  - **Corridas de calibración:**
    - deben ser suficientes en sentido estadístico;
    - criterio extra: al final de la corrida, la población es mayor que la inicial.
    - Medido el 17 dic en 52 pilotos con 4 semillas: el crecimiento varía 0.26 puntos de semilla a semilla en la mediana, y 0.37 en el cuartil alto. Para un margen de ±0.2 puntos con 95 % de confianza se necesitan de 7 a 13 semillas para medir una sola configuración. Para comparar dos (un nivel del OFAT contra la base) hacen falta 32, porque la diferencia suma el ruido de las dos: con 32 el margen es ±0.18 puntos.

  ✍ **Edgar, 17 dic: Nuevo alcance y enfoque de la tesis**

  *"Con lo anterior, cambiamos el alcance y enfoque de la tesis. Ahora comprende el diseño "evolutivo" de una sociedad artificial basada en la teoría de necesidades de Maslow, usando modelado basado en agentes; la calibración aproximada de ese modelo con datos obtenidos de la literatura y su comparación con un dos modelos adicionales: el monoaclado también con motor de probabilidades de reproducción y muerte  y el sin_motor cuya dinámica poblacional resulta puramente de la relación entre satisfacción de necesidades y consumo de recursos."*

  **Dónde va:** Introducción (objetivo y alcance), Resumen y el cierre del Capítulo 4.

  **Por qué encaja:** el "diseño evolutivo" lo documenta el árbol de diseño (anexo de diseños probados y descartados). La "calibración aproximada" es honesta, porque se ajustan pocos parámetros a pocas cifras de la literatura.

  **Cuidado de método:** la sin_motor no es "puramente" necesidades contra recursos. También la mueven reglas fijas, como la dote, la gestación, la lactancia y la edad fértil. Conviene decir "sin sorteo de probabilidades".

  **Nota:** el texto dice "un dos modelos" y "monoaclado". Al pasarlo a la tesis se escribe "dos modelos" y "monoanclado".

  #mortalidad #reproduccion #recursos #ofat #calibracion #ramas #tesis #literatura #autor

---

### 17 dic 2026: literatura reunida (antes `docs/literatura/INDICE.md`)

Las 95 referencias de `referencias.bib` se buscaron en OpenAlex y en sitios de autores. Los PDF viven en `docs/literatura/` y no van a git, porque tienen derechos de autor.

- **En disco (20):** Siler1979, RobertsDunbar2015, Robbins2011, Stokes2024, Lorenz2005, FerrerCarbonell2005, Newman2003, DaniKodandaramaiah2017, Stewart1973, Gurven2007, FAO2004, Burstedde2001, Kaplan2000, Grimm2005, Jukic2013, KonnerWorthman1980, Almaatouq2016, Karst1987 (reseña de Schofield), Volk2013, Sphere2018.
- **En Drive, carpeta Maslow/Artículos (11):** Maslow1943, WilenskyRand2015, CIPRES1990, epstein1996growing, Hagerty1999, Dyatlov2020, Foramitti2023, Batty1974, Piao2025AgentSociety, Bauman2009, Shannon1948.
- **Schofield 1985:** sin escaneo. Sus ecuaciones se citan desde FAO 2004, Tabla 5.2, que las conserva.
- **Libros, páginas web y documentos institucionales:** sin PDF de artículo. Se citan por su ficha.
- **Sin acceso abierto (28 el 17 dic), estado al 18 dic:** subí 22 (Bongaarts1978, Gompertz1825, CluttonBrock1991, Putter2007, Rotella2021, Lachman2004, BeckerLewis1973, KaplanMeier1958, Allison1982, SmithFretwell1974, HollandMiller1991, Diener1999, Williams1966, MarinBeluffi2018, Shaffer1981, HegselmannKrause2002, Thaler1988, Grimm2006, MannWhitney1947, Hardin1968; Siler1979 y Volk2013 ya estaban). Faltan 6: Capen1971 (10.2118/2993-PA); Robbins2017 (10.1016/j.biocon.2017.07.015); Kottusch2009 (Archiv für Kriminologie 224: 184-191); Leiter1982 (JAMA 248: 2306-2307; el DOI anotado antes no corresponde); Spitz1945 (10.1080/00797308.1945.11823126); Vucetich2012 (informe anual 2012 del Isle Royale Wolf-Moose Project, PDF en la web del proyecto).

#mortalidad #amistad #hacinamiento #ramas #literatura

---

### 17 dic 2026: factores del OFAT (antes pestaña y `docs/ofat_factores.md`)

- **Propuesta (Claude, aceptada para explicarse en la tesis y en la bitácora):** donde la literatura da un rango, los niveles del OFAT salen de ese rango y no de multiplicar por 3 o dividir entre 3.
- **Primer caso, la infertilidad posparto:**
  - Kaplan et al. (2000, Tabla 1) dan intervalos entre nacimientos de 37.6 meses (Ache), 45.1 (Hiwi) y 41.3 en promedio.
  - En el marco de Bongaarts (1978), el intervalo es la infertilidad posparto más 18.5 meses fijos: 7.5 de espera a la concepción, 2 de pérdidas y 9 de gestación.
  - Por eso la infertilidad queda en 19.1 meses (Ache), 26.6 (Hiwi) y 22.8 (promedio).
  - Con meses de 30.44 días (365.25 ÷ 12), son **581, 810 y 694 días**. El 694 es el valor base del modelo.
  - El primer borrador decía 594 y 822 días: era una conversión equivocada y se corrigió el mismo día.

#### Niveles tomados de la literatura (arriba) y lista de factores con mis marcas

OFAT (*one factor at a time*, un factor a la vez) cambia una sola cosa respecto a la línea base y mide qué pasa. Ahora se corre en las tres ramas: bianclada (170), monoanclada (166) y sin motor de muerte (159), con los mismos factores.

#### Cómo leer esta lista

- **Comprobado:** lo que leí en el código o en `programas/utilidades_ofat/lineas_base.json`, y las cifras de Kaplan et al. 2000, que leí en el PDF.
- **Sin cita textual todavía:** las fuentes de la columna Literatura que salen de comentarios del código o de la bitácora. Antes de la tesis hay que copiar el texto exacto del PDF. Los que no tengo están en la bitácora (pendientes, grupo G), con su DOI.
- **Idea central (propuesta mía):** donde la literatura da un rango, los niveles del OFAT deberían salir de ese rango y no de multiplicar por 3 o dividir entre 3. Por ejemplo, el intervalo entre nacimientos va de 37.6 meses (Ache) a 45.1 (Hiwi) en Kaplan 2000, Tabla 1. Así cada nivel tiene una razón y se evita afinar de más. Donde no hay rango en la literatura, el factor es un interruptor (encendido o apagado) y no lleva valor.

#### A. Factores que siguen y no cambian de sentido

| Factor (escenario viejo) | Qué cambia | Base vigente (170 / 166 / 159) | Prueba propuesta | Literatura para el valor | ¿Se corre? |
| --- | --- | --- | --- | --- | --- |
| **Concentración de recursos** (E3) | Los recursos quedan en una zona | Repartidos en las tres | Concentrados | Ninguna: es un interruptor | Sí |
| **Concentración de personas** (E4) | La población empieza junta | Repartida en las tres | Junta | Ninguna: es un interruptor | Sí |
| **Recursos y personas concentrados** (E5) | E3 y E4 juntos | Repartidos | Ambos juntos | Ninguna | Sí |
| **Hacinamiento que resta Seguridad y Social** (E11) | El amontonamiento ya no resta | Resta | No resta | Sphere 2018: 3.5 m² cubiertos por persona (en el código; falta cita textual) | Sí |
| **Hacinamiento que frena el paso** (E32) | El amontonamiento ya no frena | Frena: la velocidad baja hasta quedar en 40 % de la normal | No frena | **Sin fuente.** El 0.4 lo propuso DeepSeek el 18 dic 2025 al programar la densidad como estrés; mi pedido de ese día no traía el valor. Burstedde 2001 no lo respalda. Candidata: el diagrama de velocidad contra densidad de peatones (Weidmann 1993), sin revisar | Sí → **sale (17 dic)**: se quitó el frenado de la base. Weidmann 1993 relaciona la velocidad con personas por m², y el modelo no le da m² a la celda, así que no hay número traducible |
| **KillSwitch** (E2) | Se puede quitar toda la Energía a otro | Apagado | Encendido | Ninguna: es un interruptor | Sí |
| **Unidad de extracción** (E10) | Extracción por bloque (hasta 10 por viaje) contra extracción por unidad (lo que falta). Desde el 21 dic la base es por unidad | Por unidad | Por bloque | Ninguna | Sí |
| **Dotación de los fundadores** (E12/E13) | Recursos con que empiezan los 100 iniciales | ×1 | ×3 y ×1/3 | Ninguna. Sin rango, propongo dejarlo en interruptor o en un solo nivel | Sí |
| **Dotación de los nacidos** (E14/E15) | Recursos con que nace cada hijo | ×1 | ×3 y ×1/3 | Igual que el anterior | Sí |
| **Tecnología que rinde** (E17) | T se queda en 1 | T crece | T fijo | Ninguna | Sí |
| **τ, costo creciente de los parches** (E18) | τ se queda en 1 | τ crece | τ fijo | Ninguna | Sí |
| **Regalos a menores** (E19) | Familiares y conocidos ya no regalan a los menores de 12 | Regalan | No regalan | Kaplan 2000: los niños forrajeros reciben más de lo que producen hasta cerca de los 18 años (en el PDF, por citar textual) | Sí |
| **Compraventa de Seguridad** (E20) | No se puede comprar Seguridad | Se puede | No se puede | Ninguna | Sí |
| **Recargo por demanda** (E21) | El vendedor no sube el precio al ser elegido | Sube | No sube | Ninguna | Sí |
| **Elección por costo total** (E22) | Se elige el vendedor más cercano | Por costo total | Por distancia | Ninguna | Sí |
| **Cantidad de renovables** (E28/E29) | Recursos renovables y su reposición | ×1 | ×0.5 y ×2 | Ninguna. Sin rango | Sí |
| Cantidad inicial de no renovables (nuevo, 23 dic) | Unidades de Seguridad en los parches al inicio y en cada relleno (NO_RENOVABLES_FACTOR). Fija cuánto dura una era | ×1 (1,000 unidades) | Por decidir. Propuesta de Claude: ×10 y ×1,540 | Ninguna para ×1 ni ×10. ×1,540 sale de comparar 7.7 mil millones (metaanálisis de la capacidad de la Tierra) con unos 5 millones de personas hacia 10,000 a. C. | Sí (pedido el 23 dic) |
| **Extracción cooperativa** (E31) | Cada quien saca solo lo suyo | Cooperativa | Individual | Ninguna | Sí |
| **Vecindad de intercambio** (E37/E38) | Alcance de los encuentros | Moore (8 vecinos) | von Neumann (4) y Moore 2 (24) | Ninguna. Son las tres vecindades usuales en autómatas celulares | Sí |
| **Información del mercado** (nuevo, 21 dic) | Si la persona sabe desde lejos que su destino ya no sirve (plena) o solo lo descubre al tenerlo al lado (local) | Local (desde el 21 dic) | Plena (INFORMACION_MERCADO) | Ninguna: es un interruptor. Holland y Miller (1991) como marco de información local | Sí (pedido el 21 dic) |
| **Base del costo por era** (E16 nuevo, 21 dic) | Qué tan rápido se encarece la Seguridad de una era a la siguiente | e ≈ 2.718 | Fibonacci, φ ≈ 1.618 (la base 1 se descartó) | Cook (1971) para e. Fibonacci no viene de datos de energía | Sí (ronda 46) |

#### B. Factores que siguen, pero la base cambió y hay que redefinirlos

| Factor (escenario viejo) | Por qué cambia | Base vigente (170 / 166 / 159) | Prueba propuesta | Literatura para el valor | ¿Se corre? |
| --- | --- | --- | --- | --- | --- |
| **Comparación por edad** (E6, E26) | La base ya no es la de noviembre | `promedio_vecinas` en las tres | Con toda la población (`comoda`) y por grupos de edad sin suavizar (`bandas_comoda`) | Ferrer-Carbonell 2005, ya descargado: la gente se compara con su grupo de referencia (por citar textual) | No, la vara vigente y de todas las líneas base es promedio_vecinas |
| **Crecimiento de necesidades** (E8, E9, E36) | El 10 dic NeedsGrowthFactor se separó en cuatro: umbrales, metabolismo, velocidad y olvido. En la base, umbrales y metabolismo ya siguen al PIB per cápita en las tres | El factor solo queda para lo que no se separó | Probar **umbrales con PIB contra sin PIB** (`UMBRAL_CRECE_PIB`) y **metabolismo con PIB contra sin PIB** | Ninguna para el factor. La tasa es la del PIB del propio modelo | La tasa base es el PIB como ya se ha definido. El contraste será con tasa de crecimiento cero. Sirve como **modelo nulo**: muestra cuánto de lo que pasa en la simulación se debe a que las necesidades crecen. En la tesis conviene escribirlo así, "contraste sin crecimiento, fuera de la teoría", para que nadie lo lea como una alternativa a Maslow |
| **Memoria de intercambios** (nuevo, salió de E8) | Ahora es su propio parámetro, `TASA_OLVIDO` | 0 en las tres (sin desgaste) | 4.1e-4 diario | **Roberts y Dunbar 2015**, PDF correcto en disco desde el 17 dic: la cercanía con los amigos baja y la de la familia sube en 18 meses (p. 11). El 10.7 % en 9 meses no está escrito en el texto (ver la tabla de fuentes) | No, el mecanismo vigente "0 en las tres (sin desgaste)" es el único a probar |
| **Velocidad por edad** (E25) | La base usa la velocidad de marcha por edad | `marcha` en las tres | `infancia` (regla de noviembre) | Bohannon y Andrews 2011 (en el código) | No, el mecanismo vigente "`marcha` en las tres" es el único a probar |
| **Herencia de umbrales** (E33) | Descartada el 18 dic: apagada en todas las líneas base | Apagada | No aplica | Ninguna | No, queda fuera del OFAT |
| **Regla del parto** (E16) | La base cobra el parto en la gestación (`GESTACION_REAL`, dote apartada) | Dote apartada | Regla original | Ninguna | No, el mecanismo vigente "Dote apartada" es el único a probar |
| **Consumo diario** (E30) | La base usa consumo por edad (Schofield 1985 y FAO 2004) | 0.18 por edad | 0.05 (hambre lenta) | Schofield 1985 y FAO 2004 (en el código). Sin rango para el valor alterno | No, el mecanismo vigente "0.18 por edad" es el único a probar |
| **Olvido de amistades** (E34) | En la base nueva la amistad es de un solo lado (`AMISTAD_UNILATERAL`) y el cupo está apagado | Percentil | Plazo fijo de 365 días | Almaatouq 2016, ya descargado: casi la mitad de las amistades no son recíprocas (por citar textual) | No, el mecanismo vigente "Percentil" es el único a probar |

#### C. Escenarios que ya no son factor

| Escenario viejo | Por qué sale |
| --- | --- |
| **Solo muerte por hambre** (E7) | Ahora es la rama sin motor de muerte (159). No se puede variar dentro de sí misma |
| **Ruleta rusa desde los 100 años** (E24) | En corridas de 30 años casi nadie llega a 100. No cambia nada medible. Si se quiere, va en las corridas largas |
| **Cupo de amistades, Dunbar** (E35) | Está apagado en las tres bases (`CUPO_AMISTAD_ACTIVO` False). Propongo que entre como factor **encendido** contra la base apagada, con Dunbar como fuente, o que salga |

#### D. Candidatos nuevos (mecanismos agregados desde noviembre)

| Factor | Qué cambia | Base vigente | Prueba propuesta | Literatura para el valor | ¿Se corre? |
| --- | --- | --- | --- | --- | --- |
| **Infertilidad posparto** | Días sin poder concebir tras el parto | 694 días | Niveles por el rango de Kaplan 2000: intervalo de 37.6 meses (Ache) y de 45.1 (Hiwi), contra 41.3 en promedio. Equivale a **581 y 810 días**. Cálculo: según Bongaarts 1978, el intervalo es la infertilidad posparto más 18.5 meses fijos (espera a la concepción, pérdidas y gestación). Ache: 37.6 − 18.5 = 19.1 meses; Hiwi: 45.1 − 18.5 = 26.6 meses. Con meses de 30.44 días (365.25 ÷ 12), son 581 y 810 días. La base de 694 sale igual del promedio: (41.3 − 18.5) × 30.44 = 694. Corrige el 594 y 822 del primer borrador, que estaba mal convertido | **Kaplan et al. 2000, Tabla 1**, Bongaarts 1978 y Konner y Worthman 1980 (los tres en docs/literatura) | No, la base vigente es la única a probar |
| **Gestación de 273 días** | Gestación real contra parto inmediato | Gestación real | Sin gestación | Jukic et al. 2013, en docs/literatura: mediana de 268 días de la ovulación al parto (p. 1) | No, la base vigente es la única a probar |
| **Ciclo menstrual** | Fertilidad por ciclo contra fertilidad continua | Encendido | Apagado | Falta referencia | No, la base vigente es la única a probar. Ya habíamos dicho que 28 días es la referencia común |
| **Herencia al morir** | La Energía y la Seguridad del muerto pasan en partes iguales a sus hijos vivos (Social y Estima no, desde el 18 dic) | Encendida | Apagada | Smith y Fretwell 1974, y Clutton-Brock 1991, sobre inversión parental (faltan los PDF) | Sí |
| **Edad de inicio** | Edad de los 100 iniciales (12, 33.5 y 55 años) | Se usaban como réplicas | Dejarlo como réplica, no como factor | Ninguna | Deben ser factor |

#### Lo que queda abierto

1. **Comprobado:** en la base vigente de la bianclada (170) `REPRO_C` es −6, pero `DEFAULT_PARAMS` tiene −16. Al limpiar el simulador, lo que es igual en las tres bases pasa a ser el valor por omisión, como pediste. `REPRO_C` no es igual en las tres, así que se queda en cada base.
2. **Semillas:** 32 por nivel, sin confirmación (sección "Cuántas semillas").
3. **Por hacer:** copiar el texto exacto de cada fuente desde su PDF. No hay que hacerlo para los factores que salgan.

#### Cuántas semillas (decisión del autor, 17 dic)

- **Diseño:** cada configuración se corre una sola vez con las semillas 1 a 32, las mismas en todos los niveles y en la línea base. **Sin corridas de confirmación.**
- **Cómo se reporta:** cada diferencia contra la línea base, con su margen (por ejemplo, −0.45 ± 0.18 puntos de crecimiento anual), sin clasificarla como "efecto" o "no efecto".
- **Justificación (va en main.tex, sección de tamaño muestral):** el error típico de la diferencia entre dos promedios de n semillas es σ × √(2/n). Con el ruido medido del crecimiento anual (σ = 0.37 puntos, el peor caso en 52 pilotos con 4 semillas) y n = 32, el error típico es 0.09 puntos y el margen al 95 % es 1.96 × 0.09 ≈ 0.18 puntos. Con eso se distingue del azar cualquier diferencia de 0.2 puntos o más, la quinta parte de la meta de 1 % de la bianclada.
- **La regla de "al menos 30"** no justifica el número por sí sola: solo hace que el promedio se comporte como una campana, para poder usar la fórmula.
- **Pendiente:** recalcular el margen con el ruido de las líneas base finales cuando corran.
- **Tamaño:** 26 configuraciones (25 niveles más la base) × 3 ramas × 32 semillas = 2,496 corridas. El frenado por hacinamiento (E32) sale del OFAT porque se quitó de la base (ver abajo). El cupo de amistades (E35) también queda fuera.

#### Dónde está cada dato en su fuente (17 dic 2026)

Cada renglón dice la página del PDF en `docs/literatura/` y qué afirma ahí la fuente, en paráfrasis. La frase exacta para la tesis se copia de esa página: la tesis puede citar textual, pero aquí no se transcriben pasajes, para no copiar textos con derechos de autor. **Comprobado:** cada página y cada cifra se leyeron en el texto extraído del PDF.

| Factor o cifra | Fuente y página | Qué dice | Nota |
| --- | --- | --- | --- |
| **Infertilidad posparto (581, 694 y 810 días)** | Kaplan et al. 2000, p. 3 (p. 158 de la revista), Tabla 1 | Columna "Interbirth Interval (months)": Ache 37.6, Hiwi 45.1, promedio de forrajeros 41.3. La nota a aclara que es el intervalo después de un hijo que sobrevive | La resta de 18.5 meses viene de Bongaarts 1978, pp. 115-116 (en disco desde el 17 dic): intervalo sin lactancia = 1.5 + 7.5 + 2 + 9 = 20 meses; con lactancia, la infecundidad posparto más 18.5 (7.5 de espera a la concepción, 2 por pérdidas intrauterinas y 9 de gestación). El modelo usa ahora 268 días de gestación (8.8 meses); con ellos la parte fija sería 18.3 meses y la infertilidad 23.0 meses (700 días), 6 días más que 694. Se conserva 694 porque sale de la descomposición del propio Bongaarts |
| **Regalos a menores (E19)** | Kaplan et al. 2000, p. 6 y Figura 3 | Los niños forrajeros consumen más energía de la que producen durante la infancia. Los adultos producen el excedente que los mantiene | Lo de "hasta cerca de los 18 años" sale de la figura, no de una frase. Conviene citar la figura |
| **Comparación con el grupo de referencia (E6, E26)** | Ferrer-Carbonell 2005, p. 4 (resumen) | Con el panel alemán GSOEP, el ingreso del grupo de referencia pesa en la felicidad casi lo mismo que el ingreso propio | No, la vara vigente y de todas las líneas base es promedio_vecinas |
| **Amistad de un solo lado (E34)** | Almaatouq et al. 2016, p. 2 (introducción) | La gente espera que casi todas sus amistades sean recíprocas, pero en realidad solo cerca de la mitad lo son | No, el mecanismo vigente "Percentil" es el único a probar |
| **Hacinamiento, 3.5 m² (E11)** | Sphere 2018, p. 289 del PDF (norma de alojamiento, indicador de espacio vital) | Mínimo de 3.5 m² de espacio vital por persona, sin contar cocina, baño ni sanitario | En la p. 285 está la razón entre espacio cubierto y lote (1:2) |
| **Velocidad de marcha (E25)** | Bohannon y Andrews 2011, por la tabla de iWalk (descargada en la sesión, 2 páginas) | Velocidad normal de marcha por década de edad, por ejemplo 1.13 m/s de 70 a 79 años y 0.94 de 80 a 99 | Es una tabla secundaria que cita el metaanálisis. Falta el PDF del artículo original |
| **Hacinamiento que frena el paso (E32, 40 %)** | Burstedde et al. 2001, p. 4 | Solo da la velocidad media de un peatón, cerca de 1.3 m/s, para fijar la escala de tiempo del modelo | **No respalda el 40 %.** Origen rastreado: el 0.4 lo propuso DeepSeek el 18 dic 2025 (`docs/conversaciones/deepseek/2025-12-18_MaslowSimulation_Espacio2.md`), sin fuente |
| **Gestación (273 días)** | Jukic et al. 2013, p. 1 (resumen). PDF en disco (el que subiste el 17 dic es idéntico) | La mediana de la ovulación al parto fue de 268 días, con un rango de 37 días | **Diferencia:** el modelo usa 273. Si la gestación cuenta desde la concepción, Jukic da 268 |
| **Infertilidad por lactancia** | Konner y Worthman 1980 (Science), 6 páginas | El amamantamiento frecuente entre los !Kung suprime la función ovárica y espacia los nacimientos | Es un escaneo sin texto extraíble. La página se busca a mano |
| **Consumo por edad (E30)** | FAO 2004, Tabla 5.2 (ecuaciones de Schofield) | Ecuaciones del metabolismo basal por edad y sexo | Se cita por FAO 2004 porque Schofield 1985 no está disponible |
| **Forma de la curva de muerte (puntaje Siler)** | Siler 1979, p. 2 del PDF (p. 750 de la revista), resumen | Modelo de riesgos competidos con tres componentes: uno que baja en la infancia, uno constante en la madurez y el de Gompertz en la vejez | El 0.2335 de muerte antes del año que usa la distancia sale de la curva de Siler ajustada, no de una tabla |
| **Supervivencia a 15 años (0.55 a 0.60)** | Gurven y Kaplan 2007, p. 6, Tabla 2 | En promedio sobreviven a los 15 años el 57 % de los niños entre cazadores-recolectores, el 64 % entre forrajeros-horticultores y el 67 % entre cazadores-recolectores aculturados |  |
| **Mortalidad infantil de referencia** | Volk y Atkinson 2013, p. 2 | Mortalidad antes del año de 26.8 % en promedio en el entorno de adaptación evolutiva, y antes de la pubertad de 48.8 % | Sirve para validar el 0.2335 de Siler |
| **Memoria de intercambios (TASA_OLVIDO 4.1e-4)** | Roberts y Dunbar 2015, Hum Nat 26:426-450, p. 11 del PDF (lo subiste el 17 dic) | La cercanía emocional con los amigos bajó en 18 meses y la de la familia subió. De los amigos del círculo íntimo, 48.6 % seguía ahí al final, contra 70.3 % de los familiares | **El 10.7 % en 9 meses no aparece escrito.** Quizá se leyó de la Figura 1. Como el factor salió del OFAT (la base es 0), solo hace falta si la tesis menciona el 4.1e-4. El PDF equivocado quedó como `GrayParkinsonDunbar_risa_mal_nombrado.pdf` |

Pendientes de esta revisión:

- el original de Bohannon y Andrews 2011 (Bongaarts 1978 ya está en disco);
- frenado por hacinamiento: quitado de la base el 17 dic (decisión mía si no había dato traducible);
- gestación: pedí 28 × 9 = 252 días; por confirmar, porque queda por debajo de Jukic (268 desde la ovulación).

#mortalidad #reproduccion #amistad #seguridad #hacinamiento #recursos #ofat #calibracion #ramas #tesis #literatura #economia #memoria

---

- **16 dic [CL, MEM]:**
  - ciclo reproductivo, herencia y muertos fuera de las cuentas;
  - energía esperada real;
  - **monoanclada: barrido de k**.

  ✍ **Edgar, 16 dic: El costo de producir leche y de menstruar** (tachado: ya está en la tesis: junto a la infertilidad de la lactancia)

  ~~*"Es una demanda energética producir leche y menstruar. Generalmente se prioriza a la cría en lugar de la reproducción. Aunque hay gente bien fértil. Edgar Mixcoha Hernánez. 2026-12-16 Mixcoha, 2026, Whatsaapc"*~~

  **Dónde quedó:** main.tex, junto a la infertilidad de la lactancia (capítulo de metodología), citado como comunicación personal (Mixcoha2026 en referencias.bib).

  **Por qué encaja:** justifica las dos pausas del ciclo reproductivo, la lactancia de 694 días y el ciclo de 28 días, y que la dote final se entregue al hijo antes de volver a ahorrar.

  **Cuidado de método 1:** una comunicación personal sostiene la idea, no las cifras. Los 694 días ya vienen de Bongaarts y Kaplan. Los 28 días quedaron declarados en main.tex como la convención de los libros de texto, usada como supuesto (decisión mía, 16 dic).

  **Cuidado de método 2:** "hay gente bien fértil" apunta a la variación entre individuos. En el modelo todos tienen la misma lactancia y el mismo ciclo, así que esa variación no está representada. Quedó declarado en main.tex (16 dic).

  **Nota:** en la cita el apellido aparece como "Hernánez" y el medio como "Whatsaapc". En la referencia se escribió "Hernández" y "WhatsApp". Confirmé "Hernández" el 16 dic.

  #mortalidad #reproduccion #calibracion #ramas #tesis #literatura #autor

---

- **15 dic [CL]:**
  - **amistad de un solo lado** y líneas base sin cupo;
  - causa de cada nacimiento fallido;
  - ahorro anticipado para el parto.

  #reproduccion #amistad

---

### 14-15 dic 2026: lista viva de variantes (antes `docs/variantes_en_prueba.md`; la entrada del 8 dic va en su día)

- **14-15 dic:** una línea base por rama. Retiradas la 157 (la reemplaza la 170) y la 161 (la reemplaza la 166). Cerradas la 163 (la velocidad por edad ya va en la 170) y la 164 (el olvido es 0 por diseño). Las corridas anteriores a los ajustes de amistad ya no cuentan. Cerradas antes: sin motor con constante (115, 136, 143), sorteo sin constante (141, 142) y UMBRALES+PIB como complemento de la constante (150-153).
- **Variantes en prueba hasta el 15 dic (pilotos):**

  | Variante | Rama | Qué lleva | Pilotos |
  | --- | --- | --- | --- |
  | Bianclada | con motor | forma acotada, vara promedio, c para 1 %/año, b = 1, REPRO_C −6 | 116 |
  | Bianclada + costo del parto + exigencia | con motor | 116 + COSTO_PARTO_REAL + EXIGENCIA_CASCADA_MENORES (con KillSwitch) | 145 |
  | Monoanclada | con motor | una sola k para muerte y reproducción, en rejilla fija | 129-133, 146-149 |
  | Sin motor de muerte, con sorteo | sin motor | solo hambre; sorteo de reproducción con REPRO_C | 115 |
  | Sin motor, sorteo sin constante | sin motor | sorteo σ(protección − riesgo + dilución), forma log o acotada | 141, 142 |
  | Sin motor, sin sorteo | sin motor | Sugarscape: edad, pareja y dote | 139 |
  | Sin motor + costo del parto + exigencia | sin motor | con sorteo (143) y sin sorteo (144), con KillSwitch | 143, 144 |
  | Desanclada | con motor | en observación: la log da fecundidad 15 (112); la acotada se extingue (120-122) | 112, 120-122 |

#mortalidad #reproduccion #amistad #calibracion #ramas #economia #memoria

---

- **14 dic [CL]:**
  - ajustes a la amistad y la memoria;
  - cupo solo sobre el corte del 90 %;
  - **líneas base por rama**;
  - el listado de pendientes pasa a `docs/pendientes.md` (desde el 17 dic, dentro de esta bitácora).

  #amistad #ramas #memoria

---

- **11-13 dic [CL]:**
  - dote apartada al concebir;
  - los muertos salen de la memoria;
  - olvido 0 contra 0.00041.

  #mortalidad #memoria

---

- **10 dic [CL]:** NeedsGrowthFactor separado en cuatro parámetros, gestación real y productividad laboral.

  ✍ **Edgar, 10 dic: El abaratamiento en esfuerzo y los bienes secundarios**

  *"uuuuuuuuuf! eso tendría su paralelismo en las sociedades reales con la disminución continua del costo de los bienes secundarios con el avance tecnológico"*

  Mi comentario al resultado de la ronda 28: en la bianclada, todo se vuelve más barato medido en días de trabajo (energía −2.3 a −2.6 %/año, Seguridad −0.7 a −1.1 %/año).

  **Dónde:** en la discusión de resultados (Capítulo 5), junto a la productividad laboral.

  **Por qué encaja:** es el "trabajo comandado" de Adam Smith. Nordhaus (1996) midió el precio de la luz en horas de trabajo y encontró una caída enorme en dos siglos (cifra por verificar en la fuente). El modelo produce el mismo fenómeno sin haberlo programado: sale de la tecnología y del agotamiento.

  **Cuidado de método 1:** en el modelo no hay sector secundario. Energía y Seguridad se extraen de parches, así que las dos son actividades primarias (recolección y minería). El paralelismo es con el abaratamiento en esfuerzo en general, no con la manufactura.

  **Cuidado de método 2:** la Seguridad se abarata menos que la energía porque se agota. En las sociedades reales también se abaratan menos los bienes escasos. Ese contraste es más fuerte como hallazgo que el abaratamiento general.

  #reproduccion #seguridad #recursos #calibracion #ramas #tesis #economia #autor

---

- **9 dic [CL, MEM]:**
  - PIB real y precios en días de trabajo;
  - el costo del parto en el umbral de la madre;
  - espero de la monoanclada "una tabla para cada valor de k".

  #reproduccion #calibracion #ramas #economia

---

- **8 dic [CL]:**
  - reproducción sin sorteo (rama sin motor);
  - **PIB per cápita** y umbrales que siguen al PIB.

  ✍ **Edgar, 8 dic: Hipótesis de viabilidad de las ramas con motor de probabilidad**

  La planteé antes de ver los resultados de la monoanclada:

  *"Hipótesis: en las ramas con motor de probabilidad existen valores de sus constantes con los que la población evita la extinción."*

  **Monoanclada** (una sola constante, la escala k):

  Prueba: ronda 22, pilotos 129-133. Cinco niveles de k, fijados antes de correr, de 0.5 % a 10 % de muerte anual en la vara, con 4 semillas y 30 años cada uno.

  Resultado: confirmada en la rejilla probada. Ninguna de las 20 corridas se extinguió.

  Pendiente: encontrar los límites del rango viable ampliando la rejilla a 0.1 %, 0.25 %, 20 % y 30 % (ronda 25, pilotos 146-149, en curso).

  **Bianclada** (antes "anclada": ordenada c, pendiente b y constante de reproducción):

  Prueba: rondas 18, 19 y 21, pilotos 106-108, 116-118 y 125-128. Combinaciones de b (1, 2 y 3) y de la constante de reproducción (−5 a −8), con 4 semillas y 30 años.

  Resultado: confirmada. Ninguna corrida se extinguió. Con b = 1 y REPRO_C −6 (piloto 116), la población queda prácticamente estable (−0.03 %/año).

  Diferencia con la monoanclada: aquí las constantes se buscan para acercarse a la literatura (1 %/año, Siler). En la monoanclada, k se recorre sin ajustarla.

  **Avisos de método:**

  En la bianclada, sobrevivir fue un criterio para elegir las constantes, así que no puede reportarse como resultado emergente. En la monoanclada sí puede, porque la rejilla se fijó antes de correr.

  "Evitar la extinción" se probó solo en 30 años. Varios pilotos que sobreviven decrecen (129: −0.9 %/año; 108: −1.6 %/año). Con esa tasa no se extinguen en 30 años, pero sí más adelante. Conviene decir "no se extinguió en 30 años" o probar horizontes más largos.

  Hay otra rama, la desanclada acotada (120-122), que se extinguió siempre. Es la monoanclada con k = 0, así que sirve de contraejemplo: no cualquier valor de la constante evita la extinción.

  ✍ **Edgar, 8 dic: Contexto: entre cazadores-recolectores y primeros agricultores**

  *"A modo de contexto, conceptualmente, se puede entender que el conjunto de modelos desarrollados al realizar este trabajo situan a los agentes en una dinámica de transición entre grupos sociales de cazadores- recolectores y de los primeros agricultures, pues se estima que son sociedades complejas libres del conjunto de necesidades artificiales de las sociedades modernas. El desarrollo de un modelo exige del modelador identificar las diferentes "capas" del fenómeno que pretende "replicar", en este caso, el autor desmonta el complejo conjunto de necesidades culturalmente creadas y las simplifica usando la fácilmente comprensible "teoría de Maslow" del comportamiento humano. Con el reto adicional de identificar y programar las relaciones que cotidianamente se dan por ciertas en y entre los conjuntos "individuos" y "entorno"."*

  **Dónde:** en 1.3 Descripción del Modelo, o al inicio de 3.6 (Metodología de Modelado Basado en Agentes) como justificación del alcance.

  **Por qué encaja:** las referencias de validación ya son de cazadores-recolectores (Gurven y Kaplan 2007, Kaplan et al. 2000); el simulador tiene renovables, no renovables, cultivo y eras tecnológicas, que se pueden leer como el paso a la agricultura.

  **Cuidado de método 1:** la idea de sociedades "libres de necesidades artificiales" tiene un antecedente que conviene citar: la "sociedad opulenta original" de Sahlins (1972). También tiene críticas, porque esas sociedades tenían prestigio, intercambio y desigualdad. Conviene decir "con menos necesidades creadas" en vez de "libres de ellas".

  **Cuidado de método 2:** el modelo no reproduce esas sociedades. Usa sus datos demográficos como referencia. Se puede decir "se sitúa en" o "toma como referencia", no "replica".

  **Estilo (R1-R4):** al redactar, partir la segunda frase y evitar las comillas de ironía en "replicar" y "capas".

  #mortalidad #reproduccion #recursos #calibracion #ramas #tesis #literatura #economia #autor

---

- **8 dic:** pido enlistar las variantes en prueba y en diseño y mostrarlas siempre, sin valores, al final de cada tabla comparativa ("Así puedo seguirlas pensando").

---

- **7 dic [CL]:**
  - rondas 18 a 21;
  - costo real del parto, exigencia en cascada;
  - **rama monoanclada**.

  ✍ **Para la tesis, 7 dic: Decisiones de diseño que deben mencionarse en la tesis**

  **4.1.3 Coetaneidad: modos de comparación.** La vara cómoda (la comparación más favorable de las tres) se adoptó en agosto de 2026 porque fue la primera sin extinción a 30 años, y se congeló el 6 de diciembre de 2026. La vara suma se descartó el 7 de diciembre de 2026: en las rondas 18 y 19 dio peor ajuste que el promedio. Queda la vara promedio. Párrafo sugerido por Claude para que yo lo reescriba: *"La comparación más favorable (vara cómoda) se adoptó por viabilidad y no por fundamento teórico. Tras probar el promedio y la suma de las tres varas, se conservó el promedio, que trata a los tres grupos de comparación por igual y dio el mejor ajuste demográfico de las dos."*

  **Proceso de diseño (la del 5 dic):** el árbol de ramas y la razón de cada cierre.

  #mortalidad #reproduccion #calibracion #ramas #tesis #autor

---

- **6 dic [MEM]:**
  - plan de ramas: la vara cómoda se archiva;
  - varas combinadas y rama sin motor de muerte en paralelo;
  - Laplace descartado.

  ✍ **Edgar, 6 dic: La analogía del laboratorio** (tachado: ya está en la tesis: "El diseño como proceso evolutivo")

  ~~*"'anclada', 'acotada', 'vara promedio' 'umbral propio' son el equivalente, en ratones de laboratorio (que no me encanta) o en muestras biológicas. Cada piloto es una muestra. Estamos haciendo experimentos no biológicos, pero experimentos. Sería discutible si estamos usando el método científico, pero también ha resultado ciencia desde lo puramente experimental. [...] El código usado en cada piloto es el 'ADN' que usarán sus 'descendientes'. Estamos iterando cambiando de un espacio a otro de las n-dimensiones del simulador"*~~

  **Dónde:** junto a la del diseño como evolución (5 dic).

  **Afinación sugerida:** configuración = cepa; semilla = individuo (un piloto = 4 individuos de la misma cepa); ronda = generación.

  **Lectura:** el recorrido es una búsqueda en el espacio de parámetros.

  ✍ **Edgar, 6 dic: La pizarra: una "matriz de matrices" como función objetivo**

  *"creo que tendríamos que registrar esa 'puntuación de viabilidad' [...] pero sería una matriz de matrices [...] en un eje [...] el piloto [...] que sería la variable independiente, en otro eje la tabla [...] con la diferencia entre [las métricas] y los valores de referencia, entonces, en ese eje tendría qué tanto se acerca o se aleja de lo esperado y esa es la 'función objetivo a optimizar' [...] en otro eje estaría las diferentes configuraciones usadas."*

  *"un mecanismo de comunicación de la información de alto nivel, o sea, lo que quepa en una pizarra con postit en cuadrícula"*

  **Dónde:** en Metodología (4.5 Estrategia de Validación Demográfica). Es el criterio con que se compararon los pilotos.

  **Implementación:** `--pizarra` en el Analytics y `figuras/pizarra_pilotos.html`. La distancia es el promedio de cuánto se aleja cada métrica de su referencia.

  **Cuidado de método:** si la distancia se usa para elegir la configuración, ya no sirve para validarla. Hay que separar las métricas de selección de las de validación.

  ✍ **Edgar, 6 dic: La escala que "escupe" la dinámica**

  *"¡la escala me la estoy cuchareando! ¡para que uno o más de los factores escupan la escala! Necesitamos un factor del inventario [...] que dé un número que haga que la curva de mapeo [...] 'mapee' al que está en su vara y/o al que está por encima de la vara a la vida y que al que está bajo su vara lo mapee a la muerte. Y que no se vea tan obvio que es una escala, que resulte de la dinámica. Sí! Lo sé! Es trampa!"*

  **Dónde:** en la discusión (5.6) o en 4.6, como reflexión honesta sobre la calibración.

  **Respuesta de método:** elegir un factor porque da la escala deseada es calibrar, y se declara como tal (modelado orientado a patrones, Grimm et al. 2005). La única escala que no se calibra es la de los recursos: morir de hambre fija la capacidad de carga. Por eso existe la rama sin motor de muerte.

  ✍ **Edgar, 6 dic: Las tres loterías**

  *"a lo mejor puede servir un sorteo [...] tres sorteos: de quienes están arriba de su vara, de quienes están en su vara, de quienes están bajo su vara. ¿cómo participan? tendrán tantos boletos en el sorteo como el resultado de multiplicar por 1000 la probabilidad que arroje el mapeo, ajá, ¿y cuántos premios hay? No, Edgar, si dices cuántos premios hay estás diciendo cuántas muertes hay y es justo el resultado que debe salir de la dinámica"*

  **Dónde:** discusión (5.6). Es un buen ejemplo de razonamiento que se autocorrige.

  **Respuesta:** sin un número fijo de premios, los boletos equivalen a sorteos independientes, que es lo que ya hace el simulador; fijar los premios fija las muertes; los premios solo pueden salir de la dinámica si los da la escasez de recursos, que es otra vez Sugarscape.

  ✍ **Edgar, 6 dic: El recorte: volver a lo básico**

  *"Downsizing sin motor de probabilidad, solo muerte por hambre ¿y por seguridad? ¿existen estudios al respecto? ¿y sobre los otros satisfactores? Uy, esto es básico y no lo ví!"*

  **Dónde:** en 4.6 o en las conclusiones, como el giro que dio origen a la rama sin motor de muerte.

  **Antecedente:** Epstein y Axtell 1996 (Sugarscape).

  ✍ **Edgar, 6 dic: Contención contra la optimización sin fin**

  *"El reto será que yo mismo me contenga para evitar hacer optimizaciones recurrentes en la rama de vara cómoda en vez de correcciones."*

  **Dónde:** en 4.6, sobre los límites del ajuste.

  **Regla vigente (7 dic):** las constantes de la rama anclada sí pueden moverse cuantas veces haga falta (ordenada al origen y pendiente). El aviso de optimización recurrente aplica a los mecanismos.

  #mortalidad #seguridad #recursos #calibracion #ramas #tesis #literatura #analytics #autor

---

- **5 dic [MEM]:** textos del autor.

  ✍ **Edgar, 5 dic: El diseño del simulador como evolución** (tachado: ya está en la tesis: "El diseño como proceso evolutivo")

  ~~*"En algún lugar de la tesis, quizá en la introducción, debemos señalar que el mecanismo de diseño del simulador ha sido análogo a la evolución: han prosperado los modelos que simultáneamente tienen más sobrevivencia y congruencia con las condiciones humanas y del entorno. Y para eso necesitamos añadir un diagrama como árbol de la vida que muestre los diversos brazos probados desde que inicie en Netlogo"*~~

  **Dónde:** en la introducción (1.3 Descripción del Modelo) o en una sección nueva de Metodología sobre el proceso de diseño (cerca de 4.6 Dilema Epistemológico).

  **Figura:** `figuras/arbol_evolutivo_brazos.html`.

  **Cuidado de método:** es selección artificial, porque elige el diseñador y no la naturaleza. La viabilidad fue criterio de selección, así que no puede reportarse como resultado emergente.

  ✍ **Edgar, 5 dic: La suerte conspira para vivir** (tachado: ya está en la tesis: "El punto neutro")

  ~~*"Sobre la justificación, pensé justificar diciendo que, de alguna manera, la suerte conspira para vivir."*~~

  ~~*"el punto neutro es la probabilidad de morir cuando eres un agente promedio respecto a todas las varas de todos los factores. Pensemos en sentido contrario, que valores extremos puede alcanzar D por construcción (por los valores de los factores que lo integran)? Identificando esos extremos buscamos su punto medio y lo usamos como punto neutro."*~~

  **Dónde quedó:** main.tex, sección "Ramas del motor demográfico y líneas base", subsección "El punto neutro" (14 dic 2026).

  **Comentario:** con la forma acotada de los términos, los extremos de D son finitos y su punto medio es D = 0, el agente que está en la vara de cada factor. La frase sostiene que ese agente promedio tenga una probabilidad baja de morir (1 % anual en las ramas con motor). Cuidado de método: el 1 % sigue siendo una decisión de escala, no sale de la dinámica. Se declaró como tal en el cuadro de parámetros de diseño.

  #netlogo #calibracion #ramas #tesis #autor

---

- **4 dic [MEM]:** pido un motor emergente, sin anclaje forzado a Siler o a Gurven; el anclaje queda como interruptor.

  #mortalidad #literatura

---

- **3 dic [CL, MEM]:**
  - motores calibrados en la base: REPRO_C −16, infertilidad posparto de 694 días, menores básica;
  - rondas 5 y 6.

  #reproduccion #calibracion

---

- **2 dic [CL]:**
  - **motor de probabilidades sin la división entre 52**;
  - vara compuesta y logística calibrada;
  - primera ronda de calibración nocturna.

  #calibracion

---

- **1 dic [CL]:**
  - nueva línea base con franjas vecinas y factor de edad;
  - hacinamiento según Sphere, en la misma celda;
  - celda como regla de Sugarscape.

  #hacinamiento

Fuente **[MEM]**: notas de memoria de Claude Code, para los días sin entrada en el changelog. Los párrafos con ✍ son textos míos, copiados textuales (antes `docs/ideas_del_autor_para_tesis.md`), con el comentario de método debajo. Los tachados ya están en la tesis.

---

## Sep-nov 2026: OFAT, mercado de seguridad y tesis

- **29-30 nov [CL]:**
  - por qué casi ningún niño llega a los 15 años;
  - consumo según la edad verificado en FAO 2004;
  - comparación por franjas vecinas.

---

- **28 nov [CL]:** Social y Estima sin tope; rediseño del intercambio.

---

- **26-27 nov [CL]:**
  - escenarios E27-E35;
  - consumo de 0.18 en proporción 5:4:3:2;
  - herencia de umbrales;
  - la línea base se extingue en 30-45 años.

  #mortalidad #ofat

---

- **25 nov [CAI, CL]:**
  - lo que la tesis dejó para "más adelante" se lleva al simulador;
  - la dote pasa a la base;
  - la velocidad baja desde los 33.5 años;
  - vínculo emergente.

  #tesis

---

- **23-24 nov [CL]:** preguntas corregidas, muertes adultas y revisión completa del simulador (REV-1 a REV-7).

  #mortalidad

---

- **20 nov [MEM]:** Capítulo 5 con las 2,087 corridas, y Capítulo 4 alineado al lote.

  #tesis

---

- **18-19 nov [CL]:** homofilia por necesidad (P39) en LapGrande.

---

- **17 nov [CAI]:** **todo el proyecto pasa de la computadora vieja (LapChica, usuario de Windows "alter") a LapGrande**.

---

- **14 nov [MEM]:** se quita "Actores Teóricos" del Marco Teórico. Tabla teoría contra implementación.

---

- **8-11 nov [CAI]:** mis correcciones a la tesis (`tesis_con_correcciones.docx`).

  #tesis

---

- **4 nov [CAI]:** **guía de estilo de redacción** del autor, a partir de sus propios mensajes.

---

- **1 nov [MEM]:** el OFAT queda completo: 2,087 corridas en 8 bloques (A-H).

  #ofat

---

- **27 oct [MEM]:** preguntas P21-P30, una por cada escenario E2-E11 contra E1.

  #ofat

---

- **15 oct [MEM]:** se lanza el **OFAT definitivo**, con 1,547 corridas.

  #ofat

---

- **13 oct [MEM]:** interruptores de τ y del recargo. Hallazgo: la seguridad colapsa en corridas de 20,000 días.

  #seguridad

---

- **9-10 oct [CAI]:** revisión del bono por donación desarrollado en Claude Code.

---

- **2-4 oct [CL]:**
  - guía de análisis;
  - **compraventa de Seguridad corregida y mercado con vendedor guardaespaldas**;
  - las 180 corridas anteriores deben repetirse.

  #seguridad

---

- **23-28 sep [CL]:**
  - el OFAT del 19 ago se reorganiza y se versiona;
  - reportes por escenario;
  - corrección del malentendido sobre el valor p y la potencia estadística.

  #ofat

---

## Ago 2026: la extinción (Claude Code)

Fuente **[CL]**: el changelog y git, que dan el detalle técnico de cada día.

- **23 ago [CAI]:** qué sirve para la tesis de la recalibración de *Limits to Growth* (Nebel 2023).

  #calibracion #tesis

---

- **18-19 ago [CL]:** población mínima viable en el Analytics y diseño del OFAT en la tesis.

  #ofat #tesis #analytics

---

- **17 ago [CL]:**
  - bandas de edad suavizadas;
  - `bandas_comoda` queda como línea base;
  - Tanda 2 (vínculos, trayectos, ponderación jerárquica).

---

- **16 ago [CL]:**
  - "referencia más cómoda" y "cohorte anterior";
  - **primera corrida que no se extingue en 30 años**;
  - población mínima viable.

  #mortalidad #literatura

---

- **15 ago [CL]:**
  - **bug del vector de edades compartido entre semillas** (cada semilla pasa a su propio proceso);
  - variantes de la comparación por edad.

---

- **13-14 ago [CL]:** cascada de cuidado para menores de 12 (padres, hermanos, amigos, extraños) y bono al donador.

  #amistad

---

- **11-12 ago [CL]:**
  - evaluación directa, sin acumular;
  - P(reproducción) = 1 − P(muerte);
  - Social y Estima separados de la Energía;
  - Social nunca era la necesidad activa.

  #mortalidad #reproduccion

---

- **10 ago [CL]:**
  - control de versiones con git;
  - renovables en "paquetes" (rendimientos acelerados);
  - extinción a los 688 días, analizada.

  #mortalidad #recursos

---

- **7-8 ago [CL]:** compraventa de Seguridad verificada contra el NetLogo original.

  #netlogo #seguridad

---

- **5-6 ago [CL]:**
  - reproducción por logística (FIX-AF);
  - la validación larga crece de forma explosiva y se detiene a mano.

  #reproduccion

---

- **3-4 ago [CL, CAI]:**
  - mortalidad por una curva logística contra la población semilla (FIX-AE);
  - por primera vez la población sobrevive sin protección artificial;
  - **91 % de las muertes ocurrían entre los 5 y los 18 años**;
  - pido anclar las referencias a la población semilla y a la viva.

  #mortalidad #literatura

---

- **1-2 ago [CL]:**
  - el sorteo de reproducción solo entre quienes están en edad fértil (FIX-AD);
  - arregla el embudo pero no evita la extinción.

  #mortalidad #reproduccion

---

## Mar-jul 2026: simulaciones en la nube y regreso al código (Claude.ai)

Fuente **[CAI]**: las conversaciones del proyecto en Claude.ai (exportación del 17 dic), sobre todo "Maslow (no Code)", "Maslow2" y "Maslow3".

- **30-31 jul [CAI], "Maslow3", [CL]:**
  - se retoma con el HANDOFF de pendientes;
  - **empieza el trabajo en Claude Code**;
  - Tanda 1 del HANDOFF;
  - diseño 2×2 de la extinción;
  - el sorteo de muerte se dispara con probabilidad (FIX-AC).

  #mortalidad

---

- **29-30 jul [CAI]:**
  - **qué postulados de Maslow no cumple el simulador** (*A Preface to Motivation Theory*);
  - la autorrealización falta del todo;
  - un reinicio de las computadoras detuvo E1 y E2.

---

- **22-23 jul [CAI]:** ¿se activa el cupo de Dunbar? Se recuerda la idea de "los lobos de la isla" (Isle Royale, Vucetich) para el equilibrio.

  #amistad

---

- **19-21 jul [CAI]:**
  - corrida completa de prueba;
  - **preocupación por crecimiento exponencial**;
  - medición de la energía y la seguridad del sistema.

  #seguridad

---

- **18 jul [CAI]:**
  - la lista de amigos se ordena por el último contacto;
  - "Amigo nuevo desplaza viejo" puede borrar un vínculo sano, así que se desplaza al menos sano;
  - **el cupo de amistades (Dunbar)**.

  #amistad

---

- **16-17 jul [CAI], "Maslow2":** una sola tabla integra los reportes de E1 con 5 y 25 años. Se pide un texto más claro.

---

- **15 jul [CAI]:** el ERP (error relativo de predicción) se calculaba sin la referencia censal cargada.

  #literatura

---

- **13 jul [CAI]:** guía de análisis con carpetas por escenario.

  #ofat

---

- **11-12 jul [CAI]:**
  - diseño de escenarios con edad objetivo de 5 y 25 años ("la dinámica con adultos puede ser más rica");
  - E2 con KillSwitch encendido, porque E1 se corrió apagado.

  #ofat

---

- **7-10 jul [CAI]:**
  - optimizaciones para acelerar las simulaciones (OPT-1 en adelante);
  - cuestiono la conclusión de que fueron inútiles.

---

- **6 jul [CAI]:** "He olvidado lo que he trabajado y necesito retomar". Resumen de cada programa y lista de cambios.

  #ramas

---

- **14 may [CAI]:** mis correcciones: el número de réplicas en "4.1.1 Tamaño muestral" no coincidía con los datos.

---

- **26-27 abr [CAI]:** revisión y completado de la tesis con los resultados del análisis.

  #tesis

---

- **14 abr [CAI]:** ¿el analizador procesa todos los archivos?

---

- **11 abr [CAI]:** las simulaciones tardaban demasiado. Se detienen recuperando lo generado y se apaga el cobro de Google Cloud.

---

- **31 mar-6 abr [CAI]:** se repetían días en una misma sesión. Programa que lee la bitácora de avance.

  #ramas

---

- **24-26 mar [CAI]:**
  - el analizador lee los archivos por simulación;
  - la presentación de COMECSO se ajusta a 20 minutos;
  - cómo se calcula la esperanza de vida del archivo de salida.

---

- **24 mar [GPT, DS, GEM]:**
  - actualización de la presentación con resultados;
  - conclusiones para COMECSO X: "¿Qué nos dice el MBA sobre las necesidades humanas?";
  - presentación "COMECSO-X Maslow" del 26 mar (Drive).

---

- **23 mar [DS]:** el analizador integrado no leía las salidas del simulador optimizado.

---

- **21-23 mar [CAI]:** sesiones de más en la máquina virtual; cómo saber cuántas simulaciones corren y cómo ver su salida.

---

- **20 mar [CAI]:** el analizador integrado se adapta al simulador optimizado del 17 mar.

---

- **20 mar [DS]:** varias instancias del simulador en una máquina virtual de Google Cloud.

---

- **16-19 mar [CAI]:**
  - errores de procesos paralelos en la nube;
  - se pedían de 100 a 1,000 simulaciones y solo corrían unas 30;
  - revisión de la configuración de la máquina.

---

- **17-18 mar [GEM]:** ajuste de Gompertz a la caída de la población (de 100 a 0).

  #mortalidad

---

- **15-17 mar [CL]:** infraestructura para Google Cloud.

---

- **15 mar [CAI]:** "necesito hacer algunos cientos de simulaciones"; una sola tardaba demasiado en la laptop HP de 8 GB. Se decide usar una **máquina virtual de Google Cloud**.

---

- **8 mar [CAI]:** interpretación de los resultados del programa de análisis.

  #ramas

---

## Feb 2026: Rₘ y Rᵣ, filtros y nube

- **19 feb [DS]:**
  - bug de la regeneración (tasa = 1 − NeedsGrowthFactor);
  - encabezados con los parámetros usados.

---

- **17-18 feb [DS]:**
  - qué partes del código entran en la tesis;
  - integración de los archivos LaTeX;
  - el factor de edad.

  #tesis

---

- **16 feb [DS]:** revisión de la **narrativa** del programa contra el código.

  #ramas

---

- **14 feb [DS]:** diagrama de flujo de NetLogo y de Python.

  #netlogo #python #ramas

---

- **12-15 feb [DS]:**
  - **filtros duros protectores** de la muerte;
  - la condición pasa de "y" a "o";
  - "están muriendo más y no nacen".

  #mortalidad

---

- **10-11 feb [DS]:**
  - registro de factores cada 7 días;
  - la regeneración de renovables seguía fija como en NetLogo.

  #netlogo #recursos

---

- **1-6 feb [DS, CL]:**
  - estabilización de Rₘ y Rᵣ: signo de los factores, truncamiento y sincronía del registro;
  - el reporte de probabilidades se genera con la misma cadencia que el cálculo.

---

## Ene 2026: la crisis de mortalidad

- **30 ene [GPT]:** se quita la regla falsa de que P(muerte) + P(reproducción) = 1.

  #mortalidad #reproduccion

---

- **29 ene [CL]:** poda mayor y nacimiento de **Rₘ y Rᵣ** (riesgo de muerte y de reproducción).

  #mortalidad #reproduccion

---

- **27-28 ene [GPT, DS, CL]:**
  - no se reproducían;
  - arquitectura en cascada, que dio vidas cortas;
  - la reproducción se evalúa al final de cada paso.

  #reproduccion

---

- **26 ene [GPT]:** factor φ en el riesgo, calibrado con tres corridas (φ = 4).

  #calibracion

---

- **25 ene [GPT]:** gráfica de edad contra población y el "atractor demográfico infantil".

---

- **22-23 ene [GPT]:** no había amigos en los archivos; nacían 43 antes del día 35 y luego casi ninguno.

  #amistad

---

- **17-22 ene [DS, GPT, CL]:**
  - **rediseño de mortalidad y reproducción**;
  - comparación con NetLogo;
  - **detecto que evaluar la muerte cada 7 días acumula el riesgo** y pide que se acumule a propósito;
  - se desactiva el factor de crías en la muerte.

  #netlogo #mortalidad #reproduccion

---

- **13-16 ene [DS]:**
  - el 95 % moría antes del día 1,000;
  - ¿tienen padres los menores de 15 al inicio?;
  - morían en masa antes del día 210.

---

- **12 ene [DS, CL]:** motor NetLogo en Python (+577 líneas). Por la tarde, **extinción masiva**.

  #netlogo #python #mortalidad

---

- **9-11 ene [DS]:** revisión de 10 simulaciones de prueba con contadores en cero.

---

- **8 ene [DS, GPT]:**
  - **se adopta el motor de búsqueda de recursos de NetLogo en Python**;
  - comparación de cómo se intercambia Seguridad en cada versión.

  #netlogo #python #seguridad #recursos

---

- **6-7 ene [DS, CL]:** causa de muerte y contadores corregidos, con la energía extraída y recibida.

  #mortalidad

---

- **3-5 ene [DS]:** errores del analizador (Tk no funciona en PyCharm) y definición de la esperanza de vida.

---

## Dic 2025: analizador, tesis en LaTeX y bloques de simulaciones

- **30 dic [DS]:** el analizador detectaba más de las 100 simulaciones hechas.

---

- **27-28 dic [DS]:** **panel de control inicial** con los parámetros.

---

- **26-27 dic [DS]:**
  - lluvia de ideas para la introducción ("Maslow y Macondo");
  - escenario de ultrarricos y pobreza masiva;
  - **intermediación con margen**, que dio origen al mercado de Seguridad.

  #seguridad #ofat

---

- **21-23 dic [DS]:** solo corría el primer bloque. Cómo apagar la ruleta rusa.

---

- **19-20 dic [DS]:**
  - revisión del LaTeX de la tesis y reescritura de main.tex;
  - 100 simulaciones en bloques de 10 con edad inicial de 5 a 95 años.

  #tesis

---

- **15-18 dic [DS, CL]:**
  - tres propuestas sencillas para incorporar el espacio;
  - se elige **densidad de población como factor de estrés**;
  - normalizar la duración (0 a 1);
  - menú y diseño experimental (+1,023 líneas) [CL].

  #hacinamiento

---

- **11-14 dic [DS, CL]:**
  - dispersión de la **edad inicial**;
  - Gini y coeficiente de variación;
  - columnas duplicadas en el analizador.

---

- **9-10 dic [DS]:**
  - especificación "F&F" (fundadores);
  - **normalización por máximos** [CL];
  - esperanza de vida en el tiempo por simulación.

---

- **8 dic [DS]:**
  - **el espacio físico como recurso**;
  - **Gini** para satisfactores materiales y otro indicador para los no materiales.

  #recursos

---

- **7 dic [DS]:**
  - ¿cómo usar "¿Qué hay de malo en la felicidad?" de Bauman y *Growing Artificial Societies* (Epstein y Axtell)?;
  - línea futura sobre Bauman (Drive).

---

- **6 dic [DS, CL]:**
  - tabla de validación demográfica;
  - Kaplan-Meier y amistad al estilo NetLogo.

  #netlogo #amistad #literatura

---

- **5 dic [DS]:** revisión de por qué la población no crece lo esperado.

---

- **4 dic [DS]:**
  - validación demográfica con datos censales;
  - **amistades** llevadas de NetLogo a Python.

  #netlogo #python #amistad

---

- **2-3 dic [DS, GPT]:**
  - plantilla de tesis en LaTeX con el logo de la UACM;
  - revisión de los requisitos de la tesis según el manual de titulación;
  - simulaciones bien identificadas en los archivos.

  #tesis

---

## Nov 2025: paso a Python y proyecto de opiniones

- **26 nov-1 dic [DS]:** el analizador muestra si los recursos están al azar o concentrados. Versión para Colab que guarda en Drive.

  #recursos

---

- **25 nov [DS]:**
  - se acuerda que **MaslowAnalytics.py procesa las salidas de MaslowSimulacion.py**;
  - revisión línea por línea de la simulación;
  - presentación "Maslow Prof. Juan Luis" (Drive).

  #analytics

---

- **13 nov [GPT, DS]:**
  - la versión de NetLogo genera archivos de intercambios de energía y de relaciones;
  - presentación "Maslow Presentación" (Drive).

  #netlogo

---

- **12 nov [CL]:** **base del simulador en Python**: 1,286 líneas y 45 funciones.

  #python

---

- **11-24 nov [DS, GPT]:** **dinámica de opiniones** (otro proyecto): réplica de Stokes et al., agentes tercos y monopolares o bipolares, umbral ρ y segregación. Se presentó el 24 nov.

---

## Jul-oct 2025: congresos y lecturas

- **27-28 oct [DS]:** resumen de Stokes et al. (dinámica de opiniones), que es otro proyecto.

---

- **25 oct:** presentación "Maslow-CSMM2025" (Drive).

---

- **16 oct [GPT]:** texto de traspaso de lo revisado a una nueva conversación.

---

- **26-28 ago [GPT]:**
  - artículo demográfico (crecimiento logístico a largo plazo);
  - búsqueda de modelos de agentes que usen a Maslow;
  - ficha de lectura para la maestría.

---

- **4-19 jul [GPT]:** otro evento y la ubicación del trabajo en los ejes temáticos de COMECSO.

---

- **3 jul [GPT]:**
  - **observación mía:** los recursos se agotan después del pico de población, lo que va contra la intuición;
  - idea de ecuaciones diferenciales para la dinámica de la población.

  #recursos

---

- **1 jul [GPT]:**
  - resumen en inglés;
  - el congreso COMECSO X y si la ponencia tiene cabida;
  - eje "Metodología de las Ciencias Sociales".

---

## May-jun 2025: validación, documentación y primera ponencia

- **24-27 jun [GPT]:**
  - tabla de **reglas de interacción** (familia, tortuga-parche, tiempo), resumida para una diapositiva;
  - criterios de muerte y reproducción;
  - pirámide de población animada;
  - comparación con un modelo de la literatura.

  #netlogo #mortalidad #reproduccion #recursos #literatura

---

- **24 jun [DS]:** referencias APA de Gompertz (1825) y Maslow (1943).

  #mortalidad #literatura

---

- **23 jun [GPT]:** **ruleta rusa** desde los 100 años con MuerteProb, y una división entre cero en la probabilidad de muerte.

  #mortalidad

---

- **19-22 jun [GPT]:**
  - **ponencia académica**;
  - traducción de Maslow (1943) y su "teoría de campo";
  - línea de tiempo de teorías de motivación;
  - estructura introducción, antecedentes, metodología, resultados, conclusiones.

---

- **18-21 jun [GPT]:**
  - revisión línea por línea de búsqueda, intercambio, reproducción y muerte;
  - las tortugas elegían destino pero no caminaban;
  - mecanismo de donación de energía.

  #netlogo #mortalidad #reproduccion

---

- **16 jun [GPT]:** cómo apagar gráficas y monitores de NetLogo para ahorrar cómputo, y procedimientos sin uso.

  #netlogo

---

- **30-31 may [GPT], "13-14Maslow":** se comparan dos versiones del analizador y se agregan series de tiempo y estacionariedad.

---

- **26-28 may [GPT], "11-12Maslow":** programa que compara la simulación con los datos censales de localidades de la Ciudad de México.

  #ramas

---

- **26 may [GPT]:**
  - guía de validación;
  - búsqueda de la localidad más pequeña de la Ciudad de México con datos censales, para comparar.

---

- **22-25 may [GPT]:**
  - registro del origen y destino de cada cambio de energía;
  - intercambio ajustado por un factor de vínculo de 1 a 4;
  - se apaga el cálculo de entropía y fractalidad, sin borrarlo.

---

- **18 may [GPT]:** **cómo validar el modelo** y qué variables se validan más fácil.

---

- **16 may [GPT]:**
  - la probabilidad de muerte se calcula cada 7 días con el interruptor MuerteProb;
  - todas morían antes del día 7 por un descuento fijo de energía; se corrige;
  - análisis de redes integrado al procesador;
  - cómo define Maslow la autorrealización.

  #mortalidad

---

- **15 may [GPT], "4-8Maslow":**
  - se separan los chats: uno para NetLogo y otro para Python;
  - bitácora de cambios del programa NetLogo desde el 21 feb 2025.

  #netlogo #python #ramas

---

- **14 may [GPT], "3-4Maslow":**
  - palabras clave de la teoría (jerárquica, secuencial, decreciente, multimotivación…);
  - esquema de las dinámicas principal y secundarias del código.

---

- **13 may [GPT], "2-3Maslow":** las tortugas iniciales no tenían padre. **A las menores de 16 años se les asigna uno.**

  #netlogo

---

- **9-12 may [GPT]:**
  - conteo acumulado de muertes por causa;
  - "Model too large" en NetLogo;
  - el procesador de Python en Colab.

  #netlogo #python #mortalidad

---

- **8 may [GPT]:** se confirma que no existe "buscar-social": lo social se intercambia dentro de los otros procedimientos.

---

- **7 may [GPT]:** las tortugas vivían más de 200 años. Había inconsistencias entre semanas y días.

  #netlogo

---

- **6 may [GPT]:**
  - se quitan las variables sin uso (esperanza de vida baja y alta);
  - **espera de 9 meses entre reproducciones**.

  #reproduccion

---

- **4-5 may [GPT], "2Maslow":** índice de documentación con la compilación de versiones, en Word.

---

- **1-3 may [GPT]:**
  - columnas vacías en el procesador;
  - natalidad mal calculada (el denominador era muy chico);
  - la mortalidad pasa a evaluarse cada 7 días;
  - una sola esperanza de vida y una sola natalidad.

  #mortalidad

---

## Mar-abr 2025: el modelo NetLogo crece

- **27-30 abr [GPT], "0-1Maslow":**
  - histogramas de la esperanza de vida normalizada en 8 intervalos;
  - cómo calcular los nacimientos desde la tabla.

  #reproduccion #ramas

---

- **22-26 abr [GPT], "0Maslow":**
  - tabla de estadísticos demográficos por simulación;
  - gráficas que se eligen por variable;
  - mi corrección sobre cómo se calcula el número de muertos y la esperanza de vida.

  #mortalidad

---

- **18-21 abr [GPT]:**
  - programa en Python que lee varias simulaciones de NetLogo;
  - los intercambios que no son simétricos ni al azar también cuentan, en valor absoluto;
  - dimensión fractal por dos métodos.

  #netlogo #python #ramas

---

- **17 abr [DS]:** formato del campo de edad de los muertos.

  #mortalidad

---

- **16 abr [GPT]:** qué análisis de ciencias de la complejidad aplicar a los datos de varias simulaciones.

---

- **14-15 abr [DS, GPT], "41-49Maslow":**
  - cuánta energía se intercambia entre tortugas;
  - gráficas de fractalidad contra entropía;
  - historial de cambios generado desde los archivos;
  - primer análisis en Python de las salidas de NetLogo (Colab).

  #netlogo #python

---

- **12-13 abr [DS], "37-40Maslow":**
  - el reporte `datos_simulacion.csv` con sus parámetros;
  - **entropía espacial** (Shannon 1948, Batty 1974) para la tesis.

  #tesis

---

- **11 abr [DS], "31-34Maslow":**
  - morían demasiado rápido y se recuerda que las tasas son anuales;
  - top 5 de parches más visitados;
  - resumen de artículos.

  #recursos

---

- **10 abr [DS], "29-30Maslow":** con recursos concentrados todas morían al empezar el año 11.

  #recursos

---

- **9 abr [DS]:** satisfactores negativos. Según la cabecera del código fuente, este día hubo una **poda mayor**: de 1,651 a 873 líneas.

---

- **5-8 abr [DS]:**
  - análisis de redes con renormalización y componentes conectados;
  - juego del caos y fractales, con la idea de medir la dimensión fractal de las trayectorias.

---

- **28 mar [DS]:** después de 10,000 días no se formaban contactos entre tortugas del mismo parche. Se agregan mensajes de depuración.

  #netlogo #recursos

---

- **24-27 mar [DS], "26-27Maslow":**
  - parches con recursos negativos;
  - recursos no renovables en semicírculo;
  - resumen de las cinco necesidades de Maslow (1943).

  #recursos

---

- **13-21 mar [DS]:** apuntes de grafos (diámetro, excentricidad, mundo pequeño) y NetworkX para las redes del modelo.

---

- **7 mar [DS, GPT], "22-26Maslow":**
  - más de la mitad moría justo después del día 365;
  - la muerte se evalúa cada 365 días y los nacimientos cada 7.

  #mortalidad #reproduccion

---

- **6 mar [DS], "21Maslow":** las tortugas morían desde el año 0. Se corrige para que mueran desde el año 1.

  #netlogo

---

- **5 mar [DS], "19-20Maslow":** vuelvo a una versión que funciona para rehacer los cambios en orden, y compara versiones procedimiento por procedimiento.

---

- **2-3 mar [DS], "11-13Maslow":**
  - las tortugas que extraen juntas se reconocen e intercambian estima;
  - la estima solo se recibe de donadoras;
  - búsqueda aleatoria cuando los recursos están concentrados.

  #netlogo #recursos

---

- **1 mar [DS], "7-8Maslow":**
  - tabla de cambios por fecha, que es el inicio de la bitácora de versiones;
  - "donadoras": tortugas con social y estima llenos que donan.

  #netlogo

---

## Ene-feb 2025: aprender NetLogo y nace la idea

- **28 feb [DS]:** cómo se mide la tasa de muertes de un país. Errores de NetLogo.

  #netlogo #mortalidad

---

- **26 feb [DS], "3Maslow":** límite a la autorrealización, a lo sumo 1 % de la población.

---

- **20-22 feb [DS, GPT]:** búsqueda del parche más cercano. Tareas paralelas de sistemas dinámicos (plano fase).

  #recursos

---

- **17-18 feb [DS, GPT]:** cómo hacer que las tortugas se reproduzcan y qué es la tasa de natalidad. Errores de NetLogo (MEMBER?, MEAN de una lista vacía).

  #netlogo

---

- **16 feb [DS], "2 Maslow":** protocolo de investigación: título, preguntas, objetivos e impacto científico y social.

---

- **13-15 feb [DS]:**
  - primer código, con tortugas que tienen energía, seguridad, social, estima y autorrealización;
  - parches con recursos renovables (verdes) y no renovables;
  - la regla: cada tortuga busca primero energía.

  #netlogo #seguridad #recursos

---

- **11 feb [DS]:** propongo mi modelo y pido el pseudocódigo.

---

- **10 feb [DS], "1 Maslow":** pregunta por modelos de agentes que simulen comunidades y comercio. **Es el primer registro del proyecto.**

---

- **7 y 12 feb [DS]:** ejercicios con modelos de infección y de lobos y ovejas.

---

- **30 ene-5 feb [DS]:** primeros ejercicios en NetLogo: ángulos, rebotes y choques de pelotas.

  #netlogo

---

- **28 ene 2025 [GPT]:** temario de Complejidad II, que empieza con Modelación Basada en Agentes.

---

## 2024: antecedentes

- **19-20 nov 2024 [GPT]:** búsqueda de modelos de agentes sobre el poblamiento de América y traducción de un artículo. Aparece el DOI como concepto nuevo.

---

- **9 nov 2024 [GPT]:** preguntas sobre esperanza de vida y mortalidad histórica (países en 1965, peste negra). Es el primer interés en la demografía.

  #mortalidad

# ANEXOS

## Detalle de los pendientes al 18 de diciembre (histórico: lo sustituye el plan del 30 de diciembre)

Cifras "medidas" = salen de corridas. Cifras "deducidas" = leídas en el código o estimadas.

### A. En curso

**A6. Ronda 40 terminada; calibración etapa 1 detenida el 19 dic, 87 de 160 corridas terminadas, mientras reviso la escasez entre eras y el mercado de Seguridad (pilotos 224-243, edad 33.5).** La ronda 40 corrió las tres ramas con la línea base nueva, con y sin la regla de los regalos, 4 semillas, 30 años, edad 12. Medido: con la regla sube la supervivencia a 15 años (0.31→0.43 en la 159, 0.59→0.66 en la 166, 0.42→0.56 en la 170) y el crecimiento en la 166 y la 170 (−0.3→0.3 % y 0.3→1.0 %), pero empeora la distancia a Siler en las tres (1.48→1.94, 1.77→2.11, 1.88→2.20). Sin herencia de Social y Estima ya no se disparan esos umbrales (Estima de 18 a 30 años: 6 a 12). Con la regla sube el umbral de Energía de los adultos jóvenes (69→193 en la 159), sobre todo por la lactancia. **Mi decisión (19 dic): la regla de los regalos entra a las líneas base.** UMBRAL_SUMA_REGALOS en las tres ramas; las líneas base quedan iguales a los pilotos 219, 221 y 223 de la ronda 40. La calibración se repite con esta base. Vigilar la muerte de 30 a 45 años, que con la regla sube (0.02→0.11 en la 170). El 19 dic por la noche decidí que la escasez entre eras con pago de apertura entra a todas las líneas base: la calibración se relanza cuando ese diseño esté programado y probado en pilotos.

### C. Después de terminar los cambios en las líneas base

**Nuevo enfoque (decisión mía, 17 dic). Sustituye a C1 y a C2 en lo que choquen.**

**Mis precisiones (17 dic, segunda respuesta):**

- **Pirámide de edades:** se omite, porque no hay referencia en la literatura.
- **k de la monoanclada:** se expresa como divisor entero equivalente, igual que el 52. Las figuras se hacen con los lotes de k.
- **Monoanclada:** se elige la de menor distancia o la de mejor validación. El objetivo es comparar dinámicas y resultados.
- **OFAT, entre lo primero:**
  - actualizar la lista de factores;
  - anotar si hay referencias válidas en la literatura para usarlas como insumos y no como factores. Esto va a la tesis.
  - copiar las citas textuales de la literatura solo para los factores que queden (los PDF ya están en docs/literatura; las 6 reconstrucciones se citan sin texto textual);
  - Decido yo, con la opinión de Claude, si se usan sus factores o la referencia de la literatura.
  - El OFAT se corre en las tres ramas con los mismos factores: la bianclada y la monoanclada de menor distancia o mejor validación, y la sin motor.
  - **17 dic:** marqué Sí o No en cada factor (pestaña Factores del OFAT): 26 niveles más la base. **Semillas: 32 por nivel, las mismas en todos los niveles, sin corridas de confirmación (decisión mía, 17 dic; corregido el 19 dic, aquí seguía la propuesta vieja)**. La pestaña pasa a esta bitácora cuando se cierren las semillas y el 0.4 del frenado.
- **Citas textuales:** cada valor o criterio tomado de la literatura se cita con copia explícita del texto. Las fuentes no están en el repositorio y hay que conseguirlas.
- **Edad al último hijo (17 dic):** el corte es 55 años, la edad fértil del modelo. Se mide en corridas largas de unos 60 años de las combinaciones finalistas y sirve solo para validar, fuera de la distancia de calibración, que usa 7 cifras.
- **Dinámica de opiniones (línea futura):** revisar solo lo que usamos, no todo el material.
- **Bitácora del proyecto:** reconstruirla en lenguaje ciudadano. El inventario de fuentes está al final de este archivo. Claude.ai: exportaré los datos desde la aplicación de escritorio (17 dic) y de ahí se toma lo necesario. La revisión en el navegador se detuvo. ChatGPT y DeepSeek tienen la sesión abierta en el navegador de la app y Gemini no.
- **Bianclada, el modelo de referencia.** La calibración busca 1 % de crecimiento al año (Gurven y Kaplan 2007). Se prueban varias combinaciones de pendiente b y ordenadas que den ese 1 %, y se elige la de menor distancia en la pizarra. Esa distancia combina fecundidad 2.85, intervalo entre nacimientos de unos 83 meses por agente, supervivencia a 15 de 0.55 a 0.60, muerte antes del año de 0.2335, puntaje Siler y edad media al primer y al último hijo (19.7 y 39.0).
- **Tabla de la calibración anterior, en pantalla y en la tesis.** La pizarra también va a la tesis.
- **Monoanclada:** una familia de curvas, una por cada k (el factor de escala que antes era la división entre 52), comparada contra la mejor bianclada.
- **Sin motor:** OFAT, comparado contra la mejor bianclada.
- **Resultados y análisis de las tres:** demográficos, económicos y de redes, más los que falten.
- **Optimización:**
  - etiqueta de git antes de empezar;
  - las ramas descartadas se conservan, cada interruptor con un comentario que diga por qué está apagado o encendido;
  - fijar los valores de las líneas base;
  - juntar las cuentas repetidas;
  - Analytics después de los lotes;
  - tesis al final, con un anexo de diseños descartados que sirve de árbol del diseño.
- **Nuevo alcance de la tesis:** diseño "evolutivo", calibración aproximada y comparación de tres modelos. Mi texto está en esta bitácora, día 17 dic (✍).

**C3. Plan de corridas y lotes (18 dic, revisado por la tarde).** Todas a 30 años (10,950 días), 100 fundadores, cada semilla en su propio proceso. Ritmo medido en la ronda 39: 24 corridas en 6.9 horas, unas 84 corridas al día. Todo usa la línea base del 18 dic (sin herencia de umbrales, herencia solo de Energía y Seguridad) con **edad de inicio 33.5 años** (decisión mía del 18 dic: con 12 la extinción es casi segura). Si después de la ronda 40 decido meter la regla de los regalos a las líneas base, lo que ya haya corrido se repite.

| Orden | Lote | Rama | Qué varía | Configuraciones | Semillas | Corridas | Días de máquina |
| --: | --: | --: | --: | --: | --: | --: | --: |
| 0 | Ronda 40 (edad 12, termina el 18 dic) | Las tres | Regla de los regalos sí o no | 6 | 4 | 24 | 0.3 |
| 1 | Calibración, etapa 1 | Bianclada (170) | Pendiente b (0.5, 1, 1.5, 2) por REPRO_C (−8, −7, −6, −5, −4) | 20 | 8 | 160 | 1.9 |
| 2 | Calibración, etapa 2 | Bianclada (170) | Por cada b, el REPRO_C que da 1 % de crecimiento (interpolado de la etapa 1) | 4 | 32 | 128 | 1.5 |
| 3 | Familia de k | Monoanclada (166) | k para 0.1, 0.5, 1, 2, 5 y 10 % de muerte anual en la vara (k 10.85, 9.24, 8.55, 7.86, 6.94 y 6.25) | 6 | 32 | 192 (32 son la base del OFAT) | 1.9 |
| 4 | OFAT | Las tres | 23 niveles, uno a la vez (1 por confirmar) | 23 × 3 + base de la 159 | 32 | 2,240 | 27 |
| 5 | Corridas largas | Las tres finalistas | Nada: 60 años para la edad al último hijo | 3 | 13 | 39 (cada una dura el doble) | 0.9 |
|  | **Total** |  |  |  |  | **unas 2,780** | **unos 33** |

- **Semillas:** las mismas (1 a 32) en la calibración, la familia de k y el OFAT, para comparar en pares. La base del OFAT de la bianclada es la ganadora de la etapa 2 y la de la monoanclada es k = 1 %, así que no se corren dos veces.
- **Elección en la calibración:** entre las cuatro combinaciones de la etapa 2, gana la de menor distancia de la pizarra cuyo crecimiento quede a 0.2 puntos o menos de 1 % y con población final mayor que la inicial. Además se revisa la supervivencia de los menores (el error que encontramos al analizar el lote 21, el 29 nov: casi ningún niño llegaba a los 15 años y no se medía).
- **Los 23 niveles del OFAT (base: edad 33.5):**
  - Reglas: KillSwitch encendido.
  - Lugar: recursos concentrados; personas concentradas; ambos concentrados; misma celda (sin vecindad: solo se intercambia con quien está en la misma celda; sustituye a las vecindades de 4 y 24).
  - Dotación: fundadores ×3 y ×1/3; nacidos ×3 y ×1/3.
  - Tecnología y recursos no renovables (tres niveles en cadena, ver la nota de abajo): sin tecnología (TECNOLOGIA_AGENTE_FIJA); sin encarecimiento (τ fijo, TAU_PARCHES_FIJO); sin reposición (NO_RENOVABLES_SIN_REPOSICION, nuevo del 18 dic).
  - Mercado: sin compraventa de Seguridad; sin recargo por demanda; elección del vendedor sin contar el costo total (“vendedor por distancia”, por decidir; Claude recomienda quitarlo). Los regalos a menores salen del OFAT: siguen activos en todas las líneas base (decisión mía, 19 dic).
  - Recursos: renovables ×0.5 y ×2; no renovables ×0.5 y ×2 (RecursosNoRenovables 500 y 2,000).
  - Necesidades sin crecimiento (con 0 en lugar del PIB).
  - Edad de inicio 3, 12 y 55 años.
- **Salen del OFAT (decisión mía, 18 dic), por ser condiciones de diseño:** extracción solo de lo que falta, el hacinamiento que resta Seguridad y Social, la extracción individual y la herencia al morir. Se exploraron en los pilotos.
- **Tecnología, encarecimiento y agotamiento van ligados por diseño.** La tecnología de una persona (T) es el τ más alto que adoptó, y τ solo sube cuando un parche no renovable se agota y se rellena. Base: se rellena, se encarece y hay tecnología. Sin tecnología: se rellena y se encarece, T = 1. τ fijo: se rellena sin encarecerse, T = 1. Sin reposición: no se rellena, no se encarece, T = 1. Cada par vecino de la cadena aísla un efecto: base contra sin tecnología, el de la tecnología; sin tecnología contra τ fijo, el del encarecimiento; τ fijo contra sin reposición, el del agotamiento.
- **Lo que pesa:** el OFAT es 27 de los 33 días. Se corre primero en la bianclada, que es la referencia.

### D. Tesis

**D1. Revisar la tesis compilada.** Resuelto el 18 dic: MiKTeX sí compila. El aviso de "versión de Windows no soportada" no detiene nada. Compilé con bibliografía: 191 páginas, sin citas ni referencias rotas, en main.pdf (raíz del repositorio, fuera de git). Falta revisarla. Revisar en especial lo agregado el 14 dic: el paso 10 de la amistad (cinco incisos) y la sección nueva "Ramas del motor demográfico y líneas base" (ramas, punto neutro, cuadro de parámetros de diseño, árbol del diseño con TikZ). Se agregó `\usepackage{tikz}` con la biblioteca babel.

**D2. Capítulo 5 con los resultados de las líneas base finales.** Hoy está escrito con el lote OFAT de 2,087 corridas, anterior a todos estos cambios. Esperar la ronda 34. También hay secciones del Capítulo 4 (normalización, fórmula logística) que describen el motor del lote OFAT: la sección nueva dice que, donde haya diferencia, manda ella, pero conviene alinearlas.

**D3. Tabla lado a lado: día del agente, procedimiento en el código y ecuaciones, con referencias empíricas.** Pedida el 1 dic. Los parámetros escondidos ya quedaron declarados en un cuadro aparte (14 dic), pero la tabla lado a lado todavía no existe.

**D4. Árbol del diseño completo.** Se agregó una versión simplificada (ramas principales). Falta la versión completa desde NetLogo, con todas las variantes descartadas, si se quiere en un anexo.

### E. Al final

**E1. Diagrama de flujo o pseudocódigo**, cuando el simulador sea definitivo.

**E2. Optimización general** del simulador, el Analytics y la tesis. Solo cuando yo dé la señal. El análisis de objetivos y alcances, sin ejecutar nada, está en docs/analisis_optimizacion.md (16 dic).

## Cerrados (ya no pendientes)

### Cerrados el 30 y 31 dic

- **Factor de vínculo:** de 0 a 1 en las tres líneas base.
- **Desgaste acumulado:** dividido con la edad promedio de los vivos en las tres líneas base.
- **Hijos, familia y amigos en las fórmulas:** tres factores separados.
- **Reglas del 26 dic:** se quedan todas.
- **Premio a quien regala:** descartado.
- **Criterio de la calibración:** 1 % de crecimiento al año, promedio del periodo y de las semillas, con horizonte de 30 años.
- **Muertes de los adultos jóvenes por falta de Energía:** no las investigo por separado.
- **Equilibrio entre precio y rendimiento:** queda para otra etapa, como un doctorado.
- **Pilotos 379, 380, 387 y 388:** no se corren.

### Cerrados el 26 dic

- **Calibrar sin relleno de no renovables:** sí, sin relleno. El mercado de Seguridad abre cuando se agotan todos los parches.
- **Primer umbral de quien nace:** exactamente lo que recibió en la dote.
- **Umbral de los menores:** sube con la edad solo en los menores fundadores.
- **Reparto de la lactancia:** solo entre los hijos en periodo de lactancia.
- **Niveles «nacidos por 3» y «nacidos por 0.33» del OFAT:** se quitaron.
- **Fuga de tecnología sin relleno:** corregida.

### Cerrados el 19 dic

**G1. Cerrado (19 dic): PDF de la literatura.** Siler 1979, Volk y Atkinson 2013 y Sphere 2018 ya están en docs/literatura (Siler lo subí el 17 dic). La página de cada dato está en la entrada del 17 dic (factores del OFAT). Roberts y Dunbar 2015 correcto, lo subí el 17 dic (el equivocado quedó como `GrayParkinsonDunbar_risa_mal_nombrado.pdf`); Jukic 2013 ya estaba en disco. Bongaarts 1978 lo subí el 17 dic (comprobado: 18.5 = 7.5 + 2 + 9 meses, pp. 115-116). El frenado por hacinamiento se quitó el 17 dic. La gestación pasó a 268 días el 17 dic (Jukic 2013). Cerrado el 18 dic: de las 6 que faltaban no hay original accesible. Subí reconstrucciones hechas con DeepSeek (Capen 1971, Robbins 2017, Kottusch 2009, Leiter 1982, Spitz 1945 y Vucetich y Peterson 2012) y las páginas web del proyecto Isle Royale. Las cito sin texto textual. Robbins 2017 no existe con ese DOI y se sustituyó por Granjon et al. 2020. Subí 22 el 17 y 18 dic sin acceso abierto (lista con DOI en la sección de literatura del 17 dic). Las citas textuales pasan al punto del OFAT (sección C).

**G3. Cerrado (19 dic): un solo Claude Docs y un solo Claude Sheets (decisión mía, 17 dic).** Este archivo (bitácora, pendientes, fuentes y, desde el 17 dic, mis textos por día) va al Claude Docs; la pizarra y los factores del OFAT, al Claude Sheets. Ya están guardados en la carpeta Maslow de Drive.

### Cerrados el 18 dic

**C2. Lotes con las líneas base finales.** Van después de C1 y de cerrar B1, B2 y A5. Sus resultados alimentan el Capítulo 5 (D2). Al lanzarlos, revisar con réplicas la mortalidad de menores. La 166 (monoanclada) entra con varios valores de MONOANCLA_K, como en las pruebas 129-133 y 146-149 (de 0.1 % a 30 % de muerte anual en la vara). El diseño del lote (escenarios y semillas) se propone al llegar aquí.

### Cerrados el 17 dic

**C0. Optimización acotada, antes de calibrar (decisión mía, 17 dic: "adelante mientras reviso OFAT").** Alcance que definí:

- etiqueta de git antes de empezar;
- no quitar ramas de experimentos descartados: cada interruptor lleva junto un comentario con la razón por la que está apagado o encendido;
- dejar fijo el valor que usan las líneas base;
- juntar las cuentas repetidas, como las varias medianas de hijos;
- Analytics después de los lotes: solo las salidas que usen el Capítulo 5 y la pizarra; las de rondas cerradas se archivan;
- tesis al final: Capítulo 4 alineado con las líneas base finales, Capítulo 5 con los lotes, anexo de diseños probados y descartados (árbol de diseño), y orden de la raíz del repositorio (restos de pandoc, copias en base64).

Hecho el 17 dic en el simulador: etiqueta `pre-optimizacion-acotada-20261217`; 26 valores por omisión iguales a las tres líneas base; 59 interruptores comentados (26 cambiados, 24 apagados en las tres, 9 distintos por rama); las medianas de la semilla, de sus franjas y de la población actual salen de una sola función. Falta: el registro `perfil_vivos_por_edad` cuenta los hijos muertos y la fórmula no (HIJOS_SOLO_VIVOS); se dejó así porque cambiarlo cambia una salida. Prueba de identidad (medida): las tres ramas a 1,000 días con la semilla 7001 dan los mismos archivos que antes del cambio (34 en la 159 y 39 en la 166 y la 170). También salen idénticas corriendo solo con lo propio de cada rama, lo que comprueba que los nuevos valores por omisión son los de las líneas base. Siguen el Analytics (después de los lotes) y la tesis (al final).

**C1. Recalibrar REPRO_C en la 170 (desde el 16 dic con umbral propio y cuidado de los padres, como la 171 y la 172).** Sustituido por el nuevo enfoque: la ronda 38 se detuvo y se borró el 17 dic.

- 16 dic: decidí recalibrar solo una rama, la 170. La 159 no usa REPRO_C (no tiene sorteo). La 166 (monoanclada) no se calibra: en los lotes se corre con varios valores de su pendiente MONOANCLA_K (decisión mía, 16 dic).
- El 171 y el 172 son el 170 más umbral propio y cuidado de los padres. Esas dos reglas suman protección al sorteo de reproducción y la fecundidad subió a unos 9 hijos por mujer.
- REPRO_C es la constante del sorteo de reproducción (hoy −6).
- Pedí hacerlo hasta terminar todos los cambios en las líneas base (14 dic). Las rondas de entonces se rehacen con los ajustes vigentes.

### Cerrados el 16 dic

**A4. Hecho (16 dic): ciclo reproductivo, herencia y muertos fuera de las cuentas en las tres líneas base.** Interruptores nuevos CICLO_MENSTRUAL, HIJOS_SOLO_VIVOS, HERENCIA_AL_MORIR y CONTACTOS_SIN_MUERTOS (identidad verificada). La dote final es (satisfactor − umbral)/(hijos vivos antes del que nace + 1) y la primera dote de Seguridad, 4/5 de la energía mínima. 159 y 166 ganaron metabolismo+PIB y velocidad por edad; 170 ganó umbral propio y cuidado de los padres. Ver changelog. Lo que faltaba quedó resuelto el mismo día:

- **Resuelto (16 dic): madres muertas de hambre.** La causa era que el adulto esperaba recibir de otra persona hasta 10 de Energía y recibía casi nada (el otro también ahorra). Corregido con ENERGIA_AGENTE_ESPERADA_REAL. Con eso la población crece mucho más rápido: la recalibración de REPRO_C (C1) pasa a ser lo siguiente.
- **Resuelto (16 dic): cita de Mixcoha.** Confirmé "Hernández". La referencia ya lo decía así.

**A3. El 170  bianclada a 20,000 días baja hasta 44-50 personas (revisado el 15 dic, código y datos).** Los nacimientos se desploman después del año 30. Deducido del código: la reproducción es asexual, así que quien gana el sorteo solo falla por dote insuficiente. Los umbrales suben con el PIB por persona (UMBRAL_CRECE_PIB), que se dispara cuando baja la población y sube la tecnología, y a la madre le sobra menos energía para la dote. (*puede ser que se mueva con los cambios que se harán en el mercado de seguridad y se ajuste con los valores de las constantes en la calibración*)  Una sola semilla hasta hoy (la misma en 193, 198 y 203).

**A5. Huecos de diseño (revisión del 15 dic).** Resueltos el 16 dic: hijos muertos en las cuentas, herencia, dote perdida si muere gestando, contactos de muertos, metabolismo+PIB y velocidad por edad solo en la 170. Quedan:

- **Resuelto (16 dic): opciones del cupo.** Las tres que estaban encendidas sin efecto se apagaron en las líneas base. Identidad verificada a 1,000 días en 159, 166 y 170: solo deja de escribirse cupo_semanal_S\*.csv.
- **Se reporta como resultado (decisión mía, 16 dic): círculo PIB → umbrales.** Los umbrales suben con el PIB por persona. Si baja la población, sube el PIB por persona, suben los umbrales, nacen menos y la población baja más. Es una propiedad del modelo, no un error: va al Capítulo 5 como hallazgo, sin ajustar.
- **No era hueco (revisado en el código el 16 dic): deuda de lactancia.** Lo que falta pagar nunca sale de la madre (se paga día a día de lo que tiene sobre su umbral), así que si el hijo muere se queda con ella. Si muere la madre, la herencia lo reparte entre sus hijos vivos, incluido el lactante. Lo que el hijo ya recibió, si muere, va por herencia a sus hijos vivos o al parche más cercano, no a la madre.

**Nota mía (16 dic): lo que se reporta como resultado puede cambiar en el lote.** Las cifras de A3, A5, B1 y B2 salen de pilotos con configuraciones anteriores. Lo que queda fijo es la regla de no ajustarlas, no las cifras. Las que se reportan son las del lote. Si en el lote algo parece un error de programación y no una propiedad del modelo, se investiga, pero no se afina.

**B1. El olvido que resulta es mucho menor que en la literatura.**

- Medido en la ronda 32, sin contar parpadeos: se pierde de 0.4 a 1.4 % de las amistades por año.
- Roberts y Dunbar (2015) miden caída de la cercanía (cerca de 14 % al año con 0.00041 por día), no pérdida de la amistad, así que no es la misma medida.
- Con parpadeos (ronda 32, antes de la amistad mutua): 2 a 9 % por año en las ramas con motor y 80 a 96 % en la rama sin motor, donde casi toda la pérdida eran parpadeos por valor negativo.
- Ronda 34 (medido): sin parpadeos 23 a 34 % al año, ya por encima de la referencia, por el desplazamiento del cupo (ver A1).
- **Se reporta como resultado (decisión mía, 16 dic)**, sin ajustar, aclarando que la referencia mide otra cosa.

**B2. Parpadeos de amistad (amistades de 7 días o menos).**

- Los veo como análogos a un encuentro de una noche y quiero verlos en la distribución de duraciones, que el Analytics ya da.
- Medido en la ronda 32: en la rama sin motor eran miles por semilla, casi todos por valor negativo. La amistad mutua en positivo los bajó (prueba de una semilla: de 1,069 a 52 pérdidas por valor negativo en 1,500 días).
- Ronda 34 (medido): las pérdidas por valor negativo bajaron a 53 a 428 por semilla (antes miles). Los parpadeos que quedan son casi todos por cupo (1,068 a 6,472 por semilla).
- **Se reporta como resultado (decisión mía, 16 dic)** en la distribución de duraciones. Con el cupo apagado, medir en los lotes cuántos quedan.

### Cerrados el 15 dic

- Registro de la causa de cada fallo de reproducción (de A3): las líneas base la registran (REGISTRO_CAUSA_FALLO_REPRO) y el Analytics la reporta (validacion_fallos_reproduccion.csv) como resultado, sin afinar.

**A1. Hecho (15 dic): líneas base con amistad de un solo lado y sin cupo.** La correspondencia de la amistad (83 a 87 % contra cerca de 50 % *puede ser que se mueva con los cambios que se harán en el mercado de seguridad*) y las amistades de niños se reportan como resultado de los lotes, sin investigar ni ajustar (decisión mía: evitar la afinación en exceso; los bebés forman amistades por los regalos de satisfactores de alto nivel).

### Cerrados el 14 dic

- Líneas base: 170 (bianclada), 166 (monoanclada) y 159 (sin motor), cada una con todos los ajustes. 157 y 161 retirados, 163 y 164 cerrados.
- "No aplica" en la columna forma de la rama sin motor sin sorteo.
- Punto neutro (ya definido el 5 dic: D = 0, el agente en la vara de cada factor) y el texto "la suerte conspira para vivir", ya en la tesis.
- Parámetros escondidos declarados en la tesis (cuadro de parámetros de diseño).
- Fecha de la portada: la pongo al final.
- Borradas la ronda 33 y las corridas interrumpidas.
- Validar la ronda 32 y analizar sus amistades. Hecho, con la hoja actualizada.
- Validar la ronda 33 y analizar el cupo en el 180, el 181 y el 187. Eliminado: la ronda 33 se detuvo porque no llevaba la amistad mutua, y la reemplaza la ronda 34 (A1). El cupo largo se mira ahora en 193 y 194.

## Cómo leer las entradas

Cada entrada dice, en pocas palabras, qué se hizo o se decidió ese día y de dónde sale.

**Fuentes:**

- **[GPT]:** ChatGPT, 49 conversaciones sobre el proyecto, de nov 2024 a mar 2026.
- **[DS]:** DeepSeek, 319 conversaciones, de ene 2025 a mar 2026.
- **[GEM]:** Gemini, una conversación (mar 2026).
- **[CL]:** el changelog del simulador (`changelog_maslow_v3.md`) y git, que ya van por día desde nov 2025 y ago 2026.

Sobre lo que se leyó:

- De cada conversación solo se leyeron mis preguntas, no las respuestas.
- Lo que dice cada entrada es lo que se pidió ese día, no necesariamente lo que quedó en el código.
- Las conversaciones con Claude.ai salen de la exportación del 17 dic 2026 **[CAI]**. Las sesiones de Claude Code no vienen en esa exportación: su registro es el changelog y git **[CL]**, más las notas de memoria **[MEM]**.
- El texto completo de las conversaciones está guardado en `docs/conversaciones/`.
- Las conversaciones ajenas a la tesis no entran (UACM y asuntos personales).
- Las de dinámica de opiniones entran en una sola línea, porque es otro proyecto.

**Orden:** arriba, LÍNEAS BASE VIGENTES. Después, PENDIENTES, brevísimos. Después, ENTRADAS: la más reciente va primero y la más antigua al final, también dentro de cada día (decisiones mías del 17, 20 y 21 dic).

**Hashtags:** al final de cada entrada, para encontrar temas relacionados con la búsqueda del navegador o del documento: #mortalidad #reproduccion #amistad #memoria #seguridad #hacinamiento #recursos #economia #calibracion #ramas #ofat #literatura #tesis #analytics #netlogo #python #autor (mis textos, con ✍). Se pusieron por palabras clave, así que pueden sobrar o faltar algunos.

### Ramas vivas y en diseño (anotación, al 17 dic 2026)

#### Líneas base vigentes

- **Bianclada: 170 con ajustes de amistad** (157 + gestación real, dote apartada, metabolismo+PIB, velocidad por edad). Ronda 37: piloto 210 (igual a la línea base).
- **Monoanclada: 166 con ajustes de amistad** (k para 1 %/año de muerte en la vara). Ronda 37: piloto 209 (igual a la línea base).
- **Sin motor de muerte: 159 con ajustes de amistad** (sin sorteo; solo hambre). Se conserva como línea base de su rama aunque da unos 9 hijos por mujer. Ronda 37: piloto 208 (igual a la línea base).

#### En diseño

| Variante | Qué es |
| --- | --- |
| Regla de los regalos (UMBRAL_SUMA_REGALOS, 17 dic; ronda 39, pilotos 212-217, terminada el 18 dic; ronda 40, pilotos 218-223, lanzada el 18 dic con la herencia solo de Energía y Seguridad y sin herencia de umbrales) | Umbral nuevo = umbral × (1 + r) [si la necesidad quedó cubierta ayer y hoy] + regalos puros del día, 1 a 1, para toda edad. Cuentan: regalo de Energía y Seguridad en un encuentro buscado por Social o Estima, dote al nacer, segunda dote (lo que el progenitor transfiere en la lactancia) y herencia al morir (desde el 18 dic solo Energía y Seguridad). HERENCIA_UMBRALES está descartada y apagada en las líneas base. Identidad verificada con el interruptor apagado |

#### Otras opciones ya probadas

D1 (UMBRALES+PIB) y D2 (PIB del modelo) ya están en las tres bases. D3 (necesidades que crecen con lo recibido) y D4 (herencia de umbrales retomada) se cerraron el 17 dic: las sustituye la regla de los regalos. Descartadas: vara cómoda (archivada 6 dic), vara suma, destete, edad máxima, Laplace, memoria viva, división entre 52, punto neutro por edad y, el 17 dic, el frenado por hacinamiento. El detalle está en cada día y en el árbol de diseño de la tesis.

---

## Fuentes de la bitácora

Lo pedí el 17 dic 2026: reconstruir, en lenguaje ciudadano, la bitácora de todo lo hecho desde el inicio. Este archivo es el inventario de fuentes. La bitácora va en `docs/bitacora_proyecto.md` cuando se escriba.

### 1. En este equipo (revisado el 17 dic)

- `changelog_maslow_v3.md`, con unas 3,700 líneas. Incluye la historia del NetLogo (feb 2025 a feb 2026) y la del Python (desde el 12 nov 2025).
- `docs/Narrativa_Cambios_del_Simulador_20261015.md`: un resumen narrado de los cambios hasta oct 2026.
- `docs/ideas_del_autor_para_tesis.md` (desde el 17 dic, dentro de esta bitácora, por día) y `docs/bitacora_solicitudes.md`. Esta última es la bitácora de solicitudes que ya sale en la pizarra.
- Historial de git del repositorio.
- Dos conversaciones de Claude Code guardadas: la del 10 dic y la actual, que viene desde noviembre.

### 2. Artefactos de Claude (revisado el 17 dic)

- Pizarra de pilotos Maslow (Claude Sheet).
- Traspaso: Diseño de Parches (9 oct 2026).
- Coetaneidad Comparada (17 ago 2026).
- Probabilidades y satisfactores, corrida nueva contra transmutacion_fix (12 ago 2026).
- ¿Cuál fue la última configuración estable? (11 ago 2026).
- Muerte y reproducción: fórmulas activas y propuestas (11 ago 2026).
- Maslow, estado FIX-AF (7 ago 2026).

### 3. Google Drive (cuenta principal, revisado el 17 dic)

- **Carpeta "Maslow"** (destacada, creada el 26 feb 2025).
- **Presentaciones:**
  - 20250324 Maslow, en versión Slides y pptx;
  - 20251025 Maslow-CSMM2025;
  - 20251113 Maslow Presentación;
  - 20251125 Maslow Prof. Juan Luis;
  - 20260326 COMECSO-X Maslow, en dos copias;
  - Maslow_ABM_actualizado (26 mar 2026);
  - Presentación_Modelado_Agentes_Detallado (dic 2024).
- **Documentos:**
  - 20260215 Para añadir a la tesis.docx;
  - Resumen (26 oct 2026);
  - 20260713 Guia_Escenarios_Simulacion;
  - HANDOFF_pendientes del 29 jul, 30 jul, 3 ago, 4 ago y 17 ago de 2026.
- **Versiones del simulador y del Analytics:** del 10 jul 2026 en adelante, útiles para fechar los cambios.
- **Carpetas de corridas de nov 2025:** "Agentes especiales Monopolares/Bipolares", del 0 al 100 %. Por confirmar si son de este proyecto o de otro modelo de agentes.
- La segunda cuenta de Drive no tiene nada con "Maslow".

### 4. Conversaciones en otros asistentes (falta el acceso)

Claude.ai, Gemini, ChatGPT y DeepSeek. Hace falta que yo inicie sesión en el navegador de la app para leerlas. Solo se leen, no se cambia nada en las cuentas.

### Forma propuesta de la bitácora

Por mes, de lo más antiguo a lo más reciente. Cada entrada dice qué se decidió o se probó, por qué y qué resultó, en lenguaje ciudadano. Al final de cada entrada se anota la fuente.

### Actualización (17 dic, tarde)

- **Mis precisiones:**
  - la bitácora va por día cuando haya información para hacerlo;
  - se incluyen los artefactos y documentos generados en la sesión de Claude Code.
- **Carpeta Maslow de Drive** (`1ggkoF3m4hWGO9dbAssSjaW_duATUrGts`). Contiene:
  - las carpetas Resultados, Programas de simulación, Programas de análisis, Tesis y Artículos;
  - dos zip de respaldo del 8 nov 2026;
  - el manual de titulación de la maestría.
- **En Artículos:**
  - "Línea de Trabajo Futura: Integración de la Crítica Sociológica de Bauman" (7 dic 2025);
  - "Resumen de antecedentes en investigación aplicada a dinámicas sociales y comportamientos colectivos" (9 ene 2026);
  - notas sobre Kennedy (2011), Wilensky y Rand, Hagerty y Dyatlov.
- **Dinámica de opiniones:** las carpetas "Agentes especiales Monopolares/Bipolares" son de otro tema y quiero llevarlo a Maslow como línea de trabajo futura. Material relacionado:
  - Stokes et al. 2024, ya descargado en docs/literatura;
  - las presentaciones del 31 ago 2025 y del 24 nov 2025;
  - Hegselmann y Krause 2002, y Lorenz 2005, también descargado.
- **Sesiones en el navegador de la app:** abiertas en Claude.ai, ChatGPT y DeepSeek. Falta Gemini. En Claude.ai las páginas solo se pueden leer, así que cada conversación se abre y se lee una por una.
