# Factores del OFAT: lista actualizada con referencias (borrador, 17 dic 2026)

**Lo que necesito de ti:** marcar en la última columna **Sí / No / Cambiar** para cada factor. La lista no se corre hasta que la decidas. Va a la tesis.

OFAT (*one factor at a time*, un factor a la vez) cambia una sola cosa respecto a la línea base y mide qué pasa. Ahora se corre en las tres ramas: bianclada (170), monoanclada (166) y sin motor de muerte (159), con los mismos factores.

## Cómo leer esta lista

- **Comprobado:** lo que leí en el código o en `programas/utilidades_ofat/lineas_base.json`, y las cifras de Kaplan et al. 2000, que leí en el PDF.
- **Sin cita textual todavía:** las fuentes de la columna Literatura que salen de comentarios del código o de la bitácora. Antes de la tesis hay que copiar el texto exacto del PDF. Los que no tengo están en `docs/literatura/INDICE.md`, con su DOI.
- **Idea central (propuesta mía):** donde la literatura da un rango, los niveles del OFAT deberían salir de ese rango y no de multiplicar por 3 o dividir entre 3. Por ejemplo, el intervalo entre nacimientos va de 37.6 meses (Ache) a 45.1 (Hiwi) en Kaplan 2000, Tabla 1. Así cada nivel tiene una razón y se evita afinar de más. Donde no hay rango en la literatura, el factor es un interruptor (encendido o apagado) y no lleva valor.

## A. Factores que siguen y no cambian de sentido

| Factor (escenario viejo) | Qué cambia | Base vigente (170 / 166 / 159) | Prueba propuesta | Literatura para el valor | ¿Se corre? |
|---|---|---|---|---|---|
| **Concentración de recursos** (E3) | Los recursos quedan en una zona | Repartidos en las tres | Concentrados | Ninguna: es un interruptor | |
| **Concentración de personas** (E4) | La población empieza junta | Repartida en las tres | Junta | Ninguna: es un interruptor | |
| **Recursos y personas concentrados** (E5) | E3 y E4 juntos | Repartidos | Ambos juntos | Ninguna | |
| **Hacinamiento que resta Seguridad y Social** (E11) | El amontonamiento ya no resta | Resta | No resta | Sphere 2018: 3.5 m² cubiertos por persona (en el código; falta cita textual) | |
| **Hacinamiento que frena el paso** (E32) | El amontonamiento ya no frena | Frena hasta 40 % | No frena | El 40 % no tiene fuente. Candidata: Burstedde 2001, ya descargado, por revisar | |
| **KillSwitch** (E2) | Se puede quitar toda la Energía a otro | Apagado | Encendido | Ninguna: es un interruptor | |
| **Unidad de extracción** (E10) | Se toma solo lo que falta, no un paquete de 10 | Paquete | Solo lo que falta | Ninguna | |
| **Dotación de los fundadores** (E12/E13) | Recursos con que empiezan los 100 iniciales | ×1 | ×3 y ×1/3 | Ninguna. Sin rango, propongo dejarlo en interruptor o en un solo nivel | |
| **Dotación de los nacidos** (E14/E15) | Recursos con que nace cada hijo | ×1 | ×3 y ×1/3 | Igual que el anterior | |
| **Tecnología que rinde** (E17) | T se queda en 1 | T crece | T fijo | Ninguna | |
| **τ, costo creciente de los parches** (E18) | τ se queda en 1 | τ crece | τ fijo | Ninguna | |
| **Regalos a menores** (E19) | Familiares y conocidos ya no regalan a los menores de 12 | Regalan | No regalan | Kaplan 2000: los niños forrajeros reciben más de lo que producen hasta cerca de los 18 años (en el PDF, por citar textual) | |
| **Compraventa de Seguridad** (E20) | No se puede comprar Seguridad | Se puede | No se puede | Ninguna | |
| **Recargo por demanda** (E21) | El vendedor no sube el precio al ser elegido | Sube | No sube | Ninguna | |
| **Elección por costo total** (E22) | Se elige el vendedor más cercano | Por costo total | Por distancia | Ninguna | |
| **Cantidad de renovables** (E28/E29) | Recursos renovables y su reposición | ×1 | ×0.5 y ×2 | Ninguna. Sin rango | |
| **Extracción cooperativa** (E31) | Cada quien saca solo lo suyo | Cooperativa | Individual | Ninguna | |
| **Vecindad de intercambio** (E37/E38) | Alcance de los encuentros | Moore (8 vecinos) | von Neumann (4) y Moore 2 (24) | Ninguna. Son las tres vecindades usuales en autómatas celulares | |

