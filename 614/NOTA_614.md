# Problema de Erdős #614: valores exactos de f(n,k) cerca de la diagonal y órdenes de magnitud para k fijo

**Estado: resultados parciales. El problema #614 sigue abierto; esta nota NO lo resuelve.**

Versión v2 — 2026-12-22 (v1 + Lema 3.3 y correcciones de las rondas 1–2). Publicada en https://github.com/JaviCDiaz/ErdosMath (carpeta 614/), sin revisión humana. Producido con un modelo de IA
(Claude, Anthropic) en una sesión dirigida por JaviDev. Historial de revisión adversarial en §8.

## 0. Enunciado y resumen

**Problema #614** (Erdős; Faudree–Rousseau–Schelp, *Problems in graph theory from Memphis*, 1996/97). Sea
f(n,k) el mínimo número de aristas de un grafo con n vértices en el que todo conjunto de k+2 vértices induce
un subgrafo de grado máximo ≥ k. Determinar f(n,k).

Estado en la base de datos `teorth/erdosproblems`: *open* (un mensaje en el foro). Datos conocidos: OEIS
A400809 (= f(n,2)) y A400627 (= f(n,3)) de S. Manyama (dic. 2026), calculados vía complementos.

Contenido de la nota (k ≥ 1 entero; m := k+2):

1. **(Lema 1.1, elemental)** f(n,k) = C(n,2) − ex(n, 𝓕_m), donde 𝓕_m es la familia de los grafos con
   *exactamente* m vértices y grado mínimo ≥ 2. (Manyama usa esta reducción para k = 2, 3.)
2. **(Lema 2.1, elemental)** ex(n, 𝓕_m) = n + max_c (g_m(c) − c), donde g_m(c) es el máximo número de aristas
   de un grafo 𝓕_m-libre con c vértices y grado mínimo ≥ 2 (un «núcleo»).
3. **(Teorema A, nuevo, demostración completa)** Para k ≥ 4 y k+1 ≤ n ≤ k+2+⌊k/4⌋:
   **f(n,k) = C(n,2) − C(k+1,2) − (n−k−1).**
4. **(Proposición B, construcción)** Para k ≥ 3 y todo n ≥ k+1:
   f(n,k) ≤ C(n,2) − C(k+1,2) − (n−k−1) − ⌊(n−k−1)/k⌋. En particular la fórmula del Teorema A es falsa para
   todo n ≥ 2k+1.
5. **(Resultado computacional C)** La fórmula del Teorema A vale en toda la «ventana» k+1 ≤ n ≤ 2k para
   k = 4 y k = 5 (certificados de infactibilidad CP-SAT), y para k = 6 salvo n = 12 (pendiente). Para k = 3
   vale en n ≤ 6 (OEIS). Conjetura W: vale para todo k ≥ 4 y k+1 ≤ n ≤ 2k.
6. **(Teorema D, consecuencia de resultados conocidos)** Para k fijo y n → ∞:
   C(n,2) − f(n,k) = Θ(n^{3/2}) si k ∈ {2,3,5}; Θ(n^{4/3}) si k = 4; Θ(n^{6/5}) si k = 8.
   Para k = 3: (1/2 − o(1)) n^{3/2} ≤ C(n,2) − f(n,k) ≤ (1/√2 + o(1)) n^{3/2}.

Lo nuevo son 3, 4, 5 y el enunciado 6 (que sólo combina resultados publicados). No hemos encontrado en la
literatura ni en GitHub/arXiv/OEIS ningún valor exacto de f(n,k) para k ≥ 4, ni el orden de magnitud para k ≥ 3.

Notación: m = k+2, X_m := C(m−1,2) − (m−1) = (m−1)(m−4)/2, T_m(n) := C(m−1,2) + n − m + 1.
El *exceso* de un grafo G es exc(G) := e(G) − |V(G)|. Un grafo es *m-libre* si es 𝓕_m-libre, es decir, si no
tiene ningún subgrafo con exactamente m vértices y grado mínimo ≥ 2. Si S ⊆ V(G), δ(G[S]) ≥ 2 equivale a que G
tenga un subgrafo de grado mínimo ≥ 2 con conjunto de vértices S (basta tomar el inducido).

## 1. Reducción

**Lema 1.1.** f(n,k) = C(n,2) − ex(n, 𝓕_{k+2}).

