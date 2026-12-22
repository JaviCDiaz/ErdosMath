"""Extra checks.
(a) the three two-block families reported without Fano-type bad seven: own Fano LP over all assignments.
(b) which a+(7-a) splits give a bad seven for them (own exact integer program at k = 12, explicit verification).
(c) random comparison of the author's float MILPs (fano_bad_seven, general_bad_seven) with an exact integer search.
usage: python extra_checks.py a|b|c [seed n]
"""
import sys, itertools, random, time
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from ortools.sat.python import cp_model
from indep_c4 import find_bad_seven, verify_explicit, PAIRS

LINES = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
FAMS = [((16, 16), [(1, 11), (11, 1)]), ((16, 17), [(0, 12), (11, 1)]), ((17, 17), [(0, 12), (12, 0)])]


def fano_margin(seven, N, g):
    """max t such that line weights exist with rooms >= p + t in every block (grid units). t >= 0 <=> Fano seven."""
    b = len(N); nv = 7 * b + 1
    A = []; rhs = []
    for j in range(b):
        r = np.zeros(nv); r[7 * j:7 * j + 7] = 1; A.append(r); rhs.append(N[j])
        for i in range(7):
            r = np.zeros(nv)
            for l, L in enumerate(LINES):
                if i not in L: r[7 * j + l] = -1
            r[-1] = 1; A.append(r); rhs.append(-seven[i][j])
    c = np.zeros(nv); c[-1] = -1
    res = linprog(c, A_ub=np.array(A), b_ub=rhs, bounds=[(0, None)] * (nv - 1) + [(None, None)], method="highs")
    assert res.status == 0
    return -res.fun


def find_fixed(seven, N, k, g, tl=30):
    b = len(N); q = k // g
    mdl = cp_model.CpModel()
    z = {D: mdl.NewBoolVar("") for D in range(1, 127)}
    for D, E in PAIRS: mdl.AddBoolOr([z[D].Not(), z[E].Not()])
    c = {}
    for j in range(b):
        for D in range(1, 127):
            c[j, D] = mdl.NewIntVar(0, N[j], ""); mdl.Add(c[j, D] <= N[j] * z[D])
        mdl.Add(sum(c[j, D] for D in range(1, 127)) <= N[j])
        for i in range(7):
            mdl.Add(sum(c[j, D] for D in range(1, 127) if D >> i & 1) >= seven[i][j] * q)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    st = s.Solve(mdl)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        counts = {(j, D): s.Value(c[j, D]) for (j, D) in c if s.Value(c[j, D])}
        verify_explicit(seven, set(seven), N, k, g, counts)
        return True
    return False if st == cp_model.INFEASIBLE else None


if sys.argv[1] == "a":
    for N, P in FAMS:
        best = max(fano_margin([P[t] for t in asg], N, 12) for asg in itertools.product(range(len(P)), repeat=7))
        print("u =", N, "/12  P =", P, " best Fano margin over all 2^7 assignments (grid units):", round(best, 6))
if sys.argv[1] == "b":
    for N, P in FAMS:
        out = []
        for a in range(0, 8):
            seven = [P[0]] * a + [P[1]] * (7 - a)
            out.append("%d+%d:%s" % (a, 7 - a, {1: [find_fixed(seven, [x * m for x in N], 12 * m, 12) for m in (1,)][0]}[1]))
        print("u =", N, "/12  P =", P, " splits (#P[0] + #P[1]) bad at k=12:", " ".join(out))
if sys.argv[1] == "c":
    sys.dont_write_bytecode = True
    sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), ".."))
    import profile_search as PS, general_check as GC, exact_verify as EV
    seed, n = int(sys.argv[2]), int(sys.argv[3]); g = int(sys.argv[4]); b = int(sys.argv[5])
    rnd = random.Random(seed); stat = {}; t0 = time.time()
    def bump(k_): stat[k_] = stat.get(k_, 0) + 1
    for it in range(n):
        if time.time() - t0 > 140: break
        N = sorted(rnd.randint(max(1, g // 3), 2 * g) for _ in range(b))
        u = [Fr(x, g) for x in N]
        G = PS.profiles(g, u)
        P = sorted(rnd.sample(G, min(len(G), rnd.choice([1, 1, 2, 2, 3]))))
        tm = PS.tau(P, g, u)
        fano = PS.fano_bad_seven(P, g, u) is not None
        sev, _ = GC.general_bad_seven(P, g, u)
        gen = sev is not None
        mine = None
        for mult in (1, 2, 3, 4, 5):
            r = find_bad_seven(P, [x * mult for x in N], g * mult, g, tl=15)
            if r not in (None, "unknown"):
                verify_explicit([P[p] for p in r[0]], set(P), [x * mult for x in N], g * mult, g, r[1]); mine = mult; break
        tag = "tau>3/4" if tm > Fr(3, 4) else "tau<=3/4"
        if fano and not gen: bump("!! fano yes, general no"); print("!!", N, P)
        if mine and not gen: bump("!! EXACT BAD SEVEN EXISTS, author's general MILP says none"); print("!!", N, P)
        elif gen and not mine:
            ok = EV.exact_bad_seven([P[p] for p in sev], g, u)
            bump("general yes, no integer solution for k<=5g; author's exact verifier says %s" % ok); print("??", N, P, ok)
        else:
            bump("agree: bad seven %s (fano %s) [%s]%s" % (gen, fano, tag, "" if not mine else " smallest k=%dg" % mine))
    for k_ in sorted(stat): print("  %4d  %s" % (stat[k_], k_))
    print("  time %.0fs" % (time.time() - t0))
