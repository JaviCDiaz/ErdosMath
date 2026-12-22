# ErdosMath

Work on open problems of Paul Erdős, one folder per problem number
(problem numbers as in the community database [teorth/erdosproblems](https://github.com/teorth/erdosproblems)).

| folder | problem | status of the work here |
|---|---|---|
| [197/](197/) | #197 — can ℕ be split into two sets, each listable with no monotone 3-term arithmetic progression? | **Partial results**: a gap-tolerant "chain theorem", progression links, and exclusion of several families of run colourings, with code. A full negative answer by other authors was announced in December 2026 (not verified here; see the update note in the folder) |
| [614/](614/) | #614 — minimum edges of a graph in which every k+2 vertices induce maximum degree ≥ k | **Partial results** (problem still open): exact f(n,k) for k+1 ≤ n ≤ k+2+⌊k/4⌋, failure of that formula for n ≥ 2k+1, computer verification up to n = 2k for k = 4, 5, orders of magnitude for k ∈ {2,3,4,5,8}, with code |
| [644/](644/) | #644 — if every 7 sets of a family of k-sets can be met by two points, is the transversal number at most (3/4 + o(1))k? | **Partial result** (problem still open): yes, with τ ≤ 3k/4 + 22, for "two-block profile families" (all k-sets whose intersection with a fixed block has an allowed size), a class containing the known extremal constructions; hand proof, with code and reviewer checks |

Everything here is unrefereed. The mathematics, code and write-ups were produced with an AI model
(Claude, Anthropic) in sessions directed by JaviDev, and reviewed adversarially by AI reviewer agents only;
no human mathematician has checked it. Each folder's README says exactly what is claimed, with which label
(rigorous / rigorous modulo a named theorem / computational only), and what is prior work.

Requirements for the code: `pip install -r requirements.txt` (Python 3; python-sat, numpy, scipy, ortools).
