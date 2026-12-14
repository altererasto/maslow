# Variantes en prueba y en diseño (lista viva)

Esta lista se actualiza en cada ronda. Las variantes en diseño o en curso aparecen siempre en las tablas comparativas, aunque todavía no tengan valores (petición del usuario, 8 dic 2026).

## Líneas base vigentes (10 dic 2026)

Decisión del usuario (10 dic): las tres ramas vigentes llevan por diseño el mismo paquete de mecanismos, porque son reglas del modelo y no calibración de una rama: **costo del parto + exigencia en cascada del menor + costo cobrado solo sobre el umbral + subida del umbral de la madre + UMBRALES+PIB sin constante** (la tasa del PIB per cápita sustituye a NeedsGrowthFactor). La herencia gradual de umbrales sigue en todas.

- **Bianclada: piloto 157** (distancia 0.79).
- **Sin motor de muerte: piloto 159** (sin sorteo, distancia 1.23).
- **Monoanclada: piloto 161** (k para 0.5 %/año, distancia 1.06). Propuesta: pasar al **166** (k para 1 %/año, distancia 0.89, 2.9 hijos por mujer).
- **Ronda 29 sobre el 157 (medida):** metabolismo+PIB (162) 0.80, velocidad por edad (163) 0.79 y olvido calibrado (164) 0.81 no se distinguen del 157 con 4 semillas. Propuesta: meter 163 y 164 por tener fuente. Gestación real (165) da 0.55, pero por un artefacto: los bebés nacen con dote casi cero y mueren en 2 días. Ya se apartó la dote al concebir (ronda 30): 169 = 0.82 y 170 (los cuatro + dote apartada) = 0.72. Propuesta: confirmar el 170 contra el 157 con 8 semillas más.
- **14 dic: paquete de amistad y memoria en las cinco líneas base** (daño completo, valor en energía, la muerte cierra la amistad, valor negativo deja de ser amigo, registro semanal del cupo, sin olvido por desgaste, muertos fuera de la memoria). Extras en `programas/utilidades_ofat/lineas_base.json`. Ronda 32 en curso: 175 (157), 176 (159), 177 (161), 178 (166), 179 (170), y corridas de 20,000 días 180 (170) y 181 (159). **Además (14 dic, usuario): cupo solo sobre el corte del 90 % (CUPO_SOLO_SOBRE_CORTE) en la línea base de todas las ramas vivas, con la condición de que, con el cupo lleno, la amistad nueva entre solo si vale más (CUPO_DESPLAZA_SI_VALE_MAS), que evita intercambios sin fin.** **Y amistad mutua en positivo (AMISTAD_MUTUA_POSITIVA). La ronda 33 se detuvo; la ronda 34 (188-194) lleva todos los ajustes.** La ronda 32 no lo lleva, así que la ronda 33 repite las cinco líneas base con él.
- Cerradas: sin motor con constante (115, 136, 143), sorteo sin constante (141, 142), UMBRALES+PIB como complemento de la constante (150-153).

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
