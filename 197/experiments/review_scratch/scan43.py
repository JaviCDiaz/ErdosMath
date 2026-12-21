import sys, bisect
sys.path.insert(0, "..")
from twocol import positions, two_colour, phi_int, first_unsat
KMAX = int(sys.argv[1])
bad = []; devs = {}
for K1 in range(2, KMAX):
    for K2 in range(K1 + 1, KMAX + 1):
        cuts = [K1, K2]
        key = lambda v, cuts=cuts: (bisect.bisect_left(cuts, v), phi_int(v))
        n = 3 * K2 + 10
        pos, _ = positions(n, key)
        col, ne = two_colour(n, pos)
        if col is not None:
            # how far does it survive?
            lo, hi = first_unsat(lambda m: key, 40 * K2 + 400)
            bad.append((K1, K2, lo, hi))
        else:
            lo, hi = first_unsat(lambda m: key, n)
            devs[(K1, K2)] = lo - (3 * K2 - 2 * K1 + 6)
print("counterexamples to Conj 4.3 (2-colourable on [1,3K2+10]): (K1,K2,largest 2-col n found, first unsat or None)")
for b in bad: print("  ", b)
print("number of counterexamples:", len(bad), "of", (KMAX - 1) * (KMAX - 2) // 2)
import collections
c = collections.Counter(devs.values())
print("deviation n_max-(3K2-2K1+6) histogram among non-counterexamples:", sorted(c.items()))
big = [(k, d) for k, d in devs.items() if abs(d) > 7]
print("pairs with |dev|>7:", big[:60], len(big))
