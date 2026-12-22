"""Independent finite test of the profile model (review of Erdos 644 experiments).

For small k: build the ACTUAL family F(P) (every k-subset of the ground set whose block profile is in P),
  * tau: brute force over point subsets (n <= 14) or exact lazy hitting-set ILP on the actual members,
  * bad seven: (A) set-cover ILP on the actual members: choose <= 7 members such that every pair of points
    (and every single point) is avoided by a chosen member;  any solution is re-checked by brute force.
    (B) the type-count integer program at the same k (indep_c4.find_bad_seven) for consistency.
Then compare with the author's model functions tau / fano_bad_seven / general_bad_seven.
usage: python indep_finite.py seed nP  k g N1 [N2 [N3]]
"""
import sys, itertools, random, time
from fractions import Fraction as Fr
import numpy as np
from ortools.sat.python import cp_model
from indep_c4 import find_bad_seven, verify_explicit

sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), ".."))
sys.dont_write_bytecode = True
import profile_search as PS
import general_check as GC


def grid_profiles(g, k, N):
    b = len(N); out = []
    for x in itertools.product(range(g + 1), repeat=b):
        if sum(x) == g and all(x[j] * k <= g * N[j] for j in range(b)):
            out.append(x)
    return out


def build_family(P, g, k, N):
    """all k-subsets (bitmasks) with profile in P."""
    b = len(N); q = k // g
    off = [sum(N[:j]) for j in range(b)]
    fam = []
    for p in P:
        parts = []
        for j in range(b):
            parts.append([sum(1 << (off[j] + v) for v in c) for c in itertools.combinations(range(N[j]), p[j] * q)])
        for combo in itertools.product(*parts):
            fam.append(sum(combo))
    return fam


def tau_brute(fam, n):
    F = np.array(fam, dtype=np.int64)
    for t in range(0, n + 1):
        for T in itertools.combinations(range(n), t):
            m = sum(1 << v for v in T)
            if not ((F & m) == 0).any():
                return t
    return None


def tau_lazy(fam, n):
    F = np.array(fam, dtype=np.int64)
    cons = [fam[0]]
    while True:
        mdl = cp_model.CpModel()
        x = [mdl.NewBoolVar("") for _ in range(n)]
        for A in cons:
            mdl.AddBoolOr([x[v] for v in range(n) if A >> v & 1])
        mdl.Minimize(sum(x))
        s = cp_model.CpSolver(); s.parameters.num_workers = 4
        st = s.Solve(mdl); assert st == cp_model.OPTIMAL
        T = sum(1 << v for v in range(n) if s.Value(x[v]))
        miss = F[(F & T) == 0]
        if len(miss) == 0:
            return int(round(s.ObjectiveValue()))
        cons.extend(int(a) for a in miss[:20])


def bad_seven_setcover(fam, n, tl=40.0):
    """exists <= 7 members such that every pair {v,w} (v<=w) is avoided by one of them?"""
    F = np.array(fam, dtype=np.int64)
    mdl = cp_model.CpModel()
    y = [mdl.NewBoolVar("") for _ in fam]
    mdl.Add(sum(y) <= 7)
    for v in range(n):
        for w in range(v, n):
            m = (1 << v) | (1 << w)
            idx = np.nonzero((F & m) == 0)[0]
            if len(idx) == 0:
                return False, None
            mdl.AddBoolOr([y[int(t)] for t in idx])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(mdl)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        ch = [fam[t] for t in range(len(fam)) if s.Value(y[t])]
        assert 1 <= len(ch) <= 7
        for v in range(n):                      # brute-force re-check
            for w in range(v, n):
                m = (1 << v) | (1 << w)
                assert any(A & m == 0 for A in ch)
        return True, ch
    if st == cp_model.INFEASIBLE:
        return False, None
    return None, None


def my_tau_formula(P, g, k, N):
    """min over thresholds: block j untouched part allows x_j <= m_j."""
    b = len(N); q = k // g
    best = None
    for t in itertools.product(*[range(N[j] + 1) for j in range(b)]):
        if all(any(p[j] * q > t[j] for j in range(b)) for p in P):
            c = sum(N[j] - t[j] for j in range(b))
            if best is None or c < best: best = c
    return best


def main():
    seed, nP, k, g = map(int, sys.argv[1:5]); N = list(map(int, sys.argv[5:]))
    rnd = random.Random(seed)
    b = len(N); n = sum(N); u = [Fr(x, k) for x in N]
    G = grid_profiles(g, k, N)
    assert sorted(G) == sorted(PS.profiles(g, u)), "profile enumeration differs"
    print("k", k, "g", g, "N", N, "grid profiles", len(G), flush=True)
    stat = {}
    def bump(key): stat[key] = stat.get(key, 0) + 1
    seen = set(); t0 = time.time()
    for it in range(nP):
        sz = rnd.choice([1, 1, 2, 2, 3, 4])
        P = tuple(sorted(rnd.sample(G, min(sz, len(G)))))
        if P in seen: continue
        seen.add(P); P = list(P)
        fam = build_family(P, g, k, N)
        # ---- tau
        tm = PS.tau(P, g, u)                         # author's model, units of k
        tf = tau_brute(fam, n) if n <= 14 else tau_lazy(fam, n)
        tformula = my_tau_formula(P, g, k, N)
        if tf != tformula: bump("TAU: finite != threshold formula"); print("  !! tau finite", tf, "formula", tformula, P)
        if not (tm * k <= tf <= tm * k + b):
            bump("TAU: outside [k*model, k*model+b]"); print("  !! tau", tf, "model", tm, "k*model", tm * k, P)
        else:
            bump("tau ok: finite - k*model = %d" % (tf - tm * k))
        # ---- bad seven
        fa, ch = bad_seven_setcover(fam, n)
        r = find_bad_seven(P, N, k, g)
        fb = None if r == "unknown" else (r is not None)
        if fb:
            verify_explicit([P[p] for p in r[0]], set(P), N, k, g, r[1])
        fano = PS.fano_bad_seven(P, g, u) is not None
        gen = GC.general_bad_seven(P, g, u)[0] is not None
        tag = "tau>3/4" if tm > Fr(3, 4) else "tau<=3/4"
        if fa is None: bump("set-cover ILP undecided"); fa = fb
        if fb is not None and fa != fb:
            bump("BAD7: actual-family ILP != type-count ILP at same k"); print("  !! A/B", fa, fb, P)
        if fano and not gen:
            bump("BAD7: fano yes but general no"); print("  !! fano/general", P)
        if fa and not gen:
            bump("BAD7: FINITE BAD SEVEN EXISTS BUT MODEL SAYS NONE"); print("  !! finite yes, model no", P, ch)
        elif gen and not fa:
            # model says yes for suitable k; find smallest multiple where the type-count program is feasible
            mult = None
            for mm in range(2, 9):
                rr = find_bad_seven(P, [x * mm for x in N], k * mm, g)
                if rr not in (None, "unknown"):
                    verify_explicit([P[p] for p in rr[0]], set(P), [x * mm for x in N], k * mm, g, rr[1]); mult = mm; break
            bump("bad7: model yes, finite k no (integrality; exists at k*%s) [%s]" % (mult, tag))
            if mult is None: print("  !! model yes but not found up to 8k", P)
        else:
            bump("bad7 agree: %s (fano %s) [%s]" % (gen, fano, tag))
    for key in sorted(stat): print("   %4d  %s" % (stat[key], key))
    print("   time %.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
