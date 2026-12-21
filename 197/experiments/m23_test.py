"""Sanity check of the '1-2-3 configuration' (anchored chain theorem):
S = X U Y0 U J2 U J3 with X early (precedes everything else), Y0 around u, J2 containing 2u-a, J3 containing 3u-2a.
If J2 and J3 are linked (hole shorter than one of them) no 3-AP-free order should exist; with a long hole it may.
usage: python m23_test.py u0 ylen  b2  a3   (J2 = [2*u0-8, b2], J3 = [a3, 3*(u0+ylen)])"""
import sys, time
from sat_fixed import solve_class, check_class
u0, ylen, b2, a3 = (int(t) for t in sys.argv[1:5])
X = [1, 2, 3, 4]
Y0 = list(range(u0, u0 + ylen))
J2 = list(range(2 * u0 - 8, b2 + 1)); J3 = list(range(a3, 3 * (u0 + ylen) + 1))
S = X + Y0 + J2 + J3
assert max(Y0) < min(J2) and max(J2) < min(J3)
Sset = set(S)
ok2 = all(2 * u - a in set(J2) for u in Y0 for a in X); ok3 = all(3 * u - 2 * a in set(J3) for u in Y0 for a in X)
look = lambda p, q: p in X and q not in X
t = time.time(); r = solve_class(S, look)
if r is not None: check_class(r, look)
print(f"Y0=[{u0},{u0+ylen-1}] J2=[{J2[0]},{J2[-1]}] (len {len(J2)}) J3=[{J3[0]},{J3[-1]}] (len {len(J3)}) hole={J3[0]-J2[-1]-1} 2u-a in J2: {ok2}, 3u-2a in J3: {ok3}: orderable={r is not None} {time.time()-t:.1f}s", flush=True)
