# Un día en la vida de Marta (agente 57)

> **Documento histórico.** Describe el simulador del 15 de octubre de 2026, no las líneas base vigentes. La versión actual del día de un agente está en `main.tex`, sección "El día de un agente, el código y las ecuaciones".
*Narrativa del paso diario (`step`) del simulador vigente `programas/20261002_MaslowSimulacion_optimizado.py`, escenario E1 (línea base). 15 oct 2026.*

## Cómo leer este documento

**Qué es.** Un día completo de un agente adulto, contado en el orden exacto en que el código lo ejecuta, con sus encuentros con otros agentes y con los parches.

**Qué es real y qué es inventado.**

| Marca | Significa |
|---|---|
| **[código]** | Regla o constante **leída en el código** hoy (no medida en una corrida). |
| **[ejemplo]** | Número **inventado** para que la historia se pueda seguir. No es un dato de ninguna corrida. |
| **[deducido]** | Lo concluyo leyendo el código; no lo he medido. |

**Una advertencia de método.** Toda la historia usa el escenario E1: sin robo total de energía (KillSwitch apagado), recursos dispersos, inicio disperso, extracción de renovables en bloques de hasta 10 unidades.

> *Primum vivere, deinde philosophari* (primero vivir, después filosofar): el código obliga a Marta a resolver su energía antes de pensar en su seguridad, su compañía o su prestigio.

---

## 0. El escenario antes de que Marta despierte

**El mundo [código].** Una cuadrícula de 30 × 30 = 900 casillas (los bordes se unen, como un balón). Hay dos tipos de parche, 10 % de las casillas cada uno:

| Tipo | Cuántos | Qué da | Cómo se comporta |
|---|---|---|---|
| Renovable | 90 | Energía | Se repone sola, de forma logística: crece rápido cuando está medio vacío y lento cuando está casi lleno. Capacidad K ≈ 11.1 unidades (1000 ÷ 90). Siempre queda 1 unidad de "piso" que nadie puede sacar. |
| No renovable | 90 | Seguridad | Se vacía. Al llegar a 0 se rellena a su capacidad y **sube de nivel**: su costo por unidad se multiplica por (1 + γ). |

**El reloj [código].** Un paso (tick) = un día. 365 días = un año. En cada día los agentes actúan **uno por uno en orden aleatorio** (Mesa `RandomActivation`): el que le toca antes llega primero al parche. Esto importa: es una carrera.

**Visión [código].** Cada agente ve todo el mapa (el radio de visión es 30, igual al lado de la cuadrícula).

**Quién es Marta [ejemplo].** Tiene 30 años, vive el día 2,044 de la simulación. Su estado al amanecer:

| Símbolo — nombre (unidades) | Valor [ejemplo] | Su umbral personal [ejemplo] |
|---|---|---|
| E — Energía (unidades de energía) | 23.40 | 21.40 |
| S — Seguridad (unidades) | 14.00 | 17.10 |
| Soc — Social (puntos) | 15.00 | 12.80 |
| Est — Estima (puntos) | 9.00 | 8.50 |
| m — Metabolismo (energía por día) | 0.0503 | — |
| T — Energía que le da cada unidad de renovable | 2.2 | — |

**De dónde salen esos números [código].** Todo agente arranca con umbrales de 20 / 16 / 12 / 8 (energía / seguridad / social / estima). Cada día que una necesidad está satisfecha, su umbral sube ×(1 + 0.0001). Por eso los de Marta ya van en 21.4 / 17.1 / 12.8 / 8.5. El metabolismo arranca en 0.05 y crece ×(1.0001) cada vez que ella cruza un umbral hacia arriba. T es el mayor "factor tecnológico" τ de los parches no renovables de los que ha extraído, o que ha recibido por regalo o compra; arranca en 1.

**Qué le falta [ejemplo].** Marta está bien de energía (23.4 contra 21.4), pero **mal de seguridad** (14.0 contra 17.1). Hoy no es un día de crisis; es un día normal.

---

## 1. El mundo se prepara (antes de que Marta se mueva)

Antes de que actúe el primer agente, el mundo calcula dos cosas **[código]**:

1. Las **medianas** de energía, seguridad, social, estima, familiares, amigos e hijos de toda la población viva. Sirven de "vara de comparación" para las fórmulas de muerte y reproducción de hoy.
2. Cuántos agente-días vivió cada grupo (menores y adultos). Es insumo del bono de estima de más abajo.

