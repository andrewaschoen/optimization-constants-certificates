"""Rational local test for an endpoint corner and two opposite placements.
Usage: python3 -B fold.py A1.txt output.json [4 5 13 10 9]
Needs the independently verified cycle in output.json, produced by find.py.
"""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
import sys,json
from check import verify,require,dot,det,delta as sub,trunc

def plus(a,b):return a[0]+b[0],a[1]+b[1]
def mul(k,p):return k*p[0],k*p[1]
def rot(p):return -p[1],p[0]
def norm(p):return dot(p,p)
def add(ps):return tuple(map(sum,zip(*ps))) if ps else (0,0)
def args():
    return tuple(map(int,sys.argv[3:])) if len(sys.argv)>3 else (4,5,13,10,9)
def make(file,idx):
    S=[list(map(int,s.split())) for s in open(file) if s.strip()]
    n=S.pop(0)
    require(n==[len(S)] and len(set(idx))==5 and min(idx)>=0 and max(idx)<len(S))
    N=[tuple(t[:2])for t in S];b=[F(t[2],100) for t in S]
    a,c,f,g,h=idx
    def reflect(i,p):return plus(p,mul(2*(b[i]-dot(N[i],p))/norm(N[i]),N[i]))
    V=mul(1/F(det(N[a],N[c])),rot(sub(mul(b[c],N[a]),mul(b[a],N[c]))))
    P=mul(b[f]/norm(N[f]),N[f])
    def support(t):
        U=plus(P,mul(t,rot(N[f])))
        Z=plus(U,V)
        W0=reflect(g,U);W1=sub(Z,reflect(h,U))
        return U,W0,sub(W1,W0)
    Z0=support(0)[2];Z1=sub(support(1)[2],Z0)
    require(norm(Z1)>0)
    t=-dot(Z0,Z1)/norm(Z1)
    U,W,Z=support(t)
    L=norm(Z)
    require(dot(Z,Z1)==0)
    m=plus(U,V)
    s=(b[g]-dot(N[g],W))/dot(N[g],Z)
    t=(dot(N[h],sub(m,W))-b[h])/dot(N[h],Z)
    require(0<s<t<1)
    X=plus(W,mul(s,Z));Y=plus(W,mul(t,Z))
    A=[U,X,Y,V]
    D=lcm(*(z.denominator for p in A for z in p))
    B=[[int(D*x),int(D*y)] for x,y in A]
    return N,b,A,L,s,t,2*D,B
def check(file,idx,rec):
    N,b,A,L,s,t,D,B=make(file,idx)
    print('squared unfolded length',L,'unit cost squared',trunc(1/L),flush=True)
    require(0<L<4 and rec['den']==D and rec['path']==B)
    z=verify(file,rec)
    print('actual unit cost squared',trunc(4*z/L),flush=True)
    require(z==F(1,4))
    a,c,f,g,h=idx
    U,X,Y,V=A
    legs=[mul(1/q,sub(A[j+1],A[j])) for j,q in enumerate((s,t-s,1-t))]
    require(all(norm(e)==L for e in legs))
    force=[mul(-1,legs[0]),sub(legs[0],legs[1]),sub(legs[1],legs[2]),legs[2]]
    require(det(sub(V,U),N[f])!=0)
    require(all(det(p,q)!=0 for p,q in combinations(N,2)))
    M=plus(U,V)
    endpoint=[[],[]]
    total=F(0)
    for sign,k,r in [(1,g,1),(-1,h,2)]:
        tag={a:3,c:3,f:0,k:r} if sign==1 else {a:0,c:0,f:3,k:r}
        placed=A if sign==1 else [sub(M,p) for p in A]
        for i,n in enumerate(N):
            for j,p in enumerate(placed):
                require(dot(n,p)==b[i] if tag.get(i)==j else dot(n,p)<b[i])
        rows=[]
        for T in combinations(tag,3):
            w={i:det(N[T[j-2]],N[T[j-1]]) for j,i in enumerate(T)}
            if max(w.values())<0:w={i:-v for i,v in w.items()}
            if min(w.values())<=0:continue
            den=sum(w[i]*b[i]for i in T);require(den>0)
            W={i:w.get(i,0)/den for i in tag}
            slope=sum(W[i]*dot(N[i],rot(mul(sign,A[tag[i]])))for i in tag)
            rows.append((slope,W))
        require(len(rows)==2)
        (v,w),(u,x)=rows
        require(v*u<0)
        p={i:(u*w[i]-v*x[i])/(u-v) for i in tag}
        R=mul(sign*p[k],N[k])
        q=dot(force[r],R)/norm(R)
        require(q>0 and mul(q,R)==force[r])
        total+=q
        for i,j in tag.items():
            if i!=k:endpoint[j//3].append(mul(sign*q*p[i],N[i]))
    require(total==L)
    for j,F0 in enumerate(endpoint):
        require(add(F0)==force[j*3])
        mx=max(norm(add(p))/L for k in (1,2) for p in combinations(F0,k))
        print('largest proper endpoint force squared',j,trunc(mx),flush=True)
        require(mx<1)
    print('PASS LOCAL',file,idx,'squared unit threshold',1/L)
if __name__=='__main__':check(sys.argv[1],args(),json.load(open(sys.argv[2])))
