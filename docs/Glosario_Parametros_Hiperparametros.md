# Glosario de parámetros, hiperparámetros y variables — Simulador Maslow ABM

**Primer borrador — 6 sep 2026.** Cubre `DEFAULT_PARAMS` completo (`programas/20260729_MaslowSimulacion_optimizado.py`, líneas 637-1081) más los "hiperparámetros escondidos" (constantes fijas dentro de funciones, no expuestas como parámetro) que han salido en la investigación de esta sesión. No es exhaustivo para variables de estado (hay decenas por agente) — esas se listan solo como ejemplo en la categoría 4.

## Cómo usar este glosario

- **Parámetro**: algo que decides antes de correr la simulación, para definir *qué experimento* estás corriendo (ej. cuántos agentes, si hay recursos concentrados). Cambiarlo cambia la pregunta que estás haciendo.
- **Hiperparámetro**: algo que decides antes de correr, pero que ajusta *cómo funciona por dentro* un mecanismo (ej. qué tan rápido crecen los umbrales de satisfacción). Cambiarlo no cambia la pregunta, cambia la respuesta que da el mismo mecanismo.
- La frontera entre ambos no siempre es nítida — algunos parámetros de diseño (los interruptores FIX-*) funcionan casi como hiperparámetros de "qué mecanismo usar", y se marcan como tal.

---

## 1. Parámetros experimentales (definen el escenario)

