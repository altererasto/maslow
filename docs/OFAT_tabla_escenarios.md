# Tabla OFAT del lote nuevo

**Aviso (23 dic 2026): esta tabla y el lanzador están atrasados.** Describen el diseño de noviembre: 3 edades, 45 semillas y 10 años sobre una sola línea base. Lo decidido el 17 y 18 de diciembre es otro diseño: las tres ramas (sin motor de muerte, monoanclada y bianclada), 32 semillas por nivel, 30 años y edad inicial de 33.5 años. La lista de niveles vigente está en la bitácora (ANEXOS, punto C3), más los escenarios agregados después: cantidad inicial de Seguridad en los parches, información plena del mercado, precio con Fibonacci y rendimiento k!. El lanzador `OFAT_lanzador_1547.py` no tiene ninguno de estos cambios y hay que actualizarlo antes de correr.

OFAT (*one factor at a time*, un factor a la vez): cada escenario cambia **una sola cosa** respecto a E1. Todos, 3 edades iniciales (12, 33.5 y 55 años) por 45 semillas = 135 corridas de 10 años (3,650 días).

| Escenario | Qué es el mecanismo | Qué cambia respecto a E1 | Parámetro |
|---|---|---|---|
| E1 | Línea base: 100 personas, cuadrícula de 30 × 30. Comparación por edad suavizada, mercado de Seguridad activo, recursos dispersos, parto con dote, velocidad que baja desde los 33.5 años sin mínimo, vínculo que sale de los encuentros reales. Consumo diario 0.18 de Energía (unos 60 días sin comer hasta morir) y, en proporción 5:4:3:2, 0.144 de Seguridad, 0.108 de Social y 0.072 de Estima. Desde el 27 nov: ahorro para el parto, edades iniciales parejas y simétricas alrededor de la edad objetivo, elección de ruta en equivalentes de Energía y tecnología que gasta Seguridad (t − 1 unidades por extracción). Herencia de umbrales encendida. Desde el 28 nov: Social y Estima sin tope; memoria de intercambios que se desgasta al ritmo NeedsGrowthFactor; el signo de lo que se da sale de la reciprocidad; Social y Estima solo en encuentros sociales (intercambio real o extracción del mismo parche), Estima solo entre amigos; primer amigo = progenitor(es); quien regala gana Social y Estima; caminar solo gasta Energía; intercambio en la vecindad de Moore; amistad y vínculo medidos por el Social + Estima neto recibido | Nada | (ninguno) |
| E2 | KillSwitch permite tomar toda la Energía de otro, sin dejarle la que necesita para su umbral | Se enciende | `KillSwitch=True` |
| E3 | Los recursos están repartidos por la cuadrícula | Quedan concentrados en una zona | `ConcentratedResources=True` |
| E4 | Las personas iniciales están repartidas | Empiezan concentradas | `ConcentratedStart=True` |
| E5 | E3 y E4 a la vez | Recursos y personas concentrados (único escenario con dos cambios) | `ConcentratedResources=True`, `ConcentratedStart=True` |
| E6 | Cada persona se compara con las de su edad para calcular su riesgo de morir y de reproducirse | Se compara con toda la población, sin grupos de edad | `COETANEIDAD_MODO="comoda"` |
| E7 | Se muere por hambre, por probabilidad o por azar después de los 100 años | Solo se muere por hambre | `MUERTE_SOLO_ENERGIA=True` |
| E8 | Las necesidades crecen cada día que están cubiertas (factor 0.0001). El mismo factor frena la velocidad con la edad | No crecen y nadie se frena | `NeedsGrowthFactor=0` |
| E9 | Igual que E8 | Crecen 10 veces más rápido y la velocidad cae mucho más rápido (sin piso: a los 6 años de empezar a bajar ya es 0.11 de la normal) ; la memoria pierde la mitad de su peso en 1.9 años | `NeedsGrowthFactor=0.001` |
| E36 | Igual que E8 (desde el 28 nov el factor también desgasta la memoria de intercambios: la mitad del peso en 19 años) | Todo crece y se desgasta 10 veces más despacio; la memoria pierde la mitad de su peso en 190 años | `NeedsGrowthFactor=0.00001` |
| E10 | Al extraer Energía se toma un paquete de hasta 10 unidades | Se toman solo las unidades que faltan | `RENOVABLE_POR_UNIDAD=True` |
| E11 | El hacinamiento resta Seguridad y Social | No resta | `DENSIDAD_PENALIZA_SATISFACTORES=False` |
| E12 / E13 | Los fundadores empiezan con una dotación de recursos | El triple / la tercera parte | `STOCK_INICIAL_FUNDADORES=3.0 / 0.33` |
| E14 / E15 | Los nacidos durante la corrida reciben una dotación | El triple / la tercera parte | `STOCK_INICIAL_NACIDOS=3.0 / 0.33` |
| E16 | Dote: el hijo n recibe lo que tiene el progenitor ÷ (n+1) y el progenitor pierde exactamente eso; el parto nunca lo mata | Regla original: el parto cuesta 10 × número de hijo aunque no pueda pagarse (el progenitor puede morir) | `REGLA_PARTO="original"` |
| E17 | T es la Energía que una persona saca por unidad de renovable; crece al adoptar tecnología | T se queda en 1; τ sigue creciendo (queda solo el costo) | `TECNOLOGIA_AGENTE_FIJA=True` |
| E18 | τ es el factor que encarece extraer Seguridad de un parche no renovable cada vez que se vacía y se rellena | τ se queda en 1 y, con él, T (ni costo ni beneficio) | `TAU_PARCHES_FIJO=True` |
| E19 | Familiares y conocidos regalan Energía y Seguridad a menores de 12 años | No hay regalos (tampoco sus bonos) | `REGALOS_MENORES_ACTIVOS=False` |
| E20 | Quien no tiene Seguridad puede comprarla a otra persona con Energía | No hay compraventa de Seguridad (tampoco los regalos de Seguridad a menores que la buscan en otra persona) | `TRANSMUTATION_SWITCH=False` |
| E21 | El vendedor cobra más mientras más lo eligen | Desaparece ese recargo por demanda | `MERCADO_RECARGO=False` |
| E22 | Para conseguir Seguridad se elige por la Energía total gastada (precio, camino y comisión) | Se elige por distancia | `ELECCION_COSTO_TOTAL=False` |
| E24 | Desde los 100 años, cada día hay 10 % de probabilidad de morir (ruleta rusa) | No hay esa muerte extra | `RULETA_RUSA_ACTIVA=False` |
| E25 | La velocidad se divide entre 1.0001 cada día desde los 33.5 años (término de la juventud), la misma tasa con que crecen las necesidades. No tiene mínimo: se acerca a cero sin tocarlo | Regla anterior: baja desde los 65 años y casi nada | `VELOCIDAD_MODO="vejez"` |
| E26 | La comparación por edad es suavizada | Grupos de edad sin suavizar (línea base del lote anterior) | `COETANEIDAD_MODO="bandas_comoda"` |
| E28 | Renovables: 1,000 unidades repartidas en 90 parches, reposición máxima 1 por parche al día; T crece con la tecnología | Mitad de renovables y de reposición, con T fijo en 1 (se compara contra E17) | `RENOVABLES_FACTOR=0.5`, `TECNOLOGIA_AGENTE_FIJA=True` |
| E29 | Igual que E28 | Doble de renovables y de reposición, con T fijo en 1 (se compara contra E17) | `RENOVABLES_FACTOR=2.0`, `TECNOLOGIA_AGENTE_FIJA=True` |
| E30 | Consumo diario (metabolismo, cada paso y gasto por recepción) de 0.18 | Consumo anterior de 0.05 (hambre lenta: unos 200 días sin comer) | `disminucion=0.05` |
| E31 | Extracción cooperativa: cuando varios extraen del mismo parche el mismo día, cada uno saca de más | Cada uno saca solo lo suyo | `EXTRACCION_COOPERATIVA=False` |
| E32 | El hacinamiento frena la velocidad hasta un 40 % de la normal | No la frena (E11 apaga, por separado, la resta de Seguridad y Social) | `DENSITY_SPEED_REDUCTION_MAX=1.0` |
| E33 | El hijo nace con los umbrales que tiene en ese momento el progenitor (Energía, Seguridad, Social y Estima), sin variación | Umbrales fijos al nacer (2 × 10 × 1, 0.8, 0.6, 0.4), la regla anterior | `HERENCIA_UMBRALES=False` |
| E34 | Una amistad se pierde si el Social + Estima neto recibido del amigo (con el desgaste de la memoria) queda debajo del 10 % más bajo de la población del momento (percentil 10) | Se pierde tras 365 días sin reencontrarse (plazo fijo, sin compararse con nadie) | `AMISTAD_OLVIDO_TIPO="fijo"` |
| E35 | Límite de amigos (Dunbar): la población se parte en 10 grupos por el Social + Estima positivo total que ha recibido y el límite de cada quien es el promedio, en su grupo, de personas que le han dado valor positivo; quien lo rebasa pierde al amigo que menos valor le ha dado, uno cada 7 días | Sin límite: las amistades solo se pierden por olvido | `CUPO_AMISTAD_ACTIVO=False` |
| E37 | Dos personas intercambian cualquier satisfactor (Energía, Seguridad, Social, Estima), cuentan como "juntas" para la amistad y pueden ser pareja si están en la misma celda o en una de las 8 que la rodean (vecindad de Moore) | Solo la misma celda y las 4 de los lados (vecindad de von Neumann) | `VECINDAD_INTERCAMBIO="von_neumann"` |
| E38 | Igual que E37 | La misma celda y las 24 a dos pasos (Moore de alcance 2) | `VECINDAD_INTERCAMBIO="moore2"` |

