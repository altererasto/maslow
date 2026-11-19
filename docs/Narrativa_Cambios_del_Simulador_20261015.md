# Cómo llegó el simulador a ser lo que es
*Narrativa de los cambios del simulador Maslow (Python/Mesa), de noviembre de 2025 al 15 de octubre de 2026. Fuente: `changelog_maslow_v3.md`, el encabezado del `.py`, los handoffs y lo que medimos en las corridas.*

## Cómo leer este documento

| Marca | Significa |
|---|---|
| **[comprobado]** | Lo medimos en una corrida o lo verificamos leyendo el código y comparando salidas. |
| **[documentado]** | Consta en el changelog o en los comentarios del código; no lo volví a verificar hoy. |
| **[deducido]** | Lo concluyo yo; no está medido. |

Las fechas con ocho dígitos son AAAAMMDD. Los nombres tipo "FIX-AE" son etiquetas del changelog: cada vez que explico una, la desarmo en la misma frase.

> *Natura non facit saltus* (la naturaleza no da saltos): el simulador tampoco. Cada versión nació de un síntoma de la anterior.

---

## El hilo conductor, en cinco líneas

1. Primero se **copió** un modelo que ya existía en NetLogo (otro lenguaje de simulación) a Python.
2. Luego el modelo **se extinguía**: se pasaron semanas buscando por qué, y se rediseñaron la muerte y la reproducción.
3. Después la **seguridad explotó** (valores de millones): resultó ser un error de programación en el mercado, y se rediseñó el mercado.
4. Luego se añadió una **economía con eras y tecnología**: los parches se encarecen, los agentes aprenden.
5. Al final, con 20,000 días, apareció un **colapso** que se explica por el agotamiento de los parches renovables, no por la psicología de los agentes.

**La regla que se repite:** cuando algo falla, primero se mide y se anota; después se cambia. Varias veces lo que parecía el problema no lo era.

---

## Acto I. Nace el modelo en Python (nov 2025 – mar 2026)

| Fecha | Qué ocurrió | Por qué importa |
|---|---|---|
| 20251112 | Primera versión de Python con Mesa: 1,286 líneas, 45 funciones. | Es la base. |
| 20251206 | Se agrega **Kaplan-Meier** (curva de supervivencia empírica) y una amistad al estilo NetLogo. | Primera forma de morir "por edad". |
| 20251217 | Menú y diseño experimental (edad objetivo, desigualdad, variable independiente). | Deja de ser un programa para ser una herramienta de experimentos. |
| 20251218 | Densidad poblacional: cinco parámetros `DENSITY_*`. | Hacinamiento frena el movimiento. |
| 20260112 | **Motor de búsqueda "al estilo NetLogo"**: el agente identifica su necesidad activa, evalúa destinos, elige y camina. Ese mismo día, **extinción masiva**. | Aparece el patrón que se repetirá meses: el modelo se muere. |
| 20260117 – 22 | Muerte y reproducción rediseñadas: diferencia bruta y logística, presión acumulada, revisión cada 7 días. | Primer intento de que la demografía salga de las necesidades. |
| 20260127 – 29 | Una arquitectura "en cascada" (cada necesidad se resuelve en pasos jerárquicos) dura dos días y se **poda**. Nacen **Rₘ y Rᵣ** (riesgo de morir y de reproducirse, que emergen de varios factores). | Se abandona el diseño rígido por uno emergente. |
| 20260201 – 17 | Se estabilizan Rₘ y Rᵣ; se añade protección por red familiar; amistades iniciales entre adultos sin hijos; tabla en vivo. | La red social empieza a proteger. |
| 20260315 – 17 | Infraestructura para correr en la nube (GCP). | Primeros lotes grandes. |

**Lo que no sé [documentado]:** gran parte de este acto está reconstruido por comparación de archivos (`[diff]`), no por comentarios del autor. El *qué* es sólido; el *porqué* en varios casos es inferencia.

---

## Acto II. Julio: pulir, optimizar y arreglar la amistad (jul 2026)

**Optimizaciones (6 – 11 jul).** Doce optimizaciones de velocidad (OPT-1 a OPT-12) y varios arreglos de errores (BUG-FIX 1 a 3, B y C). Las optimizaciones de frecuencia de cálculo se **revirtieron** después (OPT-1, 6 y 8): el simulador volvió a calcular densidad cada día y Rₘ/Rᵣ cada 7. Se agregó el tope de días `MAX_TICKS`.

