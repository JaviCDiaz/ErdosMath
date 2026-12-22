"""(c) Build the seven actual sets from the masses of Step 1, Case F1 and Case C (pattern D*) for integer
parameters and test literally: membership in F, and every pair of points (x <= y) misses some set."""
import sys, time
from fractions import Fraction as Fr
from finite_common import *
from note_construct import construct, verify31, COMPL, L0, TRI, DSTAR, DF
from common import cost, FULL

def realise(n1, n2, k, S, want_case):
    u1, u2 = Fr(n1, k), Fr(n2, k)
    X = [Fr(a, k) for a in S]
    case, prof, m1, m2 = construct(u1, u2, X)
    assert case == want_case, case
    verify31(u1, u2, X, prof, m1, m2)
    d1 = {D: v * k for D, v in m1.items() if v > 0}
    d2 = {D: v * k for D, v in m2.items() if v > 0}
    assert all(v.denominator == 1 for v in list(d1.values()) + list(d2.values())), "masses not integral"
    d1 = {D: int(v) for D, v in d1.items()}; d2 = {D: int(v) for D, v in d2.items()}
    a = [int(x * k) for x in prof]
    # points with their types
    pts = []
    for D, c in d1.items():
        pts += [(0, D)] * c
    assert len(pts) <= n1
    pts += [(0, 0)] * (n1 - len(pts))
    q = []
    for D, c in d2.items():
        q += [(1, D)] * c
    assert len(q) <= n2
    q += [(1, 0)] * (n2 - len(q))
    pts += q
    A = []
    for i in range(7):
        c1 = [x for x, (b, D) in enumerate(pts) if b == 0 and D >> i & 1]
        c2 = [x for x, (b, D) in enumerate(pts) if b == 1 and D >> i & 1]
        assert len(c1) >= a[i] and len(c2) >= k - a[i]
        A.append(set(c1[:a[i]]) | set(c2[:k - a[i]]))          # "types may shrink"
    ok = literal_bad(n1, n2, k, set(S), A)
    union = len(set().union(*A))
    types = {D for D in list(d1) + list(d2)}
    return case, a, ok, union, types, tau_sym(n1, n2, k, S)

def search(want, kmax=400):
    """smallest k for which some instance of the wanted case has integral masses (X = two profiles)."""
    for k in range(4, kmax + 1):
        for n1 in range(3 * k // 4, 7 * k // 4 + 1):
            for n2 in range(3 * k // 4, 7 * k // 4 + 1):
                u1, u2 = Fr(n1, k), Fr(n2, k)
                if u1 + u2 <= Fr(7, 4): continue
                for aL in range(0, k):
                    if not (7 * (k - aL) > 4 * n2): continue            # xL below M
                    for aR in range(aL + 1, k + 1):
                        if not (7 * aR > 4 * n1): continue              # xR above M
                        X = [Fr(aL, k), Fr(aR, k)]
                        if aL > n1 or aR > n1 or k - aL > n2 or k - aR > n2: continue
                        if cost(u1, u2, X) <= Fr(3, 4): continue
                        try:
                            case, prof, m1, m2 = construct(u1, u2, X)
                        except AssertionError as e:
                            print("PROOF FAIL", n1, n2, k, aL, aR, e); return None
                        if case != want: continue
                        if all((v * k).denominator == 1 for v in list(m1.values()) + list(m2.values())):
                            return (n1, n2, k, [aL, aR])
    return None

T0 = time.time()
tests = [("S1", (21, 21, 12, [6])), ("S1", (28, 14, 12, [12])), ("S1", (35, 35, 20, [10])),
         ("C", (1440, 1440, 1200, [228, 972]))]
for want in ("F1", "F2", "C", "C'"):
    r = search(want, 60 if want.startswith("C") else 40)
    print("smallest integral instance of case", want, ":", r, " (%.0fs)" % (time.time() - T0), flush=True)
    if r: tests.append((want, r))
for want, (n1, n2, k, S) in tests:
    case, a, ok, union, types, tv = realise(n1, n2, k, S, want)
    kind = "subset of D_F" if types <= DF else ("subset of D*" if types <= DSTAR else "OTHER")
    print("case %-2s n1=%d n2=%d k=%d S=%s: tau=%d (3k/4=%.2f, k*cost=%d) profiles a_i=%s; literal test over all %d pairs: bad seven=%s; "
          "union=%d (11k/6=%.1f); types %s" % (case, n1, n2, k, S, tv, 0.75 * k, kcost(n1, n2, k, S), a,
                                                (n1 + n2) * (n1 + n2 + 1) // 2, ok, union, 11 * k / 6, kind), flush=True)