*Demostración.* Sea G un grafo con n vértices y H su complemento. Para un conjunto S de k+2 vértices, un
vértice v ∈ S tiene grado ≥ k en G[S] si y sólo si tiene grado ≤ (k+1) − k = 1 en H[S]. Luego G cumple la
condición del problema si y sólo si ningún S de tamaño k+2 cumple δ(H[S]) ≥ 2, es decir, si H es
𝓕_{k+2}-libre. Minimizar e(G) = C(n,2) − e(H) equivale a maximizar e(H). ∎

Casos triviales: si n < k+2 la condición es vacía y f(n,k) = 0; si n = k+2, H debe tener un vértice de grado
≤ 1, luego ex = C(k+1,2) + 1 y f(k+2,k) = k. Para k = 1, 𝓕_3 = {K_3} y f(n,1) = C(n,2) − ⌊n²/4⌋ (Mantel).
Para k = 2, todo grafo de 4 vértices con δ ≥ 2 contiene C_4, así que f(n,2) = C(n,2) − ex(n,C_4) (OEIS A400809).

## 2. Núcleos

**Lema 2.1.** Sean m ≥ 4 y n ≥ 3. Entonces ex(n, 𝓕_m) = n + max_{3 ≤ c ≤ n} (g_m(c) − c), donde g_m(c) es el
máximo de e(C) sobre los grafos C m-libres con c vértices y δ(C) ≥ 2 (−∞ si no hay ninguno).

*Demostración.* (≤) Sea H m-libre. Su 2-núcleo C (lo que queda tras borrar repetidamente vértices de grado
≤ 1) contiene todo subgrafo de H de grado mínimo ≥ 2; cada vértice borrado se lleva a lo sumo una arista, así
que e(H) ≤ e(C) + (n − |C|). Si C ≠ ∅ entonces |C| ≥ 3, C es m-libre y e(H) ≤ n + g_m(|C|) − |C|. Si C = ∅, H
es un bosque y e(H) ≤ n − 1 < n + g_m(3) − 3 = n (el triángulo es m-libre porque m ≥ 4).
(≥) Dado un núcleo extremal C con c ≤ n vértices, añádanse n − c vértices colgantes unidos a C. El 2-núcleo del
grafo resultante es C, que contiene todos sus subgrafos de grado mínimo ≥ 2, luego sigue siendo m-libre. ∎

Como un núcleo con c = m vértices sería él mismo un elemento de 𝓕_m, g_m(m) = −∞.

## 3. Teorema A: la fórmula exacta para n ≤ k + 2 + ⌊k/4⌋

**Teorema A.** Sea m ≥ 6. Para m − 1 ≤ n ≤ m + ⌊(m−2)/4⌋,
ex(n, 𝓕_m) = T_m(n) = C(m−1,2) + n − m + 1. Equivalentemente, para k ≥ 4 y k+1 ≤ n ≤ k+2+⌊k/4⌋,
f(n,k) = C(n,2) − C(k+1,2) − (n−k−1).

*Cota inferior (todo n ≥ m−1).* K_{m−1} con n − m + 1 vértices colgantes unidos a un mismo vértice del clique:
su 2-núcleo es K_{m−1}, con m − 1 vértices, así que no contiene ningún subgrafo de m vértices con δ ≥ 2. Tiene
C(m−1,2) + n − m + 1 aristas.

Un vértice v de un grafo C con δ(C) ≥ 2 es *seguro* si δ(C − v) ≥ 2; C está *atascado* si no tiene vértices
seguros.

**Lema 3.1 (lema del atasco).** Si C tiene c vértices, δ(C) ≥ 2 y está atascado, entonces
exc(C) ≤ φ(c) := max_{u entero, 0 ≤ u ≤ c/2} (c/2 − 3u/2 + C(u,2)).

