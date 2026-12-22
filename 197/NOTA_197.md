# Problema de Erdős #197: caracterización por compacidad, umbrales de retardo acotado y datos sobre órdenes "etapa + inversión de bits"

**Estado: resultados parciales. El problema #197 sigue abierto; esta nota NO lo resuelve.**

Versión v8 — 2026-12-22 (añade 6.C y 6.D, que pasaron una revisión adversarial aparte, §9). Publicada en
https://github.com/JaviCDiaz/ErdosMath (carpeta 197/) (sin revisión
humana; producida con un modelo de IA, véase el README). Las secciones 1–5 pasaron tres rondas de revisión adversarial y la
sección 6 seis rondas con otro revisor (tres hasta el Corolario 6.6, dos para la subsección 6.B y una para el
caso B de 6.4 y el Corolario 6.6b, añadidos en la v7); todas terminaron sin objeciones abiertas (§9).

## 0. Resumen

El problema #197 (Erdős–Graham; Davis–Entringer–Graham–Simmons 1977) pregunta si ℕ puede partirse en dos
conjuntos, cada uno de los cuales admite una enumeración sin progresiones aritméticas monótonas de tres
términos. Esta nota contiene:

1. **(Teorema 2.4, Corolario 2.5; demostración completa)** Una caracterización exacta por compacidad: existe
   solución si y sólo si existe una función de retardo f tal que todos los sistemas finitos M_f(n) son
   satisfacibles; de forma equivalente, si y sólo si existe un "esquema de cortes con retardo 2".
2. **(Resultado computacional 3.1; sin certificados de insatisfacibilidad)** Valores del umbral N(c) del
   modelo de retardo acotado con coloración libre: N(1)=8, N(9/8)=9, N(5/4)=N(4/3)=17, N(3/2)=34 (confirmados
   por una búsqueda exhaustiva independiente), N(2)=84 y N(5/2)=134 (cuatro solvers y dos codificaciones) y
   N(3)=207 (el caso límite n=208 con un solo solver; n=210 con dos solvers y dos codificaciones; véase la tabla 1). La no existencia de soluciones con razón de retardo ≤ 3 es el Teorema B de Lopez;
   lo nuevo aquí son los valores del umbral, los testigos y la reproducción con código independiente.
3. **(Datos computacionales 4.2–4.4)** Para claves de ordenación del tipo "etapa + inversión de bits" y
   (⌊a(v)+φ(v)⌋, φ(v)) con calendarios geométricos pequeños, usadas *como clave común de las dos clases*, el
   hipergrafo de 3-AP monótonas deja de ser 2-coloreable pronto en la mayoría de los casos probados (706 de
   741 pares de cortes; 60 de 108 calendarios de alturas, siendo inconclusos los otros 48). No se afirma nada
   general.
4. **(Lema 5.1; demostración completa)** Un lema elemental de "zona monocromática" bajo un corte sin
   inversiones; con el Corolario I de Lopez reobtiene una condición necesaria ya conocida.

5. **(Teorema 6.3 y Corolarios 6.4–6.6; demostración completa, módulo el corolario de rigidez de Sharma)** Un
   *teorema de la cadena*: un "gadget de intervalo tolerante a huecos" que prohíbe cadenas de intervalos de
   una clase, unidos por huecos más cortos que uno de sus vecinos, que lleguen de y a 2y. Consecuencia:
   **la coloración por rachas geométricas alternas (paridad de ⌊log_ρ n − θ⌋) no es solución para ningún ρ > 1
   y ninguna fase θ; de hecho ninguna de sus dos clases es permutable** (Corolario 6.4; incluye la partición
   diádica con cualquier fase). El Corolario 6.6b muestra que una frontera de color lejana produce una ventana
   de longitud Z para una de las dos clases siempre que las rachas adyacentes sean largas y el tramo justo
   debajo del doble de la frontera sea monocromático. Los Corolarios 6.5 y 6.6 dan una condición necesaria para
   coloraciones por rachas y excluyen las de longitudes con r_{j+1} − r_j → ∞ bajo hipótesis explícitas (número
   acotado de rachas por octava y ventanas de duplicación largas); no excluyen todas las coloraciones por
   rachas crecientes.
6. **(Teorema 6.9 y Corolario 6.10; demostración completa, módulo Sharma)** Una versión generalizada del
   teorema de la cadena: enlaces a través de progresiones de cuatro términos y "familias de inversiones" en
   lugar de ventanas. Da dos configuraciones prohibidas más (1–2–3 y 1–2–3–4). En una exploración numérica
   heurística (criterio en el límite macroscópico, sin los márgenes de los teoremas), 3967 de 4000 patrones
   log-periódicos de rachas aleatorios contienen alguna de las tres configuraciones prohibidas.

7. **(Lemas 6.11–6.12, Teorema 6.13, Corolarios 6.14 y 6.17; demostración completa, módulo Sharma)** *Enlaces
   de progresión*: el orden de dos términos consecutivos se propaga, alternando, a lo largo de cualquier
   progresión contenida en la clase, de modo que dos intervalos quedan enlazados en cuanto una progresión que
   empieza en ellos tiene dos términos consecutivos en un mismo intervalo (los enlaces de 6.3 y 6.9 son los
   órdenes ±1 y ±2). Lo mismo da ventanas de orden n (si y, 2y, …, (n+1)y están en la clase, las rachas de ny
   y (n+1)y no pueden estar enlazadas) e inversiones de segundo orden (la racha de 2y no puede estar enlazada
   con una que contenga puntos 4y − t, t en la racha de y). En una exploración numérica **heurística** (límite
   macroscópico, sin los márgenes de los teoremas, enlaces por muestreo con |s| ≤ 6, n ≤ 6, ventanas de
   frontera incluidas), 3999 de los 4000 patrones contienen alguna configuración prohibida, y los 4000 si se
   añaden las inversiones de segundo orden.
8. **(Corolarios 6.15–6.16; demostración completa, módulo Sharma)** Coloraciones por rachas de longitud → ∞
   cuyas fronteras se reproducen al duplicar (2a_j − 1 ≤ a_{j+k} ≤ 2a_j): **no hay solución con k ≤ 3; en
   particular ningún patrón de uno, dos o tres arcos por octava es solución, cualesquiera que sean los
   cortes** (el caso k = 1 ya se seguía de resultados previos; no hemos comprobado si k = 2, 3 se siguen de los
   gadgets del borrador de Lopez). Para k = 4, 5, 7 una solución exigiría rachas adyacentes de longitudes casi
   iguales a escalas arbitrariamente grandes.

El bloqueo se describe en §7.

## 1. Enunciado, notación y trabajos previos

Trabajamos en ℕ = {1,2,…}; el enunciado formal usa ℕ ∋ 0, y ambas versiones son equivalentes por traslación
(las 3-AP y la monotonía son invariantes por n ↦ n+1).

Una *lista* de un conjunto infinito S ⊆ ℕ es una biyección ℓ: ℕ → S; escribimos u ≺ v si u aparece antes que
v. La lista *evita 3-AP monótonas* si no hay x<y<z en S con x+z=2y y (x ≺ y ≺ z o z ≺ y ≺ x). S es
*permutable* si admite una lista así. Una *solución* es una partición ℕ = A ⊔ B con A y B permutables.

**Problema #197.** ¿Existe una solución?

Hechos y trabajos previos (las referencias marcadas † son borradores no revisados por pares; las
descripciones proceden de su texto público y no han sido verificadas aquí salvo donde se indica):

- (DEGS 1977, Acta Arith. 34) ℕ no es permutable; por tanto ninguna copia afín a+dℕ lo es, y como todo
  subconjunto infinito de un conjunto permutable es permutable (se restringe la lista), **ningún conjunto
  permutable contiene una progresión aritmética infinita**. En una solución A y B son infinitos, y cada uno
  corta a toda progresión aritmética infinita en infinitos puntos.
- (Kasel†, arXiv:2609.02939) La partición diádica no es solución.
- (Lopez†, borrador nov. 2026, github.com/Alex-lop/erdos-195-197-paper)
  Teorema A [Lean]: no hay solución con razón de retardo < 2 (a partir de un punto).
  Teorema B [«certified» por SAT, según el borrador]: tampoco con razón ≤ 3.
  Teorema I [Lean]: para M ≥ 8 ningún orden sin 3-AP de [M, 2M+6] cumple 2(M+j)−a ≺ M+j (j=0..3, a=0,1).
  Corolario I [Lean]: si S es permutable y v, v+1 ∈ S, sólo hay un número finito de P con [P, 2P−v+6] ⊆ S.
  "Pull theorem" [Lean]: no hay solución en la que ambas listas tengan infinitos cortes comunes.
  Condición necesaria [Lean]: para todo X grande hay y < X ≤ z < 2y de la misma clase con z ≺ y.
  Otros resultados del mismo borrador que se mencionan en §6 (tal como los describe su texto .tex, leído a
  través de un agente; ninguno verificado aquí): Teorema 7.2 [Lean]: para k ≥ 1 y fase real θ, las clases de la
  coloración por la paridad de ⌊(2k+1)(log₂ n − θ)⌋ no son permutables; "Run colourings" [Lean, Add. 2]:
  rachas alternas, cada una de razón ≥ ρ > √3, no dan dos clases permutables; "Gadget P" [Lean, Add. 2]: para c ≥ 8 ningún orden sin 3-AP de {c, c+1} ∪ [2c−1, 3c+20] lista y*(c) antes
  que c e y*(c+1) antes que c+1 (y*(e) = 2e−1 si e es par, 2e si es impar); "Gadget P with a hole"
  [Lean, Add. 3]: una versión de su Gadget P con un hueco [A,B) bajo desigualdades explícitas; "Gadget F"
  [Lean, Add. 3]: para c ≥ 40, si 2x−1 y 2x−2 preceden a x para todo x ∈ [c, c+3], el conjunto
  [c, c+3] ∪ [⌊3c/2⌋−13, 2c+20] no tiene orden sin 3-AP; y un barrido
  de coloraciones log-periódicas de ocho arcos en el que, según el borrador, ningún patrón muestreado de
  periodo en (1/2, 1) quedaba eliminado por sus gadgets.
- (Peng†, "A density-one approximation to the Erdős–Graham two-set permutation problem", preprint alojado en
  hexagonmath.org con identificador de obra 2612.00104v1 — **no** es un identificador de arXiv) Tres
  conjuntos permutables R, B, E con R, B de densidad 1/2 y E(X) = O(X/log X); según el texto, las listas de R
  y B se ordenan con una clave (⌊a+φ(n)⌋, φ(n)), con alturas a propias de cada color y etapas de razón enorme.
- (Sharma 2009, Electron. J. Combin. 16, #R63, Corolario 2.7.2; artículo publicado, enunciado comprobado en el
  original) Rigidez de las permutaciones sin 3-AP de {1,…,n}. Es el único resultado externo del que depende
  la sección 6; en las secciones 2–5 sólo sirve de motivación.

No se ha leído erdosproblems.com (su robots.txt lo pide a agentes de IA); el enunciado formal procede de
`FormalConjectures/ErdosProblems/197.lean` (Google DeepMind) y el estado ("open") de teorth/erdosproblems.

**Retardo.** Para c ≥ 1, una lista de S tiene *razón de retardo ≤ c* si u ≺ v siempre que u, v ∈ S y v > c·u.

**Inversión de bits (clásico: DEGS; Ardal–Brown–Jungić 2011).** φ(v) = Σ_i b_i(v) 2^{−i−1}, con b_i el bit
i-ésimo de v. Es inyectiva y el orden por φ evita 3-AP en cualquier conjunto: si x<y<z es una AP y j = v₂(y−x), entonces x ≡ z (mod 2^{j+1}), y ≡ x
(mod 2^j) y b_j(y) ≠ b_j(x) = b_j(z), luego φ(y) queda fuera del intervalo entre φ(x) y φ(z).

## 2. Reformulaciones

**Proposición 2.1 (regla del punto medio; conocida).** Para una lista de S son equivalentes: (i) evita 3-AP
monótonas; (ii) para toda AP x<y<z contenida en S, y precede a x y a z, o y sigue a x y a z; (iii) para todo
v ∈ S, si P es el conjunto de elementos listados antes que v, entonces (2v − P) ∩ S ⊆ P.

*Demostración.* (i)⇔(ii): y está entre x y z en la lista exactamente cuando la terna es monótona.
(ii)⇒(iii): si p ∈ P y w = 2v−p ∈ S, {p, v, w} es una AP con término medio v y p ≺ v, luego w ≺ v.
(iii)⇒(ii): sea x<y<z una AP en S; si uno de x, z precede a y, (iii) con v = y da que el otro (su reflejado
respecto de y) también; luego o ambos preceden a y o ninguno. ∎

**Proposición 2.2 (una sola permutación).** Existe una solución si y sólo si existen una biyección
π: ℕ → ℕ y una 2-coloración χ de ℕ tales que ninguna 3-AP monocromática es monótona en π. Es decir: #197
equivale a que exista una permutación de ℕ cuyo *hipergrafo de 3-AP monótonas* sea 2-coloreable.

*Demostración.* (⇒) Si ℓ_A, ℓ_B son las listas, sea π = ℓ_A(1), ℓ_B(1), ℓ_A(2), ℓ_B(2), … y χ la indicatriz
de A. El orden relativo dentro de cada clase es el de su lista. (⇐) Sean A, B las clases de χ. Cada elemento
tiene un número finito de predecesores en π, luego la restricción de π a una clase infinita es una lista de
ella, y evita 3-AP monótonas por hipótesis. Si una clase fuera finita, la otra contendría una cola [m,∞),
que contiene una AP infinita y sería permutable, contra DEGS. ∎

**Lema 2.3 (fusión con retardo).** Sean ≺_A, ≺_B órdenes lineales de dos conjuntos disjuntos A, B ⊆ ℕ, ambos
con razón de retardo ≤ c (c ≥ 1). Entonces la relación R = ≺_A ∪ ≺_B ∪ {(u,v): v > c·u} en A ∪ B es acíclica;
toda extensión lineal suya tiene razón de retardo ≤ c (para pares cualesquiera) y restringe a ≺_A y ≺_B.

