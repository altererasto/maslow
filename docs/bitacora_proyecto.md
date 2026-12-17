# Bitácora del proyecto Maslow (reconstruida el 17 dic 2026)

Cada entrada dice, en pocas palabras, qué se hizo o se decidió ese día y de dónde sale.

**Fuentes:**
- **[GPT]:** ChatGPT, 49 conversaciones sobre el proyecto, de nov 2024 a mar 2026.
- **[DS]:** DeepSeek, 319 conversaciones, de ene 2025 a mar 2026.
- **[GEM]:** Gemini, una conversación (mar 2026).
- **[CL]:** el changelog del simulador (`changelog_maslow_v3.md`) y git, que ya van por día desde nov 2025 y ago 2026.

Sobre lo que se leyó:
- De cada conversación solo se leyeron las preguntas del usuario, no las respuestas.
- Lo que dice cada entrada es lo que se pidió ese día, no necesariamente lo que quedó en el código.
- Las conversaciones con Claude.ai salen de la exportación del 17 dic 2026 **[CAI]**. Las sesiones de Claude Code no vienen en esa exportación: su registro es el changelog y git **[CL]**, más las notas de memoria **[MEM]**.
- El texto completo de las conversaciones está guardado en `docs/conversaciones/`.
- Las conversaciones ajenas a la tesis no entran (UACM y asuntos personales).
- Las de dinámica de opiniones entran en una sola línea, porque es otro proyecto.

## 2024: antecedentes

- **9 nov 2024 [GPT]:** preguntas sobre esperanza de vida y mortalidad histórica (países en 1965, peste negra). Es el primer interés en la demografía.
- **19-20 nov 2024 [GPT]:** búsqueda de modelos de agentes sobre el poblamiento de América y traducción de un artículo. Aparece el DOI como concepto nuevo.

## Ene-feb 2025: aprender NetLogo y nace la idea

- **28 ene 2025 [GPT]:** temario de Complejidad II, que empieza con Modelación Basada en Agentes.
- **30 ene-5 feb [DS]:** primeros ejercicios en NetLogo: ángulos, rebotes y choques de pelotas.
- **7 y 12 feb [DS]:** ejercicios con modelos de infección y de lobos y ovejas.
- **10 feb [DS], "1 Maslow":** pregunta por modelos de agentes que simulen comunidades y comercio. **Es el primer registro del proyecto.**
- **11 feb [DS]:** el usuario propone su modelo y pide el pseudocódigo.
- **13-15 feb [DS]:**
  - primer código, con tortugas que tienen energía, seguridad, social, estima y autorrealización;
  - parches con recursos renovables (verdes) y no renovables;
  - la regla: cada tortuga busca primero energía.
- **16 feb [DS], "2 Maslow":** protocolo de investigación: título, preguntas, objetivos e impacto científico y social.
- **17-18 feb [DS, GPT]:** cómo hacer que las tortugas se reproduzcan y qué es la tasa de natalidad. Errores de NetLogo (MEMBER?, MEAN de una lista vacía).
- **20-22 feb [DS, GPT]:** búsqueda del parche más cercano. Tareas paralelas de sistemas dinámicos (plano fase).
- **26 feb [DS], "3Maslow":** límite a la autorrealización, a lo sumo 1 % de la población.
- **28 feb [DS]:** cómo se mide la tasa de muertes de un país. Errores de NetLogo.

## Mar-abr 2025: el modelo NetLogo crece

- **1 mar [DS], "7-8Maslow":**
  - tabla de cambios por fecha, que es el inicio de la bitácora de versiones;
  - "donadoras": tortugas con social y estima llenos que donan.
- **2-3 mar [DS], "11-13Maslow":**
  - las tortugas que extraen juntas se reconocen e intercambian estima;
  - la estima solo se recibe de donadoras;
  - búsqueda aleatoria cuando los recursos están concentrados.
- **5 mar [DS], "19-20Maslow":** el usuario vuelve a una versión que funciona para rehacer los cambios en orden, y compara versiones procedimiento por procedimiento.
- **6 mar [DS], "21Maslow":** las tortugas morían desde el año 0. Se corrige para que mueran desde el año 1.
- **7 mar [DS, GPT], "22-26Maslow":**
  - más de la mitad moría justo después del día 365;
  - la muerte se evalúa cada 365 días y los nacimientos cada 7.
