"""Independent rim-width elimination. Shares only the arithmetic type."""
import sys
if not __debug__:raise SystemExit('Assertions required')
sys.path.insert(0,'.')
from linear import R, F
s=R(0,1)
r=s/2
k=(2+s)/8
C=(4*s-3)/8
O=(R(),R()); P=(R(2),R(2)); V=(2*s,R()); T=(s,s); U=(R(2),R())
x=[P,P,O,O,O,P,P,U]
y=[O,V,V,T,V,V,O,O]
def plus(a,b):return tuple(u+v for u,v in zip(a,b))
def minus(a,b):return tuple(u-v for u,v in zip(a,b))
def times(t,v):return tuple(t*w for w in v)
def J(a):return -a[1],a[0]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def de(v,i):return minus(v[(i+1)%8],v[i])
e=[(1,0),(-r,-r),(-r,r),(r,-r),(r,r),(-1,0),(0,-1),(0,1)]
L=[s,s,R(1),R(1),s,s,R(1),R(1)]
N=[J(t) for t in e]
shortX=(0,2,3,5)
sign=[1 if i in shortX else -1 for i in range(8)]
tau=[sign[i]*(-1)**i for i in range(8)]
lo=[-sign[i]*dot(minus(x[i],y[i]),e[i]) for i in range(8)]
hi=[v+2*l for v,l in zip(lo,L)]
diag=(-r,r); hor=(0,-1)
def data(j):
    u,v,z=(4+s)/16,R(F(3,8)),3*k/2
    if j==2:
        a,b=(12-7*s)/16,(3*s-4)/16
        return [z,z,a,b,k,k,b,a],(4,5),{0,1},C
    if j==0:return [k,z,u,v-C*r,k,z,u,v-C*r],(1,5),set(),R()
    l=C*(1+r)/2
    return [k,z,u-l,v-l,k,z,u-l,v-C*r/2],(1,5),{1,4,5},C/2
def residual(j,m,a,b):
    # Signed width differentiated on the outgoing side. The line rotates
    # by half the sum of incoming and outgoing direction changes.
    X=[];Y=[]
    for i in range(8):
        q=minus(x[i],y[i])
        t=(a[i]+b[i-1])/2
        scale=(a[i]-t)*dot(q,e[i])/dot(q,N[i])
        dq=plus(times(t,J(q)),times(scale,q))
        assert dot(dq,N[i])==a[i]*dot(q,e[i])
        assert dot(dq,N[i-1])==b[i-1]*dot(q,e[i-1])
        X.append(plus(m[i],times(r*r,dq)))
        Y.append(minus(m[i],times(r*r,dq)))
    H=lambda v:dot(v,diag)
    D=lambda v:-v[1]
    M=[dot(de(X if i in shortX else Y,i),e[i]) for i in range(8)]
    w,uses,_,_=data(j)
    if j==2:
        G=H(minus(Y[6],X[2]))+D(minus(X[4],Y[0]))
    elif j==0:
        G=H(minus(Y[0],X[3]))+D(minus(X[4],Y[7]))
    else:
        G=(H(minus(Y[0],X[4]))+H(minus(Y[6],X[2]))+
           D(minus(X[2],Y[6]))+D(minus(X[4],Y[7])))/2
    # Compute the long contact value at station 0 starting at the first end.
    t1,t2=uses
    longT=H(X[t1])-lo[t1]*a[t1]*dot(N[t1],diag)
    longU=D(Y[t2])-lo[t2]*a[t2]*dot(N[t2],hor)
    assert dot(N[t1],diag)==-tau[t1] and dot(N[t2],hor)==-tau[t2]
    target=0 if j==2 else 6
    foldT=(1-r)*H(Y[target])+r*H(X[target])
    foldU=(1-r)*D(X[2])+r*D(Y[2])
    K=2*(H(Y[3])+D(X[7]))-longT-longU-foldT-foldU
    return sum(dot(de(m,i),e[i])/2-w[i]*M[i] for i in range(8))-C*G-k*K
def test(j):
    zero=[R()]*8
    null=[O]*8
    def unit(i):return [R(int(i==q)) for q in range(8)]
    A=[residual(j,null,unit(i),zero) for i in range(8)]
    B=[residual(j,null,zero,unit(i)) for i in range(8)]
    W,uses,deduct,rate=data(j)
    for i in range(8):
        assert W[i].positive()
        for v in [(1,0),(0,1)]:
            m=list(null);m[i]=v
            p=[dot(de(m,q),N[q])/L[q] for q in range(8)]
            assert residual(j,m,p,p)==0
    print('case',j,'ordinary differential passes all 16 components')
    for i in range(8):
        l,h=lo[i],hi[i]
        u=4*tau[i]*(h*A[i]+l*B[i])/(h-l)
        v=8*tau[i]*(A[i]+B[i])/(h-l)
        loss=8*rate if i in deduct else 0
        assert (2+u-loss-F(1,10)).positive()
        # Two bisections, Bernstein coefficients rather than stationary points.
        def Q(t):return 2-u+v*t+2*W[i]*t*t+(4*k*t if i in uses and (-t).positive() else 0)
        for start,end in [(l,R()),(R(),h)]:
            for q in range(4):
                d=(end-start)/4
                p=start+q*d
                u0,u2=Q(p),Q(p+d)
                u1=2*Q(p+d/2)-(u0+u2)/2
                assert all((w-F(1,10)).positive() for w in (u0,u1,u2)),(i,u0,u1,u2)
        # Reproduce the exact slope and intercept table of section 8.
        if j==2:
            p=1+s/4; q=1-s/4
            table=([1,1,s,s,0,0,s,s],[p,-p,q,q,-s/2,-1,-q,-q])
        else:
            f=-R(F(3,2))-s/4; d=1-s/4 if j==0 else s/8
            table=([1,0,s,s,1,0,s,s],[F(1,2),f,d,d,F(1,2),f,d,d])
        assert u==table[0][i] and v==table[1][i]
if __name__=='__main__':
    if not __debug__:raise SystemExit("Assertions required")
    for j in [2,0,1]:test(j)
    print("PASS direct rim widths, three gap identities and Bernstein lower bounds")