**Escenarios decididos para el OFAT definitivo y todavía sin agregar al lanzador (23 dic):**

| Escenario | Línea base | Cambio | Interruptor |
|---|---|---|---|
| Rendimiento de la tecnología con k! (Kurzweil) | Cada unidad de renovable da T unidades de Energía (1, 2, 3, 4...) | Da k! unidades de Energía (1, 1, 2, 6, 24...), con k = era de la persona. Se espera un crecimiento sin freno desde la era 6 | `EXTRACCION_TECNOLOGIA_MODO="Extraccion_Paquetes_Kurzweil"` |
| Precio de la Seguridad con Fibonacci | 1 unidad de Seguridad cuesta e^τ unidades de Energía | Cuesta 1.618^τ | `BASE_ERA=1.618` |

**Interruptores que existen pero no son escenario:** `AMISTAD_MEDIDA` (28 nov: "valor" en la base = amigos por Social + Estima neto recibido; "contactos" = regla anterior por frecuencia en la ventana de 100 contactos), `VINCULO_MODO` (emergente en la base, parentesco o ninguno), `VELOCIDAD_EDAD_INICIO` (edad en que empieza a bajar la velocidad), `VELOCIDAD_PISO` (mínimo de la velocidad, 0 en la base), `VINCULO_ACTIVO` (en falso, nadie tiene vínculo: 0.1 para todos) (parentesco y amistad), `TRANSMISION_TECNOLOGIA` (canales de transmisión), `normalizacion_tipo` (no cambió nada en la prueba de 4 años). `CUPO_AMISTAD_ACTIVO` pasó a ser E35 el 27 nov.