- **13-21 mar [DS]:** apuntes de grafos (diámetro, excentricidad, mundo pequeño) y NetworkX para las redes del modelo.
- **24-27 mar [DS], "26-27Maslow":**
  - parches con recursos negativos;
  - recursos no renovables en semicírculo;
  - resumen de las cinco necesidades de Maslow (1943).
- **28 mar [DS]:** después de 10,000 días no se formaban contactos entre tortugas del mismo parche. Se agregan mensajes de depuración.
- **5-8 abr [DS]:**
  - análisis de redes con renormalización y componentes conectados;
  - juego del caos y fractales, con la idea de medir la dimensión fractal de las trayectorias.
- **9 abr [DS]:** satisfactores negativos. Según la cabecera del código fuente, este día hubo una **poda mayor**: de 1,651 a 873 líneas.
- **10 abr [DS], "29-30Maslow":** con recursos concentrados todas morían al empezar el año 11.
- **11 abr [DS], "31-34Maslow":**
  - morían demasiado rápido y se recuerda que las tasas son anuales;
  - top 5 de parches más visitados;
  - resumen de artículos.
- **12-13 abr [DS], "37-40Maslow":**
  - el reporte `datos_simulacion.csv` con sus parámetros;
  - **entropía espacial** (Shannon 1948, Batty 1974) para la tesis.
- **14-15 abr [DS, GPT], "41-49Maslow":**
  - cuánta energía se intercambia entre tortugas;
  - gráficas de fractalidad contra entropía;
  - historial de cambios generado desde los archivos;
  - primer análisis en Python de las salidas de NetLogo (Colab).
- **16 abr [GPT]:** qué análisis de ciencias de la complejidad aplicar a los datos de varias simulaciones.
- **17 abr [DS]:** formato del campo de edad de los muertos.
- **18-21 abr [GPT]:**
  - programa en Python que lee varias simulaciones de NetLogo;
  - los intercambios que no son simétricos ni al azar también cuentan, en valor absoluto;
  - dimensión fractal por dos métodos.
- **22-26 abr [GPT], "0Maslow":**
  - tabla de estadísticos demográficos por simulación;
  - gráficas que se eligen por variable;
  - corrección del usuario sobre cómo se calcula el número de muertos y la esperanza de vida.
- **27-30 abr [GPT], "0-1Maslow":**
  - histogramas de la esperanza de vida normalizada en 8 intervalos;
  - cómo calcular los nacimientos desde la tabla.

## May-jun 2025: validación, documentación y primera ponencia

- **1-3 may [GPT]:**
  - columnas vacías en el procesador;
  - natalidad mal calculada (el denominador era muy chico);
  - la mortalidad pasa a evaluarse cada 7 días;
  - una sola esperanza de vida y una sola natalidad.
- **4-5 may [GPT], "2Maslow":** índice de documentación con la compilación de versiones, en Word.
- **6 may [GPT]:**
  - se quitan las variables sin uso (esperanza de vida baja y alta);
  - **espera de 9 meses entre reproducciones**.
- **7 may [GPT]:** las tortugas vivían más de 200 años. Había inconsistencias entre semanas y días.
- **8 may [GPT]:** se confirma que no existe "buscar-social": lo social se intercambia dentro de los otros procedimientos.
- **9-12 may [GPT]:**
  - conteo acumulado de muertes por causa;
  - "Model too large" en NetLogo;
  - el procesador de Python en Colab.
- **13 may [GPT], "2-3Maslow":** las tortugas iniciales no tenían padre. **A las menores de 16 años se les asigna uno.**
- **14 may [GPT], "3-4Maslow":**
  - palabras clave de la teoría (jerárquica, secuencial, decreciente, multimotivación…);
  - esquema de las dinámicas principal y secundarias del código.
- **15 may [GPT], "4-8Maslow":**
  - se separan los chats: uno para NetLogo y otro para Python;
  - bitácora de cambios del programa NetLogo desde el 21 feb 2025.
