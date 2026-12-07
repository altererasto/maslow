# Rama "vara cómoda": archivo para retomarla (congelada el 6 dic 2026)

**Decisión del usuario (6 dic 2026):** "dejemos varas cómoda, el estado en que se encuentra y la información que hemos discutido al respecto, todo lo necesario para continuar si fuese necesario, debe quedar debidamente guardada y registrada". No se corren más pilotos con vara cómoda salvo correcciones.

## Qué es

La **vara** es contra quién se compara a un agente en la fórmula de muerte y reproducción. Hay tres grupos: los fundadores, los vivos de su edad y la generación de los padres.

En la **vara cómoda** (`COETANEIDAD_MODO = "bandas_vecinas"`) se toma la comparación más favorable de las tres:
- la vara más baja para los satisfactores que protegen;
- la vara más alta para los riesgos.

Se adoptó en agosto de 2026 por conveniencia, porque fue la primera sin extinción a 30 años. Es menos justificable en teoría que el promedio o la suma.

## Configuraciones viables (medidas, 4 semillas, 30 años, inicio 100 agentes)

Las referencias de la primera fila vienen de tres fuentes:
- puntaje contra la curva de Siler;
- supervivencia a 15 años y crecimiento, de Gurven y Kaplan 2007;
- fecundidad, de Kaplan et al. 2000.

| Piloto | Puntaje Siler (menor = mejor) | Supervivencia a 15 | Población final | Crecimiento %/año | Fecundidad | Muerte 0-1 año |
|---|---|---|---|---|---|---|
| Referencia | 0 | 0.55-0.60 | — | ~+1 | 2.85 | 0.23 |
| 69 | 0.81 | 0.52 | 110 | +0.56 | 4.18 | 0.12 |
| 87 (69 + vara histórica de los padres) | 0.81 | — | — | — | — | — |
| 96 (69 + razón global de Energía) | **0.77** | 0.49 | 81 | −0.50 | 3.17 | 0.22 |
| 104 (69 forma acotada, REPRO_C −7.5) | 1.95 | 0.48 | 121 | +0.64 | 4.60 | 0.004 |

### Parámetros exactos del 69

Además de la base E1 del lanzador OFAT:

```json
{"ANCLAJE_DEMOGRAFICO": true, "MUERTE_PUNTO_CERO": "calibrada", "FORMULA_MENORES_BASICA": false,
 "COETANEIDAD_MODO": "bandas_vecinas", "MUERTE_PENDIENTE_B": 1.0, "MUERTE_BASE_ANUAL": 0.01, "REPRO_C": -16.0,
 "HERENCIA_UMBRALES": "gradual", "PESO_FUNDADORES": "fijo", "COHORTE_ANTERIOR_HISTORICA": false}
```

El 96 es lo mismo más `"RAZON_LOCAL_ABSOLUTA": "global"`.

## Problemas conocidos (lo que habría que corregir, no optimizar)

1. **La muerte de bebés sale del piso −6.9.** Medido: el 90 % de los bebés muertos tenía la Seguridad en el piso. Al quitar el piso (Laplace en el 93, forma acotada en el 103-105), la muerte de bebés cae a 0.4-4 %. El buen ajuste en bebés es un efecto del piso, no un mecanismo.
2. **Fecundidad alta:** 4.18 contra 2.85.
3. **Cosas que no hacen nada en esta vara:**
   - la memoria viva (86) es inerte por construcción;
   - la fórmula de menores (85) empeora;
   - la vara histórica (87) empata.

## Cómo retomarla

1. Las especificaciones de las rondas están en `resultados_simulacion/rondaN.json` (69 en la ronda 9, 84-87 en la 14, 93 y 96-97 en la 15, 100 en la 16, 103-105 en la 17).
2. Se lanza con:
   ```
   .venv_lapgrande/Scripts/python.exe resultados_simulacion/lanzar_ronda.py resultados_simulacion/rondaN.json
   ```
3. Se valida con el Analytics (`--validacion-demografica`).
4. Etiqueta de git con el código de ese momento: `rama-vara-comoda-2026-12-06`.
5. Historia completa: `changelog_maslow_v3.md`, entradas del 20261201 al 20261205 (5).
