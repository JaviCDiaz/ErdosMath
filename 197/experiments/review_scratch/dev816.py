import sys, bisect, collections
sys.path.insert(0, "..")
from twocol import phi_int, first_unsat
for K1 in (8, 16, 32):
    d = {}
    for K2 in range(2 * K1, 2 * K1 + 49):
        cuts = [K1, K2]
        key = lambda v, cuts=cuts: (bisect.bisect_left(cuts, v), phi_int(v))
        lo, hi = first_unsat(lambda m: key, 6 * K2 + 100)
        d[K2] = (lo - (3 * K2 - 2 * K1 + 6)) if hi else "never"
    print("K1 =", K1, "dev by K2:", d)