*Demostración.* Las aristas (u,v) con v > cu dentro de una misma clase ya están en el orden de la clase.
Supongamos un ciclo. No puede estar contenido en una clase. Descompóngase en segmentos maximales contenidos
en una clase, s_i ≼ t_i (i = 1..k, k ≥ 2), unidos por aristas de retardo entre clases distintas
t_i → s_{i+1} (índices módulo k), es decir s_{i+1} > c·t_i. Como s_i ≼ t_i en su clase, no puede ser
s_i > c·t_i (el retardo daría t_i ≺ s_i; si s_i = t_i se usa c ≥ 1), luego c·t_i ≥ s_i. Así s_{i+1} > s_i
para todo i, absurdo en un ciclo. Una extensión lineal contiene todas las aristas de retardo, y restringe a
los órdenes de clase por contenerlos. ∎

(El lema sólo se usa para justificar una segunda codificación SAT, de control, con un único orden global.)

**Definición.** Sea f: ℕ → ℕ no decreciente con f(u) ≥ u. El sistema finito **M_f(n)** pide: una 2-coloración
de [1,n] y un orden lineal de cada clase tales que (AP) ninguna 3-AP monocromática de [1,n] tiene su término
medio entre los otros dos, y (RET) u ≺ v siempre que u, v sean de la misma clase y v > f(u).
Para f(u) = ⌊c·u⌋ escribimos M(n,c) (v > ⌊cu⌋ ⇔ v > cu para enteros).

**Teorema 2.4 (caracterización por compacidad).** Son equivalentes:
 (a) existe una solución de #197;
 (b) existe f (no decreciente, f(u) ≥ u) tal que M_f(n) es satisfacible para todo n.

*Demostración.* (a)⇒(b). Dada una solución, sea f(u) el mayor v tal que v ≼ w para algún w ≤ u de la misma
clase que v (v = w permitido). Es finito porque cada w tiene un número finito de predecesores; f es no
decreciente y f(u) ≥ u. Si u, v son de la misma clase y v > f(u), entonces no es v ≼ u, luego u ≺ v.
La restricción de la solución a [1,n] satisface M_f(n) (las condiciones son universales).
(b)⇒(a). Los modelos de M_f(n) son finitos en número para cada n y la restricción de un modelo de M_f(n+1) a
[1,n] es un modelo de M_f(n). Por el lema de König hay una sucesión coherente de modelos, que define una
coloración χ de ℕ y órdenes lineales de sus clases con (AP) y (RET). Por (RET) los predecesores de u son
≤ f(u): cada clase infinita queda listada (tipo ω) sin 3-AP monótonas. Ninguna clase es finita (como en
2.2). ∎

**Corolario 2.5 (forma normal con retardo 2).** Existe una solución si y sólo si existe una sucesión
c₀ < c₁ < c₂ < … tal que para todo n es satisfacible el sistema: (AP) y "todo elemento ≤ c_i precede a todo
elemento > c_{i+1} de su clase, para todo i".

*Demostración.* (⇒) Con f del teorema, c₀ = 1 y c_{i+1} = f(c_i) + 1. (⇐) El sistema implica (RET) para
g(u) = c_{i+1} si c_{i−1} < u ≤ c_i (y g(u) = c₁ si u ≤ c₀), que es no decreciente con g(u) ≥ u;
se aplica 2.4. ∎

**Observación 2.6.** Como M_f(n) se debilita al crecer f, una respuesta negativa equivale a: *para toda* f
existe n con M_f(n) insatisfacible. Los resultados de retardo acotado (§3) tratan f(u) = cu; el caso general
exige tratar f arbitrariamente rápida.

## 3. Retardo acotado: valores del umbral (asistido por ordenador)

Sea N(c) el mayor n tal que M(n,c) es satisfacible (M(n,c) es monótono en n por restricción).

**Resultado computacional 3.1 (los casos satisfacibles tienen testigo verificado y guardado; los
insatisfacibles se apoyan en la búsqueda exhaustiva o en la concordancia de solvers, sin certificado DRAT/LRAT).**

| c | N(c) | primer n insatisfacible | apoyo del lado insatisfacible |
|---|---|---|---|
| 1 | 8 | 9 (= W(3;2)) | búsqueda exhaustiva independiente + SAT |
| 9/8 | 9 | 10 | ídem |
| 5/4 | 17 | 18 | ídem |
| 4/3 | 17 | 18 | ídem |
| 3/2 | 34 | 35 | ídem |
| 2 | 84 | 85 | CaDiCaL, Glucose 4, MiniSat 2.2, MapleChrono; 2ª codificación |
| 5/2 | 134 | 135 | ídem |
| 3 | 207 | 208 | sólo CaDiCaL (insatisfacible en n = 208, 210, 220, 240, 280); controles en n = 210: insatisfacible también con la 2ª codificación (orden global, CaDiCaL, `global3_210.txt`) y con Glucose 4 sobre la misma CNF (`cross3_glucose4_210.txt`) |

(Tabla 1.) Si los resultados de insatisfacibilidad para c = 3 son correctos, en toda solución de #197 hay
infinitos pares u < v de una misma clase con v > 3u y v ≺ u (Observación 3.2). **Esta consecuencia es el
Teorema B de Lopez**, que según su borrador dispone de certificación; aquí sólo se reproduce con otro código.

