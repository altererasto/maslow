# Otras opciones del simulador: en uso o no, y por qué

Actualizado el 16 dic 2026. Es la lista de opciones que la hoja Pilotos junta en la columna "Otras opciones" (función `pz_describir` del Analytics), más las que entraron después. La hoja "Otras opciones" de la pizarra se arma con estas tablas.

Las columnas de rama dicen si la opción está encendida en cada línea base vigente:
- **Monoanclada:** 166
- **Bianclada:** 170
- **Sin motor:** 159

Los valores se leyeron de `programas/utilidades_ofat/lineas_base.json` y, para los valores por omisión, del simulador. Marcas de la tabla: "sí", "no", "sí, sin efecto" (encendida, pero no actúa porque depende de otra opción apagada) y "no aplica".

## Demografía y reproducción

| Opción | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor 159 | Por qué |
|---|---|---|---|---|---|
| k de la monoanclada (MONOANCLA_K) | Pendiente de la única vara de la monoanclada | sí (8.551) | no aplica | no aplica | Define la rama. 8.551 da 1 % de muerte anual en la vara. No se calibra: en los lotes se corre con varios valores. |
| REPRO_C | Constante del sorteo de reproducción | sí (−16) | sí (−6) | no aplica (−12, sin uso) | Calibrada por rama el 3 dic. Se recalibra una vez al terminar los cambios. |
| Sin sorteo (REPRODUCCION_SIN_SORTEO) | Se reproduce quien cumple edad, infertilidad y ahorro, sin probabilidad | no | no | sí | Define la rama sin motor. |
| Costo del parto (COSTO_PARTO_REAL) | Cobraba a la madre lo que sobraba después de la dote | sí, sin efecto | sí, sin efecto | sí, sin efecto | El ahorro anticipado lo sustituye desde el 15 dic. |
| Costo en el umbral de la madre (COSTO_PARTO_EN_UMBRAL) | Subía el umbral de la madre mientras pagaba | sí, sin efecto | sí, sin efecto | sí, sin efecto | Solo cobraba el 50 % (medido en la 170). Sustituido por el ahorro anticipado. |
| Gestación real (GESTACION_REAL) | El sorteo es la concepción y el hijo nace a los 273 días | sí | sí | sí | El usuario pidió el 15 dic que esté en todas. |
| Dote apartada (GESTACION_DOTE_APARTADA) | La dote sale de la madre al concebir y se guarda hasta el parto | sí | sí | sí | Sin ella, 1 de cada 4 bebés nacía con 0 (ronda 29). |
| Ahorro para el parto anticipado (AHORRO_PARTO_ANTICIPADO) | Ahorra desde los 12 años; dote inicial fija; dote final repartida entre hijos vivos + 1 y pagada en la lactancia | sí | sí | sí | Cierra el hueco del 15 dic. Dote final ajustada el 16 dic (Becker). |
| Ciclo menstrual (CICLO_MENSTRUAL), nuevo | La meta de ahorro se recalcula cada 28 días sin concepción; no se pierde nada | sí | sí | sí | Diseño del usuario, 16 dic. |
| Solo hijos vivos (HIJOS_SOLO_VIVOS), nuevo | Los hijos muertos dejan de contar en riesgo, tope, meta y dote | sí | sí | sí | Pedido el 16 dic, como la memoria sin muertos. |
| Herencia (HERENCIA_AL_MORIR), nuevo | Lo que el muerto tiene sobre sus umbrales va a sus hijos vivos, o a los parches más cercanos | sí | sí | sí | Pedido el 16 dic. Antes desaparecía. |
| Exigencia en cascada (EXIGENCIA_CASCADA_MENORES) | Los menores piden al padre, luego a hermanos, familia y amigos | sí | sí | sí | Adoptada en todas las ramas. |
| Destete (DEPENDENCIA_INFANTIL_ANIOS) | Edad en que el menor deja de depender | no | no | no | Archivado el 6 dic. |
| Edad máxima (EDAD_MAXIMA_UNIFORME) | Muerte segura a una edad sorteada | no | no | no | Nadie llegó a 60 en 30 años (ronda 18). |

## Cómo se calcula el riesgo (motor)

