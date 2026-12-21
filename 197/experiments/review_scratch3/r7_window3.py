"""Referee: reduced-scale SAT experiment for Corollary 6.14 with n = 3 (EVIDENCE ONLY: the constants of the theorem,
Z >= 16*8^D, are far above this scale, so SAT here would not contradict it and UNSAT does not prove it).
X = {1,2} forced before Y0 = [c, c+w-1];  x_k = a + k(u-a):  x2 in M2, x3 in J1, x4 in J2 (two separate runs),
J1 and J2 joined by an alpha link (gap shorter than |J2|); with 5w+2 <= c the runs M2 and J1 are farther apart
than both lengths, so the 1-2-3 configuration of Cor. 6.10(a) needs a link M2-J1 that alpha/beta do not give.
The script lists all point-wise progression links (|s|<=8) between the runs, then tests orderability of:
 full | no forcing | M2 removed (x2 not in S) | J2 moved up by its length (no alpha link J1-J2, x4 no longer in J2)"""
import sys, time
from r7_orders import orderable
w = int(sys.argv[1]); c = int(sys.argv[2])
X = [1, 2]; Y0 = list(range(c, c + w))
xk = lambda k: sorted({a + k * (u - a) for u in Y0 for a in X})
M2 = list(range(min(xk(2)), max(xk(2)) + 1)); J1 = list(range(min(xk(3)), max(xk(3)) + 1))
J2 = list(range(min(xk(4)), max(xk(4)) + 1))
assert max(Y0) < min(M2) and max(M2) < min(J1) and max(J1) < min(J2)
runs = {"Y0": Y0, "M2": M2, "J1": J1, "J2": J2}
print(f"w={w} c={c}:", {k: (v[0], v[-1], len(v)) for k, v in runs.items()})
def linkreport(runs):
    S = set(X) | set(v for r in runs.values() for v in r); rs = {k: set(v) for k, v in runs.items()}
    names = list(runs)
    for i, A in enumerate(names):
        for B in names[i + 1:]:
            cnt = {}
            for t in runs[A]:
                for v in runs[B]:
                    d = v - t
                    for s in range(-8, 9):
                        if s == 0: continue
                        if not all(t + k * d in S for k in range(min(0, s), max(1, s + 1) + 1)): continue
                        p, q = t + s * d, t + (s + 1) * d
                        if any(p in r and q in r for r in rs.values()): cnt[s] = cnt.get(s, 0) + 1
            if cnt: print(f"   point-wise links {A}-{B}:", dict(sorted(cnt.items())))
linkreport(runs)
look = lambda u, v: u in X and v in Y0
def run(name, parts, lk=look):
    S = sorted(set(X) | set(v for p in parts for v in p)); t = time.time()
    r = orderable(S, lk)
    print(f"   {name}: |S|={len(S)} orderable={r is not None} ({time.time()-t:.1f}s)", flush=True)
run("full", [Y0, M2, J1, J2])
run("no forcing", [Y0, M2, J1, J2], lambda u, v: False)
run("M2 removed", [Y0, J1, J2])
J2up = [v + len(J2) + (min(J2) - max(J1)) for v in J2]
run("J2 moved up", [Y0, M2, J1, J2up])
run("J1,J2 merged into one run (m=1)", [Y0, M2, range(min(J1), max(J2) + 1)])
run("J1,J2 merged, M2 removed", [Y0, range(min(J1), max(J2) + 1)])
