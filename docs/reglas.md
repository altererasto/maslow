# Reglas del simulador: qué hacen y en qué rama están encendidas

Actualizado el 31 dic 2026. Antes se llamaba «Otras opciones». Una regla dice cómo se comporta la persona o el entorno, y se enciende o se apaga. Los valores que se ajustan (parámetros) y los registros van en grupos aparte, porque no son reglas. La hoja «Reglas» de la pizarra se arma con estas tablas.

Las columnas de rama se leyeron de los parámetros que el simulador registró en la prueba del factor de vínculo de 0 a 1 (30 dic 2026), que usa las líneas base vigentes. «Sí, sin efecto» quiere decir encendida, pero sin actuar. La lista completa de parámetros está en la hoja «Configuración».

## 1. Reglas que definen la rama

| Regla | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor de muerte 159 | Por qué |
|---|---|---|---|---|---|
| Solo se muere por falta de Energía (MUERTE_SOLO_ENERGIA) | No hay sorteo de muerte | no | no | sí | Define la rama sin motor de muerte. |
| Reproducción sin sorteo (REPRODUCCION_SIN_SORTEO) | Se reproduce quien cumple edad, días desde el último parto y ahorro, sin probabilidad | no | no | sí | Define la rama sin motor de muerte. |
| Dos anclas (ANCLAJE_DEMOGRAFICO) | La muerte y la reproducción tienen cada una su constante | no | sí | sí, sin efecto | Define la bianclada. En la 159 no interviene, porque no hay sorteo. |

## 2. Fórmulas de muerte y de reproducción

| Regla | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor de muerte 159 | Por qué |
|---|---|---|---|---|---|
| Protección del umbral propio (PROTECCION_UMBRAL_PROPIO) | Suma la protección de cada satisfactor contra el umbral de la persona | sí | sí | no aplica | En la 170 desde el 16 dic. |
| Cuidado de los padres (CUIDADO_PADRES) | El menor de 12 años usa la protección de sus padres vivos | sí | sí | no aplica | En la 170 desde el 16 dic. |
| Factores acotados (TERMINO_MODO = acotado) | Cada factor de la fórmula queda entre −1 y 1 | sí | sí | no aplica | Sustituyó al logaritmo con piso. |
| Comparación con el promedio de las edades vecinas (COETANEIDAD_MODO = promedio_vecinas) | La referencia de cada persona es el promedio de su edad y las vecinas | sí | sí | no aplica | La referencia cómoda (el menor de los valores) se archivó el 6 dic. |
| Hijos separados de la familia (HIJOS_SEPARADOS_FAMILIA) | El factor familia ya no cuenta a los hijos. Tener más hijos que la referencia sube el riesgo, y tener más familia o amigos lo baja | sí | sí | no aplica | Desde el 30 dic. Antes los dos factores casi se anulaban. |
| Desgaste acumulado (DESGASTE_ACUMULADO = edad_promedio) | Cada día con un satisfactor por debajo de su tolerancia suma desgaste y cada día de sobra lo resta, desde el segundo día seguido. Se divide entre la edad promedio de los vivos más el propio desgaste | sí | sí | no aplica | Decidido el 31 dic. Contra la edad de la persona más vieja quedó en empate. |
| Desgaste inicial de los fundadores (DESGASTE_FUNDADORES) | Los fundadores empiezan con el desgaste que corresponde a su edad | sí | sí | no aplica | Tabla medida en el piloto 386, regla del hijo con tope. |
| Fórmula de los menores (FORMULA_MENORES_BASICA) | Para los menores de 12 años no cuentan Estima ni amigos | sí | sí | no aplica | En las tres. |
| Entre 52 (DIVISION_SEMANAL_52) | Divide la probabilidad entre 52 semanas | no | no | no | Descartada: el sorteo no trae unidad de tiempo. |
| Punto neutro por edad (PUNTO_NEUTRO_EDAD) | Probabilidad de la persona promedio de cada edad | no | no | no | Descartada: la mitad de cada edad siempre queda arriba de su mediana. |
| Abundancia local (ABUNDANCIA_LOCAL) | Protección por abundancia del entorno | no | no | no | Descartada: actuó como riesgo (pilotos 81 a 83). |
| Memoria viva (PESO_FUNDADORES = memoria_viva) | Los fundadores pierden peso en la referencia con el tiempo | no | no | no | Archivada el 6 dic. |

## 3. Reproducción y crianza