*Demostración.* C − v tiene grado mínimo ≥ 2 si y sólo si ningún vecino de v tiene grado 2 en C (los vecinos
pierden una unidad de grado, los demás no cambian). Así que C atascado significa que todo vértice tiene un
vecino de grado 2. Sean T los vértices de grado 2 (t = |T|) y U los de grado ≥ 3 (u = |U|). Todo vértice de T
tiene un vecino en T, luego a lo sumo uno en U: e(U,T) ≤ t. Todo vértice de U tiene un vecino en T:
e(U,T) ≥ u. Por tanto u ≤ t, es decir u ≤ c/2. Como 2t = e(U,T) + 2e(T),
e(C) = e(U) + e(U,T) + e(T) = e(U) + t + e(U,T)/2 ≤ C(u,2) + 3t/2,
y exc(C) ≤ C(u,2) + 3t/2 − u − t = c/2 − 3u/2 + C(u,2). ∎

**Lema 3.2.** Sea c ≥ 7. Entonces φ(c) ≤ ψ(c) := c²/8 − c/2 + 1.

*Demostración.* Sea h(x) = c/2 − 3x/2 + x(x−1)/2 (x real), parábola convexa con h'(x) = x − 2. El máximo de
h sobre los enteros de [0, U], U = ⌊c/2⌋ ≥ 3, está en x = 0 o en x = U. h(0) = c/2. Como h es creciente en
[2, ∞) y 3 ≤ U ≤ c/2, h(U) ≤ h(c/2) = c²/8 − c/2. Por último c/2 ≤ c²/8 − c/2 + 1 ⟺ c² − 8c + 8 ≥ 0, cierto
para c ≥ 7, y c²/8 − c/2 ≤ ψ(c). ∎

*Demostración del Teorema A (cota superior).* Inducción en n. Para n ≤ m − 1, ex(n,𝓕_m) = C(n,2) ≤ T_m(n)
porque x ↦ C(x,2) − x es no decreciente para x ≥ 1 (y para n ≤ 1 es trivial). Sea m ≤ n ≤ m + ⌊(m−2)/4⌋ y H
m-libre con n vértices. Si H tiene un vértice de grado ≤ 1, borrándolo y usando la hipótesis de inducción,
e(H) ≤ T_m(n−1) + 1 = T_m(n). Supongamos δ(H) ≥ 2. Entonces n ≠ m (H mismo estaría en 𝓕_m), así que
n = m + r con 1 ≤ r ≤ (m−2)/4, y hay que ver exc(H) ≤ X_m = C(m−2,2) − 1, pues T_m(n) − n = X_m.

Construimos C_0 = H, C_1, … borrando en cada paso un vértice seguro v_i de C_i (cualquiera) mientras exista.
Cada C_i tiene n − i vértices, grado mínimo ≥ 2 y es m-libre (subgrafo de H); por tanto ningún C_i tiene
exactamente m vértices y el proceso se detiene en un C_j atascado con c* := n − j ≥ m + 1, es decir
j ≤ r − 1 =: s. Borrar v_i reduce el exceso en d_{C_i}(v_i) − 1 ≤ (n − i − 1) − 1. Así, por los Lemas 3.1–3.2,

exc(H) ≤ ψ(n − j) + Σ_{i<j} (n − i − 2) =: G(j).

G(j+1) − G(j) = ψ(n−j−1) − ψ(n−j) + (n − j − 2) = (3/4)(n − j) − 11/8 > 0, luego G(j) ≤ G(s) con
n − s = m + 1. Usando Σ_{i<s}(n − i − 2) = s(n−2) − s(s−1)/2 = sm + s²/2 − s/2 (pues n = m + s + 1):

exc(H) ≤ (m+1)²/8 − (m+1)/2 + 1 + sm + s²/2 − s/2.

Con 0 ≤ s ≤ (m−6)/4 (equivale a r ≤ (m−2)/4): sm ≤ (m² − 6m)/4 y s²/2 ≤ (m−6)²/32, de modo que

32·exc(H) ≤ (4m² − 8m + 20) + (8m² − 48m) + (m² − 12m + 36) = 13m² − 68m + 56,

mientras que 32·X_m = 16(m² − 5m + 4) = 16m² − 80m + 64. Como 16m² − 80m + 64 − (13m² − 68m + 56) =
3m² − 12m + 8 > 0 para m ≥ 4, exc(H) < X_m; de hecho exc(H) ≤ X_m − 1 cuando δ(H) ≥ 2. ∎

**Lema 3.3 (reducción de la Conjetura W, §4).** Sea m ≥ 6 y C m-libre con c ≤ 2m − 4 vértices, δ(C) ≥ 2 y
exc(C) ≥ C(m−2,2). Entonces C tiene al menos m − 1 vértices de grado ≥ 3.