| Nombre | Default | Qué define |
|---|---|---|
| `N_AGENTS` | 100 | Población fundadora inicial |
| `GridSize` | 30 | Tamaño del mundo (30×30 celdas) |
| `RecursosNoRenovables` | 1000 | Recursos totales no renovables al inicio |
| `NO_RENOVABLES_FACTOR` | 1.0 | Multiplica solo el total de no renovables (lo que tiene cada parche al inicio y en cada relleno). `RecursosNoRenovables` no sirve para variarlos por separado porque fija también el total de renovables. Factor del OFAT desde el 23 dic |
| `MAX_TICKS` / `LIMIT_BY_MAX_TICKS` | 3000 / True | Límite de duración de la corrida |
| `edad_objetivo` (arg. de función, no en el dict) | 40.0 | Edad promedio inicial de la población |
| `KillSwitch` | True | Robo de energía entre agentes activado/desactivado |
| `ConcentratedStart` | False | Agentes concentrados o dispersos al iniciar |
| `ConcentratedResources` | False | Recursos concentrados o dispersos en el mapa |
| `normalizacion_tipo` (arg. de función) | "promedios" | Cómo se normalizan los factores: promedios / máximos / percentiles |
| `HAZARD_DISPARO_MODO` | "directa" | Cómo se sortea el evento de muerte/reproducción (4 modos, ver comentario en código) |
| `COETANEIDAD_MODO` | "bandas_comoda" | Cómo se combinan las 3 referencias (semilla/cohorte-anterior/población-actual) — 8 modos probados |
| `FIX_AE_MORTALIDAD_LOGISTICA` | False | Muerte por logística sobre razones (True) vs. ranking por cuantiles (False) |
| `FIX_AF_REPRODUCCION_LOGISTICA` | False | Igual que AE, para reproducción |
| `FIX_AD_REPRO_RESTRINGIDA_EDAD` | False | Restringir el sorteo de reproducción a agentes en edad reproductiva |
| `FIX_Y_PROTECCION_ACTIVA` | False | Protección de muerte activa (diseño experimental 2×2 de Tanda 1) |
| `COSTO_MOVIMIENTO_VECTORIAL` | True | Costo de movimiento vectorial vs. solo Energy (mismo experimento 2×2) |
| `MUERTE_SOLO_ENERGIA` | False | Si es True, un habitante solo muere al quedarse sin energía (recursos <= 0); se apagan la probabilidad semanal de muerte, la ruleta a los 100 años y la curva de supervivencia |
| `EDAD_MAXIMA_UNIFORME` | None | Si es [a, b], cada habitante sortea al nacer una edad máxima uniforme entre a y b años y muere al alcanzarla (Epstein y Axtell 1996, Sugarscape). En 30 años con [60, 100] no se activó: nadie llegó a 60 (ronda 18, piloto 114) |
| `COSTO_PARTO_REAL` | False | Con la regla dote, el excedente de Energía y de Seguridad que no va a la dote se cobra como gestación y lactancia, repartido día a día durante gestación + infertilidad posparto |
| `COSTO_PARTO_EN_UMBRAL` | False | Mientras paga el costo del parto, los umbrales de Energía y Seguridad de la madre suben en el costo diario; el cobro sin KillSwitch se hace sobre el umbral original |
| `EXIGENCIA_CASCADA_MENORES` | False | El menor de 12 años exige Energía y Seguridad a padres, luego hermanos, familiares, amigos y extraños; el donador da lo que tenga, hasta lo que le falta al menor |
| `DEPENDENCIA_INFANTIL_ANIOS` | None | Edad de destete: antes de ella el menor no usa parches del terreno, solo personas |
| `MONOANCLA_K` | None | Rama monoanclada: una sola constante k; muerte σ(D − k), reproducción σ(D_repro − k). Se explora en rejilla fija, no se calibra |
| `REPRODUCCION_SIN_SORTEO` | False | Reproducción estilo Sugarscape: cada semana tiene hijo quien tiene edad fértil, pasó la gestación y el posparto, encuentra pareja y paga la dote. Sin probabilidad ni constantes |
| `UMBRAL_CRECE_PIB` | False | UMBRALES+PIB (antes D1). True o "complemento": al crecer un umbral se suma la tasa diaria del PIB per cápita a precios constantes (solo positiva). "sustituye": esa tasa reemplaza a NeedsGrowthFactor y puede ser negativa. Precios constantes = Seguridad al precio de mercado del primer día (antes "PIB real") |
| `METABOLISMO_PISO` | True | El metabolismo nunca baja de su valor inicial (0.18), porque un cuerpo tiene un consumo mínimo. |
| `METABOLISMO_CRECE_PIB` | True | Con METABOLISMO_CRECE, el metabolismo cambia ×(1 + r) cuando la regla de crecimiento cambia el umbral de Energía (los regalos no lo mueven), con r la tasa diaria del PIB per cápita a precios constantes (positiva o negativa). Sin constante propia |
| `VELOCIDAD_TASA` | 1.0E-4 | Tasa diaria de la baja de velocidad en el modo "infancia" (antes NeedsGrowthFactor). **Constante arbitraria, sin fuente** |
| `VELOCIDAD_MODO = "marcha"` | — | La velocidad sigue la velocidad de marcha normal por edad: Bohannon y Andrews (2011), Physiotherapy 97:182-189, tabla reproducida por la guía iWalk de la Universidad de Toronto (verificada el 10 dic 2026). Promedio de hombres y mujeres, relativo al máximo de 40-49 años (1.41 m/s): 1 hasta los 45 años, 0.97 a los 54.5, 0.91 a los 64.5, 0.85 a los 74.5, 0.68 a los 89.5. Los hadza también bajan con la edad pero siguen muy activos (Sayre et al. 2020, 2023); no hay tabla por edad para ellos |
| `TASA_OLVIDO` | 1.0E-4 | Tasa diaria del desgaste de la memoria de intercambios (reciprocidad y amistad), antes NeedsGrowthFactor. Valor calibrado propuesto 4.1E-4: Roberts y Dunbar (2015), Human Nature 26:426-450, la cercanía emocional con amigos (escala 1-10) bajó 0.62 puntos por cada 9 meses desde ~5.9 (−10.7 %), y solo 48.6 % de los amigos del círculo íntimo seguía ahí a los 18 meses. Es una cota baja: en el estudio hubo contacto. Burt (2000) no se pudo leer. **14 dic 2026: 0 en todas las líneas base vivas** (decisión del usuario: dejar de verse no cuenta, cuenta el valor intercambiado). El olvido pasa a ser un resultado medido (Analytics --amistades), que se compara con Roberts y Dunbar (2015) |
| `GESTACION_REAL` | False | Sorteo = concepción. 273 días de gestación sin pagar (sube el umbral de la madre); si muere, el hijo no nace. Al parir, dote y costo se calculan sobre el umbral original y el costo se cobra en los 694 días de lactancia, decreciendo de forma exponencial |
| `GESTACION_REAL_COLA` | 0.01 | Pago del último día de lactancia ÷ pago del día del parto. **Constante arbitraria, sin fuente** |
| `GESTACION_DOTE_APARTADA` | False | Con GESTACION_REAL: la dote del hijo y el costo del parto se fijan al concebir. La dote sale de la madre ese día y se entrega al nacer; si la madre muere gestando, se pierde. Regla de diseño (11 dic 2026), no calibración: sin ella la dote se medía al parir y 1 de cada 4 bebés nacía con 0 |
| `MEMORIA_SIN_MUERTOS` | False | True: cuando alguien muere, su renglón se borra de la memoria de intercambios de todos los vivos. Sin él, los muertos se quedan para siempre: ocupan lugares entre los 5 candidatos a amigo y entran a los percentiles de amistad y olvido. Regla de diseño (12 dic 2026, decisión del usuario), no calibración |
| `VALOR_DANO_COMPLETO` | False | True: en el valor neto de la amistad se anota el monto completo de un intercambio negativo de Social o Estima, sin recortarlo al piso 0 del satisfactor de quien recibe (el satisfactor sí queda en 0). Los conteos de reciprocidad no cambian. Regla de diseño (14 dic 2026, decisión del usuario) |
| `VALOR_EN_ENERGIA` | False | True: antes de sumarse al valor neto, el Social se multiplica por 0.6 y la Estima por 0.4, la conversión a unidades de energía del 27 nov 2026 (ruta y PIB). un intercambio de Estima pesa 0.44 de uno de Social. Regla de diseño (14 dic 2026, conversión confirmada por el usuario) |
| `AMISTAD_CIERRE_POR_MUERTE` | False | True: al morir alguien, sus amistades se cierran ese día (causa examigo_muerte) y sale de la lista de amigos de los vivos; además se registra el inicio de la amistad progenitor-hijo (amigo_primero). Sin él, el muerto se quedaba en la lista, ocupaba cupo y salía después como olvido o cupo. Regla de diseño y registro (14 dic 2026) |
| `AMISTAD_SALE_VALOR_NEGATIVO` | False | True: en la revisión semanal, un amigo con valor neto menor que 0 deja de serlo (causa examigo_valor_negativo). Respeta la misma gracia que el corte del 10 % (amistades iniciales del día 0 durante el primer año). Regla de diseño (14 dic 2026) |
| `REGISTRO_CUPO_SEMANAL` | False | True: escribe cupo_semanal_S*.csv, una fila por semana con el cupo de cada decil, amigos por persona, cuántos llegaron a su cupo, pérdidas por cupo y personas con valor positivo en la memoria. Solo registro, no cambia la dinámica |
| `REGISTRO_CAUSA_FALLO_REPRO` | False | True: el embudo de reproducción (embudo_reproduccion_S*.csv) agrega una columna por causa de nacimiento fallido: dote insuficiente, sin pareja y otra. Solo registro, no cambia la dinámica. Encendido en las líneas base vigentes desde el 15 dic |
| `AHORRO_PARTO_ANTICIPADO` | False | Solo con GESTACION_REAL. True: de los 12 a los 55 años el agente ahorra Energía hasta tener (lo que tiene sobre su umbral)/(hijos + 2) ≥ energiaminima, condición para entrar al sorteo (con motor) o para reproducirse (sin motor). Al concebir aparta una dote fija de energiaminima (Seguridad: hasta energiaminima sin bajar de su umbral) y sigue ahorrando. Al parir entrega la dote, deja de ahorrar y lo que tiene sobre sus umbrales se transfiere al hijo en los INFECUNDIDAD_POSPARTO_DIAS (ritmo de GESTACION_REAL_COLA), aparte de lo que el hijo pida: cada día paga de lo que tenga sobre su umbral y lo que no alcance se acumula para los días siguientes (no se aparta). Sustituye la subida de umbral del parto y el costo del parto que se perdía. Desde el 15 dic. 16 dic: la primera dote de Seguridad es energiaminima × 4/5 (pirámide 5:4:3:2) y lo transferido en la lactancia es (satisfactor − umbral)/(hijos vivos antes del que nace + 1), supuesto de diseño (Becker) |
| `CICLO_MENSTRUAL` | False | Solo con AHORRO_PARTO_ANTICIPADO. True: la meta de ahorro (umbral de Energía + (hijos + 2) × energiaminima) se fija al empezar el ciclo y se recalcula cada CICLO_MENSTRUAL_DIAS sin concepción. No se pierde nada. Fija durante la gestación; ciclo nuevo al destete. Entra al sorteo solo con energía ≥ meta. False = sin menstruación (meta diaria). Desde el 16 dic |
| `CICLO_MENSTRUAL_DIAS` | 28 | Días del ciclo menstrual |
| `HIJOS_SOLO_VIVOS` | False | True: los hijos muertos no cuentan en el término de riesgo (y su mediana), MaxCrias, la meta de ahorro ni el divisor de la dote. El premio Social/Estima del parto cuenta todos los nacimientos. Desde el 16 dic |
| `HERENCIA_AL_MORIR` | False | True: lo que el muerto tiene sobre su último umbral (Energía, Seguridad, Social, Estima, más la dote apartada si gestaba) va en partes iguales a sus hijos vivos. Sin hijos: Energía al parche de renovables más cercano, Seguridad al de no renovables más cercano (aunque pase de su máximo), Social y Estima se pierden. Registro en herencias_S*.csv. Desde el 16 dic |
| `CONTACTOS_SIN_MUERTOS` | False | True: el muerto sale de la lista de contactos de todos los vivos. Desde el 16 dic |
| `ENERGIA_AGENTE_ESPERADA_REAL` | False | True: cuando un adulto evalúa ir con otra persona por Energía, espera lo que interact() le daría de verdad: a lo más el factor del vínculo × energiaminima, sin bajarla de su umbral ni de su meta de ahorro, hasta lo que le falta. False: espera la mitad del excedente sobre el umbral, hasta energiaminima. Desde el 16 dic |
| `CUPO_SOLO_SOBRE_CORTE` | False | True: el cupo de cada decil cuenta solo a las personas cuyo valor neto supera el corte del 90 % de la amistad (el mismo umbral con que se forma), en vez de a todas las de valor positivo. Los deciles se siguen ordenando por el valor positivo total recibido. Línea base de todas las ramas vivas desde el 14 dic 2026 |
| `CUPO_DESPLAZA_SI_VALE_MAS` | False | True: con el cupo lleno, una amistad nueva solo se forma si, para cada uno de los dos que ya está en su cupo, el nuevo vale más que su amigo de menor valor. Sin esto, quien forma la amistad la decide con su propia memoria y el otro suelta a un amigo que quizá le valía más, lo que produce intercambios sin fin. Línea base desde el 14 dic 2026 |
| `CUPO_SIN_DESPLAZAR_AL_FORMAR` | False | True: si alguno de los dos ya está en su cupo, la amistad no se forma y se prueba el siguiente candidato. Un amigo solo se pierde por cupo cuando el cupo baja (recorte semanal, uno por semana). En prueba desde el 14 dic 2026 (ronda 35), aún no es línea base |
| `AMISTAD_UNILATERAL` | False | True: cada quien tiene su propia lista de amigos. Al formar, solo quien elige agrega al otro; al disolver, solo sale de la lista de quien la disuelve; al morir alguien, sale de la lista de todos los que lo tenían. La Estima la da quien considera amigo al otro. El primer amigo (progenitor-hijo y fundadores) entra en las dos listas. El registro de relaciones guarda la dirección (source considera amigo a target). En prueba desde el 15 dic 2026 (ronda 37) |
| `AMISTAD_MUTUA_POSITIVA` | False | True: para formar una amistad, además de que el candidato pase el corte del 90 % en la memoria de quien la forma, el candidato debe tener a quien la forma con valor neto positivo en la suya. Evita formar con quien te tiene en negativo y que su revisión semanal la deshaga. Línea base desde el 14 dic 2026 |
| `TRANSMUTATION_SWITCH` | True | Permite o no que un habitante compre seguridad a otro con energía (se abre cuando el nivel promedio de los parches no renovables llega a 1) |
| `MuerteNormal` / `MuerteProb` | False / True | Mecanismo de muerte: curva Kaplan-Meier fija vs. probabilidad dinámica |
| `ReproduccionSexual` | False | Reproducción sexual (inactivo por defecto — ver §5) |
| `MaxCrias` | 0 | Límite de hijos por agente (0 = sin límite) |
| `STOCK_INICIAL_FUNDADORES` | 1.0 | Multiplicador de la dote inicial de fundadores vs. nacidos (pensado para un OFAT futuro) |

