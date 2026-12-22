"""Check formula (2.1):  k*cost <= tau <= k*cost + 2,  by brute force.  Also validates tau_sym against a literal
brute force over all point sets (tiny cases) and the 'minimal points' logic of finite_search."""
import sys, time, itertools
from finite_common import *

T0 = time.time()
kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
tot = {"nondeg": 0, "deg": 0}
viol_lower = {"nondeg": 0, "deg": 0}
viol_upper = {"nondeg": 0, "deg": 0}
offs = {"nondeg": {}, "deg": {}}
examples = []
lit = 0
worst = (0, None)
for k in range(1, kmax + 1):
    for n1 in range(0, 2 * k + 3):
        for n2 in range(0, 2 * k + 3):
            lo, hi = max(0, k - n2), min(k, n1)
            if lo > hi:
                continue
            rng = list(range(lo, hi + 1))
            for r in range(1, len(rng) + 1):
                for S in itertools.combinations(rng, r):
                    tv = tau_sym(n1, n2, k, S)
                    if n1 + n2 <= 10 and k <= 4:
                        assert tau_literal(n1, n2, k, set(S)) == tv, (n1, n2, k, S)
                        lit += 1
                    kc = kcost(n1, n2, k, S)
                    cls = "deg" if (S[0] == 0 or S[-1] == k) else "nondeg"
                    tot[cls] += 1
                    offs[cls][tv - kc] = offs[cls].get(tv - kc, 0) + 1
                    if tv < kc:
                        viol_lower[cls] += 1
                    if tv > kc + 2:
                        viol_upper[cls] += 1
                        if tv - kc > worst[0]:
                            worst = (tv - kc, (n1, n2, k, S, tv, kc))
                        if len(examples) < 5:
                            examples.append((n1, n2, k, S, tv, kc))
print("families checked", tot, "; literal brute-force cross-checks of tau:", lit)
print("violations of  k*cost <= tau :", viol_lower)
print("violations of  tau <= k*cost + 2 :", viol_upper)
print("distribution of tau - k*cost, non-degenerate (1 <= min S, max S <= k-1):", dict(sorted(offs["nondeg"].items())))
print("distribution of tau - k*cost, degenerate (0 in S or k in S):", dict(sorted(offs["deg"].items())))
print("examples (n1,n2,k,S,tau,k*cost):", examples)
print("largest tau - k*cost:", worst, " time %.0fs" % (time.time() - T0))
