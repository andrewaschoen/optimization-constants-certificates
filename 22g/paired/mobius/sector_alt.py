"""Independent check using vertical sections and rational unit directions.
Only input data are imported from the rectangle calculation.
"""
from math import isqrt
from sector import ROWS,T,D,R0,R1,V,J
from checked_dec import DI as I, sin_di, PI
from decimal import Decimal as Dec
M=10**6
def dec(x):return I(Dec(x)/M)
one=I(1)
def over(U,W,k):
    # sqrt(U)+sqrt(W) > k
    return k<0 or U+W>k*k or 4*U*W>(k*k-U-W)**2
def sections(l,r,v,cap,p,P,dh,sign,a,b):
    delta,limit=dh
    small=p+delta
    big=max(P-limit,(P+p)//2)
    u,w=(big,small) if sign<0 else (small,big)
    mx=min(p+limit,P) if sign<0 else P
    def left(q):return (M*M+q*q-2*r*r)//(2*r)
    bx=left(u)
    by=isqrt(r*r-bx*bx)+1
    cx=left(w)
    xmax=min(D*D,M*M+mx*mx)//(2*l)-l+1
    assert min(bx,cx)>0 and cx<xmax<l
    cy=isqrt(l*l-xmax*xmax)
    g=4*M*M+(P+p)**2
    sx=g//(4*r)-2*r
    cxy=min(t+isqrt(l*l-t*t) for t in [cx,xmax])
    assert l*2*(l+cx)>M*M
    assert (r+abs(a))**2+b*b<=M*M
    todo=[(-r,r)]
    n=0
    while todo:
        low,top=todo.pop()
        n+=1
        assert n<40000
        y=max(0,isqrt(M*M-max((low-a)**2,(top-a)**2))-b)
        rr=max(low,0,-top)**2+y*y
        if rr>r*r:continue
        A=max(l+low,0)**2+y*y
        B=max(bx-top,0)**2+max(y-by,0)**2
        def square(t):return l*l+rr+2*(y*isqrt(l*l-t*t)-top*t)
        C=max(min(square(cx),square(xmax)),max(cx-top,0)**2+(cy+y)**2)
        if max(A,B,C)>D*D:continue
        qa=max(0,A-M*M)
        if over(qa,max(0,C-M*M),T-w):continue
        if min(square(cx),square(xmax))>=M*M and all(
            over(2*l*(l+t)-M*M,square(t)-M*M,T-isqrt(qa)) for t in (cx,xmax)):continue
        if over(A,B,T-u) and over(A,C,T-w):
            if A>M*M and over(qa,min(B,C),T-isqrt(M*M+p*p)):continue
            if over(B,C,2*T-isqrt(g)-314159*v//100000):continue
            if l+max(bx+cxy,sx+cy)+y-top>cap:continue
        mid=(2*low+top)//3
        if mid<=low:mid=low+1
        assert low<mid<top,(l,dh,a,b,low,top,y)
        todo.extend([(low,mid),(mid,top)])
    return n

def circle(r,v,pts):
    # On t in [i/N,(i+1)/N], x=2t/(1+t^2), y=(1-t^2)/(1+t^2).
    N=2000
    end=830
    assert (N+end)**2>2*N*N
    def proj(u,w,i,j):
        k=i if u>=0 else j
        h=j if w>=0 else i
        return 2*N*k*u//(N*N+k*k)+(N*N-h*h)*w//(N*N+h*h)
    def width(i,j,swap,eps):
        def coords(a,b):return (eps*b,-a) if swap else (a,eps*b)
        x=[coords(a,b) for a,b in pts]
        return min(220000,max(v,sum(max(M-r,max(proj(s*a,s*b,i,j) for a,b in x))
                                     for s in (-1,1))))
    # Parametrize (x,eps*y), then (-y,eps*x).
    return min(sum(width(i,i+1,swap,eps) for swap in (0,1))
               for i in range(end) for eps in (-1,1))

def main():
    if not __debug__:raise SystemExit('assertions required')
    lprev=R0
    P=isqrt(D*D-M*M)+1
    t,d=dec(T),dec(D)
    u=one-dec(J)/2
    assert (u*d.sq()/(d.sq()+u.sq()-one)).l>dec(R0).u
    floor=I(3)+I(3).sqrt()/2+dec(J)
    def walls(r,w,h):
        for term in [one,w+(one-((w+one)/2).sq()).sqrt(),
                     (one+w*3)/4+(one-((I(3)+w)/4).sq()).sqrt()]:
            assert (I(2)+(h.sq()+(one-r.sq())*4).sqrt()+term).l>floor.u
    walls(dec(R0),dec(J)/2,one)
    n=m=0
    width=2*M
    for l,r,v,cap,p,cells in ROWS:
        assert lprev==l<r<=R1
        lprev=r
        assert 0<T-P-p<p<P
        f=(one+dec(P).sq()).sqrt()
        g=(one+dec(p).sq()).sqrt()
        h=(one+dec(T-P-p).sq()).sqrt()
        a=dec(l).sq()*4
        assert (f.sq()+g.sq()).l>a.u
        assert (f*(a-g.sq()).sqrt()+g*(a-f.sq()).sqrt()).l>(dec(l)*h*2).u
        y=(dec(l).sq()-(d.sq()/(dec(l)*2)-dec(l)).sq()).sqrt()
        assert (g+y*2).l>(t-dec(p)).u
        assert (I(4)+dec(P+p).sq()).l>t.sq().u
        w=dec(v)
        assert v>=V>=150000
        if v>V:
            u=one-w
            assert (u*d.sq()/(d.sq()+u.sq()-one)).l>dec(r).u
        assert 3*r*r<D*D<4*l*l
        altitude=d.sq()/dec(l)*(one-(d/(dec(l)*2)).sq()).sqrt()
        walls(dec(r),w,I(max(one.l,altitude.l)))
        assert ((t-(floor-dec(J)+w*2)*(PI/4-I('.25')))/sin_di(I('.25'))-w*3).u<dec(cap).l
        at=0
        for e,z,pts in cells:
            assert at==e<z
            at=z
            for x,b in pts:
                assert b
                n+=sections(l,r,v,cap,p,P,(e,z),b,x,abs(b))
            width=min(width,circle(r,v,pts))
            m+=1
        assert at+p>=P
    assert lprev==R1 and width>=J
    val=floor*(PI/4-I('.25'))+sin_di(I('.25'))*(I(4)+dec(J))
    assert val.l>t.u
    print('PASS vertical sections',n,'in',m,'cells, rational directions',width,'angular',val.l)
if __name__=='__main__':main()