**Amistad y contactos (16 – 19 jul).** Una larga serie de arreglos (FIX-A a FIX-U) cuya historia corta es: los agentes casi nunca hacían amigos.

| Cambio | En una frase |
|---|---|
| El contacto exige **actividad** conjunta (FIX-K) | Estar en la misma casilla sin hacer nada no cuenta. |
| Se cuenta **por episodio** de encuentro (FIX-L) | Un solo compañero ya no llena la memoria de contactos con 100 copias de sí mismo. |
| Umbral de amistad **emergente por percentil** (FIX-M) | "Amigo" significa pasar el percentil 90 de frecuencia de contacto de la población. |
| Olvido y **cupo tipo Dunbar** (FIX-P, Q, R) | La amistad sin reencuentros se disuelve; hay un máximo de amigos. |
| **Persistencia de destino** (FIX-T) | Un agente no reelige cada día: conserva su destino mientras valga. |
| Transmutación condicionada (FIX-U) | Primer intento de que los agentes se vendan seguridad entre sí. |

**El archivo del 29 de julio** (`20260729_MaslowSimulacion_optimizado.py`, 9,289 líneas) es el que más tarde produce las **180 simulaciones de agosto**.

---

## Acto III. La extinción y las fórmulas de vida y muerte (30 jul – 17 ago)

### 3.1 Primera tanda (30 jul) [documentado]

Se apagó la **protección contra la muerte** (FIX-Y), se hizo el movimiento **diagonal**, el costo de moverse se extendió a seguridad, social y estima, y la distancia pasó a **Chebyshev** (el máximo entre |dx| y |dy|, coherente con moverse en diagonal). El piloto pasó sus tres criterios, **pero la población se extinguió en el día 1,892**. Eso abrió la investigación más larga del proyecto.

### 3.2 Investigar sin cambiar (30 jul – 5 ago)

El método fue: **instrumentar primero**. Se agregaron registros sin tocar el comportamiento, y se hizo un diseño 2×2 para separar causas.

| Hallazgo | Qué se hizo |
|---|---|
| El disparo de la muerte y la reproducción se acumulaba semana a semana | FIX-AC: tres modos de disparo probabilístico. Luego un cuarto, **"directa"** (11 ago), que es el que rige hoy. |
| La reproducción tenía "embudo": ganaban el sorteo pero casi nadie nacía | FIX-AD: solo entra al sorteo quien tiene **12–55 años**. |
| La muerte por ranking (cuantiles) era relativa: siempre moría alguien, estuviera bien o mal | FIX-AE (3–4 ago): **mortalidad logística** contra una población de referencia. La fórmula se recuperó leyendo el archivo original de enero. |
| **91 % de las muertes ocurrían entre 5 y 18 años [comprobado]**; el 99.7 % de quienes morían a los 12–18 ya habían tenido un hijo | Se descubrió que el ranking de reproducción producía padres de 12 años. |
| Dos intentos de arreglar el sesgo de edad | **Probados y revertidos** (el primero mejoró los 12–18 años pero trasladó el problema a la franja de 5–12). |
| Reproducción con el mismo mecanismo | FIX-AF (5 ago): **reproducción logística**, espejo de la muerte. La primera corrida larga creció sin freno (más de 2,115 agentes) y se detuvo a mano. |

### 3.3 Afinar el equilibrio (10 – 17 ago)

