"""Referee's independent checker for witness_cn_cd_n.txt (line 1: colour string; line 2: repr of {'A': [...], 'B': [...]})."""
import sys, ast, re, glob, os
from fractions import Fraction
for path in sorted(glob.glob("../witness_*.txt")):
    m = re.match(r"witness_(\d+)_(\d+)_(\d+)\.txt", os.path.basename(path))
    c = Fraction(int(m[1]), int(m[2])); nfile = int(m[3])
    lines = open(path).read().splitlines()
    col = lines[0].strip(); d = ast.literal_eval(lines[1]); A, B = d["A"], d["B"]
    n = len(col); bad = []
    if n != nfile: bad.append("length mismatch")
    if sorted(A + B) != list(range(1, n + 1)): bad.append("not a partition of [1,n]")
    if any(col[v - 1] != "A" for v in A) or any(col[v - 1] != "B" for v in B): bad.append("colour string inconsistent")
    for L in (A, B):
        pos = {v: i for i, v in enumerate(L)}
        if len(pos) != len(L): bad.append("repeated element")
        for y in L:
            for x in L:
                if x < y:
                    z = 2 * y - x
                    if z in pos and (pos[x] < pos[y] < pos[z] or pos[z] < pos[y] < pos[x]): bad.append(("monotone AP", x, y, z))
        for u in L:
            for v in L:
                if v > c * u and not pos[u] < pos[v]: bad.append(("lag", u, v))
    print(os.path.basename(path), f"c={c} n={n} |A|={len(A)} |B|={len(B)}", "OK" if not bad else bad[:5])
