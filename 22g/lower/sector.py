"""Checks four-mark sectors by a cover in the coordinates of one rim point."""
from math import isqrt


U=10**6

def chord(q):
    return isqrt(U**2+q*q)

def charge(d):
    return isqrt(max(0,d*d-U*U))

def upper(x,y):
    return -(-x//y)

def side(T,D,R,p):
    # Acute comparison triangle has circumradius strictly smaller than R.
    P=charge(D)+1
    if not (P>=p>=T-P-p>=0):return False
    a,b,c=(U*U+n*n for n in (P,p,T-P-p))
    return a<b+c and a*b*c<R*R*(4*b*c-(b+c-a)**2)

def centers(T,D,lo,hi,v,cap,p,a,b):
    assert side(T,D,lo,p)
    xl=(U**2+p*p)//(2*hi)-hi
    xr=upper(D**2,2*lo)-lo
    assert 0<xl<xr<lo and 2*xl**2>hi**2
    yl=isqrt(lo**2-xr**2)
    yr=isqrt(hi**2-xl**2)+1
    assert chord(p)+2*yl>T-p
    stack=[(-hi,hi,0,hi)]
    n=0
    while stack:
        x,X,y,Y=stack.pop()
        n+=1
        if n>50000:return False,('cap',n)
        q2=max(x,0,-X)**2+y*y
        if q2>hi**2:continue
        if max(abs(x-a),abs(X-a))**2+(Y+b)**2<=U*U:continue
        A=isqrt(max(0,lo+x)**2+y*y)
        B=isqrt(max(0,xl-X)**2+max(0,y-yr)**2)
        C=isqrt(max(max(0,xl-X)**2+(yl+y)**2,lo**2+q2-2*X*(xr if X>=0 else xl)+2*y*yl))
        if max(A,B,C)>D or charge(A)+charge(C)+p>T:continue
        if A+min(B,C)>T-p:
            if B+C+2*chord(p)+31415*v//10000>2*T:continue
            if lo+xl+xr+yl-X+y>cap:continue
        if max(X-x,Y-y)<=1:return False,(x,y,n,A,B,C,xl,yl,xr,yr)
        if X-x>=Y-y:
            z=(X+x)//2
            stack.extend([(x,z,y,Y),(z,X,y,Y)])
        else:
            z=(y+Y)//2
            stack.extend([(x,X,y,z),(x,X,z,Y)])
    return True,n

def direction(a,b,r):
    # width from both test points, or one point plus the inner disk
    return min(isqrt(15*b*b)//2, U-r+min((a+isqrt(15*b*b))//4,isqrt((a+b)**2//2)))


T,D,R0,R1,V,J=(3350000, 1751300, 914600, 923000, 171300, 371200)
ROWS=[
    (914600, 915300, 184814, 3819940, 1376394, 56000, 102000),
    (915300, 916000, 183598, 3828851, 1382136, 55000, 105000),
    (916000, 916700, 182379, 3837784, 1387751, 55000, 105000),
    (916700, 917400, 181156, 3846746, 1393244, 54000, 111000),
    (917400, 918100, 179929, 3855737, 1398622, 54000, 111000),
    (918100, 918800, 178699, 3864751, 1403890, 50000, 116000),
    (918800, 919500, 177465, 3873794, 1409053, 50000, 116000),
    (919500, 920000, 176582, 3880265, 1414116, 59000, 119000),
    (920000, 920500, 175697, 3886750, 1417672, 54000, 125000),
    (920500, 921000, 174809, 3893257, 1421182, 54000, 125000),
    (921000, 921500, 173920, 3899772, 1424645, 54000, 125000),
    (921500, 922000, 173029, 3906302, 1428063, 54000, 125000),
    (922000, 922500, 172136, 3912846, 1431438, 54000, 125000),
    (922500, 923000, 171242, 3919397, 1434770, 54000, 125000),
]

def scalars():
    # Use the proven diameter gap .073. All variables outside the
    # interval-arithmetic expressions are integers in units of 10^-6.
    import height_integer as h
    q=h.Q//U
    def interval(x):return h.II(x*q)
    one,two,three,four=h.ONE,h.TWO,h.THREE,h.FOUR
    t,d,r,v,j=map(interval,(T,D,R1,V,J))
    assert t.l==h.TARGET.l==h.TARGET.u and (h.LOW+h.C('0.00001')).l==t.l
    dd=(t+one/t)/two-h.C('0.073')
    assert dd.u<d.l and d.sq().l>two.u and D<2*R0
    rem=t-two*(dd.sq()-one).sqrt()
    assert (dd.sq().sq()/(four*dd.sq()-one-rem.sq())).u<r.sq().l
    assert (r-one+interval(200000)).u<(one-r.sq()).sqrt().l
    def minimum(rad,vv):
        u=one-vv
        assert (u*d.sq()).l>(rad*(d.sq()+u.sq()-one)).u
    assert J%2==0 and V>=100000 and J//2<=200000
    minimum(interval(R0),interval(J//2))
    def floor(z):return three+three.sqrt()/two+z
    F=floor(j)
    assert (F-three-two*v).u<one.l
    for k in [one,v+(one-((one+v)/two).sq()).sqrt(),
              (one+three*v)/four+(one-((three+v)/four).sq()).sqrt()]:
        assert (two+(one+four*(one-r.sq())).sqrt()+k).l>F.u
    width=one/four
    end=(four+j)*h.sin_ii(width)+F*(h.PI/four-width)
    assert end.l>t.u and h.PI.l>h.C('3.1415').u
    prev=R0
    for lo,hi,w,c,p,a,b in ROWS:
        assert lo==prev<hi<=R1 and a>0 and b>0
        assert 100000<=w<=200000 and 2*max(w,V)<=J
        prev=hi
        minimum(interval(hi),interval(w))
        w=max(w,V)
        assert ((interval(c+3*w))*h.sin_ii(width)+floor(interval(2*w))*(h.PI/four-width)).l>t.u
        assert w+min(200000,direction(a,b,hi))>=J
    assert prev==R1
    print("PASS joint angular lower endpoint",end.l,"scale",h.Q)

def main():
    if not __debug__:raise SystemExit('Assertions required')
    scalars()
    counts=[]
    for row in ROWS:
        ok,num=centers(T,D,*row)
        assert ok,(row,num)
        counts.append(num)
    print("PASS sector boxes",counts,"total",sum(counts))
    lo,hi,v,c,p,a,b=ROWS[-1]
    assert not centers(T,D,lo,hi,v,c,p,a,300000)[0]
    print("REJECT excessive off-axis center")
if __name__=='__main__':main()
