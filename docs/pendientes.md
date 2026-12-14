# Pendientes (lista viva)

Última actualización: 14 dic 2026. Se ordena por el orden en que conviene hacerlos. Cada punto dice de qué trata, qué se sabe hasta hoy y qué falta, para poder retomarlo sin recordar la conversación.

Cifras "medidas" = salen de corridas. Cifras "deducidas" = leídas en el código o estimadas.

## A. En curso

**A1. Ronda 34: las cinco líneas base con todos los ajustes de amistad.**
- Qué es: 188 (157 bianclada), 189 (159 sin motor de muerte), 190 (161 monoanclada al 0.5 %/año), 191 (166 monoanclada al 1 %/año) y 192 (170 bianclada con gestación real), con 4 semillas y 30 años cada uno. Además 193 (170) y 194 (159) con 20,000 días, para ver el cupo a largo plazo.
- Qué lleva: el paquete de amistad y memoria del 14 dic (daño completo en el valor, valor en unidades de energía, la muerte cierra la amistad, valor negativo deja de ser amigo, registro semanal del cupo, sin olvido por desgaste, muertos fuera de la memoria), el cupo que cuenta solo a quienes pasan el corte del 90 %, la regla de que con el cupo lleno el nuevo amigo entra solo si vale más, y la amistad mutua en positivo. Todo está en `programas/utilidades_ofat/lineas_base.json`.
- Al terminar: revisar que ninguna corrida se haya clonado o extinguido. Después correr la validación demográfica (`--validacion-demografica`, salida `_validacion_ronda34`) y el análisis de amistades (`--amistades`, salida `_amistades_ronda34`). Mirar sobre todo el cupo en 193 y 194 (si ya no se afloja) y si quedan parpadeos (amistades de 7 días o menos). Luego regenerar la hoja (`--pizarra`) y reimportarla al Claude Sheet. El HTML de la pizarra ya no se usa.
- Las rondas anteriores a estos ajustes ya no cuentan (decisión del usuario, 14 dic). La ronda 33 (182-187) se detuvo a medias.

## B. Cambios pendientes en las líneas base (antes de recalibrar)

**B1. ¿El 170 reemplaza al 157 como bianclada?**
- El 170 es el 157 más gestación real (9 meses de embarazo), dote apartada al concebir, metabolismo que crece con el PIB y velocidad por edad.
- Medido antes de los ajustes de amistad, con 4 semillas: 170 = 0.72 contra 157 = 0.79 de distancia a la referencia. Con el paquete de amistad (ronda 32) quedaron casi empatados: 179 = 0.81 contra 175 = 0.82.
- Falta: ver la ronda 34 y, si siguen cerca, correr 8 semillas más de cada uno para decidir.

**B2. Monoanclada: pasar del 161 al 166.**
- La monoanclada usa una sola constante k para muerte y reproducción. El 161 la calibra para 0.5 % de muerte al año y el 166 para 1 %.
- Medido: 166 = 0.89 contra 161 = 1.06 (antes de la amistad); 178 = 0.85 contra 177 = 1.08 (ronda 32). El 166 da 2.9 hijos por mujer y el 161 solo 1.6, con la población bajando.
- Falta: confirmar con la ronda 34 y decidir.

**B3. Meter el 163 y el 164 a las líneas base.**
- El 163 es el 157 con velocidad por edad, y el 164 es el 157 con olvido calibrado (0.00041 por día, Roberts y Dunbar 2015).
- Ojo: el 164 ya no aplica, porque desde el 14 dic el olvido es 0 por diseño ("dejar de verse no cuenta"). La velocidad por edad ya va en el 170. Propuesta: cerrar este punto si el 170 queda como bianclada (B1).

**B4. Rama sin motor de muerte (159): 9 hijos por mujer.**
- Medido: 159 = 9.0 y 176 = 8.6 hijos por mujer, contra unos 3 en poblaciones reales. Es la línea base más lejana (distancia 1.19 a 1.23).
- Falta: decidir si se calibra (por ejemplo el costo del parto o la edad de la pareja) o si se deja como contraste.

**B5. Columna "forma" del 159 en la hoja: poner "no aplica".**
- La forma (log o acotada) es la del sorteo de muerte y reproducción, y la rama sin motor no tiene sorteo. Hoy la hoja dice "log".

**B6. El olvido que resulta es mucho menor que en la literatura.**
- Medido en la ronda 32, sin contar parpadeos: se pierde de 0.4 a 1.4 % de las amistades por año.
- Roberts y Dunbar (2015) miden caída de la cercanía (cerca de 14 % al año con 0.00041 por día), no pérdida de la amistad, así que no es la misma medida.
- Falta: ver la ronda 34 y decidir si es un problema o una diferencia de medida que se explica en la tesis.

**B7. Parpadeos de amistad (amistades de 7 días o menos).**
- El usuario los ve como análogos a un encuentro de una noche y quiere verlos en la distribución de duraciones, que el Analytics ya da.
- Medido en la ronda 32: en la rama sin motor eran miles por semilla, casi todos por valor negativo. La amistad mutua en positivo los bajó (prueba de una semilla: de 1,069 a 52 pérdidas por valor negativo en 1,500 días).
- Falta: ver cuántos quedan en la ronda 34 y de dónde vienen.

## C. Después de terminar los cambios en las líneas base

**C1. Recalibrar REPRO_C en el 171 y el 172.**
- El 171 y el 172 son el 170 más umbral propio y cuidado de los padres. Esas dos reglas suman protección al sorteo de reproducción y la fecundidad subió a unos 9 hijos por mujer.
- REPRO_C es la constante del sorteo de reproducción (hoy −6).
- El usuario pidió hacerlo hasta terminar todos los cambios en las líneas base (14 dic). Las rondas de entonces se rehacen con los ajustes vigentes.

## D. Tesis

**D1. Compilar la tesis y revisar el paso 10 (amistad).** Se reescribió el 14 dic en cinco incisos. MiKTeX no compila en esta máquina ("versión de Windows no soportada"), así que no se ha visto el PDF.

**D2. Capítulo 5 con los resultados de las líneas base finales.** Hoy está escrito con el lote OFAT de 2,087 corridas, que es anterior a todos estos cambios.

**D3. Declarar los parámetros escondidos** en el lado a lado día, código y ecuaciones: nivel base 0, pesos 1, piso 1e-3 y épsilon. También los percentiles fijos de la amistad (90 y 10), los 10 deciles del cupo, la revisión cada 7 días y la gracia de 365 días.

**D4. Punto neutro.** El texto "la suerte conspira para vivir" del usuario va en la justificación, cuando el punto neutro esté definido. Hay una idea para platicar aparte: mediana por vecindad de edad.

**D5. Árbol evolutivo de las ramas**, como diagrama del árbol de la vida, desde NetLogo.

**D6. Fecha de la portada.**

## E. Al final

**E1. Diagrama de flujo o pseudocódigo**, cuando el simulador sea definitivo.

**E2. Optimización general** del simulador, el Analytics y la tesis. Solo cuando el usuario dé la señal.

## F. Necesita permiso del usuario

**F1. Borrar las carpetas de la ronda 33** (182 a 187), que quedaron a medias al detenerla. No se borran sin permiso.

## Cerrados el 14 dic

- Validar la ronda 32 y analizar sus amistades. Hecho, con la hoja actualizada.
- Validar la ronda 33 y analizar el cupo en el 180, el 181 y el 187. Eliminado: la ronda 33 se detuvo porque no llevaba la amistad mutua, y la reemplaza la ronda 34 (A1). El cupo largo se mira ahora en 193 y 194.