## 2. Hiperparámetros de calibración interna (ajustan cómo funciona un mecanismo)

| Nombre | Default | Mecanismo que calibra |
|---|---|---|
| `NeedsGrowthFactor` | 1.0E-4 | Qué tan rápido sube el umbral personal de satisfacción al satisfacerse (Escalada Hedónica). **Constante arbitraria.** Desde el 10 dic ya no gobierna el olvido (TASA_OLVIDO) ni la velocidad (VELOCIDAD_TASA); en las líneas base con UMBRALES+PIB "sustituye" tampoco los umbrales, y con METABOLISMO_CRECE_PIB tampoco el metabolismo |
| `UMBRAL_INTERACCIONES` | 5 | Umbral fijo de interacciones (solo si `UMBRAL_AMISTAD_TIPO="fijo"`) |
| `SocialBoost` | 20 | Impulso social por interacción |
| `disminucion` | 0.18 | Metabolismo diario de Energía de un adulto (δ_m). Desde el 22 dic ya no cobra comisión por extraer ni por recibir |
| `energiaminima` | 10 | Energía mínima base (`e_min`), define los umbrales personales iniciales |
| `prob_ruleta` | 0.1 | Probabilidad de la "ruleta rusa" de muerte ≥100 años |
| `MAX_CONTACTOS` | 100 | Tamaño del buffer de memoria de contactos (ventana móvil, ver conversación sobre "memoria") |
| `UMBRAL_AMISTAD_PERCENTIL` / `_MINIMO` | 90 / 2 | Umbral emergente para formar amistad |
| `AMISTAD_OLVIDO_PERCENTIL` / `_TICKS` | 10 / 365 | Umbral para perder una amistad |
| `CUPO_AMISTAD_DECILES` | 10 | Tramos para calcular el cupo de amigos tipo Dunbar |
| `AMISTAD_GRACIA_TICKS` / `_FRAC` | 90 / 0.10 | Periodo de gracia antes de aplicar cupo/olvido |
| `CUPO_RECORTE_POR_CICLO` | 1 | Cuántos amigos se recortan por ciclo al exceder el cupo |
| `RUTAS_A_EVALUAR` | 3 | Cuántos destinos candidatos reciben evaluación detallada |
| `UMBRAL_MUERTES_KAPLAN_MEIER` | 15 | Muertes acumuladas para pasar de "Fase Inicial" a "Fase Dinámica" en `get_esperanza_vida_efectiva` (función ya no gobierna el comportamiento activo, ver nota abajo) |
| `DENSITY_RADIUS` | 3 | Radio para calcular densidad local |
| `DENSITY_PENALTY_SECURITY_MAX` / `_SOCIAL_MAX` | 30.0 / 20.0 | **Solo para los reportes** (versión 20261015 en adelante): se escriben en el diccionario `necesidades`, que no gobierna el comportamiento. La penalización que sí actúa la fijan `DENSIDAD_PENALIZA_SATISFACTORES` y `DENSIDAD_PENALIZACION_MULT` (sección 6) |
| `density_threshold` | 0.25 | Umbral FIJO de hacinamiento (agentes por celda). **Solo se usa con `DENSIDAD_UMBRAL_DINAMICO = False`**; no se deduce del Sphere Handbook (ver la tesis) |
| `DENSITY_SPEED_REDUCTION_MAX` | 0.4 | Reducción máxima de velocidad por hacinamiento |
| **`peso_inicial` / `peso_muertes`** *(no está en `DEFAULT_PARAMS` — hardcoded en `get_esperanza_vida_efectiva`, línea ~8606)* | 0.3 / 0.7 | Mezcla entre referencia inicial y promedio histórico de muertes — el precedente de "memoria" discutido, hoy sin efecto real (función bypaseada) |
| **Factores de vínculo** *(hardcoded en `interact()` y `_evaluar_destino()`)* | ninguno=1.0×, amigos=1.5×, hermanos=1.75×, padre/hijo=2.0× | Cuánto pesa cada tipo de relación en transferencias e interacciones |
| ~~`ESCALA_CONSUMO_PIRAMIDE`~~ (κ, quitado el 21 dic) | ya no existe | Era un multiplicador de 10 sobre los coeficientes viejos 0.08, 0.06 y 0.04. Desde el 21 dic el código usa directo la proporción 5:4:3:2: por cada unidad de Energía que se gasta, se gastan 0.8 de Seguridad, 0.6 de Social y 0.4 de Estima. Leer el área de cada nivel de la pirámide como ritmo de consumo es una decisión de diseño de Edgar, no algo que diga Maslow. La oferta (parches y dotes) no se escala (decisión del 21 dic). |
| `ESCALA_RENOVABLES_POR_ERA` | 10.0 | Cuánto crecen por era (k) la capacidad y la reposición de los parches renovables: se multiplican por 10 elevado a la era; su costo no cambia |
| `EXTRACCION_COOPERATIVA` | True | Si es True, lo que cada agente extrae de un parche (renovable o no renovable) se multiplica por el número de agentes que extraen de ese parche el mismo día, sin costo adicional; se liquida al final del día y el parche pierde lo que ganan los agentes |
| `ESTIMA_DIAS_POR_CRUCE_UMBRAL` | 30.0 | Valor FIJO de días de metabolismo de estima (0.02 por día) que suma la estima al cruzar hacia arriba un umbral de energía, seguridad o social. Solo se usa si `ESTIMA_BONO_ADAPTATIVO` es False; 0 apaga la regla |
| `ESTIMA_BONO_ADAPTATIVO` | True | Si es True, el bono de cada cruce = agente-días acumulados del grupo del agente (menores de 12 años o adultos) / cruces acumulados del grupo × 0.02; mientras el grupo no tiene cruces previos se usa la cuenta de todos juntos |

