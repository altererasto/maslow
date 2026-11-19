# Diseño de parches y tecnología (versión 9, 10 oct 2026) — DISEÑO CERRADO

*Cómo leer este documento:* en todas las tablas con números, el encabezado de cada columna dice **Símbolo — nombre (unidades)**. Textos de referencia: *Colapso* (Diamond) y *La Singularidad Está Cerca* (Kurzweil); las líneas citadas son las del texto convertido para búsqueda. **Nada de esto está implementado.**

## 1. Qué estamos decidiendo

El modelo tiene dos tipos de terreno ("parches"). Los **renovables** dan **energía** (comida, agua) y se reponen solos. Los **no renovables** dan **seguridad** (herramientas, refugio), no se reponen y, al agotarse, pasan a una **era** nueva donde extraer cuesta más. Se decide: (1) cómo se repone un renovable; (2) cómo la tecnología hace rendir más cada unidad; (3) quién tiene esa tecnología; (4) cuánto sube el costo de la seguridad por era; (5) cómo crece el costo de vivir.

### 1.1 Lo ya decidido

| # | Tema | Decisión | En lenguaje ciudadano |
|---|---|---|---|
| 1 | Reposición de renovables | Curva en S con r₀ = 4·g/K; capacidad y reposición **no cambian** con la era; la última unidad no se extrae | Se recupera despacio cuando casi se acabó y más rápido a medias; nunca se agota del todo; una era nueva no hace que la naturaleza produzca más |
| 2 | Qué mejora la tecnología | Cuánta energía da cada unidad de renovable, T(ℓ) | La misma cosecha alimenta más |
| 3 | Quién la tiene | Cada agente tiene un nivel ℓ = el mayor nivel de parche no renovable del que ha extraído | Quien explota el recurso nuevo aprende la tecnología nueva |
| 4 | Transmisión | A los hijos nacidos **después** de la adopción; a quien recibe regalos o compra a un adoptante, **después** | Se hereda y se contagia, pero no hacia atrás |
| 5 | Uso | Se puede seguir extrayendo de parches viejos; al evaluar un renovable se usa el propio ℓ | Adoptar no quita nada |
| 6 | Eras | Cada parche no renovable sube de nivel al agotarse; era global = ⌊nivel promedio⌋, solo para el mercado | La era de cada mina cambia al acabarse |
| 7 | **Forma de φ** | **Un solo factor emergente F para el costo y la tecnología, con ecuación en diferencias de un tick: F[t+1] = F[t]·(1 + γ[t]), γ[t] = X_nr[t]/S₀** (opción B2) | Cada etapa nueva multiplica por lo mismo lo que cuesta y lo que rinde, y el ritmo se calcula cada día de la propia simulación, sin constante elegida |
| 8 | Costo con tecnología | Abaratar c_k ÷ T solo como sensibilidad | No entra en la base |
| 9 | Costo de vivir | El metabolismo m crece ×(1 + f) cada vez que el agente cruza hacia arriba cualquier umbral (energía, seguridad, social o estima), con el **mismo** f de los umbrales (`NeedsGrowthFactor`) | Quien logra más, gasta más. **Confirmado por el usuario** (no hay factor propio f_m) |
| 10 | OFAT de f | Dos escenarios nuevos: f = 0 y f = 0.001, con 45 réplicas por edad cada uno (sección 5) | Se prueba sin "rueda hedónica" y con ella diez veces más fuerte |

### 1.2 Lo que falta decidir

**Nada de diseño.** Lo siguiente es implementar, en este orden: (1) el factor F y su registro; (2) el nivel tecnológico por agente y su transmisión; (3) la logística con piso de 1 unidad y retirar el ×10^k de la capacidad y la reposición; (4) el crecimiento del metabolismo con f; (5) los registros nuevos; (6) pruebas cortas y análisis.