Luego Mesa baraja a los 150 agentes vivos (cifra [ejemplo]) y los va llamando. A Marta le toca a media mañana.

---

## 2. Paso 1: Marta envejece y gasta (metabolismo)

**Regla [código].** Cada día, lo primero: edad + 1 y pago del metabolismo.

| Qué baja | Fórmula | Hoy [ejemplo] |
|---|---|---|
| Energía | − m | 23.40 → **23.3497** |
| Seguridad | − 0.08 × 10 × m | 14.00 → 13.9598 |
| Social | − 0.06 × 10 × m | 15.00 → 14.9698 |
| Estima | − 0.04 × 10 × m | 9.00 → 8.9799 |

**Por qué ×10 [código].** `ESCALA_CONSUMO_PIRAMIDE = 10`: seguridad, social y estima se gastan diez veces más rápido que antes del 6 de octubre. Así su gasto diario (0.04 / 0.03 / 0.02) se parece a la proporción de una pirámide: la base (energía) se gasta más que la cima.

> Quien no gasta no vive; quien solo gasta no dura (*Qui ne risque rien n'a rien*: quien no arriesga, no gana).

---

## 3. Paso 2: el aire está tranquilo (densidad)

**Regla [código].** Cada día el agente mide qué tan lleno está su vecindario. Si pasa de un umbral (0.25), se aplican penalizaciones por hacinamiento y baja su velocidad de movimiento (hasta un mínimo).

**Hoy [ejemplo].** El vecindario de Marta está por debajo del umbral. Nada pasa. *(Ojo: es un día tranquilo a propósito; en las corridas reales casi el 74 % de los viajes empieza con la densidad por encima del umbral, ver abajo.)*

**Qué hace de verdad la densidad [comprobado].**

| Pieza | Efecto real |
|---|---|
| Penalización de seguridad y social (`DENSITY_PENALTY_*`) | **Ninguno sobre el comportamiento.** Se escribe en el diccionario `necesidades`, y revisé todos sus usos en el código: solo lo leen los reportes. Los dos parámetros están inertes. |
| Velocidad | **Sí actúa, y mucho.** Factor = el mayor entre 0.4 y 1 − 0.6 × exceso, con exceso = (densidad − 0.25) ÷ 0.25, tope 1. |
| Rₘ/Rᵣ emergentes | Usan el exceso de densidad, pero esa vía está apagada en el lote (FIX-AE y FIX-AF activos) **[deducido]**. |

**Qué tan seguido ocurre [comprobado en 20 corridas E1 terminadas, ~1.5 millones de viajes].** La densidad al iniciar un viaje promedia 0.40–0.54 (agentes por casilla, en un radio de 3 casillas), con máximos de 1.2–1.5. **En 67–82 % de los viajes está por encima del umbral de 0.25.** Con 0.42 el factor de velocidad es ≈ 0.59; con 0.50 o más, 0.4. Un agente típico se mueve unos 6 de cada 10 días.

**Un efecto secundario [deducido].** Cuando el agente "pierde" el dado de velocidad rumbo a su destino, el código lo trata como "no actuó" y le da una oportunidad de dar un paso **al azar**. La congestión no solo lo frena: también lo desvía.

---

## 4. Paso 3: ¿qué necesita Marta hoy? (la jerarquía de Maslow)

**Regla [código].** El agente recorre sus necesidades en orden y se queda con **la primera insatisfecha**: Energía → Seguridad → Social → Estima.

Con una excepción importante, el **ahorro dirigido** [código]: si Marta tiene la seguridad baja, pero su energía **no le alcanza para pagar ni una unidad** de seguridad en la fuente más barata que conoce, entonces su necesidad activa pasa a ser *Energía*. Primero ahorra, después compra.

**La cuenta de Marta [ejemplo]:**

| Concepto | Valor |
|---|---|
| Su umbral de energía (no puede gastar por debajo de él) | 21.40 |
| Comisión fija por transacción (`disminucion`) | 0.05 |
| Unidad de seguridad más barata que conoce (parche de menor τ, o un vendedor si abarata) | 2.30 |
| **Meta de ahorro** = 21.40 + 0.05 + 2.30 | **23.75** |
| Su energía hoy | 23.35 |

23.35 < 23.75 → **la necesidad activa de Marta es Energía.** Aunque lo que de verdad le duele es la seguridad.

---

## 5. Paso 4: elegir destino, o conservar el de ayer

**Persistencia [código].** Un agente **no reelige cada día**: conserva su destino mientras siga siendo válido. Un parche renovable deja de serlo si ya no tiene al menos 1 unidad extraíble (su stock menos el piso de 1). Un agente deja de serlo si murió o ya no tiene excedente.

**Ayer [ejemplo].** Marta eligió el parche renovable P en (12, 18), que tiene 7.3 unidades. Hoy sigue válido: 7.3 − 1 = 6.3 unidades extraíbles. Lo conserva. Está a 2 casillas.

**Si no hubiera tenido destino [código], cómo habría elegido.**

1. Armar la lista de candidatos para Energía: todos los parches renovables con unidad extraíble, más cualquier agente con energía por encima de 20 (2 × `energiaminima`).
2. **Etapa 1 (barata).** Puntuar todos: beneficio ÷ costo del viaje.
3. **Etapa 2 (detallada).** Tomar los 3 mejores (`RUTAS_A_EVALUAR` = 3) y evaluar su trayecto completo, sumando lo que hay en las casillas del camino y restando el costo vectorial del viaje.
4. Quedarse con el mejor. Guardarlo como destino.

*(Para seguridad: se elige por **unidades obtenidas ÷ energía total gastada**, ver "Mañana" más abajo. Un menor de 12 años usa otra lista: ver el apéndice.)*

---

## 6. Paso 5: Marta camina hacia el parche, y se cruza con alguien

**El paso [código].** Un paso por día, en diagonal si hace falta (avanza en x e y a la vez). Con una probabilidad igual a su "factor de velocidad": 1.0 si tiene menos de 65 años y no hay hacinamiento. Después de los 65 la fórmula lo baja (con piso de 0.1), pero con f = 0.0001 la rebaja es minúscula **[deducido de la fórmula]**; ver el apéndice A.2.

**Hoy [ejemplo].** Marta está en (10, 16) y se mueve a (11, 17).

| Qué paga por moverse | Fórmula | Hoy |
|---|---|---|
| Energía | − m | 23.3497 → 23.2994 |
| Seguridad | − 0.08 × 10 × m | 13.9598 → 13.9196 |
| Social | − 0.06 × 10 × m | 14.9698 → 14.9396 |
| Estima | − 0.04 × 10 × m | 8.9799 → 8.9598 |

**Lo oportunista [código].** Al caer en cada casilla del camino, antes de seguir, el agente **intenta una sola cosa**, la primera posible de esta lista: (a) la necesidad que originó su viaje (Energía), (b) Energía, (c) Seguridad, (d) Social, (e) Estima. Lo que ocurre en (11, 17):

**(a)/(b) Energía.** No hay parche renovable en (11, 17). Falla. (Se cuenta como "intento oportunista fallido"; no es lo mismo que fallar el viaje principal.)

**(c) Seguridad.** Sí hay aquí un parche **no renovable** con 8 unidades y un costo por unidad de 2.4 energía (C₀ · τ del parche, con C₀ = 1). Marta quiere seguridad, pero puede pagar poco:

| Concepto | Valor [ejemplo] |
|---|---|
| Su presupuesto = energía − su umbral | 23.2994 − 21.40 = 1.8994 |
| Unidades que alcanza a pagar = int((1.8994 − 0.05) ÷ 2.4) | int(0.77) = **0** |

No extrae. **No puede ni con una unidad** sin bajar de su umbral. Falla (queda registrado como fallo de no renovable).

**(d) Social.** Hay otro agente en la casilla: **Luis** (41 años, agente 112, desconocido para Marta). Se dispara `interact(Luis, tipo "social")`. Una sola interacción por casilla, y la lista se corta aquí.

### 6.1 El encuentro con Luis

**Lo que dice el código para cualquier encuentro entre adultos [código]:**

1. **Factor de vínculo** (qué tanto se pueden mover cosas entre los dos): 0.2 si son padre e hijo, 0.175 si son hermanos, 0.15 si son amigos, **0.1 si no se conocen**. Marta y Luis no se conocen: factor 0.1.
2. **Social sube para los dos**, siempre: + factor × 10 = **+1.0** a cada uno.
3. **Estima**: en una interacción "social" **no cambia**. (Solo cambia si la interacción es "de estima": entre familia o amigos, +factor×10 seguro; con un desconocido, cada uno tira una moneda y gana o pierde factor×10.)
4. **Energía**: pasa del que tiene de sobra al que le falta, **sin pedir nada a cambio**:
   energía pasada = mínimo de (factor × 10, superávit del que da sobre *su umbral*, déficit del que recibe).

**Los números del encuentro [ejemplo]:**

| Concepto | Valor |
|---|---|
| Energía de Luis | 18.2 (su umbral: 20.8 → déficit 2.6) |
| Tope por vínculo = 0.1 × 10 | 1.0 |
| Superávit de Marta sobre su umbral = 23.2994 − 21.40 | 1.8994 |
| **Energía que pasa = mínimo(1.0, 1.8994, 2.6)** | **1.0** |

**Resultado:**

| Quién | Antes | Después | Qué pasó |
|---|---|---|---|
| Marta, Energía | 23.2994 | **22.2994** | Regaló 1.0 |
| Marta, Social | 14.9396 | **15.9396** | +1.0 |
| Luis, Energía | 18.2 | **19.15** | Recibió 1.0 y pagó 0.05 de "gasto de recepción" |
| Luis, Social | — | +1.0 | Igual que Marta |

**Dos efectos secundarios [código]:**

- **La tecnología viaja con el regalo.** Quien recibe adquiere el nivel tecnológico del que da, si es mayor que el suyo. Luis pasa a tener T = 2.2 (el de Marta), si el suyo era menor.
- **Se anota el contacto.** Al terminar el día, el mundo registra que Marta y Luis estuvieron activos en la misma casilla. Si se repiten lo suficiente (más que el umbral emergente, el percentil 90 de las frecuencias de contacto de la población), se volverán amigos. Una amistad sin reencuentros se olvida con el tiempo, y cada agente tiene un cupo de amigos tipo Dunbar: si se llena, sale el vínculo más frío.

> Ohne Fleiß kein Preis (sin esfuerzo no hay premio) — pero Marta acaba de regalar esfuerzo ajeno; ver "Cosas que merece la pena revisar".

---

## 7. Paso 6: Marta llega al parche y extrae

Luego de moverse, el código revisa si ya está a menos de 1.5 casillas del destino. De (11, 17) a (12, 18) hay 1.41: **llegó**.

**La extracción de renovables [código], línea base.**

1. Unidades disponibles = stock − piso = 7.3 − 1 = 6.3.
2. En la línea base el agente toma un **bloque**: hasta `energiaminima` (10) unidades enteras, o lo que haya: int(min(10, 6.3)) = **6 unidades**.
3. Cada unidad le da T = 2.2 de energía.

| Concepto | Valor [ejemplo] |
|---|---|
| Unidades extraídas | 6 |
| Energía ganada = 6 × 2.2 | **+13.2** |
| Energía de Marta | 22.2994 → **35.4994** |
| Stock del parche | 7.3 → **1.3** |

**La alternativa, el escenario E10 [deducido].** Con `RENOVABLE_POR_UNIDAD = True`, Marta calcularía cuántas unidades necesita para cubrir su déficit hasta su umbral. Como ya está por encima (22.30 > 21.40), el déficit es negativo y tomaría **1 unidad** (+2.2). Llegaría a 24.5 en lugar de 35.5. Es la diferencia entre los dos diseños.

**El cierre [código].** La extracción fue un éxito, así que el destino se suelta y el "trayecto" queda registrado como completado. Un trayecto abandonado también se registra: son los más informativos.

**¿Y la cooperación? [código].** Si hoy otro agente también extrajo del mismo parche, al final del día cada uno recibe un extra: lo que extrajo × (n − 1), sin costo y sin pasar de lo que quede en el parche. Hoy nadie más extrajo de P, así que no hay extra.

**¿Y la carrera? [código].** Como el orden es aleatorio, si otro agente hubiera llegado antes y vaciado P, Marta habría llegado a un parche sin unidad extraíble: extracción fallida, sin movimiento extra, y el código le habría hecho dar un paso al azar como respaldo.

---

## 8. Paso 7: ¿se muere Marta?

**Muerte por energía [código].** Si su energía llega a 0 o menos, muere (causa: "falta de energía"). Marta tiene 35.5. Vive.

**Muerte por azar semanal [código].** Solo si el día es múltiplo de 7. El 2,044 lo es (2,044 = 7 × 292).

La probabilidad se calcula así:

| Pieza | Qué es |
|---|---|
| Protección | Suma de 7 términos log(razón): su energía, seguridad, social, estima, familia viva, amigos y contactos con amigos, **cada uno dividido por la referencia más cómoda**: la más baja de tres medianas (la de los fundadores, la de la población de hoy y la de la generación anterior). En la línea base (`bandas_comoda`) esas tres medianas se calculan con gente de **su misma franja de edad**, suavizadas cuando la franja tiene pocos casos; en el escenario E6 se usan las medianas planas. |
| Riesgo | log(razón de sus hijos contra la referencia más alta de las tres). |
| D | riesgo − protección |
| P | 1 ÷ (1 + e^(−D)) |
| Sorteo | P ÷ 52 = probabilidad de morir esta semana |

**Hoy [ejemplo].** P = 0.26 → 0.0050 por semana. El sorteo sale 0.73. Vive.

**Casos especiales [código].** Con 100 años o más hay una "ruleta rusa" cada día (probabilidad 0.1). En el escenario E7 ("muerte solo por energía") todo esto queda apagado.

---

## 9. Paso 8: ¿tiene Marta un hijo?

**Condición [código].** Solo entre los 12 y los 55 años. Marta está dentro.

**Cálculo.** Igual de espejo que la muerte: P = 1 ÷ (1 + e^(−D)), con D = protección − riesgo + log(población viva ÷ población en edad fértil). El último término corrige que la población en edad fértil es una fracción de la viva. Luego, P ÷ 52 y un sorteo.

**Hoy [ejemplo].** P = 0.80 → 0.0154 por semana. El sorteo sale 0.47. No hay hijo hoy.

**Si hubiera ganado [código]:**

| Qué | Efecto |
|---|---|
| Nace un hijo en su misma casilla | Con 48 de energía, 36 de seguridad, 24 de social y 12 de estima (1.2 × 10 × 4 / 3 / 2 / 1) |
| Marta paga | (número de hijos + 1) × 10 de energía **y** de seguridad. Primer hijo: − 10 y − 10. |
| Marta gana | (número de hijos + 1) × 10 de social **y** de estima |
| El hijo hereda | El nivel tecnológico de Marta, si ella ya adoptó uno |

---

## 10. Paso 9: Marta cierra sus cuentas (umbrales, estima y autorrealización)

**Los umbrales suben si hubo satisfacción [código].**

| Necesidad | ¿Satisfecha? | Umbral |
|---|---|---|
| Energía: 35.50 ≥ 21.40 | Sí | 21.40 → 21.4021 |
| Seguridad: 13.92 < 17.10 | No | se queda en 17.10 |
| Social: 15.94 ≥ 12.80 | Sí | 12.80 → 12.8013 |
| Estima: 8.96 ≥ 8.50 (y también ayer) | Sí | 8.50 → 8.5009 |

**El bono de estima por cruce [código].** Si hoy Marta **cruzara hacia arriba** el umbral de energía, de seguridad o de social (de estar debajo a estar encima), ganaría estima: el promedio de agente-días entre cruces de su grupo × 0.02. Además su metabolismo m crecería ×(1.0001) por cada cruce (también por el de estima).

**Hoy [ejemplo].** Ayer terminó con energía ≥ umbral y hoy también: no hubo cruce. Ni bono, ni cambio de m.

*(Si hubiera estado por debajo y hoy la extracción la hubiera subido por encima del umbral, habría sido un cruce: más estima, y un metabolismo ligeramente mayor para siempre.)*

**Autorrealización [código].** Marta solo la alcanza si las cuatro necesidades están cubiertas. Seguridad 13.92 < 17.10: no la alcanza hoy.

**Amistades [código].** Cada día evalúa a sus 5 contactos más frecuentes. Si alguno supera el umbral emergente y no es ya amigo, se forman amistad recíproca. Hoy no.

---

## 11. Paso 10: el mundo cierra el día

Cuando el último agente terminó, el mundo hace lo suyo **[código]**:

| Orden | Qué ocurre |
|---|---|
| 1 | **Cooperación:** liquida los extras en parches con 2 o más extractores. |
| 2 | **Tecnología:** γ de hoy = unidades de no renovables extraídas hoy ÷ suma de los umbrales de seguridad de los vivos. Con γ de ayer se actualizará τ de los parches que se rellenen mañana: τ_p ← τ_p × (1 + γ). |
| 3 | **Registros:** probabilidades reales, demografía, mercado, etc. (solo escritura). |
| 4 | **Amistad:** actualiza el umbral emergente, los cupos, olvida a los amigos sin reencuentro, registra los contactos de hoy (aquí queda anotado el de Marta y Luis). |
| 5 | **Regeneración de renovables:** cada parche crece de forma logística, con tasa r₀ = 4g ÷ K y g = 1. |
| 6 | **Costos del sistema:** recalcula el costo por unidad del parche más barato, la era (el piso del nivel promedio de los 90 parches no renovables), y, si cambió la era, reinicia los precios de los vendedores. |

**El parche P de Marta [ejemplo].** Stock 1.3, K = 11.1:
crece 0.36 × 1.3 × (1 − 1.3 ÷ 11.1) = **0.41** → 1.71. Con 1.71 − 1 = 0.71 unidades extraíbles, **mañana P deja de ser un destino válido** (necesita al menos 1 extraíble). A los dos días vuelve a tener unos 2.2 y, con eso, una unidad. Así de pequeño se queda un parche después de una cosecha en bloque.

---

## 12. Balance de Marta al anochecer

| Símbolo | Amanecer | Anochecer | Movimientos del día |
|---|---|---|---|
| E — Energía | 23.40 | **35.50** | − 0.05 metabolismo, − 0.05 caminar, − 1.00 regalo a Luis, + 13.20 cosecha |
| S — Seguridad | 14.00 | 13.92 | − 0.04 metabolismo, − 0.04 caminar |
| Soc — Social | 15.00 | 15.94 | − 0.03 − 0.03 gasto, + 1.00 encuentro |
| Est — Estima | 9.00 | 8.96 | − 0.02 − 0.02 gasto |
| Umbral de energía | 21.40 | 21.4021 | sube por satisfacción |
| ¿Necesidad activa mañana? | Energía (ahorro) | **Seguridad** | su energía (35.5) ya supera la meta de ahorro (23.75) |

**Lo que cambió en el mundo por Marta:** el parche P perdió 6 unidades; Luis ganó energía, social y un nivel tecnológico; la red de contactos sumó una arista débil.

---

## 13. Mañana: Marta sale a buscar seguridad

Con 35.5 de energía, Marta ya puede ahorrar menos y gastar más. Su necesidad activa será Seguridad (le faltan 17.10 − 13.92 = 3.18, o sea **4 unidades enteras**). Su presupuesto de compra es su excedente sobre el umbral: 35.50 − 21.40 = 14.10.

**Sus dos opciones [código]:**

**A. Un parche no renovable.** Cada unidad cuesta C₀ × τ_p (más 0.05 de comisión por extracción). Puede extraer parcial: solo las unidades que su energía alcanza, hasta lo que necesita (4) o lo que hay.

**B. Comprarle a otro agente** (solo si el promedio de nivel de los parches ya es ≥ 1: la compuerta se abre cuando el mundo ya completó, en promedio, un ciclo de vaciado y relleno). Un vendedor es cualquiera que tenga seguridad por encima de su umbral. Su precio:

| Pieza | Fórmula |
|---|---|
| Recargo de demanda μ | 1 + (veces que ganó ÷ veces que lo evaluaron) |
| Costo marginal | lo que cuesta producir q unidades tomando primero las más baratas del sistema |
| Costo de oportunidad del vendedor | 0.05 + el mayor entre lo ganado en su última extracción y lo que le falta para su umbral |
| **Precio de q unidades** | **μ × (costo marginal + costo de oportunidad)** |

**El techo del comprador [código].** Marta nunca paga más de lo que le costaría sacar esas unidades ella misma desde donde está (costo de las unidades + el camino + comisiones + su propio costo de oportunidad). Si el vendedor pide más, **no hay trato**.

**La elección [código].** Se elige por **unidades obtenidas por unidad de energía total gastada**. Gana el parche o el vendedor que le dé más seguridad por cada energía. Si compra, el vendedor produce lo que entrega (transmuta en seguridad la energía que cuesta producirla, a precio de sistema) y se queda con la ganancia; su propia seguridad no baja.

---

## Apéndice A. El mismo día, visto por otros

### A.1 El día de un menor de 12 años [código]

| Aspecto | Qué cambia |
|---|---|
| Compra | **No puede comprar.** Recibe seguridad y energía como regalo. |
| Con quién busca | Una cascada: padres → hermanos → amigos → resto. Cada nivel se prueba completo antes de pasar al siguiente, y solo cuenta quien **puede ayudar ahora**. Si nadie puede, queda el respaldo de los parches. |
| Regalo de seguridad | mínimo(factor de vínculo × 10, seguridad vendible del donante, lo que le falta al menor) |
| Social y estima | Los recibe siempre, aunque tenga padre vivo |
| El donante | Gana Social **y** Estima por donar a un menor (la misma cantidad donada × factor de vínculo) |
| Reproducción | No participa (solo 12 a 55) |

### A.2 El día de un anciano [código]

A partir de los 65 años, su "factor de velocidad" es 1 − f × (días pasados de los 65 ÷ esperanza de vida de referencia), con un piso de 0.1, y cada día tira un dado contra ese factor para ver si se mueve.

**Un detalle [deducido de la fórmula].** Con f = 0.0001 (línea base) la rebaja es del orden de 0.00003: un anciano se mueve prácticamente igual que un joven. Solo con f más grande (el escenario E9, f = 0.001, sigue siendo pequeño) se notaría. El "envejecimiento motriz" existe en el código, pero con estos valores casi no actúa. Anotado para revisar.

### A.3 El día de un vendedor [código]

Cuando un comprador lo evalúa, su contador de evaluaciones sube; si es elegido, también el de victorias. Su recargo μ = 1 + victorias ÷ evaluaciones, entre 1 y 2. Cobra, transmuta el costo de producir, se queda con la diferencia, y los dos pagan 0.05 de gasto de recepción.

### A.4 El día de Luis, por su lado [código]

Luis habría hecho **el mismo orden de pasos**: gasto, necesidad activa, destino, camino. Su encuentro con Marta fue para él un regalo recibido: no gastó nada para conseguirlo, y pagó 0.05 por recibir. Si no hubiera estado en esa casilla, o Marta hubiera tenido un destino en otra dirección, el encuentro no ocurre.

---

## Apéndice B. Cosas que merece la pena revisar

Surgieron de leer el código para escribir esto. Ninguna está comprobada con datos.

| # | Qué vi | Estado | Cómo comprobarlo |
|---|---|---|---|
| 1 | **El altruismo no respeta la meta de ahorro.** Marta regaló 1.0 de energía a un desconocido estando **por debajo de su meta de ahorro** (23.75). La regla solo le exige estar por encima de su **umbral** (21.40). Un agente que "ahorra para comprar seguridad" sigue regalando. | [deducido] | Contar en `cambios_energia` las donaciones hechas por agentes cuya necesidad activa era Energía por ahorro dirigido; correr una variante donde el superávit se mida contra la meta. |
| 2 | **La densidad frena a casi todos y sus penalizaciones no hacen nada.** Dos de los parámetros (`DENSITY_PENALTY_SECURITY_MAX` y `_SOCIAL_MAX`) están inertes; la velocidad sí actúa: ~74 % de los viajes arranca por encima del umbral y el agente típico se mueve ~6 de cada 10 días. | Inertes: [comprobado] leyendo todos los usos. Velocidad: [comprobado] en 20 corridas E1. Desvío al azar: [deducido] | Ablación con `DENSITY_SPEED_REDUCTION_MAX = 1.0` (sin frenado), solo con parámetros, sin tocar código. |
| 3 | **La cooperación acelera el vaciado.** Multiplica lo extraído por n sin costo extra: en un parche popular, un día con n extractores lo vacía n veces más rápido. Es compatible con el hallazgo de colapso por agotamiento de renovables, pero **no sé cuánto contribuye**. | [deducido] | Ablación `EXTRACCION_COOPERATIVA = False` en E1: ¿se retrasa el colapso de seguridad? |
| 4 | **El envejecimiento motriz casi no actúa.** La velocidad de un anciano baja con f × (tiempo pasado de los 65 ÷ esperanza de vida); con f = 0.0001 la rebaja es del orden de 0.00003. | [deducido] de la fórmula | Medir la velocidad real (casillas por día) por franja de edad en una corrida larga. |
| 5 | **El orden aleatorio crea una carrera.** El primero en llegar se lleva el parche; los demás gastan un viaje en balde. No es un error: es una regla del mundo. Pero explica parte de los "viajes fallidos". | [código] | Ya separado en `diagnostico_cosecha` (intentos oportunistas aparte de los del viaje principal). |

*Sobre la decisión: yo recomiendo revisar primero el punto 3, porque toca directamente la explicación del colapso de la tesis. Los puntos 1 y 2 son de limpieza del modelo.*
