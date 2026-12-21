import sys
sys.path.insert(0, ".")
from sat_ratio import build
for cn, cd in ((1,1),(17,16),(9,8),(8,7),(7,6),(6,5),(5,4),(4,3),(7,5),(3,2),(8,5),(5,3),(7,4),(9,5)):
    n = 3
    while True:
        S, a, o = build(n, cn, cd); r = S.solve(); S.delete()
        if not r: break
        n += 1
    print(f"c={cn}/{cd}: N={n-1}, first UNSAT {n}", flush=True)
