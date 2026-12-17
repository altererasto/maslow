# Pendientes (lista viva)

Última actualización: 17 dic 2026. Se ordena por el orden en que conviene hacerlos. Cada punto dice de qué trata, qué se sabe hasta hoy y qué falta, para poder retomarlo sin recordar la conversación.

Cifras "medidas" = salen de corridas. Cifras "deducidas" = leídas en el código o estimadas.

## A. En curso

**A1. Hecho (15 dic): líneas base con amistad de un solo lado y sin cupo.** La correspondencia (83 a 87 % contra cerca de 50 %) y las amistades de niños se reportan como resultado de los lotes, sin investigar ni ajustar (usuario: evitar la afinación en exceso; los bebés forman amistades por los regalos de satisfactores de alto nivel).

**A3. El 170 a 20,000 días baja hasta 44-50 personas (revisado el 15 dic, código y datos).** Los nacimientos se desploman después del año 30. Deducido del código: la reproducción es asexual, así que quien gana el sorteo solo falla por dote insuficiente. Los umbrales suben con el PIB por persona (UMBRAL_CRECE_PIB), que se dispara cuando baja la población y sube la tecnología, y a la madre le sobra menos energía para la dote. Desde el 15 dic las líneas base registran la causa de cada fallo (REGISTRO_CAUSA_FALLO_REPRO) y el Analytics la reporta (validacion_fallos_reproduccion.csv) como resultado, sin afinar. Una sola semilla hasta hoy (la misma en 193, 198 y 203).

**A4. Hecho con pendientes (16 dic): ciclo reproductivo, herencia y muertos fuera de las cuentas en las tres líneas base.** Interruptores nuevos CICLO_MENSTRUAL, HIJOS_SOLO_VIVOS, HERENCIA_AL_MORIR y CONTACTOS_SIN_MUERTOS (identidad verificada). La dote final es (satisfactor − umbral)/(hijos vivos antes del que nace + 1) y la primera dote de Seguridad, 4/5 de la energía mínima. 159 y 166 ganaron metabolismo+PIB y velocidad por edad; 170 ganó umbral propio y cuidado de los padres. Ver changelog. Falta:
- **Resuelto (16 dic): madres muertas de hambre.** La causa era que el adulto esperaba recibir de otra persona hasta 10 de Energía y recibía casi nada (el otro también ahorra). Corregido con ENERGIA_AGENTE_ESPERADA_REAL. Con eso la población crece mucho más rápido: la recalibración de REPRO_C (C1) pasa a ser lo siguiente.
- **Resuelto (16 dic): cita de Mixcoha.** El usuario confirmó "Hernández". La referencia ya lo decía así.

**A5. Huecos de diseño (revisión del 15 dic).** Resueltos el 16 dic: hijos muertos en las cuentas, herencia, dote perdida si muere gestando, contactos de muertos, metabolismo+PIB y velocidad por edad solo en la 170. Quedan:
- **Resuelto (16 dic): opciones del cupo.** Las tres que estaban encendidas sin efecto se apagaron en las líneas base. Identidad verificada a 1,000 días en 159, 166 y 170: solo deja de escribirse cupo_semanal_S*.csv.
- **Se reporta como resultado (usuario, 16 dic): círculo PIB → umbrales.** Los umbrales suben con el PIB por persona. Si baja la población, sube el PIB por persona, suben los umbrales, nacen menos y la población baja más. Es una propiedad del modelo, no un error: va al Capítulo 5 como hallazgo, sin ajustar.
- **No era hueco (revisado en el código el 16 dic): deuda de lactancia.** Lo que falta pagar nunca sale de la madre (se paga día a día de lo que tiene sobre su umbral), así que si el hijo muere se queda con ella. Si muere la madre, la herencia lo reparte entre sus hijos vivos, incluido el lactante. Lo que el hijo ya recibió, si muere, va por herencia a sus hijos vivos o al parche más cercano, no a la madre.

**Nota (usuario, 16 dic): lo que se reporta como resultado puede cambiar en el lote.** Las cifras de A3, A5, B1 y B2 salen de pilotos con configuraciones anteriores. Lo que queda fijo es la regla de no ajustarlas, no las cifras. Las que se reportan son las del lote. Si en el lote algo parece un error de programación y no una propiedad del modelo, se investiga, pero no se afina.

## B. Cambios pendientes en las líneas base (antes de recalibrar)

