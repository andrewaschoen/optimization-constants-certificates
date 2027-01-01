"""Exact supplementary arithmetic for the weighted curvature argument."""
from certificate import F, verify, bernstein, polynomial_product as mul, hi,lo
def poly(d):
    return [F(d.get(i,0)) for i in range(max(d)+1)]
def add(p,q,scale=1):
    return [(p[i] if i<len(p) else 0)+scale*(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q)))]
def bound(p,cap,split=16):
    for i in range(split):
        verify(max(bernstein(p,F(i,split),F(i+1,split)))<cap)

# tau^2 * 3d/r^2 <= .24 with z=r^8.
h=poly({0:8,8:-9,16:2})
t=poly({13:200,14:-200})
L=add(t,h,-1)
G=add(mul([2,-2],add([2*x for x in h],t)),poly({3:F(1,100)}),-1)
def either(p,q,x,y,n):
    if max(bernstein(p,x,y))<0 or min(bernstein(q,x,y))>0: return
    verify(n>0)
    mid=(x+y)/2
    either(p,q,x,mid,n-1)
    either(p,q,mid,y,n-1)
either(L,G,F(0),F(1),10)

e,d=F(13,4000),F(83,200)
c=hi**2/4
k=2*d/hi
z=hi*d/2
a=F(29,100)
verify(z<F(1,2) and a*(1+k*(1-z))<=k)
m0=2/hi**2
m1=m0*k*(F(1,2)-z/3)
m2=m0*19*k*k/144
m=m0+m1+m2
verify(2*m0*k*(1-z)>F(11,100))
verify(m>F(391,1000))
P=poly({0:m-F(1,2)+d*d/12,4:F(1,2),6:-m0-d*d/12-F(11,100),7:-m1+F(11,100),8:-m2})
H=[sum(P[:i+1]) for i in range(8)]
verify(mul(H,[1,-1])==P)
bound(H,F(38,100))
for i in range(16):
    x,y=F(i,16),F(i+1,16)
    verify(max(bernstein(H,x,y))<0 or max(bernstein(mul(H,P),x,y))<F(35,10000))
bound(add([F(1,4)]*5+[-F(1,4)]*5,poly({4:1})),F(1081,1000))
verify(3*27*4/(256*lo**2)<F(22,100))
def linear_sqrt(top,offset,var):
    verify(top>offset and (top-offset)**2>var)
linear_sqrt(F(61,10000),F(38,100)*e,F(7,1000)*e)
linear_sqrt(F(953,10000),F(7,2)*e,2*F(1081,1000)*e)
g=(1-a*(F(1,3)-z/6))**2-(1-a*(1-z))**2*k*(F(7,15)-2*z/15)*(1-12*e)
verify(g>0 and F(1282,10000)**2>d*d*g/8)
verify(d**4*c/12+hi*d**3/48<F(72,10000))
verify(F(849,1000)**2>3*F(24,100))
verify(F(1522,10000)**2>e*(F(4849,1000)/(4*d*d)+F(22,100)/(16*d*d)))
verify(3910-61-953-1282-72-1522==20)
verify(4*(1-e)/lo**2<F(689413,10**6))
print("Refinement gap > 20/10000. Upper bound < 0.689413.")
