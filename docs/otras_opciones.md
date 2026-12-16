# Otras opciones del simulador: en uso o no, y por qué

15 dic 2026. Es la lista de opciones que la hoja Pilotos junta en la columna "Otras opciones" (función `pz_describir` del Analytics), más las que entraron después.

Las columnas de rama dicen si la opción está encendida en cada línea base vigente:
- **Monoanclada:** 166
- **Bianclada:** 170
- **Sin motor:** 159

Los valores se leyeron de `programas/utilidades_ofat/lineas_base.json` y, para los valores por omisión, del simulador. Marcas de la tabla: "sí", "no", "sí, sin efecto" (encendida, pero no actúa porque depende de otra opción apagada) y "no aplica".

## Demografía y reproducción

| Opción (nombre en la hoja) | Monoanclada 166 | Bianclada 170 | Sin motor 159 | Por qué |
|---|---|---|---|---|
| k de la monoanclada (MONOANCLA_K) | sí (8.551) | no aplica | no aplica | Es lo que define la rama: una sola vara con pendiente k, calibrada a 1 % anual. |
| REPRO_C (constante del sorteo de reproducción) | sí (−16) | sí (−6) | no aplica (−12, sin uso) | Desplaza la curva en S del sorteo. Se calibró por rama el 3 dic. En la 159 no se usa porque no hay sorteo. |
| Sin sorteo (REPRODUCCION_SIN_SORTEO) | no | no | sí | Es lo que define la rama sin motor: se reproduce quien cumple edad, infertilidad y dote, sin probabilidad. |
| Costo del parto (COSTO_PARTO_REAL) | sí, sin efecto | sí, sin efecto | sí, sin efecto | Lo que sobraba después de la dote se cobraba a la madre y se perdía. Desde el 15 dic, con el ahorro anticipado, ese sobrante se transfiere al hijo en la lactancia. |
| Costo en el umbral de la madre (COSTO_PARTO_EN_UMBRAL) | sí, sin efecto | sí, sin efecto | sí, sin efecto | Sube el umbral de la madre mientras paga. El 15 dic se midió que en la 170 solo se cobra el 50 % del costo. El ahorro anticipado lo sustituye. |
| Gestación real (GESTACION_REAL) | sí (desde el 15 dic) | sí | sí (desde el 15 dic) | El usuario pidió el 15 dic que esté en todas las líneas base. |
| Dote apartada (GESTACION_DOTE_APARTADA) | sí (desde el 15 dic) | sí | sí (desde el 15 dic) | Sin ella, 1 de cada 4 bebés nacía con 0 (ronda 29). |
| Ahorro para el parto anticipado (AHORRO_PARTO_ANTICIPADO), nuevo | sí | sí | sí | Cierra el hueco del 15 dic: antes solo se ahorraba después del primer intento fallido. |
| Exigencia en cascada (EXIGENCIA_CASCADA_MENORES) | sí | sí | sí | Los menores de 12 piden primero al padre, luego a los hermanos, a la familia y a los amigos. Adoptada en todas las ramas. |
| Destete (DEPENDENCIA_INFANTIL_ANIOS) | no | no | no | Archivado el 6 dic, junto con otras variantes descartadas. |
| Edad máxima (EDAD_MAXIMA_UNIFORME) | no | no | no | En 30 años con [60, 100] no se activó, porque nadie llegó a 60 (ronda 18). |

## Cómo se calcula el riesgo (motor)

| Opción | Monoanclada 166 | Bianclada 170 | Sin motor 159 | Por qué |
|---|---|---|---|---|
| Umbral propio (PROTECCION_UMBRAL_PROPIO) | sí | no | no aplica | Es parte de la monoanclada (la vara propia). En la 170 se probó como 171/172 y la fecundidad subió a unos 9 hijos por mujer. Falta recalibrar REPRO_C allí. |
| Cuidado de los padres (CUIDADO_PADRES) | sí | no | no aplica | Igual que el umbral propio: va en la 166 y se probó en la 171/172. |
| Memoria viva (PESO_FUNDADORES = memoria_viva) | no (fijo) | no (fijo) | no (fijo) | Archivada el 6 dic. Las tres ramas usan peso fijo de los fundadores. |
| Punto neutro (PUNTO_NEUTRO_*) | no | no | no | El punto neutro por edad colapsó (pilotos 89-91): por construcción, la mitad de cada edad siempre queda arriba de su mediana. |
| Razón local (RAZON_LOCAL_ABSOLUTA) | no | no | no | Fue un experimento de la abundancia del entorno. No se adoptó. |
| Abundancia local (ABUNDANCIA_LOCAL) | no | no | no | Retirada: actuó como riesgo y no como protección (pilotos 81-83). |
| Entre 52 (DIVISION_SEMANAL_52) | no | no | no | Retirada: la probabilidad del sorteo no trae unidad de tiempo, así que dividirla entre 52 no tenía base. |
| Forma acotada (TERMINO_MODO = acotado) | sí | sí | no aplica | Sustituyó al logaritmo con piso. Laplace se descartó el 6 dic. |

