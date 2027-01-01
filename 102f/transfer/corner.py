"""Author-side check of the corner inequality asked about in 102f, §§7.3–8.1.
Exact rational bounds. No input files or third-party packages. Python 3.
"""
from fractions import Fraction as F
from itertools import permutations
def pos(t): return max(F(0),t)
def H(y): return max(F('.015'),F('.103')-y/8)
def charge(a,b,c):
    # Upper bound by dropping both .07 truncations. Jointly convex.
    return pos(F(1,2)-2*min(a,c))**2/3+max(pos(F(1,2)-min(a,b))**2/3,F('.04')-(a+b-c)/10)
D=F(4,27)+F('.0955')
def bound(A,left,right,lo,hi):
    S=(left,right); X=(lo,hi)
    def g(s,x):
        a=A(s)
        return D+H(a-s)-charge(a,s*x,s*(1-x))
    Z=[[g(s,x) for x in X] for s in S]
    M=[]
    # Polynomial ac(b+1/6) = A(s)s^2 x(1-x) + A(s)s(1-x)/6.
    for i in range(4):
        p,q=[F(0)]*2
        for u,v,w in permutations([right]*i+[left]*(3-i)):
            p+=A(u)*v*w/6
            q+=A(u)*v/36
        for j in range(3):
            x,y=[hi]*j+[lo]*(2-j)
            product=p*(x*(1-y)+y*(1-x))/2+q*(2-x-y)/2
            envelope=sum(Z[u][v]*wi*wj for u,wi in enumerate((3-i,i)) for v,wj in enumerate((2-j,j)))/6
            M.append(envelope-product)
    return min(M)
def check(label,A,left,right):
    stack=[(left,right,F(0),F(1),0)]
    seen=leaves=depth=0
    margin=F(1)
    area=F(0)
    while stack:
        l,r,u,v,d=stack.pop()
        seen+=1
        if seen>20000 or d>32:raise RuntimeError(('inconclusive',label,l,r,u,v))
        m=bound(A,l,r,u,v)
        if m>F(1,100000):
            leaves+=1
            margin=min(margin,m);depth=max(depth,d);area+=(r-l)*(v-u)
        elif r-l>=v-u:
            mid=(l+r)/2;stack.extend([(l,mid,u,v,d+1),(mid,r,u,v,d+1)])
        else:
            mid=(u+v)/2;stack.extend([(l,r,u,mid,d+1),(l,r,mid,v,d+1)])
    if seen!=2*leaves-1 or area!=right-left: raise ValueError('partition')
    print(label, 'leaves',leaves,'max depth',depth,'margin',margin,'floor x10^9',10**9*margin.numerator//margin.denominator)
u=F('.37');w=F('.704');t=1-w/2;z=1+u/2
if H(w)!=F('.015') or 2-2*t!=w:raise ValueError('kink')
for case in [('zero',lambda s:F(0),F(0),u),('low',lambda s:s-u,u,z),
             ('kink',lambda s:s+w,F(0),t),('high1',lambda s:2-s,F(0),t),('high2',lambda s:2-s,t,z)]:
    check(*case)
print('All five rectangles passed')
