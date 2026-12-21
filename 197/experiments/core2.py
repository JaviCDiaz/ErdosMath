"""minimal UNSAT core (set of monotone APs) for the 2-colouring problem of a fixed permutation."""
from twocol import *
from pysat.solvers import Solver
def min_core(n, pos, rounds=30):
    X, Y, Z = monotone_aps(n, pos)
    trip = list(zip(X.tolist(), Y.tolist(), Z.tolist()))
    S = Solver(name="cadical153")
    S.add_clause([1])
    sel = {}
    for i, (x, y, z) in enumerate(trip):
        s = n + 1 + i; sel[s] = (x, y, z)
        S.add_clause([-s, x, y, z]); S.add_clause([-s, -x, -y, -z])
    core = list(sel)
    assert not S.solve(assumptions=core)
    core = list(S.get_core())
    for _ in range(rounds):
        S.solve(assumptions=core); c2 = list(S.get_core())
        if len(c2) >= len(core): break
        core = c2
    i = 0
    while i < len(core):
        trial = core[:i] + core[i+1:]
        if S.solve(assumptions=trial): i += 1
        else:
            c2 = set(S.get_core()); core = [s for s in trial if s in c2]
    return sorted(sel[s] for s in core)
if __name__ == "__main__":
    import sys
    from sweep_heights import make_key
    n, q, K1, rho = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    cuts = []; k = float(K1)
    while k <= n: cuts.append(int(k)); k *= rho
    key = make_key(cuts, q)
    pos, order = positions(n, key)
    core = min_core(n, pos)
    print("cuts", cuts, "core size", len(core))
    els = sorted(set(v for t in core for v in t))
    print("elements:", len(els), els)
    for t in core:
        print(t, [key(v)[0] for v in t], ["%.3f" % (key(v)[1] / 2**40) for v in t])
