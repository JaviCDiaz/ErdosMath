import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import importlib, io, contextlib
# reuse run() from thm63_m1 without re-running its instance list
src = open("thm63_m1.py").read().split("Z=60\n# 1.")[0]
exec(src)
Z=60
def inst(X, P, label, below=0):
    X=sorted(X); Y=range(P,P+Z); lo=min(P, 2*P-max(X))-below; hi=2*(P+Z-1)-min(X)
    return run(X, Y, range(lo,hi+1), label=label)
inst({1,40}, 41, "X={1,40} adjacent")
inst({1,100}, 101, "X={1,100}")
inst({7,100}, 150, "X={7,100}")
inst({2,31}, 90, "X={2,31}")
inst({1,2,3}, 64, "X={1,2,3}")
inst({10,11}, 200, "X={10,11} far", below=0)
inst({1,2}, 120, "I extends 100 below Y", below=100)
