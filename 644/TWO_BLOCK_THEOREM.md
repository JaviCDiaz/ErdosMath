# Erdős problem #644 (r = 7): two-block profile families satisfy the 3k/4 bound

**Status: partial result on a restricted class of families. Problem #644 remains open.**
Unrefereed; produced with an AI model and reviewed only by AI reviewer agents; see sections 6 and 7.

## 1. Setting and result

A family `F` of `k`-element sets has property (7,2) if every subfamily of at most seven members has a
transversal of size at most two (two points meeting all of them). `τ(F)` is the least size of a set meeting
every member. A *bad seven* is a subfamily of at most seven members with no transversal of size ≤ 2.
Erdős asks whether the largest `τ` of a `k`-uniform (7,2)-family is `(3/4 + o(1))k`.

**Two-block profile families.** Let `V = V₁ ⊔ V₂` with `|V₁| = n₁ ≥ 0`, `|V₂| = n₂ ≥ 0`, let `k ≥ 1` and let
`S ⊆ {0,…,k}` be nonempty with `a ≤ n₁` and `k − a ≤ n₂` for every `a ∈ S`. Put

    F(n₁, n₂, k, S) = { A ⊆ V : |A| = k, |A ∩ V₁| ∈ S }.

Examples: the complete family of all `k`-subsets of an `n`-set (`S = {k}`, `n₁ = n`, `n₂ = 0`), and the parity
family of Fon-Der-Flaass, Kostochka and Woodall (`k = 4m`, `n₁ = 4m`, `n₂ = 3m+1`, `S` = the odd `a` with
`m − 1 ≤ a ≤ 4m − 1`).

**Theorem 1.** If `F = F(n₁, n₂, k, S)` has property (7,2), then `τ(F) ≤ 3k/4 + 22`.

So within this class the answer to Erdős's question is yes. The constant `3/4` cannot be lowered in the class
(Proposition 4: complete families, a classical example).

## 2. The transversal number of a profile family

A member with `|A ∩ V₁| = a` avoids a set `T` iff `a ≤ n₁ − t₁` and `k − a ≤ n₂ − t₂`, where `t_j = |T ∩ V_j|`.
So `T` is a transversal iff no `a ∈ S` lies in the interval `[k − n₂ + t₂, n₁ − t₁]`, and only `(t₁,t₂)`
matters (`0 ≤ t_j ≤ n_j`). Since every `a ∈ S` satisfies `k − n₂ ≤ a ≤ n₁`, a minimum transversal is of one of
three kinds:

* inside `V₁`: `t₂ = 0`, `t₁ = n₁ − min S + 1`. **Possible only if `min S ≥ 1`** (otherwise `t₁ > n₁`:
  a member contained in `V₂` cannot be hit from `V₁`);
* inside `V₂`: `t₁ = 0`, `t₂ = n₂ − k + max S + 1`. **Possible only if `max S ≤ k − 1`**;
* mixed: for consecutive `p < q` in `S`, `t₁ = n₁ − q + 1` and `t₂ = n₂ − k + p + 1` (always possible).

Write `u_j = n_j/k`, `X = {a/k : a ∈ S} ⊆ [0,1]`, and define, for real `u₁,u₂ ≥ 0` and finite nonempty
`X ⊆ [0,1]`,

    cost(u₁,u₂,X) = the minimum of the following numbers:
        u₁ − min X                      (present only if min X > 0),
        u₂ − 1 + max X                  (present only if max X < 1),
        u₁ + u₂ − 1 − (q − p)           (for each pair of consecutive p < q in X).

At least one term is present. Then

    k·cost + 1 ≤ τ(F) ≤ k·cost + 2.                                                   (2.1)

(Checked against brute force for all 20 380 families with `k ≤ 6`, `n_j ≤ 2k+2`.)

## 3. The model statement

