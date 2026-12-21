"""Sanity check (not a proof) of Lopez's Theorem I for a range of M:
no 3-AP-free linear order of [M, 2M+6] has 2(M+j)-a before M+j for j=0..3, a=0,1.
Also reports the largest length for which the analogous statement fails ([M, 2M+5])."""
import sys
from sat_fixed import solve_class, check_class
lo, hi = int(sys.argv[1]), int(sys.argv[2])
bad = []
for M in range(lo, hi + 1):
    forced = {(2 * (M + j) - a, M + j) for j in range(4) for a in (0, 1)}
    look = lambda u, v: (u, v) in forced
    r6 = solve_class(range(M, 2 * M + 7), look)
    r5 = solve_class(range(M, 2 * M + 6), look)
    if r5: check_class(r5, look)
    print(f"M={M}: [M,2M+6] orderable={r6 is not None}   [M,2M+5] orderable={r5 is not None}", flush=True)
    if r6 is not None: bad.append(M)
print("M with a valid order of [M,2M+6]:", bad)