*Nota sobre P5 (retirado como decisión):* P (90) y g (1) están fijos por el diseño, y r₀ se deriva de ellos; no hay nada que calibrar. El flujo de energía real (con el movimiento, 0.05 por paso) se registra solo como **diagnóstico** para interpretar la capacidad de carga, que en la práctica será menor que la ideal.

## 2. Las piezas del modelo, en lenguaje ciudadano

| Pieza | Qué es | Para qué sirve |
|---|---|---|
| Energía | Lo que el agente obtiene de los renovables y gasta para vivir y para pagar seguridad | Si se acaba, el agente muere |
| Seguridad | Lo que el agente obtiene de los no renovables; baja cada día | Protege la supervivencia |
| Parche renovable | Terreno que se repone solo, como un bosque | Fuente de energía |
| Parche no renovable | Yacimiento que no se repone; al agotarse pasa al siguiente recurso | Fuente de seguridad |
| Nivel k de un parche | Cuántas veces se agotó y se recargó | Determina el costo de extraerle seguridad |
| Nivel tecnológico ℓ | El mayor nivel de parche no renovable que el agente ha extraído | Determina cuánta energía le da cada unidad de renovable |
| Umbral personal | Cantidad a partir de la cual el agente se siente satisfecho de una necesidad; sube con el tiempo | Decide cuándo deja de buscar una necesidad |
| Metabolismo | Gasto diario de energía por vivir; crece al cruzar umbrales | Es el costo base de vivir |

## 3. Decisión 7: el factor F = 2^(t/D), y qué significa que D sea "instantáneo"

**El factor F** multiplica, a la vez, el costo de la seguridad y el rendimiento de la tecnología. Con tiempo de duplicación D, F(t) = 2^(t/D) = e^(γ·t), con γ = ln 2 / D.

**D instantáneo, con ecuación en diferencias (decidido):** en vez de un D fijo, la tasa de crecimiento se calcula **cada tick** (Δt = 1 día) a partir de lo que hacen los agentes. Una ecuación en diferencias (también llamada ecuación de recurrencia) es la versión discreta de una ecuación diferencial: el valor de mañana se calcula con el de hoy.

| Ecuación | Significa |
|---|---|
| γ[t] = X_nr[t] / S₀ | γ — tasa de crecimiento del día t (por día) = X_nr — unidades extraídas ese día de los parches no renovables (unidades por día) ÷ S₀ — stock inicial total de los no renovables (1,000 unidades: 80 parches de 11 y 10 de 12) |
| **F[t+1] = F[t] · (1 + γ[t])** | F — factor (adimensional), con F[0] = 1. Cada día se multiplica por (1 + γ). Es la ecuación diferencial dF/dt = γ·F escrita con un paso de un tick |
| C[t+1] = C[t] + X_nr[t];  F[t] ≈ exp(C[t] / S₀) | C — unidades extraídas en total (unidades). Forma acumulada equivalente (la diferencia entre (1+γ) y e^γ es del orden de 5 millonésimas con γ ≈ 0.003) |
| D[t] = ln 2 / γ[t] | D — tiempo de duplicación del día t (días). Solo diagnóstico: fluctúa de un día a otro y vale infinito si ese día nadie extrajo; se reporta suavizado (promedio de 30 días) |

**Idea (basada en Kurzweil, línea 349):** cuanto más rápido se explotan los recursos, más rápido crece la tecnología. No hay constante que elegir.

**Dato notable (deducido; falta comprobarlo):** para subir un nivel, cada parche debe vaciarse una vez; así que en cada era se extrae unas S₀ unidades, C/S₀ sube 1 por era y **F se multiplica por e = 2.718 en cada era, sin importar cuánto dure**. Es decir, φ = e. Lo que cambia con el ritmo es D de cada era.

