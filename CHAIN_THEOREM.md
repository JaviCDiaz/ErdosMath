# A gap-tolerant interval gadget for Erdős problem #197 (the "chain theorem")

English write-up of the main new result. Full details, all other results, the review history and the
generalised version (Theorem 6.9, Corollary 6.10) are in [NOTA_197.md](NOTA_197.md) (Spanish), sections 6 and 6.B.
**This is a partial result. Problem #197 remains open.**

Claim labels: **(b)** = rigorous modulo one named published theorem (Sharma 2009, Corollary 2.7.2);
**(d)** = computational only.

## Setting

A *list* of an infinite set S ⊆ ℕ = {1,2,…} is a bijection ℕ → S; write u ≺ v if u is listed before v. The list
*avoids monotone 3-APs* if there are no x<y<z in S with x+z=2y and (x ≺ y ≺ z or z ≺ y ≺ x). Problem #197
(Erdős–Graham; Davis–Entringer–Graham–Simmons 1977) asks whether ℕ can be split into two sets each having
such a list.

**Midpoint rule.** A linear order ≺ on S avoids monotone 3-APs iff in every 3-AP x<y<z contained in S the
middle term y is the ≺-first or the ≺-last of the three.

Below, S is any set of positive integers with a linear order ≺ avoiding monotone 3-APs (e.g. one class of a
solution, with its list order). An *interval of S* is a finite set of consecutive integers contained in S.