| Opción | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor 159 | Por qué |
|---|---|---|---|---|---|
| Umbral propio (PROTECCION_UMBRAL_PROPIO) | Suma la protección de cada satisfactor contra su propio umbral | sí | sí (desde el 16 dic) | no aplica | El 16 dic pasó a la bianclada. Subió la fecundidad en las pruebas 171/172: falta recalibrar REPRO_C. |
| Cuidado de los padres (CUIDADO_PADRES) | El menor de 12 usa la protección de sus padres vivos | sí | sí (desde el 16 dic) | no aplica | Igual que el umbral propio. |
| Memoria viva (PESO_FUNDADORES = memoria_viva) | Los fundadores pierden peso en la vara con el tiempo | no (fijo) | no (fijo) | no (fijo) | Archivada el 6 dic. |
| Punto neutro (PUNTO_NEUTRO_*) | Probabilidad del agente promedio por edad | no | no | no | Colapsó: la mitad de cada edad siempre queda arriba de su mediana. |
| Razón local (RAZON_LOCAL_ABSOLUTA) | Riesgo por abundancia del entorno, en razón absoluta | no | no | no | Experimento no adoptado. |
| Abundancia local (ABUNDANCIA_LOCAL) | Protección por abundancia del entorno | no | no | no | Actuó como riesgo (pilotos 81-83). |
| Entre 52 (DIVISION_SEMANAL_52) | Divide la probabilidad anual entre 52 | no | no | no | Sin base: el sorteo no trae unidad de tiempo. |
| Forma acotada (TERMINO_MODO = acotado) | Términos de la fórmula con tope | sí | sí | no aplica | Sustituyó al logaritmo con piso. Laplace descartado el 6 dic. |

## Economía

| Opción | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor 159 | Por qué |
|---|---|---|---|---|---|
| UMBRALES+PIB (UMBRAL_CRECE_PIB = sustituye) | Los umbrales crecen o bajan con el PIB por persona | sí | sí | sí | Sin constante arbitraria. Verificado en las tres el 16 dic. |
| Metabolismo+PIB (METABOLISMO_CRECE_PIB) | El metabolismo crece con el PIB por persona | sí (desde el 16 dic) | sí | sí (desde el 16 dic) | El 16 dic pasó a las tres ramas. |
| Velocidad por edad (VELOCIDAD_MODO = marcha) | La velocidad de marcha depende de la edad | sí (desde el 16 dic) | sí | sí (desde el 16 dic) | El 16 dic pasó a las tres ramas. |

## Amistad y memoria

| Opción | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor 159 | Por qué |
|---|---|---|---|---|---|
| Muertos fuera de la memoria (MEMORIA_SIN_MUERTOS) | El muerto se borra de la memoria de los vivos | sí | sí | sí | Corrección del 12 dic. |
| Contactos sin muertos (CONTACTOS_SIN_MUERTOS), nuevo | El muerto sale de la lista de contactos de los vivos | sí | sí | sí | Pedido el 16 dic. |
| Energía esperada de otra persona (ENERGIA_AGENTE_ESPERADA_REAL), nuevo | Al pedir Energía a otra persona, espera lo que de verdad le daría | sí | sí | sí | Corrige la causa de las madres muertas de hambre en la 159 (16 dic). |
| Sin olvido (TASA_OLVIDO = 0) | La cercanía no decae con el tiempo | sí | sí | sí | La referencia de Roberts y Dunbar mide otra cosa. |
| Daño completo en el valor (VALOR_DANO_COMPLETO) | El valor anota el daño entero | sí | sí | sí | Ajustes de amistad del 14 dic. |
| Valor en energía (VALOR_EN_ENERGIA) | Social y Estima se convierten a energía en el valor | sí | sí | sí | Igual. |
| La muerte cierra la amistad (AMISTAD_CIERRE_POR_MUERTE) | Al morir, sus amistades terminan | sí | sí | sí | Igual. |
| Valor negativo deja de ser amigo (AMISTAD_SALE_VALOR_NEGATIVO) | Un amigo con valor menor que 0 deja de serlo | sí | sí | sí | Igual. |
| Registro semanal del cupo (REGISTRO_CUPO_SEMANAL) | Escribe el cupo por semana | no | no | no | Apagada el 16 dic: el cupo está apagado y no tenía efecto (identidad verificada). |
| Cupo solo sobre el corte del 90 % (CUPO_SOLO_SOBRE_CORTE) | Variante del cupo | no | no | no | Apagada el 16 dic: el cupo está apagado y no tenía efecto (identidad verificada). |
| Con cupo lleno entra solo si vale más (CUPO_DESPLAZA_SI_VALE_MAS) | Variante del cupo | no | no | no | Apagada el 16 dic: el cupo está apagado y no tenía efecto (identidad verificada). |
| Cupo de amistad (CUPO_AMISTAD_ACTIVO) | Tope de amigos por nivel de contactos | no | no | no | Nadie llegaba al cupo (15 dic). |
| Amistad mutua en positivo (AMISTAD_MUTUA_POSITIVA) | Ambos deben valorarse en positivo | no | no | no | Sustituida por la de un solo lado. |
| Amistad de un solo lado (AMISTAD_UNILATERAL) | Cada lado decide su amistad | sí | sí | sí | Elegida el 15 dic. |

## Solo registro (no cambian la conducta)

| Opción | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor 159 | Por qué |
|---|---|---|---|---|---|
| Causa de cada fallo de reproducción (REGISTRO_CAUSA_FALLO_REPRO) | Columna por causa en el embudo | sí | sí | sí | Para reportarlo como resultado. |