A *type* is a subset `D ⊊ {0,…,6}`. A family of types is *non-covering* if no two of its members (equal or not)
have union `{0,…,6}`.

**Theorem 2 (model).** Let `u₁,u₂ ≥ 0` be real, `X ⊆ [0,1]` finite and nonempty, and `cost(u₁,u₂,X) > 3/4`.
Then there are `x₀,…,x₆ ∈ X`, a non-covering family `𝒟` with at most 10 types of positive mass in each block,
and reals `μ_j(D) ≥ 0` (`j = 1,2`, `D ∈ 𝒟`) such that, writing `need₁(i) = x_i`, `need₂(i) = 1 − x_i`,

    Σ_D μ_j(D) ≤ u_j    and    Σ_{D ∋ i} μ_j(D) ≥ need_j(i)   for all i and j.            (3.1)

(Think of `μ_j(D)·k` points of `V_j` lying in exactly the sets `A_i`, `i ∈ D`.)

### 3.1 Two families of types

Let `Π` be the Fano plane on `{0,…,6}` with lines
`{0,1,2}, {0,3,4}, {0,5,6}, {1,3,5}, {1,4,6}, {2,3,6}, {2,4,5}`; `ℓ₀ = {0,1,2}`, `Q = {3,4,5,6}`.

* `𝒟_F` = the seven complements of lines. Two lines meet, so two complements never cover: non-covering.
* `𝒟*` = `{ℓ₀}` ∪ {complements of the six lines other than `ℓ₀`} ∪ {the four 3-subsets of `Q`}.
  Non-covering: a complement of a line `≠ ℓ₀` is two points of `ℓ₀` plus a pair of `Q`; two such never cover
  (Fano); such a complement with `ℓ₀` misses two points of `Q`, and with a triple of `Q` misses a point of `ℓ₀`;
  `ℓ₀` with a triple misses a point of `Q`; two triples, or `ℓ₀` with itself, miss points of `ℓ₀` or `Q`.
  (Also checked by machine over all pairs.)

Room formulas (each `i ∈ ℓ₀` lies in 4 of the six complements; each `i ∈ Q` in 3 of them and in 3 triples):

* (R1) *Line weights.* Mass `t` on each of the six complements and `λ₀ = u − 6t` on `Q` (the complement of `ℓ₀`):
  total `u`, room `4t` for `i ∈ ℓ₀`, room `u − 3t` for `i ∈ Q`. (Types from `𝒟_F`.)
* (R2) Mass `α` on `ℓ₀` and `β` on each of the six complements: total `α + 6β`, room `α + 4β` on `ℓ₀`, `3β` on `Q`.
* (R3) Mass `β'` on each of the six complements and `γ'` on each triple: total `6β' + 4γ'`, room `4β'` on `ℓ₀`,
  `3β' + 3γ'` on `Q`. ((R2),(R3): types from `𝒟*`.)

### 3.2 Proof of Theorem 2

Put `U = u₁ + u₂`, `s = U − 7/4`. The hypothesis says

* (H1) if `min X > 0` then `min X < u₁ − 3/4`;
* (H2) if `max X < 1` then `max X > 7/4 − u₂`;
* (H3) `q − p < s` for consecutive `p < q` in `X`.

**Step 1 (a profile in the middle).** Let `lo = 1 − 4u₂/7`, `hi = 4u₁/7`. If some `x ∈ X` has `lo ≤ x ≤ hi`,
take `x_i = x` for all `i` and mass `u_j/7` on each type of `𝒟_F` in block `j`. Every `i` gets room
`4u₁/7 ≥ x` in block 1 and `4u₂/7 ≥ 1 − x` in block 2. Done.

**Step 2 (the two profiles next to the middle).** Assume no `x ∈ X` has `lo ≤ x ≤ hi`. Then every `x ∈ X`
satisfies `x < lo` ("below") or `x > hi` ("above").

