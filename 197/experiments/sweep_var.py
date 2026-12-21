"""Variants: T = floor(a + s1*phi), tie-break s2*phi, a=(#cuts<=v)/q."""
import sys, bisect
from twocol import *
def make_key(cuts, q, s1, s2):
    ONE = 1 << BITS
    def key(v):
        a_num = bisect.bisect_right(cuts, v); ph = phi_int(v)
        num = a_num * ONE + s1 * q * ph          # (a + s1*phi) * q * ONE
        T = num // (q * ONE)                     # floor (python floors negatives correctly)
        return (T, s2 * ph)
    return key
n = int(sys.argv[1])
for q in (2, 4, 8):
    for K1, rho in ((8, 2), (8, 3), (16, 2)):
        cuts = []; k = float(K1)
        while k <= n: cuts.append(int(k)); k *= rho
        for s1 in (1, -1):
            for s2 in (1, -1):
                key = make_key(cuts, q, s1, s2)
                lo, hi = first_unsat(lambda m: key, n)
                print(f"q={q} K1={K1} rho={rho} s1={s1:+d} s2={s2:+d}: largest 2-colourable n={lo}" + ("" if hi else " (>=nmax)"), flush=True)