| Regla | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor de muerte 159 | Por qué |
|---|---|---|---|---|---|
| Gestación real (GESTACION_REAL) | El sorteo es la concepción y el hijo nace 268 días después | sí | sí | sí | En todas las ramas desde el 15 dic. |
| Dote de los cuatro satisfactores (DOTE_CUATRO_SATISFACTORES) | Concibe quien tiene más de 0 unidades sobre el umbral en los cuatro. Topes de la dote: 10 de Energía, 8 de Seguridad, 6 de Social y 4 de Estima | sí | sí | sí | Desde el 26 dic. |
| Dote en el parto (DOTE_AL_PARTO) | La dote se entrega al nacer y cuenta solo a los hijos vivos menores de 12 años | sí | sí | sí | Desde el 26 dic. Sustituye a la dote apartada al concebir. |
| Social y Estima de la dote se crean (DOTE_SOCIAL_ESTIMA_SE_CREA) | El progenitor no pierde el Social ni la Estima que recibe el hijo | sí | sí | sí | Desde el 28 dic. |
| Primer umbral igual a la dote (PRIMER_UMBRAL_DOTE = recibido) | El hijo empieza con los umbrales que recibió | sí | sí | sí | Desde el 26 dic. |
| Ahorro para el parto (AHORRO_PARTO_ANTICIPADO) | Ahorra Energía y Seguridad desde los 12 años | sí | sí | sí | Cierra el hueco del 15 dic. |
| Proteger el ahorro del parto (PROTEGER_AHORRO_PARTO) | Impide gastar en Seguridad lo ahorrado para el parto | no | no | no | Apagada desde la ronda 50: con 1,000 unidades de Seguridad en los parches, las ramas 166 y 170 casi se extinguían. |
| Ciclo menstrual (CICLO_MENSTRUAL) | La meta de ahorro se recalcula cada 28 días sin concepción | sí | sí | sí | Diseño mío del 16 dic. |
| Lactancia solo entre lactantes (LACTANCIA_SOLO_LACTANTES) | La lactancia dura 694 días y se divide entre los hijos en ese periodo | sí | sí | sí | Desde el 26 dic. |
| Lactancia de los fundadores (LACTANCIA_FUNDADORES) | La reciben también los fundadores con menos de 694 días de edad | sí | sí | sí | Desde el 26 dic. |
| Tope del umbral por lactancia (LACTANCIA_TOPE_UMBRAL_PROGENITOR) | La lactancia sube el umbral del hijo solo hasta el de su progenitor | sí | sí | sí | En las tres. |
| Estima por parto (ESTIMA_PARTO_UNIDADES) | 4 unidades de Estima × número de hijo, contando vivos y muertos | sí | sí | sí | Desde el 30 dic. |
| Solo hijos vivos (HIJOS_SOLO_VIVOS) | Los hijos muertos no cuentan en riesgo, meta de ahorro ni dote | sí | sí | sí | Desde el 16 dic. |
| Cascada de los menores (EXIGENCIA_CASCADA_MENORES) | El menor pide a sus padres, luego a hermanos, otros familiares y amigos | sí | sí | sí | En las tres. |
| Herencia (HERENCIA_AL_MORIR) | La Energía y la Seguridad de quien muere van a sus hijos vivos en partes iguales, o a los parches si no tiene | sí | sí | sí | Desde el 16 dic. Social y Estima se pierden. |
| Herencia de umbrales (HERENCIA_UMBRALES) | El hijo copia los umbrales de su progenitor | no | no | no | Descartada el 18 dic. |
| Costo del parto en el umbral (COSTO_PARTO_EN_UMBRAL) | Subía el umbral de la madre mientras pagaba | sí, sin efecto | sí, sin efecto | sí, sin efecto | La sustituye el ahorro para el parto. |
| Destete (DEPENDENCIA_INFANTIL_ANIOS) | Edad antes de la cual el menor no usa parches | no | no | no | Archivada el 6 dic. |
| Edad máxima (EDAD_MAXIMA_UNIFORME) | Muerte segura a una edad sorteada | no | no | no | Descartada: nadie llegó a 60 años en 30 años (ronda 18). |

## 4. Intercambios, vínculos y amistad