- **16 may [GPT]:**
  - la probabilidad de muerte se calcula cada 7 días con el interruptor MuerteProb;
  - todas morían antes del día 7 por un descuento fijo de energía; se corrige;
  - análisis de redes integrado al procesador;
  - cómo define Maslow la autorrealización.
- **18 may [GPT]:** **cómo validar el modelo** y qué variables se validan más fácil.
- **22-25 may [GPT]:**
  - registro del origen y destino de cada cambio de energía;
  - intercambio ajustado por un factor de vínculo de 1 a 4;
  - se apaga el cálculo de entropía y fractalidad, sin borrarlo.
- **26 may [GPT]:**
  - guía de validación;
  - búsqueda de la localidad más pequeña de la Ciudad de México con datos censales, para comparar.
- **26-28 may [GPT], "11-12Maslow":** programa que compara la simulación con los datos censales de localidades de la Ciudad de México.
- **30-31 may [GPT], "13-14Maslow":** se comparan dos versiones del analizador y se agregan series de tiempo y estacionariedad.
- **16 jun [GPT]:** cómo apagar gráficas y monitores de NetLogo para ahorrar cómputo, y procedimientos sin uso.
- **18-21 jun [GPT]:**
  - revisión línea por línea de búsqueda, intercambio, reproducción y muerte;
  - las tortugas elegían destino pero no caminaban;
  - mecanismo de donación de energía.
- **19-22 jun [GPT]:**
  - **ponencia académica**;
  - traducción de Maslow (1943) y su "teoría de campo";
  - línea de tiempo de teorías de motivación;
  - estructura introducción, antecedentes, metodología, resultados, conclusiones.
- **23 jun [GPT]:** **ruleta rusa** desde los 100 años con MuerteProb, y una división entre cero en la probabilidad de muerte.
- **24 jun [DS]:** referencias APA de Gompertz (1825) y Maslow (1943).
- **24-27 jun [GPT]:**
  - tabla de **reglas de interacción** (familia, tortuga-parche, tiempo), resumida para una diapositiva;
  - criterios de muerte y reproducción;
  - pirámide de población animada;
  - comparación con un modelo de la literatura.

## Jul-oct 2025: congresos y lecturas

- **1 jul [GPT]:**
  - resumen en inglés;
  - el congreso COMECSO X y si la ponencia tiene cabida;
  - eje "Metodología de las Ciencias Sociales".
- **3 jul [GPT]:**
  - **observación del usuario:** los recursos se agotan después del pico de población, lo que va contra la intuición;
  - idea de ecuaciones diferenciales para la dinámica de la población.
- **4-19 jul [GPT]:** otro evento y la ubicación del trabajo en los ejes temáticos de COMECSO.
- **26-28 ago [GPT]:**
  - artículo demográfico (crecimiento logístico a largo plazo);
  - búsqueda de modelos de agentes que usen a Maslow;
  - ficha de lectura para la maestría.
- **16 oct [GPT]:** texto de traspaso de lo revisado a una nueva conversación.
- **25 oct:** presentación "Maslow-CSMM2025" (Drive).
- **27-28 oct [DS]:** resumen de Stokes et al. (dinámica de opiniones), que es otro proyecto.

## Nov 2025: paso a Python y proyecto de opiniones

- **11-24 nov [DS, GPT]:** **dinámica de opiniones** (otro proyecto): réplica de Stokes et al., agentes tercos y monopolares o bipolares, umbral ρ y segregación. Se presentó el 24 nov.
- **12 nov [CL]:** **base del simulador en Python**: 1,286 líneas y 45 funciones.
- **13 nov [GPT, DS]:**
  - la versión de NetLogo genera archivos de intercambios de energía y de relaciones;
  - presentación "Maslow Presentación" (Drive).
- **25 nov [DS]:**
  - se acuerda que **MaslowAnalytics.py procesa las salidas de MaslowSimulacion.py**;
  - revisión línea por línea de la simulación;
  - presentación "Maslow Prof. Juan Luis" (Drive).
- **26 nov-1 dic [DS]:** el analizador muestra si los recursos están al azar o concentrados. Versión para Colab que guarda en Drive.

## Dic 2025: analizador, tesis en LaTeX y bloques de simulaciones

