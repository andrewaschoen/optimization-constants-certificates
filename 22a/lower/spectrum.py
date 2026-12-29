"""Zonal Fourier transfer checked by direct Bernstein coefficients."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial as fact,comb
import runpy
J=runpy.run_path(str(Path(__file__).with_name('joint.py')))
val,pi,pkg,zero,bern,req,D=(J[k] for k in ('val','pi','pkg','zero','berncheck','req','D'))
def add(a,b):
    y=[zero]*max(len(a),len(b))
    for i,r in enumerate(a): y[i]=r
    for i,r in enumerate(b): y[i]=y[i]+r
    return y
def mul(a,b):
    y=[zero]*(len(a)+len(b)-1)
    for i,r in enumerate(a):
        if not r.mag():continue
        for j,t in enumerate(b):
            if t.mag(): y[i+j]=y[i+j]+r*t
    return y
def times(a,b):return [v*b for v in a]
def even(a):
    y=[zero]*(2*len(a)-1);y[::2]=a
    return y
def spectrum(pkg):
    M,a,c,s,h,alpha=[pkg[u] for u in ('Ms','a','c1_sub','s2','c2_sub','alpha_th')]
    def hflat(K):
        return times(even([val((-a*a*K*K)**n/((2*n+1)*(2*n+3)*fact(2*n+1))) for n in range(41)]),8*pi*a*c)
    K=F(9,4)
    req((2*pi*pi).r<val(M*K).l and 0<a<=1 and 0<c<1 and 0<h<=2 and s>0 and K*K/(4*s)<16 and alpha>F(1,2),'range')
    # power expansions in z=k/K
    H=add(hflat(K),even([val(h*(-K*K/(4*s))**n/fact(n)) for n in range(101)]))
    A=even([val((-K*K/4)**n/(fact(n)*fact(n+1))) for n in range(21)])
    S=[zero]
    for l in range(21):
        p=[]
        for n in range(21):
            # coefficient of u^(2j) in q_n is (-1)^(j+1) choose(n,j)/(2j-1).
            b=sum(F((-1)**(j+1)*comb(n,j)*(2*l+1)*fact(j)**2,(2*j-1)*fact(j-l)*fact(j+l+1)) for j in range(l,n+1))
            p.append(val(b*(-K*K/4)**n/(fact(n)*fact(n+1))))
        W=even(p)
        if l==0:
            W0=W
            continue
        T=times(mul(W,W),F((2*l-1)*(2*l+3),3))
        S=add(S,T)
        if l<=2:S=add(S,times(T[2:],1/(alpha*K*K)))
    B=2*pi*pi
    Z=add(mul(W0,W0),mul([val(-1),M*K/B],S))
    A2=mul(A,A)
    V=add(Z,times(A2,-1))
    req(V[0].mag()==0,'origin')
    Fpoly=add(add(times(V[1:],B/K),times(A2,M)),times(mul(H,Z),-1))
    for p in [Z,Fpoly]:
        bern(p,F(0),F(1),F(1,10**8))
    hh=hflat(F(8))
    req((2*pi*pi).l>val(2*M).r and a>=F(91,100) and F(1,1)/s>10, 'high range')
    # k in [2,8]: h exp(-k^2/(4s)) < 1/10000 for h<=2 and 1/s>10.
    hh[0]=hh[0]+val(F(1,10000))
    bern([B]+times(hh,-8),F(1,4),F(1),F(1,10**8))
    req((B-4*pi*c*(pi/2+val(3)/(8*a)**2)-val(F(8,10000))).l>0,'tail')
    print("Zonal transfer certified on [0,2.25], [2,8] and [8,infinity).")
if __name__=='__main__':spectrum(pkg)