*Demostración.* Sean U (u = |U|) y T (t = c − u) los vértices de grado ≥ 3 y de grado 2. Como
Σ_U d = 2e(U) + e(U,T) y e(U,T) ≤ 2t,
exc(C) = ½ Σ_U (d − 2) = e(U) + e(U,T)/2 − u ≤ C(u,2) − 2u + c.
Si u ≤ 2: como d ≤ c − 1, exc ≤ (u/2)(c − 3) ≤ c − 3 ≤ 2m − 7 < C(m−2,2) (m ≥ 6). Si 3 ≤ u ≤ m − 3: la cota es convexa en u;
en u = 3 vale c − 3 ≤ 2m − 7 y en u = m − 3 vale ≤ C(m−3,2) + 2; ambas < C(m−2,2) para m ≥ 6. Si u = m − 2:
exc ≤ C(m−2,2) − 2(m−2) + c ≤ C(m−2,2), con igualdad sólo si c = 2m − 4, U es un clique y todo vértice de T
tiene sus dos vecinos en U; entonces t = m − 2 ≥ 2 y U ∪ {w_1, w_2} (w_i ∈ T) es un m-conjunto con δ ≥ 2
(cada vértice de U tiene m − 3 ≥ 2 vecinos en U), contradicción. Si no hay igualdad, exc ≤ C(m−2,2) − 1/2 y,
por ser entero, exc ≤ C(m−2,2) − 1. ∎

Así, la Conjetura W se reduce a núcleos con ≥ m − 1 vértices de grado ≥ 3 (y ≤ m − 3 de grado 2); este corte
se usa en `experiments/window_check2.py`.

*Observaciones.* (i) La desigualdad de la última línea tiene holgura cuadrática; optimizando el mismo argumento
numéricamente (`experiments/crude_range.py`) se cubre n ≤ m + r_0(m), con r_0(m)/m ≈ 0,32 para m grande
(0,322 en m = 1000; el valor límite −1 + √(7/4) ≈ 0,323 sale de los términos principales y no se ha
demostrado con detalle).
(ii) Para k = 3 (m = 5) la fórmula vale para n ≤ 6 (OEIS A400627: f(5,3) = 3, f(6,3) = 7) y falla en n = 7.

## 4. Construcción por encima de la ventana y datos computacionales

**Proposición B.** Sea m ≥ 5 y n ≥ m − 1. Entonces ex(n, 𝓕_m) ≥ T_m(n) + ⌊(n − m + 1)/(m − 2)⌋.

*Construcción.* Sea j = ⌊(n − m + 1)/(m − 2)⌋. Tómese K = K_{m−1}, j ciclos Q_1, …, Q_j de longitud m − 2
disjuntos, un puente x_i y_i de un vértice x_i ∈ K a un vértice y_i ∈ Q_i (los x_i pueden repetirse) y
completar con n − (m − 1) − j(m − 2) vértices colgantes unidos a K. Aristas:
C(m−1,2) + j(m−2) + j + (n − m + 1 − j(m−2)) = T_m(n) + j.

*m-libre.* Sea Z con δ(H[Z]) ≥ 2. Los colgantes no están en Z. Para cada i, Z ∩ Q_i ∈ {∅, Q_i}: si fuese un
subconjunto propio no vacío, H[Z ∩ Q_i] sería una unión de caminos (o un vértice aislado) y un extremo de
grado ≤ 1 dentro de Q_i necesitaría vecinos fuera de Q_i; sólo y_i los tiene (uno: x_i), así que un camino con
dos extremos distintos, o un vértice aislado, no puede tener grado ≥ 2. Sea A = Z ∩ K y sea p el número de
ciclos contenidos en Z.
- p = 0: Z = A ⊆ K y |Z| ≤ m − 1.
- p ≥ 2: |Z| ≥ 2(m − 2) > m (m ≥ 5).
- p = 1, con Q_i ⊆ Z: si A = ∅, |Z| = m − 2. Si A ≠ ∅: todo a ∈ A con a ≠ x_i sólo tiene en Z vecinos de A
  (sus puentes, si los tiene, van a ciclos no incluidos), y x_i (si está en A) tiene en Z los vecinos de A y
  además y_i. Si |A| = 1, el único vértice de A tiene a lo sumo un vecino en Z. Si |A| = 2, algún vértice de A
  es distinto de x_i y tiene un solo vecino en Z. Luego |A| ≥ 3 y |Z| ≥ m + 1.

