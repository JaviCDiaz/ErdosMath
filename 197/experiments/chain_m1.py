"""Theorem 6.3 at its stated constants in the simplest case m = 1, D = 1, Z = 60:
S = {1,2} U [a, 2a+117], Y = [a, a+59], with 1 and 2 preceding every element of Y.  Expect: no 3-AP-free order."""
import time
from sat_fixed import solve_class
for a in (100, 200, 333):
    I = list(range(a, 2 * (a + 59))); Y = set(range(a, a + 60)); X = [1, 2]
    assert I[-1] == 2 * a + 117 and all(2 * y - x in set(I) for y in Y for x in X)
    look = lambda u, v: u in X and v in Y
    t = time.time(); r = solve_class(X + I, look)
    print(f"a={a}: |S|={len(I)+2} orderable={r is not None} {time.time()-t:.1f}s", flush=True)
r = solve_class([1, 2] + list(range(100, 318)), lambda u, v: False)
print("control without the early constraint: orderable =", r is not None)