## Economía

| Opción | Monoanclada 166 | Bianclada 170 | Sin motor 159 | Por qué |
|---|---|---|---|---|
| UMBRALES+PIB (UMBRAL_CRECE_PIB = sustituye) | sí | sí | sí | Los umbrales crecen con el PIB por persona, sin constante arbitraria. Es la causa deducida de la caída de nacimientos en la 170 a 20,000 días. |
| Metabolismo+PIB (METABOLISMO_CRECE_PIB) | no | sí | no | Solo se adoptó en la 170. No hay razón escrita para no tenerlo en las otras dos. **Por revisar.** |
| Velocidad por edad (VELOCIDAD_MODO = marcha) | no | sí | no | Solo en la 170. Las otras usan la velocidad de "infancia". Tampoco hay razón escrita. **Por revisar.** |

## Amistad y memoria

| Opción | Monoanclada 166 | Bianclada 170 | Sin motor 159 | Por qué |
|---|---|---|---|---|
| Muertos fuera de la memoria (MEMORIA_SIN_MUERTOS) | sí | sí | sí | Corrige que los muertos se quedaran para siempre en la memoria (12 dic). |
| Sin olvido (TASA_OLVIDO = 0) | sí | sí | sí | Desde el 14 dic. La referencia de Roberts y Dunbar mide caída de la cercanía, no pérdida de la amistad. |
| Daño completo en el valor (VALOR_DANO_COMPLETO) | sí | sí | sí | Ajustes de amistad del 14 dic (los cinco van juntos). |
| Valor en energía (VALOR_EN_ENERGIA) | sí | sí | sí | Igual. |
| La muerte cierra la amistad (AMISTAD_CIERRE_POR_MUERTE) | sí | sí | sí | Igual. |
| Valor negativo deja de ser amigo (AMISTAD_SALE_VALOR_NEGATIVO) | sí | sí | sí | Igual. |
| Registro semanal del cupo (REGISTRO_CUPO_SEMANAL) | sí, sin efecto | sí, sin efecto | sí, sin efecto | Escribe el registro del cupo, pero el cupo está apagado desde el 15 dic. |
| Cupo solo sobre el corte del 90 % (CUPO_SOLO_SOBRE_CORTE) | sí, sin efecto | sí, sin efecto | sí, sin efecto | Igual: depende del cupo, que está apagado. |
| Con cupo lleno entra solo si vale más (CUPO_DESPLAZA_SI_VALE_MAS) | sí, sin efecto | sí, sin efecto | sí, sin efecto | Igual. |
| Cupo de amistad (CUPO_AMISTAD_ACTIVO) | no | no | no | Retirado el 15 dic: nadie llegaba al cupo. |
| Amistad mutua en positivo (AMISTAD_MUTUA_POSITIVA) | no | no | no | Se sustituyó por la amistad de un solo lado (15 dic). |
| Amistad de un solo lado (AMISTAD_UNILATERAL) | sí | sí | sí | Elegida por el usuario el 15 dic. |

## Solo registro (no cambian la conducta)

| Opción | Monoanclada 166 | Bianclada 170 | Sin motor 159 | Por qué |
|---|---|---|---|---|
| Causa de cada fallo de reproducción (REGISTRO_CAUSA_FALLO_REPRO) | sí | sí | sí | Pedido el 15 dic para reportarlo como resultado. |

## Lo que sale de esta lista

1. Las tres opciones del cupo aparecen como encendidas, pero no actúan, porque el cupo está apagado. Conviene que la hoja no las muestre, para que no confundan.
2. Con el ahorro anticipado, el costo del parto y el costo en el umbral quedan sin efecto en las tres ramas.
3. El metabolismo+PIB y la velocidad por edad solo están en la 170, y no encontré por escrito por qué no están en las otras dos. Si fue por calendario y no por diseño, las ramas no difieren solo en el motor de muerte.
