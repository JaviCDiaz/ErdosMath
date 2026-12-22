# Erdős problem #614 — partial results: exact values of f(n,k) near the diagonal

**Status: partial results. Problem #614 is still open; nothing here settles it. Published 2026-12-22; unrefereed.**

Problem #614 (Erdős; Faudree–Rousseau–Schelp, *Problems in graph theory from Memphis*, 1996): let f(n,k) be the
minimum number of edges of a graph on n vertices in which every set of k+2 vertices induces a subgraph of
maximum degree at least k. Determine f(n,k).

## What is here

| file | content |
|---|---|
| [NOTA_614.md](NOTA_614.md) | Full note (Spanish): statements, proofs, tables, review history |
| [RESEARCH.md](RESEARCH.md) | Lab notebook (Spanish): what was tried, what failed, next steps |
| `experiments/` | Code (Python + OR-Tools CP-SAT + networkx) and saved outputs |

## Results, with honest labels

(r) = rigorous, complete proof in the note; (k) = follows from cited published theorems; (c) = computational only.

- (r) **Reduction.** f(n,k) = C(n,2) − ex(n, 𝓕_{k+2}), where 𝓕_m is the family of graphs on exactly m vertices
  with minimum degree ≥ 2 (complement argument; already used implicitly in OEIS A400809/A400627 for k = 2, 3).
- (r) **Theorem A.** For k ≥ 4 and k+1 ≤ n ≤ k+2+⌊k/4⌋: f(n,k) = C(n,2) − C(k+1,2) − (n−k−1).
- (r) **Proposition B.** For k ≥ 3, n ≥ k+1: f(n,k) ≤ C(n,2) − C(k+1,2) − (n−k−1) − ⌊(n−k−1)/k⌋, so the formula
  of Theorem A fails for every n ≥ 2k+1.
- (c) **Result C.** The formula of Theorem A holds on the whole window k+1 ≤ n ≤ 2k for k = 4, 5 (CP-SAT
  infeasibility certificates), and for k = 6 up to n = 11.
- (k) **Theorem D.** For fixed k, C(n,2) − f(n,k) = Θ(n^{3/2}) for k ∈ {2,3,5}, Θ(n^{4/3}) for k = 4,
  Θ(n^{6/5}) for k = 8; for k = 3 the constant lies in [1/2, 1/√2].
- (r) **Lemma 3.3.** Reduces Conjecture W to cores with at least k+1 vertices of degree ≥ 3.
- Conjectures: the formula holds on the whole window n ≤ 2k for every k ≥ 4 (Conjecture W);
  C(n,2) − f(n,3) ~ n^{3/2}/2 (Conjecture D3).

Everything here is unrefereed and was produced with an AI model (Claude, Anthropic) in a session directed by
JaviDev; see the root README.
