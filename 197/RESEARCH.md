# RESEARCH.md — Problema de Erdős #197

Última actualización: 2026-12-21 (fin de sesión 1; nota v3 revisada, sin publicar)

## Problema elegido

**Erdős #197** (Erdős–Graham; Davis–Entringer–Graham–Simmons 1977, Concluding Remark 3).

> ¿Puede partirse ℕ en dos conjuntos, cada uno de los cuales puede permutarse
> (como sucesión de tipo de orden ω) de modo que evite progresiones aritméticas
> monótonas de 3 términos?

Enunciado formal (Formal Conjectures, `ErdosProblems/197.lean`):
`∃ A B : Set ℕ, IsCompl A B ∧ (∃ f : ℕ ≃ A, ¬HasMonotoneAP (val ∘ f) 3) ∧ (∃ g : ℕ ≃ B, ¬HasMonotoneAP (val ∘ g) 3)`.

Estado en la base de teorth/erdosproblems: **open** (sin solución formal ni informal).
Nota: erdosproblems.com pide a agentes de IA no leerlo (robots, nov. 2026); no se ha consultado.

### Por qué este problema
- Admite exploración SAT y una respuesta SÍ sería una construcción explícita verificable.
- Muy activo en 2026 (relevancia), pero la pregunta completa sigue abierta.

## Estado del arte (verificar antes de citar; son preprints no revisados)

- DEGS 1977: ℕ no es permutable; tres conjuntos bastan; preguntan si dos.
- LeSaulnier–Vijay 2011: densidades α (sup. de densidad superior), β (inferior); conjeturas α=1/2, β=1/4 (refutadas).
- Geneson, arXiv:2608.12604: α ≥ 2/3.
- Kasel, arXiv:2609.02939: la partición diádica (bloques (2^{k-1},2^k] alternos) NO funciona:
  S_A = ∪_{k par}(2^{k-1},2^k] no admite orden ω sin 3-AP monótonas. Lemas: obstrucción de órbitas,
  "ray piercing" (a+2^k d ∈ B infinitas veces), zigzag en escaleras.
- Lopez (nov. 2026, GitHub Alex-lop/erdos-195-197-paper): si v, v+1 ∈ S entonces [N, 2N−v+6] pierde un entero.
- Peng, 2612.00104 (hexagonmath): tres conjuntos permutables R, B, E con R(X), B(X) = X/2 + O(X/log X),
  E(X) = O(X/log X). Todo S permutable pierde ≥ δ_λ N enteros en [N, λN] si λ>2 (δ_3=1/33).
  α ≤ 39/41, β ≤ 17/18. Orden: clave (⌊a+φ(n)⌋, φ(n)), φ = inversión de bits; etapas de razón creciente
  2^{1000+240 log l}; E = entornos de las fronteras de color (anchura v/(log v)^100).
- Sharma 2009: en una permutación sin 3-AP de [1,n], las primeras ⌊n/2⌋−6 entradas tienen la misma paridad (rigidez).

**Pregunta abierta exacta**: eliminar el conjunto excepcional E (o demostrar que es imposible).

## Reformulaciones propias (demostradas a mano, sencillas)

1. **Regla de reflexión.** Un orden ≺ en S evita 3-AP monótonas ⟺ para toda AP x<y<z en S, x e z están
   al mismo lado de y. Equivalente: definiendo asc(u,v) :⟺ u≺v para u<v, en toda AP los dos pasos
   consecutivos tienen sentidos opuestos (alternancia a lo largo de toda AP contenida en S).
2. **Orden global.** #197 ⟺ existe una permutación de ℕ (tipo ω) y una 2-coloración sin 3-AP
   monocromática monótona (intercalar los dos órdenes). Para "lookahead" c (u≺v si v>cu) la unión de los
   dos órdenes de clase con la relación de lookahead es acíclica (s_1<s_2<…<s_1 en un ciclo), así que el
   orden global puede tomarse con el mismo lookahead.
3. Ni A ni B contienen una AP infinita (copia afín de ℕ). Restringir una solución a una AP infinita da otra
   instancia válida (autosimilitud).
4. **Modelo macroscópico imposible.** Si el "tiempo" de colocación dependiera sólo de la escala (bloques =
   uniones de intervalos colocados enteros), los bloques son cerrados por reflexión dentro de la clase ⇒
   todas las rachas tienen igual longitud ⇒ contradicción. Luego el tiempo debe depender de la clase 2-ádica
   (como en Peng) o la coloración debe tener estructura fina.