*Some point is below.* Otherwise all points are above: `min X > 4u₁/7 ≥ 0`. Then (H1) applies and gives
`4u₁/7 < u₁ − 3/4`, i.e. `u₁ > 7/4`, so `min X > 1`, impossible.
*Some point is above.* Otherwise `max X < 1 − 4u₂/7 ≤ 1`. Then (H2) applies and gives
`7/4 − u₂ < 1 − 4u₂/7`, i.e. `u₂ > 7/4`, so `max X < 0`, impossible.

*`s > 0`.* If `|X| ≥ 2` this is (H3). If `X = {x}`, then `x` is both below and above, so `0 ≤ hi < x < lo ≤ 1`;
hence `0 < x < 1`, (H1) and (H2) both apply and give `7/4 − u₂ < u₁ − 3/4`, i.e. `U > 5/2`; but
`hi < lo` means `4U/7 < 1`. Contradiction; so `|X| ≥ 2` and `s > 0`, i.e. `hi − lo = 4s/7 > 0`.

Let `x_L = max{x ∈ X : x < lo}` and `x_R = min{x ∈ X : x > hi}`. Since `lo < hi` and no point lies in
`[lo,hi]`, `x_L < x_R` are consecutive in `X`, so `x_R − x_L < s` by (H3). Write

    L = (ℓ₁, ℓ₂) = (x_L, 1 − x_L),   R = (r₁, r₂) = (x_R, 1 − x_R),   g₂ = u₂ − ℓ₂,   g₁ = u₁ − r₁.

Then `ℓ₁, r₂ ≥ 0`, `ℓ₂, r₁ ≤ 1`, and

* (a) `ℓ₂ > 4u₂/7` and `r₁ > 4u₁/7`, i.e. `g₂ < 3u₂/7`, `g₁ < 3u₁/7`;
* (b) `g₁ + g₂ > 3/4` (this is `x_R − x_L < U − 7/4` rewritten);
* (c) `ℓ₁ = 1 − u₂ + g₂`, `r₂ = 1 − u₁ + g₁`, and `ℓ₁ < 4u₁/7`, `r₂ < 4u₂/7`
  (because `x_L < lo = hi − 4s/7`, and symmetrically). In particular `u₁, u₂ > 0`.

**Case F1: `ℓ₂ ≤ 2u₂/3`.** Sets `0,1,2` get profile `L`, sets `3,…,6` profile `R`; use (R1) in both blocks with
`t = ℓ₁/4` in block 1 and `t = ℓ₂/4` in block 2. Rooms on `ℓ₀` are exactly `ℓ₁`, `ℓ₂`. We need
`λ₀ ≥ 0` and room `u_j − 3t ≥ r_j` on `Q`:

* block 1: `λ₀ = u₁ − 3ℓ₁/2 ≥ 0` since `ℓ₁ < 4u₁/7`. Room: `u₁ − 3ℓ₁/4 ≥ r₁ ⟺ 3ℓ₁ ≤ 4g₁`. By (c),(a),(b):
  `3ℓ₁ = 3 − 3u₂ + 3g₂ < 3 − 7g₂ + 3g₂ = 3 − 4g₂ < 4g₁`.
* block 2: `λ₀ = u₂ − 3ℓ₂/2 ≥ 0` is the case assumption. Room: `u₂ − 3ℓ₂/4 ≥ r₂ ⟺ 4r₂ ≤ u₂ + 3g₂`. By (c),(a),(b):
  `4r₂ = 4 − 4u₁ + 4g₁ < 4 − 16g₁/3 < 16g₂/3 < u₂ + 3g₂` (first step: `u₁ > 7g₁/3`; last step: `u₂ > 7g₂/3`).

**Case F2: `r₁ ≤ 2u₁/3`.** Everything is symmetric under exchanging the two blocks (`x ↦ 1 − x`,
`u₁ ↔ u₂`, `L ↔ R`; the cost and (H1)–(H3) are preserved), so this is Case F1 for the exchanged data:
sets `0,1,2` get `R`, sets `3,…,6` get `L`.

