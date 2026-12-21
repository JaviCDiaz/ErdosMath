"""Systematic scan of the two-cut stage+phi order: for 2 <= K1 < K2 <= KMAX, the largest n <= 6*K2+100
for which the monotone-3-AP hypergraph on [1,n] is 2-colourable ('inf' = still 2-colourable at the bound)."""
import sys, bisect
from twocol import *
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40
rows = []
for K2 in range(3, KMAX + 1):
    for K1 in range(2, K2):
        cuts = [K1, K2]
        key = lambda v, cuts=cuts: (bisect.bisect_left(cuts, v), phi_int(v))
        lo, hi = first_unsat(lambda m: key, 6 * K2 + 100)
        rows.append((K1, K2, lo if hi else None))
        print(K1, K2, lo if hi else "inf", "" if not hi else lo - (3 * K2 - 2 * K1 + 6), flush=True)
fin = [r for r in rows if r[2] is not None]
print("# pairs:", len(rows), "never failing within bound:", len(rows) - len(fin))
reg = [r for r in fin if r[1] >= 2 * r[0]]
dev = lambda r: r[2] - (3 * r[1] - 2 * r[0] + 6)
print("# K2>=2K1 failing pairs:", len(reg), "with |dev|<=7:", sum(abs(dev(r)) <= 7 for r in reg), "dev range:", min(map(dev, reg)), max(map(dev, reg)))
print("# all failing pairs: dev range", min(map(dev, fin)), max(map(dev, fin)))
print("# pairs with n_max > 3*K2+10 or never failing:", sum(1 for r in rows if r[2] is None or r[2] > 3 * r[1] + 10))