| Era (número) | Duración de la era T_k (días) | A: 10^k (veces) | B1: 2^(t/D) con D = 365 (veces) | B2: e^(nivel promedio) (veces) | D_k instantáneo = T_k·ln 2 (días) | γ medio (por día) |
|---|---|---|---|---|---|---|
| 1 (al llegar) | 360 | 10 | 2.0 | 2.75 | 250 | 0.0028 |
| 2 (al llegar) | 350 | 100 | 3.9 | 7.55 | 243 | 0.0029 |
| 3 (al llegar) | 1,660 | 1,000 | 90 | 20.1 | 1,151 | 0.0006 |

*Corrida de ejemplo (E1, semilla 20260730, una sola): ilustrativo.*

**Costo y tecnología con el mismo F:** el costo de la seguridad en un parche vale C₀·F(t_react), con t_react = día en que ese parche llegó a su nivel; el rendimiento de la tecnología de un agente vale F(t_adopt), con t_adopt = ese mismo día para el parche del que adoptó. El **factor es por parche; el nivel tecnológico, por agente.**

## 4. Glosario de símbolos

| Símbolo | Nombre | Descripción | Unidades | Valor hoy |
|---|---|---|---|---|
| S | Stock | Saldo actual de un parche | unidades de recurso | varía |
| K | Capacidad | Máximo de S en un renovable | unidades de recurso | 11 (80 parches) o 12 (10) |
| K₀ | Stock inicial por nivel | Contenido de un no renovable en cada nivel | unidades de recurso | 11 o 12 |
| S₀ | Stock inicial total | Suma de K₀ de todos los no renovables | unidades de recurso | 1,000 |
| g | Reposición | Lo que repone un renovable por día | unidades de recurso por parche por día | 1 |
| X | Extraído | Lo que sacan los agentes de un parche en un día | unidades de recurso por día | varía |
| X_nr, C | Extraído de no renovables, hoy y acumulado | Unidades sacadas de los no renovables en un día y desde el inicio | unidades por día; unidades | varía |
| r₀ | Velocidad de la logística | r₀ = 4·g/K | por día | 0.364 |
| k | Nivel del parche | Veces que se agotó un no renovable | número | 0, 1, 2… |
| ℓ | Nivel tecnológico | Mayor nivel no renovable que ha extraído un agente | número | 0 |
| F | Factor | Multiplica costo y rendimiento; F = 2^(t/D) | adimensional | 1 al inicio |
| γ, D | Tasa y tiempo de duplicación | γ = ln 2 / D; en B2 se calculan cada día | por día; días | B2: emergentes |
| T | Rendimiento | Energía que da una unidad de renovable | energía por unidad de recurso | 1 (hoy); F(t_adopt) |
| C₀ | Costo base | Energía por unidad de seguridad en el nivel 0 | energía por unidad de seguridad | 1 |
| c_k | Costo de la seguridad | Energía por unidad de seguridad en un parche de nivel k | energía por unidad de seguridad | 10^k hoy; C₀·F(t_react) con B |
| P | Parches renovables | Número de renovables | parches | 90 |
| N | Habitantes | Personas vivas | personas | varía |
| m | Metabolismo | Gasto diario de energía por vivir | energía por persona por día | 0.05 |
| d_s | Consumo de seguridad | Seguridad que pierde una persona por día | unidades de seguridad por persona por día | 0.04 |
| f | `NeedsGrowthFactor` | Cuánto crece un umbral cada día satisfecho, y el metabolismo en cada cruce | adimensional | 0.0001 |
| u | Utilización | Extraído al día ÷ repuesto al día sin agotarse (demanda ÷ oferta) | adimensional | sección 6 |
| N* | Capacidad de carga | Población que los renovables pueden sostener: N* = P·g·T / (m + c_k·d_s) | personas | 2,250 con T = c_k (ideal) |
| S* | Stock de equilibrio | Fracción de K que conserva un parche si se le extrae siempre lo mismo | fracción de K | sección 6 |

## 5. Decisiones 9 y 10: metabolismo y OFAT del factor f

