"""Referee: reproduce the reduced-scale test (b) of 6.C with own encoding, plus removal controls for 'cutL'."""
import sys, time
from r7_orders import orderable
X = [1, 2, 3, 4]; Y = set(range(100, 104))
J1 = list(range(100, 140)); J2 = list(range(196, 238)); M = list(range(253, 263)); L = list(range(310, 389))
Lcut = list(range(310, 326))
look = lambda u, v: u in X and v in Y
nolook = lambda u, v: False
def run(name, parts, lk=look):
    S = sorted(set(v for p in parts for v in p)); t = time.time()
    r = orderable(S, lk)
    print(f"{name}: |S|={len(S)} orderable={r is not None} ({time.time()-t:.1f}s)", flush=True)
# order-3 link pairs between J1 and J2 in the full set
Sfull = set(X) | set(J1) | set(J2) | set(M) | set(L)
def links(I, Jx, Sset, runs, smax=8):
    out = {}
    for t in I:
        for v in Jx:
            d = v - t
            for s in range(-smax, smax + 1):
                if s == 0: continue
                ks = range(min(0, s), max(1, s + 1) + 1)
                if not all(t + k * d in Sset for k in ks): continue
                a, b = t + s * d, t + (s + 1) * d
                if any(a in r and b in r for r in runs): out.setdefault(s, []).append((t, v))
    return out
runs = [set(J1), set(J2), set(M), set(L)]
lk = links(J1, J2, Sfull, runs)
print("point-wise progression links J1-J2 (full set), by order s:", {s: len(p) for s, p in sorted(lk.items())})
print("   order-3 pairs:", sorted(lk.get(3, [])))
runs_c = [set(J1), set(J2), set(M), set(Lcut)]
print("point-wise progression links J1-J2 (cutL):", {s: len(p) for s, p in sorted(links(J1, J2, set(X) | set(J1) | set(J2) | set(M) | set(Lcut), runs_c).items())})
run("full", [X, J1, J2, M, L])
run("noM", [X, J1, J2, L])
run("noX-forcing", [X, J1, J2, M, L], nolook)
run("cutL", [X, J1, J2, M, Lcut])
run("cutL minus M", [X, J1, J2, Lcut])
run("cutL minus L", [X, J1, J2, M])
run("cutL minus J2-top (keep 2Y-X only: [196,206])", [X, J1, range(196, 207), M, Lcut])
run("cutL, J1 cut to Y", [X, range(100, 104), J2, M, Lcut])
run("cutL without forcing", [X, J1, J2, M, Lcut], nolook)
