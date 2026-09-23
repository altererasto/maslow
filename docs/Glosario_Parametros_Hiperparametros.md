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
| `MAX_TICKS` / `LIMIT_BY_MAX_TICKS` | 3000 / True | Límite de duración de la corrida |
| `edad_objetivo` (arg. de función, no en el dict) | 40.0 | Edad promedio inicial de la población |
| `KillSwitch` | True | Extracción competitiva entre agentes activada/desactivada |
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
| `MUERTE_SOLO_ENERGIA` | False | Mortalidad depende únicamente de energía, no de los 4 satisfactores |
| `TRANSMUTATION_SWITCH` | True | Permite o no la vía de transmutación de Energy a Security |
| `MuerteNormal` / `MuerteProb` | False / True | Mecanismo de muerte: curva Kaplan-Meier fija vs. probabilidad dinámica |
| `ReproduccionSexual` | False | Reproducción sexual (inactivo por defecto — ver §5) |
| `MaxCrias` | 0 | Límite de hijos por agente (0 = sin límite) |
| `STOCK_INICIAL_FUNDADORES` | 1.0 | Multiplicador de la dote inicial de fundadores vs. nacidos (pensado para un OFAT futuro) |

## 2. Hiperparámetros de calibración interna (ajustan cómo funciona un mecanismo)

| Nombre | Default | Mecanismo que calibra |
|---|---|---|
| `NeedsGrowthFactor` | 1.0E-4 | Qué tan rápido sube el umbral personal de satisfacción al satisfacerse (Escalada Hedónica) |
| `UMBRAL_INTERACCIONES` | 5 | Umbral fijo de interacciones (solo si `UMBRAL_AMISTAD_TIPO="fijo"`) |
| `SocialBoost` | 20 | Impulso social por interacción |
| `disminucion` | 0.05 | Tasa de disminución de recursos/costo |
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
| `DENSITY_PENALTY_SECURITY_MAX` / `_SOCIAL_MAX` | 30.0 / 20.0 | Penalización máxima por hacinamiento |
| `DENSITY_SPEED_REDUCTION_MAX` | 0.4 | Reducción máxima de velocidad por hacinamiento |
| **`peso_inicial` / `peso_muertes`** *(no está en `DEFAULT_PARAMS` — hardcoded en `get_esperanza_vida_efectiva`, línea ~8606)* | 0.3 / 0.7 | Mezcla entre referencia inicial y promedio histórico de muertes — el precedente de "memoria" discutido, hoy sin efecto real (función bypaseada) |
| **Factores de vínculo** *(hardcoded en `interact()` y `_evaluar_destino()`)* | ninguno=1.0×, amigos=1.5×, hermanos=1.75×, padre/hijo=2.0× | Cuánto pesa cada tipo de relación en transferencias e interacciones |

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