En todos los casos |Z| ≠ m. ∎

Así, la fórmula del Teorema A falla para todo n ≥ 2m − 3 = 2k + 1 (j ≥ 1). (Comprobado además por
ordenador en la revisión para m = 5…9 y m − 1 ≤ n ≤ 3m + 1, con los x_i distintos y con todos iguales.) Para m pequeño hay núcleos mejores
(p. ej. m = 6, n = 10: K_5 –puente– K_{2,3} da T + 2).

**Resultado computacional C.** Con CP-SAT (OR-Tools 9.15; `experiments/window_check.py`) se certificó que
*no existe* ningún grafo m-libre con c vértices, δ ≥ 2 y exc ≥ C(m−2,2) para:
m = 6, c ∈ {7, 8}; m = 7, c ∈ {8, 9, 10}; m = 8, c ∈ {9, 10, 11} (c = 12 pendiente).
Por el Lema 2.1 esto da ex(n,𝓕_m) = T_m(n) para toda la ventana m − 1 ≤ n ≤ 2m − 4 cuando m ∈ {6, 7}
(k ∈ {4, 5}), y para n ≤ 2m − 5 cuando m = 8. Son resultados computacionales: dependen de la corrección del
solver y del código (la codificación se valida reproduciendo OEIS A006855 y A400628, §7).

Tablas exactas (CP-SAT, óptimo probado salvo «≥»; `experiments/table_m5.txt`, `table_m6.txt`):

| n | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|
| ex(n,𝓕_5) | 7 | 8 | 10 | 13 | 14 | 16 | ≥18 | ≥21 | ≥24 | ≥28 |
| ex(n,𝓕_6) | 10 | 11 | 12 | 13 | 15 | 17 | ≥18 | ≥20 | ≥21 | ≥24 |

(Óptimo probado sólo para n ≤ 10. Para 𝓕_5, los valores de n ≤ 10 y las cotas inferiores de 11 ≤ n ≤ 14
coinciden con OEIS A400628.) Para m = 6 la fórmula T_6(n) = n + 5 se cumple en
n ≤ 8 = 2m − 4, y en n = 9 = 2m − 3 vale T + 1, como en la Proposición B.

Máximos de núcleo g_m(c) (exc = g − c) en la ventana (`experiments/core_m*.txt`, óptimos probados):
m = 6: g(7) = 9, g(8) = 11; m = 7: g(8) = 12, g(9) = 13; m = 8: g(9) = 13, g(10) = 15. Muy por debajo de
c + X_m: en la ventana los núcleos son mucho más dispersos que K_{m−1} con colgantes.

**Conjetura W.** Para todo k ≥ 4 y k + 1 ≤ n ≤ 2k, f(n,k) = C(n,2) − C(k+1,2) − (n − k − 1).
Pregunta (evidencia escasa: sólo m = 6 y m = 5): ¿es ex(2m−3, 𝓕_m) = T_m(2m−3) + 1, es decir,
f(2k+1, k) = C(2k+1,2) − C(k+1,2) − k − 1? Un intento de refutarla en m = 7, n = 11 quedó indeciso (CP-SAT,
540 s).

## 5. k fijo, n → ∞

**Teorema D.** Para n → ∞, ex(n, 𝓕_m) = C(n,2) − f(n, m−2) cumple:
(a) m = 4 (k = 2): ex = (1/2 + o(1)) n^{3/2} [es ex(n,C_4): Kővári–Sós–Turán/Reiman y Brown,
Erdős–Rényi–Sós (1966); valores exactos para infinitos n, Füredi].
(b) m = 5 (k = 3): (1/2 − o(1)) n^{3/2} ≤ ex ≤ (1/√2 + o(1)) n^{3/2}.
(c) m = 7 (k = 5): ex = Θ(n^{3/2}).
(d) m = 6 (k = 4): ex = Θ(n^{4/3}); m = 10 (k = 8): ex = Θ(n^{6/5}).
(e) En general, para m par, ex(n,{C_3,…,C_m}) ≤ ex(n,𝓕_m) ≤ ex(n, C_m) = O(n^{1+2/m}).

