import sys, bisect, random, re
sys.path.insert(0, "..")
from twocol import positions, two_colour, phi_int, first_unsat, verify, runs
from sweep_heights import make_key
def thr(cuts, nmax):
    key = lambda v: (bisect.bisect_left(cuts, v), phi_int(v))
    return first_unsat(lambda m: key, nmax)
# (A) Prop 4.2(i): colourings found for one cut
for K in (32, 64):
    cuts = [K]; key = lambda v: (bisect.bisect_left(cuts, v), phi_int(v))
    pos, order = positions(4000, key); col, ne = two_colour(4000, pos)
    print(f"one cut K={K}: n=4000 edges={ne} first stage colours={col[:K]} ; runs after cut (first 6): {runs(col)[:6]} ; full verify: {verify(4000, col, order)}")
    # trivial colouring by stage
    triv = "A" * K + "B" * (4000 - K)
    print("   colouring-by-stage is proper:", verify(4000, triv, order) is None)
# (B) Lemma 4.1 numeric test
random.seed(1); bad = 0; tested = 0
for _ in range(60):
    K1 = random.randint(2, 12); K2 = random.randint(2 * K1, 40)
    lo, hi = thr([K1, K2], 400)
    if hi is None: continue
    j = random.randint(1, 3); r = random.randrange(2 ** j)
    for d1 in range(2 ** j):
        for d2 in range(2 ** j):
            Kp = [2 ** j * K1 + r + d1, 2 ** j * K2 + r + d2]
            if (Kp[0] - r) // 2 ** j != K1 or (Kp[1] - r) // 2 ** j != K2: continue
            n2 = 2 ** j * hi + r
            key = lambda v, Kp=Kp: (bisect.bisect_left(Kp, v), phi_int(v))
            pos, _ = positions(n2, key); col, _ = two_colour(n2, pos); tested += 1
            if col is not None: bad += 1; print("LEMMA 4.1 VIOLATION", K1, K2, j, r, Kp, n2)
print("Lemma 4.1 numeric test: cases", tested, "violations", bad)
# (C) spot-check all failing rows of the sweeps: ok(lo) and not ok(lo+1)
def ok(n, key):
    pos, order = positions(n, key); col, _ = two_colour(n, pos)
    if col is not None: assert verify(n, col, order) is None
    return col is not None
mism = 0; cnt = 0
for line in open("../results/sweep_heights.txt"):
    m = re.match(r"q=\s*(\d+) K1=\s*(\d+) rho=([\d.]+): largest 2-colourable n = (\d+)(.*)", line)
    q, K1, rho, lo = int(m[1]), int(m[2]), float(m[3]), int(m[4])
    if rho == int(rho): rho = int(rho)
    cuts = []; k = float(K1)
    while k <= 3000: cuts.append(int(k)); k *= rho
    key = make_key(cuts, q)
    if "nmax" in m[5]:
        continue
    cnt += 1
    a, b = ok(lo, key), ok(lo + 1, key)
    if not (a and not b): mism += 1; print("MISMATCH", line.strip(), a, b)
for line in open("../results/sweep_q.txt"):
    m = re.match(r"q=(\d+) K1=(\d+) rho=([\d.]+): largest 2-colourable n=(\d+)(.*)", line)
    q, K1, rho, lo = int(m[1]), int(m[2]), float(m[3]), int(m[4])
    cuts = []; k = float(K1)
    while k <= 4000:
        if not cuts or int(k) > cuts[-1]: cuts.append(int(k))
        k *= rho
    key = make_key(cuts, q); cnt += 1
    a, b = ok(lo, key), ok(lo + 1, key)
    if not (a and not b): mism += 1; print("MISMATCH", line.strip(), a, b)
print("sweep spot-check: failing rows re-tested", cnt, "mismatches", mism)
