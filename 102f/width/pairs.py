"""Rational supplement. Requires the degree-42 proof and the guarded inner PASS."""
import ast
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path

def need(b,*msg):
    if not b:
        raise ArithmeticError(msg)

src=Path('ordered.py').read_bytes()
need(sha256(src).hexdigest()=='54267634b49232a7088c9487c8443ab2be896b56760d5a068be1b5cd10ed281f','input')
rows,=[ast.literal_eval(n.value) for n in ast.parse(src).body
       if isinstance(n,ast.Assign) and any(getattr(x,'id',None)=='rows' for x in n.targets)]
need(len(rows)==4 and all(len(row)==36 for row in rows),'rows')
# Direct integration of the triangle inequalities when 10r is an integer.
# Endpoints and right derivative determine each quadratic Bernstein triple.
def knot(k):
    left=der=0
    for row in rows:
        def prefix(n):return sum(row[:n])
        def w(n):return row[n] if 0<=n<len(row) else 0
        for i,a in enumerate(row):
            left+=a*(prefix(i+k)+prefix(i+1+k)-prefix(abs(i-k))-prefix(abs(i+1-k)))
            der+=a*(w(i+k)+(w(i-k) if i>=k else -w(k-i-1)))
    return left,der
L={}
scale=200*10**10
for j in range(20,35):
    a,d=knot(j)
    r,e=knot(j+1)
    need(a+d==r-e,'C1',j)
    L[j]=tuple(Q(p,scale) for p in (a,a+d,r))
    print('bin',j,'minimum scaled ordinate',min(a,a+d,r))

D=Q('2.6')
c=Q('0.4491003')
need(c==97*Q('3.036')*Q('.00305')/2,'constant')
def h(r):return max(0,1-r/D)**2*(1+r/(2*D))
def f(r,t=0):return 2*h(r)-c*(1/r**3+2*t/r)
need(min(min(L[j]) for j in range(20,26))>=Q('3.036'),'prefix')
need(12/D**3>c*(Q(12,32)+Q('0.6')/8),'convex')
need(f(Q('2.309'))<0 and f(D)<0,'cut')
need(-3/D+3*Q('2.309')**2/D**3+3*c/Q('2.309')**4<Q('-.196'),'derivative')
need(Q('2.309')**2<4+Q(4,3) and Q('1.155')**2>Q(4,3),'projection')
bands=[('2.1','.15'),('2.12','.1'),('2.16','.047'),('2.181','.016'),('2.19','.0028'),('2.6','0')]
l=Q(2)
for b,t in bands:
    b,t=Q(b),Q(t)
    need(b>l and 0<=t<=Q('.15') and Q(64,81)>Q(1,8)+t,'band')
    if t:
        for j in (20,21):
            A,B,C=L[j]
            if j>=10*b: continue
            v=min(Q(1),10*b-j)
            need(C-2*B+A>=0 and max(A,B,C)<=Q('3.5'),'shape')
            need(20*((B-A)*(1-v)+(C-B)*v)<=-7*b*t,'slope',j,b)
    need(max(f(l,t),f(b,t))<Q('.03'),'single',l,b)
    l=b
need(l==D,'last')
# At t in [i/n,(i+1)/n] use lower radii at the two different endpoints.
n=10000
def lower_radius(j):
    return Q(isqrt((4*n*n+j*j)*10**16),n*10**8)
mx=Q(0)
for i in range(1550):
    u,v=lower_radius(n-i-1),lower_radius(n+i)
    need(u>=2 and v>=2,'radii')
    if v>=Q('2.309'): continue
    mx=max(mx,f(u)+f(v))
need(mx<Q('.033'),'paired',mx)
print('paired upper in millionths, rounded up',-((-mx*10**6)//1))

need(3*2309**2<16*10**6 and Q('3.5')**2>12,'inner range')
for lo,hi,z,m in [('2.309','2.33','3.15',27),('2.33','2.4','3.15',27),
                  ('2.4','2.6','3.15',27),('2.6','3','2.79',27),('3','3.5','1.18',216)]:
    lo,hi,z=map(Q,(lo,hi,z))
    for j in range(20,35):
        if j<10*hi and j+1>10*lo:
            need(min(L[j])>=z,'inner radial',j)
    need(Q('.04')*z/hi>2*h(lo)+Q('.48')/m,'inner price',lo)
rho=Q(27,196)
need(2-2/(rho*Q('3.14159')*D**3/6)>Q('.42237'),'ball')
need(2-2/(8*rho)==Q(5,27),'cube')
need(Q('.367351')/Q('1.000003')>Q('.3673'),'ratio')
gain=2*Q('.42237')+Q('.48')*Q(5,27)-6*Q('.033')
result=Q('.367351483369992338')-Q('.3673')*gain/10**9
ceil=Q('.367351483099795848')
need(ceil-Q(1,10**18)<result<ceil and Q(18,49)<result,'decimal')
need(ceil*Q(5,2)==Q('.918378707749489620'),'cuboctahedron')
print('loss in billionths',gain,'upper in 1e-18',ceil*10**18)
print('paired arithmetic passed')