5. **Conflicto de fronteras.** Con capas-intervalo L_j=[ξ_j,ξ_{j+1}) alternas y ξ_{j+1}=2ξ_j−w_j:
   tipos de AP monocromática (x∈L_i, y∈L_j, z∈L_m): (b) i=j<m vacío si las longitudes crecen;
   (c) i<j=m: vacío para x ≤ w_j; (d) i<j<m: existe sólo si x ≤ w_{j+1}−2, y en el tope de L_j, z en el
   fondo de L_{j+2}. Evitar (c) y (d) a la vez sólo con la coloración exige
   max X_{c̄} ≤ w ≤ min X_c alternadamente: imposible. Hay que resolver (d) con el orden (z ≺ y).

## Experimentos (carpeta `experiments/`)

| script | modelo | resultado |
|---|---|---|
| `sat_ratio.py`, `thresh.py` | M(n,c): coloración libre + órdenes por clase, u≺v si v>cu | c=2: SAT hasta n=84, UNSAT desde 85. c=5/2: SAT hasta 134, UNSAT desde 135. c=3: SAT en n=200, UNSAT en n=280 (umbral exacto pendiente). N(c) ≈ 21·c² |
| `sat_global.py` | igual con orden global único | mismos umbrales (valida la reformulación 2); más lento de resolver |
| `sat_lazy.py` | transitividad perezosa | correcto pero lento; descartado |
| `sat_w.py` | W(K,F,n): [1,K] precede a (F,n] | SAT trivialmente (K=8,16,32, n=150): demasiado débil |
| `sat_f.py` | lookahead general f(u) | f(u)=u²: SAT n=200 (no informativo a este tamaño) |

Conclusión experimental: **no hay soluciones de lookahead acotado** para c ≤ 3 (y previsiblemente para ningún c);
toda solución necesita lookahead no acotado (coherente con las etapas crecientes de Peng).
Esto es evidencia numérica, no prueba.

### Experimentos, tanda 2 (permutación fija, SAT sólo sobre la coloración; n hasta ~6000)

Herramienta clave: `twocol.py` — fijada la permutación (clave de ordenación), la 2-colorabilidad del
hipergrafo de 3-AP monótonas en [1,n] es un SAT de n variables (segundos para n≈3000).

