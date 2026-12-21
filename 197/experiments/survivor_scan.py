"""Sample log-periodic run patterns, keep those passing the chain-theorem condition (reach_scan.survives),
and SAT-test each (both classes orderable on [1,n] with elements <= E before elements >= F?)."""
import sys, random, bisect, time
from reach_scan import survives
from sat_fixed import solve_class
seed, target, n, E, F = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
random.seed(seed)
def sat_test(ws, phase=3.0):
    bs = [phase]; i = 0
    while 2.0 ** bs[-1] <= n + 1:
        bs.append(bs[-1] + ws[i % len(ws)]); i += 1
    pos = [2.0 ** t for t in bs]
    col = lambda v: (bisect.bisect_right(pos, v) - 1) % 2 if v >= pos[0] else 1
    look = lambda u, v: u <= E and v >= F
    out = []
    for c in (0, 1):
        S = [v for v in range(1, n + 1) if col(v) == c]
        r = solve_class(S, look)
        out.append(r is not None)
        if r is None: break
    return out
found = 0; tested = 0; tried = 0
while tested < target:
    k = random.choice([3, 5, 6, 7, 8, 9, 10]); tried += 1
    P = random.uniform(0.3, 3.0)
    cuts = sorted(random.uniform(0, P) for _ in range(k - 1))
    ws = [b - a for a, b in zip([0.0] + cuts, cuts + [P])]
    if min(ws) < 0.03: continue
    if not survives(ws): continue
    tested += 1
    r = sat_test(ws)
    if all(r) and len(r) == 2:
        found += 1
        print("PASS k=%d P=%.3f widths=%s" % (k, P, ",".join("%.4f" % w for w in ws)), flush=True)
print(f"sampled {tried}, chain-survivors tested {tested}, passing SAT (n={n},E={E},F={F}): {found}")