| Fecha | Cambio | En una frase |
|---|---|---|
| 20260810 | Git real; bug de desbordamiento; ablación de la extinción a los 688 días | El precio de venta crecía sin tope hasta reventar el número decimal. |
| 20260810 | Renovables con **paquetes** (ley de rendimientos acelerados de Kurzweil) | Pagar k de energía para recibir hasta k! unidades. Se cita en la tesis. |
| 20260811 | Modo **"directa"**; simetría: P(reproducir) ≈ 1 − P(morir) | Primera reproducción real y sostenida de toda la investigación. |
| 20260812 | Corrección por "dilución de edad" en log-momios; **Social y Estima se desacoplan** de la transferencia de energía | Hallazgo: Social casi nunca es la necesidad activa. |
| 20260807 – 08 | **Seguridad entre agentes** (FIX-U/d) corregida y verificada contra el NetLogo original | El vecino recibía energía pero **nunca** se le acreditaba la seguridad que daba. |
| 20260813 | **Cascada para menores de 12**: padres → hermanos → amigos → resto; bono de Social y Estima al donante; seguridad regalada | El menor no compra: recibe. |
| 20260814 | Se corrige **FIX-T2**: el destino se soltaba con cualquier paso | La corrección de julio no funcionaba como se creía. |
| 20260815 – 16 | **Coetaneidad**: cada agente se compara con una referencia (la semilla, la población viva, la generación de sus padres); gana la "más cómoda" | Mejora dramática y consistente; primera corrida que **no se extingue** en 30,000 días. |
| 20260815 | Bug: el vector de edades iniciales se compartía entre semillas en un mismo proceso | Lección aún vigente: cada semilla en su propio proceso. |
| 20260817 | Siete configuraciones de "bandas de edad" probadas; **`bandas_comoda`** queda como línea base. Unificación de los factores de vínculo; registro `trayectos_ACUMULADO`; ponderación jerárquica | Cierre de la etapa de demografía. |

**Qué quedó en pie [documentado]:** una mortalidad y una reproducción logísticas, con referencias por franja de edad, que permiten poblaciones que no se extinguen por diseño.

**19 de agosto: las 180 simulaciones del OFAT** (un factor a la vez) con el código congelado del 29 de julio.

---

## Acto IV. La seguridad explota y se rediseña el mercado (2 – 9 oct)

### 4.1 El síntoma (2 oct)

En **118 de las 180 corridas** la seguridad promedio final superó un millón (máximo 5.8 × 10¹¹) **[comprobado]**.

**Control [comprobado].** Misma semilla, con la transmutación apagada: la seguridad promedio bajó de 2.59 × 10¹⁰ a 21.7; el Gini (desigualdad) de 0.98 a 0.37; la población casi no cambió (58 → 59). Conclusión: **los parches no eran la causa; era el mercado entre agentes.**

### 4.2 La causa: cuatro errores de programación (leídos en el código)

1. Seguridad = energía **×** precio, cuando el precio es energía **por** unidad: un precio más alto daba *más* seguridad.
2. El vendedor perdía menos de lo que el comprador recibía: se creaba seguridad de la nada.
3. El precio subía hasta ×1.5 en cada venta ganada (tope 10¹²).
4. El piso del precio estaba invertido.

Un quinto, del 4 oct: la cantidad que se pagaba usaba el tope de la *donación de energía*, de modo que un vendedor sin déficit nunca cobraba. Con ese arreglo a medias hubo **cero** compras entre agentes.

### 4.3 El mercado nuevo, paso a paso

| Fecha | Decisión (con el usuario) |
|---|---|
| 4 oct | **Comprador** (paga energía) y **vendedor** (entrega seguridad). Precio *p* = energía por unidad. Antes llamábamos "guardaespaldas" al vendedor que dedicaba parte de su día a dar seguridad. |
| 4 oct | **Seguridad vendible** = la que excede el umbral personal. Un solo criterio de excedente en vez de tres. |
| 4 oct | **Unidades enteras**; piso del precio; presupuesto de compra = **excedente sobre el umbral** (probado: pagar con *toda* la energía llevaba a la extinción: muertes por falta de energía 27 → 71). |
| 5 oct | **Ahorro dirigido**: si no puedes pagar ni una unidad, tu necesidad activa pasa a ser energía. El nivel 0 de los parches también cuesta. |
| 6 oct | El vendedor **produce** lo que entrega al costo del sistema y se queda con la diferencia. Se elimina el parámetro 0.5 de la fracción transmutada. |
| 6 oct | **Pirámide ×10**: seguridad, social y estima se consumen diez veces más rápido. |
| 6 oct | El **costo del sistema** pasa a ser el del parche más barato. **[comprobado]** Ventas pasaron de 4–14 a 62–122 en cuatro corridas pareadas. |
| 7 oct | **Estima por cruce de umbral** (la estima sube al cruzar hacia arriba un umbral: el logro de cubrir una necesidad); bono de 30 días. Registros de solo escritura de regalos y cruces. |
| 8 oct | Bono **adaptativo por grupo** (menores y adultos); **extracción cooperativa**; unidades enteras en renovables; **renumeración** de escenarios (E8→E6, E9→E7). |
| 9 oct | Interruptor del bono al donante: programado y **retirado el mismo día**. El diseño baja a 1,007 simulaciones. |