- **2-3 dic [DS, GPT]:**
  - plantilla de tesis en LaTeX con el logo de la UACM;
  - revisión de los requisitos de la tesis según el manual de titulación;
  - simulaciones bien identificadas en los archivos.
- **4 dic [DS]:**
  - validación demográfica con datos censales;
  - **amistades** llevadas de NetLogo a Python.
- **5 dic [DS]:** revisión de por qué la población no crece lo esperado.
- **6 dic [DS, CL]:**
  - tabla de validación demográfica;
  - Kaplan-Meier y amistad al estilo NetLogo.
- **7 dic [DS]:**
  - ¿cómo usar "¿Qué hay de malo en la felicidad?" de Bauman y *Growing Artificial Societies* (Epstein y Axtell)?;
  - línea futura sobre Bauman (Drive).
- **8 dic [DS]:**
  - **el espacio físico como recurso**;
  - **Gini** para satisfactores materiales y otro indicador para los no materiales.
- **9-10 dic [DS]:**
  - especificación "F&F" (fundadores);
  - **normalización por máximos** [CL];
  - esperanza de vida en el tiempo por simulación.
- **11-14 dic [DS, CL]:**
  - dispersión de la **edad inicial**;
  - Gini y coeficiente de variación;
  - columnas duplicadas en el analizador.
- **15-18 dic [DS, CL]:**
  - tres propuestas sencillas para incorporar el espacio;
  - se elige **densidad de población como factor de estrés**;
  - normalizar la duración (0 a 1);
  - menú y diseño experimental (+1,023 líneas) [CL].
- **19-20 dic [DS]:**
  - revisión del LaTeX de la tesis y reescritura de main.tex;
  - 100 simulaciones en bloques de 10 con edad inicial de 5 a 95 años.
- **21-23 dic [DS]:** solo corría el primer bloque. Cómo apagar la ruleta rusa.
- **26-27 dic [DS]:**
  - lluvia de ideas para la introducción ("Maslow y Macondo");
  - escenario de ultrarricos y pobreza masiva;
  - **intermediación con margen**, que dio origen al mercado de Seguridad.
- **27-28 dic [DS]:** **panel de control inicial** con los parámetros.
- **30 dic [DS]:** el analizador detectaba más de las 100 simulaciones hechas.

## Ene 2026: la crisis de mortalidad

- **3-5 ene [DS]:** errores del analizador (Tk no funciona en PyCharm) y definición de la esperanza de vida.
- **6-7 ene [DS, CL]:** causa de muerte y contadores corregidos, con la energía extraída y recibida.
- **8 ene [DS, GPT]:**
  - **se adopta el motor de búsqueda de recursos de NetLogo en Python**;
  - comparación de cómo se intercambia Seguridad en cada versión.
- **9-11 ene [DS]:** revisión de 10 simulaciones de prueba con contadores en cero.
- **12 ene [DS, CL]:** motor NetLogo en Python (+577 líneas). Por la tarde, **extinción masiva**.
- **13-16 ene [DS]:**
  - el 95 % moría antes del día 1,000;
  - ¿tienen padres los menores de 15 al inicio?;
  - morían en masa antes del día 210.
- **17-22 ene [DS, GPT, CL]:**
  - **rediseño de mortalidad y reproducción**;
  - comparación con NetLogo;
  - **el usuario detecta que evaluar la muerte cada 7 días acumula el riesgo** y pide que se acumule a propósito;
  - se desactiva el factor de crías en la muerte.
- **22-23 ene [GPT]:** no había amigos en los archivos; nacían 43 antes del día 35 y luego casi ninguno.
- **25 ene [GPT]:** gráfica de edad contra población y el "atractor demográfico infantil".
- **26 ene [GPT]:** factor φ en el riesgo, calibrado con tres corridas (φ = 4).
- **27-28 ene [GPT, DS, CL]:**
  - no se reproducían;
  - arquitectura en cascada, que dio vidas cortas;
  - la reproducción se evalúa al final de cada paso.
- **29 ene [CL]:** poda mayor y nacimiento de **Rₘ y Rᵣ** (riesgo de muerte y de reproducción).
- **30 ene [GPT]:** se quita la regla falsa de que P(muerte) + P(reproducción) = 1.