## 3. Parámetros de infraestructura (no cambian el modelo, cambian cómo se ejecuta/registra)

| Nombre | Default | Qué controla |
|---|---|---|
| `DATA_COLLECTION_INTERVAL` | 50 | Cada cuántos ticks se registran datos |
| `GLOBAL_AVERAGES_INTERVAL` | 50 | Cada cuántos ticks se recalculan promedios globales |
| `PARTIAL_SAVE_INTERVAL` | 2000 | Cada cuántos ticks se guarda un respaldo parcial |
| `FLUSH_CADA_TICKS` | 1000 | Cada cuántos ticks se vuelca el buffer de I/O a disco |
| `STOP_SIGNAL_FILE` | "DETENER.txt" | Nombre del archivo señal para detener limpiamente |
| `DIAG_CONTACTOS_INTERVAL` | 0 (apagado) | Diagnóstico de contactos, solo para calibración |
| `GenerateGraphs` | False | Si se generan gráficas al terminar |

## 4. Variables de estado (cambian solas durante la corrida — ejemplos, no exhaustivo)

`age`, `recursos`, `satisfactores` (Energy/Security/Social/Esteem), `umbral_*_personal` (arrancan de una fórmula pero luego crecen con `NeedsGrowthFactor`), `episodio_activo`, `contactos_ticks`, `densidad_local`, `muertes_edad_acumuladas`, `cohortes_referencia` (se calcula una vez al inicio y se congela — ni parámetro ni variable de estado corriente, es una "foto" fija).

## 5. Vestigios / rutas inactivas por defecto (existen en el código, no gobiernan el comportamiento actual)

- `self.hermanos` (lista, nunca se llena — hermanos se detecta por `.parent` compartido)
- `EsperanzaVida`, `SDVida`, `Natalidad`: heredados de una era anterior del modelo (NetLogo), inertes mientras `MuerteProb=True`
- `UMBRAL_AMISTAD_NETLOGO`: inerte mientras `UMBRAL_AMISTAD_TIPO="percentil"` (el default)
- `get_esperanza_vida_efectiva()` completa: reemplazada por la referencia fija (`cohortes_referencia`), solo *fallback* de compatibilidad
- `ReproduccionSexual=False`, `MuerteNormal=False`: rutas alternas no usadas en el comportamiento por defecto

---

*Pendiente: revisar si faltan hiperparámetros dentro de `_evaluar_destino`, `_motor_busqueda_netlogo` y las fórmulas de FIX-AE/AF que no quedaron capturados aquí — este borrador prioriza `DEFAULT_PARAMS` porque es la lista más fácil de auditar completa.*

---

## 6. Parámetros nuevos de tecnología, mercado y extracción (código del 2 al 13 de octubre de 2026)

*Interruptores del simulador `20261002_MaslowSimulacion_optimizado.py`. Con todos en False y `TECNOLOGIA_MODO="F"` se reproduce el comportamiento anterior. Pendiente: documentar aquí también los parámetros de estima por cruce de umbral y de extracción cooperativa.*

| Parámetro | Valor por defecto | Qué hace, en palabras llanas |
|---|---|---|
| `FACTOR_EMERGENTE` | True | Activa la tecnología: cada agente tiene un nivel tecnológico T (energía que le da cada unidad de renovable) y los costos de la seguridad crecen con la extracción. |
| `TECNOLOGIA_MODO` | "tau" | "tau": cada parche no renovable tiene su propio factor τ; al rellenarse se multiplica por (1+γ), con γ = unidades extraídas ese día ÷ suma de umbrales de seguridad de los vivos. "F": un solo factor global F que crece con lo extraído (versión del 10 oct). |
| `REPOSICION_LOGISTICA` | True | Los renovables se reponen con una curva logística (crecen rápido cuando hay medio stock, despacio cuando están llenos o casi vacíos), con piso de 1 unidad. |
| `REPOSICION_RENOVABLE_G` | 1.0 | Reposición máxima sostenible por parche por día (unidades). |
| `PAQUETES_RENOVABLES` | False | Los "paquetes" k! de renovables (pagar k, recibir hasta k!) están retirados. |
| `METABOLISMO_CRECE` | True | El metabolismo de cada agente (y el consumo diario de seguridad, social y estima) cambia cuando la regla de crecimiento cambia el umbral de Energía (desde el 22 dic; antes, en cada cruce de umbral). |
| `MOVIMIENTO_CRECE` | True | El costo de moverse una casilla usa el metabolismo del propio agente. |
| `MERCADO_COSTO_LOCAL` | True | Piso del precio de venta = costo marginal de producir las q unidades (las más baratas del sistema). Techo = lo que le costaría al comprador extraerlas él mismo. |
| `ELECCION_COSTO_TOTAL` | True | Para la seguridad, el agente elige el destino con más unidades por energía total gastada (parche o vendedor). |
| `MERCADO_RECARGO` | True | El vendedor cobra μ·(costo marginal + su costo de oportunidad), con μ = 1 + victorias ÷ evaluaciones. El costo de oportunidad de un agente es 0.05 + máx(energía de su última extracción, umbral de energía − energía actual, si es positivo). |
| `RENOVABLE_POR_UNIDAD` | False | False: el agente extrae un paquete de hasta 10 unidades de renovable. True (escenario E10 del OFAT): extrae solo las unidades que cubren su déficit de energía. |

### Hacinamiento (versión `20261015_MaslowSimulacion_optimizado.py`, 15 oct 2026)

