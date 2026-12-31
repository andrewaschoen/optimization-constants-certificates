"""Exact derivative replay in the original 16 vertex coordinates, via endpoint differentiation."""
from fractions import Fraction as F
def cast(x):return x if isinstance(x,R) else R(x)
class R:
    def __init__(self,x=0,y=0):self.x,self.y=F(x),F(y)
    def __eq__(self,t):
        u=cast(t);return self.x==u.x and self.y==u.y
    def __neg__(self):return R(-self.x,-self.y)
    def __add__(self,t):
        u=cast(t);return R(self.x+u.x,self.y+u.y)
    __radd__=__add__
    def __sub__(self,t):return self+(-cast(t))
    def __rsub__(self,t):return -self+cast(t)
    def __mul__(self,t):
        u=cast(t);return R(self.x*u.x+2*self.y*u.y,self.x*u.y+self.y*u.x)
    __rmul__=__mul__
    def __truediv__(self,t):
        u=cast(t)
        v=u.x*u.x-2*u.y*u.y
        return self*R(u.x/v,-u.y/v)
    def __rtruediv__(self,t):return cast(t)/self
    def __repr__(self):return f'({self.x}+{self.y}*sqrt2)'
    def __float__(self):return float(self.x)+2**.5*float(self.y)
    def positive(self):
        a,b=self.x,self.y
        if a*b>=0:return a+b>0
        return (a*a>2*b*b)==(a>0)
s=R(0,1)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def mul(a,t):return a[0]*t,a[1]*t
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def rot(a):return -a[1],a[0]
O=(R(),R())
V=[(R(1),R(1)),(1+s,R(1)),(s,R(0)),(s/2,s/2),(s,R(0)),(1+s,R(1)),(R(1),R(1)),(R(1),R(0))]
L=[s,s,R(1),R(1),s,s,R(1),R(1)]
edges=[sub(V[(i+1)%8],V[i]) for i in range(8)]
d=[mul(e,1/l) for e,l in zip(edges,L)]
assert all(dot(a,a)==1 for a in d)
def differential(k,case):
    D=[(R(int(k==2*i)),R(int(k==2*i+1))) for i in range(8)]
    dp=[sub(D[(i+1)%8],D[i]) for i in range(8)]
    dl=[dot(e,g) for e,g in zip(d,dp)]
    du=[mul(sub(g,mul(e,r)),1/l) for e,g,r,l in zip(d,dp,dl,L)]
    X=[];Y=[];x=[];y=[]
    for i in range(8):
        a=sub(d[i],d[i-1])
        b=sub(du[i],du[i-1])
        q=2*(-1)**i/dot(a,a)
        f=mul(rot(a),q)
        df=sub(mul(rot(b),q),mul(f,2*dot(a,b)/dot(a,a)))
        X.append(add(V[i],f));Y.append(sub(V[i],f))
        x.append(add(D[i],df));y.append(sub(D[i],df))
    m=[]
    for i in range(8):
        j=(i+1)%8
        pair=[g for G,g in [(X,x),(Y,y)] if G[i]==G[j]]
        assert len(pair)==1
        m.append(dot(d[i],sub(pair[0][j],pair[0][i])))
    # Endpoint contacts. A point p lies on its limiting boundary segment a->b.
    def gap(Vp,vp,A,a,B,b,N):
        w=sub(B,A)
        assert dot(N,w)==0 and dot(N,sub(Vp,A))==0
        f=dot(sub(Vp,A),w)/dot(w,w)
        assert (f==0 or f.positive()) and (f==1 or (1-f).positive())
        return dot(N,sub(vp,add(a,mul(sub(b,a),f))))
    n=(-s/2,s/2);down=(R(0),R(-1))
    constraints=[gap(Y[6],y[6],X[2],x[2],X[1],x[1],n),
                 gap(X[4],x[4],Y[0],y[0],Y[1],y[1],down),
                 gap(Y[3],y[3],X[4],x[4],X[5],x[5],n),
                 gap(X[7],x[7],Y[6],y[6],Y[5],y[5],down),
                 gap(Y[3],y[3],Y[0],y[0],X[0],x[0],n),
                 gap(X[7],x[7],X[2],x[2],Y[2],y[2],down)]
    if case!=2:
        if case==0:
            aux=[gap(Y[0],y[0],X[2],x[2],X[1],x[1],n),
                 gap(X[4],x[4],Y[6],y[6],Y[5],y[5],down)]
        else:
            aux=[gap(Y[0],y[0],X[4],x[4],X[5],x[5],n),
                 gap(X[2],x[2],Y[6],y[6],Y[5],y[5],down)]
        constraints=aux+[gap(Y[3],y[3],X[2],x[2],X[1],x[1],n),
                         gap(X[7],x[7],X[2],x[2],Y[2],y[2],down),
                         gap(Y[3],y[3],Y[6],y[6],X[6],x[6],n),
                         gap(X[7],x[7],Y[6],y[6],Y[5],y[5],down)]
    return sum(dl)/2,m+constraints
def rank(matrix):
    rows=[list(r) for r in matrix]
    pivots=0
    for col in range(len(rows[0])):
        j=next((i for i in range(pivots,len(rows)) if rows[i][col]!=0),None)
        if j is None:continue
        rows[j],rows[pivots]=rows[pivots],rows[j]
        R0=rows[pivots]
        for i in range(pivots+1,len(rows)):
            a=rows[i][col]/R0[col]
            rows[i]=[x-a*y for x,y in zip(rows[i],R0)]
        pivots+=1
    return pivots
def test(case):
    a,b,i,k=(12-7*s)/16,(3*s-4)/16,3*(2+s)/16,(2+s)/8
    w=[i,i,a,b,k,k,b,a]+[(4*s-3)/8]*2+[k]*4
    if case!=2:
        u=(4+s)/16
        v=R(F(3,8))
        c=(4*s-3)/8
        last=[k,i,u,v,k,i,u,v]
        slack=[0,0,1,1/s,0,0,1,1/s] if case==0 else [0,0,1/s,1,0,0,1,1/s]
        w=[price-c*h for price,h in zip(last,slack)]+[c]*2+[k]*4
    assert all(c.positive() for c in w)
    M=[differential(j,case) for j in range(16)]
    for j,(dL,row) in enumerate(M):
        value=sum(x*y for x,y in zip(row,w))
        assert dL==value,(j,dL,value)
    assert rank([row for _,row in M])==13
    for j in range(14):
        assert any(row[j]!=0 for _,row in M)
    print(case,'PASS 16 vertex derivatives, 14 positive prices, rank 13, all 14 single-term deletions detected')
def main():
    for j in [2,0,1]:test(j)
if __name__=='__main__':main()