**B1. El olvido que resulta es mucho menor que en la literatura.**
- Medido en la ronda 32, sin contar parpadeos: se pierde de 0.4 a 1.4 % de las amistades por año.
- Roberts y Dunbar (2015) miden caída de la cercanía (cerca de 14 % al año con 0.00041 por día), no pérdida de la amistad, así que no es la misma medida.
- Con parpadeos (ronda 32, antes de la amistad mutua): 2 a 9 % por año en las ramas con motor y 80 a 96 % en la rama sin motor, donde casi toda la pérdida eran parpadeos por valor negativo.
- Ronda 34 (medido): sin parpadeos 23 a 34 % al año, ya por encima de la referencia, por el desplazamiento del cupo (ver A1).
- **Se reporta como resultado (usuario, 16 dic)**, sin ajustar, aclarando que la referencia mide otra cosa.

**B2. Parpadeos de amistad (amistades de 7 días o menos).**
- El usuario los ve como análogos a un encuentro de una noche y quiere verlos en la distribución de duraciones, que el Analytics ya da.
- Medido en la ronda 32: en la rama sin motor eran miles por semilla, casi todos por valor negativo. La amistad mutua en positivo los bajó (prueba de una semilla: de 1,069 a 52 pérdidas por valor negativo en 1,500 días).
- Ronda 34 (medido): las pérdidas por valor negativo bajaron a 53 a 428 por semilla (antes miles). Los parpadeos que quedan son casi todos por cupo (1,068 a 6,472 por semilla).
- **Se reporta como resultado (usuario, 16 dic)** en la distribución de duraciones. Con el cupo apagado, medir en los lotes cuántos quedan.

## C. Después de terminar los cambios en las líneas base

**Nuevo enfoque (usuario, 17 dic). Sustituye a C1 y a C2 en lo que choquen.**

**Precisiones del usuario (17 dic, segunda respuesta):**
- **Validar** quiere decir comparar los resultados contra las cifras de la literatura. La distancia sirve para validar rápido y, al mismo tiempo, para buscar algo cercano al óptimo. Las tres ramas se comparan contra la distancia y contra cada cifra que la forma.
- **Corridas de calibración:**
  - deben ser suficientes en sentido estadístico;
  - criterio extra: al final de la corrida, la población es mayor que la inicial.
  - Medido el 17 dic en 52 pilotos con 4 semillas: el crecimiento varía 0.26 puntos de semilla a semilla en la mediana, y 0.37 en el cuartil alto. Para un margen de ±0.2 puntos con 95 % de confianza se necesitan de 7 a 13 semillas.
- **Pirámide de edades:** se omite, porque no hay referencia en la literatura.
- **Métricas nuevas en el Analytics:** hecho el 17 dic. Ver el changelog.
- **k de la monoanclada:** se expresa como divisor entero equivalente, igual que el 52. Las figuras se hacen con los lotes de k.
- **Monoanclada:** se elige la de menor distancia o la de mejor validación. El objetivo es comparar dinámicas y resultados.
- **OFAT, entre lo primero:**
  - actualizar la lista de factores;
  - anotar si hay referencias válidas en la literatura para usarlas como insumos y no como factores. Esto va a la tesis.
  - El usuario decide, con nuestra opinión, si se usan sus factores o la referencia de la literatura.
  - El OFAT se corre en las tres ramas con los mismos factores: la bianclada y la monoanclada de menor distancia o mejor validación, y la sin motor.
- **Citas textuales:** cada valor o criterio tomado de la literatura se cita con copia explícita del texto. Las fuentes no están en el repositorio y hay que conseguirlas.
- **Edad al último hijo (17 dic):** el corte es 55 años, la edad fértil del modelo. Se mide en corridas largas de unos 60 años de las combinaciones finalistas y sirve solo para validar, fuera de la distancia de calibración, que usa 7 cifras.
- **Dinámica de opiniones (línea futura):** revisar solo lo que usamos, no todo el material.
- **Bitácora del proyecto:** reconstruirla en lenguaje ciudadano. El inventario de fuentes está en `docs/bitacora_fuentes.md`. Claude.ai: el usuario exportará los datos desde la aplicación de escritorio (17 dic) y de ahí se toma lo necesario. La revisión en el navegador se detuvo. ChatGPT y DeepSeek tienen la sesión abierta en el navegador de la app y Gemini no.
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
- **Nuevo alcance de la tesis:** diseño "evolutivo", calibración aproximada y comparación de tres modelos. El texto del autor está en docs/ideas_del_autor_para_tesis.md.

**C1. Recalibrar REPRO_C en la 170 (desde el 16 dic con umbral propio y cuidado de los padres, como la 171 y la 172).** Sustituido por el nuevo enfoque: la ronda 38 se detuvo y se borró el 17 dic.
- 16 dic: el usuario decidió recalibrar solo una rama, la 170. La 159 no usa REPRO_C (no tiene sorteo). La 166 (monoanclada) no se calibra: en los lotes se corre con varios valores de su pendiente MONOANCLA_K (usuario, 16 dic).
- El 171 y el 172 son el 170 más umbral propio y cuidado de los padres. Esas dos reglas suman protección al sorteo de reproducción y la fecundidad subió a unos 9 hijos por mujer.
- REPRO_C es la constante del sorteo de reproducción (hoy −6).
- El usuario pidió hacerlo hasta terminar todos los cambios en las líneas base (14 dic). Las rondas de entonces se rehacen con los ajustes vigentes.