| Regla | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor de muerte 159 | Por qué |
|---|---|---|---|---|---|
| Unidades por intercambio (INTERCAMBIO_ENERGIA_UNIDADES) | A lo más 5 de Energía y 4 de Seguridad por regalo, y 3 de Social y 2 de Estima por encuentro | sí | sí | sí | Desde el 28 dic. Con el factor de vínculo, son máximos. |
| Factor de vínculo de 0 a 1 (FACTOR_VINCULO_INTERCAMBIO) | ½ + v / (2 × v máximo), con v = valor neto de Social y Estima recibido de esa persona. Se aplica a los cuatro satisfactores y a la elección de destino | sí | sí | sí | Decidido el 30 dic: menor distancia que de 0 a 2 en 12 de 12 parejas de corridas. |
| Un solo signo por encuentro (ENCUENTRO_SIGNO_UNICO) | Cada persona gana o pierde Social y Estima con el mismo signo | sí | sí | sí | Desde el 28 dic. |
| Encuentro al extraer juntos (ENCUENTRO_EXTRACCION_TODOS) | Un encuentro por pareja y día entre quienes extraen del mismo parche | sí | sí | sí | Desde el 30 dic. |
| Social y Estima del hijo (PADRES_CREAN_SOCIAL_MENOR = hijo) | Cuando un padre le da, el hijo gana o pierde 3 de Social y 2 de Estima × edad/12 × la proporción recibida, a lo más 1 | sí | sí | sí | Desde el 29 dic. |
| La cascada no da Social ni Estima a quien da (ESTIMA_SIN_CASCADA) | Lo que pide un menor de 12 años no da Social ni Estima a quien se lo da | sí | sí | sí | En las tres. |
| Premio por cruzar un umbral (PREMIO_CRUCE_PIRAMIDE) | Da Estima. Pesa 1 en Energía, 2 en Seguridad, 3 en Social y 4 en Estima | sí | sí | sí | Desde el 28 dic. |
| Premio a quien regala (PREMIO_REGALO) | Quien regala gana Social y Estima | no | no | no | Descartado el 30 dic: en la bianclada no mostró un efecto relevante. |
| Amistad de un solo lado (AMISTAD_UNILATERAL) | Cada quien decide a quién considera amigo | sí | sí | sí | Elegida el 15 dic. |
| Cupo de amigos (CUPO_AMISTAD_ACTIVO) | Tope de amigos por nivel de contactos | no | no | no | Apagada el 15 dic: nadie llegaba al cupo. |
| Valor negativo deja de ser amigo (AMISTAD_SALE_VALOR_NEGATIVO) | Un amigo con valor neto menor que 0 deja de serlo | sí | sí | sí | Desde el 14 dic. |
| Sin olvido (TASA_OLVIDO = 0.0) | La cercanía no se pierde con el tiempo | sí | sí | sí | La referencia de Roberts y Dunbar mide otra cosa. |
| Memoria sin muertos (MEMORIA_SIN_MUERTOS) | Quien muere se borra de la memoria y de los contactos de los vivos | sí | sí | sí | Corrección del 12 dic. |
| Valor en Energía (VALOR_EN_ENERGIA) | Social y Estima se convierten a Energía al calcular el valor de una persona | sí | sí | sí | Desde el 14 dic. |
| Energía esperada de otra persona (ENERGIA_AGENTE_ESPERADA_REAL) | Al pedir Energía, espera lo que la otra persona de verdad le daría | sí | sí | sí | Corrige las madres muertas de hambre de la 159 (16 dic). |
| KillSwitch (KillSwitch) | Permite quitar toda la Energía a otra persona | no | no | no | Apagada. Es un escenario del OFAT. |

## 5. Necesidades y hacinamiento

| Regla | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor de muerte 159 | Por qué |
|---|---|---|---|---|---|
| Tolerancia por necesidad (TOLERANCIA_NECESIDADES) | Desde los 12 años, vuelve a buscar Energía al bajar de 85 % de su umbral, Seguridad de 70 %, Social de 50 % y Estima de 40 % | sí | sí | sí | Desde los 12 años a partir del 23 dic. |
| Meta de Energía extendida (META_ENERGIA_MODO = completa_tras_primera) | Si no cubrió su Seguridad, junta la Energía para toda la que le falta y para su parto antes de volver a salir | sí | sí | sí | Desde el 23 dic. |
| Umbrales con el PIB (UMBRAL_CRECE_PIB = sustituye) | Los umbrales crecen o bajan con el PIB por persona | sí | sí | sí | Sin constante arbitraria. |
| Metabolismo con el PIB (METABOLISMO_CRECE_PIB) | El consumo diario cambia cuando el PIB mueve el umbral de Energía. Piso de 0.18 unidades al día en un adulto | sí | sí | sí | En las tres desde el 16 dic. |
| Los regalos suben el umbral (UMBRAL_SUMA_REGALOS) | Lo recibido como regalo se suma al umbral | sí | sí | sí | En las tres. |
| Dotación inicial en pirámide (DOTACION_FUNDADORES_PIRAMIDE) | 25 unidades de Energía, 20 de Seguridad, 15 de Social y 10 de Estima. Menores de 12 años, en proporción a su edad | sí | sí | sí | Desde el 26 dic. |
| Umbral de los menores fundadores (UMBRAL_FUNDADORES_SIGUE_PROGENITOR) | Suma cada día el umbral de su progenitor entre 4,380 (12 años) | sí | sí | sí | Desde el 26 dic. |
| Hacinamiento: a quién se cuenta (HACINAMIENTO_FAMILIA_MENOR) | Cuentan también la pareja y los padres de un adulto | sí | sí | sí | Desde el 30 dic. |
| Hacinamiento: gasta Energía (HACINAMIENTO_ENERGIA) | Gasta (1 − 1/n) × el consumo diario de Energía, con n = personas en la celda | sí | sí | sí | Desde el 30 dic. También resta Seguridad y Social. |
| Hacinamiento: frena el paso (DENSITY_SPEED_REDUCTION_MAX) | La velocidad baja a 1/n | sí (0) | sí (0) | sí (0) | Desde el 30 dic. |
| Velocidad por edad (VELOCIDAD_MODO = marcha) | La velocidad baja desde los 45 años | sí | sí | sí | En las tres desde el 16 dic. |

