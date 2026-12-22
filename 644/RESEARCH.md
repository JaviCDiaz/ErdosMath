# Erdős #644 — cuaderno de investigación

**Estado (2026-12-22): problema abierto. Resultado propio: teorema para familias por perfiles de dos bloques
(`τ ≤ 3k/4 + 22`, §3.4, revisado en dos rondas sin objeciones abiertas) y evidencia computacional para tres
bloques. Publicado en el repositorio el 2026-12-22 con permiso expreso del usuario ("Súbelo"); no se ha enviado
nada al formulario de erdosproblemaday.**

## 1. Enunciado exacto

Una familia `F` de conjuntos de `k` elementos tiene la propiedad `(r,2)` si toda subfamilia de a lo sumo `r`
miembros es atravesada por algún par de puntos. `f(k,r)` = máximo de `τ(F)` (tamaño mínimo de un transversal)
sobre esas familias. (Erdős–Fon-Der-Flaass–Kostochka–Tuza 1992; `erdos_644` en formal-conjectures.)

- (i) ¿`f(k,7) = (1+o(1))·3k/4`? — abierto.
- (ii) ¿Existe `c_r` con `f(k,r) = (1+o(1))·c_r·k` para todo `r ≥ 3`? — abierto.

"Siete malo" = siete miembros sin transversal de dos puntos. Para cada punto `x`, `D(x) = {i : x ∈ A_i}`;
los siete son malos si y solo si no hay dos puntos con `D(x) ∪ D(y) = {1..7}` (familia de tipos "no cubriente").
Tipo Fano: todos los `D(x)` caben en el complemento de una recta del plano de Fano.

## 2. Estado del arte (fuentes secundarias leídas el 2026-12-22; no verificadas línea a línea)

- EFKT 1992: `f(k,r)` exacto para `r = 3,4,5,6` (`2k, ⌊3k/2⌋, ⌊5k/4⌋, k`).
- Fon-Der-Flaass, Kostochka, Woodall 1999: `3m+1 ≤ f(4m,7)` (m ≥ 10) y `f(k,7) ≤ ⌈7k/8⌉`.
- Diciembre 2026, cotas superiores: `⌊173k/200⌋+10` (xccElephant), `⌈37k/44⌉` (Crick, 20 dic),
  `⌈21k/25⌉+1` y `⌈157k/187⌉+1 ≈ 0.8396k` (Moreno Ruiz, 21 dic). También `11/13` y `6/7` (oct 2026).
- `cartiyoungercousin/erdos644` (22 dic), proyecto extenso con agentes Claude:
  - clasificación asistida por ordenador: siete conjuntos malos con unión `< 11k/6` son de tipo Fano
    (1 422 564 familias intersecantes maximales en 7 puntos, 716 clases);
  - cotas en función de `n`: un contraejemplo con `τ = (3/4+ε)k` necesita `n ≥ (7/4 + 5ε − o(1))k`;
  - versión relajada con 9 miembros: `τ ≤ ⌊3k/4⌋ + 18` (Lean);
  - **búsqueda de familias definidas por el perfil respecto de una partición en dos partes, `k = 8..20`,
    1 904 casos: ninguna supera `⌊(3k+5)/4⌋`**;
  - "barrera": los argumentos basados solo en ternas sin punto común no pueden cerrar el problema.
- Casos pequeños: `f(4,7)=3`, `f(6,7)=5`, `f(7,7)=6`, `f(12,7)=10` (varios repositorios).

La cota inferior `3k/4` no ha mejorado desde 1999. El intervalo actual es `[0.75k, 0.8396k]`.

## 3. Lo que hice

### 3.1 Marco: familias por perfiles, modelo asintótico (`experiments/profile_search.py`)

Conjunto base partido en bloques `V_1..V_b`, `|V_j| = u_j k`. Un perfil es `α ≥ 0` con `Σ α_j = 1`, `α_j ≤ u_j`.
`F(P)` = todos los `k`-conjuntos cuyo vector `(|A∩V_j|/k)_j` está en `P`.

- Valor exacto para `k` finito: `τ(F(P)) = min_c ( k·coste(c) + nº de bloques elegidos )`, con
  `coste(c) = Σ_{j elegidos}(u_j − c_j)` sobre umbrales `c` que matan todo perfil (`α_j ≥ c_j` para algún `j`).
  El modelo trabaja con `coste(P) = min_c coste(c)`.
- Para `k` divisible por un entero adecuado, hay un siete malo con perfiles `p_1..p_7` si y solo si existen una
  familia de tipos no cubriente y masas `μ_j(D)` con `Σ_D μ_j(D) ≤ u_j` y `Σ_{D∋i} μ_j(D) ≥ p_i[j]`
  (MILP pequeño, `general_check.py`; el caso Fano es un LP en 7 pesos de recta por bloque). Para `k` pequeños el
  "si y solo si" puede fallar por integralidad (ejemplo del revisor: `k=4`, bloques (2,7), perfil (1,3)/4).
  Los "siete" pueden repetir conjuntos: son subfamilias de a lo sumo siete miembros.
