"""Small independent exact verifier. Usage: python3 -IB check.py shape.txt record.json"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys,json

def require(q):
    if not q:raise ValueError('rejected')
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def delta(a,b):return (a[0]-b[0],a[1]-b[1])
def trunc(q,n=18):
    a,b=divmod(int(q*(10**n)),10**n)
    return str(a)+'.'+str(b).zfill(n)+'...'
def verify(shape,d):
    H=list(map(int,Path(shape).read_text().split()))
    n=H[0];require(n>=3 and len(H)==1+3*n)
    S=[H[1+3*i:4+3*i] for i in range(n)]
    D=d['den'];X=d['path']
    require(type(D)==int and D>0 and len(X)>1)
    require(all(len(p)==2 and all(type(x)==int for x in p) for p in X))
    exceed=0
    for a,b in zip(X,X[1:]):
        v=delta(a,b);l=dot(v,v)
        require(l>0)
        exceed+=isqrt(l-1)+1
    require(exceed<=D)
    c,s,tx,ty=map(F,d['placement'])
    require(c*c+s*s>0)
    r2=1/(c*c+s*s)
    for x,y in X:
        Q=((c*x-s*y)/D+tx,(s*x+c*y)/D+ty)
        for w in S:require(100*dot(w,Q)<=w[2])
    def dual(row):
        require(len(row)==6 and all(type(i)==int for i in row))
        require(all(0<=i<n for i in row[:3]) and all(0<=i<len(X) for i in row[3:]))
        T=[S[i] for i in row[:3]];V=[X[i] for i in row[3:]]
        w=[det(T[i-2],T[i-1]) for i in range(3)]
        if w[0]<0:w=[-x for x in w]
        require(min(w)>0 and all(sum(w[i]*T[i][k] for i in range(3))==0 for k in range(2)))
        h=sum(w[i]*T[i][2] for i in range(3))
        require(h>0)
        return (F(100*sum(w[i]*dot(T[i],V[i]) for i in range(3)),D*h),
                F(100*sum(w[i]*det(V[i],T[i]) for i in range(3)),D*h))
    A=list(map(dual,d['cycle']));require(len(A)>=3)
    for a,b in zip(A,A[1:]+A[:1]):
        e=delta(b,a);z=det(a,b)
        require(z>0 and z*z>=r2*dot(e,e))
    return r2

if __name__=='__main__':
    q=verify(sys.argv[1],json.loads(Path(sys.argv[2]).read_text()))
    print('Squared minimum scale',q,'=',trunc(q))
