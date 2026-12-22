"""Erdos 644.  Exact (integer arithmetic) certificates for bad sevens of profile families.

Given 7 profiles (integer vectors summing to g) and block sizes u_j (fractions), look for point masses that are
integer multiples of 1/(g*L) realising a bad seven.  An integer solution is an exact proof that the profile
family contains seven members (not necessarily distinct as sets: a subfamily of at most seven) without a 2-point
transversal, for every k divisible by S = g*L*lcm(den(u)).  For other k nothing is claimed.
check_certificate re-checks a certificate from scratch; that the profiles belong to the family is the caller's job.
Fano type first (7 line weights per block), then arbitrary types.  CP-SAT is exact on integers.
"""
from fractions import Fraction as Fr
from ortools.sat.python import cp_model

LINES = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]


def _units(g, u, L):
    """common unit: all masses are integer multiples of 1/S, S = g * L * lcm(denominators of u)."""
    import math
    den = 1
    for x in u:
        den = den * x.denominator // math.gcd(den, x.denominator)
    return g * L * den


def exact_fano(prof7, g, u, L=60):
    S = _units(g, u, L)
    b = len(u)
    m = cp_model.CpModel()
    lam = [[m.NewIntVar(0, int(u[j] * S), "l%d_%d" % (j, l)) for l in range(7)] for j in range(b)]
    for j in range(b):
        m.Add(sum(lam[j]) <= int(u[j] * S))
        for i in range(7):
            m.Add(sum(lam[j][l] for l in range(7) if i not in LINES[l]) >= prof7[i][j] * (S // g))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 30
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [[s.Value(v) for v in row] for row in lam], S
    return None, S


def exact_general(prof7, g, u, L=60):
    S = _units(g, u, L)
    b = len(u)
    m = cp_model.CpModel()
    T = list(range(1, 127))
    z = {D: m.NewBoolVar("z%d" % D) for D in T}
    mu = {(j, D): m.NewIntVar(0, int(u[j] * S), "m%d_%d" % (j, D)) for j in range(b) for D in T}
    for D in T:
        comp = 127 ^ D; sub = D
        while True:
            Dp = comp | sub
            if Dp != 127 and Dp > D:
                m.AddBoolOr([z[D].Not(), z[Dp].Not()])
            if sub == 0: break
            sub = (sub - 1) & D
    for j in range(b):
        m.Add(sum(mu[j, D] for D in T) <= int(u[j] * S))
        for D in T:
            m.Add(mu[j, D] == 0).OnlyEnforceIf(z[D].Not())
        for i in range(7):
            m.Add(sum(mu[j, D] for D in T if D >> i & 1) >= prof7[i][j] * (S // g))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 120; s.parameters.num_workers = 8
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {(j, D): s.Value(mu[j, D]) for (j, D) in mu if s.Value(mu[j, D])}, S
    return None, S


def check_certificate(prof7, g, u, masses, S):
    """independent re-check of a general-type certificate {(block, type): mass in units 1/S}."""
    b = len(u)
    assert len(prof7) == 7 and all(len(p) == b and sum(p) == g and min(p) >= 0 for p in prof7)
    assert all(isinstance(v, int) and v >= 0 and 0 <= j < b for (j, D), v in masses.items())
    assert all((p[j] * S) % g == 0 for p in prof7 for j in range(b))      # profile sizes are integers in units 1/S
    types = {D for (_, D) in masses}
    assert all(0 < D < 127 for D in types)
    for D in types:
        for E in types:
            assert D | E != 127, "two points cover all seven sets"
    for j in range(b):
        assert sum(v for (jj, D), v in masses.items() if jj == j) <= u[j] * S
        for i in range(7):
            assert sum(v for (jj, D), v in masses.items() if jj == j and D >> i & 1) * g >= prof7[i][j] * S
    return True


def fano_to_general(lam):
    """Fano line weights -> type masses: points labelled by line l lie in the sets not on l."""
    out = {}
    for j, row in enumerate(lam):
        for l, v in enumerate(row):
            if v:
                D = sum(1 << i for i in range(7) if i not in LINES[l])
                out[j, D] = out.get((j, D), 0) + v
    return out


def exact_bad_seven(prof7, g, u):
    lam, S = exact_fano(prof7, g, u)
    if lam is not None:
        masses = fano_to_general(lam)
    else:
        masses, S = exact_general(prof7, g, u)
        if masses is None:
            return False
    return check_certificate(prof7, g, u, masses, S)


if __name__ == "__main__":
    g = 12; u = [Fr(16, 12), Fr(16, 12)]
    P = [(1, 11), (11, 1)]
    print("4+3 two-class seven verified exactly:", exact_bad_seven([P[0]] * 4 + [P[1]] * 3, g, u))
    print("single block u=2, profile (1): ", exact_bad_seven([(8,)] * 7, 8, [Fr(2)]))
    print("single block u=7/4 - 1/8 (should be False): ", exact_bad_seven([(8,)] * 7, 8, [Fr(13, 8)]))