Hoy el metabolismo es constante; crecen los umbrales, cada día satisfecho, ×(1+f). Con la decisión 9, m también crece ×(1+f) en cada cruce hacia arriba de un umbral.

| f — factor (adimensional) | m con 5 cruces, media observada (energía por persona por día) | m con 20 cruces | m con 60 cruces, máximo observado | Umbral de energía a 10 años, satisfecho siempre (energía; parte de 20) |
|---|---|---|---|---|
| 0 | 0.0500 | 0.0500 | 0.0500 | 20 |
| **0.0001 (hoy)** | 0.0500 (×1.0005) | 0.0501 (×1.002) | 0.0503 (×1.01) | 28.8 |
| 0.001 | 0.0503 (×1.005) | 0.0510 (×1.02) | 0.0531 (×1.06) | 768 |

*Con el f de hoy el efecto sobre el metabolismo es casi nulo (×1.0005 con 5 cruces); con f = 0.001 se nota en los umbrales (×38 en 10 años) y poco en m.*

**OFAT del factor f** (cada escenario cambia solo f; las 45 réplicas por edad son las mismas del diseño):

| Escenario | Qué cambia | Réplicas edad 12 | Edad 33.5 | Edad 55 | Total |
|---|---|---|---|---|---|
| E1 (línea base) | f = 0.0001 | 45 | 45 | 45 | 135 (ya contadas) |
| **E8 (nuevo)** | f = 0: sin crecimiento de umbrales ni de metabolismo | 45 | 45 | 45 | 135 |
| **E9 (nuevo)** | f = 0.001: diez veces más fuerte | 45 | 45 | 45 | 135 |

*(E8 y E9 de este diseño son escenarios nuevos; no son los E8 y E9 de agosto, que hoy se llaman E6 y E7.)*

**Diseño completo de simulaciones:**

| Bloque | Unidades | Simulaciones |
|---|---|---|
| Principal | E1 a E7, 45 por edad × 3 edades | 945 |
| **OFAT de f (nuevo)** | E8 y E9 | **+270** |
| Reproducibilidad (21 combinaciones, 3 repeticiones; 21 ya salen del principal) | las 21 combinaciones originales; el código es el mismo, solo cambia un valor de parámetro | +42 |
| Corridas largas de 20,000 días | E1 y E7, edad 12, 10 réplicas | +20 |
| **Total** | | **1,277** |

Tiempo estimado: unas 31 horas para las 1,257 corridas de 10 años, con 3 en paralelo (estimación).

## 6. ¿Alcanza la energía? Suficiencia y sostenibilidad

### 6.1 Balance de energía por día

**Ecuación:  P · g · T  ≥  N · ( m + c_k · d_s )**

| Lado | Cálculo | Unidades | Significa |
|---|---|---|---|
| **Izquierdo: oferta** | P — parches × g — reposición × T — rendimiento | energía por día | Lo que producen los renovables |
| **Derecho: demanda** | N — habitantes × [m — metabolismo + c_k — costo × d_s — consumo de seguridad] | energía por día | Lo que gastan los habitantes |

**N = 250 habitantes:**

| k — Era (número) | c_k — costo (energía por unidad) | Oferta con T = 1 (energía/día) | Oferta con T = c_k (energía/día) | N·m — vivir (energía/día) | N·c_k·d_s — seguridad (energía/día) | Demanda total (energía/día) | ¿Alcanza con T = 1? | ¿Alcanza con T = c_k? |
|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 90 | 90 | 12.5 | 10 | 22.5 | Sí | Sí |
| 1 | 10 | 90 | 900 | 12.5 | 100 | 112.5 | **No** | Sí |
| 2 | 100 | 90 | 9,000 | 12.5 | 1,000 | 1,012.5 | **No** | Sí |
| 3 | 1,000 | 90 | 90,000 | 12.5 | 10,000 | 10,012.5 | **No** | Sí |
| 4 | 10,000 | 90 | 900,000 | 12.5 | 100,000 | 100,012.5 | **No** | Sí |

