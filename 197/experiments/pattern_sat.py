"""SAT test of a log-periodic run pattern: widths (log2 units), colours alternating along the line.
For each class restricted to [1,n]: is there a 3-AP-free order with every element <= E before every element >= F?
usage: python pattern_sat.py n E F w1,w2,...  [phase]"""
import sys, time
from sat_fixed import solve_class, check_class
n, E, F = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
ws = [float(t) for t in sys.argv[4].split(",")]
phase = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
bs = [phase]; i = 0
while 2.0 ** bs[-1] <= n + 1:
    bs.append(bs[-1] + ws[i % len(ws)]); i += 1
import bisect
pos = [2.0 ** t for t in bs]
col = lambda v: (bisect.bisect_right(pos, v) - 1) % 2 if v >= pos[0] else 1
starts = sorted(set(min(v for v in range(1, n + 1) if bisect.bisect_right(pos, v) == k) for k in set(bisect.bisect_right(pos, v) for v in range(1, n + 1))))
print("run starts:", starts)
look = lambda u, v: u <= E and v >= F
res = []
for c in (0, 1):
    S = [v for v in range(1, n + 1) if col(v) == c]
    t = time.time(); r = solve_class(S, look)
    if r is not None: check_class(r, look)
    res.append(r is not None)
    print(f"  class {c}: |S|={len(S)} orderable={r is not None} {time.time()-t:.1f}s", flush=True)
print("BOTH ORDERABLE" if all(res) else "killed")
