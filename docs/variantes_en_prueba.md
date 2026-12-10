# Variantes en prueba y en diseño (lista viva)

Esta lista se actualiza en cada ronda. Las variantes en diseño o en curso aparecen siempre en las tablas comparativas, aunque todavía no tengan valores (petición del usuario, 8 dic 2026).

## Líneas base vigentes (9 dic 2026)

- Bianclada: piloto 145 (116 + costo del parto + exigencia con KillSwitch); se prueba la corrección del costo en el 154.
- Monoanclada: piloto 129 (k para 0.5 %/año, distancia 0.99); con costo + exigencia en el 160-161.
- Candidatas a línea base (ronda 28): umbrales que siguen al PIB a precios constantes en lugar de NeedsGrowthFactor (157, 159, 161).
- Sin motor de muerte: sin constante de reproducción, sin sorteo (139); costo + exigencia en el 155.
- Cerradas el 9 dic: sin motor con constante (115, 136, 143) y sorteo sin constante (141, 142, equivale a sin sorteo).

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
| D1. Umbral por crecimiento económico | IMPLEMENTADO (UMBRAL_CRECE_PIB). Pilotos 150-153 (ronda 26): sustituto y complemento de la herencia gradual, en bianclada y en sin motor sin sorteo |
| D2. "PIB" del modelo | IMPLEMENTADO como indicador (8 dic): pib_per_capita_S*.csv, diario, de 365 días y tasa anual (365 días contra los 365 anteriores, desde el día 730, cambia cada día). Falta usarlo en D1 |
| D3. Necesidades que crecen con el umbral | El consumo de los satisfactores con carga psicológica crece en proporción a lo recibido (segundo orden) |
| D4. Herencia de umbrales, retomada | Revisar la herencia de umbrales (hoy "gradual") junto con D1 |

## Descartadas o archivadas

Vara cómoda (archivada 6 dic), vara suma, destete, edad máxima, Laplace, memoria viva, división entre 52, punto neutro por edad.
