# Pendientes (lista viva)

Última actualización: 14 dic 2026. Se ordena por el orden en que conviene hacerlos. Cada punto dice de qué trata, qué se sabe hasta hoy y qué falta, para poder retomarlo sin recordar la conversación.

Cifras "medidas" = salen de corridas. Cifras "deducidas" = leídas en el código o estimadas.

## A. En curso

**A1. Ronda 34: las tres líneas base vigentes con todos los ajustes de amistad.**
- Qué es: las tres líneas base vigentes con todos los ajustes. 189 (159, sin motor de muerte), 191 (166, monoanclada) y 192 (170, bianclada), con 4 semillas y 30 años cada una. Además 193 (170) y 194 (159) con 20,000 días, para ver el cupo a largo plazo. El 157 y el 161 se quitaron de la ronda el 14 dic, porque dejaron de ser líneas base.
- Qué lleva: el paquete de amistad y memoria del 14 dic (daño completo en el valor, valor en unidades de energía, la muerte cierra la amistad, valor negativo deja de ser amigo, registro semanal del cupo, sin olvido por desgaste, muertos fuera de la memoria), el cupo que cuenta solo a quienes pasan el corte del 90 %, la regla de que con el cupo lleno el nuevo amigo entra solo si vale más, y la amistad mutua en positivo. Todo está en `programas/utilidades_ofat/lineas_base.json`.
- Al terminar: revisar que ninguna corrida se haya clonado o extinguido. Después correr la validación demográfica (`--validacion-demografica`, salida `_validacion_ronda34`) y el análisis de amistades (`--amistades`, salida `_amistades_ronda34`). Mirar sobre todo el cupo en 193 y 194 (si ya no se afloja) y si quedan parpadeos (amistades de 7 días o menos). Luego regenerar la hoja (`--pizarra`) y reimportarla al Claude Sheet. El HTML de la pizarra ya no se usa.
- Las rondas anteriores a estos ajustes ya no cuentan (decisión del usuario, 14 dic). La ronda 33 se detuvo y se borró.

## B. Cambios pendientes en las líneas base (antes de recalibrar)

**B1. El olvido que resulta es mucho menor que en la literatura.**
- Medido en la ronda 32, sin contar parpadeos: se pierde de 0.4 a 1.4 % de las amistades por año.
- Roberts y Dunbar (2015) miden caída de la cercanía (cerca de 14 % al año con 0.00041 por día), no pérdida de la amistad, así que no es la misma medida.
- Con parpadeos (ronda 32, antes de la amistad mutua): 2 a 9 % por año en las ramas con motor y 80 a 96 % en la rama sin motor, donde casi toda la pérdida eran parpadeos por valor negativo.
- Falta: ver la ronda 34 y decidir si es un problema o una diferencia de medida que se explica en la tesis.

**B2. Parpadeos de amistad (amistades de 7 días o menos).**
- El usuario los ve como análogos a un encuentro de una noche y quiere verlos en la distribución de duraciones, que el Analytics ya da.
- Medido en la ronda 32: en la rama sin motor eran miles por semilla, casi todos por valor negativo. La amistad mutua en positivo los bajó (prueba de una semilla: de 1,069 a 52 pérdidas por valor negativo en 1,500 días).
- Falta: ver cuántos quedan en la ronda 34 y de dónde vienen.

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