**Sí está muy desbalanceado, en dos sentidos:** (1) **sin tecnología** (T = 1) la oferta se queda en 90 mientras la demanda se multiplica por 10 en cada era: hasta 1,100 veces más demanda que oferta en la era 4; (2) **con T = c_k** la oferta es siempre unas 9 veces la demanda (4 veces en la era 0): un excedente permanente. El nivel de ese excedente **no depende de φ ni de F**: depende de P·g/d_s = 2,250 personas frente a N; esos 2,250 son la **capacidad de carga** del sistema (N* = P·g·T / (m + c_k·d_s)): la oferta iguala a la demanda cuando N = N*. P y g están fijos por el diseño. *Esta tabla usa solo el metabolismo; el movimiento cuesta además 0.05 de energía por paso, así que la capacidad de carga real será menor que la ideal; se medirá como diagnóstico.*

### 6.2 La utilización u

**u = (unidades de recurso que se extraen al día) ÷ (unidades que los parches reponen al día sin agotarse) = demanda ÷ oferta.** Sin unidades. Con la logística, un parche conserva en promedio una fracción **S* = (1 + √(1 − u)) / 2** de su capacidad K.

| u — Utilización (adimensional) | S* — Stock de equilibrio (fracción de K) | Qué pasa |
|---|---|---|
| 0.05 | 0.99 | Casi lleno |
| 0.11 | 0.97 | Casi lleno |
| 0.25 | 0.93 | Sano |
| 0.5 | 0.85 | Sano |
| 0.75 | 0.75 | Se nota la presión |
| 0.9 | 0.66 | Cerca del límite |
| 1.0 | 0.50 | **Límite** |
| más de 1 | 0 | Se agota |

**u por era según la forma de T** (cada celda es u, no φ; N = 250, g = 1):

| Forma de T — rendimiento (energía por unidad) | u, era 0 | u, era 1 | u, era 2 | u, era 3 | u, era 4 | u, era 5 |
|---|---|---|---|---|---|---|
| **Proporcional al costo (T = c_k): opciones A o B** | 0.25 | 0.125 | 0.113 | 0.111 | 0.111 | 0.111 |
| k! | 0.25 | 1.25 | 5.6 | 18.5 | 46 | 93 |
| (k+2)!/2 | 0.25 | 0.42 | 0.94 | 1.85 | 3.1 | 4.4 |

**Sensibilidad de u a la reposición y la población** (T = c_k, era 3):

| g — Reposición (unidades por parche por día) | u con N = 100 personas | N = 250 | N = 1,000 | N = 2,250 | N = 3,000 |
|---|---|---|---|---|---|
| 0.5 | 0.09 | 0.22 | 0.89 | 2.0 | 2.7 |
| **1 (hoy)** | 0.04 | 0.11 | 0.44 | **1.0** | 1.3 |
| 2 | 0.02 | 0.06 | 0.22 | 0.50 | 0.67 |

**Efecto de la desigualdad tecnológica** (era 3, N = 250; los rezagados tienen un nivel menos, T = c_k/10; el resto T = c_k):

| Rezagados — % de los N habitantes | Unidades extraídas por día (unidades de recurso) | u — Utilización (adimensional) | S* — Stock de equilibrio (fracción de K) |
|---|---|---|---|
| 0 | 10.0 | 0.11 | 0.97 |
| 10 | 19.0 | 0.21 | 0.94 |
| 25 | 32.5 | 0.36 | 0.90 |
| 50 | 55.1 | 0.61 | 0.81 |

## 7. Análisis previstos