## B. Factores que siguen, pero la base cambió y hay que redefinirlos

| Factor (escenario viejo) | Por qué cambia | Base vigente (170 / 166 / 159) | Prueba propuesta | Literatura para el valor | ¿Se corre? |
|---|---|---|---|---|---|
| **Comparación por edad** (E6, E26) | La base ya no es la de noviembre | `promedio_vecinas` en las tres | Con toda la población (`comoda`) y por grupos de edad sin suavizar (`bandas_comoda`) | Ferrer-Carbonell 2005, ya descargado: la gente se compara con su grupo de referencia (por citar textual) | |
| **Crecimiento de necesidades** (E8, E9, E36) | El 10 dic NeedsGrowthFactor se separó en cuatro: umbrales, metabolismo, velocidad y olvido. En la base, umbrales y metabolismo ya siguen al PIB per cápita en las tres | El factor solo queda para lo que no se separó | Probar **umbrales con PIB contra sin PIB** (`UMBRAL_CRECE_PIB`) y **metabolismo con PIB contra sin PIB** | Ninguna para el factor. La tasa es la del PIB del propio modelo | |
| **Memoria de intercambios** (nuevo, salió de E8) | Ahora es su propio parámetro, `TASA_OLVIDO` | 0 en las tres (sin desgaste) | 4.1e-4 diario | **Roberts y Dunbar 2015**, ya descargado: la cercanía con amigos bajó cerca de 10.7 % en 9 meses (en el código; falta cita textual) | |
| **Velocidad por edad** (E25) | La base usa la velocidad de marcha por edad | `marcha` en las tres | `infancia` (regla de noviembre) | Bohannon y Andrews 2011 (en el código) | |
| **Herencia de umbrales** (E33) | La base es `gradual` | Gradual | Umbrales fijos al nacer | Ninguna | |
| **Regla del parto** (E16) | La base cobra el parto en la gestación (`GESTACION_REAL`, dote apartada) | Dote apartada | Regla original | Ninguna | |
| **Consumo diario** (E30) | La base usa consumo por edad (Schofield 1985 y FAO 2004) | 0.18 por edad | 0.05 (hambre lenta) | Schofield 1985 y FAO 2004 (en el código). Sin rango para el valor alterno | |
| **Olvido de amistades** (E34) | En la base nueva la amistad es de un solo lado (`AMISTAD_UNILATERAL`) y el cupo está apagado | Percentil | Plazo fijo de 365 días | Almaatouq 2016, ya descargado: casi la mitad de las amistades no son recíprocas (por citar textual) | |

## C. Escenarios que ya no son factor

| Escenario viejo | Por qué sale |
|---|---|
| **Solo muerte por hambre** (E7) | Ahora es la rama sin motor de muerte (159). No se puede variar dentro de sí misma |
| **Ruleta rusa desde los 100 años** (E24) | En corridas de 30 años casi nadie llega a 100. No cambia nada medible. Si se quiere, va en las corridas largas |
| **Cupo de amistades, Dunbar** (E35) | Está apagado en las tres bases (`CUPO_AMISTAD_ACTIVO` False). Propongo que entre como factor **encendido** contra la base apagada, con Dunbar como fuente, o que salga |