**Resultado [comprobado]:** seguridad promedio 24–29 (antes 10⁹), Gini 0.05–0.09, sin extinción.

**Consecuencia [documentado]:** las 180 corridas de agosto tienen mal todo lo que dependa de seguridad, Gini o transmutación. **Deben repetirse con esta versión.** Es lo que hoy se está corriendo.

---

## Acto V. Eras, tecnología y colapso (10 – 15 oct)

### 5.1 El diseño de la tecnología (10 – 11 oct)

**La idea.** Los parches no renovables se vacían y, al rellenarse, **suben de nivel**: cada unidad de seguridad cuesta más. A la vez, la sociedad aprende: cada agente tiene un nivel tecnológico que decide cuánta energía le da cada unidad de renovable.

| Pieza | Cómo funciona hoy |
|---|---|
| **τ por parche** (factor tecnológico) | Cuando un parche no renovable se rellena: τ_p ← τ_p × (1 + γ). |
| **γ** (ritmo del progreso) | unidades de no renovables extraídas hoy ÷ suma de los umbrales de seguridad de los vivos (día anterior). |
| **Costo de una unidad de seguridad** | C₀ × τ_p. |
| **T del agente** | el mayor τ que ha adoptado (extrayendo, recibiendo un regalo, comprando o heredando). |
| **Era** | piso del nivel promedio de los 90 parches no renovables. Cuenta rellenos, no costo. |
| **Renovables** | Reposición logística (r₀ = 4g ÷ K), con piso de 1 unidad. Capacidad constante. |
| **Metabolismo m** | Crece ×(1 + f) cada vez que el agente cruza un umbral hacia arriba (f = 0.0001). Moverse y el gasto diario siguen a m. |

**Mercado con piso y techo (10 – 11 oct).** El vendedor cobra al menos el **costo marginal global** (producir las q unidades más baratas del sistema); el comprador nunca paga más de lo que le costaría **extraer él mismo** desde donde está. Después se añadió un **recargo de demanda** μ = 1 + victorias ÷ evaluaciones, y un **costo de oportunidad**. Se elige por **unidades por energía total**.

**Interruptores** (cada uno con una "regresión": una corrida de control que, con todo apagado, da archivos idénticos al código anterior **[comprobado]**): `FACTOR_EMERGENTE`, `REPOSICION_LOGISTICA`, `METABOLISMO_CRECE`, `MOVIMIENTO_CRECE`, `ELECCION_COSTO_TOTAL`, `MERCADO_RECARGO`, además de `RENOVABLE_POR_UNIDAD` y `PAQUETES_RENOVABLES`.

### 5.2 Una decisión de diseño (13 oct)

La extracción de renovables **por unidad** se había propuesto como línea base. Se decidió volverla un **escenario nuevo (E10)** del OFAT y que la línea base siga siendo extraer **en bloque** (hasta 10 unidades). Esto subió el diseño de 1,277 a **1,412 simulaciones**.

### 5.3 El colapso de 20,000 días (13 – 14 oct)

**Observación [comprobado].** En corridas de 20,000 días, la seguridad promedio **se desploma** en torno al día ~8,000 (E7) o ~10,750–11,800 (E1, E8).

**Hipótesis descartada [comprobado].** La "**rueda hedónica**" (que los umbrales de los agentes crecen tanto que nunca se satisfacen). Contraste: con f = 0 (umbrales fijos, escenario E8) **también colapsa**, unos 600–800 días después que E1.

**Explicación que sí se sostiene [comprobado].** **Agotamiento de los parches renovables por acceso libre**: el stock queda en ~15 % de la capacidad, y lo que se cosecha iguala a lo que la logística repone (razón 0.95–0.98). Entre 77 y 93 % de los agentes terminan con la energía como necesidad activa.

**Un error mío que apareció aquí [comprobado].** Con el piso de 1 unidad, un parche renovable nunca llegaba a 0, así que el agente **nunca soltaba** un destino que ya no tenía unidades extraíbles. Se corrigió (`DESTINO_RENOVABLE_EXTRAIBLE`): mueve la línea base −11 % pero **no cambia el colapso**.

