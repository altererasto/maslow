# Optimización general: objetivos y alcances (análisis, sin ejecutar)

16 dic 2026. Encargo del 4 dic: "se está haciendo demasiado complejo... optimizar todo el trabajo, tanto del simulador, como del analytics como de la tesis". Aquí solo se analiza qué se haría. No se cambió nada.

Cifras "medidas" = contadas hoy en los archivos. Cifras "deducidas" = juicio a partir de esas cuentas.

## 1. Tamaño actual (medido)

| Pieza | Tamaño |
|---|---|
| Simulador (`20261015_MaslowSimulacion_optimizado.py`) | 16,767 líneas, 257 funciones |
| Parámetros del simulador (DEFAULT_PARAMS) | 161, de los cuales 79 son interruptores sí/no |
| Interruptores apagados en las tres líneas base vigentes (166 monoanclada, 170 bianclada, 159 sin motor) | 22 |
| Interruptores encendidos pero sin efecto (dependen de otro apagado) | 5 (costo del parto, costo en el umbral, tres variantes del cupo) |
| Analytics (`20261027_maslow_analytics_integrado.py`) | 8,354 líneas, 192 funciones |
| Tesis (`main.tex`) | 2,490 líneas, unas 57 mil palabras con código LaTeX |
| Changelog | 3,676 líneas |
| Carpetas en `resultados_simulacion` | 367 |
| Versiones viejas del simulador en `programas` | 2 (20260729 y 20261002) |

Los 22 apagados en las tres: ABUNDANCIA_LOCAL, AMISTAD_MUTUA_POSITIVA, COSTO_MOVIMIENTO_VECTORIAL, CUPO_AMISTAD_ACTIVO, CUPO_SIN_DESPLAZAR_AL_FORMAR, ConcentratedResources, ConcentratedStart, DESTINO_ANTICIPA_CELDA, DIVISION_SEMANAL_52, FIX_AD_REPRO_RESTRINGIDA_EDAD, FIX_Y_PROTECCION_ACTIVA, GenerateGraphs, KillSwitch, LAPLACE_SATISFACTORES, MuerteNormal, PAQUETES_RENOVABLES, PUNTO_NEUTRO_EDAD, RAZON_LOCAL_ABSOLUTA, RENOVABLE_POR_UNIDAD, ReproduccionSexual, TAU_PARCHES_FIJO, TECNOLOGIA_AGENTE_FIJA.

No todos son código muerto (deducido): GenerateGraphs, ConcentratedStart y ConcentratedResources son opciones de escenario que pueden usarse en los lotes. Los demás son experimentos descartados (Laplace, punto neutro, razón local, abundancia local, entre 52) o arreglos viejos sustituidos (FIX-Y, FIX-AD). A esto se suman los modos no usados de los parámetros de texto (por ejemplo la memoria viva y el logaritmo con piso), que no entran en la cuenta de 22.

## 2. Objetivos propuestos

1. **Que el simulador diga solo lo que el modelo hace.** Quien lea el código, o la tesis, no debe tropezar con ramas que ninguna corrida vigente usa.
2. **Que la tesis describa el modelo que corrió en los lotes, y nada más.** Hoy el Capítulo 4 (Metodología) y el 5 (Resultados) mezclan el motor del lote OFAT de 2,087 corridas con el actual.
3. **Que el Analytics produzca solo las salidas que la tesis usa**, en carpetas claras.
4. **Que cualquier cosa quitada se pueda recuperar.** Nada se borra: lo descartado se archiva (git ya guarda todo).

## 3. Alcance

**Entra:**
- Simulador: retirar las ramas de los interruptores descartados, dejando el valor que usan las líneas base. Juntar las cuentas repetidas (por ejemplo, las varias medianas de hijos).
- Analytics: retirar funciones de rondas cerradas que ya no alimentan la tesis ni la pizarra.
- Tesis: alinear el Capítulo 4 con las líneas base finales, rehacer el 5 con los lotes, mover lo descartado a un anexo de "diseños probados y descartados" (que además es el árbol de diseño, pendiente D4).
- Repositorio: ordenar la raíz (archivos de pruebas de pandoc, copias en base64) y archivar las versiones viejas del simulador.

**No entra:**
- Cambiar resultados. Toda limpieza del simulador debe pasar la prueba de identidad (mismos archivos de salida con la misma semilla) en las tres líneas base.
- Cambiar el diseño del modelo (eso es afinar, no optimizar).
- Borrar corridas o carpetas de resultados sin tu confirmación.

## 4. Riesgos (deducidos)

- **Quitar un interruptor que alguna corrida vieja necesita para reproducirse.** Se resuelve con una etiqueta de git antes de limpiar: el código viejo queda recuperable con un comando.
- **La prueba de identidad solo cubre las tres líneas base.** Los escenarios de los lotes que usen opciones no incluidas en ellas (por ejemplo ConcentratedStart) necesitan su propia prueba.
- **Limpiar la tesis antes de tener los lotes** obliga a reescribir dos veces el Capítulo 5.

## 5. Cuándo hacerla (recomendación)

1. **Simulador: antes de los lotes.** Así los lotes corren con el código limpio y la tesis describe exactamente ese código. Si se limpia después, el código descrito no sería el que produjo los resultados.
2. **Analytics: después de los lotes**, cuando se sepa qué salidas usa el Capítulo 5.
3. **Tesis: al final**, junto con el Capítulo 5 y el diagrama de flujo.

## 6. Tamaño del trabajo (estimado)

- Simulador: quitar unas 20 ramas descartadas, quizá entre 1,500 y 3,000 líneas, más la prueba de identidad. Es una estimación, no una cuenta.
- Analytics: depende de cuántas salidas use el Capítulo 5. Sin estimar todavía.
- Tesis: la parte grande es reescribir el Capítulo 5, que de todos modos ya estaba pendiente.

## 7. Señal para empezar

Sigue vigente la regla del 4 dic: no se empieza hasta que el usuario lo indique.
