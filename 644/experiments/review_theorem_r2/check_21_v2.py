"""Round 2: new (2.1)  k*cost + 1 <= tau <= k*cost + 2 with the conditional cost; brute force."""
import sys, itertools, time
from fractions import Fraction as Fr
from finite_common import tau_sym, tau_literal
from construct_v2 import cost
kmax = int(sys.argv[1]); T0 = time.time()
tot = 0; viol = []; offs = {}; lit = 0; deg = 0; zero = 0
for k in range(1, kmax + 1):
    for n1 in range(0, 2 * k + 3):
        for n2 in range(0, 2 * k + 3):
            vals = [a for a in range(k + 1) if a <= n1 and k - a <= n2]
            for r in range(1, len(vals) + 1):
                for S in itertools.combinations(vals, r):
                    tv = tau_sym(n1, n2, k, S)
                    if n1 + n2 <= 10 and k <= 4:
                        assert tau_literal(n1, n2, k, set(S)) == tv; lit += 1
                    kc = k * cost(Fr(n1, k), Fr(n2, k), [Fr(a, k) for a in S])
                    assert kc.denominator == 1
                    tot += 1; deg += (S[0] == 0 or S[-1] == k); zero += (n1 == 0 or n2 == 0)
                    offs[tv - int(kc)] = offs.get(tv - int(kc), 0) + 1
                    if not (kc + 1 <= tv <= kc + 2): viol.append((n1, n2, k, S, tv, kc))
print("k<=%d: families %d (0 or k in S: %d; some n_j = 0: %d), literal tau cross-checks %d, tau - k*cost distribution %s, violations of (2.1): %d %s, %.0fs"
      % (kmax, tot, deg, zero, lit, dict(sorted(offs.items())), len(viol), viol[:3], time.time() - T0))
