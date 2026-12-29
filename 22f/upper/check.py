"""Rigorous seven-variable stationarity and strict second variation check."""
import os,sys,time
sys.path.insert(0,os.path.dirname(os.path.realpath(__file__)))
from flow import *

def test(y,n,N,L):
    A,B,c,z,rho,sigma,eta=[var(x,i) for i,x in enumerate(y)]
    s=(1-c*c).sqrt()
    j=(1-z*z).sqrt()
    e=(1+c)/s
    q=(A-c*B)/s
    b=(-c*j-s*z)/(1+s*j-c*z)
    nu=(A-z)/j
    D=(nu-b)/(1+nu*b)
    delta=sigma*(1-sigma)-rho*rho
    kap=1-sigma-2*rho*b+sigma*b*b
    m=1-b*D
    v=sigma-rho*D
    Phi=2*sigma*(e-b-q)+2*rho*B-2*D*kap/m+2*delta*D/v*atanf(delta*D**2/v**2)
    p=rho/sigma
    k=delta/sigma**2
    r=p-k*D/(1-p*D)
    for x,l,h in [(A,'.61663','.61664'),(B,'.31821','.31822'),(c,'-.27249','-.27247'),
                  (z,'.17876','.17878'),(s,'.9621','.9622'),(e,'.755','.757'),
                  (b,'.047','.049'),(D,'.387','.390'),(p,'.56','.57'),
                  (k,'.69','.73'),(Phi,'.10303','.10305')]:
        assert iv(l).b<x.val().a<=x.val().b<iv(h).a,(x.val(),l,h)
    for x in [r-b,p-r,e-p,1-p*D,p*p+k-e*e,eta,sigma,1-e*D,B-2*A*z]:
        assert x.val().a>0
    W,T=fan(A,B,c,z,n,N)
    M=middle(A,B,c,n,L)
    G=W-2*A*z
    J=(A+B)/e+M+T+2*A*j+Phi
    H=J+eta*G
    assert G.grad(4)[3].b<iv('-1.23').a
    return H,G,[p,k,e,b,D,p-r,Phi,M,T]

def eye(i,j):return int(i==j)
def invq(a):
    n=len(a)
    u=[[v.mid() for v in row]+[Q(eye(i,j)) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        k=max(range(i,n),key=lambda j:abs(u[j][i]))
        u[i],u[k]=u[k],u[i]
        u[i]=[t/u[i][i] for t in u[i]]
        for j in range(n):
            if j!=i:u[j]=[v-u[j][i]*t for v,t in zip(u[j],u[i])]
    return [r[n:] for r in u]
def tr(B):return list(zip(*B))
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def mm(A,B):return [[dot(row,col) for col in tr(B)] for row in A]
def sub(A,B):return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]
def det(a):
    if len(a)==1:return a[0][0]
    return sum((-1)**j*t*det([b[:j]+b[j+1:] for b in a[1:]]) for j,t in enumerate(a[0]))
def minors(a):return [det([r[:n] for r in a[:n]]) for n in range(1,len(a)+1)]
def show(name,a,m=20):print(name,'times 10^',m,[x.report(m) for x in a],flush=True)
def gram(H,G):
    gx=G.grad(4)
    V=[[iv(eye(i,j)) for j in range(3)] for i in range(3)]+[[-v/gx[-1] for v in gx[:3]]]
    W=H.hess(7)
    A=mm(mm(tr(V),[row[:4] for row in W[:4]]),V)
    C=mm(tr(V),[row[4:6] for row in W[:4]])
    D=[[-u for u in row[4:6]] for row in W[4:6]]
    show('dual minors',minors(D),9)
    assert all(x.a>0 for x in minors(D))
    d=det(D)
    inv=[[D[1][1]/d,-D[0][1]/d],[-D[1][0]/d,D[0][0]/d]]
    E=mm(mm(C,inv),tr(C))
    F=[[A[i][j]+E[i][j] for j in range(3)] for i in range(3)]
    for row in F:show('geometry row',row,9)
    show('geometry minors',minors(F),9)
    for alpha in (1,'.5','.25','.1','.05','.01','.001',0):
        P=[[v-iv(alpha)*eye(i,j) for j,v in enumerate(row)] for i,row in enumerate(F)]
        if all(x.a>0 for x in minors(P)):
            show('shifted minors '+str(alpha),minors(P),9)
            return
    raise ValueError('no sign certificate')

def main():
    start=time.process_time()
    x=list(map(Q,['.6166334723453362','.3182113361897961','-.27248090739531254','.1787692096257932',
        '.2786840257750225','.49323242020691355','.26200534432133733']))
    eps=Q('1e-18')
    n,N,L=23,14,8
    H,G,_=test(x,n,N,L)
    show('initial gradient',H.grad(7),24)
    print('first cpu',time.process_time()-start,flush=True)
    C=invq(H.hess(7))
    F=[v.mid() for v in H.grad(7)]
    x=[Q(round((v-dot(row,F))*10**25),10**25) for v,row in zip(x,C)]
    print('center times 10^25',[int(y*10**25) for y in x],flush=True)
    h,g,other=test(x,n,N,L)
    show('midpoint grad',h.grad(7),24)
    show('center p k e b D p-r Phi M T',[t.val() for t in other],20)
    H,G,_=test([iv(t).widen(eps) for t in x],n,N,L)
    C=[[iv(v) for v in row] for row in invq(h.hess(7))]
    M=sub([[iv(eye(i,j)) for j in range(7)] for i in range(7)],mm(C,H.hess(7)))
    rows=[sum(abs(v) for v in row) for row in M]
    a=[abs(dot(row,h.grad(7))) for row in C]
    radii=[r+iv(eps)*q for r,q in zip(a,rows)]
    show('matrix row sums',rows,16)
    show('newton displacements',a,25)
    show('total radii',radii,25)
    assert all(t.b<S for t in rows) and all(t.b<iv(eps).a for t in radii)
    print('ROOT PASS',flush=True)
    gram(H,G)
    rad=iv(eps)**2*sum(abs(v) for row in H.hess(7) for v in row)/2
    cost=h.val().widen(rad)
    show('stationary value',[cost],25)
    assert iv('2.78372114242498257876').b<cost.a and cost.b<iv('2.78372114242498257878').a
    print('SECOND VARIATION PASS cpu',time.process_time()-start)
if __name__=='__main__':main()