- Búsqueda: CP-SAT elige `P` (perfiles en la rejilla `1/g`) con `coste(P) > 3/4`; el MILP busca un siete malo en
  `P`; sus perfiles se prohíben juntos; se repite. Cada siete malo aprendido se **reverifica en aritmética entera**
  (`exact_verify.py`), lo que lo certifica para todo `k` divisible por `S = 60·g·mcm(den u)`.
- "INFEASIBLE" significa exactamente: toda familia de la clase con `coste(P) > 3/4` contiene un siete malo (dado
  el UNSAT de CP-SAT). Las familias de coste exactamente `3/4` tienen `τ = 3k/4 + (1..b)` y **no** se examinan
  con objetivo `3/4`; hay que bajar el objetivo para incluirlas. "CANDIDATE" no es exacto (MILP en coma flotante,
  límites de tiempo): solo señalaría una familia para estudio aparte. No apareció ninguno.

### 3.2 Resultados

| bloques | rejilla de perfiles | tamaños `u_j` | configuraciones | con `τ>3/4` y sin siete malo |
|---|---|---|---|---|
| 2 | 1/12 | 4/12..24/12 | 175 | 0 (1 902 sietes malos verificados exactamente) |
| 2 | 1/16 | 6/16..30/16 | 244 | 0 (ejecución mía anterior a la reverificación exacta; ver revisión) |
| 3 | 1/8 | 3/8..9/8 | 68 | 0 (38 678 sietes malos verificados exactamente, todos de tipo Fano; 69 min; `experiments/scan_b3_g8.log`; mismo código revisado, pero esta fila no la auditó el revisor) |

Las únicas familias sin siete malo de tipo Fano fueron tres de "dos clases casi disjuntas", todas con coste 5/6:
`u=(16,16)/12, P={(1,11),(11,1)}`; `u=(16,17)/12, P={(0,12),(11,1)}`; `u=(17,17)/12, P={(0,12),(12,0)}`.
Todas tienen sietes malos no Fano de cualquier reparto `a+(7−a)`, `a=1..6` (la tercera ya tiene un "cinco malo":
cuatro conjuntos de una clase sin punto común más uno de la otra).

**Revisión adversarial (subagente independiente, sin conocer mi veredicto), 2026-12-22.** Veredictos: modelo de
`τ` correcto; criterio de siete malo correcto con el matiz de divisibilidad; búsqueda correcta (sólida) dado el
UNSAT de CP-SAT; fila 1 de la tabla reproducida exactamente. Comprobaciones propias del revisor, sin usar mi código:
- 308 familias finitas reales (`k = 4, 6, 8`, uno a tres bloques): `τ` coincide con la fórmula en todas; ningún
  caso de siete malo finito que el modelo negara; 8 casos "modelo sí, este `k` no, `2k` sí" (integralidad).
- Enumeración exhaustiva sin CP-SAT de dos bloques, rejilla 1/12: 751 040 familias con coste `> 3/4`, todas con
  un siete malo ya en `k = 12`; con coste `≥ 3/4`, 788 518 familias, igual. Rejilla 1/16: 16 468 112 familias,
  0 fallos. Tamaños de bloque en 1/24 con perfiles en 1/12: 1 967 838 familias, todas con siete malo en `k = 24`.
- Ejecutó `scan.py 12 2 4 24 2/3` (incluye coste exactamente 3/4): 175 INFEASIBLE.
Objeciones y resolución: (O1) una frase falsa en §3.3, corregida abajo; (O2) "τ > 3k/4" debía decir
"coste > 3/4", corregido en §3.1 y en el código; (O3) faltaba el matiz de divisibilidad, añadido; (O4)
`check_certificate` no era autosuficiente, ampliado; (O5–O6) CANDIDATE no exacto y dependencia de CP-SAT,
declarados; (O7) alcance de tamaños de bloque, declarado; (O8) fila 2 sin reverificar por mí, declarado;
(O9–O10) redacción y código muerto, corregidos. Los certificados no se guardan en disco (pendiente).

### 3.3 Hechos a mano (conocidos o subsumidos por el trabajo citado; no reclamo nada)

- Si tres miembros tienen intersección común vacía y `|A₁∪A₂∪A₃| < 2τ − O(1)`, hay un siete malo de tipo Fano
  (los tres sobre una recta; los otros cuatro evitan cada uno la mitad de la unión). Con una terna "triángulo"
  (cada punto en exactamente dos) da `τ ≤ 3k/4`. Es el argumento por ternas; la "barrera" citada dice que no basta.
