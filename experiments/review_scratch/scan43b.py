import sys, bisect
sys.path.insert(0, "..")
from twocol import positions, two_colour, phi_int, first_unsat
KMAX = int(sys.argv[1])
rows = []
for K1 in range(2, KMAX):
    for K2 in range(2 * K1, KMAX + 1):
        cuts = [K1, K2]
        key = lambda v, cuts=cuts: (bisect.bisect_left(cuts, v), phi_int(v))
        lo, hi = first_unsat(lambda m: key, 6 * K2 + 100)
        rows.append((K1, K2, lo, hi, lo - (3 * K2 - 2 * K1 + 6) if hi else None))
surv = [r for r in rows if r[3] is None]
print("K2>=2K1 pairs:", len(rows), " never failing up to 6K2+100:", [(r[0], r[1]) for r in surv])
import collections
print("dev histogram (K2>=2K1):", sorted(collections.Counter(r[4] for r in rows if r[3]).items()))
print("|dev|>7:", [(r[0], r[1], r[2], r[4]) for r in rows if r[3] and abs(r[4]) > 7])
print("violating Conj 4.3 (n_max >= 3K2+10):", [(r[0], r[1], r[2], 3 * r[1] + 10) for r in rows if r[2] >= 3 * r[1] + 10])
