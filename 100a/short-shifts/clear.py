"""Integer/rational endpoint for the short-shift supplement, given finite cap."""
from fractions import Fraction as F
from math import isqrt,prod
import sys
def need(ok):
    if not ok:raise ArithmeticError
def atanbound(q,n):
    return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
# Machin formula, using an even and an odd partial sum, respectively.
pi=F(314159265,10**8)
need(pi<16*atanbound(5,8)-4*atanbound(239,3))
T,m=3960,128
rows=[(535,34593422,16850076694),(22910,25211532,1998059070),(23552,25205756,4975406960)]
need(F(4,3)-F(89,500)>0 and (F(4,3)-F(89,500))**2>F(4,3))
need(6*F(53,51)**3*F(53,52)+F(53,51)**2*F(53,52)+F(51**3*1295*500,535*T**2*89)<F(81,10)<46*F(89,500))
gain=0
for q,A,lam in rows:
    s=F(isqrt(q*10**20)+1,10**10)
    need(s*s>q)
    mean=pi*prod(F(2*j+1,2*j) for j in range(1,m))/(2*T*s)
    gain+=lam*(1-2*F(A,10**8))*F(2,3)*(mean*(1-F(46*(6*m+3),q*T*T)))
inc=gain.numerator//gain.denominator
print('increment',inc,'fraction of next unit in millionths, rounded down',int((gain-inc)*10**6))
def clear(B):
    L=10**12
    a=19725641835-19724771957
    b=1000000000003-19725641835+inc
    def P(n):return (a*n+b*L)*n-B*L*L
    lo,hi=L//2,L
    need(P(lo)<0<P(hi))
    while hi-lo>1:
        k=(lo+hi)//2
        if P(k)>0:hi=k
        else:lo=k
    need(P(lo)<0<P(hi))
    print('polynomial',a,b,-B,'endpoint',hi,'over',L,'signs',P(lo),P(hi))
if __name__=='__main__':
    for B in sys.argv[1:]:clear(int(B))