*Método.* Codificación CNF (`experiments/sat_ratio.py`): variables a_i (color de i) y o_{ij} (i<j: "i precede
a j"); cláusulas: o_{ij} para c_d·j > c_n·i; para cada 3-AP x<y<z y cada color, (no todos de ese color) ∨
(o_{xy} ⊕ o_{yz}); para cada terna i<j<k y cada color, (no todos de ese color) ∨ (no hay 3-ciclo). Una
solución restringida a [1,n] satisface la fórmula (los o_{ij} entre clases distintas no aparecen en ninguna
otra cláusula y se fijan a conveniencia), de modo que insatisfacible ⇒ no hay solución con retardo ≤ c. Los
casos satisfacibles se certifican con un testigo explícito comprobado por una función independiente del
solver (`check`) y guardado en `experiments/witness_*.txt`. Controles: (i) `verify_encoding2.py`, búsqueda
exhaustiva sin SAT (retroceso sobre la coloración con poda por clase), coincide con SAT a ambos lados del
umbral para c ∈ {1, 9/8, 5/4, 4/3, 3/2}; (ii) `crosscheck.py`, misma CNF con otros tres solvers (dos linajes
de código: CaDiCaL y la familia MiniSat), para c = 2 y 5/2; (iii) `sat_global.py`, segunda codificación con
un único orden global (Lema 2.3), para c = 2 y 5/2. Salidas en `experiments/results/`.

**Observación 3.2 (versión "a partir de un punto").** Supóngase que en una solución hay m₀ tal que para
m ≥ m₀ todo elemento listado antes que m en su clase es ≤ c·m. Sea d = m₀. Cada clase contiene infinitos
múltiplos de d (corta a la AP dℕ en infinitos puntos, §1), así que la restricción de la solución a dℕ,
reescalada por 1/d, es una solución; y tiene razón de retardo ≤ c en el sentido estricto: si u, v son de la
misma clase y v > c·u, entonces dv > c·du; como du ≥ m₀, todo elemento listado antes que du es ≤ c·du, luego
dv no precede a du, es decir u ≺ v. Por tanto la insatisfacibilidad de M(n,c) excluye también la versión
eventual.

**Observación 3.3.** Para c = 2, n = 85, un subconjunto minimal por eliminación de "filas" u (la restricción
"u precede a todo v > 2u") que basta para la insatisfacibilidad es {1,…,15, 18,…,21, 24, 25, 26, 29, 30, 32,
34, 36, 42} (`rows_core.py`). Es *un* núcleo minimal, no necesariamente el único; muestra que la
insatisfacibilidad puede necesitar restricciones de retardo en todas las escalas hasta n/2.

**Observación 3.4.** N(c)/c² vale 15.1, 18.4, 21, 21.4 y ≈23 para c = 3/2, 5/3 (N(5/3) = 51, `results/table1.txt`), 2, 5/2 y 3: el crecimiento es algo más rápido que c² en este rango.

## 4. Datos sobre claves "etapa + inversión de bits" y (⌊a+φ⌋, φ)

**Alcance.** Fijada una permutación π de [1,n] (dada por una clave de ordenación), decidir si su hipergrafo
de 3-AP monótonas es 2-coloreable es un problema SAT con n variables (`experiments/twocol.py`). Sólo los
resultados *negativos* se transfieren al problema: si una solución (A,B) es tal que el orden de cada una de
sus dos listas, restringido a [1,n], coincide con el de la clave, entonces la coloración (A,B) es una
2-coloración propia del hipergrafo en [1,n]. Por tanto "no 2-coloreable en [1,n]" excluye las soluciones
cuyas **dos** listas siguen esa **misma** clave en [1,n]. No dice nada de listas con claves distintas para
cada clase (como parece ser el caso en la construcción de Peng, con alturas propias de cada color), ni de
calendarios de cortes distintos de los probados. Una clave con un número finito de cortes no define una
lista de tipo ω; sólo se usa su restricción a [1,n].

**Definición.** Dados cortes K₁ < K₂ < …, etapa(v) = #{i : K_i < v}. La clave *etapa+φ* es (etapa(v), φ(v)).
La clave *de alturas* con módulo q es (⌊a(v) + φ(v)⌋, φ(v)), con a(v) = #{i : K_i ≤ v}/q.

**Lema 4.1 (escala).** Las aplicaciones v ↦ 2^j v + r (0 ≤ r < 2^j) conservan las 3-AP y el orden por φ.
Por tanto, si la clave etapa+φ con cortes (K_i) no es 2-coloreable en [1,n], tampoco lo es la de cortes
(K'_i) en [1,n'] siempre que ⌊(K'_i − r)/2^j⌋ = K_i para todo i y n' ≥ 2^j n + r.

*Demostración.* φ(2^j v + r) = φ(r) + 2^{−j} φ(v) para 0 ≤ r < 2^j, creciente en φ(v). Además
2^j v + r ≤ K' ⇔ v ≤ ⌊(K' − r)/2^j⌋, luego etapa'(2^j v + r) = etapa(v). La imagen de [1,n] es un subconjunto
de [1,n'] en el que las ternas monótonas se corresponden; una 2-coloración propia de [1,n'] induciría una de
[1,n]. ∎

**Observación 4.2 (un corte).** Con un solo corte, colorear por etapa es una 2-coloración propia para todo n
(cada clase queda ordenada por φ). Los datos interesantes empiezan con dos cortes.

**Datos 4.3 (dos cortes, clave etapa+φ).** Mayor n para el que el hipergrafo en [1,n] es 2-coloreable
(`table_stagephi.py`, salida en `results/table_stagephi.txt`):

| (K₁,K₂) | n máx. | (K₁,K₂) | n máx. | (K₁,K₂) | n máx. |
|---|---|---|---|---|---|
| (2,16) | 57 | (4,32) | 98 | (16,64) | 166 |
| (2,32) | 102 | (4,64) | 194 | (16,128) | 358 |
| (2,64) | 198 | (8,32) | 86 | (32,64) | 134 |
| (2,128) | 390 | (8,64) | 182 | (32,128) | 326 |
| (2,256) | 774 | (16,32) | 70 | (32,256) | 710 |
| (5,100) | 302 | (7,200) | 590 | (10,300) | 890 |
| (30,900) | 2646 | (3,64) | 194 | | |

(Con K₁ = 1 — pares (1,32), (1,64) — sigue siendo 2-coloreable al menos hasta n = 4000.)
Barrido sistemático de los 741 pares 2 ≤ K₁ < K₂ ≤ 40, con n hasta 6K₂+100 (`scan_twocuts.py`,
`results/scan_twocuts.txt`): 35 pares no fallan dentro de la cota (por ejemplo (2,3): {1,2,3} en una clase y
[4,∞) en la otra es una coloración propia para todo n); de los 351 pares con K₂ ≥ 2K₁ que fallan, 338 cumplen
|n_máx − (3K₂ − 2K₁ + 6)| ≤ 7, con desviaciones entre −3 y +50 (p. ej. (3,10) y (4,10) fallan sólo en n = 79);
para K₂ < 2K₁ las desviaciones van de −28 a +55. **No se afirma ninguna ley general**: la regularidad
"≈ 3K₂ − 2K₁" es sólo aproximada y tiene excepciones.

*Relación con trabajos previos.* Para la clave etapa+φ con infinitos cortes, todo corte es un corte común de
las dos listas, así que la imposibilidad cualitativa ya se sigue del "pull theorem" de Lopez. Lo que aportan
estos datos es cuantitativo: con este orden dentro de las etapas, en la mayoría de los pares probados
(706 de 741) bastan dos cortes y un n del orden de 3K₂.

**Datos 4.4 (clave de alturas, cortes geométricos).** Cortes ⌊K₁ρ^{i−1}⌋ (calculados en coma flotante por
multiplicación sucesiva; en `sweep_q.py` se descartan los valores repetidos, de modo que para ρ ≤ 1.15 el
calendario efectivo es el de los enteros distintos de esa sucesión). Se probaron 108 juegos de parámetros
(q ∈ {1,2,4,8,16,32,64}; `results/sweep_heights.txt` con n ≤ 3000 y `results/sweep_q.txt` con n ≤ 4000).
En 60 de ellos la 2-coloreabilidad se pierde dentro del rango explorado; llamando *altura de fallo* a
a(n_máx), con n_máx el último n 2-coloreable, vale entre 1.375 y 3.0 (≤ 2.25 salvo en tres casos con K₁ ≤ 8 y
ρ = 1.5). Los otros 48 juegos (entre ellos los 20 con q = 16 de `sweep_heights.txt`) son **inconclusos**: el
rango explorado sólo alcanza alturas ≤ 1.5.

*Lectura prudente.* En todos los casos probados en que la exploración llega a altura 3, una clave común de
este tipo deja de admitir 2-coloración. Esto sugiere, pero no demuestra, que una solución necesitaría un
orden de otra naturaleza o claves distintas para las dos clases. Los parámetros probados son muy pequeños
comparados con los de la construcción de Peng (etapas de razón 2^{1000+}), cuyo calendario real no se ha
probado.

## 5. Un lema de zona

**Lema 5.1 (zona monocromática).** Sea (A,B) una solución con sus listas. Existen x, x' con x ∈ A, x+2 ∈ B,
x' ∈ B, x'+2 ∈ A; sea X₀ ≥ max(x, x') + 2. Sea X tal que
 (1) todo elemento ≤ X₀ precede en su clase a todo elemento > (X+X₀)/2 de la clase; y
 (2) no hay y < X ≤ z < 2y de la misma clase con z ≺ y.
Entonces el intervalo de enteros T = ((X+X₀)/2, X) es monocromático.

*Demostración.* Existencia de x: si no hubiera x ∈ A con x+2 ∈ B, A contendría a+2ℕ para a ∈ A, una AP
infinita; análogo para x'. Sea y ∈ T de clase S y sea u ≤ X₀ de clase S. Entonces z = 2y − u cumple
X < z < 2y (pues 2y > X + X₀ ≥ X + u). Si z ∈ S: u ≺ y por (1) e y ≺ z por (2): terna monótona, imposible.
Luego **(R)** 2y − u ∉ S para todo y ∈ T∩S y todo u ≤ X₀ de S. Supongamos y, y+1 ∈ T con y ∈ A, y+1 ∈ B. Por
(R) con u = x: 2y − x ∈ B. Por (R) con y+1 ∈ B y u = x+2 ∈ B: 2(y+1) − (x+2) = 2y − x ∈ A. Contradicción. Si
y ∈ B, y+1 ∈ A se usa x', x'+2 del mismo modo. Luego no hay cambio de color en T. ∎

**Corolario 5.2 (ya conocido: es la condición necesaria de Lopez; se deduce aquí de 5.1 y de su Corolario
I).** En una solución, sólo para un número finito de X se cumple (2).

*Demostración.* Si (2) valiera para infinitos X, para todos los suficientemente grandes vale también (1), y
T(X) = [P, X−1] con P = ⌊(X+X₀)/2⌋+1 sería monocromático. Alguna clase S contiene T(X) para infinitos X; con
uno de ellos se obtienen v, v+1 ∈ S con v ≥ X₀ + 9. Para cada uno de los infinitos X posteriores con
T(X) ⊆ S se tiene 2P − v + 6 ≤ X + X₀ + 2 − (X₀ + 9) + 6 = X − 1, es decir [P, 2P−v+6] ⊆ T(X) ⊆ S, con P → ∞.
Esto contradice el Corolario I de Lopez. ∎

(Como control, no como demostración, `check_thmI.py` confirma por SAT el Teorema I de Lopez para 8 ≤ M ≤ 40.)

## 6. Teorema de la cadena (gadget de intervalo tolerante a huecos)

Esta sección es la aportación principal de la nota. Usa un único resultado externo:

**Teorema (Sharma 2009, Corolario 2.7.2).** En toda permutación de {1,…,n} sin 3-AP monótonas, al menos las
primeras ⌊n/2⌋ − 6 entradas tienen la misma paridad.

En lo que sigue S ⊆ ℕ es un conjunto con un orden lineal ≺ sin 3-AP monótonas (por ejemplo, una clase de una
solución con el orden de su lista). Un *intervalo de S* es un conjunto finito de enteros consecutivos contenido en
S (no necesariamente maximal).

**Lema 6.1 (rigidez de un bloque).** Sea Q = {q + i·d : 0 ≤ i < n} ⊆ S con n ≥ 14, y Q_0, Q_1 sus elementos
de índice par e impar. Existen ε ∈ {0,1} y Exc ⊆ Q_ε con |Exc| ≤ 7 tales que todo elemento de Q_ε ∖ Exc
precede a todo elemento de Q_{1−ε}.

*Demostración.* El orden ≺ induce en los índices una permutación de {1,…,n} sin 3-AP monótonas (las AP de
índices corresponden a AP de Q). Por el corolario de Sharma sus primeras m₀ = ⌊n/2⌋ − 6 ≥ 1 entradas tienen
la misma paridad ε. Ningún elemento de Q_{1−ε} está entre ellas, luego todos van después de esas m₀
entradas. Como |Q_ε| ≤ ⌈n/2⌉, a lo sumo ⌈n/2⌉ − m₀ ≤ 7 elementos de Q_ε quedan fuera; ése es Exc. ∎

*Observación sobre la dependencia de Sharma.* La demostración publicada del Corolario 2.7.2 es una línea
("Corollary 2.2.1 and Theorem 2.5 together imply…"); el revisor de esta sección la reconstruyó a partir de
los Teoremas 2.1–2.5 y Lemas 2.2–2.4 del artículo y además comprobó la conclusión del Lema 6.1 por
enumeración exhaustiva (n ≤ 15) y por SAT (14 ≤ n ≤ 224; de hecho con 6 en lugar de 7). El Teorema 6.3 sólo
necesita que |Exc| esté acotado por una constante absoluta C: basta entonces ⌊Z/2^D⌋ > 2C(2^D − 1).

**Datos de un intervalo.** Sea I un intervalo de S y D ≥ 1 con |I| ≥ 15·2^D. Para 0 ≤ i < D y r ∈ ℤ/2^i, el
bloque Q_I(r,i) = I ∩ (r + 2^i ℤ) es una AP de diferencia 2^i con al menos 14 términos; sus dos "hijos" son
sus intersecciones con las dos clases módulo 2^{i+1} sobre r. El Lema 6.1 da un *hijo temprano* y un conjunto
Exc_I(r,i) de a lo sumo 7 elementos de ese hijo. Fijamos una elección y ponemos
Bad(I) = ⋃_{r,i} Exc_I(r,i), de modo que |Bad(I)| ≤ 7(2^D − 1). Definimos el orden lineal <_I en ℤ/2^D:
σ <_I σ' si, en el primer nivel i en que difieren (σ ≡ σ' mód 2^i, σ ≢ σ' mód 2^{i+1}), σ está en el hijo
temprano de Q_I(σ mód 2^i, i). Escribimos res(a) para el residuo de a módulo 2^D. (En esta sección N := 2^D es notación local.)

**Lema 6.2.** Sean I, D como arriba.
 (A) Si a, b ∈ I, res(a) <_I res(b) y a ∉ Bad(I), entonces a ≺ b.
 (B) Sean t ∈ S ∖ I y v ∈ I con res(t) ≠ res(v) y u := 2v − t ∈ I. (La hipótesis t ∉ I no se usa en la
   demostración; se incluye porque es el caso de interés.)
   (B1) Si res(t) <_I res(v) y u ∉ Bad(I), entonces t ≺ v.
   (B2) Si res(v) <_I res(t) y v ∉ Bad(I), entonces v ≺ t.

*Demostración.* (A) Si i es el primer nivel en que difieren y r el residuo común módulo 2^i, a está en el
hijo temprano de Q_I(r,i), no es excepcional, y b está en el otro hijo; se aplica 6.1.
(B) Sea i el primer nivel en que res(t) y res(v) difieren y r el residuo común módulo 2^i. Entonces
u ≡ 2v − t ≡ r (mód 2^i), luego u ∈ Q_I(r,i), y u ≡ t (mód 2^{i+1}) porque 2(v − t) ≡ 0 (mód 2^{i+1}): u está
en el hijo "de t" y v en el otro. Además {u, v, t} es una 3-AP en S con término medio v (u ≠ t porque v ≠ t).
(B1) El hijo de t es el temprano y u ∉ Exc_I(r,i): u ≺ v. Por la regla del punto medio v es el último de los
tres: t ≺ v. (B2) v está en el hijo temprano y no es excepcional, u en el tardío: v ≺ u, luego v es el
primero: v ≺ t. ∎

**Teorema 6.3 (cadena).** Sean m ≥ 1, D ≥ 1 con 2^D ≥ 2m, y Z ≥ 15·4^D. No existe la siguiente configuración
en un conjunto S ordenado sin 3-AP monótonas:
 (i) intervalos de S, I¹ < I² < ⋯ < I^m (cada uno por encima del anterior), todos de longitud ≥ Z;
 (ii) para cada k < m, intervalos U_k ⊆ I^k y V_{k+1} ⊆ I^{k+1} de longitud ≥ Z tales que
   2·máx V_{k+1} − mín U_k ≤ máx I^{k+1}  ("I^{k+1} alcanza hacia abajo"), o bien
   2·mín U_k − máx V_{k+1} ≥ mín I^k  ("I^k alcanza hacia arriba");
 (iii) un intervalo Y ⊆ I¹ de longitud ≥ Z y un conjunto X ⊆ S con máx X < mín Y que contiene un
   representante de cada clase de residuos módulo 2^D, tales que todo x ∈ X precede a todo y ∈ Y, y
   2y − x ∈ I^m para todo y ∈ Y, x ∈ X.

*Observación.* Si g_k es el número de enteros entre I^k e I^{k+1}, la condición (ii) se cumple (con U_k los
Z mayores elementos de I^k y V_{k+1} los Z menores de I^{k+1}) siempre que
g_k ≤ máx(|I^k|, |I^{k+1}|) − 3Z. Es decir: **cada hueco debe ser más corto, con margen 3Z, que al menos uno de
los dos intervalos que separa.** (Comprobación: con esas elecciones, 2·máx V_{k+1} − mín U_k =
mín I^{k+1} + g_k + 3Z − 2 ≤ máx I^{k+1} equivale a |I^{k+1}| ≥ g_k + 3Z − 1, y simétricamente
2·mín U_k − máx V_{k+1} ≥ mín I^k equivale a |I^k| ≥ g_k + 3Z − 1.)

*Demostración.* Supongamos la configuración. Sea N = 2^D y <_k := <_{I^k} (los datos de 6.2 existen porque
|I^k| ≥ Z ≥ 15·2^D). Para k < m sea λ(k) = k+1 si vale la primera alternativa de (ii) y λ(k) = k si no.

*Paso 1 (residuos).* Buscamos residuos η, α_1,…,α_{m−1}, β_2,…,β_m, ζ ∈ ℤ/N con
   η <_1 α_1;  α_k <_{λ(k)} β_{k+1} (1 ≤ k < m);  β_k <_k α_k (2 ≤ k < m);  β_m <_m ζ
(si m = 1, sólo η <_1 ζ). Es una sucesión e_0, e_1, …, e_M (M = 2m − 1) con e_{j−1} <_{O_j} e_j para órdenes
lineales dados O_1,…,O_M de ℤ/N. Se elige e_0 mínimo para O_1 y, dado e_{j−1} con rango ≤ j − 1 en O_j (rango
= número de elementos menores), se toma e_j entre los al menos N − j elementos mayores que e_{j−1} en O_j —
hay alguno porque N ≥ 2m > j —, y de entre ellos el de menor rango en O_{j+1}, que es ≤ N − (N − j) = j.

*Paso 2 (elementos).* Como ⌊Z/N⌋ ≥ 15N > 14(N − 1) ≥ 2·máx_k |Bad(I^k)|, se pueden elegir sucesivamente:
 y ∈ Y con res(y) = η e y ∉ Bad(I¹); x ∈ X con res(x) ≡ 2η − ζ, de modo que z := 2y − x ∈ I^m tiene res(z) = ζ;
 y para k = 1,…,m−1: t_k ∈ U_k con res(t_k) = α_k y t_k ∉ Bad(I^k); después v_{k+1} ∈ V_{k+1} con
 res(v_{k+1}) = β_{k+1}, v_{k+1} ∉ Bad(I^{k+1}) y, si λ(k) = k+1, además 2v_{k+1} − t_k ∉ Bad(I^{k+1}) (la
 aplicación v ↦ 2v − t_k es inyectiva, así que esto excluye a lo sumo |Bad(I^{k+1})| valores más).

*Paso 3 (cadena).* Afirmamos y ≺ t_1 ≺ v_2 ≺ t_2 ≺ ⋯ ≺ v_m ≺ z (si m = 1: y ≺ z).
 – y ≺ t_1, v_k ≺ t_k (2 ≤ k < m) y v_m ≺ z: Lema 6.2(A) en I¹, I^k, I^m (el primer elemento no está en Bad).
 – t_k ≺ v_{k+1}: si λ(k) = k+1, es 6.2(B1) con I = I^{k+1}, t = t_k, v = v_{k+1}: u = 2v_{k+1} − t_k ≤
   2·máx V_{k+1} − mín U_k ≤ máx I^{k+1} y u > v_{k+1} ≥ mín I^{k+1}, luego u ∈ I^{k+1}, y u ∉ Bad(I^{k+1}).
   Si λ(k) = k, es 6.2(B2) con I = I^k, v = t_k, t = v_{k+1}: u = 2t_k − v_{k+1} ≥ mín I^k, u < t_k, luego
   u ∈ I^k, y t_k ∉ Bad(I^k).
Por transitividad y ≺ z. Pero x < y < z = 2y − x es una 3-AP en S con x ≺ y, y la regla del punto medio da
z ≺ y. Contradicción. ∎

**Corolario 6.4 (rachas geométricas).** Sean ρ > 1 y θ ∈ ℝ, y sea χ(n) la paridad de ⌊log_ρ n − θ⌋. Ninguna de
las dos clases de χ es permutable; en particular, la partición de ℕ en las clases de χ no es una solución de
#197, para ningún ρ > 1 y ninguna fase θ.
(Comparación con trabajos previos, véase §1; nada de ello se ha verificado aquí. Para ρ ≥ 2 toda racha
contiene un intervalo [P, 2P − 2], así que "ninguna clase es permutable" ya se sigue en dos líneas del
Corolario I de Lopez; para ρ = 2 con la fase diádica, Kasel prueba que la partición no es solución. Para
ρ = 2^{1/(2k+1)}, k ≥ 1, el resultado corresponde al Teorema 7.2 del borrador de Lopez ("ninguna clase es
permutable"), y para ρ > √3 a su resultado "Run colourings" ("no ambas clases permutables"). El rango 1 < ρ ≤ √3 con log_ρ 2 no entero impar no
aparece, que sepamos, en esos trabajos. La demostración que sigue es uniforme y sólo depende de Sharma.)

*Demostración.* Las rachas son R_j = {n : ρ^{j+θ} ≤ n < ρ^{j+1+θ}}, de longitud r_j = (ρ−1)ρ^{j+θ} + O(1), y
r_{j+1} − r_j → ∞. Sea log_ρ 2 = q + s con q entero ≥ 0 y 0 ≤ s < 1, y sea S una clase de χ; supongamos que S
tiene una lista sin 3-AP monótonas. En los dos casos siguientes se construye, para j grande de la paridad de
S, una configuración prohibida por el Teorema 6.3 formada por rachas I^k := R_{j+2(k−1)}, k = 1,…,m: son
intervalos de S de longitud ≥ Z, y el hueco entre I^k e I^{k+1} es la racha R_{j+2k−1}, con
r_{j+2k} − r_{j+2k−1} ≥ 3Z, de modo que (ii) se cumple por la Observación. Además, todo conjunto finito X ⊆ S
precede a todo elemento suficientemente grande de S, porque la lista es de tipo ω.

*Caso A: no ocurre (s = 0 y q impar).* Pongamos ψ(n) = log_ρ n − θ − j ∈ [0,1) para n ∈ R_j. Entonces
2n ∈ R_{j+q} si ψ(n) < 1 − s y 2n ∈ R_{j+q+1} si ψ(n) ≥ 1 − s. Hay un entero par h ∈ {q, q+1} y un intervalo
abierto no vacío F ⊂ [0,1) (F = (0, 1−s) si h = q; F = (1−s, 1) si h = q+1) tal que ψ(n) ∈ F implica
2n ∈ R_{j+h}. Fijemos un subintervalo cerrado F' ⊂ F de longitud positiva, m = h/2 + 1, D con 2^D ≥ 2m,
Z = 15·4^D, y X ⊆ S con un representante de cada residuo módulo 2^D (S contiene rachas de longitud ≥ 2^D);
K = máx X. Sea Y := {n ∈ R_j : ψ(n) ∈ F'}: es un intervalo de longitud → ∞ con j, y para y ∈ Y, x ∈ X el punto
2y − x está en R_{j+h} = I^m, porque 2y lo está con ψ(2y) (medido en R_{j+h}) a distancia positiva fija de los
extremos y K es constante. Se cumple (iii).

*Caso B: s = 0 y q impar (es decir, ρ^q = 2).* Sean m = (q+1)/2, D con 2^D ≥ 2m, Z = 15·4^D, y X ⊆ S con un
representante de cada residuo módulo 2^D y **mín X ≥ 2Z + 2** (existe: S contiene rachas de longitud ≥ 2^D por
encima de 2Z + 2); K = máx X. Sea a_j = mín R_j = ⌈ρ^{j+θ}⌉. Como ρ^{j+q+θ} = 2ρ^{j+θ} y a_j − 1 < ρ^{j+θ} ≤ a_j,
se tiene 2a_j − 1 ≤ a_{j+q} ≤ 2a_j. Sea Y := [a_j, a_j + Z − 1] ⊆ R_j. Para y ∈ Y, x ∈ X:
2y − x ≤ 2(a_j + Z − 1) − (2Z + 2) = 2a_j − 4 < a_{j+q}, y 2y − x ≥ 2a_j − K ≥ a_{j+q} − r_{j+q−1} = a_{j+q−1} en
cuanto r_{j+q−1} ≥ K. Luego 2y − x ∈ R_{j+q−1} = I^m (q − 1 es par, así que es una racha de S; si q = 1, m = 1
e I^m = I¹ = R_j). Se cumple (iii).

En ambos casos se obtiene una configuración prohibida por el Teorema 6.3. Como el argumento vale para las dos
clases, ninguna es permutable. ∎

**Corolario 6.5 (condición necesaria para coloraciones por rachas).** Sea (A,B) una solución, c una de sus
clases, y m ≥ 2, D, Z como en 6.3. Sean I¹ < ⋯ < I^m rachas (intervalos maximales) consecutivas de c, todas de
longitud ≥ Z, y supóngase que hay un intervalo Y ⊆ I¹ con |Y| ≥ Z y un conjunto X ⊆ c, con un representante
de cada clase módulo 2^D, máx X < mín Y, todo x ∈ X anterior a todo y ∈ Y en la lista de c, y 2y − x ∈ I^m
para todo y ∈ Y, x ∈ X ("ventana de duplicación de I¹ a I^m"). Entonces para algún k < m la racha de la otra
clase situada entre I^k e I^{k+1} tiene longitud > máx(|I^k|, |I^{k+1}|) − 3Z. (Para m = 1 el Teorema 6.3
dice simplemente que no hay ventana de duplicación de una racha en sí misma.)

*Demostración.* Si todas esas rachas intermedias tuvieran longitud ≤ máx(|I^k|, |I^{k+1}|) − 3Z, por la
Observación se cumpliría (ii), y con (i) y (iii) se tendría la configuración prohibida por 6.3. ∎

**Corolario 6.6.** No es solución ninguna partición (A,B) cuyas rachas R_1 < R_2 < ⋯ (de longitudes r_j,
alternando de clase) cumplan: (a) r_{j+1} − r_j → ∞; (b) existe m_0 tal que todo intervalo [n, 2n] corta a lo
sumo a 2m_0 − 2 rachas; (c) para alguna clase c hay, para todo L, una racha R_j ⊆ c y un intervalo Y ⊆ R_j
con |Y| ≥ L tal que 2Y − [0, L] está contenido en una racha de c.

*Demostración.* Supongamos que (A,B) es solución. Fijemos D con 2^D ≥ 2m_0, Z = 15·4^D, y X ⊆ c con un
representante de cada clase módulo 2^D (existe: c contiene rachas de longitud ≥ 2^D por (a)); sea K = máx X.
Por (a), para j ≥ j_0 se tiene r_j ≥ Z y r_j ≤ r_{j+1} − 3Z. Apliquemos (c) con L ≥ máx(Z, K) tan grande que la
ventana quede por encima de R_{j_0}, de K y de todos los elementos de la lista de c hasta el último x ∈ X
(posible: por (a) las longitudes son eventualmente crecientes y no acotadas, así que una racha de longitud ≥ L
tiene índice j ≥ j(L) → ∞; y la lista es de tipo ω): se obtiene
Y ⊆ R_j =: I¹ con 2Y − X ⊆ 2Y − [0,L] ⊆ R_{j'} =: I^m (j' ≥ j, pues 2·máx Y > máx Y), X ≺ Y y máx X < mín Y. Las rachas de c entre R_j y R_{j'}
son I¹ < ⋯ < I^m con m ≤ m_0 por (b) (todas cortan a [mín Y, 2·mín Y]), luego 2^D ≥ 2m. Si m = 1 hay
contradicción con 6.3 directamente; si m ≥ 2, cada racha intermedia R_i cumple r_i ≤ r_{i+1} − 3Z, contra 6.5. ∎

**Corolario 6.6b (ventana de frontera).** Sea S una clase de una solución, m, D, Z como en 6.3, y X ⊆ S con un
representante de cada clase módulo 2^D y mín X ≥ 2Z + 2; sea K = máx X. Sea a > K + Z un entero tal que todo
x ∈ X precede a todo elemento de S que sea ≥ a − Z, y sean I¹ < ⋯ < I^m intervalos de S que cumplen (i) y (ii)
de 6.3. Entonces no puede ocurrir ninguna de las dos situaciones siguientes:
 (inf) [a, a + Z − 1] ⊆ I¹ y [2a − K, 2a − 4] ⊆ I^m;
 (sup) [a − Z, a − 1] ⊆ I¹ y [2a − 2Z − K, 2a − 2Z − 4] ⊆ I^m.

*Demostración.* En (inf) se toma Y = [a, a+Z−1]: para y ∈ Y, x ∈ X, 2a − K ≤ 2y − x ≤ 2(a+Z−1) − (2Z+2) = 2a − 4.
En (sup) se toma Y = [a−Z, a−1]: 2a − 2Z − K ≤ 2y − x ≤ 2(a−1) − (2Z+2) = 2a − 2Z − 4. En ambos casos
máx X < mín Y, X precede a Y y 2y − x ∈ I^m: es (iii) de 6.3. ∎

*Lectura.* Sea a el primer elemento de una racha R de la clase c, precedida por una racha R⁻ de la otra clase,
ambas de longitud ≥ Z, y supóngase que el tramo [2a − 2Z − K, 2a − 4] (justo debajo de 2a) es monocromático,
de clase c*. Si c* = c, hay una ventana desde el principio de R hasta ese tramo (inf); si c* es la otra
clase, la hay desde el final de R⁻ (sup). En cualquiera de los dos casos, la racha de clase c* adyacente a la
frontera a y la racha de clase c* que contiene el tramo **no pueden estar unidas por una cadena de enlaces**.
Así, bajo esas hipótesis (rachas adyacentes de longitud ≥ Z y tramo monocromático bajo 2a) toda frontera lejana
produce una ventana de longitud Z para una de las dos clases, también en las coloraciones en las que duplicar
cambia siempre de clase; el caso B de 6.4 es un ejemplo. Si hay otra frontera dentro del tramo, el corolario no
dice nada.

**Comprobaciones por SAT (no forman parte de la demostración; salidas con sus órdenes de ejecución en
`results/chain_checks.txt`).** (a) `chain_m1.py`: en las constantes del enunciado con m = 1, D = 1, Z = 60, S = {1,2} ∪ [a, 2a+117],
Y = [a, a+59], con 1 y 2 anteriores a todo Y, no admite orden sin 3-AP para a = 100, 200, 333; el revisor
comprobó además 13 instancias más (otros X, o X = {1,2} con otras posiciones de Y e I) y, para m = 2, D = 2, Z = 240, cuatro instancias (mediante
subinstancias insatisfacibles; un solo solver, sin certificados). (b) `hole_test2.py`: S = [150,200) ∪ [200+g, 340] con las relaciones "2y − a precede a y"
(a ∈ {0,1}, ambas en S) no admite orden para huecos g ≤ 60 (probados 20, 40, 57, 59, 60) y sí para g = 61,
62, 65, 70, 80; a escala doble, [300,400) ∪ [400+g, 680], no hay orden para g = 100, 120, 132 (racha superior
149) y sí para g = 133, 140. El cociente hueco/racha superior en el umbral pasa de 0.74 a 0.89; esto es
compatible con 6.3, que garantiza la no existencia de orden cuando el hueco es ≤ racha superior − 3Z. (c) `geo_runs.py`: para ρ = 1.5, 1.3,
1.19, √2 (caso A de 6.4) y para 2^{1/3} y 2 (caso B), ninguna de las dos clases de la coloración geométrica restringida a [1,n] (n entre 400 y
720) admite un orden sin 3-AP en el que los elementos ≤ 12 precedan a los ≥ 40 (para ρ = 2: los ≤ 31 antes que
los ≥ 64, y los ≤ 63 antes que los ≥ 128). Las constantes del Teorema
6.3 no están optimizadas.

**Relación con trabajos previos (según §1; no verificado).** Para m = 1 el Teorema 6.3 es del mismo tipo que
el Corolario I de Lopez (intervalo [P, 2P − v + 6] con v, v+1 tempranos): más general en X (cualquier par de
elementos tempranos de paridades distintas) y más débil en longitudes (necesita Z = 60). Su "Gadget P with a
hole" trata un hueco en una configuración concreta. El Teorema 6.3 admite cualquier número m de intervalos,
bajo sus hipótesis: longitudes ≥ Z = 15·4^D ≥ 60m², cada hueco más corto que uno de sus vecinos con margen 3Z,
y la ventana (iii). La demostración usa la rigidez de Sharma en todos los niveles 2-ádicos hasta profundidad
D ≈ log₂ m y un argumento de rangos.

### 6.B Cadena generalizada: enlaces por 4-AP y familias de inversiones

El Teorema 6.3 admite una variante más general en dos direcciones (con constantes mayores, Z ≥ 16·8^D, de modo
que formalmente no lo contiene): los intervalos consecutivos de la cadena
pueden enlazarse a través de un tercer intervalo (usando la alternancia a lo largo de una AP de cuatro
términos), y la ventana de duplicación puede sustituirse por cualquier familia de pares cuya inversión se
conozca. S, ≺, res, <_I y Bad(I) son como antes.

**Lema 6.7 (alternancia).** Si a_1 < a_2 < a_3 < a_4 es una AP contenida en S, entonces
a_1 ≺ a_2 ⟺ a_3 ≺ a_4.

*Demostración.* Por la regla del punto medio, a_3 es el primero o el último de {a_2, a_3, a_4} y a_2 el primero
o el último de {a_1, a_2, a_3}. Si a_3 ≺ a_4, a_3 es el primero de su terna: a_3 ≺ a_2; entonces a_2 no es el
primero de {a_1,a_2,a_3}, luego es el último: a_1 ≺ a_2. Si a_4 ≺ a_3, a_3 es el último: a_2 ≺ a_3; entonces
a_2 es el primero de {a_1,a_2,a_3}: a_2 ≺ a_1. ∎

**Definición (enlace).** Sean D ≥ 1 y Z. Un *enlace* es una terna (U, V, L) de intervalos de S con |U|, |V| ≥ Z,
máx U < mín V, |L| ≥ 15·2^D, de uno de estos cuatro tipos (las condiciones son para todo t ∈ U y todo v ∈ V):
 (α) v ∈ L y 2v − t ∈ L;  (β) t ∈ L y 2t − v ∈ L;  (γ) 2v − t ∈ L y 3v − 2t ∈ L;  (δ) 2t − v ∈ L y 3t − 2v ∈ L.
Para t ∈ U, v ∈ V con res(t) ≠ res(v) definimos el *testigo* g(t,v) ∈ L:

| tipo | si res(t) <_L res(v) | si res(v) <_L res(t) |
|---|---|---|
| (α) | 2v − t | v |
| (β) | t | 2t − v |
| (γ) | 2v − t | 3v − 2t |
| (δ) | 3t − 2v | 2t − v |

**Lema 6.8 (enlace).** Sea (U, V, L) un enlace y t ∈ U, v ∈ V con res(t) ≠ res(v) y g(t,v) ∉ Bad(L). Entonces
t ≺ v ⟺ res(t) <_L res(v).

*Demostración.* Como el orden es total y los residuos distintos, basta probar: si res(t) <_L res(v) entonces
t ≺ v, y si res(v) <_L res(t) entonces v ≺ t.
(α) Es el Lema 6.2(B) con I = L (cuya demostración no usa t ∉ I), elemento exterior t, v ∈ L y u = 2v − t ∈ L:
(B1) da t ≺ v si res(t) <_L res(v) y u ∉ Bad(L); (B2) da v ≺ t si res(v) <_L res(t) y v ∉ Bad(L).
(β) Es 6.2(B) con I = L, elemento exterior v, elemento de L igual a t, y u = 2t − v ∈ L: (B1) da v ≺ t si
res(v) <_L res(t) y u ∉ Bad(L); (B2) da t ≺ v si res(t) <_L res(v) y t ∉ Bad(L).
(γ) Sea d = v − t e i el primer nivel en que difieren res(t) y res(v) (2^i divide exactamente a d, i < D).
p = 2v − t = v + d y p' = 3v − 2t = v + 2d están en L, y t < v < p < p' es una AP en S: por 6.7,
t ≺ v ⟺ p ≺ p'. Como p = t + 2d ≡ t y p' ≡ v (mód 2^{i+1}), y p ≡ p' (mód 2^i), los residuos de p y p'
difieren por primera vez en el nivel i, con p en el hijo de t y p' en el hijo de v del mismo nodo; luego
res(p) <_L res(p') ⟺ res(t) <_L res(v). Si res(t) <_L res(v) y p ∉ Bad(L), 6.2(A) da p ≺ p', es decir t ≺ v;
si res(v) <_L res(t) y p' ∉ Bad(L), da p' ≺ p, es decir v ≺ t.
(δ) Análogo con q' = 3t − 2v = t − 2d < q = 2t − v = t − d < t < v, AP en S (q', q ∈ L): por 6.7,
q' ≺ q ⟺ t ≺ v; q' ≡ t, q ≡ v (mód 2^{i+1}), de modo que res(q') <_L res(q) ⟺ res(t) <_L res(v), y se aplica
6.2(A) a q', q con el testigo correspondiente. ∎

**Teorema 6.9 (cadena generalizada).** Sean m ≥ 1, D ≥ 1 con 2^D ≥ 2m, y Z ≥ 16·8^D. No existe la siguiente
configuración en un conjunto S ordenado sin 3-AP monótonas:
 (i) intervalos de S, J_1, …, J_m, disjuntos dos a dos (en cualquier posición relativa), de longitud ≥ Z;
 (ii) para cada k < m, un enlace (U_k, V_k, L_k) tal que uno de U_k, V_k está contenido en J_k y el otro en
   J_{k+1};
 (iii) una familia Π de pares (p, q) con p ∈ J_1, q ∈ J_m y **q ≺ p** para todo (p,q) ∈ Π, tal que para cada
   par de residuos (η, ζ) módulo 2^D hay al menos 16·4^D pares (p,q) ∈ Π con res(p) = η, res(q) = ζ y
   primeras componentes p distintas.

*Demostración.* Sea N = 2^D y B* la unión de Bad(J_k) (k ≤ m) y Bad(L_k) (k < m):
|B*| ≤ (2m−1)·7(N−1) < 7N² (pues 2m ≤ N). Para k < m llamamos A_k al de U_k, V_k contenido en J_k y B_{k+1}
al contenido en J_{k+1}.

*Residuos.* Como en 6.3, se eligen η, α_1, β_2, α_2, …, β_m, ζ ∈ ℤ/N con
   η <_{J_1} α_1;  α_k <_{L_k} β_{k+1} (k < m);  β_k <_{J_k} α_k (2 ≤ k < m);  β_m <_{J_m} ζ
(si m = 1: η <_{J_1} ζ). Son M = 2m − 1 pasos con órdenes lineales dados, y el argumento de rangos de 6.3
(e_0 mínimo para el primer orden; rango de e_j en el orden siguiente ≤ j; N ≥ 2m) da la sucesión.

*Elementos.* Cada elección se hace entre al menos 16N² candidatos de residuo prescrito (⌊Z/N⌋ ≥ 16N² en un
intervalo de longitud ≥ Z; 16·4^D = 16N² en (iii)) evitando B* y, en su caso, una condición más que excluye a
lo sumo 7(N−1) candidatos; como 7N² + 7N < 16N², siempre es posible. Se eligen: (p,q) ∈ Π con res(p) = η,
res(q) = ζ y p ∉ B*; y para k = 1,…,m−1, primero a_k ∈ A_k con res(a_k) = α_k y a_k ∉ B*, y después
b_{k+1} ∈ B_{k+1} con res(b_{k+1}) = β_{k+1}, b_{k+1} ∉ B* y g ∉ Bad(L_k), donde g es el testigo del par
formado por a_k y b_{k+1} (el menor de los dos en el papel de t). Esta última condición es alcanzable: según
la tabla, g es a_k (ya fuera de B*), o b_{k+1} (fuera de B*), o una función afín de b_{k+1} con coeficiente no
nulo para a_k fijo, que excluye a lo sumo |Bad(L_k)| valores.

*Cadena.* p ≺ a_1 por 6.2(A) en J_1; a_k ≺ b_{k+1} por el Lema 6.8, porque res(a_k) <_{L_k} res(b_{k+1})
(el lema da "precede el de menor residuo" sea cual sea de los dos el menor como entero); b_k ≺ a_k por 6.2(A)
en J_k; b_m ≺ q por 6.2(A) en J_m (si m = 1, p ≺ q por 6.2(A) en J_1). Así p ≺ q, contra q ≺ p. ∎

**Corolario 6.10 (ventana generalizada y configuraciones 1–2–3 y 1–2–3–4).** Sea S una clase de una solución con el orden de su
lista, m, D, Z como en 6.9, Y_0 un intervalo de S con |Y_0| ≥ Z, y X ⊆ S un conjunto con un representante de
cada clase de residuos módulo 2^D, máx X < mín Y_0, tal que todo x ∈ X precede a todo elemento de S que sea
≥ mín Y_0. Sean J_1, …, J_m intervalos de S enlazados como en 6.9 (i)–(ii).
 (0) No puede ocurrir que Y_0 ⊆ J_1 y 2u − a ∈ J_m para todo u ∈ Y_0, a ∈ X.
 (a) No puede ocurrir que 3u − 2a ∈ J_1 y 2u − a ∈ J_m para todo u ∈ Y_0, a ∈ X.
 (b) No puede ocurrir que 2u − a ∈ S, 3u − 2a ∈ J_1 y 4u − 2a − a' ∈ J_m para todo u ∈ Y_0 y a, a' ∈ X.

*Demostración.* Sean u ∈ Y_0, a ∈ X, v = 2u − a, w = 2v − u = 3u − 2a. Como a ≺ u y a < u < v es una AP en S,
v ≺ u; si además w ∈ S (casos (a) y (b)), como u < v < w es una AP en S y v ≺ u, v es el primero: v ≺ w.
(0) Π = {(u, v)} cumple (iii): dados (η, ζ), se toma a ∈ X con a ≡ 2η − ζ y u ∈ Y_0 con u ≡ η (mód 2^D).
(a) Π = {(w, v)} cumple (iii): dados (η, ζ), se toma a ∈ X con a ≡ 3ζ − 2η y u ∈ Y_0 con u ≡ 2ζ − η
(mód 2^D); entonces res(w) = η, res(v) = ζ, y hay ⌊Z/2^D⌋ ≥ 16·4^D valores de u, con w distintos.
(b) Para a' ∈ X sea z = 2v − a' = 4u − 2a − a'. Como v ≥ mín Y_0, a' ≺ v, y a' < v < z es una AP en S, luego
z ≺ v ≺ w. Π = {(w, z)} cumple (iii): dados (η, ζ) y fijado a ∈ X, se toma u ≡ 3^{−1}(η + 2a) y a' ∈ X con
a' ≡ 4u − 2a − ζ (mód 2^D). (Los apartados (0) y (a) sólo usan que X precede a Y_0.) ∎

*Lectura macroscópica.* En una coloración por rachas largas: (6.10(0), que extiende 6.3 a cadenas de enlaces
α–δ en posición arbitraria) y y 2y no pueden estar en rachas de la misma clase enlazadas entre sí por una
cadena de enlaces; (6.10a) si y, 2y, 3y están en la clase, las rachas
de 2y y 3y no pueden estar enlazadas; (6.10b) si y, 2y, 3y, 4y están en la clase, las de 3y y 4y no pueden
estarlo. El caso de (a) con 2y y 3y en una misma racha es del tipo del "Gadget P" de Lopez, y el Teorema 6.3
con m = 2 contiene configuraciones del tipo de su "Gadget F" (ambos descritos en §1 según su borrador; no
verificados).

**Exploración numérica (heurística; no es una demostración).** `config_scan.py` evalúa, en el límite
macroscópico (rachas como intervalos reales; enlaces α/β si el hueco es menor que la mayor de las dos rachas,
enlaces γ/δ por muestreo en una rejilla; puntos "interiores" a más del 3 % de los extremos de su racha; sin los
márgenes Z de los teoremas), si un patrón log-periódico de rachas contiene alguna de las tres configuraciones:
W (la de 6.10(0)), C123 (6.10(a)) o C1234 (6.10(b)). La muestra (`gen_patterns.py`, semilla 2026,
`results/random_patterns.txt`) consta de 4000 patrones: número de arcos k elegido uniformemente en {2,…,8},
periodo del patrón P uniforme en [0.4, 3] octavas, cortes uniformes, rechazando los patrones con algún arco
menor que 0.05 octavas (por lo que la muestra aceptada no es uniforme en k: 1080, 868, 711, 517, 391, 263 y
170 patrones para k = 2,…,8); los colores alternan a lo largo de la recta, de modo que para k impar la
coloración tiene periodo 2P. Resultado (`results/config_scan_random.txt`): 3967 patrones contienen alguna
configuración (3942 contienen W) y 33 ninguna; entre estos últimos están los patrones casi diádicos (dos arcos
de ≈ 1 octava) y los de P ≈ 1 con k impar, en los que duplicar cambia de clase casi siempre. Los 33 son casos
límite: si cada racha se alarga por ambos extremos un 2 % (resp. un 5 %) de su longitud al decidir enlaces y pertenencias, sin margen interior
(`none_robust.py`, `results/none_robust.txt`), sólo 2 (resp. 0) siguen sin ninguna configuración; esta
inflación no está justificada por los teoremas y sólo indica que los patrones no excluidos están cerca de la
frontera de las condiciones.

**Comprobaciones por SAT de 6.10 (no forman parte de la demostración; `results/config_checks.txt`).**
`m23_test.py` (configuración (a), X = {1,2,3,4} temprano): sin orden cuando el hueco entre los intervalos de
2u − a y de 3u − 2a es más corto que uno de ellos (huecos 17 y 79), con orden cuando es mayor o igual que ambos
(huecos 49, 65, 139). `m234_test.py` (configuración (b)): sin orden con hueco 13 entre los intervalos de
3u − 2a y de 4u − 2a − a' (esta instancia contiene además una ventana del intervalo de 2u − a al de
4u − 2a − a', así que no aísla (b)); con orden con hueco 56 (≥ ambos); la tercera ejecución es un control en
el que el intervalo no contiene todos los 3u − 2a. El revisor comprobó además el Lema 6.8 sobre órdenes
generados por SAT (unas 51 000 comprobaciones), el Teorema 6.9 a escala reducida con un enlace de tipo γ como
único enlace (sin orden con el enlace; con orden al quitarlo o desplazarlo) y el Corolario 6.10(a),(b) en las
constantes del enunciado con m = 1, D = 1, Z = 128 (subinstancias insatisfacibles; un solo solver, sin
certificados).

### 6.C Enlaces de progresión (enlaces derivados)

Los cuatro tipos de enlace de 6.B son casos de un mismo mecanismo: el orden relativo de dos términos
consecutivos se propaga, alternando, a lo largo de toda progresión contenida en S. Esto permite enlazar dos
intervalos a través de una progresión de cualquier longitud cuyos términos intermedios sólo tienen que estar
en S. S, ≺, res, <_I y Bad(I) son como en el resto de la sección 6. (El Lema 6.11 es elemental; no hemos comprobado si los
gadgets del borrador de Lopez descritos en §1 usan esta misma alternancia.)

**Lema 6.11 (alternancia a lo largo de una progresión).** Sean k_0 < k_1 enteros y (x_k)_{k_0 ≤ k ≤ k_1} una
progresión aritmética creciente contenida en S. Para j, k ∈ [k_0, k_1 − 1]:
 si j ≡ k (mód 2), entonces x_j ≺ x_{j+1} ⟺ x_k ≺ x_{k+1};
 si j ≢ k (mód 2), entonces x_j ≺ x_{j+1} ⟺ x_{k+1} ≺ x_k.
(El Lema 6.7 es el caso k = j + 2.)

*Demostración.* Basta el caso k = j + 1 (el general se sigue por inducción sobre |k − j|). Por la regla del
punto medio, x_{j+1} es el primero o el último de {x_j, x_{j+1}, x_{j+2}}. Si x_j ≺ x_{j+1}, es el último:
x_{j+2} ≺ x_{j+1}. Si x_{j+1} ≺ x_j, es el primero: x_{j+1} ≺ x_{j+2}. ∎

**Definición (enlace de progresión).** Sean D ≥ 1 y Z. Un *enlace de progresión de orden s* (s ∈ ℤ) es una
cuaterna (U, V, L, s) donde U, V, L son intervalos de S con |U|, |V| ≥ Z, máx U < mín V y |L| ≥ 15·2^D, tal que
para todo t ∈ U y todo v ∈ V, escribiendo x_k := t + k(v − t) (así x_0 = t, x_1 = v):
 (P1) x_k ∈ S para todo entero k con mín(0, s) ≤ k ≤ máx(1, s + 1);
 (P2) x_s ∈ L y x_{s+1} ∈ L.
Los enlaces de 6.B son los de orden s = 1 (α), −1 (β), 2 (γ) y −2 (δ); el orden s = 0 significa U, V ⊆ L.
Para t ∈ U, v ∈ V con res(t) ≠ res(v), el *testigo* es g(t,v) := x_κ, donde κ es el índice **par** de
{s, s+1} si res(t) <_L res(v), y el índice **impar** si res(v) <_L res(t). (Para |s| ≤ 2, s ≠ 0, es la tabla
de 6.B.)

**Lema 6.12 (enlace de progresión).** Sea (U, V, L, s) un enlace de progresión y t ∈ U, v ∈ V con
res(t) ≠ res(v) y g(t,v) ∉ Bad(L). Entonces t ≺ v ⟺ res(t) <_L res(v).

*Demostración.* Sea d = v − t > 0 e i el primer nivel en que difieren res(t) y res(v): 2^i divide exactamente
a d e i < D. Para todo k, x_k ≡ t (mód 2^i); además x_k ≡ t (mód 2^{i+1}) si k es par y x_k ≡ v (mód 2^{i+1})
si k es impar (porque kd ≡ 0 ó d módulo 2^{i+1} según la paridad de k). Sean e y o los términos de índice par
e impar de {x_s, x_{s+1}}. Ambos están en L, en el bloque Q_L(r, i) (r el residuo común módulo 2^i), e en el
hijo "de t" y o en el hijo "de v". Como el orden <_L entre dos residuos que difieren por primera vez en el
nivel i sólo depende de sus clases módulo 2^{i+1},
   res(e) <_L res(o) ⟺ res(t) <_L res(v).   (1)
Por (P1), (x_k) con k entre mín(0,s) y máx(1,s+1) es una progresión creciente contenida en S que contiene los
pares (x_0, x_1) y (x_s, x_{s+1}). Por el Lema 6.11: si s es par, t ≺ v ⟺ x_s ≺ x_{s+1}, y aquí e = x_s,
o = x_{s+1}; si s es impar, t ≺ v ⟺ x_{s+1} ≺ x_s, y aquí e = x_{s+1}, o = x_s. En ambos casos
   t ≺ v ⟺ e ≺ o.   (2)
Si res(t) <_L res(v): por (1) res(e) <_L res(o), el testigo es e ∉ Bad(L), y 6.2(A) da e ≺ o; por (2), t ≺ v.
Si res(v) <_L res(t): res(o) <_L res(e), el testigo es o ∉ Bad(L), y 6.2(A) da o ≺ e; por (2), v ≺ t. ∎

**Teorema 6.13 (cadena con enlaces de progresión).** El Teorema 6.9 sigue siendo cierto, con las mismas
constantes (2^D ≥ 2m, Z ≥ 16·8^D), si en su hipótesis (ii) se admite para cada k < m un enlace de progresión
(U_k, V_k, L_k, s_k) de orden s_k ∈ ℤ arbitrario (uno de U_k, V_k contenido en J_k y el otro en J_{k+1}).

*Demostración.* Es la de 6.9 con el Lema 6.12 en lugar del 6.8; sólo hay que volver a comprobar que la
condición "g ∉ Bad(L_k)" es alcanzable al elegir b_{k+1} una vez fijado a_k. Sea t el menor y v el mayor de
a_k, b_{k+1}. Los residuos α_k = res(a_k) <_{L_k} β_{k+1} = res(b_{k+1}) están fijados de antemano, así que el
índice κ ∈ {s_k, s_k + 1} del testigo está determinado, y g = (1 − κ)t + κv. Si a_k = t: g es a_k (κ = 0), que
ya está fuera de B* ⊇ Bad(L_k), o es una función afín de b_{k+1} = v con coeficiente κ ≠ 0. Si a_k = v: g es
a_k (κ = 1) o una función afín de b_{k+1} = t con coeficiente 1 − κ ≠ 0. En los casos afines la aplicación es
inyectiva y excluye a lo sumo |Bad(L_k)| ≤ 7(2^D − 1) candidatos, como en 6.9. El resto de la demostración
(residuos por rangos, recuento de candidatos, cadena p ≺ a_1 ≺ b_2 ≺ ⋯ ≺ q contra q ≺ p) no cambia. ∎

**Corolario 6.14 (ventanas de orden n).** Sea S una clase de una solución con el orden de su lista, m, D, Z
como en 6.9, Y_0 un intervalo de S con |Y_0| ≥ Z, y X ⊆ S con un representante de cada clase de residuos
módulo 2^D, máx X < mín Y_0, tal que todo x ∈ X precede a todo u ∈ Y_0. Sean J_1, …, J_m intervalos de S
disjuntos de longitud ≥ Z, enlazados por enlaces de progresión como en 6.13. Sea n ≥ 1 y, para u ∈ Y_0 y a ∈ X,
x_k := a + k(u − a). No puede ocurrir que para todo u ∈ Y_0 y todo a ∈ X se tenga x_k ∈ S (2 ≤ k ≤ n + 1) y
 – si n es impar: x_n ∈ J_1 y x_{n+1} ∈ J_m;
 – si n es par: x_{n+1} ∈ J_1 y x_n ∈ J_m.
(El caso n = 1 contiene a 6.10(0) y el caso n = 2 a 6.10(a): aquí se admiten enlaces de progresión.)

*Demostración.* a = x_0 < u = x_1 < ⋯ < x_{n+1} es una progresión en S con x_0 ≺ x_1; por el Lema 6.11,
x_k ≺ x_{k+1} si y sólo si k es par. Si n es impar, x_{n+1} ≺ x_n y tomamos Π = {(p, q) = (x_n, x_{n+1})};
si n es par, x_n ≺ x_{n+1} y tomamos Π = {(p, q) = (x_{n+1}, x_n)}. En ambos casos p ∈ J_1, q ∈ J_m y q ≺ p.
Π cumple (iii) de 6.9: dados los residuos prescritos r_n, r_{n+1} de x_n, x_{n+1}, sea δ = r_{n+1} − r_n; se
toma a ∈ X con a ≡ r_n − nδ y u ∈ Y_0 con u ≡ a + δ (mód 2^D), de modo que x_n ≡ a + nδ ≡ r_n y
x_{n+1} ≡ r_{n+1}. Hay al menos ⌊Z/2^D⌋ ≥ 16·4^D tales u, y p es función inyectiva de u para a fijo
(coeficiente n ó n + 1). El Teorema 6.13 da la contradicción. ∎

*Lectura macroscópica.* En una coloración por rachas largas, si y, 2y, …, (n+1)y están en la misma clase, las
rachas de ny y de (n+1)y no pueden estar unidas por una cadena de enlaces de progresión.

*Versión de frontera.* Sea además mín X ≥ 2Z + 2, K = máx X, y c un entero. El caso n = 1 con
Y_0 = [c, c + Z − 1] y K < c (resp. Y_0 = [c − Z, c − 1] y K < c − Z) da el Corolario 6.6b para cadenas de
enlaces de progresión, con las constantes de 6.9: si X precede a Y_0 en la lista, no puede ocurrir Y_0 ⊆ J_1 y
[2c − K, 2c − 4] ⊆ J_m (resp. [2c − 2Z − K, 2c − 2Z − 4] ⊆ J_m). (El cálculo es el de 6.6b: para u ∈ Y_0 y
x ∈ X, 2u − x queda en ese tramo.)

**Complemento 6.13b (familias de inversiones con pares exceptuados).** Si 2^D ≥ 2m + 2, los Teoremas 6.9 y
6.13 siguen siendo ciertos con (iii) debilitada así: existe un conjunto E de pares de residuos módulo 2^D tal
que para cada η hay a lo sumo dos ζ con (η, ζ) ∈ E, y la condición de (iii) (al menos 16·4^D pares (p,q) ∈ Π
con res(p) = η, res(q) = ζ y primeras componentes distintas) sólo se pide para los pares (η, ζ) ∉ E.

*Demostración.* En el argumento de rangos (Paso 1 de 6.3, usado en 6.9), el último residuo ζ = e_M
(M = 2m − 1) se elige entre los al menos N − M elementos mayores que e_{M−1} en el último orden, sin más
condición; η = e_0 ya está fijado. Como N − M ≥ 3, puede elegirse ζ con (η, ζ) ∉ E. El resto no cambia. ∎

**Corolario 6.17 (inversiones de segundo orden).** Sea S una clase de una solución con el orden de su lista;
m ≥ 1, D con 2^D ≥ 2m + 2, Z ≥ 16·8^D. Sean I un intervalo de S; Y_0, T ⊆ I intervalos con |Y_0|, |T| ≥ Z;
X ⊆ S con un representante de cada clase de residuos módulo 2^D, máx X < mín Y_0, tal que todo x ∈ X precede a
todo u ∈ Y_0; y J_1, …, J_m intervalos de S disjuntos de longitud ≥ Z, enlazados por enlaces de progresión
como en 6.13. No puede ocurrir que para todo u ∈ Y_0, a ∈ X y t ∈ T se tenga
   t < 2u − a,   2u − a ∈ J_m   y   4u − 2a − t ∈ J_1.

*Demostración.* Sean u ∈ Y_0, a ∈ X, t ∈ T, z = 2u − a y μ = 2z − t = 4u − 2a − t. Como a ≺ u y a < u < z es
una progresión en S, z ≺ u. Si res(u) <_I res(t) y u ∉ Bad(I), el Lema 6.2(A) da u ≺ t, luego z ≺ t; como
t < z < μ es una progresión en S, z es el primero de los tres: z ≺ μ. Sea Π el conjunto de los pares
(p, q) = (μ, z) obtenidos de ternas (u, a, t) con res(u) <_I res(t) y u ∉ Bad(I): p ∈ J_1, q ∈ J_m, q ≺ p.
Sea ρ_0 el mínimo de <_I y E = {(η, ζ) : 2ζ − η = ρ_0}; para cada η hay a lo sumo dos ζ con 2ζ ≡ η + ρ_0
(mód 2^D). Dado (η, ζ) ∉ E: se toma u ∈ Y_0 ∖ Bad(I) con res(u) = ρ_0 (hay ⌊Z/2^D⌋ > 7(2^D − 1) ≥ |Bad(I)|
candidatos), a ∈ X con a ≡ 2ρ_0 − ζ, de modo que res(z) = ζ, y t ∈ T con res(t) = 2ζ − η ≠ ρ_0, de modo que
res(u) <_I res(t) y res(μ) = η. Hay al menos ⌊Z/2^D⌋ ≥ 16·4^D tales t, con μ distintos. Por 6.13b (con 6.13)
se llega a contradicción. ∎

*Lectura macroscópica.* Si y y 2y están en la clase, la racha de 2y no puede estar unida por una cadena de
enlaces con ninguna racha que contenga un tramo de puntos 4y − t con t en la racha de y (t = y es el caso C_2
de 6.14).

**Comprobaciones (no forman parte de la demostración).** (a) `check_prog_lemma.py`
(`results/prog_lemma_checks.txt`, semillas 1, 2, 3): sobre 19 órdenes sin 3-AP monótonas generados por SAT
(distintos dentro de cada semilla) para tres conjuntos (un intervalo L de 32 ó 64 elementos más otras rachas;
precedencias forzadas al azar), el Lema 6.11 se verificó en unas 118 000 parejas de términos consecutivos y el
Lema 6.12 en unas 104 000 ternas (t, v, s) con |s| ≤ 8 (orden <_L y conjunto Bad(L) calculados a partir del
propio orden), sin ninguna violación. De esas ternas, unas 20 000 son s = 0 (que es 6.2(A)), 42 000 tienen
|s| ∈ {1, 2} (que es 6.8) y **41 600 tienen |s| ≥ 3**. El revisor los comprobó además con código propio: sobre
los órdenes de 40 conjuntos pequeños, enumerados exhaustivamente en 10 de ellos y muestreados en los otros 30
(unos 6 millones de comprobaciones de cada lema, en una forma más fuerte de 6.12, sin cota para las
excepciones), y por SAT con codificación propia (unas 940 000 comprobaciones de 6.12, D ≤ 3, |s| ≤ 10), sin
violaciones. `check_second_order.py` (`results/second_order_checks.txt`): el paso puntual de 6.17 (z ≺ μ) en
12 459 casos sobre 3 órdenes, sin violaciones; esos 3 órdenes son los que no fuerzan ninguna precedencia (las
pruebas con una ventana forzada no admiten orden, porque los conjuntos de prueba son ellos mismos
configuraciones prohibidas a escala reducida), de modo que sólo intervienen parejas a ≺ u que aparecen por
azar. El revisor comprobó el mismo paso por enumeración exhaustiva de los 229 566 órdenes de 30 conjuntos
pequeños (unos 690 000 casos, también con t > z), sin violaciones, y construyó instancias a escala reducida de
6.17 (`review_scratch3/r8_second_order_sat.py`): a las dos escalas mayores probadas la instancia completa no
admite orden y los controles (sin ventana, sin la parte media de I, con J_1 desplazado) sí; a la menor todo
admite orden. Es sólo un indicio, muy por debajo de las constantes del corolario.
(b) `prog_link_test.py` (`results/prog_link_checks.txt`), a escala reducida: S = {1,2,3,4} ∪ [100,139] ∪
[196,237] ∪ [253,262] ∪ [310,388], con 1,…,4 anteriores a Y = [100,103] (ventana de [100,139] a [196,237]);
los dos primeros intervalos no tienen ningún enlace de orden |s| ≤ 2 entre sí, pero las parejas de
[136,139] × [196,199] (y otras 9 cercanas) tienen un enlace de orden 3 (x_2 ∈ [253,262]; x_3, x_4 ∈ [310,388]). No hay orden sin
3-AP; sí lo hay si se quita [253,262] o si no se fuerza la ventana. **Advertencia:** el control en el que
[310,388] se recorta a [310,325] (de modo que x_4 ∉ S y no hay enlace de orden 3) tampoco admite orden, así
que a esta escala actúa algún mecanismo que el Lema 6.12 no recoge, y esta comprobación no aísla el enlace de
orden 3; un subconjunto mínimo sin orden (`cutl_core.py`, `results/cutl_core.txt`; 82 elementos) usa
elementos de los cuatro intervalos, y según el revisor ese control pasa a admitir orden si se quita [253,262],
o [310,325], o la parte de [196,237] por encima de 206, o [104,139], o la ventana. No lo hemos identificado. A
esta escala (intervalos de 10 a 80 elementos) la rigidez de Sharma permite hasta 7 excepciones por bloque, así
que estas instancias pequeñas no tienen por qué reproducir el mecanismo asintótico de los teoremas. El revisor construyó otra
instancia a escala reducida, para el Corolario 6.14 con n = 3 y m = 2 (`review_scratch3/r7_window3.py`), en la
que la instancia completa no admite orden y los tres controles (sin ventana, sin x_2, con J_2 desplazado) sí;
es sólo un indicio, porque las constantes del teorema son mucho mayores.

**Exploración numérica con enlaces de progresión (heurística; no es una demostración).** `config_scan3.py`
repite la exploración de 6.B en el límite macroscópico (rachas como intervalos reales, sin los márgenes Z de
los teoremas) con: enlaces de progresión de orden |s| ≤ 6 (por muestreo en una rejilla 11 × 11 de puntos
interiores, margen relativo 0.2 %; más el criterio exacto para |s| = 1), las ventanas de orden n ≤ 6 del
Corolario 6.14 (C_n: y, 2y, …, (n+1)y interiores a la clase con las rachas de ny y (n+1)y en la misma
componente; rejilla de 3000 valores de y), las ventanas de frontera (B) y, opcionalmente, las inversiones de
segundo orden de 6.17 (S2, con 25 valores de t por racha). Sobre la misma muestra de 4000 patrones
(`results/config_scan3_random.txt`): sin S2, 3999 contienen alguna configuración prohibida y 1 ninguna (k = 3,
periodo 0.537 octavas, anchuras 0.1355, 0.1951, 0.2060: sus componentes de enlace son ternas de rachas
consecutivas de la misma clase, y duplicar desplaza 5 ó 6 rachas, 6 cuando conserva la clase); con S2, **los
4000 contienen alguna**. Para el patrón que queda sin S2, `pattern_sat.py` con n = 700 y los elementos ≤ 12
forzados antes que los ≥ 60 (`results/pattern_sat_survivor.txt`) no encuentra orden para ninguna de las dos
clases; el revisor observó que a n = 500 una de las clases sigue sin orden con otras precedencias forzadas
(≤ 12 antes que ≥ 400; ≤ 5 antes que ≥ 250) y sí lo admite con un solo elemento forzado o sin forzar nada, de
modo que el resultado depende de la precedencia impuesta y, a esa escala, no distingue mecanismos. De los 33
patrones no excluidos en 6.B (`results/config_scan3_none33.txt`): con |s| ≤ 1 y sólo C_1 quedan 12 (la
diferencia con 6.B se debe al margen interior, 0.2 % en vez de 3 %, y a la rejilla más fina de y, 3000 valores
en vez de 400; el revisor midió 33, 30, 14 y 12 para las cuatro combinaciones); con |s| ≤ 2, n ≤ 3 quedan 5;
con |s| ≤ 6, n ≤ 6 quedan 3; añadiendo las ventanas de frontera, 10, 3 y 1 respectivamente; y añadiendo S2,
ninguno.

### 6.D Estructuras de rachas invariantes por duplicación

Aplicación de 6.3 y 6.6b (no usa 6.B ni 6.C) a las coloraciones cuyas fronteras se reproducen al duplicar,
entre ellas todos los patrones log-periódicos de k arcos por octava (cuya coloración tiene periodo una octava
si k es par y dos octavas si k es impar).

**Marco.** Sea (A,B) una partición de ℕ cuyas rachas (intervalos maximales monocromáticos) son R_1 < R_2 < ⋯,
con a_j = mín R_j y ℓ_j = |R_j| = a_{j+1} − a_j. Decimos que la estructura es *k-invariante por duplicación*
(k ≥ 1) si ℓ_j → ∞ y existe j_0 con
   2a_j − 1 ≤ a_{j+k} ≤ 2a_j   para todo j ≥ j_0.   (D)
Entonces 2ℓ_j − 1 ≤ ℓ_{j+k} ≤ 2ℓ_j + 1 para j ≥ j_0. (La hipótesis ℓ_j → ∞ no se sigue de (D): con k = 2,
a = 4, 5, 8, 9, 16, 17, … tiene ℓ_{2i} = 1 siempre.) Ejemplo: las fronteras ⌈2^i β_r⌉ (0 ≤ r < k, i ≥ i_0) con
1 ≤ β_0 < β_1 < ⋯ < β_{k−1} < 2β_0, numeradas en orden creciente (son estrictamente crecientes para i ≥ i_0
adecuado; lo que ocurra por debajo no importa), porque ⌈2x⌉ ∈ {2⌈x⌉ − 1, 2⌈x⌉}; es el patrón de k arcos por octava con
cortes log₂ β_r, y ℓ_{ki+r} = 2^i λ_r + O(1) con λ_r = β_{r+1} − β_r (β_k := 2β_0). Las rachas geométricas con
ρ^k = 2 son un caso particular. Si k es par, duplicar conserva la clase; si k es impar, la cambia.

**Corolario 6.15 (condición necesaria).** Sea (A,B) una solución con estructura k-invariante por duplicación.
Sean h = 2⌊k/2⌋, m = h/2 + 1, D con 2^D ≥ 2m y Z = 15·4^D. Entonces k ≥ 2 y, para todo j suficientemente
grande, existe un impar i ∈ {1, 3, …, h − 1} tal que
   ℓ_{j+i} > máx(ℓ_{j+i−1}, ℓ_{j+i+1}) − 3Z.
(Es decir: entre R_j y R_{j+h}, alguna de las rachas intermedias de la otra clase es, salvo 3Z, al menos tan
larga como sus dos vecinas.)

*Demostración.* Para cada clase c fijamos X_c ⊆ c con un representante de cada residuo módulo 2^D y
mín X_c ≥ 2Z + 2 (existe porque ℓ_j → ∞), y sea K ≥ máx X_c para ambas clases (en 6.6b K es máx X; usar una
cota superior es inocuo, porque [2a − máx X, 2a − 4] ⊆ [2a − K, 2a − 4] y se pide a > K + Z). Sea j ≥ j_0 + 1 tan grande que
ℓ_i ≥ 2K + Z para todo i ≥ j − 1, a_j > K + Z, y todo elemento de X_c precede en la lista de c a todo elemento
de c mayor o igual que a_j − Z (la lista es de tipo ω). Sea S la clase de R_j, X = X_S, e I^κ := R_{j+2(κ−1)}
para κ = 1, …, m: son intervalos de S de longitud ≥ Z, con I^m = R_{j+h}; el hueco entre I^κ e I^{κ+1} es
R_{j+2κ−1}.
 *k par (h = k).* Sea Y = [a_j + K, a_j + K + Z − 1] ⊆ R_j. Para y ∈ Y, x ∈ X:
 2y − x ≥ 2a_j + 2K − K ≥ a_{j+k}, y 2y − x ≤ 2(a_j + K + Z − 1) − (2Z + 2) = 2a_j + 2K − 4 ≤ a_{j+k} + 2K − 3
 ≤ a_{j+k+1} − 1 (por (D) y ℓ_{j+k} ≥ 2K). Luego 2y − x ∈ R_{j+k} = I^m; además máx X ≤ K < mín Y y X precede
 a Y: se cumple (iii) de 6.3.
 *k impar (h = k − 1).* Es la situación (inf) de 6.6b con a = a_j: [a, a + Z − 1] ⊆ R_j = I¹, y
 [2a − K, 2a − 4] ⊆ R_{j+k−1} = I^m, porque 2a − 4 ≤ a_{j+k} − 1 por (D), y a_{j+k−1} = a_{j+k} − ℓ_{j+k−1}
 ≤ 2a − K.
En ambos casos se cumplen (i) y (iii) de 6.3 (resp. las hipótesis de 6.6b), así que (ii) no puede cumplirse.
Si k = 1, m = 1 y (ii) es vacía: contradicción; luego k ≥ 2. Si k ≥ 2, por la Observación que sigue al
Teorema 6.3 existe κ < m con ℓ_{j+2κ−1} > máx(ℓ_{j+2κ−2}, ℓ_{j+2κ}) − 3Z; i = 2κ − 1. ∎

**Corolario 6.16.** (a) Ninguna partición con estructura k-invariante por duplicación con k ≤ 3 es solución de
#197. En particular, no es solución ningún patrón de uno, dos o tres arcos por octava
(a_{ki+r} = ⌈2^i β_r⌉, k ≤ 3), cualesquiera que sean los cortes.
(b) Si una partición con estructura k-invariante con k ∈ {4, 5} es solución, entonces (con Z = 960) para todo
j suficientemente grande hay un i ∈ {j+1, …, j+4} con |ℓ_i − ℓ_{i+1}| < 3Z.
(c) Si una partición con estructura 7-invariante es solución, entonces (con Z = 960) hay infinitos i con
|ℓ_i − ℓ_{i+1}| < 3Z.
En particular, un patrón de 4, 5 ó 7 arcos por octava sólo puede ser solución si λ_r = λ_{r+1} para algún
r ∈ {0, …, k−1} (con λ_k := 2λ_0).

*Demostración.* Sea M el conjunto de los i con ℓ_i > máx(ℓ_{i−1}, ℓ_{i+1}) − 3Z; si i, i+1 ∈ M entonces
|ℓ_i − ℓ_{i+1}| < 3Z.
(a) k = 1 está excluido por 6.15. Para k ∈ {2, 3}, h = 2 y 6.15 (con D = 2, Z = 240) da j + 1 ∈ M para todo j
grande, es decir, todo i grande está en M y |ℓ_i − ℓ_{i+1}| < 3Z para todo i grande. Entonces
ℓ_{j+k} < ℓ_j + 3kZ, mientras que ℓ_{j+k} ≥ 2ℓ_j − 1: ℓ_j < 3kZ + 1 para todo j grande, contra ℓ_j → ∞.
(b) h = 4, m = 3, D = 3, Z = 960, y 6.15 da, para todo j grande: j+1 ∈ M ó j+3 ∈ M. Fijado j: si j+1 ∈ M y
j+2 ∈ M, vale i = j+1. Si j+1 ∈ M y j+2 ∉ M, entonces j+4 ∈ M (condición en j+1); si j+3 ∈ M vale i = j+3, y
si no, j+5 ∈ M (condición en j+2) y vale i = j+4. Si j+1 ∉ M, entonces j+3 ∈ M, y j+2 ∈ M ó j+4 ∈ M
(condición en j+1): vale i = j+2 ó i = j+3.
(c) k = 7: h = 6, m = 4, D = 3, Z = 960, y 6.15 da, para todo j grande: M corta a {j+1, j+3, j+5}. Supongamos
que |ℓ_i − ℓ_{i+1}| ≥ 3Z para todo i ≥ i_0. Entonces, para i > i_0, i ∈ M si y sólo si ℓ_i > ℓ_{i−1} y
ℓ_i > ℓ_{i+1}; y el signo de ℓ_{i+7} − ℓ_{i+8} es el de ℓ_i − ℓ_{i+1}, porque
ℓ_{i+7} − ℓ_{i+8} ≥ 2(ℓ_i − ℓ_{i+1}) − 2 y ℓ_{i+7} − ℓ_{i+8} ≤ 2(ℓ_i − ℓ_{i+1}) + 2. Luego M es, a partir de
un punto, periódico módulo 7 y sin dos elementos consecutivos: su imagen M̄ ⊆ ℤ/7 no tiene dos residuos
cíclicamente adyacentes y corta a todos los trasladados j + {1, 3, 5}. Eso es imposible: un subconjunto de ℤ/7
sin adyacentes tiene a lo sumo 3 elementos; si tiene 3 es c + {0, 2, 4}, que no corta a c + {1, 3, 5}; y si
tiene a lo sumo 2, como cada residuo está en exactamente 3 de los 7 trasladados, corta a lo sumo a 6.
Para un patrón, ℓ_{kq+r} = 2^q λ_r + O(1), de modo que
|ℓ_i − ℓ_{i+1}| < 3Z para índices i arbitrariamente grandes de una misma clase módulo k (alguna se repite
infinitas veces) obliga a λ_r = λ_{r+1} para ese r, con la convención λ_k = 2λ_0. ∎

*Alcance y relación con trabajos previos (según §1; no verificado).* El caso k = 1 no es nuevo: cada racha
contiene un intervalo [P, 2P − 2] y basta el Corolario I de Lopez, como se dijo en 6.4. Para rachas
geométricas (ρ^k = 2) el resultado está en 6.4, y el caso k = 3 con arcos iguales corresponde al Teorema 7.2
de Lopez. Para k = 2, las estructuras que además cumplen las hipótesis de 6.6 (en particular
r_{j+1} − r_j → ∞) ya estaban excluidas allí; 6.16 no necesita esa hipótesis (por ejemplo, a = 23, 33, 45, 66,
89, … con a_{j+2} = 2a_j − 1 para j par y 2a_j para j impar tiene ℓ = 10, 12, 21, 23, 43, 45, …, con
ℓ_{2i+1} − ℓ_{2i} = 2 siempre). El resultado "Run colourings" del borrador de Lopez excluye las coloraciones
por rachas en las que cada racha tiene razón ≥ ρ > √3; con dos o más rachas por octava alguna tiene razón
≤ √2, así que 6.16 no se sigue de ese enunciado, y su barrido de patrones de ocho arcos es un muestreo
computacional. **No hemos comprobado si los casos k = 2, 3 se siguen de sus Gadgets P y F o de su "Gadget P
with a hole"**, que según §1 aplica a patrones log-periódicos.
Si la condición de 6.15 se cumple con |ℓ_i − ℓ_{i+1}| ≥ 3Z para todo i grande, el argumento de 6.16(c), que
vale para cualquier k, da un conjunto de residuos módulo k, sin dos cíclicamente adyacentes, que corta a todos
los trasladados de {1, 3, …, h − 1}. `dup_invariant_M.py` (`results/dup_invariant_M.txt`) comprueba que tal
conjunto no existe para k ∈ {2, 3, 4, 5, 7} y que sí existe para k = 6 y para 8 ≤ k ≤ 18. Para k = 6 hay
patrones que cumplen la condición de 6.15 con desigualdades estrictas, por ejemplo λ = (1.5, 1, 1.2, 1.6, 1.1,
1.3), cuyos máximos locales de longitud están en las rachas ≡ 0 y 3 módulo 6; 6.15 por sí solo no los
excluye, y ahí hacen falta los enlaces de 6.B y 6.C. `pattern_sat.py` con n = 640 (elementos ≤ 12 antes que los ≥ 60) no encuentra orden
para alguna de las dos clases en los nueve patrones de uno, dos y tres arcos por octava probados
(`results/octave_patterns.txt`): coherente con 6.16, pero a esa escala no lo comprueba.

## 7. Bloqueo y preguntas abiertas

- **Bloqueo.** Todas las obstrucciones finitas halladas aquí (retardo acotado; claves comunes de tipo
  etapa/alturas; cortes en ambas listas, Pregunta 2) dependen de que el retardo esté controlado. Por el Teorema 2.4 una
  respuesta negativa exige obstrucciones para f arbitraria, y una positiva un orden con retardo no acotado
  cuya estructura no es de ninguno de los tipos explorados. Con SAT, coloración y orden libres sólo se
  alcanza n ≈ 250–400, mientras que la obstrucción para razón c aparece hacia n ≈ 20c² o más: el régimen de
  retardo no acotado queda fuera del alcance computacional directo. No tenemos una demostración para todo c.
- **Pregunta 1.** ¿Es N(c) finito para todo c? (Conocido para c ≤ 3: Teoremas A/B de Lopez. Un intento con
  c = 4, n = 400 se detuvo sin respuesta tras unas 2.3 horas de CaDiCaL: inconcluso.)
- **Pregunta 2.** ¿Existe solución en la que cada lista tenga infinitos cortes, no comunes? (No cubierto por
  el "pull theorem".) Datos (`sat_cuts.py`, coloración y órdenes libres, modelos comprobados,
  `results/sat_cuts.txt`; sin ruptura de simetría cuando los cortes de A y B difieren): cortes comunes
  (4,16,64): insatisfacible desde n = 103; cortes (4,16,64) en una clase y (6,24,96) en la otra:
  insatisfacible desde n = 116; cortes (4,16,64) y (8,32): **satisfacible** al menos hasta n = 200; cortes
  sólo en una clase: satisfacible al menos hasta n = 200. Son tamaños pequeños y no prueban nada general.
- **Pregunta 3.** ¿Para qué calendarios de cortes es 2-coloreable (para todo n) el hipergrafo de la clave
  etapa+φ o de la clave de alturas? (Datos 4.3–4.4.)

## 8. Reproducibilidad

Python 3.14, `python-sat` 1.9 (CaDiCaL 1.5.3, Glucose 4, MiniSat 2.2, MapleChrono), `numpy`.
Carpeta `experiments/` (salidas en `experiments/results/`):

| script | uso | salida guardada |
|---|---|---|
| `sat_ratio.py n c_num c_den` | M(n,c), testigo verificado | — |
| `table1.py` | filas c ≤ 5/2 de la tabla 1, testigos | `table1.txt`, `witness_*.txt` |
| `thresh.py 3 1 200 280`, `thresh2.py 3 1 200 240` | bisección de N(3), testigos | `thr_3_first.txt`, `thr_3_exact.txt`, `witness_3_1_*.txt` |
| `cross3.py`, `sat_global.py 210 3 1` | controles para c = 3 | `cross3_*.txt`, `global3_210.txt` |
| `sat_global.py` | codificación de control con orden global | `global_check.txt` |
| `crosscheck.py` | repetición con otros solvers (c = 2, 5/2) | `crosscheck_out.txt` |
| `verify_encoding.py`, `verify_encoding2.py` | contraste con búsqueda exhaustiva | `verify_encoding2.txt` |
| `rows_core.py 85 2 1` | Observación 3.3 | — (se reproduce en ~10 min) |
| `twocol.py` | 2-coloreabilidad para una permutación fija | — |
| `table_stagephi.py`, `scan_twocuts.py` | Datos 4.3 | `table_stagephi.txt`, `scan_twocuts.txt` |
| `sweep_heights.py`, `sweep_q.py` | Datos 4.4 | `sweep_heights.txt`, `sweep_q.txt` |
| `sat_cuts.py` | Pregunta 2 | `sat_cuts.txt` |
| `check_thmI.py 8 40` | control del Teorema I citado | — |
| `chain_m1.py`, `hole_gadget.py`, `hole_test2.py` | controles del Teorema 6.3 (constantes del enunciado con m = 1; huecos) | `chain_checks.txt` (con las órdenes) |
| `geo_runs.py rho n E F` | control del Corolario 6.4 (E = 12, F = 40; para ρ = 2: 31/64 y 63/128) | `chain_checks.txt` |
| `m23_test.py`, `m234_test.py` | controles del Corolario 6.10 | `config_checks.txt` (con las órdenes) |
| `gen_patterns.py` | genera la muestra de patrones (semilla 2026) | `random_patterns.txt` |
| `config_scan.py`, `none_robust.py` | exploración macroscópica de patrones (6.B); leen la muestra por la entrada estándar | `config_scan_random.txt`, `none_robust.txt` |
| `check_prog_lemma.py seed` (semillas 1, 2, 3) | comprobación directa de los Lemas 6.11 y 6.12 | `prog_lemma_checks.txt` |
| `check_second_order.py 1` | paso puntual del Corolario 6.17 | `second_order_checks.txt` |
| `cutl_core.py` | subconjunto mínimo sin orden del control "cutL" | `cutl_core.txt` |
| `dup_invariant_M.py` | hecho combinatorio de 6.16 para k ≤ 18 | `dup_invariant_M.txt` |
| `prog_link_test.py 1 4 variante` | control a escala reducida de 6.13 (con la advertencia de 6.C) | `prog_link_checks.txt` |
| `config_scan3.py SMAX NMAX [noB] [S2]` | exploración macroscópica con enlaces de progresión (6.C) | `config_scan3_random.txt`, `config_scan3_none33.txt` (con las órdenes) |
| `pattern_sat.py n 12 60 anchuras` | patrones de uno a tres arcos por octava (6.D); patrón no excluido de 6.C | `octave_patterns.txt`, `pattern_sat_survivor.txt` (con las órdenes) |

La carpeta `experiments/review_scratch/` contiene los programas independientes escritos por el revisor
(codificación propia, comprobador sin SAT, barridos), que reprodujeron los valores de c ≤ 5/2 y los 20
valores de la tabla de 4.3. `experiments/review_scratch2/` y `experiments/review_scratch3/` contienen los de los
revisores de la sección 6 (hasta 6.B) y de 6.C–6.D, con sus salidas.

## 9. Historial de revisión

Ronda 1 (revisor adversarial automático, sin acceso a la valoración del autor): las demostraciones de §2 y §5
y el código se dieron por correctos; se corrigieron: una conjetura falsa y una "ley" empírica no general en
§4 (eliminadas, sustituidas por el barrido sistemático), la referencia a Peng (el identificador no es de
arXiv), la interpretación sobre la construcción de Peng (rebajada), atribuciones a Lopez (añadidas en §4 y
§5), la falta de control cruzado para c = 3 (ver tabla 1), la palabra "Teorema" para resultados sin
certificado (ahora "Resultado computacional"), trazabilidad (testigos y registros guardados), y varias
lagunas menores en 2.1, 3.2, 4.2 y la definición de altura de fallo.

Ronda 2 (mismo revisor): 13 de las 14 objeciones resueltas. Nuevas objeciones atendidas: un dato de la
Pregunta 2 era falso porque `sat_cuts.py` imponía 1 ∈ A también cuando los cortes de las dos clases eran
distintos (ruptura de simetría inválida; corregido y datos regenerados: el caso (4,16,64)/(8,32) es
satisfacible); testigos y registros que faltaban (añadidos a `table1.py`); redacción demasiado general en el
resumen y en §4 (acotada a "la mayoría de los casos probados"). Todos los testigos fueron comprobados
además por un verificador escrito por el revisor.

Sección 6, ronda 1 (segundo revisor, independiente): no encontró errores ni lagunas en las demostraciones de
6.1, 6.2, 6.3, la Observación ni 6.4; comprobó el enunciado de Sharma en el original, verificó el Lema 6.1
por enumeración y SAT hasta n = 224, y comprobó por SAT instancias del Teorema 6.3 en las constantes del
enunciado (13 con m = 1; cuatro con m = 2 mediante subinstancias insatisfacibles; un solo solver, sin
certificados; no probó en constantes ninguna instancia con m = 2 en la que sólo actúe la segunda alternativa
de (ii)).
Objeciones atendidas en la v5: el resumen afirmaba más de lo demostrado sobre rachas crecientes (corregido;
ahora Corolarios 6.5 y 6.6 con hipótesis y demostración explícitas); cuatro resultados de Lopez citados en §6
no figuraban en §1 (añadidos, marcados como no verificados, y la afirmación sobre "todo ρ > 1" hecha
condicional); el párrafo de SAT describía mal el umbral del hueco (corregido con los valores exactos); Sharma
figuraba en §1 como "sólo motivación"; notación (res, ψ, q) y detalles menores.

Sección 6, ronda 2 (mismo revisor): las diez objeciones de la ronda 1 resueltas y la demostración del nuevo
Corolario 6.6 dada por correcta línea a línea. Tres objeciones menores nuevas, atendidas: faltaba en el
proyecto el script de la comprobación (a) (añadido `chain_m1.py` y su salida); el caso ρ = 2 se atribuía al
Teorema 7.2 de Lopez, que según §1 sólo cubre k ≥ 1 (corregido); y §9 describía con más alcance del real las
comprobaciones SAT del revisor (corregido).

Sección 6, ronda 3 (mismo revisor): confirmadas las correcciones; sin objeciones abiertas.

Subsección 6.B, ronda 1 (mismo revisor de la sección 6): sin errores en 6.7, 6.8 (los cuatro tipos de enlace y
las dos columnas de la tabla de testigos), 6.9 ni 6.10; comprobaciones computacionales descritas al final de
6.B. Objeciones atendidas: la "ventana" usada en la lectura macroscópica y en la exploración no estaba
enunciada para cadenas de enlaces generales (añadido el apartado (0) de 6.10); los Gadgets P y F de Lopez se
citaban sin estar descritos en §1 (añadidos, no verificados); faltaban el generador de la muestra de patrones,
su distribución y la precisión de que el criterio numérico es macroscópico (añadidos); redacción del párrafo
de SAT.

Subsección 6.B, ronda 2 (mismo revisor): confirmadas las correcciones y la frase sobre los 33 patrones no
excluidos; sin objeciones abiertas.

Versión v7 (caso B del Corolario 6.4 y Corolario 6.6b), una ronda con el mismo revisor: sin errores; comprobó
el caso B línea a línea, numéricamente (996 configuraciones) y por SAT (ρ = 2 y 2^{1/3} con varias fases;
instancias en las constantes del enunciado con m = 1). Objeciones menores atendidas: la frase "toda frontera
lejana produce una ventana" omitía las hipótesis (añadidas); la comparación con trabajos previos no decía que
para ρ ≥ 2 el resultado ya se sigue del Corolario I de Lopez (añadido); estado de revisión en la cabecera.
Ronda de confirmación: una corrección más (el intervalo que contiene cada racha para ρ ≥ 2 es [P, 2P − 2]);
sin objeciones abiertas.

Versión v8, subsecciones 6.C y 6.D (un tercer revisor adversarial automático, sin acceso a la valoración del
autor). Ronda 1: ningún error en las demostraciones de 6.11–6.16; 13 objeciones al texto, todas atendidas. Las
principales: la frase "para k ≥ 6 la condición de 6.15 puede cumplirse con desigualdades estrictas" era falsa
para k = 7 (ahora 6.16(c) y `dup_invariant_M.py`); dos de los nueve patrones "de una octava" probados por SAT
no tenían periodo exacto (repetidos con anchuras exactas); el resumen omitía la hipótesis ℓ_j → ∞ y no decía
que k = 1 es conocido ni que no se ha comprobado si k = 2, 3 se siguen de los gadgets de Lopez; los recuentos
de `check_prog_lemma.py` contaban órdenes repetidos (ahora se deduplican y se separan por |s|); varias
precisiones en la versión de frontera de 6.14, el Marco de 6.D y la exploración numérica. Ronda 2: confirmadas
las correcciones; el Complemento 6.13b y el Corolario 6.17 (añadidos tras la ronda 1) sin errores; cuatro
objeciones menores de redacción, atendidas (descripción de las comprobaciones del revisor y de
`check_second_order.py`, "equivale" por "da", "no tienen por qué reproducir").
Ronda 3 (confirmación): la nota, sin objeciones abiertas; dos objeciones menores al README en inglés (las
lecturas macroscópicas de 6.14 y 6.17 aparecían sin la advertencia "informalmente, para rachas largas"; la
frase sobre los revisores les atribuía a los tres lo que hicieron entre todos), corregidas con el texto que
propuso el revisor.