- En familias por perfiles: `n ≤ 7k/4 ⇒ τ ≤ 3k/4`; todo perfil necesita un bloque con `α_j > 4u_j/7`
  (si no, siete copias forman un Fano) y, si `τ > 3/4`, uno con `α_j > 2u_j/3`, lo que fuerza `n > 9k/4`.
- Dos bloques simétricos (`u₁=u₂=u`, `s = 2u − 7/4`): si los perfiles más cercanos al hueco central,
  `x_L < 1 − 4u/7` y `x_R > 4u/7`, cumplen además `1 − x_L ≤ 2u/3`, hay un siete malo de tipo Fano con tres
  conjuntos `L` en una recta y cuatro `R` fuera. **No es cierto en general** (lo escribí así en la primera versión
  y el revisor lo refutó con las tres familias de arriba): cuando las clases son "muy pesadas" no existe ningún
  siete de tipo Fano y solo caen por sietes no Fano.

### 3.4 Teorema de dos bloques (sesión 2, 2026-12-22) — ver `TWO_BLOCK_THEOREM.md`

**Enunciado.** Si una familia por perfiles de dos bloques `F(n₁,n₂,k,S)` tiene la propiedad (7,2), entonces
`τ ≤ 3k/4 + 22`. Demostración completa a mano (modelo continuo + redondeo hacia arriba con bloques reducidos en
`10/k`). La clase incluye las familias completas y la familia de paridad de Fon-Der-Flaass–Kostochka–Woodall
(`S` = impares), que es la mejor construcción conocida.

**Revisión adversarial, ronda 1 (subagente independiente, sin conocer mi veredicto).** Teorema del modelo y todas
sus desigualdades: correctos (3,7 millones de instancias con su propia transcripción; MILP sobre todas las familias
de tipos en 8 350 instancias). **Hueco real encontrado:** la fórmula de `τ` de la primera versión no valía cuando
`0 ∈ S` o `k ∈ S` (un conjunto contenido en un bloque no se puede atravesar desde el otro), así que la demostración
no cubría esas familias, entre ellas las completas. Reparado: el coste solo incluye los términos disponibles, el
lema de holgura por reescalado se sustituyó por reducir los bloques en `10/k` y redondear hacia arriba, y la
constante bajó de 62 a 22. También corrigió una observación falsa mía (la familia FKW sí está en la clase) y
señaló que el borrador ajeno enuncia, sin demostración y como "no verificado", el caso `3k/2 ≤ n < 9k/4` con
constante 3 ("Theorem C2"); lo cito en la nota. Lo que añade la nota: demostración escrita y el rango
`n ≥ 9k/4`, donde los sietes de tipo Fano no bastan.

**Ronda 2 (misma versión reparada).** Sin errores en las secciones 2, 3.2, 4 ni en la proposición 4. Comprobó por
su cuenta: fórmula de `τ` en 51 039 familias; 1,4 millones de instancias del teorema del modelo; la construcción
de la sección 4 al pie de la letra en las 304 378 familias con `τ > 3k/4+22` y `k ≤ 8` (con conjuntos explícitos y
todos los pares de puntos) y en 147 910 aleatorias con `k ≤ 6000`; y, con independencia de la demostración,
búsqueda exacta de siete malo en 9 073 familias con `τ > 3k/4+22` y en 4 107 con `τ > 3k/4+2` (`13 ≤ k ≤ 60`):
todas lo contienen. Seis objeciones restantes, todas de redacción, aplicadas. **Sin objeciones abiertas.**
Dato de la ronda 1: el máximo de `τ − 3k/4` entre familias (7,2) de dos bloques con `k ≤ 12` es 1,25, así que
la constante 22 está lejos de ser óptima (el borrador ajeno conjetura 3).

