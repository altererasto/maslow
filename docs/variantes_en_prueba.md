# Variantes en prueba y en diseño (lista viva)

Esta lista se actualiza en cada ronda. Las variantes en diseño o en curso aparecen siempre en las tablas comparativas, aunque todavía no tengan valores (petición del usuario, 8 dic 2026).

## Líneas base vigentes (15 dic 2026)

Decisión del usuario (14 dic): una línea base por rama, cada una con todos los ajustes. Las tres llevan el paquete del 10 dic (**costo del parto + exigencia en cascada del menor + costo cobrado solo sobre el umbral + subida del umbral de la madre + UMBRALES+PIB sin constante**, herencia gradual de umbrales) y el paquete de amistad y memoria del 14 dic (daño completo en el valor, valor en energía, la muerte cierra la amistad, valor negativo deja de ser amigo, registro semanal del cupo, sin olvido por desgaste, muertos fuera de la memoria, cupo solo sobre el corte del 90 %, con cupo lleno entra solo si vale más, amistad mutua en positivo). Cambio del 15 dic (usuario: "De un solo lado"): amistad de un solo lado (AMISTAD_UNILATERAL), sin cupo de amigos (CUPO_AMISTAD_ACTIVO=False) y sin la regla de amistad mutua en positivo. Reproducción asexual en todas (ReproduccionSexual=False, sin pareja). Extras en `programas/utilidades_ofat/lineas_base.json`. La configuración completa, parámetro por parámetro, está en la hoja Configuración.

- **Bianclada: 170 con ajustes de amistad** (157 + gestación real, dote apartada, metabolismo+PIB, velocidad por edad). Ronda 37: piloto 210 (igual a la línea base).
- **Monoanclada: 166 con ajustes de amistad** (k para 1 %/año de muerte en la vara). Ronda 37: piloto 209 (igual a la línea base).
- **Sin motor de muerte: 159 con ajustes de amistad** (sin sorteo; solo hambre). Se conserva como línea base de su rama aunque da unos 9 hijos por mujer. Ronda 37: piloto 208 (igual a la línea base).
- Retiradas el 14 dic: 157 (la reemplaza el 170) y 161 (la reemplaza el 166). Cerradas: 163 (la velocidad por edad ya va en el 170) y 164 (el olvido es 0 por diseño).
- Las corridas anteriores a los ajustes de amistad ya no cuentan (decisión del usuario, 14 dic).
- Cerradas antes: sin motor con constante (115, 136, 143), sorteo sin constante (141, 142), UMBRALES+PIB como complemento de la constante (150-153).

## En prueba

| Variante | Rama | Qué lleva | Pilotos |
|---|---|---|---|
| Bianclada | con motor | forma acotada, vara promedio, c para 1 %/año, b = 1, REPRO_C −6 | 116 |
| Bianclada + costo del parto + exigencia | con motor | 116 + COSTO_PARTO_REAL + EXIGENCIA_CASCADA_MENORES (con KillSwitch) | 145 |
| Monoanclada | con motor | una sola k para muerte y reproducción, en rejilla fija | 129-133, 146-149 |
| Sin motor de muerte, con sorteo | sin motor | solo hambre; sorteo de reproducción con REPRO_C | 115 |
| Sin motor, sorteo sin constante | sin motor | sorteo σ(protección − riesgo + dilución), forma log o acotada | 141, 142 |
| Sin motor, sin sorteo | sin motor | Sugarscape: edad, pareja y dote | 139 |
| Sin motor + costo del parto + exigencia | sin motor | con sorteo (143) y sin sorteo (144), con KillSwitch | 143, 144 |
| Desanclada | con motor | en observación: la log da fecundidad 15 (112); la acotada se extingue (120-122) | 112, 120-122 |

## En diseño (sin pilotos)

| Variante | Qué es |
|---|---|
| UMBRALES+PIB (antes D1) | IMPLEMENTADO (UMBRAL_CRECE_PIB = "sustituye") y adoptado en las tres líneas base el 10 dic |
| D2. "PIB" del modelo | IMPLEMENTADO (8-10 dic): pib_per_capita_S*.csv con PIB a precios constantes y corrientes, días de trabajo y productividad laboral. Reporte en _pizarra/economia_pilotos.csv, fuera de la pizarra |
| D3. Necesidades que crecen con el umbral | El consumo de los satisfactores con carga psicológica crece en proporción a lo recibido (segundo orden) |
| D4. Herencia de umbrales, retomada | Revisar la herencia de umbrales (hoy "gradual") junto con UMBRALES+PIB |

## Descartadas o archivadas

Vara cómoda (archivada 6 dic), vara suma, destete, edad máxima, Laplace, memoria viva, división entre 52, punto neutro por edad.
