"""Enclose the normalized integral and the two overlap estimates using integers."""
from fractions import Fraction as F
from math import isqrt, factorial, ceil
from itertools import permutations
from pathlib import Path
import json,hashlib,runpy,sys

def need(ok,what):
    if not ok: raise ValueError(what)

def atan(q):
    a=sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(40))
    return a,a+F(1,81*q**81)
def enclose():
    a,b=atan(5); c,d=atan(239)
    scale=10**48
    p=int((16*a-4*d)*scale)
    need(16*b-4*c<F(p+1,scale),'pi enclosure')
    return F(p,scale),F(p+1,scale)

def origins(w):
    p=q=0
    for i,j,k,v in w['q_int']:
        a=v*len(set(permutations([i,j,k])))
        for r in (i,j,k): a*=factorial(2*r)//factorial(r)
        p+=a
        q+=(-1)**(i+j+k)*a
    need(p>0 and q>0,'positive origins')
    return p,q
def extremes(rows,g,w):
    need((w['D'],w['s_num'],w['s_den'])==(21,8,9),'scale')
    p,q=origins(w)
    print('origins in integer units',p,q)
    l,h=enclose()
    def base(pi,upper):
        num=F(8,3)*F(8,9)**3*F(p,q)
        m=10**44
        root=isqrt(int(pi**3*m*m))
        return num*m/(root+int(not upper))
    low,up=base(h,False),base(l,True)
    n=sum(sum((2*j+1)*v for j,v in enumerate(row))**2 for row in rows)
    ss=sum(v*v for row in rows for v in row)
    print('sum squared moments, squared entries',n,ss)
    y=F(2*ss,10*10**10)
    x=F(8*n,(200*10**5)**2)
    def lin(b,pi): return b*(1-g*(F(27,196)*pi*x-y))
    def ratio(b,pi): return (1+g*y)/(1/b+g*x*pi*F(3,8))
    def show(label,z):
        print(label,*[ceil(z*10**i) for i in (9,10,12,15,18)])
    print('ceilings in units 1e-9, 1e-10, 1e-12, 1e-15, 1e-18')
    show('base',up)
    b0=F(w['bound_num'],w['bound_den'])
    show('JSON linear',lin(b0,l))
    b1=F(367352766152,10**12)
    show('base12 linear',lin(b1,l))
    show('base12 ratio coarse pi',ratio(b1,F(314159265,10**8)))
    show('exact linear',lin(up,l))
    show('exact ratio',ratio(up,l))
    need(ceil(low*10**18)==ceil(up*10**18) and up<b1,'base')
    need(ceil(ratio(low,h)*10**18)==ceil(ratio(up,l)*10**18),'rounding')
    need(F(18,49)<ratio(low,h)<ratio(up,l)<F(367351642065,10**12),'final')
    if g==F(97,10**9): need(ratio(up,l)<F(367351483369992338,10**18),'filed bound')
    print('floor gap times 1e18',int((ratio(low,h)-F(18,49))*10**18))
if __name__=='__main__':
    data=Path('witness.json').read_bytes()
    need(hashlib.sha256(data).hexdigest()=='756dd860576395f1256514e0d889ddd025102db5537669537131870f574c444e','wrong input')
    o=runpy.run_path('ordered.py')
    print('Original multiplier, 85 billionths')
    extremes(o["rows"],F(17,200000000),json.loads(data))
    print('Final multiplier, 97 billionths')
    extremes(o["rows"],F(97,10**9),json.loads(data))
