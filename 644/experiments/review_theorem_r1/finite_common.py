"""Finite level, independent of the authors' code.
F(n1,n2,k,S) = k-subsets A of V1 u V2 with |A n V1| in S."""
import itertools
from ortools.sat.python import cp_model
from common import FULL, TYPES, COVER_PAIRS


def valid(n1, n2, k, S):
    return len(S) > 0 and all(0 <= a <= k and a <= n1 and k - a <= n2 for a in S)


def tau_sym(n1, n2, k, S):
    """transversal number by enumeration of (|T n V1|, |T n V2|) (F is invariant under Sym(V1) x Sym(V2))."""
    best = None
    for t1 in range(n1 + 1):
        for t2 in range(n2 + 1):
            if best is not None and t1 + t2 >= best:
                break
            if all(not (a <= n1 - t1 and k - a <= n2 - t2) for a in S):
                best = t1 + t2
    return best


def tau_literal(n1, n2, k, S):
    """literal brute force over all subsets T of V (tiny n only)."""
    n = n1 + n2
    V1 = (1 << n1) - 1
    members = [m for m in (sum(1 << i for i in c) for c in itertools.combinations(range(n), k))
               if bin(m & V1).count("1") in S]
    for t in range(n + 1):
        for c in itertools.combinations(range(n), t):
            T = sum(1 << i for i in c)
            if all(m & T for m in members):
                return t


def kcost(n1, n2, k, S):
    """k * cost of the note (integer)."""
    S = sorted(S)
    c = min(n1 - S[0], n2 - k + S[-1])
    for p, q in zip(S, S[1:]):
        c = min(c, n1 + n2 - k - (q - p))
    return c


def bad_seven(n1, n2, k, S, time_limit=60.0, workers=1, allowed=None):
    """Exact decision: do seven members (repeats allowed) without a transversal of size <= 2 exist?
    Variables: number of points of V_j of each type D (set of indices i with x in A_i).
    returns ('yes', a, c1, c2) / ('no',) / ('unknown',)."""
    S = sorted(S)
    m = cp_model.CpModel()
    y = {D: m.NewBoolVar("y%d" % D) for D in TYPES}
    c1 = {D: m.NewIntVar(0, n1, "c1_%d" % D) for D in TYPES}
    c2 = {D: m.NewIntVar(0, n2, "c2_%d" % D) for D in TYPES}
    if allowed is not None:                      # restrict the types (e.g. to Fano-type sevens for a fixed plane)
        for D in TYPES:
            if D not in allowed:
                m.Add(y[D] == 0)
    for D in TYPES:
        m.Add(c1[D] == 0).OnlyEnforceIf(y[D].Not())
        m.Add(c2[D] == 0).OnlyEnforceIf(y[D].Not())
    for D, E in COVER_PAIRS:
        m.AddBoolOr([y[D].Not(), y[E].Not()])
    m.Add(sum(c1.values()) <= n1)
    m.Add(sum(c2.values()) <= n2)
    a = [m.NewIntVarFromDomain(cp_model.Domain.FromValues(S), "a%d" % i) for i in range(7)]
    for i in range(7):
        m.Add(sum(c1[D] for D in TYPES if D >> i & 1) == a[i])
        m.Add(sum(c2[D] for D in TYPES if D >> i & 1) == k - a[i])
    if allowed is None:                          # symmetry breaking is only valid for the unrestricted problem
        for i in range(6):
            m.Add(a[i] <= a[i + 1])
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_workers = workers
    st = solver.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        av = [solver.Value(v) for v in a]
        d1 = {D: solver.Value(c1[D]) for D in TYPES if solver.Value(c1[D])}
        d2 = {D: solver.Value(c2[D]) for D in TYPES if solver.Value(c2[D])}
        check_witness(n1, n2, k, S, av, d1, d2)
        return ("yes", av, d1, d2)
    if st == cp_model.INFEASIBLE:
        return ("no",)
    return ("unknown",)


def check_witness(n1, n2, k, S, av, d1, d2):
    """independent re-check of a witness from type counts (pure integer reasoning)."""
    assert sum(d1.values()) <= n1 and sum(d2.values()) <= n2
    for i in range(7):
        assert av[i] in S
        assert sum(c for D, c in d1.items() if D >> i & 1) == av[i]
        assert sum(c for D, c in d2.items() if D >> i & 1) == k - av[i]
    used = set(d1) | set(d2)
    assert all(0 < D < FULL for D in used)
    assert all((D | E) != FULL for D in used for E in used)


def build_sets(n1, n2, d1, d2):
    """explicit sets A_0..A_6 (as Python sets of points; V1 = 0..n1-1, V2 = n1..n1+n2-1) from type counts."""
    A = [set() for _ in range(7)]
    p = 0
    for D, c in d1.items():
        for _ in range(c):
            for i in range(7):
                if D >> i & 1:
                    A[i].add(p)
            p += 1
    assert p <= n1
    p = n1
    for D, c in d2.items():
        for _ in range(c):
            for i in range(7):
                if D >> i & 1:
                    A[i].add(p)
            p += 1
    assert p <= n1 + n2
    return A


def literal_bad(n1, n2, k, S, A):
    """literal check that A_0..A_6 are members of F and no <=2 points meet all of them."""
    n = n1 + n2
    for s in A:
        assert len(s) == k and len([x for x in s if x < n1]) in S and all(0 <= x < n for x in s)
    for x in range(n):
        for z in range(x, n):
            if all((x in s) or (z in s) for s in A):
                return False
    return True
