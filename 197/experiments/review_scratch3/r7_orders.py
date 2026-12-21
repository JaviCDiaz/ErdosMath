"""Referee: own SAT encoding for 'does S admit an order without monotone 3-AP with given forced precedences'.
orderable(S, forced_pred) -> pos dict or None.   Transitivity is added lazily (CEGAR on cycles found in the
model's tournament), so the encoding differs from the author's sat_fixed.py (full transitivity)."""
import itertools
from pysat.solvers import Solver

def orderable(S, look, solver="cadical153", full=False):
    S = sorted(S); m = len(S); ix = {v: i for i, v in enumerate(S)}
    var = {}; c = 0
    for i in range(m):
        for j in range(i + 1, m):
            c += 1; var[(i, j)] = c
    lit = lambda i, j: var[(i, j)] if i < j else -var[(j, i)]      # S[i] before S[j]
    sol = Solver(name=solver)
    for i in range(m):
        for j in range(m):
            if i != j and look(S[i], S[j]): sol.add_clause([lit(i, j)])
    for i in range(m):
        for j in range(i + 1, m):
            z = 2 * S[j] - S[i]
            if z in ix:
                k = ix[z]
                sol.add_clause([-lit(i, j), -lit(j, k)]); sol.add_clause([-lit(k, j), -lit(j, i)])
    if full:
        for i, j, k in itertools.combinations(range(m), 3):
            sol.add_clause([-lit(i, j), -lit(j, k), lit(i, k)]); sol.add_clause([-lit(k, j), -lit(j, i), lit(k, i)])
    rounds = 0
    while True:
        rounds += 1
        if not sol.solve(): sol.delete(); return None
        model = sol.get_model()
        bef = lambda i, j: (model[var[(i, j)] - 1] > 0) if i < j else not (model[var[(j, i)] - 1] > 0)
        score = [0] * m
        for (i, j), v in var.items():
            if model[v - 1] > 0: score[j] += 1
            else: score[i] += 1
        if sorted(score) == list(range(m)): break
        # tournament not transitive: add violated triangles (a->b->c->a)
        added = 0
        order = sorted(range(m), key=lambda i: score[i])
        for a in range(m):
            outs = [b for b in range(m) if b != a and bef(a, b)]
            ins = [b for b in range(m) if b != a and bef(b, a)]
            cnt = 0
            for b in outs:
                for cc in ins:
                    if bef(b, cc):
                        sol.add_clause([-lit(a, b), -lit(b, cc), lit(a, cc)]); added += 1; cnt += 1
                        if cnt >= 40: break
                if cnt >= 40: break
        assert added > 0
    sol.delete()
    pos = {S[i]: score[i] for i in range(m)}
    Sset = set(S)
    for x in S:
        for y in S:
            if x != y and look(x, y): assert pos[x] < pos[y]
            if x < y and 2 * y - x in Sset:
                z = 2 * y - x
                assert not (pos[x] < pos[y] < pos[z] or pos[x] > pos[y] > pos[z])
    return pos