Esquema: `coste > 3/4` ⇒ (i) si hay un perfil en el intervalo central `[1−4u₂/7, 4u₁/7]`, Fano uniforme;
(ii) si no, existen los dos perfiles vecinos `L`, `R`, con fallos `g₂ = u₂−ℓ₂`, `g₁ = u₁−r₁`, `g₁+g₂ > 3/4`;
(F1/F2) si uno no es "muy pesado" (`≤ 2u/3`), Fano con tres copias suyas en una recta;
(C) si ambos son muy pesados, patrón no Fano `𝒟*` = {recta ℓ₀} ∪ {seis complementos de las otras rectas} ∪
{cuatro ternas de Q}, con 3 conjuntos de un perfil y 4 del otro; las condiciones (B2),(B2') se cumplen siempre
y (B1) o (B1') también (si fallaran ambas, `U < 9/4`).

Antes de escribirlo leí el borrador `reports/PAPER.tex` de cartiyoungercousin/erdos644: las familias por
perfiles solo aparecen allí como tablas computacionales (sin rellenar); su teorema NC cubre bloques
"(W,d)-completos", que es otra clase.

Comprobaciones propias tras la reparación: `two_block_proof.py` (la demostración como algoritmo, 60 000 instancias
en aritmética exacta, con perfiles 0 y 1 y bloques de tamaño 0 a 3); `two_block_finite.py` (fórmula de `τ` contra
fuerza bruta en 20 380 familias; 6 000 familias finitas con `τ > 3k/4+22`, 5 396 de ellas degeneradas, con
recuentos enteros siguiendo la demostración al pie de la letra).

Cómo se encontró `𝒟*`: `regionC_scan.py` (60 puntos, siempre hay siete malo con solo `L`,`R`),
`regionC_patterns.py` (118 soportes del MILP; dos bastan para cubrir 400 puntos) y `regionC_design.py`
(el patrón limpio `𝒟*` o su espejo cubre 3 000 de 3 000; las condiciones cerradas coinciden con el LP).

### 3.5 Más de dos bloques: los lemas de dos perfiles NO bastan

Lemas válidos para cualquier número de bloques cuando `coste(P) > 3/4`:
(T) un perfil `α ≤ 2u/3` en todo bloque ⇒ siete malo; (D) dos perfiles con `ℓ_h + 2r_h/3 ≤ u_h` y
`ℓ_h/2 + 4r_h/3 ≤ u_h` en todo bloque ⇒ siete malo (patrón `𝒟*`).
`lemma_cover.py` comprueba, sin buscar sietes, si toda familia de la rejilla con coste `> 3/4` contiene un perfil
(T) o un par (D):
- dos bloques, rejilla 1/12: sí en las 175 configuraciones (es el teorema);
- tres bloques, rejilla 1/8, `u ≤ 9/8`: sí en las 68;
- tres bloques, rejilla 1/12, `u ≤ 18/12`: **no** en 24 de 627; cuatro bloques: no en 16 de 326 (rejilla 1/6)
  y 39 de 326 (rejilla 1/8).
Los que escapan son familias de tres o cuatro clases, cada una muy pesada en un bloque distinto (ejemplo a mano:
`u = (1,1,1)`, perfiles `(0.74, 0.13, 0.13)` y permutaciones, coste 0.78). Ese ejemplo sí tiene siete malo, y por
una razón trivial que no había visto: los tres perfiles suman `≤ u` en cada bloque, así que hay **tres miembros
disjuntos dos a dos** (lema (K3)). Añadiendo (K3) a `lemma_cover.py`:
- tres bloques, rejilla 1/12: escapan 10 de 627 (antes 24); cuatro bloques: 0 de 326 (rejilla 1/6), 7 de 326
  (rejilla 1/8).
Los que aún escapan son casi-(K3): tres perfiles cuya suma excede `u` por un paso de rejilla en un bloque, p. ej.
`u = (9,11,16)/12`, perfiles `(0,1,11), (1,8,3), (7,2,3)`. Todos tienen siete malo según la búsqueda completa,
pero por configuraciones de más conjuntos que no he clasificado. Conclusión: con tres o más bloques no basta una
lista corta de patrones; haría falta un argumento general (no una enumeración). Siguiente paso, abierto.

## 4. Valoración honesta

- La búsqueda **no** encontró contraejemplo. Es evidencia a favor de `3/4` dentro de una clase muy estructurada,
  con rejillas gruesas; no demuestra nada sobre familias generales, ni sobre perfiles fuera de la rejilla, ni
  sobre tamaños de bloque fuera de los probados.
- La versión finita de dos bloques ya estaba hecha (repositorio del 22 dic). Lo que añado es el modelo asintótico,
  tres bloques y la comprobación general (no solo Fano) con certificados exactos. Es un paso pequeño.
- El problema está saturado: quince repositorios, cuatro mejoras de la cota superior en diciembre.

## 5. Siguiente paso concreto (si se sigue)

1. Tres bloques con objetivo menor que 3/4 (para incluir coste exactamente 3/4) y rejilla más fina; cuatro bloques
   con rejilla 1/6; guardar los certificados en disco.
2. (Hecho para dos bloques, §3.4.) Tres bloques: encontrar el patrón de tres perfiles (forma 2+2+3) que cubre
   las familias de tres clases que escapan a (T) y (D), con la misma técnica (soportes del MILP → patrón limpio →
   condiciones cerradas → demostración). Luego ver si aparece una regla general para `b` bloques.
3. No invertir en la cota superior general: es donde compiten todos.

## 6. Reproducir

```
cd 644/experiments
python profile_search.py 8 3/4 9/8 9/8      # un caso
python scan.py 12 2 4 24                    # dos bloques, rejilla 1/12
python scan.py 8 3 3 9                      # tres bloques, rejilla 1/8
python exact_verify.py                      # pruebas del verificador exacto
```
Requiere `numpy`, `scipy` (HiGHS) y `ortools`.
