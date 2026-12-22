"""Cross-check of the type-count ILP by a LITERAL SAT encoding (variables x[i][v] = point v in set A_i),
no use of the type reduction.  Small families only."""
import sys, time, random, itertools
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
from finite_common import *


def sat_bad_seven(n1, n2, k, S, budget=200000):
    n = n1 + n2
    top = 7 * n
    x = lambda i, v: i * n + v + 1
    clauses = []
    for i in range(7):
        sel = []
        for a in S:
            top += 1; s = top; sel.append(s)
            if n1 > 0:
                enc = CardEnc.equals(lits=[x(i, v) for v in range(n1)], bound=a, top_id=top, encoding=EncType.seqcounter)
                top = max(top, enc.nv)
                clauses += [cl + [-s] for cl in enc.clauses]
            elif a != 0:
                clauses.append([-s])
            if n2 > 0:
                enc = CardEnc.equals(lits=[x(i, v) for v in range(n1, n)], bound=k - a, top_id=top, encoding=EncType.seqcounter)
                top = max(top, enc.nv)
                clauses += [cl + [-s] for cl in enc.clauses]
            elif k - a != 0:
                clauses.append([-s])
        clauses.append(sel)
    for u in range(n):
        for v in range(u, n):
            ms = []
            for i in range(7):
                top += 1; m = top; ms.append(m)
                clauses.append([-m, -x(i, u)]); clauses.append([-m, -x(i, v)])
            clauses.append(ms)
    # weak symmetry breaking: none (keep it literal)
    with Glucose4(bootstrap_with=clauses) as sol:
        sol.conf_budget(budget)
        res = sol.solve_limited()
        if res is None:
            return "unknown"
        if res:
            model = set(l for l in sol.get_model() if l > 0)
            A = [set(v for v in range(n) if x(i, v) in model) for i in range(7)]
            assert literal_bad(n1, n2, k, set(S), A)
            return "yes"
        return "no"


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    budget = float(sys.argv[2]) if len(sys.argv) > 2 else 120
    T0 = time.time(); agree = {"yes": 0, "no": 0}; dis = []
    while time.time() - T0 < budget:
        k = rng.randint(2, 4)
        n1 = rng.randint(0, 8); n2 = rng.randint(0, 8 - n1)
        lo, hi = max(0, k - n2), min(k, n1)
        if lo > hi or n1 + n2 > 8: continue
        S = sorted(set(rng.sample(range(lo, hi + 1), rng.randint(1, hi - lo + 1))))
        a = bad_seven(n1, n2, k, S, 60, 1)[0]
        b = sat_bad_seven(n1, n2, k, S)
        if b == "unknown": agree["sat-unknown"] = agree.get("sat-unknown", 0) + 1
        elif a == b: agree[a] += 1
        else: dis.append((n1, n2, k, S, a, b))
    print("ILP vs literal SAT: agreements", agree, "disagreements", dis, "time %.0fs" % (time.time() - T0))
