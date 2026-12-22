"""Finite test for larger k (8, 12): bad seven decided by a SAT/CP model on point-membership variables
x[i][v] (set i contains point v), no type reasoning; solutions re-checked by brute force on the explicit sets and
against the enumerated family.  tau by lazy exact hitting-set ILP on the enumerated members.
usage: python indep_finite2.py seed nP k g N1 [N2 ..]
"""
import sys, itertools, random, time
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
from indep_c4 import find_bad_seven, verify_explicit
from indep_finite import grid_profiles, build_family, tau_lazy, my_tau_formula, PS, GC


def bad_seven_membership(P, g, k, N, tl=30.0):
    b = len(N); n = sum(N); q = k // g; m = len(P)
    off = [sum(N[:j]) for j in range(b)]
    mdl = cp_model.CpModel()
    x = [[mdl.NewBoolVar("") for v in range(n)] for i in range(7)]
    s = [[mdl.NewBoolVar("") for p in range(m)] for i in range(7)]
    for i in range(7):
        mdl.AddExactlyOne(s[i])
        for j in range(b):
            mdl.Add(sum(x[i][off[j] + v] for v in range(N[j])) == sum(P[p][j] * q * s[i][p] for p in range(m)))
    for i in range(6):          # sets are interchangeable: order by profile index
        mdl.Add(sum(p * s[i][p] for p in range(m)) <= sum(p * s[i + 1][p] for p in range(m)))
    for j in range(b):          # points inside a block are interchangeable: order their incidence vectors
        for v in range(N[j] - 1):
            mdl.Add(sum((1 << i) * x[i][off[j] + v] for i in range(7)) >= sum((1 << i) * x[i][off[j] + v + 1] for i in range(7)))
    for v in range(n):
        for w in range(v, n):
            lits = []
            for i in range(7):
                a = mdl.NewBoolVar("")
                mdl.AddImplication(a, x[i][v].Not()); mdl.AddImplication(a, x[i][w].Not())
                lits.append(a)
            mdl.AddBoolOr(lits)
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = tl; sol.parameters.num_workers = 4
    st = sol.Solve(mdl)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return True, [sum(1 << v for v in range(n) if sol.Value(x[i][v])) for i in range(7)]
    if st == cp_model.INFEASIBLE:
        return False, None
    return None, None


def main():
    seed, nP, k, g = map(int, sys.argv[1:5]); N = list(map(int, sys.argv[5:]))
    rnd = random.Random(seed); b = len(N); n = sum(N); u = [Fr(x, k) for x in N]
    G = grid_profiles(g, k, N)
    assert sorted(G) == sorted(PS.profiles(g, u))
    print("k", k, "g", g, "N", N, "grid profiles", len(G), flush=True)
    stat = {}; seen = set(); t0 = time.time()
    def bump(key): stat[key] = stat.get(key, 0) + 1
    for it in range(nP):
        if time.time() - t0 > 120: break
        P = tuple(sorted(rnd.sample(G, min(rnd.choice([1, 2, 2, 3]), len(G)))))
        if P in seen: continue
        seen.add(P); P = list(P)
        tm = PS.tau(P, g, u); tformula = my_tau_formula(P, g, k, N)
        fam = build_family(P, g, k, N) if True else None
        famset = set(fam)
        tf = tau_lazy(fam, n)
        if tf != tformula: bump("TAU: finite != threshold formula"); print("  !! tau", tf, tformula, P)
        if not (tm * k <= tf <= tm * k + b): bump("TAU: outside [k*model, k*model+b]"); print("  !! tau", tf, tm, P)
        else: bump("tau ok: finite - k*model = %d" % (tf - tm * k))
        fa, sets = bad_seven_membership(P, g, k, N)
        if fa:
            assert all(A in famset for A in sets), "set not in the enumerated family"
            for v in range(n):
                for w in range(v, n):
                    mk = (1 << v) | (1 << w)
                    assert any(A & mk == 0 for A in sets)
        r = find_bad_seven(P, N, k, g)
        fb = None if r == "unknown" else (r is not None)
        if fb: verify_explicit([P[p] for p in r[0]], set(P), N, k, g, r[1])
        fano = PS.fano_bad_seven(P, g, u) is not None
        gen = GC.general_bad_seven(P, g, u)[0] is not None
        tag = "tau>3/4" if tm > Fr(3, 4) else "tau<=3/4"
        if fa is None: bump("membership SAT undecided (30s)"); fa = fb
        elif fb is not None and fa != fb: bump("BAD7: membership SAT != type-count ILP at same k"); print("  !! A/B", fa, fb, P)
        if fano and not gen: bump("BAD7: fano yes but general no"); print("  !!", P)
        if fa and not gen: bump("BAD7: FINITE BAD SEVEN EXISTS BUT MODEL SAYS NONE"); print("  !! finite yes, model no", P)
        elif gen and not fa:
            mult = None
            for mm in range(2, 7):
                rr = find_bad_seven(P, [x * mm for x in N], k * mm, g)
                if rr not in (None, "unknown"):
                    verify_explicit([P[p] for p in rr[0]], set(P), [x * mm for x in N], k * mm, g, rr[1]); mult = mm; break
            bump("bad7: model yes, finite k no (integrality; exists at k*%s) [%s]" % (mult, tag))
        else: bump("bad7 agree: %s (fano %s) [%s]" % (gen, fano, tag))
    for key in sorted(stat): print("   %4d  %s" % (stat[key], key))
    print("   time %.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