**Pendiente [deducido].** No sé cuánto contribuye la **extracción cooperativa** (multiplica la cosecha del parche por el número de extractores) al vaciado. Es una ablación barata.

### 5.4 La línea base vigente y el lote definitivo (14 – 15 oct)

| Qué | Dato |
|---|---|
| Línea base vigente | E1: población final 134, 128, 119, 122 (media 125.8; antes de la corrección 140.8) **[comprobado]** |
| Analizador corregido | Cuatro inconsistencias, **todas del analizador, no de las simulaciones**: mortalidad ×1.67, densidad de red 1.0, gráficas con todo el historial, archivo de parámetros ilegible. |
| Modo de diagnóstico ligero | 3 segundos sobre 4 corridas largas. |
| Puerta de verificación | Pasó con 8 corridas de línea base y 40 del piloto. |
| Lanzador | Escrito, probado con el piloto de los 10 escenarios. |
| **Lote definitivo** | **1,412 simulaciones** en cinco bloques: A principal 945, B (f) 270, C (extracción) 135, D reproducibilidad 42, E largas 20. Lanzado el 15 oct. |

**Los diez escenarios.**

| Etiqueta | Qué cambia respecto a E1 |
|---|---|
| E1 | Línea base |
| E2 | KillSwitch (robo total de energía entre agentes) |
| E3 | Recursos concentrados |
| E4 | Inicio concentrado |
| E5 | E3 + E4 |
| E6 | Coetaneidad "cómoda" plana (sin bandas) |
| E7 | Muerte solo por energía |
| E8 | f = 0 (umbrales fijos) |
| E9 | f = 0.001 |
| E10 | Extracción de renovables por unidad |

---

## Errores propios que costaron tiempo

Los dejo a la vista porque son parte de la historia, y porque cada uno enseñó una regla.

| Cuándo | Error | Regla que dejó |
|---|---|---|
| 16 ago | Dije que una matriz de corridas era "cada combinación en su propio proceso"; no era cierto. | Verificar el script real antes de describir el método. |
| 15 ago | El vector de edades se compartía entre semillas en un mismo proceso. | Cada semilla, su propio proceso. |
| 10 oct | Mi propuesta de "piso local del vendedor + techo del comprador" hacía **imposible cualquier venta** (desigualdad triangular). | Probar con números mínimos antes de proponer. |
| 14 oct | El piso de 1 unidad impedía soltar un destino vacío. | Revisar qué condiciones usa cada regla cuando se cambia una de ellas. |
| 14 oct | Dije que los agentes "acampan en parches agotados" y que el 96 % de los viajes fallaban: el contador mezclaba intentos oportunistas con viajes principales. | Separar los contadores antes de concluir. |
| 14 – 15 oct | Cuatro salidas engañosas del analizador. | Pasar el analizador sobre pruebas **antes** de cada lote grande. |
| 15 oct | Un script mío esperaba 28 archivos por corrida cuando eran 29, y trataba una advertencia como fallo. | Calibrar los criterios contra una corrida buena. |

---

## Qué sigue

| Tema | Estado |
|---|---|
| Lote de 1,412 simulaciones | **En marcha**, vigilado; se reanuda solo si se cae el lanzador. |
| Posproceso | `OFAT_posproceso.py` listo: verificación, consolidación, reproducibilidad (mismas semillas = resultados idénticos), análisis ligero por bloque. |
| Análisis estadístico | Mann-Whitney con corrección por comparaciones, 45 réplicas por celda. |
| Capítulo 5 de la tesis | Se reescribe con el lote. Falta además una sección sobre el colapso por agotamiento. |
| **Cultivo de parches** | **Pospuesto** a una extensión de la maestría. Está en la tesis como trabajo futuro y en `docs/Diseno_Cultivo_Renovables_20261014.md`. |
| Pendiente de revisar (`Narrativa_Dia_de_un_Agente`, apéndice B) | Altruismo que ignora la meta de ahorro; la densidad frena a ~74 % de los viajes aunque sus penalizaciones de seguridad y social no hacen nada; contribución de la cooperación al vaciado; envejecimiento motriz casi nulo con f = 0.0001. |

> *Ohne Fleiß kein Preis* (sin esfuerzo no hay premio), y *errare humanum est* (errar es humano): el historial muestra ambos.