**Case C: `ℓ₂ > 2u₂/3` and `r₁ > 2u₁/3`,** i.e. `g₂ < u₂/3` and `g₁ < u₁/3`. Since `ℓ₂, r₁ ≤ 1`, `u₁,u₂ < 3/2`.
Consider

    (B1)  ℓ₁/2 + 4r₁/3 ≤ u₁,        (B2)  2r₂ ≤ 3g₂,

and the exchanged conditions `(B1')  r₂/2 + 4ℓ₂/3 ≤ u₂`, `(B2')  2ℓ₁ ≤ 3g₁`.

*(B2) and (B2') hold.* By (b), `g₁ > 3/4 − g₂ > 3/4 − u₂/3 > 1/4`. Then
`2r₂ = 2(1 − u₁ + g₁) < 2 − 4g₁` (as `u₁ > 3g₁`) and `2 − 4g₁ < 3g₂` because
`4g₁ + 3g₂ = 3(g₁+g₂) + g₁ > 9/4 + 1/4 > 2`. (B2') is the same with the blocks exchanged.

*(B1) or (B1') holds.* Substituting (c) and `r₁ = u₁ − g₁`, `ℓ₂ = u₂ − g₂`: (B1) is
`2u₁ − 3u₂ ≤ 8g₁ − 3g₂ − 3` and (B1') is `2u₂ − 3u₁ ≤ 8g₂ − 3g₁ − 3`. If both failed, adding would give
`−U > 5(g₁ + g₂) − 6`, i.e. `U < 6 − 5(g₁+g₂) < 9/4`; but `U > 3g₁ + 3g₂ > 9/4`. Contradiction.

*If (B1) holds:* sets `0,1,2` get profile `L`, sets `3,…,6` profile `R`, types from `𝒟*`.
Block 2 uses (R2) with `β = r₂/3`, `α = ℓ₂ − 4r₂/3`: rooms `ℓ₂` and `r₂`; total `ℓ₂ + 2r₂/3 ≤ u₂` by (B2);
`α ≥ 0` because `r₂ ≤ 3g₂/2 < u₂/2` and `ℓ₂ > 2u₂/3`. Block 1 uses (R3) with `β' = ℓ₁/4`,
`γ' = r₁/3 − ℓ₁/4`: rooms `ℓ₁` and `r₁`; total `ℓ₁/2 + 4r₁/3 ≤ u₁` by (B1); `γ' ≥ 0` because (B1) gives
`ℓ₁/2 ≤ u₁ − 4r₁/3 < u₁/9`, so `ℓ₁ < 2u₁/9 < 4r₁/3`.

*If (B1') holds:* exchange the blocks (sets `0,1,2` get `R`, sets `3,…,6` get `L`).

In every case (3.1) holds, and the types of positive mass in a block number at most 7 (`𝒟_F`), 7 ((R2)) or
10 ((R3)). ∎

## 4. Proof of Theorem 1

Let `F = F(n₁,n₂,k,S)` with `τ(F) > 3k/4 + 22`. By (2.1), `cost(u₁,u₂,X) ≥ (τ − 2)/k > 3/4 + 20/k`.
Put `u'_j = max(u_j − 10/k, 0)`. Each term of the cost decreases by at most `20/k` when `(u₁,u₂)` is replaced by
`(u'₁,u'₂)` (the set of terms depends only on `X`), so `cost(u'₁,u'₂,X) > 3/4`. Theorem 2 gives
`a₀,…,a₆ ∈ S`, a non-covering `𝒟` and masses `μ_j(D)` with

    Σ_D μ_j(D) ≤ u'_j,     Σ_{D∋i} μ_j(D) ≥ a_i/k  (j = 1),   ≥ (k − a_i)/k  (j = 2),

at most 10 types of positive mass per block. In `V_j` choose pairwise disjoint sets `P_j(D)`, one for each type
of positive mass, with `|P_j(D)| = ⌈k μ_j(D)⌉`. This is possible: if `u'_j = 0` there is nothing to choose;
otherwise `Σ_D ⌈kμ_j(D)⌉ ≤ k u'_j + 10 = n_j`. For each `i`, the set `∪_{D∋i} P_j(D)` has at least `a_i`
(`j = 1`) resp. `k − a_i` (`j = 2`) points. Let `A_i` consist of `a_i` points of `∪_{D∋i} P₁(D)` and `k − a_i` points
of `∪_{D∋i} P₂(D)`. Then `A_i ∈ F`. A point of `P_j(D)` lies only in sets `A_i` with `i ∈ D`, and points outside
all `P_j(D)` lie in no `A_i`; so for any two points (equal or not) the sets containing one of them are indexed by
a subset of `D ∪ D'` for some `D, D' ∈ 𝒟`, which is not all of `{0,…,6}`. Hence some `A_i` misses both points:
`A₀,…,A₆` (not necessarily distinct) form a bad seven, and `F` does not have property (7,2). ∎

**Proposition 4 (the constant 3/4 is attained; classical).** For `k ≥ 3` the family of all `k`-subsets of a set
of `n = ⌈7k/4⌉ − 1` points has property (7,2) and `τ = n − k + 1 = ⌈3k/4⌉`.

*Proof.* Seven members `A_i` (repeats allowed) form a bad seven iff the complements `B_i` (of size
`b = n − k = ⌈3k/4⌉ − 1 ≥ 2`) cover every pair of points. A point `x` then lies in at least `(n−1)/(b−1) > 2`
of the `B_i` (as `n − 1 > 2(b−1)`), hence in at least 3, so `7b ≥ 3n`, i.e. `7⌈3k/4⌉ − 4 ≥ 3⌈7k/4⌉`. For
`k = 4m, 4m+1, 4m+2, 4m+3` the left side is `21m − 4, 21m + 3, 21m + 10, 21m + 17` and the right side
`21m, 21m + 6, 21m + 12, 21m + 18`. Contradiction. ∎

## 5. Remarks

* The proof uses only two profiles of the family: one in the middle interval, or the two neighbours of it.
* Cases F1/F2 give Fano-type sevens (three sets on a line with empty common intersection). If Case C holds
  for the block sizes `(u₁,u₂)` of the family itself, no Fano-type seven on the two profiles `L, R` exists (a
  2-colouring of the Fano plane has a monochromatic line, and three sets of density above 2/3 in a block share a
  point), and `𝒟*` is used instead. (In the proof of Theorem 1 the case distinction is made for the shrunk
  blocks `u'`, so it can land in Case C for a family that also has a Fano-type seven on `L, R`.) In the model,
  the configurations of Case C have total mass `7/6 + ℓ₂/2 + 2r₁/3 > 7/6 + U/3 > 23/12 > 11/6`, in agreement
  with the computer-assisted classification of bad sevens with union below `11k/6` as Fano-type in
  `cartiyoungercousin/erdos644` (their Theorem 3.1).
* Case C occurs only when `n₁ + n₂ > 9k/4`.
* The constant 22 is not optimised. For the Fon-Der-Flaass–Kostochka–Woodall family `τ = 3k/4 + 1`.
* Nothing here applies to families that are not of this form, nor to profile families with three or more
  blocks. For those, grid computations (`RESEARCH.md`, §3.5; not reviewed) indicate that the two-profile
  arguments of this note are not enough.

## 6. Relation to other work (read before citing anything here as new)

* The problem and the lower bound of order `3k/4` go back to Erdős, Fon-Der-Flaass, Kostochka, Tuza (1992) and
  Fon-Der-Flaass, Kostochka, Woodall (1999), as attributed in the secondary sources we used; we have not seen
  the 1992 paper.
* `cartiyoungercousin/erdos644`, draft `reports/PAPER.tex` (dated 25 November 2026 in the file; retrieved
  22 December 2026), lists among its
  "results not independently verified", **without proof**: *"Theorem C2. Two-block families
  `{B : |B ∩ X| ∈ J}` with `3k/2 ≤ n < 9k/4` and `τ ≥ 3k/4 + 3` have a good seven (a light pencil, or a large
  hole; 600/600 checked)."* This is the same class, restricted to `n < 9k/4`, with a better constant. What the
  present note adds is a written proof and the range `n ≥ 9k/4`, where Fano-type sevens do not suffice (Case C).
  The same draft states that "complete, FKW and all two-block families with k ≤ 13 obey the bound" (its bound in
  terms of `n`) and contains an empty placeholder table for two-cell profile families, `k = 8,…,20`.
* We did not find Theorem 1 in the verified parts of that draft (its Theorem NC on "(W,d)-complete" families,
  its bounds in terms of `n`, and its Theorem 3.1 do not imply it), nor in the other December 2026 repositories on
  this problem that we looked at; we have not searched the literature beyond that.

## 7. What was checked

* `experiments/two_block_proof.py` runs the proof of Theorem 2 as an algorithm and verifies (3.1) and the
  non-covering property in exact rational arithmetic: 60 000 random and targeted instances (block sizes from 0
  to 3, profiles 0 and 1 included, with and without the condition that profiles fit the blocks), all cases
  exercised, no failure.
* `experiments/two_block_finite.py`: the corrected formula (2.1) against brute force (20 380 families); and the
  proof of Theorem 1 followed literally (integer point counts) for 6 000 random families with
  `τ > 3k/4 + 22`, `100 ≤ k ≤ 6000`, 5 396 of them with `0 ∈ S` or `k ∈ S`.
* Adversarial review by an independent AI agent (own code, exact arithmetic): it confirmed Theorem 2 and every
  inequality of its proof (3.7 million instances of its own transcription; a MILP over all type families on
  8 350 instances found none with cost > 3/4 and no solution: 8 337 certified exactly, 13 only in floating
  point and settled by the construction), built explicit sets for all five cases,
  and exhaustively computed the largest `τ` of a (7,2) two-block family for `4 ≤ k ≤ 12`
  (`τ − 3k/4 ≤ 1.25`). **It found a real gap in the first version:** formula (2.1) was stated without the
  conditions `min S ≥ 1`, `max S ≤ k − 1`, so the proof of Theorem 1 did not cover families with `0 ∈ S` or
  `k ∈ S` (including complete families). The present version repairs this (sections 2 and 4, constant 22
  instead of 62) along the lines the reviewer suggested; the repaired argument was re-checked as described in the
  two items above. It also corrected a wrong remark (the FKW family *is* in the class) and pointed out
  "Theorem C2" of the other draft.
* Second round, on the repaired version: the same reviewer found no error in sections 2, 3.2, 4 and
  Proposition 4. Its own checks: (2.1) by brute force on 51 039 families (`k ≤ 7`); a new transcription of the
  proof of Theorem 2 on 1.4 million instances (including `u_j = 0`, `|X| = 1`, profiles 0 and 1); section 4
  followed literally for all 304 378 families with `τ > 3k/4 + 22`, `k ≤ 8` (block sizes up to 33–70), each built
  as explicit sets and tested on all pairs of points, and for 147 910 random families with `k ≤ 6000`; and,
  independently of the proof, an exact search for a bad seven in 9 073 families with `τ > 3k/4 + 22` and
  4 107 families with `τ > 3k/4 + 2` (`13 ≤ k ≤ 60`): all contain one. Its six remaining objections were
  about wording (scope of a remark, a date, the description of the FKW example and of the other draft) and
  have been applied.
* No human mathematician has checked any of this.
