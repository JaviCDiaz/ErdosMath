"""Sanity check of the '1-2-3-4 configuration': S = X U Y0 U J2 U J3 U J4, X early.
J2 contains 2u-a, J3 contains 3u-2a, J4 contains 4u-2a-a' (u in Y0; a,a' in X).
usage: python m234_test.py u0 ylen  a2 b2  a3 b3  a4 b4"""
import sys, time
from sat_fixed import solve_class, check_class
u0, ylen, a2, b2, a3, b3, a4, b4 = (int(t) for t in sys.argv[1:9])
X = [1, 2, 3, 4]; Y0 = list(range(u0, u0 + ylen))
J2 = list(range(a2, b2 + 1)); J3 = list(range(a3, b3 + 1)); J4 = list(range(a4, b4 + 1))
S = X + Y0 + J2 + J3 + J4
ok2 = all(2 * u - a in set(J2) for u in Y0 for a in X)
ok3 = all(3 * u - 2 * a in set(J3) for u in Y0 for a in X)
ok4 = all(4 * u - 2 * a - a1 in set(J4) for u in Y0 for a in X for a1 in X)
look = lambda p, q: p in X and q not in X
t = time.time(); r = solve_class(S, look)
if r is not None: check_class(r, look)
print(f"Y0=[{u0},{u0+ylen-1}] J2=[{a2},{b2}] J3=[{a3},{b3}] J4=[{a4},{b4}] holes=({a3-b2-1},{a4-b3-1}) contains: {ok2},{ok3},{ok4}: orderable={r is not None} {time.time()-t:.1f}s", flush=True)