| Parámetro | Valor por defecto | Qué hace |
|---|---|---|
| `DENSIDAD_PENALIZA_SATISFACTORES` | True | Cuando la densidad local del agente supera el umbral, resta cada día de su Seguridad y su Social. Con False se reproduce el código del 2 de octubre, en el que la penalización no actuaba. Escenario E11 del OFAT |
| `DENSIDAD_PENALIZACION_MULT` | 2.0 | Penalización máxima diaria, en veces el consumo diario del agente de ese satisfactor (con m = 0.05: 0.08 de seguridad y 0.06 de social). Es la proporción del diseño de dic 2025 (30 y 20 sobre un crecimiento diario de 15 y 10). La penalización real es lineal en el exceso relativo (0 a 1) |
| `DENSIDAD_UMBRAL_DINAMICO` | True | El umbral de hacinamiento es media + 1 desviación estándar de la densidad local de TODOS los parches (900 celdas), recalculado cada día. Con False se usa `density_threshold` (0.25). Rige para la penalización y para el frenado de la velocidad |

## 7. Motor de probabilidades de muerte y reproducción (dic 2026)

*Términos que se han prestado a confusión. Fuente: `20261015_MaslowSimulacion_optimizado.py` y changelog del 2 al 5 dic 2026.*

| Término | Qué es, en palabras llanas |
|---|---|
| **D (muerte)** | Riesgo menos protección: D = término de hijos − suma de términos de protección. Más alto = más probable morir. Un agente justo en todas sus varas tiene D = 0. |
| **Vara** | Contra qué se compara un valor del agente. Hay tres grupos: fundadores (lo que tenían a la edad del agente el día 0), población viva de su edad y generación de los padres. Cada término es f(valor / vara). |
| **Combinación de varas** | Cómo se juntan las tres varas. *Cómoda*: se usa la más fácil (la menor en protección, la mayor en riesgo). *Suma*: se suman los tres términos. *Promedio*: media de los tres. *Ponderado*: cada vara pesa según cuántas personas tiene detrás. |
| **Memoria viva** (`PESO_FUNDADORES`) | En suma y promedio, la vara de fundadores pesa la fracción de fundadores entre los vivos. No actúa con la vara cómoda, porque ahí no hay pesos. |
| **Histórica** (`COHORTE_ANTERIOR_HISTORICA`) | La vara de la generación de los padres es lo que ellos tenían a la edad del agente, no sus miembros vivos de hoy. |
| **Umbral propio** (`PROTECCION_UMBRAL_PROPIO`, camino i) | Cuatro términos más: cada satisfactor contra el umbral personal del agente. Es una vara propia, no de la población. |
| **Cuidado de los padres** (`CUIDADO_PADRES`) | Un menor de 12 años usa, en los términos de umbral propio, el promedio de los de sus padres vivos. |
| **Piso** | log(max(0.001, razón)): una razón cero vale −6.9 y no −infinito. Es un parámetro escondido que decide resultados (ronda 8). |
| **Laplace** (`LAPLACE_SATISFACTORES`) | Sumar 1 arriba y abajo: (x + 1)/(vara + 1). Ya se usaba en los conteos. En los satisfactores evita el piso, pero los extremos dependen de la vara y no son fijos. |
| **Forma acotada** (`TERMINO_MODO = "acotado"`, camino ii) | (r − 1)/(r + 1), de −1 a +1, 0 en la vara. Es la misma forma algebraica de la Q de Yule, pero no es la Q de Yule: esa se aplica a una razón de momios de una tabla 2 × 2, y aquí r es valor/vara. Probada en los pilotos 75, 79-83 y 100-102. En el brazo anclado exige recalibrar REPRO_C, porque la protección de un adulto pasa de ~+10 a ~+1 (pilotos 103-105). |
| **Punto neutro** | El valor de D en el que la probabilidad vale cero (o su nivel de referencia). Sin anclaje, σ(0) = 0.5 por semana, así que hace falta algo que fije la escala. |
| **Punto neutro por edad** (`PUNTO_NEUTRO_EDAD`) | P = 2·max(0, σ(D − m) − 0.5), con m = mediana de D de los agentes de ±2 años. Colapsó (pilotos 89-91): por construcción, la mitad de cada edad siempre queda arriba de su mediana. |
| **Anclaje** (`ANCLAJE_DEMOGRAFICO`) | True: probabilidad calibrada para dar 1 %/año en D = 0 (c = 8.55) y reproducción con REPRO_C. False: σ(D) sin calibrar. |
| **División entre 52** (`DIVISION_SEMANAL_52`) | Dividir σ(D) entre 52 en el sorteo semanal. Retirada: σ(D) no trae unidad de tiempo. |
| **Abundancia local** (`ABUNDANCIA_LOCAL`, retirada) | Energía renovable de las 9 celdas cercanas / suma de umbrales de quienes las ocupan. Actuó como riesgo (pilotos 81-83). |
| **Razón global de Energía** (`RAZON_LOCAL_ABSOLUTA = "global"`) | Energía renovable del mundo / suma de umbrales de Energía de todos los vivos. Igual para todos ese día: un deterioro general sube la mortalidad de todos. Ojo: compara el inventario en pie (lo que queda en las celdas) con el umbral de reserva del agente, no lo que se regenera por día. Medido: vale ~0.37 (término −0.7 a −1.0) aunque la población come y sobrevive. |
| **Razón local absoluta** (`RAZON_LOCAL_ABSOLUTA = "propio"`) | Energía renovable de las 9 celdas cercanas / umbral de Energía del propio agente. Vale 0 si la zona alcanza justo para él, protege si sobra y suma riesgo si falta. Capta el agotamiento del entorno (lo que otros ya comieron), pero no cuenta cabezas, y por eso no repite el hacinamiento. No equivale a log(global) + log(local/global): esa suma da exactamente la abundancia local retirada. Medido (ronda 15): castiga a quien acaba de cosechar su propia celda (media −3, muchos en el piso −6.9) y llevó a la extinción en ambos brazos (97, 99). Para usarla haría falta medir el flujo que se regenera, no el inventario. |
| **Hacinamiento** (`DENSIDAD_MODO = "mismo_parche"`) | Con n agentes en la misma celda, a cada uno le falta x = 1 − 1/n de su lugar: resta Seguridad y Social y frena el paso. Entra al motor de forma indirecta, por esos dos satisfactores. |

## 8. Escasez entre eras y mercado de Seguridad (20 dic 2026)

*Términos de Edgar. Si un término nuevo genera duda, se le pregunta a él y se agrega aquí.*

