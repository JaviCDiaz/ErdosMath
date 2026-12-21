"""Referee round 2: look inside the S2 criterion of config_scan3.py.
(a) the pattern excluded only by S2: which (y, t, runs) trigger it; is t < 2y there; is it robust to the margin?
(b) over the 4000 patterns: is S2 ever triggered ONLY by sample points with t >= 2y (a case the statement of
    Cor. 6.17 excludes)?  -> re-run S2 with the extra requirement t < 2y and compare counts."""
import sys, os, bisect
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import config_scan3 as cs
def s2(widths, SMAX=6, grid=3000, T=25, need_t_lt_2y=True, marg=0.002, verbose=False):
    pos = cs.boundaries(widths)
    inside, find = cs.components(pos, SMAX, 11, marg)
    span = 2.0 ** (2 * sum(widths)); hits = []
    for k in range(grid):
        y = 64.0 * span ** (k / grid); r = inside(y)
        if r is None: continue
        q = inside(2 * y)
        if q is None or q % 2 != r % 2: continue
        a, b = pos[r], pos[r + 1]
        for i in range(T):
            t = a + (b - a) * (i + 0.5) / T
            if need_t_lt_2y and t >= 2 * y: continue
            mu = 4 * y - t
            if mu >= pos[-2]: continue
            w = inside(mu)
            if w is not None and w % 2 == r % 2 and find(w) == find(q):
                hits.append((y, t, r, q, w))
                if not verbose: return hits
    return hits
ws = [0.1355, 0.1951, 0.2060]
for marg in (0.002, 0.01, 0.03):
    h = s2(ws, verbose=True, marg=marg)
    print(f"survivor pattern, margin {marg}: S2 sample hits {len(h)}", "" if not h else
          f"e.g. y={h[0][0]:.2f} t={h[0][1]:.2f} run(y)={h[0][2]} run(2y)={h[0][3]} run(4y-t)={h[0][4]}; distinct (run(2y),run(mu)) pairs: {sorted(set((x[3]-x[2], x[4]-x[2]) for x in h))}")
n = both = strict = 0
for line in open(os.path.join(os.path.dirname(__file__), "..", "results", "random_patterns.txt")):
    if not line.startswith("k="): continue
    w = [float(t) for t in line.split("widths=")[1].split(",")]
    n += 1
    a = bool(s2(w, need_t_lt_2y=False)); b = bool(s2(w, need_t_lt_2y=True))
    both += a; strict += b
print(f"patterns {n}: S2 as in config_scan3 (no test of t < 2y): {both};  S2 with t < 2y required: {strict}")