## Feb-mar 2026: Rₘ y Rᵣ, filtros y nube

- **1-6 feb [DS, CL]:**
  - estabilización de Rₘ y Rᵣ: signo de los factores, truncamiento y sincronía del registro;
  - el reporte de probabilidades se genera con la misma cadencia que el cálculo.
- **10-11 feb [DS]:**
  - registro de factores cada 7 días;
  - la regeneración de renovables seguía fija como en NetLogo.
- **12-15 feb [DS]:**
  - **filtros duros protectores** de la muerte;
  - la condición pasa de "y" a "o";
  - "están muriendo más y no nacen".
- **14 feb [DS]:** diagrama de flujo de NetLogo y de Python.
- **16 feb [DS]:** revisión de la **narrativa** del programa contra el código.
- **17-18 feb [DS]:**
  - qué partes del código entran en la tesis;
  - integración de los archivos LaTeX;
  - el factor de edad.
- **19 feb [DS]:**
  - bug de la regeneración (tasa = 1 − NeedsGrowthFactor);
  - encabezados con los parámetros usados.
- **15-17 mar [CL]:** infraestructura para Google Cloud.
- **17-18 mar [GEM]:** ajuste de Gompertz a la caída de la población (de 100 a 0).
- **20 mar [DS]:** varias instancias del simulador en una máquina virtual de Google Cloud.
- **23 mar [DS]:** el analizador integrado no leía las salidas del simulador optimizado.
- **24 mar [GPT, DS, GEM]:**
  - actualización de la presentación con resultados;
  - conclusiones para COMECSO X: "¿Qué nos dice el MBA sobre las necesidades humanas?";
  - presentación "COMECSO-X Maslow" del 26 mar (Drive).

## Mar-jul 2026: simulaciones en la nube y regreso al código (Claude.ai)

Fuente **[CAI]**: las conversaciones del proyecto en Claude.ai (exportación del 17 dic), sobre todo "Maslow (no Code)", "Maslow2" y "Maslow3".

- **8 mar [CAI]:** interpretación de los resultados del programa de análisis.
- **15 mar [CAI]:** "necesito hacer algunos cientos de simulaciones"; una sola tardaba demasiado en la laptop HP de 8 GB. Se decide usar una **máquina virtual de Google Cloud**.
- **16-19 mar [CAI]:**
  - errores de procesos paralelos en la nube;
  - se pedían de 100 a 1,000 simulaciones y solo corrían unas 30;
  - revisión de la configuración de la máquina.
- **20 mar [CAI]:** el analizador integrado se adapta al simulador optimizado del 17 mar.
- **21-23 mar [CAI]:** sesiones de más en la máquina virtual; cómo saber cuántas simulaciones corren y cómo ver su salida.
- **24-26 mar [CAI]:**
  - el analizador lee los archivos por simulación;
  - la presentación de COMECSO se ajusta a 20 minutos;
  - cómo se calcula la esperanza de vida del archivo de salida.
- **31 mar-6 abr [CAI]:** se repetían días en una misma sesión. Programa que lee la bitácora de avance.
- **11 abr [CAI]:** las simulaciones tardaban demasiado. Se detienen recuperando lo generado y se apaga el cobro de Google Cloud.
- **14 abr [CAI]:** ¿el analizador procesa todos los archivos?
- **26-27 abr [CAI]:** revisión y completado de la tesis con los resultados del análisis.
- **14 may [CAI]:** correcciones del usuario: el número de réplicas en "4.1.1 Tamaño muestral" no coincidía con los datos.
- **6 jul [CAI]:** "He olvidado lo que he trabajado y necesito retomar". Resumen de cada programa y lista de cambios.
- **7-10 jul [CAI]:**
  - optimizaciones para acelerar las simulaciones (OPT-1 en adelante);
  - el usuario cuestiona la conclusión de que fueron inútiles.
- **11-12 jul [CAI]:**
  - diseño de escenarios con edad objetivo de 5 y 25 años ("la dinámica con adultos puede ser más rica");
  - E2 con KillSwitch encendido, porque E1 se corrió apagado.
