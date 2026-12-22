# RESEARCH.md — Problema de Erdős #614

Última actualización: 2026-12-22 (sesión 1). Nota v2 publicada en el repositorio ErdosMath (614/) el 2026-12-22.

## Elección del problema (2026-12-22)

Se descartaron, por estar muy trabajados en diciembre de 2026:
- **#635** (conjuntos A ⊆ [N] con b−a ∤ b): una sesión anterior dejó scripts en `../635/experiments/`
  (conjetura M(t,N) = ⌈N/2⌉ + α(G[F_t(N)]) vía cubrimientos fraccionarios por cliques). Pero hay al menos
  Soriano (+Codex, Lean, N < 6t), López Sanz, Arun, Volokitin, PR en Foundation-0/math0, notas en Zenodo y
  OEIS A403639 con conjetura para t = 2. Abandonado.
- **#839** (sucesiones sin término suma de consecutivos anteriores): varias notas en Zenodo/GitHub de dic. 2026
  (densidad superior 13/24, cotas 38/59, 0,6328…). Abandonado.
Fuentes de estado: `teorth/erdosproblems/data/problems.yaml`, `google-deepmind/formal-conjectures`,
erdosproblemaday.com (no se lee erdosproblems.com: robots).

**Elegido #614** (Erdős; Faudree–Rousseau–Schelp, *Problems in graph theory from Memphis*, 1996):
f(n,k) = mínimo de aristas de un grafo de n vértices en el que todo (k+2)-conjunto induce grado máximo ≥ k.
Estado teorth: open, 1 mensaje de foro. Trabajo previo encontrado: sólo OEIS A400809 (f(n,2)), A400627 (f(n,3)),
A400628 (ex(n,{C5,K23,pajarita})) de Manyama (6-dic-2026), sin teoremas. primereboot.pages.dev lo marca
«SOLVED» sin dar respuesta ni fuente (parece un error de ese espejo; teorth dice open).

## Estado actual (ver NOTA_614.md)

- Reducción f(n,k) = C(n,2) − ex(n,𝓕_{k+2}), 𝓕_m = grafos de exactamente m vértices con δ ≥ 2.
- Descomposición por núcleos: ex(n,𝓕_m) = n + max_c (g_m(c) − c).
- **Teorema A** (demostrado): f(n,k) = C(n,2) − C(k+1,2) − (n−k−1) para k ≥ 4, k+1 ≤ n ≤ k+2+⌊k/4⌋.
- **Proposición B**: la fórmula falla en n = 2k+1 (construcción K_{k+1} + C_k con puente).
- **Resultado C** (CP-SAT): fórmula en toda la ventana n ≤ 2k para k = 4, 5; para k = 6 hasta n = 11.
- **Teorema D** (combinando resultados conocidos): órdenes de magnitud para k ∈ {2,3,4,5,8}.
- Conjeturas: W (ventana completa n ≤ 2k, y +1 en 2k+1) y D3 (ex(n,𝓕_5) ~ n^{3/2}/2).

## Intentos fallidos / obstáculos (para no repetir)