*Demostración.* La cota inferior general: un grafo de cintura > m no tiene ciclos de longitud ≤ m, y todo
grafo de m vértices con δ ≥ 2 contiene un ciclo, así que es m-libre.
(b) Todo grafo de 5 vértices con δ ≥ 2 contiene C_5, K_{2,3} o la «pajarita» (dos triángulos con un vértice
común) (comprobado exhaustivamente, `experiments/small_checks.py` (a)). Superior: K_{2,3} ∈ 𝓕_5 y
ex(n, K_{2,3}) = (1/√2 + o(1)) n^{3/2} [Füredi 1996]. Inferior: un grafo bipartito K_{2,3}-libre no tiene
C_5 ni pajaritas, luego es 5-libre. Hace falta un bipartito sin K_{2,3} *en ninguna orientación* (el número de
Zarankiewicz z(·,·;2,3) sólo prohíbe una). Sirve el doble recubrimiento bipartito del grafo de Füredi G(q,2)
[Füredi 1996] (q potencia de primo impar), en el que dos vértices cualesquiera tienen ≤ 2 vecinos comunes,
contando los lazos: el doble recubrimiento es simétrico y tiene N = q² − 1 vértices y exactamente
q(q² − 1)/2 ≥ N^{3/2}/2 aristas; se pasa a todo n con la densidad de primos y vértices aislados.
(c) Superior: K_{2,5} ∈ 𝓕_7 y ex(n, K_{2,5}) = O(n^{3/2}) (Kővári–Sós–Turán). Inferior: todo grafo
bipartito de 7 vértices con δ ≥ 2 contiene C_4 (comprobado exhaustivamente, (b); también por palomar: el lado
mayor tiene ≥ 4 vértices con ≥ 2 vecinos en el lado menor, de ≤ 3 vértices), así que un grafo bipartito
C_4-libre es 7-libre (los elementos de 𝓕_7 que caben en un bipartito son bipartitos). El grafo de incidencia de
PG(2,q) tiene Θ(N^{3/2}) aristas.
(d) Superior: C_m ∈ 𝓕_m y ex(n, C_{2ℓ}) = O(n^{1+1/ℓ}) [Bondy–Simonovits 1974]. Inferior: los grafos de
incidencia de los cuadrángulos generalizados (cintura 8 > 6) y de los hexágonos generalizados (cintura 12 > 10)
tienen Θ(N^{4/3}) y Θ(N^{6/5}) aristas. (e) es lo mismo para m par general. ∎

*Observación (datos).* Según OEIS, f(n,3) = f(n,2) para 25 ≤ n ≤ 31 (aunque f(22,3) = 176 < 179 = f(22,2)).
Junto con (a)–(b) sugiere: **Conjetura D3.** ex(n, 𝓕_5) = (1/2 + o(1)) n^{3/2}, es decir,
f(n,3) = C(n,2) − (1/2 + o(1)) n^{3/2}. Para m = 9 aparecen grafos bipartitos C_4-libres en 𝓕_9 (la
1-subdivisión de K_4 menos una arista), y el exponente correcto ya no es claro.

## 6. Lo que queda abierto

- Conjetura W para todo k (el Teorema A cubre ~1/4 de la ventana, el argumento optimizado ~0,32).
- El comportamiento exacto entre n = 2k+1 y n ≫ k, donde intervienen problemas de cintura (núcleos con
  ciclos largos unidos a K_{k+1}).
- Las constantes de (b) y los exponentes para m ∈ {8, 9} y m ≥ 11, ligados al problema de cintura y al de
  ciclos pares de Turán, que están abiertos; un «determinar f(n,k)» completo incluye esos problemas.

## 7. Reproducibilidad

`experiments/` (Python 3, ortools, networkx):
- `exact_ex.py`, `run_table.py`: ex(n,𝓕_m) exacto (CP-SAT, codificación por m-conjuntos). Valida: reproduce
  A006855 (ex(n,C_4)) en n ≤ 10 y A400628 en n ≤ 10.
- `core_ex.py`: g_m(c). `window_check.py`: certificados del Resultado C. `crude_range.py`: rango del Teorema A
  optimizado. `small_checks.py`: comprobaciones exhaustivas (a)–(c) de §5.
