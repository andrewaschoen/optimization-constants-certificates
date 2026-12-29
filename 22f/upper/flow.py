"""Validated series in time with parameter derivatives up to order two."""
from arith import *

def invroot(D,n):
    E=[D[0].sqrt().inv()]
    F=D[0].inv()
    for i in range(1,n+1):
        E.append(-sum((2*i-j)*D[j]*E[i-j] for j in range(1,min(len(D),i+1)))*F/(2*i))
    return E

def fan_coeff(A,d,y,w,n):
    D=[1-y*y,-2*d*y,-d*d]
    E=invroot(D,n-1)
    W=[w]
    P=[w-w*w/2]
    H=[w-w*w]
    L=D[0].inv()
    C=(1-w).inv()
    T=[J0]
    for i in range(n):
        rhs=d*(A*W[i]+y*H[i])+i*D[1]*P[i]
        if i:rhs+=d*d*H[i-1]+(i-1)*D[2]*P[i-1]
        P.append(-rhs*L/(i+1))
        W.append((P[-1]+sum((W[j]*W[i+1-j] for j in range(1,i+1)),J0)/2)*C)
        H.append(2*P[-1]-W[-1])
        T.append(d*sum(W[j]*E[i-j] for j in range(i+1))/(i+1))
    return W,T

def tube(A,d,Y,w0,h):
    U=w0
    for _ in range(40):
        assert 0<U.val().a and 2*U.val().b<S
        V=w0-h*d*U*(A/(1-U)+Y)/(1-Y*Y)
        if V.inside(U):return U
        U=U.inflate(V)
    raise ValueError(('ODE enclosure failed',U.q,V.q))

def horner(C,t,err):
    for x in reversed(C):err=x+t*err
    return err

def fan(A,B,c,z,n,N):
    d=z-c
    w=B
    T=J0
    h=iv(Q(1,N))
    slab=span(0,h)
    for i in range(N):
        y=c+i*d/N
        Y=y+slab*d
        W=tube(A,d,Y,w,slab)
        p,q=fan_coeff(A,d,y,w,n)
        r,s=fan_coeff(A,d,Y,W,n+1)
        w=horner(p,h,r[-1])
        T+=horner(q,h,s[-1])
    return w,T

def prod(a,b):
    u=[J0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):u[i+j]+=x*y
    return u

def mid_coeff(A,B,c,d,t,n):
    # shifted integration variable, t=A+d*tau
    s2=1-c*c
    s=s2.sqrt()
    r=[t,d]
    v=[1-t,-d]
    P=prod(r,v)
    D=[-s2*x for x in prod(P,P)]
    for i,(a,b,p) in enumerate(zip(prod(r,r),prod(v,v),P)):
        D[i]+=B*B*a+A*A*b+2*c*A*B*p
    assert D[0].val().a>0
    E=invroot(D,n)
    return [s*d*sum(P[j]*E[i-j] for j in range(min(i,2)+1)) for i in range(n+1)]

def middle(A,B,c,n,N):
    assert n%2
    d=1-B-A
    M=J0
    h=iv(Q(1,2*N))
    for i in range(N):
        t=A+d*(2*i+1)/(2*N)
        C=mid_coeff(A,B,c,d,t,n)
        R=mid_coeff(A,B,c,d,t+d*span(-h,h),n+1)
        C.append(R[-1])
        M+=sum(2*C[j]*(h**(j+1))/(j+1) for j in range(0,n+2,2))
    return M