## 6. Recursos, tecnología y mercado

| Regla | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor de muerte 159 | Por qué |
|---|---|---|---|---|---|
| Eras de escasez (ESCASEZ_ERAS) | Extraer 1 unidad de Seguridad cuesta e elevado a la era del parche, en unidades de Energía | sí | sí | sí | Desde el 20 dic. |
| Tecnología T (EXTRACCION_TECNOLOGIA_MODO = Extraccion_Multiplicacion_T) | Cada unidad de recurso renovable da T unidades de Energía | sí | sí | sí | El rendimiento k! se descartó: la Energía crecía sin freno (ronda 52). |
| Renovables por unidad (RENOVABLE_POR_UNIDAD) | Extrae solo las unidades que le faltan | sí | sí | sí | En las tres. |
| Mercado hasta la era global (MERCADO_CIERRE_MODO = hasta_era_global) | El mercado de Seguridad abre con cada era global y cierra cuando no quedan parches pendientes | sí | sí | sí | Elegida en la ronda 43. La regla de la mitad se rechazó por arbitraria. |
| Información local del mercado (INFORMACION_MERCADO = local) | La persona sabe si el destino sirve solo al llegar a su vecindad | sí | sí | sí | Desde el 21 dic. |
| Transmutación de quien vende (TRANSMUTACION_MITAD_VENDEDOR) | Quien vende sin Seguridad la crea con la Energía que cobra, y la mitad de lo que queda se vuelve Seguridad suya | sí | sí | sí | En las tres. |
| Reelegir destino de Seguridad (REELEGIR_DESTINO_SEGURIDAD) | Al volver a buscar Seguridad elige destino de nuevo | sí | sí | sí | Desde la ronda 49. |
| Extracción cooperativa (EXTRACCION_COOPERATIVA) | Lo extraído se multiplica por las personas que extraen del mismo parche ese día | sí | sí | sí | En las tres. |
| No renovables sin relleno (NO_RENOVABLES_SIN_REPOSICION) | Un parche agotado se queda en 0 | no | no | no | Las líneas base sí rellenan. La calibración y las pruebas de 10 años corren sin relleno. |

## 7. Valores que se ajustan (parámetros, no reglas)

| Regla | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor de muerte 159 | Por qué |
|---|---|---|---|---|---|
| k de la monoanclada (MONOANCLA_K) | Única constante, para morir y para reproducirse | sí (8.551) | no aplica | no aplica | 8.551 da 1 % de muerte al año en el punto neutro. No se calibra: se corre con varios valores. |
| Constante de reproducción (REPRO_C) | Nivel general de nacimientos | no aplica | sí (−6.0) | no aplica | Provisional en la 170: en recalibración desde el 31 dic (−8, −7 y −6). |
| Pendiente b (MUERTE_PENDIENTE_B) | Cuánto cambian las probabilidades con la situación de la persona | no aplica | sí (1.0) | no aplica | Provisional en la 170: en recalibración desde el 31 dic (0.5, 1, 1.5 y 2). |
| Muerte anual en el punto neutro (MUERTE_BASE_ANUAL) | Probabilidad de morir en un año cuando riesgo y protección se igualan | no aplica | sí (0.01) | no aplica | 1 % al año. |

## 8. Solo registro (no cambian la conducta)

| Regla | Qué hace | Monoanclada 166 | Bianclada 170 | Sin motor de muerte 159 | Por qué |
|---|---|---|---|---|---|
| Causa de cada fallo de reproducción (REGISTRO_CAUSA_FALLO_REPRO) | Una columna por causa | sí | sí | sí | Para reportarlo como resultado. |
| Umbrales por edad (REGISTRO_UMBRALES_EDAD) | Umbral mediano por franja de edad y cruces al año | sí | sí | sí | Para reportarlo como resultado. |
