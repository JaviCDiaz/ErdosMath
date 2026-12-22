"""Instrument the author's search (without modifying it): log every call to general_bad_seven during the
two-block g=12 scan, i.e. the families with no Fano-type bad seven, and the non-Fano seven that was found."""
import sys, itertools
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), ".."))
import profile_search as PS
import general_check as GC
import exact_verify as EV

orig = GC.general_bad_seven
log = []
cur = {}
def wrapped(P, g, u, **kw):
    sev, types = orig(P, g, u, **kw)
    log.append((tuple(str(x) for x in u), list(P), None if sev is None else [P[p] for p in sev], types))
    return sev, types
GC.general_bad_seven = wrapped

g = 12
only = [tuple(map(int, a.split(","))) for a in sys.argv[1:]]
for us in itertools.combinations_with_replacement(range(4, 25), 2):
    if only and us not in only: continue
    u = [Fr(x, g) for x in us]
    if sum(u) <= Fr(7, 4): continue
    n0 = len(log)
    st, it, P = PS.search(g, Fr(3, 4), u, verbose=False)
    for (uu, P, sev, types) in log[n0:]:
        print(us, st, "family without Fano seven:", P, "tau", PS.tau(P, g, u))
        print("    non-Fano seven profiles:", sev)
        for D, ms in types or []:
            print("      type", format(D, "07b")[::-1], "(bit i = set i) masses", ms)
print("general calls:", len(log), "stats", PS.stats)
