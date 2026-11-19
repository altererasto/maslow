# Diseño: cultivo de parches renovables (Opción B) — borrador del 14 oct 2026

**Estado:** reglas decididas por el usuario + puntos abiertos. No hay código todavía.

## 1. Idea

Pasar de recolector a agricultor no es "más energía por unidad extraída" (eso mejora la herramienta, no el parche). Cambia la función de producción del parche: más capacidad y reposición, a cambio de inversión, trabajo y reglas de acceso. *Quien siembra debe poder cosechar; si cosecha cualquiera, nadie siembra.*

## 2. Reglas decididas

| Tema | Regla |
|---|---|
| Siembra | Acción de un agente en un parche renovable. Cuesta energía (la de la unidad que renuncia a cosechar). |
| Condición | Solo con energía de sobra (energía − umbral ≥ costo). Si no, la energía va primero; la consigue extrayendo o de otro agente. |
| Asociación | Cada parche cultivado tiene un conjunto de cultivadores (uno o varios; varios agentes pueden adoptar el mismo parche). |
| Acceso | **Solo los cultivadores** pueden cosechar un parche cultivado. |
| Costo de extraer | **Solo en los parches cultivados** (el trabajo de cosechar). En parches silvestres sigue sin costo. |
| Efecto | La capacidad K del parche sube con una logística; la reposición sube con K. |

## 3. Ecuaciones propuestas (sin constantes nuevas)

- **Capacidad:** ΔK_p = u_p · (1 − K_p ÷ K_máx,p)  (u_p = unidades sembradas ese día; K_p = capacidad del parche p; unidades de stock)
- **Techo:** K_máx,p = K₀ · T_c,p  (K₀ = capacidad natural, 11 o 12; T_c,p = tecnología T de los cultivadores del parche, energía por unidad). **Es variable:** sube cuando los cultivadores adoptan mejor tecnología.
- **Costo de sembrar:** u_p · T_i energía  (T_i = tecnología del agente i que siembra).
- **Reposición:** r₀ = 4g ÷ K fijo, así que el rendimiento máximo sostenible r₀·K ÷ 4 crece con K (cada unidad de K da ≈ 0.09 unidades por día extra).

**Relación con τ:** la T de un agente es el mayor τ de los parches no renovables que adoptó (por extracción propia, regalo, compra o herencia). Por eso T_c, y con él K_máx, depende de τ de forma indirecta.

**Corrección:** una versión previa proponía K_máx = K₀ · τ del parche, pero τ pertenece a los parches *no* renovables; por eso el techo se liga a la tecnología T de los cultivadores.

## 4. Abierto

1. **Valor del costo de extraer** en parches cultivados (propuesta a explorar: que baje al subir K, porque el trabajo por unidad cae).
2. **Salida de cultivadores:** ¿quien deja de cultivar pierde el acceso?
3. **Reparto de la cosecha** entre varios cultivadores: hoy el primero en llegar se lleva lo extraíble.
4. **Alcance de T:** con T medio de 1.4–2.3 en 20,000 días, K_máx sería de 15 a 25; ¿suficiente para desplazar el colapso?

## 5. Cómo se mediría

- Interruptor `CULTIVO_RENOVABLES` (apagado por defecto) y escenario nuevo del OFAT (E11, +135 simulaciones).
- Población y seguridad media a 20,000 días con y sin cultivo; día del colapso.
- Fracción de parches cultivados, K medio, stock medio, cosecha por día y 'agentes buscando energía'.