**C2. Lotes con las líneas base finales.** Van después de C1 y de cerrar B1, B2 y A5. Sus resultados alimentan el Capítulo 5 (D2). Al lanzarlos, revisar con réplicas la mortalidad de menores. La 166 (monoanclada) entra con varios valores de MONOANCLA_K, como en las pruebas 129-133 y 146-149 (de 0.1 % a 30 % de muerte anual en la vara). El diseño del lote (escenarios y semillas) se propone al llegar aquí.

## D. Tesis

**D1. Compilar la tesis y revisarla.** MiKTeX no compila en esta máquina ("versión de Windows no soportada"), así que no se ha visto el PDF. Revisar en especial lo agregado el 14 dic: el paso 10 de la amistad (cinco incisos) y la sección nueva "Ramas del motor demográfico y líneas base" (ramas, punto neutro, cuadro de parámetros de diseño, árbol del diseño con TikZ). Se agregó `\usepackage{tikz}` con la biblioteca babel.

**D2. Capítulo 5 con los resultados de las líneas base finales.** Hoy está escrito con el lote OFAT de 2,087 corridas, anterior a todos estos cambios. Esperar la ronda 34. También hay secciones del Capítulo 4 (normalización, fórmula logística) que describen el motor del lote OFAT: la sección nueva dice que, donde haya diferencia, manda ella, pero conviene alinearlas.

**D3. Tabla lado a lado: día del agente, procedimiento en el código y ecuaciones, con referencias empíricas.** Pedida el 1 dic. Los parámetros escondidos ya quedaron declarados en un cuadro aparte (14 dic), pero la tabla lado a lado todavía no existe.

**D4. Árbol del diseño completo.** Se agregó una versión simplificada (ramas principales). Falta la versión completa desde NetLogo, con todas las variantes descartadas, si se quiere en un anexo.

## E. Al final

**E1. Diagrama de flujo o pseudocódigo**, cuando el simulador sea definitivo.

**E2. Optimización general** del simulador, el Analytics y la tesis. Solo cuando el usuario dé la señal. El análisis de objetivos y alcances, sin ejecutar nada, está en docs/analisis_optimizacion.md (16 dic).

## F. Necesita permiso del usuario

**F1. Borrar `docs/literatura/INDICE.md`.** Su contenido ya quedó en la bitácora (17 dic, sección de literatura) y la bibliografía está en `referencias.bib`. Los PDF que faltan están en G1. Falta tu sí para borrarlo.

## G. Bitácora, literatura y documentos (17 dic)

**G1. PDF que faltan.** Siler 1979 y Volk 2013, más 28 referencias sin acceso abierto (lista con DOI en la bitácora, 17 dic). Copiar las citas textuales de los PDF que sí están, solo para los factores del OFAT que queden.

**G2. Conversaciones de DeepSeek a disco.** El archivo maslow_deepseek.json se pidió al navegador, pero no llegó a Descargas: hay que aceptar el cuadro de guardar en el panel del navegador. Después se convierte a `docs/conversaciones/deepseek/`.

**G3. Documentos editables en Claude Docs (17 dic).** Factores del OFAT, bitácora, fuentes de la bitácora, pendientes, ideas del autor y variantes en prueba. Los enlaces están en `docs/bitacora_fuentes.md`. Problema: ahora hay dos copias de cada uno. Regla propuesta: tú editas en Claude Docs, y yo leo ahí y paso los cambios al disco antes de trabajar.

## Cerrados el 14 dic

- Líneas base: 170 (bianclada), 166 (monoanclada) y 159 (sin motor), cada una con todos los ajustes. 157 y 161 retirados, 163 y 164 cerrados.
- "No aplica" en la columna forma de la rama sin motor sin sorteo.
- Punto neutro (ya definido el 5 dic: D = 0, el agente en la vara de cada factor) y el texto "la suerte conspira para vivir", ya en la tesis.
- Parámetros escondidos declarados en la tesis (cuadro de parámetros de diseño).
- Fecha de la portada: la pone el usuario al final.
- Borradas la ronda 33 y las corridas interrumpidas.

- Validar la ronda 32 y analizar sus amistades. Hecho, con la hoja actualizada.
- Validar la ronda 33 y analizar el cupo en el 180, el 181 y el 187. Eliminado: la ronda 33 se detuvo porque no llevaba la amistad mutua, y la reemplaza la ronda 34 (A1). El cupo largo se mira ahora en 193 y 194.
