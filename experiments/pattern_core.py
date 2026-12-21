import sys, bisect
from core import core_class
n, E, F = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
ws = [float(t) for t in sys.argv[4].split(",")]; phase = float(sys.argv[5]); cls = int(sys.argv[6])
bs = [phase]; i = 0
while 2.0 ** bs[-1] <= n + 1:
    bs.append(bs[-1] + ws[i % len(ws)]); i += 1
pos = [2.0 ** t for t in bs]
col = lambda v: (bisect.bisect_right(pos, v) - 1) % 2 if v >= pos[0] else 1
S = [v for v in range(1, n + 1) if col(v) == cls]
runs = []; 
for v in S:
    if runs and runs[-1][1] == v - 1: runs[-1][1] = v
    else: runs.append([v, v])
print("class", cls, "runs:", [tuple(r) for r in runs])
look = lambda u, v: u <= E and v >= F
lk, ap = core_class(S, look)
els = sorted(set(v for t in ap for v in t[1:]) | set(v for t in lk for v in t[1:]))
print("core: forced pairs", len(lk), "APs", len(ap), "elements", len(els))
print("forced:", [(t[1], t[2]) for t in lk])
print("elements:", els)
import collections
byrun = collections.Counter()
for v in els:
    for r in runs:
        if r[0] <= v <= r[1]: byrun[tuple(r)] += 1
print("elements per run:", sorted(byrun.items()))
