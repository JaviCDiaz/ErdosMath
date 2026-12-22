"""Independent re-derivation of (C4) for two blocks, grid 1/g.  Does NOT import the author's code.

For every (u1 <= u2) in {lo..hi}/g with u1+u2 > 7/4:
  * enumerate ALL subsets P of the grid profiles (bitmask brute force, no solver),
  * keep those with asymptotic tau > 3/4 (own derivation: T leaves "x_j <= m_j fits" in block j),
  * for each such P (increasing size, skipping supersets of an already certified bad profile set) find seven
    members of the FINITE family F(P) at k = g*mult (mult = 1,2,3,...) with no 2-point transversal,
  * every bad seven is checked by building the seven sets explicitly as k-subsets of a concrete ground set and
    testing all pairs of points.
usage: python indep_c4.py g lo hi [u1min u1max]
"""
import sys, time, itertools
from fractions import Fraction as Fr
import numpy as np
from ortools.sat.python import cp_model

FULL = 127


def conflict_pairs():
    out = []
    for D in range(1, 127):
        for E in range(D + 1, 127):
            if D | E == FULL:
                out.append((D, E))
    return out


PAIRS = conflict_pairs()


def find_bad_seven(profs, N, k, g, tl=20.0):
    """profs: list of integer profile vectors (grid units, sum g); N: block sizes in points; k set size.
    returns (seven profile indices, counts {(j,D): n}) or None / 'unknown'."""
    b = len(N); m = len(profs); q = k // g
    mdl = cp_model.CpModel()
    s = [[mdl.NewBoolVar("") for p in range(m)] for i in range(7)]
    for i in range(7):
        mdl.AddExactlyOne(s[i])
    for i in range(6):
        mdl.Add(sum(p * s[i][p] for p in range(m)) <= sum(p * s[i + 1][p] for p in range(m)))
    z = {D: mdl.NewBoolVar("") for D in range(1, 127)}
    for D, E in PAIRS:
        mdl.AddBoolOr([z[D].Not(), z[E].Not()])
    c = {}
    for j in range(b):
        for D in range(1, 127):
            c[j, D] = mdl.NewIntVar(0, N[j], "")
            mdl.Add(c[j, D] <= N[j] * z[D])
        mdl.Add(sum(c[j, D] for D in range(1, 127)) <= N[j])
        for i in range(7):
            mdl.Add(sum(c[j, D] for D in range(1, 127) if D >> i & 1) >= sum(profs[p][j] * q * s[i][p] for p in range(m)))
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = tl; sol.parameters.num_workers = 4
    st = sol.Solve(mdl)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        seven = [next(p for p in range(m) if sol.Value(s[i][p])) for i in range(7)]
        counts = {(j, D): sol.Value(c[j, D]) for (j, D) in c if sol.Value(c[j, D])}
        return seven, counts
    if st == cp_model.INFEASIBLE:
        return None
    return "unknown"


