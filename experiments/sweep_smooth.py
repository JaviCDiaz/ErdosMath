"""2-colourability for smooth keys K(v) = a(v) + phi(v) (no floor), a(v)=eps*log2(v) or step/q."""
import sys, math, bisect
from fractions import Fraction
from twocol import *
n = int(sys.argv[1])
def phi_frac(v): return phi_int(v) / float(1 << BITS)
for eps in (0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0):
    key = lambda v, eps=eps: (eps * math.log2(v) + phi_frac(v), phi_frac(v))
    lo, hi = first_unsat(lambda m: key, n)
    print(f"smooth eps={eps}: largest 2-colourable n = {lo}" + ("" if hi else "  (>= nmax!)"), flush=True)
