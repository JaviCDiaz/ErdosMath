"""Scan block sizes for profile_search.  usage: python scan.py g b lo hi [target]   (u_j in {lo..hi}/g, nondecreasing)"""
import sys, itertools, time
from fractions import Fraction as Fr
from profile_search import search, tau
g, b, lo, hi = map(int, sys.argv[1:5])
target = Fr(sys.argv[5]) if len(sys.argv) > 5 else Fr(3, 4)
t0 = time.time(); res = {}; cands = []
for us in itertools.combinations_with_replacement(range(lo, hi + 1), b):
    u = [Fr(x, g) for x in us]
    if sum(u) <= Fr(7, 4):       # n <= 7k/4: tau <= n - k + 1 <= 3k/4 + 1 trivially
        continue
    st, it, P = search(g, target, u, verbose=False)
    res[st] = res.get(st, 0) + 1
    print(us, st, "iters", it, "t=%.0fs" % (time.time() - t0), flush=True)
    if st != "INFEASIBLE":
        cands.append((us, st, P, str(tau(P, g, u)) if P else None))
        print("  !!", us, st, P, cands[-1][3], flush=True)
import profile_search
print("g", g, "b", b, "u in [%d,%d]/%d" % (lo, hi, g), "target", target, "results", res, "general checks", profile_search.stats, "time %.0fs" % (time.time() - t0))
