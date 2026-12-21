# Erdős problem #197 — partial results: a gap-tolerant "chain theorem"

**Status: partial results. Problem #197 is still open; nothing here settles it.**

Problem #197 (Erdős–Graham; Davis–Entringer–Graham–Simmons 1977): can ℕ be partitioned into two sets, each of
which can be listed (as a sequence of order type ω) with no monotone 3-term arithmetic progression?

## What is here

| file | content |
|---|---|
| [CHAIN_THEOREM.md](CHAIN_THEOREM.md) | English write-up of the main new result with proof |
| [NOTA_197.md](NOTA_197.md) | Full note (Spanish): all results, proofs, tables, review history |
| [RESEARCH.md](RESEARCH.md) | Lab notebook (Spanish): what was tried, what failed, next steps |
| `experiments/` | All code (Python + python-sat) and saved outputs (`experiments/results/`) |

## Results, with honest labels

(b) = rigorous modulo one named published theorem; (d) = computational only.

1. **Chain theorem (Theorem 6.3) — (b)**, modulo Sharma, *Electron. J. Combin.* 16 (2009) #R63, Cor. 2.7.2.
   A class of a solution cannot contain a chain of intervals I¹ < … < I^m in which every gap is shorter (with
   an explicit margin) than one of its two neighbours and which carries a "doubling window" from I¹ to I^m
   (a stretch Y ⊆ I¹ with 2y − x ∈ I^m for early elements x). This is a hole-tolerant version of the known
   interval gadget.
2. **Corollary 6.4 — (b).** For every ρ > 1 and every phase θ, neither class of the colouring of n by the
   parity of ⌊log_ρ n − θ⌋ (alternately coloured geometric runs; includes the dyadic partition with any phase)
   has a list avoiding monotone 3-APs. So no such colouring is a solution. (For ρ ≥ 2 this already follows
   from Lopez's Corollary I; the range 1 < ρ ≤ √3 with log_ρ 2 not an odd integer is, as far as we know, new.)
3. **Generalised chain theorem (Theorem 6.9) and Corollary 6.10 — (b).** Links through 4-term progressions
   and arbitrary "inversion families"; three forbidden configurations for run colourings (y–2y, y–2y–3y,
   y–2y–3y–4y with the relevant runs linked).
4. **Progression links (Lemmas 6.11–6.12, Theorem 6.13, Corollaries 6.14, 6.17) — (b).** The relative order
   of two consecutive terms alternates along every arithmetic progression contained in a class. Informally, for
   runs long compared with the constants of the theorems (precise statements: the definition before Lemma
   6.12, Corollaries 6.14 and 6.17): two intervals are linked as soon as the progressions starting in two of
   their sub-intervals stay in the class and have two consecutive terms inside one interval (the links of
   Theorems 6.3 and 6.9 are the orders ±1 and ±2); if y, 2y, …, (n+1)y lie in the class, the runs of ny and
   (n+1)y cannot be linked ("windows of order n"); and the run of 2y cannot be linked to a run containing
   points 4y − t, t in the run of y ("second-order inversions").
5. **Doubling-invariant run structures (Corollaries 6.15–6.16) — (b).** For colourings by runs of length → ∞
   whose boundaries satisfy 2a_j − 1 ≤ a_{j+k} ≤ 2a_j: no solution with k ≤ 3; in particular **no pattern with
   one, two or three arcs per octave is a solution, whatever the cut points**. (k = 1 already follows from
   earlier results; we have not checked whether k = 2, 3 follow from the gadgets in Lopez's draft.) For
   k = 4, 5, 7 a solution would need adjacent runs of almost equal length at arbitrarily large scales.
6. **Compactness characterisation (Theorem 2.4) — rigorous, elementary.** A solution exists iff for some lag
   function f all finite systems M_f(n) are satisfiable.
7. **Bounded-lag thresholds — (d).** With free colourings and "u before v whenever v > c·u", the largest
   satisfiable n is 8, 9, 17, 17, 34, 51, 84, 134, 207 for c = 1, 9/8, 5/4, 4/3, 3/2, 5/3, 2, 5/2, 3. Satisfiable
   cases have verified witnesses; unsatisfiable cases rest on exhaustive search (c ≤ 3/2) or solver agreement
   (no DRAT/LRAT certificates). Non-existence of solutions with lag ratio ≤ 3 is not new (Lopez, Theorem B);
   the threshold values are, as far as we know.
8. **Orders of "stage + bit reversal" type — (d).** Data showing that, used as a common key for both classes,
   they stop admitting a 2-colouring early (tables in the note). No general statement is claimed.
9. **Heuristic exploration — (d).** In the macroscopic limit (runs as real intervals, without the margins of
   the theorems, links found by sampling), of 4000 random log-periodic run patterns 3967 contain one of the
   three configurations of item 3, 3999 contain a configuration of items 3–4 without second-order inversions,
   and all 4000 with them. This is evidence, not a proof that such patterns are excluded.

What is **not** proved: that no run colouring is a solution (thin "boundary" families remain), and nothing at
all about diffuse colourings without long runs, which remain the core obstacle.

## Prior work this builds on (please read before citing anything here as new)

Davis–Entringer–Graham–Simmons (1977); Sharma (2009); Kasel, arXiv:2609.02939; Geneson, arXiv:2608.12604;
Lopez, draft at github.com/Alex-lop/erdos-195-197-paper; Peng, preprint hexagonmath.org work 2612.00104v1.
The drafts of Kasel, Lopez and Peng are unrefereed and were **not** verified here; section 1 of the note says
exactly what is taken from where. In particular: lag ratio ≤ 3 (Lopez), common cuts (Lopez), dyadic partition
(Kasel), and several interval gadgets (Lopez) are prior results.

## How this was produced, and what was checked

* The mathematics, code and write-up were produced by an AI model (Claude Fable 5.2, Anthropic, running in
  Claude Code) in sessions directed by JaviDev (GitHub: JaviCDiaz) on 2026-12-21.
* Review: three independent AI reviewer agents (same model family), each on one part of the note (§1–5; §6
  up to 6.B; 6.C–6.D), refereed it adversarially over several rounds. Between them they re-derived the proofs,
  checked Sharma's statement in the original paper, re-ran the experiments with their own encodings and
  non-SAT checkers (`experiments/review_scratch*/`), and found and forced the correction of several errors in
  earlier drafts (listed in section 9 of the note). The final rounds ended with no open objections.
* **No human mathematician has checked any of this.** Treat every statement as unrefereed.

## Reproducing

```
pip install python-sat numpy
cd experiments
python chain_m1.py                      # Theorem 6.3 at its stated constants (m = 1)
python hole_test2.py 150 200 60 340     # hole-tolerance threshold
python geo_runs.py 1.3 500 12 40        # Corollary 6.4 sanity check
python table1.py                        # bounded-lag thresholds, c <= 5/2
python verify_encoding2.py              # SAT encoding vs independent exhaustive search
```

Section 8 of the note maps every table and claim to a script and a saved output file.
