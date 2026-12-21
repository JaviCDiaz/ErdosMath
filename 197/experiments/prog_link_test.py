"""Reduced-scale check of Theorem 6.13 (chain with a progression link of order s = 3).
S = X u J1 u J2 u M u L, with X = {1,2,3,4} listed before Y (window from J1 to J2: 2Y - X inside J2).
For t in U (top of J1) and v in V (bottom of J2) the progression t, v, x2, x3, x4 has x2 in M and x3, x4 in L:
a progression link of order 3 between J1 and J2.  The script first lists, for every pair of runs, the orders s
(|s| <= 8) of the point-wise progression links present, to make sure that J1 is joined to the rest only through
that link.  Result at scale 1, ylen 4: no order with the link; an order when M is removed (progression broken)
or without the window (X not forced early).  CAVEAT: the control 'cutL' (L cut so that x4 is outside S, hence no
order-3 link) has no order either, so some mechanism not covered by Lemma 6.12 acts at this scale and this test
does not isolate the order-3 link.
The window Y is kept short (ylen) so that no configuration of Corollary 6.10(a) (3u - 2a in S) is present.
usage: python prog_link_test.py scale ylen [variant]     variant in full | noM | cutL | noX"""
import sys, collections
from sat_fixed import solve_class, check_class
c = int(sys.argv[1]); ylen = int(sys.argv[2]); variant = sys.argv[3] if len(sys.argv) > 3 else "full"
X = [1, 2, 3, 4]
J1 = range(100 * c, 140 * c); Y = range(100 * c, 100 * c + ylen)
J2 = range(196 * c, 238 * c)
U = range(136 * c, 140 * c); V = range(196 * c, 200 * c)
x = lambda k: [t + k * (v - t) for t in U for v in V]
M = range(min(x(2)), max(x(2)) + 1)
L = range(min(x(3)), max(x(4)) + 1)
if variant == "noM": M = range(0)
if variant == "cutL": L = range(min(x(3)), max(x(3)) + 1)
runs = [r for r in (J1, J2, M, L) if len(r)]
S = sorted(set(X) | set(v for r in runs for v in r)); Sset = set(S)
assert all(2 * y - a in J2 for y in Y for a in X)
print("   elements 3u-2a in S:", sum(3 * u - 2 * a in Sset for u in Y for a in X))
run_of = {v: i for i, r in enumerate(runs) for v in r}
links = collections.defaultdict(collections.Counter)
for i, I in enumerate(runs):
    for j in range(i + 1, len(runs)):
        for t in I:
            for v in runs[j]:
                d = v - t
                for sgn in (1, -1):
                    prev = v if sgn == 1 else t
                    for step in range(1, 9):
                        nx = prev + sgn * d
                        if nx not in run_of: break
                        if run_of[nx] == run_of[prev]:
                            links[(i, j)][sgn * step] += 1; break
                        prev = nx
names = ["J1", "J2", "M", "L"] if len(M) else ["J1", "J2", "L"]
print(f"scale {c} variant {variant}: runs", [(names[i], r[0], r[-1]) for i, r in enumerate(runs)])
for (i, j), cnt in sorted(links.items()):
    print(f"   links {names[i]}-{names[j]}: pairs by order s:", dict(sorted(cnt.items())))
look = (lambda u, v: False) if variant == "noX" else (lambda u, v: u in X and v in Y)
r = solve_class(S, look)
if r is not None: check_class(r, look)
print("   |S| =", len(S), "orderable =", r is not None, flush=True)
