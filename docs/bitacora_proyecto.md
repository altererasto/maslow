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
- Las conversaciones con Claude.ai faltan. Se agregan cuando llegue la exportación.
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

## Abr-dic 2026

Este periodo se trabajó en Claude.
- El changelog y git ya lo registran por día, desde la Tanda 1 del 30 jul 2026 hasta hoy.
- Se resume aquí cuando llegue la exportación de Claude.ai.
