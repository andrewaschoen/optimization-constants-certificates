"""Dual-cycle persistence. Exact rational arithmetic, relative side offsets.
Usage: python3 -Bs cone.py A1.txt A1.json [4 5 13 10 9]"""
from fold import *
from math import isqrt
def run(file,idx,record):
    N,b0,A0,L2,s0,t0,D,B=make(file,idx)
    require(all(z>0 for z in b0))
    require(record['den']==D and record['path']==B and verify(file,record)==F(1,4))
    a,c,f,g,h=idx
    require(all(det(N[T],N[Q])!=0 for T,Q in combinations(idx,2)))
    w=[det(N[c],N[f]),det(N[f],N[a]),det(N[a],N[c])]
    require(min(w)>0 or max(w)<0)
    m=len(N)
    def fold(b,d=None):
        def refl(i,p):return plus(p,mul(2*(b[i]-dot(N[i],p))/norm(N[i]),N[i]))
        V=mul(1/F(det(N[a],N[c])),rot(sub(mul(b[c],N[a]),mul(b[a],N[c]))))
        P=mul(b[f]/norm(N[f]),N[f])
        def ray(t):
            U=plus(P,mul(t,rot(N[f])))
            M=plus(U,V);W=refl(g,U)
            return U,W,sub(sub(M,refl(h,U)),W)
        e=ray(0)[2];u=sub(ray(1)[2],e)
        U,W,Z=ray(-dot(u,e)/norm(u))
        if d is None:return Z
        require(det(Z,d)==0)
        r=dot(Z,d)/norm(d)
        s=(b[g]-dot(N[g],W))/dot(N[g],d)
        t=(dot(N[h],sub(plus(U,V),W))-b[h])/dot(N[h],d)
        return [U,plus(W,mul(s,d)),plus(W,mul(t,d)),V],s,t-s,r-t,r
    d=fold(b0)
    require(norm(d)==L2)
    require(fold(b0,d)==(A0,s0,t0-s0,1-t0,F(1)))
    bounds=[]
    def positive(z,tag):
        z=list(z);v=sum(z)
        require(v>0)
        bounds.append((v/sum(map(abs,z)),tag))
    def condition(z,zero,name):
        if zero:require(all(t==0 for t in z))
        else:positive(z,name)
    basis=[[b if i==j else F(0) for j,b in enumerate(b0)]for i in range(m)]
    data=[fold(b,d)for b in basis]
    for j in range(1,4):positive((v[j]for v in data),'leg')
    cost=[v[-1]for v in data]
    require(sum(cost)==1)
    for i in range(m):
        for j in range(4):
            for hand in (1,-1):
                tag=({a:3,c:3,f:0,g:1} if hand==1 else {a:0,c:0,f:3,h:2})
                z=[]
                for b,(A,*_) in zip(basis,data):
                    p=A[j] if hand==1 else sub(plus(A[0],A[-1]),A[j])
                    z.append(b[i]-dot(N[i],p))
                condition(z,tag.get(i)==j,'contact')
    def vec(row,b,X):
        n=[N[i]for i in row[:3]];p=[X[j]for j in row[3:]]
        w=[det(n[i-2],n[i-1])for i in range(3)]
        if w[0]<0:w=[-u for u in w]
        require(min(w)>0)
        return (sum(w[i]*dot(n[i],p[i]) for i in range(3)),
                sum(w[i]*det(p[i],n[i]) for i in range(3))),sum(w[i]*b[row[i]]for i in range(3))
    G=[]
    for r in record['cycle']:
        v,k=vec(r,b0,A0);require(k>0)
        G.append((mul(1/k,v),[vec(r,b,A[0])for b,A in zip(basis,data)]))
    signs=[]
    for (p,X),(r,Y) in zip(G,G[1:]+G[:1]):
        n=rot(sub(p,r))
        a2=norm(n);require(a2>0 and dot(n,p)>0)
        if dot(n,p)**2==a2:
            require(n[1]==0);z=abs(n[0]);signs.append(1 if n[0]>0 else -1)
            for T in (X,Y):require(all(dot(n,v)==z*h for v,h in T))
        else:
            require(dot(n,p)**2>a2)
            K=10**70;z=F(isqrt(int(a2*K*K))+1,K)
            require(z*z>a2)
            for T in (X,Y):positive((dot(n,v)-z*h for v,h in T),'cycle')
    require(set(signs)=={-1,1})
    ratio,where=min(bounds)
    print('contacts, cycle signs, constraints',idx,signs,len(bounds))
    print('only angles 0 and pi. squared base length',L2)
    print('length ratio coefficients',[(i,str(x)) for i,x in enumerate(cost) if x])
    print('certified relative box parts per billion',int(ratio*10**9),'first limit',where)
    print('PASS CONE',file)
if __name__=='__main__':run(sys.argv[1],args(),json.load(open(sys.argv[2])))