def verify_explicit(seven_profiles, allowedP, N, k, g, counts):
    """Build the ground set and the seven sets explicitly; return number of distinct sets.  Raises on failure."""
    b = len(N); q = k // g
    points = []           # (block, id)
    member = [set() for _ in range(7)]
    blk = []
    pid = 0
    for j in range(b):
        used = 0
        for (jj, D), n in sorted(counts.items()):
            if jj != j: continue
            assert n > 0 and 0 < D < 127
            for _ in range(n):
                for i in range(7):
                    if D >> i & 1: member[i].add(pid)
                blk.append(j); pid += 1; used += 1
        assert used <= N[j]
        for _ in range(N[j] - used):          # unused points of the block
            blk.append(j); pid += 1
    n = pid
    assert n == sum(N)
    blk = np.array(blk)
    # shrink each set to its exact profile
    sets = []
    for i in range(7):
        A = set()
        for j in range(b):
            pts = sorted(x for x in member[i] if blk[x] == j)
            need = seven_profiles[i][j] * q
            assert len(pts) >= need, "room too small"
            A.update(pts[:need])
        assert len(A) == k
        prof = tuple(sum(1 for x in A if blk[x] == j) * g // k for j in range(b))
        assert all(sum(1 for x in A if blk[x] == j) * g == prof[j] * k for j in range(b))
        assert prof in allowedP, "set is not a member of F(P)"
        sets.append(frozenset(A))
    # all pairs of points (including a point with itself = 1-point transversal)
    T = np.zeros(n, dtype=np.int64)
    for i, A in enumerate(sets):
        for x in A: T[x] |= (1 << i)
    cover = (T[:, None] | T[None, :]) == FULL
    assert not cover.any(), "a pair of points meets all seven sets"
    return len(set(sets))


def run(g, lo, hi, u1min=None, u1max=None, mults=(1, 2, 3, 4, 5, 6), target=Fr(3, 4)):
    t0 = time.time()
    target12 = target * g          # in grid units
    certs = []        # (N1, N2 in grid units, frozenset of x-values (profile = (x, g-x)), k used)
    tot_cfg = 0; tot_P = 0; tot_minP = 0; calls = 0; kmax_needed = {}
    fails = []
    for N1, N2 in itertools.combinations_with_replacement(range(lo, hi + 1), 2):
        if Fr(N1 + N2, g) <= Fr(7, 4): continue
        if u1min is not None and not (u1min <= N1 <= u1max): continue
        tot_cfg += 1
        xs = [x for x in range(0, g + 1) if x <= N1 and g - x <= N2]
        m = len(xs)
        # hitting masks: untouched part allows x1 <= m1 and x2 <= m2
        masks = set(); dead = False
        for m1 in range(0, N1 + 1):
            for m2 in range(0, N2 + 1):
                cost = (N1 - m1 - 1 if m1 < N1 else 0) + (N2 - m2 - 1 if m2 < N2 else 0)
                if cost <= target12:
                    mk = 0
                    for t, x in enumerate(xs):
                        if x <= m1 and g - x <= m2: mk |= 1 << t
                    masks.add(mk)
        if 0 in masks:
            print((N1, N2), "no P with tau>3/4 at all", flush=True); continue
        masks = [a for a in masks if not any(b_ != a and (b_ & a) == b_ for b_ in masks)]
        good = [Pm for Pm in range(1, 1 << m) if all(Pm & a for a in masks)]
        good.sort(key=lambda v: bin(v).count("1"))
        tot_P += len(good)
        local = []      # certified bad masks for this config
        for (c1, c2, S, kk) in certs:
            if c1 <= N1 and c2 <= N2 and all(x in xs for x in S):
                local.append(sum(1 << xs.index(x) for x in S))
        ncall = 0
        for Pm in good:
            if any((Pm & a) == a for a in local): continue
            tot_minP += 1
            profs = [(xs[t], g - xs[t]) for t in range(m) if Pm >> t & 1]
            found = False
            for mult in mults:
                k = g * mult
                r = find_bad_seven(profs, [N1 * mult, N2 * mult], k, g)
                ncall += 1
                if r == "unknown":
                    continue
                if r is not None:
                    seven, counts = r
                    sp = [profs[p] for p in seven]
                    nd = verify_explicit(sp, set(profs), [N1 * mult, N2 * mult], k, g, counts)
                    S = frozenset(p[0] for p in sp)
                    certs.append((N1, N2, S, k))
                    local.append(sum(1 << xs.index(x) for x in S))
                    kmax_needed[k] = kmax_needed.get(k, 0) + 1
                    found = True
                    break
            if not found:
                fails.append(((N1, N2), profs))
                print("  !! NO BAD SEVEN FOUND", (N1, N2), profs, flush=True)
        calls += ncall
        print((N1, N2), "profiles", m, "P with tau>3/4:", len(good), "solver calls", ncall, "t=%.0fs" % (time.time() - t0), flush=True)
    print("configs", tot_cfg, "families with tau>3/4 (all subsets):", tot_P, "needing a new certificate:", tot_minP,
          "solver calls", calls, "certificates by k:", kmax_needed, "failures:", len(fails), "time %.0fs" % (time.time() - t0))
    return fails


if __name__ == "__main__":
    a = list(map(int, sys.argv[1:]))
    run(*a)