**Decidido (26 nov):** la línea base usa `COETANEIDAD_MODO="bandas_suavizadas"`. **Interruptores nuevos de la línea base (26 nov):** `OTROS_FAMILIARES_RED=True` (abuelo, tíos, primos, nietos y sobrinos cuentan en la Estima y en el término de familia) y `MUNDO_PLANO=True` (sin bordes unidos en ninguna parte). Los dos aplican a todos los escenarios; el usuario pidió no tocar más el código, así que los interruptores se quedan pero no son escenario.

**Cuenta:** 36 escenarios × 135 = 4,860 corridas, más 30 largas de 20,000 días (E1, E7 y E17, 10 cada uno): **4,890** (28 nov: E36, E37 y E38 agregados, E23 retirado) (comprobado con `OFAT_lanzador_1547.py --plan`). Las 42 de reproducibilidad se quitaron (26 nov, decisión del usuario). Carpeta de salida nueva: `resultados_simulacion/21_OFAT_lote_nuevo` (la 20 quedó con el código anterior a la revisión de congruencia del 27 nov). El número E27 queda retirado (era la regla de factores fijos de vínculo, quitada el 26 de noviembre). El número E23 también queda retirado (28 nov, decisión del usuario: con la amistad por valor, un umbral fijo sería un número arbitrario; el interruptor `UMBRAL_AMISTAD_TIPO` sigue en el simulador).

**Periodo de gracia de la amistad (27 nov, decisión del usuario):** fijo en 365 días en todas las corridas (`AMISTAD_GRACIA_TICKS=365`, `AMISTAD_GRACIA_FRAC=0`). Antes era el mayor entre 90 días y el 10 % de la duración: 365 en las corridas de 10 años y 2,000 en las de 20,000 días. Durante la gracia no se aplica el límite de amigos y no se olvidan las amistades iniciales.

**Dotación inicial desde el 23 dic:** la línea base es de 25 unidades de cada satisfactor. Los niveles ×3 y ×1/3 de los fundadores equivalen a 75 y 8.3 unidades de cada uno. El umbral inicial de Energía es de 20, así que con ×1/3 todos empiezan por debajo de él. En los nacidos, el multiplicador solo cambia su Social y su Estima, porque su Energía y su Seguridad salen de la dote.

**Combinaciones de renovables y no renovables (definidas por el usuario, 23 dic).** Son seis, además de la línea base. Niveles confirmados por el usuario el 24 dic para renovables (×2 y ×0.5) y menos no renovables (×0.5). El ×10 de más no renovables es el que él había fijado el 23 dic.

| Combinación | `RENOVABLES_FACTOR` | `NO_RENOVABLES_FACTOR` |
|---|---|---|
| Más renovables, mismos no renovables | 2 | 1 |
| Menos renovables, mismos no renovables | 0.5 | 1 |
| Mismos renovables, más no renovables | 1 | 10 |
| Mismos renovables, menos no renovables | 1 | 0.5 |
| Más renovables, más no renovables | 2 | 10 |
| Menos renovables, menos no renovables | 0.5 | 0.5 |

Las dos últimas mueven dos factores a la vez, así que se reportan aparte de los efectos de un solo factor. Los no renovables ×1,540 no son OFAT: se presentan como caso curioso (24 dic).

**Lanzador del diseño nuevo:** `programas/utilidades_ofat/OFAT_lanzador_tres_ramas.py` (24 dic): 26 configuraciones (con la línea base) × 3 ramas × 32 semillas = 2,496 corridas de 30 años. El 26 dic salieron `nacidos_x3` y `nacidos_x033`, porque quien nace recibe solo la dote. Entra `sin_compraventa_seguridad`. Sale `vendedor_por_distancia`. `rinde_igual_precio` y `no_renovables_x1540` quedan aparte y solo corren con `--incluir_aparte`. No se lanza hasta recalibrar la bianclada y con aprobación del usuario.