- **13 jul [CAI]:** guía de análisis con carpetas por escenario.
- **15 jul [CAI]:** el ERP (error relativo de predicción) se calculaba sin la referencia censal cargada.
- **16-17 jul [CAI], "Maslow2":** una sola tabla integra los reportes de E1 con 5 y 25 años. Se pide un texto más claro.
- **18 jul [CAI]:**
  - la lista de amigos se ordena por el último contacto;
  - "Amigo nuevo desplaza viejo" puede borrar un vínculo sano, así que se desplaza al menos sano;
  - **el cupo de amistades (Dunbar)**.
- **19-21 jul [CAI]:**
  - corrida completa de prueba;
  - **preocupación por crecimiento exponencial**;
  - medición de la energía y la seguridad del sistema.
- **22-23 jul [CAI]:** ¿se activa el cupo de Dunbar? Se recuerda la idea de "los lobos de la isla" (Isle Royale, Vucetich) para el equilibrio.
- **29-30 jul [CAI]:**
  - **qué postulados de Maslow no cumple el simulador** (*A Preface to Motivation Theory*);
  - la autorrealización falta del todo;
  - un reinicio de las computadoras detuvo E1 y E2.
- **30-31 jul [CAI], "Maslow3", [CL]:**
  - se retoma con el HANDOFF de pendientes;
  - **empieza el trabajo en Claude Code**;
  - Tanda 1 del HANDOFF;
  - diseño 2×2 de la extinción;
  - el sorteo de muerte se dispara con probabilidad (FIX-AC).

## Ago 2026: la extinción (Claude Code)

Fuente **[CL]**: el changelog y git, que dan el detalle técnico de cada día.

- **1-2 ago [CL]:**
  - el sorteo de reproducción solo entre quienes están en edad fértil (FIX-AD);
  - arregla el embudo pero no evita la extinción.
- **3-4 ago [CL, CAI]:**
  - mortalidad por una curva logística contra la población semilla (FIX-AE);
  - por primera vez la población sobrevive sin protección artificial;
  - **91 % de las muertes ocurrían entre los 5 y los 18 años**;
  - el usuario pide anclar las referencias a la población semilla y a la viva.
- **5-6 ago [CL]:**
  - reproducción por logística (FIX-AF);
  - la validación larga crece de forma explosiva y se detiene a mano.
- **7-8 ago [CL]:** compraventa de Seguridad verificada contra el NetLogo original.
- **10 ago [CL]:**
  - control de versiones con git;
  - renovables en "paquetes" (rendimientos acelerados);
  - extinción a los 688 días, analizada.
- **11-12 ago [CL]:**
  - evaluación directa, sin acumular;
  - P(reproducción) = 1 − P(muerte);
  - Social y Estima separados de la Energía;
  - Social nunca era la necesidad activa.
- **13-14 ago [CL]:** cascada de cuidado para menores de 12 (padres, hermanos, amigos, extraños) y bono al donador.
- **15 ago [CL]:**
  - **bug del vector de edades compartido entre semillas** (cada semilla pasa a su propio proceso);
  - variantes de la comparación por edad.
- **16 ago [CL]:**
  - "referencia más cómoda" y "cohorte anterior";
  - **primera corrida que no se extingue en 30 años**;
  - población mínima viable.
- **17 ago [CL]:**
  - bandas de edad suavizadas;
  - `bandas_comoda` queda como línea base;
  - Tanda 2 (vínculos, trayectos, ponderación jerárquica).
- **18-19 ago [CL]:** población mínima viable en el Analytics y diseño del OFAT en la tesis.
- **23 ago [CAI]:** qué sirve para la tesis de la recalibración de *Limits to Growth* (Nebel 2023).

## Sep-nov 2026: OFAT, mercado de seguridad y tesis

- **23-28 sep [CL]:**
  - el OFAT del 19 ago se reorganiza y se versiona;
  - reportes por escenario;
  - corrección del malentendido sobre el valor p y la potencia estadística.
- **2-4 oct [CL]:**
  - guía de análisis;
  - **compraventa de Seguridad corregida y mercado con vendedor guardaespaldas**;
  - las 180 corridas anteriores deben repetirse.
