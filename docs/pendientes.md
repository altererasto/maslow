# Pendientes (lista viva)

Última actualización: 14 dic 2026. Se ordena por el orden en que conviene hacerlos. Cada punto dice de qué trata, qué se sabe hasta hoy y qué falta, para poder retomarlo sin recordar la conversación.

Cifras "medidas" = salen de corridas. Cifras "deducidas" = leídas en el código o estimadas.

## A. En curso

**A1. Ronda 35: las tres líneas base sin desplazamiento al formar (en curso desde el 14 dic).**
- Qué es: las líneas base vigentes más `CUPO_SIN_DESPLAZAR_AL_FORMAR` (con el cupo lleno de alguno de los dos, la amistad no se forma). 195 (159), 196 (166), 197 (170) con 4 semillas y 30 años; 198 (170) y 199 (159) con 20,000 días. No es línea base todavía: el usuario pidió probarla.
- Por qué: en la ronda 34 se perdía del 23 al 34 % de las amistades al año, casi todo por cupo, con mediana de 14 días. La justificación no es acercarse a Roberts y Dunbar (miden otra cosa), sino que la rotación sale del cruce de reglas y que cambiar de amigo no cuesta nada.
- Prueba previa (medida, una semilla, 1,500 días, 170): pérdidas por cupo 588 → 369, duración mediana 10 → 25 días. La mayoría de las pérdidas por cupo vienen del recorte semanal cuando el cupo baja, que este cambio no toca. Si la ronda 35 lo confirma, la raíz es que el cupo por decil sube y baja de una semana a otra; tocarlo sería un tercer parche sobre el cupo, así que conviene pensarlo antes de parchar.
- Al terminar: clones y extinción, `--validacion-demografica` (salida `_validacion_ronda35`), `--amistades` (salida `_amistades_ronda35`) comparando contra la ronda 34, hoja y Claude Sheet.
- Ronda 34 (cerrada, medida): sin extinción ni clones; el 193 (170 a 20,000 días) baja hasta 44 personas (−1.4 % al año). Salidas en `_validacion_ronda34` y `_amistades_ronda34`.

## B. Cambios pendientes en las líneas base (antes de recalibrar)

**B1. El olvido que resulta es mucho menor que en la literatura.**
- Medido en la ronda 32, sin contar parpadeos: se pierde de 0.4 a 1.4 % de las amistades por año.
- Roberts y Dunbar (2015) miden caída de la cercanía (cerca de 14 % al año con 0.00041 por día), no pérdida de la amistad, así que no es la misma medida.
- Con parpadeos (ronda 32, antes de la amistad mutua): 2 a 9 % por año en las ramas con motor y 80 a 96 % en la rama sin motor, donde casi toda la pérdida eran parpadeos por valor negativo.
- Ronda 34 (medido): sin parpadeos 23 a 34 % al año, ya por encima de la referencia, por el desplazamiento del cupo (ver A1).
- Falta: decidir tras A1.

**B2. Parpadeos de amistad (amistades de 7 días o menos).**
- El usuario los ve como análogos a un encuentro de una noche y quiere verlos en la distribución de duraciones, que el Analytics ya da.
- Medido en la ronda 32: en la rama sin motor eran miles por semilla, casi todos por valor negativo. La amistad mutua en positivo los bajó (prueba de una semilla: de 1,069 a 52 pérdidas por valor negativo en 1,500 días).
- Ronda 34 (medido): las pérdidas por valor negativo bajaron a 53 a 428 por semilla (antes miles). Los parpadeos que quedan son casi todos por cupo (1,068 a 6,472 por semilla).
- Falta: depende de A1.

## C. Después de terminar los cambios en las líneas base

**C1. Recalibrar REPRO_C en el 171 y el 172.**
- El 171 y el 172 son el 170 más umbral propio y cuidado de los padres. Esas dos reglas suman protección al sorteo de reproducción y la fecundidad subió a unos 9 hijos por mujer.
- REPRO_C es la constante del sorteo de reproducción (hoy −6).
- El usuario pidió hacerlo hasta terminar todos los cambios en las líneas base (14 dic). Las rondas de entonces se rehacen con los ajustes vigentes.

## D. Tesis

**D1. Compilar la tesis y revisarla.** MiKTeX no compila en esta máquina ("versión de Windows no soportada"), así que no se ha visto el PDF. Revisar en especial lo agregado el 14 dic: el paso 10 de la amistad (cinco incisos) y la sección nueva "Ramas del motor demográfico y líneas base" (ramas, punto neutro, cuadro de parámetros de diseño, árbol del diseño con TikZ). Se agregó `\usepackage{tikz}` con la biblioteca babel.

**D2. Capítulo 5 con los resultados de las líneas base finales.** Hoy está escrito con el lote OFAT de 2,087 corridas, anterior a todos estos cambios. Esperar la ronda 34. También hay secciones del Capítulo 4 (normalización, fórmula logística) que describen el motor del lote OFAT: la sección nueva dice que, donde haya diferencia, manda ella, pero conviene alinearlas.

**D3. Tabla lado a lado: día del agente, procedimiento en el código y ecuaciones, con referencias empíricas.** Pedida el 1 dic. Los parámetros escondidos ya quedaron declarados en un cuadro aparte (14 dic), pero la tabla lado a lado todavía no existe.

**D4. Árbol del diseño completo.** Se agregó una versión simplificada (ramas principales). Falta la versión completa desde NetLogo, con todas las variantes descartadas, si se quiere en un anexo.

## E. Al final

**E1. Diagrama de flujo o pseudocódigo**, cuando el simulador sea definitivo.

**E2. Optimización general** del simulador, el Analytics y la tesis. Solo cuando el usuario dé la señal.

## F. Necesita permiso del usuario

Nada por ahora.

## Cerrados el 14 dic

- Líneas base: 170 (bianclada), 166 (monoanclada) y 159 (sin motor), cada una con todos los ajustes. 157 y 161 retirados, 163 y 164 cerrados.
- "No aplica" en la columna forma de la rama sin motor sin sorteo.
- Punto neutro (ya definido el 5 dic: D = 0, el agente en la vara de cada factor) y el texto "la suerte conspira para vivir", ya en la tesis.
- Parámetros escondidos declarados en la tesis (cuadro de parámetros de diseño).
- Fecha de la portada: la pone el usuario al final.
- Borradas la ronda 33 y las corridas interrumpidas.

- Validar la ronda 32 y analizar sus amistades. Hecho, con la hoja actualizada.
- Validar la ronda 33 y analizar el cupo en el 180, el 181 y el 187. Eliminado: la ronda 33 se detuvo porque no llevaba la amistad mutua, y la reemplaza la ronda 34 (A1). El cupo largo se mira ahora en 193 y 194.
