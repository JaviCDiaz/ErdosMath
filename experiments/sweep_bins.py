"""key = (pi(bin(v)), phi(v)), bin = floor(log_rho(v/v0)); pi reverses consecutive blocks of k bins (sawtooth)."""
import sys, math
from twocol import *
n = int(sys.argv[1])
def make_key(rho, k, v0=1.0, shift=0):
    def key(v):
        b = int(math.floor(math.log(v / v0) / math.log(rho) + 1e-12)) + shift
        blk, r = divmod(b, k)
        return (blk * k + (k - 1 - r), phi_int(v))
    return key
for rho in (2.0, 2 ** 0.5, 3.0, 4.0, 1.5):
    for k in (1, 2, 3, 4, 6):
        for shift in (0, 1):
            key = make_key(rho, k, 1.0, shift)
            lo, hi = first_unsat(lambda m: key, n)
            print(f"rho={rho:.3f} k={k} shift={shift}: largest 2-colourable n={lo}" + ("" if hi else " (>=nmax)"), flush=True)