| Término | Qué significa, en palabras llanas |
|---|---|
| **Era** (τ) | Número entero de cada parche no renovable. Empieza en 0. Cada unidad de Seguridad que da el parche cuesta e^τ de energía en las líneas base (10^τ en el nivel del OFAT). |
| **Era local** | La era de un parche. Sube en 1 cuando el parche se agota y se rellena al instante (`ESCASEZ_ERAS`). Es un **nivel de agotamiento**, no una época histórica: era 3 = ese parche ya se agotó 3 veces (24 dic; antecedente más cercano, Wilkinson 1973). |
| **Era global** | La parte entera del promedio de las eras de todos los parches. Cuando sube, abre el mercado de Seguridad. |
| **T** (nivel tecnológico) | Energía que da cada unidad de renovable. T = era local + 1 del parche del que la persona extrajo Seguridad; nunca baja. Usarla cobra T − 1 de Seguridad por extracción. La persona elige cada vez la T que le deja más beneficio neto (`_mejor_T`). |
| **Regla de cierre "primera"** | **Obsoleta desde el 21 dic** (decisión de Edgar). El mercado cierra cuando alguien extrae del primer parche recién rellenado. Duraba 1 o 2 días. Se conserva solo para reproducir las rondas 41 y 42. |
| **Regla de cierre "todos al abrir"** | **Obsoleta desde el 21 dic.** Cierra cuando se reactivan todos los parches que esperaban al abrir. Nunca cerró. Con fracción 0.5 ("la mitad") funcionaba, pero Edgar la rechazó por arbitraria. |
| **Regla de cierre "hasta la era global"** (`hasta_era_global`) | **La vigente** (21 dic; también el valor por omisión). Como la anterior, pero solo cuentan los parches que no van por delante de la era global. Sin números puestos a mano. Medido a 30 años (rondas 42 a 44): en 28 de 36 corridas el mercado no vuelve a cerrar tras su última apertura, porque nadie puede pagar los parches pendientes (ver "Parche pendiente"). Edgar: el traslape de periodos está bien si sigue las reglas. |
| **Parche pendiente** | Parche que se rellenó y nadie ha vuelto a extraer de él. Al abrir el mercado se apunta en la lista de pendientes; el mercado cierra cuando esa lista se vacía. |
| **Lista única de pendientes** | Corrección del 21 dic (Edgar: "la lista única hace más claro el proceso"). La lista nace cuando abre el mercado y, mientras sigue abierto, cada cambio de era global le agrega sus parches pendientes en vez de rehacerla. El mercado cierra cuando se vacía. No resuelve que nadie pueda pagar los parches. |
| **Parche adelantado** | Parche cuya era local es mayor que la era global: más caro que lo que usa la sociedad. |
| **Valor de reposición de la Seguridad** (`TECNOLOGIA_VALOR_REPOSICION`) | Al elegir su T, la persona valora la Seguridad que paga con lo que le costaría reponerla desde donde está (camino incluido), no con el peso fijo 0.8. |
| **Destino que se puede pagar** (antes `DESTINO_NR_PAGABLE`) | Corrección del 20 dic, **permanente desde el 21 dic** (ya no es interruptor: Edgar, "es una corrección y no pretendo apagarlo"): un parche no renovable elegido como destino deja de valer cuando la persona ya no puede pagar ni una unidad ahí. Antes solo se soltaba si el parche se vaciaba, y con la escasez entre eras se rellena al instante, así que nunca se soltaba. |
| **Destino válido como extracción** | Corrección permanente desde el 21 dic, en todas las ramas (antes interruptor `DESTINO_VALIDO_COMO_EXTRACCION`). Un destino guardado (parche o persona) de Energía o Seguridad vale solo si al llegar hoy la persona podría obtener algo, con las mismas cuentas que hace la extracción o el intercambio al llegar. Antes en varios casos solo se preguntaba si al parche le quedaba algo o si la persona seguía viva. |
| **Llegada fallida** | Definición de Edgar (21 dic): el intercambio no ocurrió o fue cero. Un intercambio negativo (Social o Estima que la otra persona da con signo negativo) no es fallido. Solo se registran las fallidas y su motivo, por satisfactor y tipo de destino, más el total de llegadas como denominador (`REGISTRO_LLEGADAS_FALLIDAS`, solo registro). |
| **Pasos desperdiciados** | Casillas caminadas hacia un destino que terminó en llegada fallida o que se abandonó por dejar de servir. Se registran con `REGISTRO_LLEGADAS_FALLIDAS`. |
| **Información plena e información local** (`INFORMACION_MERCADO`) | Diseño de Edgar (21 dic). Desde el 21 dic la información local es la de las líneas base 159, 166 y 170, y la plena es la prueba del OFAT (el valor por omisión del código sigue en "plena"). Plena: la persona sabe cada día, desde donde esté, si su destino sigue sirviendo. Local: desde lejos solo sabe si su destino sigue vivo; revisa si sirve cuando el destino entra en su vecindad de intercambio. No se usa la vecindad de búsqueda porque el radio de visión (`vision` = 30) cubre todo el mapa de 30 por 30. |
| **Venta solo con mercado abierto** | Corrección del 21 dic (Edgar: "La venta solo debe darse en el mercado abierto"). La venta de Seguridad, de reserva o transmutada, ocurre solo con el mercado abierto. |
| **Donación al menor** | Seguridad o Energía que un familiar (o la cascada de conocidos) le da a un menor de 12 años sin pago. Es independiente del mercado (Edgar, 21 dic): ocurre aunque el mercado esté cerrado. |
| **Herencia de la T** | La T también se adquiere por descendencia (el hijo nace con la de su progenitor), por regalo y por comercio, además de por extracción. Decisión de Edgar (21 dic): así debe ser. Ya estaba declarado en la tesis ("Extracción de renovables y nivel tecnológico"). |
| **Efecto postapocalipsis** | Término de Edgar (21 dic). Con la escasez, quien tiene más Energía le paga a quien tiene Seguridad guardada (un policía, un militar, un millonario, un *prepper*). El vendedor vende primero su reserva sobre el umbral y después transmuta. Con el tiempo, los vendedores pueden volverse guardaespaldas o señores de la guerra que protegen a cambio de un pago. |
| **Extracción por bloque y por unidad** (`RENOVABLE_POR_UNIDAD`) | Términos de Edgar (21 dic). Las dos son en unidades enteras. Extracción por bloque (False): saca hasta 10 unidades (`energiaminima`) en cada viaje, aunque le sobre. Extracción por unidad (True, líneas base desde el 21 dic): saca solo las unidades que le faltan para su meta, al menos 1 y hasta 10. La meta es la mayor entre su umbral de Energía, su ahorro para el parto y su ahorro para Seguridad. No existe la extracción fraccionaria. |
| **Ahorro para Seguridad** (ahorro dirigido) | Existe desde el 5 oct. Quien puede comprar, le falta Seguridad y no le alcanza para una unidad sigue buscando Energía hasta juntarla. Corrección del 21 dic: la meta incluye el camino al parche (costo por unidad + casillas × su paso; sin comisión desde el 22 dic) y cuenta para cuánto extraer y cuánto puede regalar. |
| **Energía** (qué representa) | Decisión mía del 23 dic: comida, grasa corporal y riqueza juntas. El modelo no las distingue. La reserva de unos 105 días de metabolismo no se compara con la comida almacenada de los hadza. Morir por falta de Energía es quedarse sin las tres. |
| **Tope por necesidad al extraer Seguridad** (`TOPE_NECESIDAD_SEGURIDAD`) | Línea base desde el 23 dic: False, sin tope en ninguna era. La persona puede extraer de un parche más unidades de Seguridad que las que le faltan para su umbral. La limitan la Energía que puede gastar, las unidades de Seguridad del parche y 10 unidades de Seguridad por extracción. No cambia las compras a otra persona. |
| **Ahorro del parto protegido** (`PROTEGER_AHORRO_PARTO`) | Línea base: False desde la tarde del 23 dic (fue True en la mañana de ese día, ronda 49). False: la persona puede gastar en Seguridad la Energía que ahorra para un parto; solo conserva su umbral de Energía. True: solo gasta en Seguridad la Energía que pasa de su meta para el parto. |
| **Destino elegido de nuevo** (`REELEGIR_DESTINO_SEGURIDAD`) | Línea base desde el 23 dic: True. Al volver a buscar Seguridad después de atender otra necesidad, la persona elige parche o vendedor de nuevo, con los precios de ese día. |
| **Tolerancia** (`TOLERANCIA_NECESIDADES`) | Línea base desde el 22 dic: 0.85, 0.70, 0.50 y 0.40 (Energía, Seguridad, Social, Estima). La persona llena una necesidad hasta su umbral y no vuelve a buscarla hasta que baja de esa fracción de él. Las cifras son de Maslow (1943, pp. 388-389), que las llama arbitrarias e ilustrativas. La regla de esperar es de este trabajo. |
| **Meta de Energía** (`META_ENERGIA_MODO`) | Cuánta Energía junta una persona antes de dejar de buscarla. `anterior` (hasta la tarde del 23 dic): la mayor entre su ahorro para el parto y el costo de 1 unidad de Seguridad más la caminata. `completa_tras_primera`, la meta extendida (diseño de Edgar, línea base desde el 23 dic): sale en cuanto puede pagar 1 unidad de Seguridad en el parche elegido, con caminata y metabolismo del camino; si no cubre su necesidad, antes de volver a salir junta la Energía para toda la Seguridad que le falta (umbral, tecnología de su próxima extracción de Energía y dote si ahorra para un parto) y su ahorro para el parto. `completa_sin_esperar` (contraste): extrae pensando en la meta completa, pero siempre sale con 1 unidad pagable. Los regalos siguen la regla `anterior`. |
| **Paso al azar** (sin interruptor) | Movimiento a una celda vecina sin destino. Desde el 23 dic solo lo da quien no busca nada o no tiene destino. Quien tiene destino y no avanza ese día por su velocidad, o llega y no obtiene nada, se queda en su lugar |
| **Previsión de Seguridad para la tecnología** (`PREVISION_SEGURIDAD_TECNOLOGIA`) | Descartada por Edgar el 23 dic, el mismo día en que se programó y probó. El interruptor sigue en el código, apagado. Quien ya cubrió su umbral de Seguridad busca, antes que lo Social, la Seguridad que cobrará su tecnología en su próxima extracción de Energía, solo si U × (k! − 1) > C × P. U: unidades de renovable de su última extracción. C: unidades de Seguridad que cobra la tecnología. P: unidades de Energía por 1 unidad de Seguridad, con el camino. En las eras 0 y 1 nunca conviene, porque k! − 1 = 0. |
| **Crecimiento sin freno de la Energía** | Medido el 23 dic en pruebas de 1,000 días. Desde la era 6, una unidad de renovable rinde más Energía (6! = 720) de la que cuesta una unidad de Seguridad (e^6 ≈ 403). Cada era abarata la siguiente y la Energía por persona llega a cientos de millones de unidades. Por eso las líneas base usan T y k! queda solo como escenario del OFAT. |
| **Edad mínima de la tolerancia** (`TOLERANCIA_EDAD_MINIMA`) | Edad en años desde la que aplica la tolerancia. Programada el 23 dic. 0 (valor por omisión): aplica a todas las edades. 12: los menores de 12 años buscan cada necesidad en cuanto bajan de su umbral, porque un niño come a diario y depende de otros. Línea base en las tres ramas desde el 23 dic, tras la ronda 51 (corridas de 10 años con y sin este cambio). |
| **Social sin cascada ni parto** (`SOCIAL_SIN_CASCADA_NI_PARTO`) | Línea base de las tres ramas desde el 24 dic. Encendido: nadie gana ni pierde Social por la Energía o la Seguridad que un menor de 12 años pide a la cascada, ni por el parto. La Estima, la memoria y las amistades no cambian. El menor sigue ganando Social cuando busca Social o Estima y cuando extrae junto a otra persona. |
| **Estima sin cascada** (`ESTIMA_SIN_CASCADA`) | Línea base de las tres ramas desde el 24 dic. Encendido, la Energía o la Seguridad que un menor de 12 años pide a la cascada no da Estima a nadie. Lo que pide una persona de 12 años o más sí da Social y Estima. El parto da Estima. |
| **Intercambio parejo** (`INTERCAMBIO_PAREJO`) | Línea base de las tres ramas desde el 24 dic. Encendido, un intercambio mueve 10 unidades del satisfactor, sin el factor de vínculo (0.1 a 0.2) ni los pesos 0.6 y 0.4. En el encuentro social son 10 unidades de Social y 10 de Estima, a favor o en contra. En Energía y Seguridad es un máximo: nadie da lo que no le sobra ni recibe más de lo que le falta. La dote de Seguridad al nacer sube de 8 a 10 unidades por progenitor. No cambian el consumo, los umbrales ni los pesos para convertir a unidades de Energía. |
| **Dotación inicial pareja** (`DOTACION_INICIAL_PAREJA`) | Línea base desde el 23 dic: 25 unidades de Energía, Seguridad, Social y Estima. Apagada, 40, 30, 20 y 10. La multiplican `STOCK_INICIAL_FUNDADORES` y `STOCK_INICIAL_NACIDOS`. Quien nace recibe 25 de Social y 25 de Estima, y su Energía y su Seguridad salen de la dote. |
| **Factor de privilegio** | Eliminado el 23 dic. Multiplicaba por 1.2 la dotación inicial de los cuatro satisfactores. |
| **Cascada** | Orden en que un menor de 12 años busca Energía y Seguridad en otras personas: padres, hermanos, otros familiares, amigos y extraños. |
| **Precio por costo más recargo** | Cómo se fija el precio de la Seguridad entre personas: lo que le cuesta producirla al vendedor, más la Energía que deja de ganar ese día, por un recargo de 1 a 2 que sube cuando lo eligen más. Responde a la demanda, pero no es un equilibrio de oferta y demanda, porque nadie calcula el cruce de las dos curvas. |
| **Umbral congelado** | Corrección del 22 dic, sin interruptor. El umbral de una necesidad cambia una sola vez cada que se cubre. Mientras la persona busca una necesidad superior no se mueve. Se habilita otra vez cuando la necesidad cae bajo su umbral por el gasto, no por el propio aumento. |
| **Extracción con paquetes de Kurzweil** (`EXTRACCION_TECNOLOGIA_MODO` = `Extraccion_Paquetes_Kurzweil`) | Solo escenario del OFAT desde la tarde del 23 dic (fue línea base del 22 al 23 dic). Cada unidad de renovable da k! de Energía (1, 1, 2, 6, 24...), con k = la era de la persona (0, 1, 2, 3, 4...) que puede pagar con Seguridad. El parche pierde las mismas unidades. La línea base es `Extraccion_Multiplicacion_T`, donde cada unidad da t (1, 2, 3, 4...). Solo opera una de las dos. |
| **Reserva de Seguridad para la tecnología** | Corrección del 21 dic, sin interruptor. Cuando la persona extrae Seguridad de un parche, saca también lo que le cobra su tecnología en la próxima extracción de Energía (desde el 22 dic: k × metabolismo × factor de edad, con k = era, en unidades enteras), y esa reserva no la vende. El contador `tecnologia_no_pagada` mide cuántas extracciones con T > 1 no pudieron pagar toda su T. Desde el 23 dic, sin tope por necesidad, esta reserva ya no interviene al extraer Seguridad de un parche. Solo interviene al vender: el vendedor conserva su umbral de Seguridad más esta reserva. |
| **Porcentaje de vivos con Seguridad > 0** | Indicador del Analytics (21 dic) contra el efecto piso: la media y el Gini no distinguen "pocos tienen algo" de "nadie tiene nada". Va con la mediana de la Seguridad entre quienes sí tienen. |
| **Gini material** | Desigualdad de Energía + Seguridad de cada vivo (no de la Seguridad sola). Con la Seguridad en cero mide, en la práctica, la Energía. Desde el 21 dic hay tres Gini diarios en `seguridad_diaria`: de Energía + Seguridad, de Energía y de Seguridad. Desde el 23 dic el Analytics los compara según la Seguridad inicial de los parches (`--gini-abundancia`). El de Seguridad se promedia solo en los días en que alguien tiene: el simulador anota 0 cuando nadie tiene, y ese 0 es ausencia, no igualdad. |
| **Episodio del mercado de Seguridad** | Lapso entre el día en que el mercado abre y el día en que cierra. Si sigue abierto al terminar la corrida, su duración es un mínimo. Abierto no significa que haya ventas: se reportan aparte. Analytics: `--mercado-aperturas NOMBRE=CARPETA` (23 dic) |
| **Tasa cruda de muerte** | Muertes por cada 1,000 personas-año (una persona-año es una persona viva durante 365 días). Depende de la mezcla de edades. Analytics: `--muertes-por-rama NOMBRE=CARPETA` (23 dic) |
| **Tasa de muerte estandarizada por edad** | La tasa que tendría cada rama si todas tuvieran la misma mezcla de edades. Es la que sirve para comparar ramas. Depende de qué corridas se comparan juntas, así que no se compara entre reportes distintos (23 dic) |
| **BASE_ERA y E16** | Base del costo por era: e en las líneas base. Referencia: Cook (1971, p. 136), energía total por persona en seis etapas históricas; se multiplica en promedio por 2.58 de una etapa a la siguiente, cerca de e. Es una analogía: Cook mide consumo de energía, no el precio de la Seguridad. Que el precio crezca multiplicándose es un supuesto. E16 (21 dic) = base de Fibonacci, φ ≈ 1.618 (la razón entre números de Fibonacci consecutivos tiende a φ). La base 1 se descartó (Edgar: la T − 1 sigue creciendo sin que crezca la capacidad de extraer). |
| **Precio pagable de la Seguridad y base de equilibrio** | Energía máxima que una persona promedio puede pagar por 1 unidad de Seguridad en la era τ: P*(τ) = [(τ + 1)·G/N − m − v] ÷ (s + τ·m·f). La base máxima que sostiene hasta la era τ es P*(τ)^(1/τ): 2.45 para 3 eras, 1.78 para 5, 1.36 para 10, 1.07 para 46. Tiende a 1, así que ninguna base constante mayor que 1 da equilibrio permanente con rendimiento T. Deducción en la tesis, sección «Equilibrio entre el precio de la Seguridad y el rendimiento de la tecnología» (24 dic) |
| **Caso curioso (no renovables ×1,540)** | Fuera del OFAT desde el 24 dic. 7,700 millones de personas que sostendría la Tierra (van den Bergh y Rietveld, 2004) ÷ 5 millones hacia 10,000 a. C. (rango de 1 a 10 millones, U.S. Census Bureau) = 1,540 |
| **Anclas de la bianclada** | Dos constantes de anclaje: la de muerte, fijada para 1 % de muerte anual en el punto neutro, y la de reproducción, calibrada para 1 % de crecimiento poblacional al año. La distancia a la literatura sirve de referencia. |
| **Momios** (*odds*, en inglés) | Los casos en que algo ocurre entre los casos en que no ocurre. Si mueren 20 de 100 personas, la probabilidad es 20 % y los momios son 20/80 = 0.25. La fórmula logística multiplica los momios, no la probabilidad, y por eso nunca pasa de 100 %. |
| **Desgaste** (en diseño, 25 dic, sin programar) | Daño que una persona acumula por los días con carencias y que se repara en parte los días en que le sobra. Carencia del día por satisfactor = (umbral propio − lo que tiene) / umbral propio, sin variante contra la banda de edad. Sobre el umbral repara, entre la tolerancia y el umbral no pasa nada, y bajo la tolerancia desgasta desde el segundo día seguido (los menores de 12 años usan los mismos porcentajes). Nunca baja de 0. Entraría en la D de la muerte y en la de la reproducción sin acotarse a ±1. Por decidir: tope de la sobra, fracción que repara y peso. |
| **Dote al nacer** (regla nueva, 25 dic, sin programar) | Energía que el progenitor entrega en el parto: lo menor entre 10 unidades y lo que tiene sobre su umbral / (hijos + 1). Con KillSwitch encendido, todo lo que tiene / (hijos + 1). «Hijos» = vivos y menores de 12 años, incluido el que nace. Hoy aparta 10 unidades fijas al concebir. |
| **Ancla contra validación** | Un ancla es un dato de la literatura que se usa para calibrar una constante (por ejemplo, 1 % de crecimiento anual). Que el modelo coincida con su ancla no prueba nada, porque se le obligó a coincidir. Una validación es un dato que no se usó para calibrar (fecundidad, intervalo entre nacimientos, supervivencia a los 15, mortalidad infantil, edades al primer y al último hijo). La desigualdad material quedó fuera desde el 21 dic, porque no hay un Gini material publicado de cazadores-recolectores que se mudan seguido. Solo esos datos ponen a prueba el modelo. |
| **Sociedad de referencia** | La población humana real con la que se comparan los resultados del modelo. Desde el 21 dic reemplaza a los lobos de Isla Royale, que no son humanos. Candidatas: Hadza, Aché, !Kung y Tsimane. Edgar eligió a los Hadza el 21 dic. Sus cifras se verificaron en Blurton Jones (2016) la noche del 21 dic. El Gini material no se usa para validar (decisión del 21 dic). |
