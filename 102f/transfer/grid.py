"""Cross-check the degree-(3,2) coefficient bound by point interpolation."""
from fractions import Fraction as F
def interp(a,b,i,n): return ((n-i)*a+i*b)/n
def lower(A,r,t):
    a=A(r);b=r*t;c=r-b
    loss1=max(F(0),1-4*a,1-4*c)**2/12
    loss2=max(max(F(0),1-2*a,1-2*b)**2/12,F(1,25)-(a+b-c)/10)
    return F(4,27)+F(191,2000)+max(F(3,200),F(103,1000)+(r-a)/8)-loss1-loss2
def enclose(A,l,r,x,y):
    left=[lower(A,l,t) for t in (x,y)]
    right=[lower(A,r,t) for t in (x,y)]
    v=[]
    for i in range(4):
        s=interp(l,r,i,3)
        z=[]
        for j in range(3):
            b=s*interp(x,y,j,2)
            z.append(interp(interp(*left,j,2),interp(*right,j,2),i,3)-A(s)*(s-b)*(b+F(1,6)))
        v.append([z[0],2*z[1]-(z[0]+z[2])/2,z[2]])
    cols=[]
    for f,g,h,k in zip(*v):
        # 27 g = 8 f + 12 B1 + 6 B2 + k. Reverse for h.
        p=27*g-8*f-k;q=27*h-8*k-f
        cols.extend([f,(2*p-q)/18,(2*q-p)/18,k])
    assert all(type(q)==F for q in cols)
    return min(cols)
def visit(A,l,r,x,y,depth):
    if depth>16:raise ValueError
    q=enclose(A,l,r,x,y)
    if q>F(1,100000):return [q]
    if y-x>r-l:
        t=(y+x)/2
        return visit(A,l,r,x,t,depth+1)+visit(A,l,r,t,y,depth+1)
    t=(l+r)/2
    return visit(A,l,t,x,y,depth+1)+visit(A,t,r,x,y,depth+1)
cases=[(lambda s:F(0),0,370),(lambda s:s-F(37,100),370,1185),(lambda s:s+F(88,125),0,648),(lambda s:2-s,0,648),(lambda s:2-s,648,1185)]
out=[visit(A,F(l,1000),F(r,1000),F(0),F(1),0) for A,l,r in cases]
assert list(map(len,out))==[1,6,6,6,38]
print("Independent point grid conversion",[(len(g),str(min(g))) for g in out])
assert min(map(min,out))==F(446989861583,14155776000000000)
