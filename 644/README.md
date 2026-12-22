# Erdős problem #644 — partial result: two-block profile families obey the 3k/4 bound

**Status: partial result on a restricted class of families. Problem #644 is still open; nothing here settles it.**

Problem #644 (Erdős, Fon-Der-Flaass, Kostochka, Tuza): let `f(k,r)` be the largest transversal number `τ` of a
family of `k`-sets in which every `r` members can be met by two points. Is `f(k,7) = (1 + o(1))·3k/4`?
Does `f(k,r) = (1 + o(1))·c_r·k` hold for every `r ≥ 3`? As far as we know the published bounds are
`3k/4 + O(1) ≤ f(k,7) ≤ ⌈7k/8⌉` (Fon-Der-Flaass, Kostochka, Woodall 1999); several unrefereed drafts of
December 2026 claim upper bounds down to about `0.84k`.

## What is here

| file | content |
|---|---|
| [TWO_BLOCK_THEOREM.md](TWO_BLOCK_THEOREM.md) | The result, with complete proof, relation to other work and what was checked (English) |
| [RESEARCH.md](RESEARCH.md) | Lab notebook (Spanish): state of the art as we found it, what was tried, what failed, review log, next steps |
| `experiments/` | All code (Python: scipy/HiGHS, OR-tools) and the reviewer's own scripts and logs |

## Results, with honest labels

1. **Theorem 1 — rigorous (hand proof, checked as described below).** Let `V = V₁ ⊔ V₂` and let `F` be the
   family of all `k`-subsets `A` with `|A ∩ V₁| ∈ S`, for an arbitrary nonempty `S ⊆ {0,…,k}` ("two-block profile
   family"). If every seven members of `F` can be met by two points, then `τ(F) ≤ 3k/4 + 22`.
   The class contains the complete families (all `k`-subsets of an `n`-set) and the parity family of
   Fon-Der-Flaass, Kostochka and Woodall, which give the best lower bounds known to us. Within the class the
   answer to Erdős's question for `r = 7` is therefore yes; `3/4` is attained (Proposition 4, classical).
2. **How the proof goes.** If `τ > 3k/4 + 22`, seven members with no 2-point transversal are built from at most
   two "profiles" of the family: one profile in a middle interval (seven copies arranged along the Fano plane),
   or the two profiles next to that interval. If one of them occupies at most 2/3 of each block, three copies of
   it go on a Fano line; if both occupy more than 2/3 of their heavy block (this needs more than `9k/4` points),
   no Fano-type configuration on these two profiles exists and a different, explicit configuration `𝒟*` is used.
3. **Computational evidence beyond the theorem — computational only.** In the asymptotic model, on coarse grids:
   every two-block family on the grids of step 1/12 and 1/16, and every three-block family on the grid of step
   1/8 with blocks of size at most `9k/8`, whose cost exceeds `3/4` contains seven members with no 2-point
   transversal (exact integer certificates for the grids 1/12 and 1/8; the three-block scan was not reviewed).
   For three or more blocks the two-profile arguments of the theorem are not enough (grid computations, not
   reviewed); that case is open.

What is **not** proved: anything about families outside this class, about profile families with three or more
blocks in general, or about the constant (the largest value of `τ − 3k/4` found by exhaustive search for
`k ≤ 12` is 1.25).

## Prior and parallel work (please read before citing anything here as new)

* The draft `reports/PAPER.tex` of `github.com/cartiyoungercousin/erdos644` lists, **without proof** and under
  "results not independently verified", a "Theorem C2": two-block families with `3k/2 ≤ n < 9k/4` and
  `τ ≥ 3k/4 + 3` are not (7,2). That is the same class restricted to `n < 9k/4`, with a better constant.
  What is added here is a written proof and the range `n ≥ 9k/4`, where Fano-type configurations do not suffice.
  The same project reports exact computer searches of two-block families for small `k`.
* We compared only with that draft and with the READMEs of the other December 2026 repositories on this problem
  that we found. We have not searched the literature beyond that, and none of those drafts was verified by us.

## How this was produced, and what was checked

* The mathematics, code and write-up were produced by an AI model (Claude Fable 5.2, Anthropic, running in
  Claude Code) in a session directed by JaviDev (GitHub: JaviCDiaz) on 2026-12-22.
* Review: independent AI reviewer agents (same model family), given the text without the author's verdict.
  One reviewed the model and the search code (`experiments/review_model/`); another refereed the theorem in two
  rounds (`experiments/review_theorem_r1/`, `review_theorem_r2/`), re-deriving every inequality and testing the
  statements with its own code. **Round 1 found a real gap** (the formula for `τ` was wrong for families having
  members inside one block, including complete families, so the first proof of Theorem 1 did not cover them); it
  was repaired, the constant went from 62 to 22, and round 2 found no error. Section 7 of the note lists the
  checks in detail.
* **No human mathematician has checked any of this.** Treat every statement as unrefereed.

## Reproducing

```
pip install numpy scipy ortools
cd experiments
python two_block_proof.py 60000       # proof of Theorem 2 run as an algorithm, exact rational checks
python two_block_finite.py 6000       # formula (2.1) vs brute force; proof of Theorem 1 followed literally
python exact_verify.py                # self-test of the exact certificate checker
python scan.py 12 2 4 24              # two blocks, grid 1/12: every family of cost > 3/4 has a bad seven (~5 min)
python scan.py 8 3 3 9                # three blocks, grid 1/8 (~70 min; saved output: scan_b3_g8.log)
python lemma_cover.py 12 3 4 18       # three blocks: which families escape the two- and three-profile lemmas
```

The scripts in `experiments/review_*/` are the reviewers' own (some take command-line arguments); their `log_*`
files record the runs quoted in the note.