| Qué analizar | Cómo | Para qué |
|---|---|---|
| **Desigualdad por ℓ** | Gini y CV de energía y seguridad entre todos y dentro de cada grupo con el mismo ℓ; descomposición de Theil entre y dentro; grupos con menos de 10 agentes no se calculan | Ver si crece la brecha |
| **Red de difusión** | Cada adopción se registra (receptor, nivel, canal, fuente); red dirigida; curva de adopción, reparto por canal, cadenas, fuentes, traslape con la amistad, homofilia | Cómo se esparce la tecnología |
| **Duración de eras y D(t)** | Días de cada era y D instantáneo | Comprobar F = e por era |
| **Parches renovables vivos** | Fracción con stock > 1 | Que no todos se agoten |
| **Flujo de energía real** | Energía que entra desde renovables y sale por metabolismo, movimiento y pagos | Diagnóstico: capacidad de carga real |

## 8. Ecuaciones

| # | Nombre | Ecuación | Para qué se usa | Estado |
|---|---|---|---|---|
| 1 | Reposición logística | S[t+1] = S[t] + r₀·S[t]·(1 − S[t]/K) − X[t], con S ≥ 1 | Reponer y agotar un renovable | Decidida |
| 2 | r₀ derivado | r₀ = 4·g/K | Calibrar sin constante nueva | Decidida |
| 3 | Rendimiento máximo sostenible | RMS = r₀·K/4 = g | Se sostiene si X < RMS | Decidida |
| 4 | Energía por unidad | e = T(ℓ) = F(t_adopt) | Tecnología | Decidida (forma B) |
| 5 | Nivel tecnológico | ℓ = mayor k extraído; herencia, regalo y compra después de la adopción | Acceso y transmisión | Por implementar |
| 6 | Factor emergente (ecuación en diferencias) | γ[t] = X_nr[t]/S₀; F[t+1] = F[t]·(1 + γ[t]); D[t] = ln 2/γ[t] (diagnóstico) | Costo y tecnología con el mismo ritmo | Decidida |
| 7 | Costo de un no renovable | c = C₀·F(t_react) | Energía por unidad de seguridad | Decidida (forma B) |
| 8 | Reactivación | si S = 0 → S = K₀ y k ← k + 1 | Era del parche | Vigente |
| 9 | Umbral personal | U ← U·(1 + f) cada día satisfecho | Crecimiento de necesidades | Vigente |
| 10 | Metabolismo | m ← m·(1 + f) en cada cruce hacia arriba de cualquier umbral | Costo de vivir creciente | Decidida |
| 11 | Balance, utilización y stock de equilibrio | P·g·T ≥ N·(m + c_k·d_s); u = N·(m + c_k·d_s)/(P·g·T); S* = K·(1 + √(1 − u))/2 | Diagnóstico de sostenibilidad | Diagnóstico |

## 9. Registros nuevos

| Registro | Contenido | Para qué |
|---|---|---|
| `agentes_por_nivel` | Cada 10 días: agentes vivos por nivel tecnológico y por era | Composición de la población |
| `adopciones_tecnologia` | Por adopción: día, receptor, nivel nuevo, canal, fuente | Red de difusión |
| `agentes_foto` | Cada 365 días, por agente: edad, ℓ, m, energía, seguridad, social, estima | Gini, CV y descomposición por ℓ |
| `factor_tecnologico` | Cada día o cada 10 días: X_nr, C, γ, D, F | Comprobar F = e por era |
| Flujo de energía | Energía que entra y sale por metabolismo, movimiento y pagos, por era | Diagnóstico: capacidad de carga real |
| Extracción acumulada por parche no renovable | Extraído ÷ K₀ en el tiempo | Comprobar la curva en S |
| Parches renovables vivos | Fracción con stock > 1 | Que no todos se agoten |

## 10. Siguiente paso

**Sin preguntar:** parametrizar el costo, usar la logística decidida, retirar el ×10^k de la capacidad y de la reposición, y declarar la lista de parámetros libres en la tesis. La tabla de diseño de la tesis se actualizará al cerrar P4 y P5.

**Necesito de ti:** tu autorización para empezar la implementación, en el orden de la sección 1.2.