- Salidas: `table_m5.txt`, `table_m6.txt`, `core_m6.txt`, `core_m7.txt`, `core_m8.txt`,
  `window_check_log.txt`; `window_check2.py` / `window_check2_m8c12.txt`: intento con el corte del Lema 3.3 (m = 8, c = 12; ver
  RESEARCH.md para el resultado).

Trabajos relacionados (subgrafos de grado mínimo k sin tamaño prescrito; no tratan el tamaño exacto m):
P. Erdős, R. Faudree, C. Rousseau, R. Schelp, *Subgraphs of minimal degree k*, Discrete Math. 85 (1990);
F. Mousset, A. Noever, N. Škorić, arXiv:1703.00273; L. Sauermann, arXiv:1705.09979. Para n ≫ k intervienen
los resultados clásicos de cintura («n + k aristas fuerzan un ciclo corto»).

Referencias: P. Erdős en R. Faudree, C. Rousseau, R. Schelp, *Problems in graph theory from Memphis*, en
*The Mathematics of Paul Erdős II* (Graham, Nešetřil, eds.), Springer (1996/1997; formal-conjectures lo cita
como FRS97);
Z. Füredi, *New asymptotics for bipartite Turán numbers*, JCTA 75 (1996) 141–144, y *On the number of edges of
quadrilateral-free graphs*, JCTB 68 (1996); J. A. Bondy, M. Simonovits, JCTB 16 (1974);
T. Kővári, V. Sós, P. Turán (1954); OEIS A006855, A400809, A400627, A400628.

## 8. Historial de revisión

**Ronda 1 (2026-12-22, subagente revisor independiente, sin veredicto previo).** No hubo objeciones FATAL ni
MAJOR. El revisor comprobó línea a línea los Lemas 1.1, 2.1, 3.1 y 3.2, el Teorema A, la Proposición B y el
Teorema D. Además:
- el Lema 3.1 es ajustado en c = 8 (búsqueda exhaustiva: exceso máximo de un grafo atascado = 4 = φ(8));
- una fuerza bruta independiente sobre todos los grafos de 7–8 vértices reproduce ex(7,𝓕_6) = 12,
  ex(8,𝓕_6) = 13, ex(8,𝓕_7) = 17, g_6(7) = 9, g_6(8) = 11 y g_7(8) = 12;
- la Proposición B se verificó por ordenador (m = 5…9, n ≤ 3m + 1);
- los certificados del Resultado C se repitieron con CP-SAT, y con otra codificación (pysat/CaDiCaL) para
  m = 7, c ∈ {8,9} y m = 8, c ∈ {9,10}. m = 7, c = 10 y m = 8, c = 11 sólo tienen el certificado de CP-SAT.
Las 9 objeciones MINOR se resolvieron así:
(1) se guardaron `core_m6.txt` y `window_check_log.txt`;
(2) se enunció exc ≤ X_m − 1;
(3) la cota inferior de D(b) pasa a usar el doble recubrimiento simétrico de Füredi (z sólo prohíbe una
orientación);
(4) se corrigió la atribución de ex(n,C_4);
(5) la fórmula falla para *todo* n ≥ 2k+1;
(6) se precisaron las cotas «≥» de la tabla;
(7) el límite 0,323 queda marcado como numérico;
(8) la parte «+1 en 2k+1» pasa de conjetura a pregunta con evidencia escasa;
(9) se añadieron los trabajos relacionados y la duda sobre el año de FRS (96/97).
Ninguna objeción queda abierta.

**Ronda 2 (confirmación, mismo revisor).** No hubo objeciones FATAL ni MAJOR. El Lema 3.3 se comprobó línea a
línea y de forma exhaustiva en todos los grafos con δ ≥ 2 de hasta 8 vértices: los 77 núcleos con m = 6,
exc ≥ 6 y u ≤ 4 contienen todos un 6-conjunto con δ ≥ 2. La construcción de D(b) se verificó algebraicamente
(exactamente 2 vecinos comunes para clases independientes, 0 para dependientes, con lazos) y por ordenador
para q = 3, 5, 7, 11 y 13. Las 6 MINOR (coherencia del año FRS, redacción de D(b) y q impar, cita de Mörs
sobrante, log vacío, número de versión, d ≤ c − 1 en el Lema 3.3) se resolvieron en la v2. Ninguna objeción
queda abierta.