- **9-10 oct [CAI]:** revisión del bono por donación desarrollado en Claude Code.
- **13 oct [MEM]:** interruptores de τ y del recargo. Hallazgo: la seguridad colapsa en corridas de 20,000 días.
- **15 oct [MEM]:** se lanza el **OFAT definitivo**, con 1,547 corridas.
- **27 oct [MEM]:** preguntas P21-P30, una por cada escenario E2-E11 contra E1.
- **1 nov [MEM]:** el OFAT queda completo: 2,087 corridas en 8 bloques (A-H).
- **4 nov [CAI]:** **guía de estilo de redacción** del autor, a partir de sus propios mensajes.
- **8-11 nov [CAI]:** correcciones del usuario a la tesis (`tesis_con_correcciones.docx`).
- **14 nov [MEM]:** se quita "Actores Teóricos" del Marco Teórico. Tabla teoría contra implementación.
- **17 nov [CAI]:** **todo el proyecto pasa de la computadora vieja (LapChica, usuario alter) a LapGrande**.
- **18-19 nov [CL]:** homofilia por necesidad (P39) en LapGrande.
- **20 nov [MEM]:** Capítulo 5 con las 2,087 corridas, y Capítulo 4 alineado al lote.
- **23-24 nov [CL]:** preguntas corregidas, muertes adultas y revisión completa del simulador (REV-1 a REV-7).
- **25 nov [CAI, CL]:**
  - lo que la tesis dejó para "más adelante" se lleva al simulador;
  - la dote pasa a la base;
  - la velocidad baja desde los 33.5 años;
  - vínculo emergente.
- **26-27 nov [CL]:**
  - escenarios E27-E35;
  - consumo de 0.18 en proporción 5:4:3:2;
  - herencia de umbrales;
  - la línea base se extingue en 30-45 años.
- **28 nov [CL]:** Social y Estima sin tope; rediseño del intercambio.
- **29-30 nov [CL]:**
  - por qué casi ningún niño llega a los 15 años;
  - consumo según la edad verificado en FAO 2004;
  - comparación por franjas vecinas.

## Dic 2026: motores de probabilidad, calibración y tres modelos

- **1 dic [CL]:**
  - nueva línea base con franjas vecinas y factor de edad;
  - hacinamiento según Sphere, en la misma celda;
  - celda como regla de Sugarscape.
- **2 dic [CL]:**
  - **motor de probabilidades sin la división entre 52**;
  - vara compuesta y logística calibrada;
  - primera ronda de calibración nocturna.
- **3 dic [CL, MEM]:**
  - motores calibrados en la base: REPRO_C −16, infertilidad posparto de 694 días, menores básica;
  - rondas 5 y 6.
- **4 dic [MEM]:** el usuario pide un motor emergente, sin anclaje forzado a Siler o a Gurven; el anclaje queda como interruptor.
- **6 dic [MEM]:**
  - plan de ramas: la vara cómoda se archiva;
  - varas combinadas y rama sin motor de muerte en paralelo;
  - Laplace descartado.
- **7 dic [CL]:**
  - rondas 18 a 21;
  - costo real del parto, exigencia en cascada;
  - **rama monoanclada**.
- **8 dic [CL]:**
  - reproducción sin sorteo (rama sin motor);
  - **PIB per cápita** y umbrales que siguen al PIB.
- **9 dic [CL, MEM]:**
  - PIB real y precios en días de trabajo;
  - el costo del parto en el umbral de la madre;
  - el usuario espera de la monoanclada "una tabla para cada valor de k".
- **10 dic [CL]:** NeedsGrowthFactor separado en cuatro parámetros, gestación real y productividad laboral.
- **11-13 dic [CL]:**
  - dote apartada al concebir;
  - los muertos salen de la memoria;
  - olvido 0 contra 0.00041.
- **14 dic [CL]:**
  - ajustes a la amistad y la memoria;
  - cupo solo sobre el corte del 90 %;
  - **líneas base por rama**;
  - el listado de pendientes pasa a `docs/pendientes.md`.
- **15 dic [CL]:**
  - **amistad de un solo lado** y líneas base sin cupo;
  - causa de cada nacimiento fallido;
  - ahorro anticipado para el parto.
- **16 dic [CL, MEM]:**
  - ciclo reproductivo, herencia y muertos fuera de las cuentas;
  - energía esperada real;
  - **monoanclada: barrido de k**.
