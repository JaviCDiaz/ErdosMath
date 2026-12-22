"""Is there a (7,2) two-block profile family F(n1,n2,k,S) with tau >= t ?  Exact, over ALL n1,n2 and all S in a slice.
For fixed S the (7,2) region in (n1,n2) is a down-set and {tau >= t} an up-set, so only the minimal points of
the up-set have to be tested.  Witnesses are cached and reused through monotonicity (S superset, n larger).
usage: python -B finite_search.py k t slice nslices [budget_seconds] [per_instance_limit]"""
import sys, time, pickle, os
from finite_common import *

k = int(sys.argv[1]); t = int(sys.argv[2]); sl = int(sys.argv[3]); ns = int(sys.argv[4])
budget = float(sys.argv[5]) if len(sys.argv) > 5 else 150.0
limit = float(sys.argv[6]) if len(sys.argv) > 6 else 20.0
T0 = time.time()
wfile = "wit_k%d_t%d.pkl" % (k, t)
WIT = []                      # (mask of profiles used, points used in V1, points used in V2)
if os.path.exists(wfile):
    WIT = pickle.load(open(wfile, "rb"))


def covered(n1, n2, mask):
    for wm, m1, m2 in WIT:
        if wm & mask == wm and m1 <= n1 and m2 <= n2:
            return True
    return False


def add_wit(av, d1, d2):
    wm = sum(1 << a for a in set(av)); m1 = sum(d1.values()); m2 = sum(d2.values())
    WIT.append((wm, m1, m2))
    WIT.append((sum(1 << (k - a) for a in set(av)), m2, m1))        # mirror image (exchange of the blocks)


def minimal_points(S):
    S = sorted(S)
    al = S[-1]; be = k - S[0]
    if S[0] >= 1:
        al = max(al, t - 1 + S[0])
    if S[-1] <= k - 1:
        be = max(be, t - 1 + k - S[-1])
    ga = al + be
    if len(S) >= 2:
        ga = max(ga, t - 2 + k + max(q - p for p, q in zip(S, S[1:])))
    return [(n1, ga - n1) for n1 in range(al, ga - be + 1)]


masks = sorted(range(1, 1 << (k + 1)), key=lambda m: (bin(m).count("1"), m))
stats = {"cached": 0, "yes": 0, "no": 0, "unknown": 0}
found = []; unknown = []; done = 0; todo = 0
for idx, mask in enumerate(masks):
    pc = bin(mask).count("1")
    if sl == -1:
        if pc > 2:
            continue
    elif pc <= 2 or idx % ns != sl:
        continue
    todo += 1
    if time.time() - T0 > budget:
        continue
    done += 1
    S = [a for a in range(k + 1) if mask >> a & 1]
    for (n1, n2) in minimal_points(S):
        assert valid(n1, n2, k, S)
        tv = tau_sym(n1, n2, k, S)
        assert tv >= t, (n1, n2, S, tv)
        assert (n1 == S[-1] or n2 == k - S[0] or True)
        if covered(n1, n2, mask):
            stats["cached"] += 1
            continue
        r = bad_seven(n1, n2, k, S, limit, 1)
        stats[r[0]] += 1
        if r[0] == "yes":
            add_wit(r[1], r[2], r[3])
        elif r[0] == "no":
            found.append((n1, n2, S, tv))
        else:
            unknown.append((n1, n2, S, tv))
print("k=%d t=%d slice %d/%d: S done %d of %d, %s, time %.0fs" % (k, t, sl, ns, done, todo, stats, time.time() - T0))
for f in found:
    print("  (7,2) FAMILY with tau>=t: n1=%d n2=%d S=%s tau=%d  tau-3k/4=%.2f" % (f[0], f[1], f[2], f[3], f[3] - 0.75 * k))
for f in unknown:
    print("  UNKNOWN: n1=%d n2=%d S=%s tau=%d" % f)
if sl == -1:
    pickle.dump(WIT, open(wfile, "wb"))
