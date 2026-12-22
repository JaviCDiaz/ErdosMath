"""Take the AUTHOR's exact certificates (masses in units 1/S produced inside exact_verify.exact_bad_seven during
profile_search.search) and realise them as seven explicit k-sets with k = S on an explicit ground set:
shrink to the exact profiles, check |A_i| = k, profile in P, block sizes u_j*k, and that no two points (nor one)
meet all seven sets.   usage: python realize_author_certs.py N1,N2 [N1,N2 ...]   (u = N/12)"""
import sys
from fractions import Fraction as Fr
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), ".."))
import profile_search as PS, exact_verify as EV

rec = []
orig = EV.check_certificate
def wrapped(prof7, g, u, masses, S):
    r = orig(prof7, g, u, masses, S)
    rec.append((list(prof7), g, list(u), dict(masses), S))
    return r
EV.check_certificate = wrapped


def realise(prof7, g, u, masses, S):
    k = S; b = len(u)
    assert k % g == 0 and all((x * k).denominator == 1 for x in u)
    N = [int(x * k) for x in u]
    T = []; blk = []
    for j in range(b):
        used = 0
        for (jj, D), v in masses.items():
            if jj != j: continue
            assert isinstance(v, int) and v > 0 and 0 < D < 127
            T.extend([D] * v); blk.extend([j] * v); used += v
        assert used <= N[j]
        T.extend([0] * (N[j] - used)); blk.extend([j] * (N[j] - used))
    T = np.array(T, dtype=np.int64); blk = np.array(blk)
    distinct = set()
    for i in range(7):                       # shrink set i to its exact profile
        for j in range(b):
            idx = np.nonzero(((T >> i) & 1 == 1) & (blk == j))[0]
            need = prof7[i][j] * (k // g)
            assert len(idx) >= need
            T[idx[need:]] &= ~(1 << i)
    sizes = [int(((T >> i) & 1).sum()) for i in range(7)]
    assert all(s == k for s in sizes)
    for i in range(7):
        prof = tuple(int((((T >> i) & 1 == 1) & (blk == j)).sum()) * g // k for j in range(b))
        assert prof == tuple(prof7[i])
        distinct.add(((T >> i) & 1).tobytes())
    ut = np.unique(T)
    assert not ((ut[:, None] | ut[None, :]) == 127).any()
    return k, len(distinct), len(ut)


tot = 0; ks = set(); dmin = 7
for a in sys.argv[1:]:
    us = tuple(map(int, a.split(","))); u = [Fr(x, 12) for x in us]
    n0 = len(rec)
    st, it, P = PS.search(12, Fr(3, 4), u, verbose=False)
    G = set(PS.profiles(12, u))
    for (prof7, g, uu, masses, S) in rec[n0:]:
        assert all(tuple(p) in G for p in prof7)
        k, nd, nt = realise(prof7, g, uu, masses, S)
        tot += 1; ks.add(k); dmin = min(dmin, nd)
    print(us, st, "iters", it, "certificates realised explicitly:", len(rec) - n0, flush=True)
print("total realised", tot, "k values", sorted(ks), "min number of distinct sets among the seven:", dmin)
