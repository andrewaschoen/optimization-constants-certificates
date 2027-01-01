"""Verifier B, O18. Independent construction, no imports from verifier A.
Fixed small exact arithmetic. Reuses the cited external multivariate inequalities.
"""

import json
from pathlib import Path
from fractions import Fraction as R
from math import comb as C, factorial as fac, lcm

def insist(x,what):
    if not x: raise ValueError(what)

def load(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_text())
c=load('radial')['cs_num']
a=load('gram_Q')
L=load('local')['A_L']
S=R(71289,2500)
T=R(9801,625)
H=2**40


def newpoly(v):
    # Direct inversion of the four-dimensional Laguerre basis
    return [R(c[k],2**48)-sum(v[i]*fac(i)*(-1)**k*C(i+1,k+1) for i in range(k,len(v))) for k in range(38)]

def unpack(co,sgn):
    return [sum(co[k]*sgn**k*C(k+1,j+1) for k in range(j,38))*R((-1)**j,fac(j)) for j in range(38)]

old=unpack([R(x,2**48) for x in c],1)

insist(sum((i+1)*(-1)**i*c[i] for i in range(38))==2**48,'old normalization')


def cheb(j):
    # Coefficients in s/S, not s
    if not j:return [R(1)]
    return [(-1)**(j-k)*4**k*R(j,j+k)*C(j+k,2*k) for k in range(j+1)]

def coeff(row,k):return row[k] if k<len(row) else 0

def at(row,x):return sum(u*x**j for j,u in enumerate(row))

def product(x,y):
    return [sum(x[i]*y[j-i] for i in range(max(0,j-len(y)+1),min(len(x),j+1))) for j in range(len(x)+len(y)-1)]
# Verify local A_Q against separately read A_L. Direct quadratic contractions.
diag=[R(0)]*12
for ell in range(12):
    n=6-ell//2
    insist(len(L[ell])==len(a[ell])==n,'block dimension')
    for i in range(n):
        insist(len(a[ell][i])==n and len(L[ell][i])==i+1,"A row dimensions")
        for j in range(n):
            v=a[ell][i][j]
            insist(v==sum(x*y for x,y in zip(L[ell][i],L[ell][j])),'A=LLt')
            for k,t in enumerate(product(cheb(i),cheb(j))):
                diag[ell+k]+=R((ell+1)*v,H**2)*t/S**(ell+k)
V=[[sum(R(coeff(L[0][j],i),H)*coeff(cheb(j),k) for j in range(6))/S**k for k in range(6)] for i in range(6)]
insist(R(81,128)*(old[0]+sum(row[0]**2 for row in V))==R(6062069374892843326501437,9671406556917033397649408),'old objective')
d=R(1020998811597,H)**2