**External input (Sharma, Electron. J. Combin. 16 (2009) #R63, Corollary 2.7.2).** In every permutation of
{1,…,n} with no increasing or decreasing 3-term arithmetic progression as a subsequence, at least the first
⌊n/2⌋ − 6 entries have the same parity.

## Lemma 1 (rigidity of a block) — (b)

Let Q = {q + i·d : 0 ≤ i < n} ⊆ S with n ≥ 14, and let Q₀, Q₁ be its elements of even and odd index. There are
ε ∈ {0,1} and Exc ⊆ Q_ε with |Exc| ≤ 7 such that every element of Q_ε ∖ Exc precedes every element of Q_{1−ε}.

*Proof.* The order induces on the indices a permutation of {1,…,n} without monotone 3-APs. By Sharma its
first m₀ = ⌊n/2⌋ − 6 ≥ 1 entries share a parity ε. No element of Q_{1−ε} is among them, so all of Q_{1−ε}
comes after those m₀ entries; and |Q_ε| ≤ ⌈n/2⌉, so at most ⌈n/2⌉ − m₀ ≤ 7 elements of Q_ε are not among
them. ∎

**Data of an interval.** Let I be an interval of S and D ≥ 1 with |I| ≥ 15·2^D. For 0 ≤ i < D and r ∈ ℤ/2^i the
block Q_I(r,i) = I ∩ (r + 2^i ℤ) is an AP of difference 2^i with ≥ 14 terms; its two *children* are its
intersections with the two classes mod 2^{i+1} above r. Lemma 1 gives an *early child* and a set Exc_I(r,i) of
at most 7 elements of it. Fix a choice, let Bad(I) = ⋃ Exc_I(r,i) (so |Bad(I)| ≤ 7(2^D − 1)), and define a
linear order <_I on ℤ/2^D: σ <_I σ' if at the first level i where they differ, σ lies in the early child of
Q_I(σ mod 2^i, i). Write res(a) for a mod 2^D.

## Lemma 2 — (b)

(A) If a, b ∈ I, res(a) <_I res(b) and a ∉ Bad(I), then a ≺ b.
(B) Let t ∈ S, v ∈ I with res(t) ≠ res(v) and u := 2v − t ∈ I.
 (B1) If res(t) <_I res(v) and u ∉ Bad(I), then t ≺ v.
 (B2) If res(v) <_I res(t) and v ∉ Bad(I), then v ≺ t.

*Proof.* (A) is Lemma 1 at the node where the residues first differ. (B) Let i be that level and r the common
residue mod 2^i. Then u ≡ r (mod 2^i), so u ∈ Q_I(r,i), and u ≡ t (mod 2^{i+1}) because 2(v−t) ≡ 0
(mod 2^{i+1}): u is in "t's child" and v in the other. {u, v, t} is a 3-AP in S with middle term v. (B1) t's
child is early and u is not exceptional, so u ≺ v; by the midpoint rule v is last: t ≺ v. (B2) v is in the
early child and not exceptional, u in the late one: v ≺ u, so v is first: v ≺ t. ∎

So an outside element t is ordered, relative to those v ∈ I whose reflection 2v − t stays in I, exactly as
the 2-adic tree of I dictates.

## Theorem 3 (chain theorem) — (b)

Let m ≥ 1, D ≥ 1 with 2^D ≥ 2m, and Z ≥ 15·4^D. The following configuration cannot exist in S:

1. intervals I¹ < I² < ⋯ < I^m of S (each above the previous), all of length ≥ Z;
2. for each k < m, intervals U_k ⊆ I^k and V_{k+1} ⊆ I^{k+1} of length ≥ Z with
   2·max V_{k+1} − min U_k ≤ max I^{k+1}  ("I^{k+1} reaches down"), or
   2·min U_k − max V_{k+1} ≥ min I^k  ("I^k reaches up");
3. an interval Y ⊆ I¹ of length ≥ Z and a set X ⊆ S with max X < min Y containing a representative of every
   residue class mod 2^D, such that every x ∈ X precedes every y ∈ Y and 2y − x ∈ I^m for all y ∈ Y, x ∈ X.

*Remark.* If g_k is the number of integers strictly between I^k and I^{k+1}, condition 2 holds whenever
g_k ≤ max(|I^k|, |I^{k+1}|) − 3Z: **each gap must be shorter, with margin 3Z, than one of the two intervals it
separates.** For m = 1 this is a (weaker-constant) relative of the known "interval [P, 2P−v+6]" gadget; the
point is that any number of holes is allowed.

*Proof.* Let N = 2^D, <_k := <_{I^k}, and λ(k) = k+1 if the first alternative of 2 holds, λ(k) = k otherwise.

*Residues.* We need η, α_1,…,α_{m−1}, β_2,…,β_m, ζ ∈ ℤ/N with
η <_1 α_1;  α_k <_{λ(k)} β_{k+1} (k<m);  β_k <_k α_k (2≤k<m);  β_m <_m ζ  (for m = 1 just η <_1 ζ).
This is a sequence e_0,…,e_M (M = 2m−1) with e_{j−1} <_{O_j} e_j for given linear orders O_j of ℤ/N. Take e_0
minimal for O_1; given e_{j−1} of rank ≤ j−1 in O_j, there are ≥ N − j ≥ 1 elements above it in O_j, and among
them one has rank ≤ j in O_{j+1}.

*Elements.* Since ⌊Z/N⌋ ≥ 15N > 14(N−1) ≥ 2·max|Bad(I^k)|, we can choose successively: y ∈ Y with res(y) = η,
y ∉ Bad(I¹); x ∈ X with res(x) ≡ 2η − ζ, so that z := 2y − x ∈ I^m has res(z) = ζ; and for k = 1,…,m−1:
t_k ∈ U_k with res(t_k) = α_k, t_k ∉ Bad(I^k); then v_{k+1} ∈ V_{k+1} with res(v_{k+1}) = β_{k+1},
v_{k+1} ∉ Bad(I^{k+1}) and, if λ(k) = k+1, also 2v_{k+1} − t_k ∉ Bad(I^{k+1}).

*Chain.* y ≺ t_1 ≺ v_2 ≺ t_2 ≺ ⋯ ≺ v_m ≺ z: the steps inside one interval are Lemma 2(A); the step
t_k ≺ v_{k+1} is Lemma 2(B1) with I = I^{k+1} (u = 2v_{k+1} − t_k lies in I^{k+1} by the reach condition) or
Lemma 2(B2) with I = I^k, v = t_k, t = v_{k+1} (u = 2t_k − v_{k+1} ∈ I^k). Hence y ≺ z. But x < y < z = 2y − x is
a 3-AP in S with x ≺ y, so the midpoint rule gives z ≺ y. Contradiction. ∎

## Corollary 4 (geometric run colourings) — (b)

Let ρ > 1, θ ∈ ℝ, and colour n by the parity of ⌊log_ρ n − θ⌋. **For every ρ > 1 and every phase θ, neither
colour class has a list avoiding monotone 3-APs;** in particular no alternating geometric run colouring
(this includes the dyadic partition with any phase) is a solution of #197.

*Proof.* The runs R_j = {n : ρ^{j+θ} ≤ n < ρ^{j+1+θ}} have lengths r_j with r_{j+1} − r_j → ∞. Write
log_ρ 2 = q + s (q ≥ 0 integer, 0 ≤ s < 1) and let S be a class, assumed to have such a list. In both cases
below we take I^k = R_{j+2(k−1)}, k = 1,…,m, for large j of the parity of S: these are intervals of S of length
≥ Z, the gap between consecutive ones is the run in between, shorter than the upper neighbour by ≥ 3Z, so
condition 2 holds; and any finite X ⊆ S precedes all sufficiently large elements of S.

*Case A: not (s = 0 and q odd).* For n ∈ R_j put ψ(n) = log_ρ n − θ − j ∈ [0,1). Then 2n ∈ R_{j+q} if
ψ(n) < 1 − s and 2n ∈ R_{j+q+1} otherwise, so there are an even h ∈ {q, q+1} and a non-empty open F ⊂ [0,1)
with ψ(n) ∈ F ⟹ 2n ∈ R_{j+h}. Fix a closed F' ⊂ F of positive length, m = h/2+1, 2^D ≥ 2m, Z = 15·4^D, X ⊆ S
with all residues mod 2^D, K = max X. Then Y = {n ∈ R_j : ψ(n) ∈ F'} has length → ∞ and 2y − x ∈ R_{j+h} = I^m
for y ∈ Y, x ∈ X. This is condition 3.

*Case B: s = 0 and q odd (ρ^q = 2).* Let m = (q+1)/2, 2^D ≥ 2m, Z = 15·4^D, and X ⊆ S with all residues
mod 2^D and **min X ≥ 2Z + 2**; K = max X. Let a_j = min R_j = ⌈ρ^{j+θ}⌉; since ρ^{j+q+θ} = 2ρ^{j+θ},
2a_j − 1 ≤ a_{j+q} ≤ 2a_j. Let Y = [a_j, a_j + Z − 1] ⊆ R_j. For y ∈ Y, x ∈ X:
2y − x ≤ 2(a_j+Z−1) − (2Z+2) = 2a_j − 4 < a_{j+q} and 2y − x ≥ 2a_j − K ≥ a_{j+q} − r_{j+q−1} = a_{j+q−1} once
r_{j+q−1} ≥ K. So 2y − x ∈ R_{j+q−1} = I^m, a run of S since q − 1 is even (for q = 1, i.e. ρ = 2, m = 1 and
I^m = I¹ = R_j). This is condition 3.

Either way we have the configuration forbidden by Theorem 3. ∎

The key point of Case B: the early set X may be chosen with all elements ≥ 2Z + 2, and then a far colour
boundary a carries a doubling window of length Z for one of the two classes whenever the two runs adjacent
to a have length ≥ Z and the stretch just below 2a is monochromatic — even when doubling always changes the
colour (NOTA_197.md, Corolario 6.6b).

Relation to prior work (unverified drafts, see README): for ρ ≥ 2 every run contains an interval [P, 2P−2], so
the statement already follows from Lopez's "Corollary I"; for ρ = 2 with the dyadic phase Kasel proved that
the partition is not a solution; ρ = 2^{1/(2k+1)}, k ≥ 1, is Lopez's Theorem 7.2 and ρ > √3 his "run
colourings" result. The range 1 < ρ ≤ √3 with log_ρ 2 not an odd integer does not appear there, as far as we
know; the proof above is uniform.

## Generalised version (informal statements; precise hypotheses and proofs in NOTA_197.md §6.B) — (b)

* **Lemma (alternation).** If a₁<a₂<a₃<a₄ is an AP in S then a₁ ≺ a₂ ⟺ a₃ ≺ a₄.
* **Theorem 6.9.** The chain theorem remains true (with Z ≥ 16·8^D) when consecutive intervals of the chain,
  in arbitrary relative position, are linked through a third interval L of S via 4-term progressions
  (2v − t, 3v − 2t ∈ L, or 2t − v, 3t − 2v ∈ L, for all t, v in the two zones), and when the doubling window is
  replaced by any family Π of pairs (p, q), p ∈ J₁, q ∈ J_m, with q ≺ p known and all residue pairs mod 2^D
  occurring 16·4^D times.
* **Corollary 6.10.** In one class of a solution, with X early and containing all residues mod 2^D, and
  J₁,…,J_m a linked chain: (0) Y₀ ⊆ J₁ and 2Y₀ − X ⊆ J_m is impossible; (a) 3u − 2a ∈ J₁ and 2u − a ∈ J_m for all
  u ∈ Y₀, a ∈ X is impossible; (b) 2u − a ∈ S, 3u − 2a ∈ J₁, 4u − 2a − a' ∈ J_m for all u ∈ Y₀, a, a' ∈ X is
  impossible. Informally: within a class, y and 2y cannot lie in linked runs; if y, 2y, 3y are in the class,
  the runs of 2y and 3y cannot be linked; if y, 2y, 3y, 4y are, the runs of 3y and 4y cannot be linked.

## Computational sanity checks — (d)

None of these is part of the proofs; outputs are in `experiments/results/`.

* `chain_m1.py`: Theorem 3 at its stated constants (m = 1, D = 1, Z = 60): S = {1,2} ∪ [a, 2a+117] with 1, 2
  before [a, a+59] has no 3-AP-free order for a = 100, 200, 333 (SAT, CaDiCaL).
* `hole_test2.py`: [150,200) ∪ [200+g, 340] with the relations "2y − a before y" (a ∈ {0,1}) has no order for
  the tested holes g ≤ 60 and has one for the tested g ≥ 61 (61, 62, 65, 70, 80); at double scale: none for
  100, 120, 132, one for 133, 140.
* `geo_runs.py`: for ρ = 1.5, 1.3, 1.19, √2, 2^{1/3} neither class of the geometric colouring restricted to
  [1,n] (n between 400 and 720) has a 3-AP-free order with the elements ≤ 12 before those ≥ 40; for ρ = 2
  (n = 600) the same with ≤ 31 before ≥ 64 and with ≤ 63 before ≥ 128.
* `m23_test.py`, `m234_test.py`: the configurations of Corollary 6.10 with a hole.
* Independent reviewer scripts (other encodings / non-SAT checkers) are in `experiments/review_scratch*/`.

UNSAT results rest on solver agreement; no DRAT/LRAT certificates were produced.
