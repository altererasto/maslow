# HANDOFF — Pendientes y decisiones al 4 ago 2026 (compactado)

**Edgar Erasto Rodríguez Martínez — MCC UACM**
**Sustituye a la versión anterior de este mismo archivo.** Esta es la versión compactada de una sesión larga — resume decisiones y resultados, no reconstruye el razonamiento paso a paso (eso está en `changelog_maslow_v3.md`, que sí lo conserva completo, fecha por fecha).

---

## 1. Dónde estamos

- **Tanda 1, la investigación de la extinción, FIX-AC, FIX-AD:** completos y documentados. Conclusión central de esa fase: el sistema de mortalidad/reproducción por ranking (comparar a cada agente contra el percentil de la población VIVA actual) no puede responder a que las condiciones generales mejoren o empeoren — el promedio siempre ronda 0.5 por construcción matemática. La protección de muerte era el único mecanismo absoluto del sistema.
- **FIX-AE (mortalidad por logística sobre razones contra la población semilla): implementado, activo solo si se enciende el interruptor `FIX_AE_MORTALIDAD_LOGISTICA` (default apagado).** Cada agente compara sus 4 satisfactores contra la MEDIANA CONGELADA de la cohorte fundadora (no la población viva actual), en una razón (`estado_actual ÷ típico_de_la_semilla`), las 4 razones se multiplican (en log-espacio, matemáticamente lo mismo pero con magnitudes comparables), más protección de familia/amistad y riesgo por número de hijos, todo anclado a la misma semilla. Sin parámetros calibrables nuevos. `edad_factor` se sacó por completo (para que cualquier relación edad-mortalidad sea resultado emergente, no programada — importante para el eventual ajuste a Gompertz).
- **Resultado del rediseño: cumple su objetivo.** Con protección apagada, bajo el sistema viejo la población se extinguía en ~8 años simulados. Con FIX-AE, tres semillas de prueba (sin límite de ticks) sobrevivieron 126, 133 y 202 años — dos se extinguieron solas al final, una la detuvimos nosotros con población todavía viva. Pregunta abierta (sin resolver, marcada como línea de investigación futura ya en la tesis, capítulo de conclusiones): ¿la extinción es inevitable a muy largo plazo, o hay casos que se sostienen indefinidamente? Hace falta más tiempo de cómputo para saberlo.
- **Reproducción NO se tocó** — sigue con el sistema de ranking de siempre (comparación contra el percentil de la población viva).

## 2. El hallazgo grande de hoy: los adolescentes mueren muchísimo, y ya sabemos por qué

Probando el ajuste a mortalidad-por-edad (tarea 9) con datos reales, apareció una anomalía: 9 de cada 10 muertes concentradas entre 5 y 18 años. Investigado a fondo, con datos, no con supuestos:

1. **No es porque estén peor que sus compañeros.** Los adolescentes que mueren se ven casi idénticos (en comida, seguridad, vida social) a los adolescentes que siguen vivos. No mueren de una carencia visible — algo muy distinto a los adultos jóvenes, que sí mueren con la seguridad completamente agotada en 9 de cada 10 casos.
2. **Causa real, confirmada con una prueba directa:** los cuatro satisfactores de la fórmula (sobre todo autoestima, vida social y seguridad) empiezan altos al nacer —un "regalo" inicial— y se gastan con el tiempo; hace falta tiempo y esfuerzo propio (amistades, logros) para reconstruirlos. Los bebés todavía viven del regalo inicial (por eso casi no mueren). Los adolescentes ya lo gastaron y todavía no han construido el suyo. La fórmula los compara contra el típico de la población fundadora, que en promedio tenía 25 años — así que a los adolescentes siempre les toca perder esa comparación, sin que sea culpa suya ni señal real de estar mal.
3. **Se descartó que "tener hijos jóven" fuera la causa principal:** dividimos a los adolescentes en con-hijos y sin-hijos y ambos grupos mueren mucho (570 y 455 por cada mil respectivamente) — mucho más que cualquier grupo adulto (220-350). Tener hijos joven suma un poco de riesgo extra, pero no es la explicación de fondo.

**Consecuencia práctica:** arreglar solo "quién se reproduce" (ver FIX-AF abajo) ayudaría poco — el problema de fondo está en cómo la fórmula de mortalidad compara a los jóvenes contra un estándar de adulto, no en la reproducción.

## 3. Decidido, NO implementado — dos piezas pendientes, en este orden

### FIX-AF (reproducción por logística) — decidido, congelado hasta que se resuelva §4

Misma estructura que FIX-AE: razones contra la semilla congelada, producto en log-espacio, logística sin parámetros nuevos, `edad_factor` retirado de la fórmula (misma razón metodológica que en muerte). La ventana 12-55 años se conserva pero como **requisito de entrada** (compuerta binaria), no como término que suma o resta puntos — así se evita que el sistema "obligue a que alguien gane" el sorteo aunque nadie esté listo, que es el defecto de fondo del ranking (la probabilidad es una posición relativa, así que siempre hay un primer lugar en la fila, exista o no alguien realmente apto). Interruptor propio, apagado por defecto.

**Instrucción explícita del usuario: NO tocar el código de reproducción todavía.** Motivo: no invalidar las tres corridas largas de FIX-AE-solo que ya se analizaron.

### Comparación por cohorte de edad (nueva, discutida hoy, NO implementada, sin nombre de FIX asignado todavía)

