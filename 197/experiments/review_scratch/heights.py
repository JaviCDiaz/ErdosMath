import re, bisect
fail = []; surv = []
for line in open("../results/sweep_heights.txt"):
    m = re.match(r"q=\s*(\d+) K1=\s*(\d+) rho=([\d.]+): largest 2-colourable n = (\d+)(.*)", line)
    assert m, line
    q, K1, rho, lo = int(m[1]), int(m[2]), float(m[3]), int(m[4]); nmax = 3000
    cuts = []; k = float(K1)
    while k <= nmax: cuts.append(int(k)); k *= rho
    assert len(set(cuts)) == len(cuts)
    if "nmax" in m[5]:
        surv.append((q, K1, rho, bisect.bisect_right(cuts, nmax) / q))
    else:
        fail.append((q, K1, rho, lo, bisect.bisect_right(cuts, lo) / q, bisect.bisect_right(cuts, lo + 1) / q))
for line in open("../results/sweep_q.txt"):
    m = re.match(r"q=(\d+) K1=(\d+) rho=([\d.]+): largest 2-colourable n=(\d+)(.*)", line)
    q, K1, rho, lo = int(m[1]), int(m[2]), float(m[3]), int(m[4]); nmax = 4000
    cuts = []; k = float(K1)
    while k <= nmax:
        if not cuts or int(k) > cuts[-1]: cuts.append(int(k))
        k *= rho
    if "nmax" in m[5]: surv.append((q, K1, rho, len(cuts) / q))
    else: fail.append((q, K1, rho, lo, bisect.bisect_right(cuts, lo) / q, bisect.bisect_right(cuts, lo + 1) / q))
print("fail", len(fail), "surv", len(surv))
print("a(lo) range:", min(f[4] for f in fail), max(f[4] for f in fail))
print("a(lo+1) range:", min(f[5] for f in fail), max(f[5] for f in fail))
print("a(lo)>2.25:", [f for f in fail if f[4] > 2.25])
print("a(lo+1)>2.25:", [f for f in fail if f[5] > 2.25])
print("a(lo+1)>3:", [f for f in fail if f[5] > 3])
print("surv a(nmax) range:", min(s[3] for s in surv), max(s[3] for s in surv))
print("surv with a>1.5:", [s for s in surv if s[3] > 1.5])
for f in fail: print(f)
