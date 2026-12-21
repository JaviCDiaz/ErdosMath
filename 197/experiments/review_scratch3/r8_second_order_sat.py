"""Referee round 2: reduced-scale SAT experiment for Corollary 6.17 (EVIDENCE ONLY: far below the constants
Z >= 16*8^D of the statement; SAT here would not contradict it, UNSAT does not prove it).
X = {1,2,3,4} forced before Y0 = [c, c+w-1];  I = [c, c+L] contains Y0 (bottom) and T = [c+L-w+1, c+L] (top);
Jm = hull of z = 2u-a;  J1 = hull of mu = 2z-t = 4u-2a-t (u in Y0, a in X, t in T);  t < z always.
Parameters are chosen so that: gap(I, Jm) >= both lengths (no alpha/beta window I -> Jm), 3u-2a is not in S
(no 1-2-3 configuration), and gap(Jm, J1) < |J1| (alpha link Jm - J1).  All point-wise progression links
(|s| <= 8) between the runs are listed.  Tested: full | no forcing | T removed | middle of I removed (Y0 and T
no longer in one interval) | J1 moved up (no link, mu not in J1)."""
import sys, time
from r7_orders import orderable
w = int(sys.argv[1]); L = int(sys.argv[2]); c = int(sys.argv[3])
X = [1, 2, 3, 4]; I = list(range(c, c + L + 1)); Y0 = list(range(c, c + w)); T = list(range(c + L - w + 1, c + L + 1))
zs = sorted({2 * u - a for u in Y0 for a in X}); mus = sorted({2 * z - t for z in zs for t in T})
Jm = list(range(zs[0], zs[-1] + 1)); J1 = list(range(mus[0], mus[-1] + 1))
assert max(T) < min(zs) and max(I) < min(Jm) and max(Jm) < min(J1)
S0 = set(X) | set(I) | set(Jm) | set(J1)
assert not any(3 * u - 2 * a in S0 for u in Y0 for a in X)
print(f"w={w} L={L} c={c}: I=[{I[0]},{I[-1]}] Jm=[{Jm[0]},{Jm[-1]}] J1=[{J1[0]},{J1[-1]}]"
      f" gaps: I-Jm {Jm[0]-I[-1]-1}, Jm-J1 {J1[0]-Jm[-1]-1}; lengths {len(I)},{len(Jm)},{len(J1)}")
def linkreport(runs, S):
    names = list(runs); rs = {k: set(v) for k, v in runs.items()}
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
            print(f"   point-wise links {A}-{B}:", dict(sorted(cnt.items())) if cnt else "none")
linkreport({"I": I, "Jm": Jm, "J1": J1}, S0)
look = lambda u, v: u in X and v in Y0
def run(name, S, lk=look):
    t0 = time.time(); r = orderable(sorted(S), lk)
    print(f"   {name}: |S|={len(S)} orderable={r is not None} ({time.time()-t0:.1f}s)", flush=True)
run("full", S0)
run("no forcing", S0, lambda u, v: False)
run("T removed", S0 - set(T))
mid = set(range(c + w, c + L - w + 1))
run("middle of I removed (Y0, T separate runs)", S0 - mid)
shift = len(J1) + (J1[0] - Jm[-1])
run("J1 moved up", (S0 - set(J1)) | {v + shift for v in J1})
