"""Table: largest n for which the monotone-3-AP hypergraph of the order (stage(v), phi(v)) is 2-colourable.
stage(v) = number of cuts < v ; phi = bit reversal.  One cut and two cuts."""
import bisect
from twocol import *
def thr(cuts, nmax):
    key = lambda v: (bisect.bisect_left(cuts, v), phi_int(v))
    return first_unsat(lambda m: key, nmax)
print("cuts ; largest 2-colourable n ; first non-2-colourable n")
for cuts in ([32], [64], [1, 32], [1, 64],
             [2, 16], [2, 32], [2, 64], [2, 128], [2, 256],
             [3, 64], [4, 32], [4, 64], [8, 32], [8, 64], [16, 32], [16, 64], [16, 128], [32, 64], [32, 128], [32, 256],
             [5, 100], [7, 200], [10, 300], [30, 900]):
    lo, hi = thr(cuts, 4000)
    print(cuts, ";", lo, ";", hi if hi else ">4000", flush=True)
