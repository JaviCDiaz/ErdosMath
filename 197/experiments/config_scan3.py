"""Macroscopic test with *progression links* (Lemma 6.12 / Theorem 6.13 / Corollary 6.14 of the note).
Heuristic: runs are real intervals, the margins Z of the theorems are ignored, links are found by sampling.

Links between two runs I < I' of one class:
  exact alpha/beta test: distance(I, I') < max(|I|, |I'|) (relative slack MARG), or
  progression link of order s, 1 <= |s| <= SMAX: for sample points t in I, v in I' (d = v - t) the progression
  x_k = t + k d stays in the class from (x_0, x_1) up to a pair (x_s, x_{s+1}) lying in ONE run (interior points,
  relative margin MARG).   s = +-1: alpha/beta of Thm 6.3;  s = +-2: gamma/delta of Thm 6.9.
Components = connected components of the link graph of each class.  Forbidden configurations:
  Cn (n >= 1): y, 2y, ..., (n+1)y interior points of the class with comp(n y) == comp((n+1) y)   (Cor. 6.14;
               C1 = W of Thm 6.3, C2 = C123, C3 ~ C1234 of Cor. 6.10)
  B : a boundary a (first point of run R, previous run R-) such that the stretch just below 2a lies in a run T
      with comp(T) == comp(R) if T has the class of R, or comp(T) == comp(R-) otherwise   (Cor. 6.6b / 6.14)
  S2: y, 2y interior points of the class and a point t of the run of y such that 4y - t is an interior point of
      the class with comp(run of 4y - t) == comp(run of 2y)                              (Cor. 6.17; option S2)
Reads patterns ('k=.. P=.. widths=..') from stdin.
usage: python config_scan3.py [SMAX] [NMAX] [noB] [S2] < patterns"""
import sys, math, bisect, collections
from config_scan import boundaries

def components(pos, SMAX, G=11, marg=0.002):
    nruns = len(pos) - 1
    def inside(x):
        i = bisect.bisect_right(pos, x) - 1
        if not (0 <= i < nruns): return None
        a, b = pos[i], pos[i + 1]
        return i if (x - a >= marg * (b - a) and b - x >= marg * (b - a)) else None
    par = list(range(nruns))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    def prog(t, v, c):
        d = v - t
        for sgn in (1, -1):
            prev = v if sgn == 1 else t
            rprev = inside(prev)
            for _ in range(SMAX):
                x = prev + sgn * d
                if x <= pos[1] or x >= pos[-2]: break
                r = inside(x)
                if r is None or r % 2 != c: break
                if r == rprev: return True
                prev, rprev = x, r
        return False
    for i in range(nruns):
        a0, b0 = pos[i], pos[i + 1]
        for j in range(i + 2, nruns, 2):
            a2, b2 = pos[j], pos[j + 1]
            if a2 > 3 * b0: break
            if find(i) == find(j): continue
            ok = SMAX >= 1 and (a2 - b0) < (1 - marg) * max(b0 - a0, b2 - a2)
            if not ok:
                for gu in range(G):
                    t = a0 + (b0 - a0) * (gu + 0.5) / G
                    if any(prog(t, a2 + (b2 - a2) * (gv + 0.5) / G, i % 2) for gv in range(G)):
                        ok = True; break
            if ok: par[find(i)] = find(j)
    return inside, find

def classify3(widths, SMAX=6, NMAX=6, useB=True, grid=3000, useS2=False, T=25):
    pos = boundaries(widths); nruns = len(pos) - 1
    inside, find = components(pos, SMAX)
    found = set()
    span = 2.0 ** (2 * sum(widths)); y0 = 64.0
    for k in range(grid):
        y = y0 * span ** (k / grid)
        r = inside(y)
        if r is None: continue
        prev = r
        for n in range(1, NMAX + 1):
            x = (n + 1) * y
            if x >= pos[-2]: break
            q = inside(x)
            if q is None or q % 2 != r % 2: break
            if find(prev) == find(q): found.add("C%d" % n)
            prev = q
        q = inside(2 * y)
        if useS2 and "S2" not in found and q is not None and q % 2 == r % 2:
            a, b = pos[r], pos[r + 1]
            for i in range(T):
                mu = 4 * y - (a + (b - a) * (i + 0.5) / T)
                if mu >= pos[-2]: continue
                w = inside(mu)
                if w is not None and w % 2 == r % 2 and find(w) == find(q): found.add("S2"); break
    if useB:
        lo = bisect.bisect_left(pos, 64.0)
        for i in range(lo, nruns):
            a = pos[i]
            if 2 * a >= pos[-3]: break
            x = 2 * a * (1 - 1e-9)
            T = bisect.bisect_right(pos, x) - 1
            if x - pos[T] < 1e-4 * (pos[T + 1] - pos[T]): continue      # stretch below 2a too short
            R = i if T % 2 == i % 2 else i - 1
            if find(T) == find(R): found.add("B")
    return found

if __name__ == "__main__":
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    useB = "noB" not in sys.argv; useS2 = "S2" in sys.argv
    cnt = collections.Counter(); n = 0; rem = []
    for line in sys.stdin:
        line = line.strip()
        if not line.startswith("k="): continue
        ws = [float(t) for t in line.split("widths=")[1].split(",")]
        f = classify3(ws, smax, nmax, useB, useS2=useS2); n += 1
        cnt["excluded" if f else "none"] += 1
        for name in f: cnt[name] += 1
        if not f: rem.append(line)
    print(f"SMAX={smax} NMAX={nmax} B={useB} S2={useS2} patterns: {n}", dict(sorted(cnt.items())))
    for r in rem: print("  not excluded:", r)
