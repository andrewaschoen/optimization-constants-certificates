import sys
if not __debug__:raise SystemExit('Assertions required')
sys.path.insert(0,'.')
from linear import *
X=[];Y=[]
for i in range(8):
    a=sub(d[i],d[i-1])
    f=mul(rot(a),2*(-1)**i/dot(a,a))
    X.append(add(V[i],f));Y.append(sub(V[i],f))
S=[X if X[i]==X[(i+1)%8] else Y for i in range(8)]
T=[X if S[i] is Y else Y for i in range(8)]
tau=[dot(sub(S[i][i],T[i][i]),rot(d[i]))/2 for i in range(8)]
assert all(t*t==1 for t in tau)
lo=[dot(d[i],sub(T[i][i],S[i][i])) for i in range(8)]
hi=[dot(d[i],sub(T[i][(i+1)%8],S[i][i])) for i in range(8)]
n=(-s/2,s/2);down=(R(0),R(-1))
def response(j,a,g,t): # g=0 long, 1 short, amount 4+t², t inside panel
    t=cast(t)
    A=t*t-4
    D=t*t+4
    om=4*tau[a]*(2*g-1)
    theta=(4*tau[a]*t-om*(hi[a]-t))/(hi[a]-lo[a])
    h=[R()]*8;w=[R()]*8
    h[a]=theta;w[a]=theta+om
    x=[];y=[]
    for i in range(8):
        b=sub(d[i],d[i-1])
        db=sub(mul(rot(d[i]),h[i]),mul(rot(d[i-1]),w[i-1]))
        f=sub(X[i],V[i])
        df=sub(mul(rot(db),2*(-1)**i/dot(b,b)),mul(f,2*dot(b,db)/dot(b,b)))
        x.append(df);y.append(mul(df,-1))
    m=[]
    for i in range(8):
        u=x if S[i] is X else y
        v=y if u is x else x
        delta=sub(u[(i+1)%8],u[i])
        m.append(dot(delta,d[i])-(A if i==a and g else 0))
        assert dot(delta,rot(d[i]))==(-4*t*tau[i] if i==a and g else 0)
        assert dot(sub(v[(i+1)%8],v[i]),rot(d[i]))== (hi[i]-lo[i])*h[i]+(om*(hi[i]-t)-(1-g)*4*t*tau[i] if i==a else 0)
    def rim(i,at,N):
        v=x if T[i] is X else y
        z=dot(sub(at,S[i][i]),d[i])
        assert z in [lo[i],hi[i],R(0)]
        if z==hi[i]:return dot(v[(i+1)%8],N)
        aux=(z-lo[i])*h[i]
        if a==i and (z-t).positive():aux+= (z-t)*om-(1-g)*4*t*tau[i]
        return dot(v[i],N)+dot(rot(d[i]),N)*aux
    def crease(i,at,N):
        r=sub(Y[i],X[i])
        f=dot(sub(at,X[i]),r)/dot(r,r)
        return dot(add(x[i],mul(sub(y[i],x[i]),f)),N)
    def cr(i,l,at,N):return crease(i,at,N)-rim(l,at,N)
    def cc(i,l,at,N):return crease(i,at,N)-crease(l,at,N)
    k=(2+s)/8;c=(4*s-3)/8;r=1/s
    z=3*k/2
    U=X[7];B=Y[3]
    if j==2:
        weights=[z,z,(12-7*s)/16,(3*s-4)/16,k,k,(3*s-4)/16,(12-7*s)/16]
        gap=cr(6,1,O,n)+cr(4,0,O,down)
        tail=cr(3,4,B,n)+cr(7,5,U,down)+cc(3,0,B,n)+cc(7,2,U,down)
    else:
        u=(4+s)/16;v=R(F(3,8))
        weights=[k,z,u,v,k,z,u,v]
        if j==0:
            gap=cc(0,3,O,n)+cc(4,7,O,down)
            coeff=[0,0,0,r,0,0,0,r]
        else:
            p=R(F(1,2));q=R(F(1,2))
            gap=(1-p)*cr(0,4,O,n)+p*cr(6,1,O,n)+(1-q)*cr(2,5,O,down)+q*cc(4,7,O,down)
            coeff=[0,0,p+(1-q)*r,1-p+q*r,0,0,p*r+1-q,(1-p)*r]
        weights=[w-c*g0 for w,g0 in zip(weights,coeff)]
        tail=cr(3,1,B,n)+cr(7,5,U,down)+cc(3,6,B,n)+cc(7,2,U,down)
    assert all(q0.positive() for q0 in weights)
    return 2-dot8(m,weights)-c*gap-k*tail+weights[a]*g*D
def dot8(x,y):return sum(a*b for a,b in zip(x,y))

def main():
    for j in [2,0,1]:
        count=0
        costs=[]
        for i,(l,h) in enumerate(zip(lo,hi)):
            # A unit of actual inward loss at an endpoint with mass D.
            kappa=(4*s-3)/8
            weight=({2:{0:kappa,1:kappa},0:{},1:{1:kappa/2,4:kappa/2,5:kappa/2}}[j]).get(i,R())
            # b: homogeneous price independent of t. Deduct at most 8*weight.
            values=[response(j,i,0,t) for t in [l,(l+h)/2,R(),h]]
            assert all(v==values[0] for v in values)
            costs.append(values[0]-8*weight)
            # c: a quadratic separately on each side of the station zero.
            for p,q in [(l,R()),(R(),h)]:
                if p==q:continue
                u,v,w=[response(j,i,1,x) for x in (p,(p+q)/2,q)]
                # u+bx+ax^2 for x in [0,1].
                a=2*(w+u-2*v)
                b=w-u-a
                assert a.positive()
                for z0 in [F(1,4),F(3,4)]:
                    assert response(j,i,1,p+(q-p)*z0)==u+b*z0+a*z0*z0
                costs.extend([u,w])
                if (-b).positive() and (2*a+b).positive():
                    costs.append(u-b*b/(4*a))
                count+=1
        assert count==12
        m0=costs[0]
        for cost in costs[1:]:
            if (m0-cost).positive():m0=cost
        print(j, "quadratics",count,"min",m0,float(m0))
        assert all((z0-F(1,10)).positive() for z0 in costs)
    # A short return in run 0 at station zero has negative price
    # in class 2 if its disjointness compensation is deleted.
    assert (4*(3*(2+s)/16)-response(2,0,1,R())).positive()
    print('PASS all 36 quadratic pieces and detection of missing compensation')
if __name__=='__main__':main()
