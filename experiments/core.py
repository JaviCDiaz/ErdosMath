"""Minimal unsatisfiable core for a fixed class S with forced pairs.
Selectors: one per forced pair (u,v), one per 3-AP. Transitivity is hard.
core_class(S, look) -> (forced_pairs, aps) minimal (deletion-based) or None if SAT."""
import itertools
from pysat.solvers import Solver

def core_class(S, look, minimize=True, solver_name="cadical153"):
    S = sorted(S); idx = {v: i for i, v in enumerate(S)}; m = len(S)
    vid = itertools.count(1)
    o = {(i, j): next(vid) for i in range(m) for j in range(i + 1, m)}
    sol = Solver(name=solver_name)
    sel = {}
    for i in range(m):
        for j in range(i + 1, m):
            if look(S[i], S[j]):
                s = next(vid); sel[s] = ("look", S[i], S[j]); sol.add_clause([-s, o[(i, j)]])
            elif look(S[j], S[i]):
                s = next(vid); sel[s] = ("look", S[j], S[i]); sol.add_clause([-s, -o[(i, j)]])
    Sset = set(S)
    for i in range(m):
        for j in range(i + 1, m):
            z = 2 * S[j] - S[i]
            if z in Sset:
                k = idx[z]; s = next(vid); sel[s] = ("ap", S[i], S[j], z)
                sol.add_clause([-s, o[(i, j)], o[(j, k)]]); sol.add_clause([-s, -o[(i, j)], -o[(j, k)]])
    for i in range(m):
        for j in range(i + 1, m):
            for k in range(j + 1, m):
                sol.add_clause([-o[(i, j)], -o[(j, k)], o[(i, k)]]); sol.add_clause([o[(i, j)], o[(j, k)], -o[(i, k)]])
    assum = list(sel)
    if sol.solve(assumptions=assum):
        return None
    core = list(sol.get_core())
    if minimize:
        # iterative: re-solve with core until fixpoint, then deletion
        while True:
            sol.solve(assumptions=core); c2 = list(sol.get_core())
            if len(c2) >= len(core): break
            core = c2
        i = 0
        while i < len(core):
            trial = core[:i] + core[i + 1:]
            if sol.solve(assumptions=trial):
                i += 1
            else:
                c2 = set(sol.get_core()); core = [s for s in trial if s in c2]
    items = [sel[s] for s in core]
    return sorted(t for t in items if t[0] == "look"), sorted(t for t in items if t[0] == "ap")

if __name__ == "__main__":
    import sys
    from sat_fixed import layers
    n = int(sys.argv[1]); w = [int(t) for t in sys.argv[2].split(",")]; e = [int(t) for t in sys.argv[3].split(",")]
    xi = layers(n, w); print("xi:", xi)
    col = {}
    for k in range(len(xi) - 1):
        for v in range(xi[k], min(xi[k + 1], n + 1)): col[v] = k % 2
    ek = lambda j: e[j] if j < len(e) else e[-1]
    def look(x, y):
        if x >= y: return False
        return any(x <= ek(j) and x < xi[j] <= y for j in range(len(xi) - 1))
    for c in (0, 1):
        S = [v for v in range(1, n + 1) if col[v] == c]
        r = core_class(S, look)
        if r is None: print("class", c, "SAT"); continue
        lk, ap = r
        print(f"class {c}: core has {len(lk)} forced pairs, {len(ap)} APs")
        print("  forced:", [(t[1], t[2]) for t in lk])
        print("  APs:", [t[1:] for t in ap])