1. **Demostración completa de la ventana n ≤ 2m−4** (m = k+2). Intentos:
   - Proceso de borrado de vértices seguros + lema del atasco: cubre sólo r = n−m ≲ 0,32m, porque el coste de
     borrar un vértice seguro puede ser su grado entero (no hay control del grado de los vértices seguros).
   - Partición fuerte/débil (fuerte: grado ≥ r+2, siempre «bien» en cualquier m-conjunto; hay ≤ m−1): reduce a
     un problema «enraizado» autosemejante (conjuntos W' de débiles con anclajes en los fuertes). Las cuentas
     por aristas pierden demasiado cuando hay débiles con un solo anclaje y caminos largos.
   - Inducción en m quitando un vértice fuerte u: H − u es 𝓕_{m−1}-libre. Funciona si d(u) ≤ m−2 y n ≤ 2m−5;
     el caso restante (todos los fuertes con grado ≥ m−1) no cierra con cuentas simples.
   - «Lema de intervalo» (exceso grande ⇒ tamaños de núcleos en un intervalo largo bajo N) es FALSO en general:
     K_k con hilos de longitud 2 que lo dominan está atascado y no tiene subgrafos δ≥2 de tamaño N−1.
   - Modelo multigrafo (U = grado ≥ 3, hilos de vértices de grado 2): resuelve u ≤ m−2 limpiamente
     (exc ≤ C(u,2) − 2u + c, con caso de igualdad contradictorio), pero u ≥ m−1 queda abierto.
2. **CP-SAT** para ex(n,𝓕_m) escala mal: m = 5,6 óptimo probado sólo hasta n = 10; los certificados de
   infactibilidad con «exc ≥ C(m−2,2)» van mejor (m = 8, c = 11 en 90 s; c = 12 > 50 min).
3. **Asintótica k = 3**: intento de probar ex(n,{C5,K23}) ≤ (1/2+o(1))n^{3/2} contando pares a distancia 2 (como
   Erdős–Simonovits para {C4,C5}); no cerrado: los grafos bipartitos K_{2,3}-libres extremales tienen todos los
   pares del mismo lado con codegree 2, así que la ganancia debe venir de |N_2(v)| ≲ n/2.

## Siguiente paso concreto

1. Terminar el certificado m = 8, c = 12 (`window_check.py 8 12 12`, en segundo plano) y lanzar m = 9.
2. Atacar el caso u ≥ m−1 del modelo multigrafo con el «argumento de anclajes»: en un núcleo con exceso
   ≥ C(m−2,2), localizar un casi-clique P (|P| ≥ m−1) y una estructura (oreja, ciclo o vértice con 2 vecinos en
   P) de tamaño ≤ m−3, que juntas dan un m-conjunto con δ ≥ 2. Ya se hizo para u = m−1 con un único hilo.
   **Plan más prometedor (inducción por hilos):** probar la versión reforzada
   (W**) todo núcleo m-libre con m+1 ≤ c ≤ 2m−4 cumple exc ≤ C(m−2,2) − 2m + 2 + c  (= X_m − 1 − (2m−4−c)),
   compatible con todos los datos (m=6: 2,3 ≤ 3,4; m=7: 4,4 ≤ 6,7; m=8: 4,5 ≤ 10,11).
   Borrar un hilo P (ℓ ≥ 1 vértices de grado 2) y tomar el 2-núcleo baja el exceso en ≤ 1 y c en ≥ 1, así
   que la inducción cierra cuando el núcleo resultante tiene ≥ m+1 vértices; borrar un ciclo aislado no cambia
   el exceso. Casos que faltan: (a) el núcleo resultante tiene ≤ m−1 vértices (hilo largo pegado a un núcleo
   pequeño: hay que usar subconjuntos densos del núcleo pequeño que contengan los extremos); (b) δ(C) ≥ 3 (sin
   hilos): ahí el exceso ≥ ~m²/2 con c ≤ 2m obliga a densidad media ≥ m/2 y debería bastar un argumento de
   borrado directo.
3. Conjetura D3: probar ex(n,{C5,K23,pajarita}) ≤ (1/2+o(1))n^{3/2}.

## Publicación

- 2026-12-22: nota v2 subida al repositorio público ErdosMath (carpeta 614/), a petición del usuario.
- 2026-12-22: enviada por el formulario de erdosproblemaday.com/submit como «resultado parcial verificado»,
  problema 614, firmado JaviDev, con consentimiento de publicación. Recibo ZTYJ4J; si se publica estará en
  erdosproblemaday.com/submission/ztyj4j. El veredicto llega por correo; anotarlo aquí cuando llegue.

## Revisión adversarial

Ronda 1 (2026-12-22): sin FATAL/MAJOR; 9 MINOR resueltas (NOTA_614.md §8). Ronda 2 (confirmación de Lema 3.3 y
de la nueva cota inferior de D(b)): sin FATAL/MAJOR; 6 MINOR resueltas en NOTA v2. Sin objeciones abiertas.

Pendiente: certificado m = 8, c = 12 con `window_check2.py` (lanzado 2026-12-22, límite 3500 s; salida en
`experiments/window_check2_m8c12.txt`). Si sale INFEASIBLE, la ventana completa queda verificada también para k = 6.
Resultado: UNKNOWN tras 3501 s (CP-SAT no decide). k = 6, n = 12 sigue sin certificar; probar otra codificación
(SAT incremental, búsqueda propia en Rust con poda por el Lema 3.3) o más tiempo.