- **17 dic [CL]:**
  - **nuevo enfoque de tres modelos** (bianclada calibrada a 1 % de crecimiento, monoanclada por k, sin motor) con OFAT en las tres;
  - limpieza de corridas;
  - edad al último hijo (corte en 55, solo para validar);
  - literatura descargada;
  - borrador del OFAT;
  - esta bitácora.

Fuente **[MEM]**: notas de memoria de Claude Code, para los días sin entrada en el changelog.


## 17 dic 2026: niveles del OFAT tomados de la literatura

- **Propuesta (Claude, aceptada para explicarse en la tesis y en la bitácora):** donde la literatura da un rango, los niveles del OFAT salen de ese rango y no de multiplicar por 3 o dividir entre 3.
- **Primer caso, la infertilidad posparto:**
  - Kaplan et al. (2000, Tabla 1) dan intervalos entre nacimientos de 37.6 meses (Ache), 45.1 (Hiwi) y 41.3 en promedio.
  - En el marco de Bongaarts (1978), el intervalo es la infertilidad posparto más 18.5 meses fijos: 7.5 de espera a la concepción, 2 de pérdidas y 9 de gestación.
  - Por eso la infertilidad queda en 19.1 meses (Ache), 26.6 (Hiwi) y 22.8 (promedio).
  - Con meses de 30.44 días (365.25 ÷ 12), son **581, 810 y 694 días**. El 694 es el valor base del modelo.
  - El primer borrador decía 594 y 822 días: era una conversión equivocada y se corrigió el mismo día.

## 17 dic 2026: literatura reunida (antes `docs/literatura/INDICE.md`)

Las 95 referencias de `referencias.bib` se buscaron en OpenAlex y en sitios de autores. Los PDF viven en `docs/literatura/` y no van a git, porque tienen derechos de autor.

- **En disco (17):** RobertsDunbar2015, Robbins2011, Stokes2024, Lorenz2005, FerrerCarbonell2005, Newman2003, DaniKodandaramaiah2017, Stewart1973, Gurven2007, FAO2004, Burstedde2001, Kaplan2000, Grimm2005, Jukic2013, KonnerWorthman1980, Almaatouq2016, Karst1987 (reseña de Schofield).
- **En Drive, carpeta Maslow/Artículos (11):** Maslow1943, WilenskyRand2015, CIPRES1990, epstein1996growing, Hagerty1999, Dyatlov2020, Foramitti2023, Batty1974, Piao2025AgentSociety, Bauman2009, Shannon1948.
- **Schofield 1985:** sin escaneo. Sus ecuaciones se citan desde FAO 2004, Tabla 5.2, que las conserva.
- **Libros, páginas web y documentos institucionales:** sin PDF de artículo. Se citan por su ficha.
- **Sin acceso abierto (28), con DOI:** Gompertz1825 (10.1098/rstl.1825.0026); Hardin1968 (10.1126/science.162.3859.1243); Rotella2021 (10.1037/amp0000862); MannWhitney1947 (10.1214/aoms/1177730491); Grimm2006 (10.1016/j.ecolmodel.2006.04.023); Vucetich2012; CluttonBrock1991 (10.2307/5305); Robbins2017 (10.1016/j.biocon.2017.07.015); Capen1971 (10.2118/2993-PA); Thaler1988 (10.1257/jep.2.1.191); HegselmannKrause2002; Shaffer1981 (10.2307/1308256); MarinBeluffi2018; Williams1966 (10.1086/282461); Diener1999 (10.1037/0033-2909.125.2.276); HollandMiller1991; Lachman2004 (10.1146/annurev.psych.55.090902.141521); SmithFretwell1974 (10.1086/282929); Kottusch2009; Leiter1982 (10.1152/ajpendo.1982.242.4.E254); Volk2013 (10.1016/j.evolhumbehav.2012.11.007); Spitz1945 (10.1080/00797308.1945.11823126); Allison1982 (10.2307/270718); Siler1979 (10.2307/1936612); Putter2007 (10.1002/sim.2712); KaplanMeier1958 (10.1080/01621459.1958.10501452); Bongaarts1978 (10.2307/1972149); BeckerLewis1973 (10.1086/260166).
