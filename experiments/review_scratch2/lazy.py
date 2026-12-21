"""Referee's own solver: 3-AP-free linear order of S with forced precedences, lazy transitivity (CEGAR).
Independent of sat_fixed.py.  solve_lazy(S, forced_pairs) -> order or None"""
import itertools, time
import numpy as np
from pysat.solvers import Solver

def solve_lazy(S, forced, solver_name="cadical153", verbose=False, batch=200000, seed_trans=True):
    S = sorted(S); m = len(S); idx = {v:i for i,v in enumerate(S)}
    O = np.zeros((m,m), dtype=np.int64)
    c = 0
    for i in range(m):
        for j in range(i+1,m):
            c += 1; O[i,j] = c; O[j,i] = -c
    nv = c
    sol = Solver(name=solver_name)
    for (u,v) in forced:
        sol.add_clause([int(O[idx[u], idx[v]])])
    Sset = set(S)
    nap = 0
    for i in range(m):
        x = S[i]
        for j in range(i+1,m):
            z = 2*S[j]-x
            if z in Sset:
                k = idx[z]; nap += 1
                sol.add_clause([int(O[i,j]), int(O[j,k])])
                sol.add_clause([int(-O[i,j]), int(-O[j,k])])
    it = 0; ntr = 0
    rng = np.random.default_rng(1)
    while True:
        it += 1
        t = time.time()
        if not sol.solve():
            if verbose: print(f"  UNSAT after {it} rounds, {ntr} transitivity clauses, {nap} APs", flush=True)
            return None
        mod = sol.get_model()
        val = np.zeros(nv+1, dtype=bool)
        arr = np.array(mod[:nv]); val[np.abs(arr)] = arr > 0
        T = np.where(O > 0, val[np.abs(O)], ~val[np.abs(O)])
        np.fill_diagonal(T, False)
        Tf = T.astype(np.float32)
        P = (Tf @ Tf) > 0
        bad = P & T.T          # i->j->k and k->i
        I, K = np.nonzero(bad)
        if len(I) == 0:
            key = T.sum(axis=0)   # number of predecessors
            order = [S[i] for i in np.argsort(key, kind="stable")]
            return order
        if len(I) > batch:
            sel = rng.choice(len(I), batch, replace=False); I, K = I[sel], K[sel]
        for i, k in zip(I.tolist(), K.tolist()):
            js = np.nonzero(T[i] & T[:,k])[0]
            j = int(js[rng.integers(len(js))])
            sol.add_clause([int(-O[i,j]), int(-O[j,k]), int(-O[k,i])]); ntr += 1
        if verbose: print(f"  round {it}: {len(I)} cycle pairs, total trans {ntr}, {time.time()-t:.1f}s", flush=True)

def check(order, S, forced):
    assert sorted(order) == sorted(S)
    pos = {v:i for i,v in enumerate(order)}
    for x in order:
        for y in order:
            if x < y:
                z = 2*y-x
                if z in pos:
                    assert not (pos[x] < pos[y] < pos[z] or pos[x] > pos[y] > pos[z]), (x,y,z)
    for (u,v) in forced: assert pos[u] < pos[v], (u,v)
    return True