## D. Candidatos nuevos (mecanismos agregados desde noviembre)

| Factor | Qué cambia | Base vigente | Prueba propuesta | Literatura para el valor | ¿Se corre? |
|---|---|---|---|---|---|
| **Infertilidad posparto** | Días sin poder concebir tras el parto | 694 días | Niveles por el rango de Kaplan 2000: intervalo de 37.6 meses (Ache) y de 45.1 (Hiwi), contra 41.3 en promedio. Equivale a **581 y 810 días**. Cálculo: según Bongaarts 1978, el intervalo es la infertilidad posparto más 18.5 meses fijos (espera a la concepción, pérdidas y gestación). Ache: 37.6 − 18.5 = 19.1 meses; Hiwi: 45.1 − 18.5 = 26.6 meses. Con meses de 30.44 días (365.25 ÷ 12), son 581 y 810 días. La base de 694 sale igual del promedio: (41.3 − 18.5) × 30.44 = 694. Corrige el 594 y 822 del primer borrador, que estaba mal convertido | **Kaplan et al. 2000, Tabla 1**, Bongaarts 1978 y Konner y Worthman 1980 (los tres en docs/literatura) | |
| **Gestación de 273 días** | Gestación real contra parto inmediato | Gestación real | Sin gestación | Jukic 2013 (falta el PDF; la editorial bloqueó la descarga) | |
| **Ciclo menstrual** | Fertilidad por ciclo contra fertilidad continua | Encendido | Apagado | Falta referencia | |
| **Herencia al morir** | Los bienes del muerto pasan a sus hijos | Encendida | Apagada | Smith y Fretwell 1974, y Clutton-Brock 1991, sobre inversión parental (faltan los PDF) | |
| **Edad de inicio** | Edad de los 100 iniciales (12, 33.5 y 55 años) | Se usaban como réplicas | Dejarlo como réplica, no como factor | Ninguna | |

## Lo que queda abierto

1. **Comprobado:** en la base vigente de la bianclada (170) `REPRO_C` es −6, pero `DEFAULT_PARAMS` tiene −16. Al limpiar el simulador, lo que es igual en las tres bases pasa a ser el valor por omisión, como pediste. `REPRO_C` no es igual en las tres, así que se queda en cada base.
2. **Sin decidir:** con cuántas semillas se corre el OFAT. Con el ruido medido (desviación de 0.26 puntos de crecimiento), 12 semillas por nivel detectan diferencias de unos 0.2 puntos. Con 30 factores y 3 ramas, eso son cerca de 1,100 corridas por cada nivel probado.
3. **Por hacer:** copiar el texto exacto de cada fuente desde su PDF. No hay que hacerlo para los factores que salgan.

## Dónde está cada dato en su fuente (17 dic 2026)

Cada renglón dice la página del PDF en `docs/literatura/` y qué afirma ahí la fuente, en paráfrasis. La frase exacta para la tesis se copia de esa página: la tesis puede citar textual, pero aquí no se transcriben pasajes, para no copiar textos con derechos de autor. **Comprobado:** cada página y cada cifra se leyeron en el texto extraído del PDF.

