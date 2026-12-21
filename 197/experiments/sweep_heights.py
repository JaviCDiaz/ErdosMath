"""2-colourability for Peng-type keys (floor(a(v)+phi(v)), phi(v)), a(v) = (#cuts <= v)/q."""
import sys, bisect, time
from twocol import *
def make_key(cuts, q):
    def key(v):
        a_num = bisect.bisect_right(cuts, v)          # a = a_num/q
        ph = phi_int(v)                               # phi = ph / 2^BITS
        T = (a_num * (1 << BITS) + q * ph) // (q * (1 << BITS))
        return (T, ph)
    return key
if __name__ == "__main__":
    n = int(sys.argv[1])
    for q in (1, 2, 4, 8, 16):
        for K1 in (4, 8, 16, 32):
            for rho in (1.5, 2, 3, 4, 8):
                cuts = []; k = float(K1)
                while k <= n: cuts.append(int(k)); k *= rho
                key = make_key(cuts, q)
                lo, hi = first_unsat(lambda m: key, n)
                print(f"q={q:2d} K1={K1:2d} rho={rho}: largest 2-colourable n = {lo}" + ("" if hi else "  (>= nmax!)"), flush=True)