def positivity(poly,pts,label,ray=False):
    # Möbius transform by two independent binomial expansions
    scale=lcm(*(x.denominator for x in poly))
    w=[int(x*scale) for x in poly]
    n=len(w)-1
    mn=None; count=0
    for left,right in zip(pts,pts[1:]+([None] if ray else [])):
        u=R(left)
        if right is not None:insist(R(right)>u,'bad mesh')
        r=u.denominator if right is None else lcm(u.denominator,R(right).denominator)
        A=int(u*r)
        h=1 if right is None else int((R(right)-u)*r)
        # r^n p((A+h y)/r) in y
        m=[h**j*sum(C(i,j)*A**(i-j)*w[i]*r**(n-i) for i in range(j,n+1)) for j in range(n+1)]
        if right is None:co=m
        else:co=[sum(m[j]*C(n-j,k-j) for j in range(k+1)) for k in range(n+1)]
        if min(co)<=0:raise ValueError((label,left,right,co.index(min(co))))
        count+=len(co)
        if right is not None:
            local=min(R(y,C(n,i)*scale*r**n) for i,y in enumerate(co))
            mn=local if mn is None else min(mn,local)
    print(label,count,'positive coefficients; finite lower floor x 1e9:',mn*10**9//1)

def upper(x):
    return 1/sum(x**i/fac(i) for i in range(45))

def audit(b,M,goal,Lwidth,p,f):
    z=[v[0]+y/2 for v,y in zip(V,b)]
    lin=[2*sum(v[i]*u for v,u in zip(V,z)) for i in range(6)]
    # Positive Taylor LOWER bound for exp(+s/2), used on the opposite side.
    E=[R(1,2**j*fac(j)) for j in range(33)]
    def test(q,grid,name,inside=False,peak=False):
        y=[-x-q*coeff(lin,i) for i,x in enumerate(p)]
        if inside:
            y[0]-=d*T/(T-9)
            y[1]+=d/(T-9)
        if peak:
            y[0]+=M*(1+9/Lwidth);y[1]-=M/Lwidth
        poly=product(y,E)
        for j,x in enumerate(diag): poly[j]-=q*q*x
        positivity(poly,grid,name)
    test(1,[9,9+Lwidth],'contact',True,True)
    test(1,[9+Lwidth,11,13,T],'inner',True)
    test(R(7,8),[T,'16.25'],'outer A')
    test(R(4,5),['16.25','16.45'],'outer B')
    test(R(3,4),['16.45','17.5'],'outer C')
    value=R(81,128)*(p[0]+sum(x*x for x in z)+24*M*upper(R(9,2)))/f[0]
    print('upper at 1e-13:',-((-value*10**13)//1))
    insist(value<R(goal),'target not met')
    return value


def addvec(x,y):
    return [coeff(x,i)+coeff(y,i) for i in range(max(len(x),len(y)))]

def rescale(p,s):
    return [s*t for t in p]

def linear_sub(p,a,b):
    return [sum(p[i]*C(i,k)*a**(i-k)*b**k for i in range(k,len(p))) for k in range(len(p))]

def proof(p,f,M,goal,b,Lwidth,top):
    J=load('link_Q');l=load('link_L')
    insist(J[0][0][0]==1020998811597**2,'constant')
    pol=[R(0)]
    for k in range(11):
        n=11-k if k else 12
        m=int(k==0)
        insist(len(J[k])==n==len(l[k]),'shape')
        r=[R(0)]*21
        for i in range(n):
            insist(len(J[k][i])==n and len(l[k][i])==i+1,"F row dimensions")
            for j in range(n):
                insist(J[k][i][j]==sum(x*y for x,y in zip(l[k][i],l[k][j])),'link Gram')
                if i>=m and j>=m:
                    r[i+j-2*m]+=R(J[k][i][j],2*H*H)
                    r[abs(i-j)]+=R(J[k][i][j],2*H*H)
        while r[-1]==0:r.pop()
        # shifted variable is (c+1)/(2*3509/4096)
        term=[R(0)]
        for j,x in enumerate(r):term=addvec(term,rescale(cheb(j),x))
        term=linear_sub(term,R(2048,3509),R(2048,3509))
        y=[(-1)**(j//2)*C(k,j//2) if j%2==0 else 0 for j in range(2*k+1)]
        pol=addvec(pol,product(term,y))
    positivity(addvec(pol,[-86,-188,-580]),[-1,'-.85','-.7','-.62','-.5','-.37','-.22',0,'.25','.4','.46',top],'angular')
    delta=R(1499,10**9)
    q=[-delta]
    for j,a in enumerate(load('radial')['qhat_cheb']):
        q=addvec(q,rescale(cheb(j),R(a,2**48)))
    q=linear_sub(q,-9/(T-9),1/(T-9))
    w=[T/(T-9),-1/(T-9)]
    positivity(addvec(product(q,[R(1,2**j*fac(j)) for j in range(33)]),rescale(product(w,w),-1)),[9,9+Lwidth],'link gap')
    q[0]+=delta
    positivity(addvec(product(q,[R(1,2**j*fac(j)) for j in range(33)]),rescale(product(w,w),-1)),[9+Lwidth,'10.5',11,12,13,'13.7','14.2',15,T],'remaining qhat')
    # exp(-9) >= lower Taylor bound at -9/2, squared.
    lb=sum(R((-9)**i,2**i*fac(i)) for i in range(34))
    insist(lb>0 and lb**2>R(123409,10**9),'exp')
    eta=delta*R(123409,10**9)
    insist(M*upper(R(9,2))>eta*(231*48-854),'slope')
    debit=eta*24*(231*24-854)
    z=[v[0]+x/2 for v,x in zip(V,b)]
    result=R(81,128)*(p[0]+sum(x*x for x in z)+24*M*upper(R(9,2))-debit)/f[0]
    insist(result<R(goal),'density')
    print('upper at 1e-13:',-((-result*10**13)//1))
    return result


def local():
    vec=[-R(111,400)*at(x,9) for x in V]
    v2=sum(x*x for x in vec)
    aa=R(20077,10**6);slope=R(17,2000)
    length=R(17,20)
    insist(25*aa-slope*length>v2 and aa>slope*length,'integer gap')
    # Multiply through by exp(s); use opposite bounds on exp(s/2) and exp(s).
    w=[T/(T-9),-1/(T-9)]
    Y=[-2*sum(x[i]*u for x,u in zip(V,vec)) for i in range(6)]
    Y=addvec(Y,rescale(w,-d))
    positivity(Y,[9,9+length],'star leading factor')
    Eu=[R(1,fac(i)) for i in range(43)]+[R(44,34*fac(43))]
    El=[R(1,2**j*fac(j)) for j in range(33)]
    test=addvec(product(Y,El),rescale(diag,-1))
    test=addvec(test,product([-aa-9*slope,slope],Eu))
    positivity(test,[9,9+length],'star inequality')
    print('star margin x 1e9:',(25*aa-slope*length-v2)*10**9//1)

def verify():
    local()
    inc=[R(t,10**25) for t in
        (-100492105178514956979556,-9849984258874234383134,-1468166868613015649389,
         -75326405683329959565,50549298709391743018,-3559372693578548344,
         536988658993819245,-47818486971541789,1310161149949913,-9845840056597)]
    a=newpoly(inc)
    u=unpack(a,1);w=unpack(a,-1)
    insist(w[0]>0 and all(old[i]-u[i]==coeff(inc,i) for i in range(38)),'basis')
    positivity(w,[0,8,'8.982',10,16,20,'21.14',22,27,'30.17',31,36,42,'45.52',50,53,57,62,67,72,78,84,90,96,102,110,120,130,140,150,160],'Fourier',True)
    positivity([-x for x in u],['17.5',22,'24.78',26,S,33,'36.3',37,42,46,50,54,60,65,70,75,80,85,90,96,102,110,120,130,140,150,160],'far',True)
    b=[R(t,100000) for t in (530,-645,-180,32,0,0)]
    M=R(1977147,10**8)
    insist(R(1,4)*(1+2*R(17,20)/9)<R(11,20)**2,'angular domain')
    audit(b,M,'.626290515772',Lwidth=R(17,20),p=u,f=w)
    result=proof(u,w,M,'.626277526998',b,R(17,20),'.55')
    print('Exact rational:',result)
    return result
if __name__=='__main__':verify()