En vez de comparar a cada agente contra el típico de TODA la población fundadora (como hace FIX-AE hoy), compararlo contra el típico de fundadores **de su misma edad**. Aplicaría a los 4 satisfactores (Energy parece no necesitarlo tanto — más plano por edad — pero se decidió aplicar parejo a los 4 para no tener una regla distinta por satisfactor sin buena razón) y probablemente a familia/amistad/hijos también.

**Decisiones de diseño ya tomadas en la conversación, pendientes de implementar:**
- Sigue siendo la fórmula de razón (`estado_actual ÷ típico`) que ya usa FIX-AE — no es un mecanismo nuevo, es refinar el denominador.
- El "típico" debe seguir viniendo de la **población fundadora congelada**, nunca de la población viva actual — si se compara contra los vivos de ahorita, se pierde la propiedad central de FIX-AE (responder a condiciones absolutas, no a comparación relativa).
- **Riesgo detectado y sin resolver:** con solo 100 fundadores repartidos en varios grupos de edad, cada grupo tendría pocos datos — un "típico" poco confiable. Juntar grupos de edad para tener más datos podría desvirtuar el esquema (compararía edades distintas entre sí otra vez, aunque menos mal que hoy).
- **Propuesta que quedó sobre la mesa, sin decidir:** en vez de agrupar en cajas de edad fijas, comparar a cada agente contra los 100 fundadores completos, pero dándole más peso a los que tienen una edad parecida — usa todos los datos, mantiene precisión por edad, evita el dilema de "grupos finos con poca confianza" contra "grupos anchos que mezclan edades distintas". Alternativa mencionada: generar una muestra de calibración aparte, más numerosa, solo para calcular los "típicos" (sin agregar esos agentes a la simulación real) — no fue la opción recomendada.

## 4. Orden de trabajo para cuando se retome

**Decidido 2026-08-04 (tarde), ambas preguntas de §3 ya resueltas:**
1. **Las tres semillas largas de FIX-AE-solo (126, 133, 202 años) son suficientes — no hace falta correr más antes de seguir.**
2. **Se implementa primero la comparación por cohorte de edad** (afecta la fórmula de muerte que ya existe, FIX-AE), **antes que FIX-AF** (reproducción, que sigue sin tocarse).

**Sigue abierto, sin resolver — es lo primero que hay que cerrar antes de escribir código:**
- La forma final de la comparación por cohorte de edad. Propuesta del asistente, discutida pero NO confirmada explícitamente por el usuario como la forma final: en vez de grupos de edad fijos (pocos fundadores por grupo, poco confiables) o juntar grupos (desvirtúa la comparación), comparar a cada agente contra los 100 fundadores completos, ponderando más a los que tienen edad parecida — usa todos los datos, mantiene precisión por edad. Alternativa mencionada y no recomendada: muestra de calibración aparte, más numerosa, solo para calcular los "típicos". **Falta la confirmación explícita de cuál de estas formas se implementa antes de tocar código** — mismo protocolo que se siguió con FIX-AE ("antes de implementar, muéstrame la fórmula completa").

**Una vez confirmada la forma:**
3. Implementar la comparación por cohorte de edad.
4. Correr piloto(s) de validación.
5. Retomar FIX-AF (reproducción) — sigue congelado hasta este punto.
6. Retomar las tareas menores que quedaron completas hoy (ver §5) solo si aparece algo nuevo que las toque.

## 5. Ya hecho hoy (no repetir)

- Tareas 7 (consolidar edad 12-55 en `adultos_reproductivos`), 8 (registrar los 5 interruptores en pantalla y en el CSV de parámetros — incluido `FLUSH_CADA_TICKS`/`STOP_SIGNAL_FILE`, que tampoco estaban) y 9 (Gompertz del analytics cambiado de curva de población a mortalidad por edad, con tasa ajustada por exposición) — completas.
- Las 20 réplicas OFAT viejas — archivadas en Google Drive, renombradas, no comparables tras el rediseño.
- `normalizacion_tipo`: default cambiado a `"percentiles"`; se encontró y corrigió un bug donde ese cambio de default no surtía efecto en `run_simulation_optimizada` (tenía su propio valor por defecto duplicado).
- Instrumentación nueva en el simulador, todas activas siempre (no dependen de interruptores): `exposicion_edad_S*.csv` (población viva por franja de edad, cada tick), `exposicion_edad_hijos_S*.csv` (lo mismo, partido por con/sin hijos), `perfil_muerte_S*.csv` (satisfactores exactos de cada muerte), `perfil_vivos_por_edad_S*.csv` (mediana de esos mismos valores entre los vivos, cada 100 ticks).

## 6. Notas de contexto

- Entorno funcional: `C:\Users\alter\Desktop\.venv2\.venv\Scripts\python.exe`.
- **El usuario pidió explícitamente explicaciones sin tecnicismos, en lenguaje humano, en el chat** — esta preferencia es más fuerte que la costumbre previa de respuestas técnicas breves; sigue aplicando "breve y concreto" pero ahora también "sin jerga". Los documentos de trabajo (este HANDOFF, el changelog) pueden seguir siendo técnicos.
- El usuario revisa con mucho cuidado y corrige activamente conclusiones apresuradas — varias veces en esta sesión una hipótesis mía quedó descartada al probarla con datos reales (la predicción de paridad Rr/(Rm+Rr), "tener hijos jóven es la causa principal"). Instrumentar y verificar antes de afirmar, siempre.
- Detalle menor, decidido dejar como está (no tocar): la asignación de amigos al arrancar la simulación usa "edad≥12 sin techo", distinto del rango 12-55 consolidado en el resto del archivo — es un mecanismo social, no reproductivo, y el usuario decidió no unificarlo.
