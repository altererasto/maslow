# Tabla OFAT del lote nuevo

OFAT (*one factor at a time*, un factor a la vez): cada escenario cambia **una sola cosa** respecto a E1. Todos, 3 edades iniciales (12, 33.5 y 55 años) por 45 semillas = 135 corridas de 10 años (3,650 días).

| Escenario | Qué es el mecanismo | Qué cambia respecto a E1 | Parámetro |
|---|---|---|---|
| E1 | Línea base: 100 personas, cuadrícula de 30 × 30. Comparación por edad suavizada, mercado de Seguridad activo, recursos dispersos, parto con dote, velocidad que baja desde los 33.5 años sin mínimo, vínculo que sale de los encuentros reales. Consumo diario 0.18 de Energía (unos 60 días sin comer hasta morir) y, en proporción 5:4:3:2, 0.144 de Seguridad, 0.108 de Social y 0.072 de Estima. Desde el 27 nov: ahorro para el parto, edades iniciales parejas y simétricas alrededor de la edad objetivo, elección de ruta en equivalentes de Energía y tecnología que gasta Seguridad (t − 1 unidades por extracción). Herencia de umbrales encendida | Nada | (ninguno) |
| E2 | KillSwitch permite tomar toda la Energía de otro, sin dejarle la que necesita para su umbral | Se enciende | `KillSwitch=True` |
| E3 | Los recursos están repartidos por la cuadrícula | Quedan concentrados en una zona | `ConcentratedResources=True` |
| E4 | Las personas iniciales están repartidas | Empiezan concentradas | `ConcentratedStart=True` |
| E5 | E3 y E4 a la vez | Recursos y personas concentrados (único escenario con dos cambios) | `ConcentratedResources=True`, `ConcentratedStart=True` |
| E6 | Cada persona se compara con las de su edad para calcular su riesgo de morir y de reproducirse | Se compara con toda la población, sin grupos de edad | `COETANEIDAD_MODO="comoda"` |
| E7 | Se muere por hambre, por probabilidad o por azar después de los 100 años | Solo se muere por hambre | `MUERTE_SOLO_ENERGIA=True` |
| E8 | Las necesidades crecen cada día que están cubiertas (factor 0.0001). El mismo factor frena la velocidad con la edad | No crecen y nadie se frena | `NeedsGrowthFactor=0` |
| E9 | Igual que E8 | Crecen 10 veces más rápido y la velocidad llega a su mínimo en unos 6 años | `NeedsGrowthFactor=0.001` |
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
| E23 | Para hacerse amigos hace falta un número de contactos que depende de la población (percentil 90) | El número es fijo | `UMBRAL_AMISTAD_TIPO="fijo"` |
| E24 | Desde los 100 años, cada día hay 10 % de probabilidad de morir (ruleta rusa) | No hay esa muerte extra | `RULETA_RUSA_ACTIVA=False` |
| E25 | La velocidad se divide entre 1.0001 cada día desde los 33.5 años (término de la juventud), la misma tasa con que crecen las necesidades. No tiene mínimo: se acerca a cero sin tocarlo | Regla anterior: baja desde los 65 años y casi nada | `VELOCIDAD_MODO="vejez"` |
| E26 | La comparación por edad es suavizada | Grupos de edad sin suavizar (línea base del lote anterior) | `COETANEIDAD_MODO="bandas_comoda"` |
| E28 | Renovables: 1,000 unidades repartidas en 90 parches, reposición máxima 1 por parche al día; T crece con la tecnología | Mitad de renovables y de reposición, con T fijo en 1 (se compara contra E17) | `RENOVABLES_FACTOR=0.5`, `TECNOLOGIA_AGENTE_FIJA=True` |
| E29 | Igual que E28 | Doble de renovables y de reposición, con T fijo en 1 (se compara contra E17) | `RENOVABLES_FACTOR=2.0`, `TECNOLOGIA_AGENTE_FIJA=True` |
| E30 | Consumo diario (metabolismo, cada paso y gasto por recepción) de 0.18 | Consumo anterior de 0.05 (hambre lenta: unos 200 días sin comer) | `disminucion=0.05` |
| E31 | Extracción cooperativa: cuando varios extraen del mismo parche el mismo día, cada uno saca de más | Cada uno saca solo lo suyo | `EXTRACCION_COOPERATIVA=False` |
| E32 | El hacinamiento frena la velocidad hasta un 40 % de la normal | No la frena (E11 apaga, por separado, la resta de Seguridad y Social) | `DENSITY_SPEED_REDUCTION_MAX=1.0` |
| E33 | El hijo nace con los umbrales que tiene en ese momento el progenitor (Energía, Seguridad, Social y Estima), sin variación | Umbrales fijos al nacer (2 × 10 × 1, 0.8, 0.6, 0.4), la regla anterior | `HERENCIA_UMBRALES=False` |
| E34 | Una amistad se pierde si los dos amigos se ven menos que el 10 % de las parejas que menos se ven (percentil 10 de la población del momento) | Se pierde tras 365 días sin reencontrarse (plazo fijo, sin compararse con nadie) | `AMISTAD_OLVIDO_TIPO="fijo"` |
| E35 | Límite de amigos (Dunbar): la población se parte en 10 grupos por número de contactos y el límite de cada quien es el promedio de amigos de su grupo; quien lo rebasa pierde al amigo que menos ve, uno cada 7 días | Sin límite: las amistades solo se pierden por olvido | `CUPO_AMISTAD_ACTIVO=False` |

**Interruptores que existen pero no son escenario:** `VINCULO_MODO` (emergente en la base, parentesco o ninguno), `VELOCIDAD_EDAD_INICIO` (edad en que empieza a bajar la velocidad), `VELOCIDAD_PISO` (mínimo de la velocidad, 0 en la base), `VINCULO_ACTIVO` (en falso, nadie tiene vínculo: 0.1 para todos) (parentesco y amistad), `TRANSMISION_TECNOLOGIA` (canales de transmisión), `normalizacion_tipo` (no cambió nada en la prueba de 4 años). `CUPO_AMISTAD_ACTIVO` pasó a ser E35 el 27 nov.

**Decidido (26 nov):** la línea base usa `COETANEIDAD_MODO="bandas_suavizadas"`. **Interruptores nuevos de la línea base (26 nov):** `OTROS_FAMILIARES_RED=True` (abuelo, tíos, primos, nietos y sobrinos cuentan en la Estima y en el término de familia) y `MUNDO_PLANO=True` (sin bordes unidos en ninguna parte). Los dos aplican a todos los escenarios; el usuario pidió no tocar más el código, así que los interruptores se quedan pero no son escenario.

**Cuenta:** 34 escenarios × 135 = 4,590 corridas, más 30 largas de 20,000 días (E1, E7 y E17, 10 cada uno): **4,620** (comprobado con `OFAT_lanzador_1547.py --plan`). Las 42 de reproducibilidad se quitaron (26 nov, decisión del usuario). Carpeta de salida nueva: `resultados_simulacion/20_OFAT_lote_nuevo`. El número E27 queda retirado (era la regla de factores fijos de vínculo, quitada el 26 de noviembre).

**Periodo de gracia de la amistad (27 nov, decisión del usuario):** fijo en 365 días en todas las corridas (`AMISTAD_GRACIA_TICKS=365`, `AMISTAD_GRACIA_FRAC=0`). Antes era el mayor entre 90 días y el 10 % de la duración: 365 en las corridas de 10 años y 2,000 en las de 20,000 días. Durante la gracia no se aplica el límite de amigos y no se olvidan las amistades iniciales.
