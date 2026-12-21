import sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class, check_class
from lazy import solve_lazy, check
def go(X, Y, I, label):
    S=sorted(set(X)|set(I)); Xs=set(X); Ys=set(Y)
    look=lambda u,v: u in Xs and v in Ys
    r=solve_class(S,look)
    forced=[(x,y) for x in X for y in Y]
    r2=solve_lazy(S,forced)
    if r is not None: check_class(r,look)
    if r2 is not None: check(r2,S,forced)
    print(label, "eager orderable=",r is not None, "lazy orderable=", r2 is not None, flush=True)
go([1], range(50,110), range(50,218), "X={1} only (hyp iii fails: one residue)")
go([1,3], range(50,110), range(50,218), "X={1,3} (same parity)")
go([2,4], range(50,110), range(50,218), "X={2,4} (same parity)")
go([1,2], range(50,110), range(50,150), "X={1,2}, I too short to contain 2Y-X (I=[50,149])")
go([1,2], range(50,110), range(50,110), "X={1,2}, I=Y only")
go([], range(50,110), range(50,218), "no X")