| Factor o cifra | Fuente y página | Qué dice | Nota |
|---|---|---|---|
| **Infertilidad posparto (581, 694 y 810 días)** | Kaplan et al. 2000, p. 3 (p. 158 de la revista), Tabla 1 | Columna "Interbirth Interval (months)": Ache 37.6, Hiwi 45.1, promedio de forrajeros 41.3. La nota a aclara que es el intervalo después de un hijo que sobrevive | La resta de 18.5 meses viene de Bongaarts 1978, que no está en disco (falta el PDF) |
| **Regalos a menores (E19)** | Kaplan et al. 2000, p. 6 y Figura 3 | Los niños forrajeros consumen más energía de la que producen durante la infancia. Los adultos producen el excedente que los mantiene | Lo de "hasta cerca de los 18 años" sale de la figura, no de una frase. Conviene citar la figura |
| **Comparación con el grupo de referencia (E6, E26)** | Ferrer-Carbonell 2005, p. 4 (resumen) | Con el panel alemán GSOEP, el ingreso del grupo de referencia pesa en la felicidad casi lo mismo que el ingreso propio | |
| **Amistad de un solo lado (E34)** | Almaatouq et al. 2016, p. 2 (introducción) | La gente espera que casi todas sus amistades sean recíprocas, pero en realidad solo cerca de la mitad lo son | |
| **Hacinamiento, 3.5 m² (E11)** | Sphere 2018, p. 289 del PDF (norma de alojamiento, indicador de espacio vital) | Mínimo de 3.5 m² de espacio vital por persona, sin contar cocina, baño ni sanitario | En la p. 285 está la razón entre espacio cubierto y lote (1:2) |
| **Velocidad de marcha (E25)** | Bohannon y Andrews 2011, por la tabla de iWalk (descargada en la sesión, 2 páginas) | Velocidad normal de marcha por década de edad, por ejemplo 1.13 m/s de 70 a 79 años y 0.94 de 80 a 99 | Es una tabla secundaria que cita el metaanálisis. Falta el PDF del artículo original |
| **Hacinamiento que frena el paso (E32, 40 %)** | Burstedde et al. 2001, p. 4 | Solo da la velocidad media de un peatón, cerca de 1.3 m/s, para fijar la escala de tiempo del modelo | **No respalda el 40 %.** Ese valor sigue sin fuente |
| **Gestación (273 días)** | Jukic et al. 2013, p. 1 (resumen) | La mediana de la ovulación al parto fue de 268 días, con un rango de 37 días | **Diferencia:** el modelo usa 273. Si la gestación cuenta desde la concepción, Jukic da 268 |
| **Infertilidad por lactancia** | Konner y Worthman 1980 (Science), 6 páginas | El amamantamiento frecuente entre los !Kung suprime la función ovárica y espacia los nacimientos | Es un escaneo sin texto extraíble. La página se busca a mano |
| **Consumo por edad (E30)** | FAO 2004, Tabla 5.2 (ecuaciones de Schofield) | Ecuaciones del metabolismo basal por edad y sexo | Se cita por FAO 2004 porque Schofield 1985 no está disponible |
| **Forma de la curva de muerte (puntaje Siler)** | Siler 1979, p. 2 del PDF (p. 750 de la revista), resumen | Modelo de riesgos competidos con tres componentes: uno que baja en la infancia, uno constante en la madurez y el de Gompertz en la vejez | El 0.2335 de muerte antes del año que usa la distancia sale de la curva de Siler ajustada, no de una tabla |
| **Supervivencia a 15 años (0.55 a 0.60)** | Gurven y Kaplan 2007, p. 6, Tabla 2 | En promedio sobreviven a los 15 años el 57 % de los niños entre cazadores-recolectores, el 64 % entre forrajeros-horticultores y el 67 % entre cazadores-recolectores aculturados | |
| **Mortalidad infantil de referencia** | Volk y Atkinson 2013, p. 2 | Mortalidad antes del año de 26.8 % en promedio en el entorno de adaptación evolutiva, y antes de la pubertad de 48.8 % | Sirve para validar el 0.2335 de Siler |
| **Memoria de intercambios (TASA_OLVIDO 4.1e-4)** | Roberts y Dunbar 2015 | **No se puede citar todavía.** El PDF guardado con ese nombre es otro artículo: Gray, Parkinson y Dunbar, sobre la risa y la intimacidad | Falta conseguir el artículo correcto |

Pendientes de esta revisión:
- conseguir el PDF correcto de Roberts y Dunbar 2015 y el de Bongaarts 1978;
- buscar una fuente para el 40 % de frenado por hacinamiento;
- decidir 268 o 273 días de gestación.
