"""TwoBalls.md (2), inward Q table for the cut 7832. Integer bounds only."""
from bounds import *
from fastangles import sinl
if not __debug__:raise RuntimeError("Enable assertions")
def l(k):return L(k,1000)
def u(k):return U(k,1000)
def valid(W,M):
    w,y=W
    a,b=M
    if a>y:return True
    x=rl(sl(w)+2*a)
    tau=rl(max(0,sl(w)-su(b)))
    D=N+su(y)+2*b
    new=il(L(a,y))+E(w)+L(ml(sl(w)+a,x)+tau,D)
    if new+pl//2>U(784000,200000):return True
    g=pl-2*iu(up(y,2))
    return new-b+g+sinl(min(pl//2,g))>u(3949)
assert box('obtuse two-ball',[(l(1275),u(1550)),(0,u(1550))],valid)
print("784000 two-ball PASS")