| familia de órdenes | resultado |
|---|---|
| etapa+φ (clave (etapa(v), φ(v)), φ = inversión de bits), **un** corte K | 2-colorable hasta n=6000 (pero SAT hace monocromática la 1ª etapa: caso degenerado) |
| etapa+φ con **dos** cortes K1<K2 (K1≥2) | NO 2-colorable a partir de n≈3.1·K2 ([2,32]→102, [2,64]→198, [16,32]→70) |
| tipo Peng: clave (⌊a(v)+φ(v)⌋, φ(v)), a = (#cortes ≤ v)/q, cortes geométricos | falla siempre cuando a alcanza ≈1.5–2 (q=1,2,4,8,16,32,64; ver `sweep_heights.py`, `sweep_q.py`) |
| variantes de signo (⌊a±φ⌋, ±φ) (`sweep_var.py`) | mismos umbrales (±10%) |
| claves suaves a(v)+φ(v) sin suelo, a=ε·log2 v (`sweep_smooth.py`) | fallan muy pronto (n≈14–314) |
| esquemas de etapas con orden libre y coloración libre (`sat_stage.py`, `stage_thresh.py`) | cortes (4,16,64): UNSAT desde n=103; (4,16,32): 57; (4,16,100): 158 (≈1.6·K3); con etapas diminutas ((2,8,32),(4,8,16),(8,16,32)) SAT hasta 220 |
| escaleras de dos pasos con retardo ([1,K1]≺(F1,n], [1,F1]≺(F2,n]) | SAT hasta n=230 en todos los casos probados (tamaño insuficiente) |
| filas de lookahead necesarias para UNSAT en M(85,2) (`rows_core.py`) | u ∈ {1..15,18..21,24..26,29,30,32,34,36,42}: la obstrucción usa todas las escalas (≈6 generaciones) |

Observaciones:
- En las soluciones SAT para órdenes tipo Peng (a<1.5) aparecen **fronteras graduadas por clase 2-ádica**:
  cada clase mod q cambia de color en su propio corte (patrones AAAB → ABAB → ABBB entre rachas puras).
- En soluciones con orden libre, dentro de una etapa los bloques superiores preceden a los inferiores
  ("z≈2y antes que y").
- El fallo "en la segunda vuelta" (a≈1.5–2, o tercer corte) es universal en todas las familias probadas.
  Para n ≤ 250 hay holgura O(1) (rigidez de Sharma permite ~7 excepciones), así que los SAT pequeños con
  orden libre no reflejan el régimen asintótico.

### Hechos estructurales adicionales (a mano; revisar antes de usar)

6. **Juego de escaleras (equivalencia exacta).** #197 tiene respuesta NO ⟺ existe estrategia ganadora en el juego:
   nosotros elegimos K_1, el adversario F_1 ≥ K_1, nosotros K_2 ≥ F_1, el adversario F_2, …; ganamos si para
   algún r y n el modelo finito "[1,K_i] precede a (F_i,n], i ≤ r" (coloración y órdenes libres) es UNSAT.
   (Determinación de juegos abiertos + compacidad.) Equivalente: existe solución ⟺ existe un "esquema de
   etapas con retardo 2" para alguna sucesión de cortes.
7. **Regla z-antes-que-y.** Si x precede a todo lo grande de su clase, entonces para y, 2y−x de la misma clase:
   2y−x ≺ y. Con lookahead c: cadenas z_{j+1}=2z_j−x_j (x_j<z_j/c en la clase) tienen longitud < log2(c²/(c−1))+1.
8. **Rigidez ⇒ cotas de rachas.** Si [a,b] ⊂ S y x ∈ S precede a [a,b] con x de la paridad "tardía" de [a,b],
   entonces b ≤ 2a − x + 28. Con lookahead c: toda racha tiene razón ≤ 2 − 1/(2c) + o(1), y ninguna AP
   monocromática a, a+d, …, b cumple b ≥ c·a + 16cd.
9. Para la clave (T, φ): una terna (x temprana, y, z=2y−x en la misma losa) es mala ⟺ φ(y) < φ(x) ⟺
   el primer bit i en que difieren x y z cumple i ≥ 1 y bit_{i−1}(z)=1.

### Trabajo previo descubierto tarde (¡leer antes de reclamar novedad!)

Lopez, "Monotone arithmetic progressions in lists of the integers: partial results on #195 and #197"
(borrador 12-nov-2026, github.com/Alex-lop/erdos-195-197-paper, no revisado por humanos) ya contiene:
- Teorema A [Lean]: no hay solución con razón de retardo < 2. Teorema B [SAT+LRAT]: tampoco con ≤ 3.
  ⇒ mis umbrales N(2)=85, N(5/2)=135, N(3)≤240 **reproducen** esto (sólo los valores exactos son nuevos).
- "Pull theorem" [Lean]: no hay solución con infinitos cortes comunes ⇒ mis esquemas de etapas ya estaban
  descartados. Cortes distintos para cada lista: NO cubierto (abierto).
- Teorema I, Gadgets P/F (rachas de razón 2 y 3/2), coloraciones log-periódicas, Kronecker, aleatorias,
  cota de log-densidad 1/2 para uniones de intervalos de razón > 3/2; "ocho arcos": 494 tipos sin matar.
- Condición necesaria [Lean]: para todo X grande hay y < X ≤ z < 2y de la misma clase con z ≺ y
  (mi Lema 5.1 + Teorema I la reobtiene).
- Lo que dicen que falta para un NO: una versión del Teorema I tolerante a puntos ausentes.

### Lema de zona (mío, demostración completa en NOTA_197.md §5)
Si X no tiene inversiones (y < X ≤ z < 2y, z ≺ y) y los elementos ≤ X₀ son tempranos, entonces
((X+X₀)/2, X) es monocromático (argumento de adyacencia con patrones x∈A,x+2∈B y x'∈B,x'+2∈A).
Con cortes comunes da una prueba corta del pull theorem módulo el Teorema I.
Con cortes distintos las zonas pueden no solaparse (ejemplo: partición diádica) y el argumento no cierra.

### Ley empírica para etapa+φ con dos cortes
Mayor n 2-coloreable = 3K₂ − 2K₁ + 6 (exacto para K₁ ∈ {8,16,32}; error ≤ 7 en general). Ver `results/table_stagephi.txt`.

## Entregable

`NOTA_197.md`: nota de resultados parciales (caracterización por compacidad, umbrales exactos, obstrucciones
para órdenes de tipo Peng, lema de zona). En revisión adversarial (subagente). **No publicar automáticamente.**

### Revisión adversarial (subagente, dos rondas)

- Ronda 1: demostraciones de §2 y §5 y código correctos. 5 objeciones mayores, todas atendidas:
  conjetura 4.3 falsa (eliminada; mi "ley" 3K₂−2K₁+6 era artefacto de la muestra: barrido de 741 pares en
  `results/scan_twocuts.txt`), cita de Peng (el id 2612.00104v1 es de hexagonmath, no de arXiv),
  interpretación sobre Peng (rebajada: sólo clave común y parámetros pequeños), atribuciones a Lopez,
  c=3 con un solo solver.
- Ronda 2: 13/14 resueltas; nueva objeción mayor: `sat_cuts.py` forzaba 1∈A aunque los cortes de A y B
  fueran distintos (ruptura de simetría inválida) ⇒ el dato "(4,16,64)/(8,32) UNSAT desde 179" era falso
  (es SAT al menos hasta 200 con 1 en la clase de cortes (8,32)). Corregido el script; datos regenerados.
- Lección: toda ruptura de simetría debe justificarse caso por caso; guardar testigos y registros de todo.

### Valores finales del umbral de retardo acotado (coloración libre)

N(1)=8, N(9/8)=9, N(5/4)=N(4/3)=17, N(3/2)=34, N(5/3)=51, N(2)=84, N(5/2)=134, N(3)=207.
c=3: UNSAT en 208 (CaDiCaL) y en 210 con segunda codificación y con Glucose 4 (`results/global3_210.txt`,
`results/cross3_glucose4_210.txt`).
c=4, n=400: detenido sin respuesta tras ~2.3 h de CaDiCaL (inconcluso; N(4) podría superar 400).
Ronda 3 de revisión: sin objeciones abiertas (sólo una línea de cabecera, corregida).

## Valoración honesta (fin de sesión 1)

- No hay solución completa. La pregunta se ha reducido a: ¿puede absorberse el conjunto excepcional de Peng?
- Evidencia a favor de NO: todas las familias de órdenes estructurados y todos los modelos de lookahead
  acotado mueren en la "segunda/tercera generación".
- Evidencia a favor de SÍ: Peng llega a densidad 1; las obstrucciones finitas encontradas dependen de un
  lookahead acotado y el caso general permite lookahead arbitrario.
- **Bloqueo real**: no hay herramienta para tratar lookahead no acotado; SAT con orden libre sólo llega a
  n≈250 y la obstrucción para razón c aparece en ≈21c².

## Intentos fallidos / vías descartadas

- Bloques geométricos [4^i, 2·4^i) con orden por bloques: falla (coincide con el teorema de Kasel).
- Modelo macroscópico puro (punto 4): imposible.
- Coloraciones basadas sólo en dígitos binarios (Thue–Morse etc.): violan "ray piercing".
- Evitar los conflictos de frontera sólo con la coloración (punto 5): imposible.

## Sesión 2 (2026-12-21, tras "Seguir con #197")

### Claves distintas por clase: también fallan
`twocol2.py`, `sweep2_stag.py`: clase A con clave (etapaA, ±φ) y clase B con (etapaB, ±φ), cortes alternos
geométricos. Las 48 combinaciones probadas mueren hacia n ≈ 3·(segundo corte de A). El orden φ dentro de una
etapa posterior a un segundo corte es letal también por clase.

### RESULTADO NUEVO: teorema de la cadena (NOTA_197.md §6)
Rigidez de Sharma (Cor. 2.7.2, verificado en el PDF original) en todos los niveles 2-ádicos + argumento de
rangos ⇒ **no existe una cadena de intervalos de una clase I¹<…<I^m, con cada hueco más corto (margen 3Z) que
uno de sus vecinos, que contenga una ventana de duplicación (Y ⊂ I¹, 2Y − X ⊂ I^m, X temprano con todos los
residuos mód 2^D)**; constantes 2^D ≥ 2m, Z ≥ 15·4^D. Corolario: ninguna coloración por rachas geométricas
(paridad de ⌊log_ρ n − θ⌋) es solución para ningún ρ>1 (caso log_ρ 2 entero impar: Lopez Thm 7.2).
Idea clave de la prueba: un elemento exterior t se ordena respecto a los v de un bloque I con 2v−t ∈ I
exactamente como dicta el árbol 2-ádico de I (Lema 6.2); encadenando por residuos (rango ≤ j tras j pasos)
se obtiene y ≺ z, contra z ≺ y.
Controles SAT: `hole_test2.py` (hueco tolerado hasta ≈ longitud de la racha superior), `geo_runs.py`
(ρ = 1.19, 1.26, 1.3, 1.41, 1.5: ninguna clase ordenable ya en n ≤ 720).

Revisión adversarial de §6 (segundo revisor independiente): ronda 1 sin errores en las demostraciones
(comprobó Sharma en el original, el Lema 6.1 hasta n=224 y el teorema por SAT en sus constantes); 10
objeciones de enunciado/citas resueltas; ronda 2: 6.6 correcto línea a línea, 3 objeciones menores
resueltas; ronda 3: SIN OBJECIONES ABIERTAS.

### Generalizaciones vistas pero NO escritas ni revisadas (siguiente trabajo)
1. **Enlaces por alternancia a lo largo de APs**: en una AP a_1<…<a_r ⊂ S las orientaciones de pares
   consecutivos alternan; así (u,v) con u∈I, v∈I' queda ligado al par (v+d, v+2d) si ambos caen en un mismo
   intervalo L de S: u ≺ v ⟺ ρ(u) <_L ρ(v). El teorema de la cadena vale igual con estos enlaces (el argumento
   de rangos admite órdenes arbitrarios O_j). `reach_scan2.py` lo implementa a nivel macroscópico.
2. **Mecanismo del punto medio** (= Gadget F de Lopez visto desde aquí): si z=2y−x, w=(3y−x)/2, z_2=2y−x_2
   están en un mismo intervalo I* de S con ρ(z) <_{I*} ρ(w) <_{I*} ρ(z_2): z ≺ w ⇒ (regla del punto medio en
   (y,w,z) con z ≺ y) y ≺ w ≺ z_2 ≺ y, contradicción. Consecuencia: una racha [p,q] de S con q > 4p/3 fuerza
   T ⊇ [2p/3, q/2] salvo una clase de residuos. Versión "con componentes": basta que w, z, z_2 estén en la
   misma componente conexa.
3. Barridos de patrones log-periódicos (`reach_scan.py`, `reach_scan2.py`, `survivor_scan.py`):
   alcance simple deja ~5% de patrones; con enlaces generalizados ~2.4%; **0 de 120 supervivientes del
   alcance simple pasan SAT** (n=400, elementos ≤12 antes que ≥40). Hay, pues, más mecanismos por formalizar.
   Objetivo natural: TEOREMA "ninguna coloración por rachas macroscópicas (longitud ≥ ε·posición) es
   solución", vía un cálculo de componentes + ventanas + puntos medios.
4. Para coloraciones difusas (sin rachas largas en ninguna clase fija) nada de esto se aplica: sigue siendo
   el obstáculo de fondo.

## Sesión 3 (2026-12-21, tras "Extender a rachas")

### Escrito y revisado: cadena generalizada (NOTA_197.md §6.B)
- Lema 6.7 (alternancia en 4-AP), Lema 6.8 (enlaces α–δ con tabla de testigos), **Teorema 6.9** (cadena con
  enlaces por 4-AP a través de un tercer intervalo y "familias de inversiones" Π en lugar de ventanas;
  constantes 2^D ≥ 2m, Z ≥ 16·8^D), **Corolario 6.10**: (0) ventana generalizada, (a) configuración 1–2–3
  (y, 2y, 3y en la clase con las rachas de 2y y 3y enlazadas), (b) 1–2–3–4 (rachas de 3y y 4y enlazadas).
- Revisor (dos rondas): sin errores en las demostraciones; objeciones de enunciado/citas atendidas; SIN
  OBJECIONES ABIERTAS.
- Observación útil: TODO se reduce a tres reglas — ventana (x temprano ⇒ 2y−x ≺ y), reflexión (regla del
  punto medio) y árbol 2-ádico dentro de un intervalo (Sharma). Los gadgets P y F de Lopez son casos
  particulares de la cadena con m ≤ 2.

### Exploración de patrones log-periódicos (heurística)
- `config_scan.py` sobre 4000 patrones aleatorios: 3967 contienen W, C123 o C1234; 33 no.
- Los 33 son casos límite (con 5 % de "inflación" todos caen): casi diádicos (dos arcos ≈ 1 octava), P ≈ 1 con
  k impar (duplicar cambia de clase), y unos pocos con P ≈ 0.43–0.59, k impar.
- `engine.py` (motor de inferencia con reflexiones hasta profundidad 3) no añade nada sobre C123/C1234 en los
  casos probados; `run_core.py` muestra que el fallo SAT de un superviviente usa sólo 4 rachas + el bloque
  temprano, con huecos casi iguales a las rachas vecinas (87 frente a 80): es un efecto de borde, no un
  mecanismo nuevo.
- Conclusión provisional: para rachas macroscópicas, los únicos candidatos no excluidos viven en familias
  delgadas donde las desigualdades de enlace son igualdades o casi.

## Sesión 4 (2026-12-21): familias frontera y publicación

### Publicación
- Repositorio público: https://github.com/JaviCDiaz/ErdosMath (una carpeta por problema; este trabajo en `197/`).
- Enviado por el formulario de erdosproblemaday.com/submit como "resultado parcial verificado", problema 197,
  firmado JaviDev, con consentimiento de publicación. Recibo Q3VXQ8; si se publica estará en
  erdosproblemaday.com/submission/q3vxq8. El veredicto llega por correo.

### Resultados nuevos (revisados, en la nota v7)
- **Corolario 6.4 para todo ρ > 1** (nuevo caso B, ρ^q = 2 con q impar): clave — el conjunto temprano X puede
  elegirse con mín X ≥ 2Z+2, y entonces el fondo de cada racha tiene una ventana de longitud Z hacia el tramo
  justo debajo del doble de su inicio. Ya no depende del Teorema 7.2 de Lopez.
- **Corolario 6.6b (ventana de frontera)**: en toda frontera lejana con rachas adyacentes largas y tramo
  monocromático bajo 2a, una de las dos clases tiene una ventana; así las coloraciones "duplicar cambia de
  clase" también tienen ventanas largas.

### Sesión 4b: enlaces derivados (nota v8; subida al repositorio el 2026-12-22 con permiso expreso del usuario)
El usuario pidió continuar con los enlaces derivados y **no publicar nada nuevo sin avisarle antes**.

- **Formulación correcta del "cierre por 3-AP".** Reflejar una pareja (t,v) por cualquiera de sus extremos
  nunca sale de la progresión t + kℤ(v−t); el cierre es, por tanto: *el orden de dos términos consecutivos
  alterna a lo largo de toda progresión contenida en S* (Lema 6.11). Un **enlace de progresión de orden s**
  (U,V,L,s) pide x_k = t + k(v−t) ∈ S entre los pares (x_0,x_1) y (x_s,x_{s+1}), y x_s, x_{s+1} ∈ L; da
  t ≺ v ⟺ res t <_L res v (Lema 6.12). α, β, γ, δ son s = 1, −1, 2, −2. Teorema 6.13 = 6.9 con estos enlaces.
- **Ventanas de orden n** (Cor. 6.14): y, 2y, …, (n+1)y en la clase ⇒ las rachas de ny y (n+1)y no pueden
  estar enlazadas. n = 1, 2 son 6.10(0),(a); n = 3 coincide macroscópicamente con 6.10(b).
- **Estructuras k-invariantes por duplicación** (6.D; sólo usa 6.3 + 6.6b): fronteras con
  2a_j − 1 ≤ a_{j+k} ≤ 2a_j. Cor. 6.15: condición necesaria (alguna racha intermedia impar entre R_j y
  R_{j+2⌊k/2⌋} es máximo local de longitud salvo 3Z). Cor. 6.16: **k ≤ 3 imposible** (todo patrón de 1, 2 ó 3
  arcos por octava); k = 4, 5 exige rachas adyacentes casi iguales (λ_r = λ_{r+1} en patrones). Para k ≥ 6 la
  condición puede cumplirse con desigualdades estrictas (p. ej. máximos locales en 0 y 3 mód 6).
- **Barrido** `config_scan3.py` (|s| ≤ 6, C_n con n ≤ 6, ventanas de frontera): 3999 de 4000 excluidos. Queda
  k = 3, P = 0.537, anchuras 0.1355, 0.1951, 0.2060 (componentes = ternas de rachas consecutivas; duplicar
  desplaza 6 rachas). SAT a n = 700 (12/60) mata las dos clases igualmente.
- **Comprobaciones**: `check_prog_lemma.py` (≈153 000 comprobaciones de 6.11 y ≈137 000 de 6.12, sin
  violaciones). `prog_link_test.py`: instancia con un único enlace de orden 3 → sin orden; quitando el
  intervalo intermedio M o la ventana → con orden.
- **Hallazgo sin explicar (importante para el siguiente paso):** en `prog_link_test.py`, el control "cutL"
  (J1=[100,139], J2=[196,237], M=[253,262], L'=[310,325], ventana {1..4} ≺ [100,103]) tampoco admite orden,
  aunque no hay ningún enlace de progresión entre J1 y el resto; hacen falta M **y** L' (sin uno de los dos
  hay orden). Subconjunto mínimo sin orden (82 elementos): usa casi todo J1 y J2, 255–258 y 260 de M, y
  310, 312, 313 de L'. Es decir, hay inferencias que el Lema 6.12 no recoge. Idea no desarrollada: los
  intervalos enlazados comparten el mismo orden de árbol (si t,t' ∈ U, v ∈ V con (U,V) enlazados, la
  transitividad obliga a que <_{I} y <_{I'} coincidan en todos los pares no adyacentes), de modo que una
  componente se comporta como un "intervalo virtual" con un único orden O, y una progresión cuyos dos términos
  consecutivos caen en la misma *componente* (no en la misma racha) también enlazaría, para residuos
  suficientemente separados en O. Requiere un argumento combinatorio nuevo (los residuos de los extremos quedan
  acoplados por una aplicación afín) y no está comprobado que explique el caso cutL (J2 ∪ M sin L' sí admite
  orden).

- **Inversiones de segundo orden (ya escritas: Complemento 6.13b y Corolario 6.17 de la nota v8).** De la ventana (z = 2y − x ≺ y), del
  orden de árbol del intervalo I de y (y ≺ t para t ∈ I con res y <_I res t, y ∉ Bad) y de la transitividad
  sale z ≺ t; si μ = 2z − t ∈ S, la terna t < z < μ obliga a z ≺ μ. Macroscópicamente: **2y ≺ 4y − t para todo
  t de la racha de y** (salvo una condición de residuos que deja libres casi todos los pares, porque res y es
  libre vía x), de modo que la racha de 2y no puede estar enlazada con ninguna racha que contenga puntos
  4y − t, t ∈ racha(y). C123 es el caso t ≈ y. En general: toda relación conocida p ≺ q, compuesta con el
  orden de árbol de un intervalo y reflejada, da otra. Lo natural es un **cálculo de inferencia** con reglas
  (ventana, árbol, transitividad, reflexión) cuya corrección se pruebe una vez (los residuos se transforman
  de forma afín; hay que llevar conjuntos de pares de residuos admisibles), más una búsqueda automática de
  derivaciones en el límite macroscópico que dé un certificado por patrón. `engine.py` (sesión 3) hacía algo
  parecido sin residuos. Aviso: las instancias SAT pequeñas (rachas de 10–40 elementos) no sirven para
  identificar mecanismos asintóticos, porque a esa escala la rigidez de Sharma es vacía (7 excepciones por
  bloque).
- Con S2 (6.17) en `config_scan3.py`, **los 4000 patrones de la muestra quedan excluidos** (heurístico).
- Revisión adversarial de 6.C/6.D, ronda 1: ningún error en las demostraciones; 13 objeciones de texto
  atendidas. La más importante: para k = 7 la condición de 6.15 NO puede cumplirse con desigualdades
  estrictas (no hay conjunto de máximos locales admisible módulo 7), así que 6.16 gana el caso k = 7; sí puede
  para k = 6 y 8 ≤ k ≤ 18 (`dup_invariant_M.py`).

## Sesión 5 (2026-12-22): solución negativa anunciada por terceros

Al retomar el problema hice primero la comprobación de actividad (API de búsqueda de GitHub, `erdos 197`).
**Hallazgo:** se ha anunciado la respuesta NEGATIVA completa al #197.

- Peilin Liu, *Two enumerations cannot avoid monotone three-term arithmetic progressions*, v1, 13-dic-2026
  (`peilinliu66-dev/number-theory-notes`, JSP-000186; PR 5796 de TheJustinSunPrize/awards, abierto, sin
  comentarios de revisión a 22-dic).
- Formalización en Lean 4 de otro autor, 17-dic-2026: `gggggguannau-ux/erdos-197-lean` (18 módulos, ~1,2 MB,
  ~1 400 teoremas; hecha con OpenAI Codex). Teorema final `Erdos197.erdos_197 : ¬ ∃ A B, IsCompl A B ∧ …`,
  negación literal del enunciado de formal-conjectures; además `any_ranks` (dos colores y posiciones inyectivas
  por color ⇒ progresión monocromática ordenada), que cubre clases finitas o vacías. Su PR (5849) se cerró por
  un requisito de autoría del repositorio de premios, no por una objeción matemática.
- El README cita también un argumento escrito alternativo (Cinna Davis). `alvarocv04/erdos-197` (20-dic) aún
  dice que el problema está abierto.

**Qué comprobé yo (solo lectura, sin compilar):** el enunciado final coincide; las definiciones de AP están
copiadas en `Statement.lean`; no hay `sorry`, `admit`, axiomas propios, `native_decide`, `unsafe` ni
metaprogramación; `lakefile.toml` fija Mathlib al repositorio oficial (rev `db584cd6…`), Lean 4.33.0.
**Qué NO comprobé:** que compile (no ejecuto código de terceros descargado) ni el argumento de Liu.
La base de teorth seguía marcando #197 como abierto el 22-dic-2026.

**Consecuencias para nuestro trabajo (si la demostración es correcta):**
- Todo lo de la forma "ninguna coloración del tipo X es solución" queda subsumido (cor. 6.4, 6.10, 6.14–6.17
  aplicados a particiones; umbrales de retardo; exploración de patrones).
- Los teoremas 6.3, 6.9, 6.13 y los lemas 6.11–6.12 hablan de UN conjunto con lista sin progresiones monótonas
  y siguen teniendo contenido (estructura de conjuntos permutables).
- La nota v8 se subió el 22-dic diciendo "problema abierto" sin conocer esto. He preparado en local una nota
  de actualización en `197/README.md` y en el índice, subida al repositorio el 2026-12-22 con permiso expreso
  del usuario ("Sube la corrección").
- Los "siguientes pasos" de abajo pierden casi todo su valor: no seguir con ellos salvo que la demostración
  anunciada resulte fallida.

Para confirmar la demostración (lo debe hacer el usuario en su máquina, ~1 h, descarga Mathlib):
`git clone https://github.com/gggggguannau-ux/erdos-197-lean && cd erdos-197-lean && lake exe cache get && lake build Solution && lake env lean -DwarningAsError=true Solution.lean`

## Siguiente paso concreto (anterior a la sesión 5; ver arriba)

1. (Hecho) Revisión adversarial de 6.C y 6.D cerrada (tres rondas) y v8 subida al repositorio. No se ha
   enviado nada nuevo al formulario de erdosproblemaday; `CHAIN_THEOREM.md` aún no recoge 6.C–6.D.
2. Cálculo de inferencia general (reglas: ventana, árbol, transitividad, reflexión; residuos transformados de
   forma afín), del que 6.13, 6.14 y 6.17 son casos; con búsqueda automática de derivaciones macroscópicas.
   Objetivo: teorema "todo patrón log-periódico de rachas contiene una configuración prohibida" o, al menos,
   un certificado comprobable por patrón.
3. Rigidez de componentes: probar que intervalos enlazados comparten el orden de árbol hasta profundidad D−1.
4. Patrones k-invariantes con k ≥ 4: excluir los casos de igualdad (λ_r = λ_{r+1}) y los k ≥ 6 con enlaces de
   progresión; el único patrón no excluido del barrido (k = 3, P = 0.537) como caso de prueba.
5. Coloraciones difusas: sigue siendo el obstáculo de fondo.
6. Cuando llegue el veredicto de erdosproblemaday (correo; recibo Q3VXQ8), anotarlo aquí.
