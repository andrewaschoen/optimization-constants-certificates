"""Independent one-dimensional check of the sector implication.
Imports only fixed numerical data from the two-dimensional implementation.
Run via replay.py. Units in the input rows are millionths.
"""
from math import isqrt
from sector import ROWS,T,D,R0,R1,V,J
from checked_dec import DI as I, sin_di, PI
from decimal import Decimal as Dec

M=10**6
def dec(x):return I(Dec(x)/M)

def verify_row(row):
    l,r,v,cap,p,a,b=row
    r0,r1=dec(l),dec(r)
    t,d,y=dec(T),dec(D),dec(p)
    one=I(1)
    P=(d.sq()-one).sqrt()
    h=t-P-y
    assert 0<h.l<h.u<y.l<P.l
    # Use sin(alpha + beta) > sin(gamma) on the decreasing half.
    db=(one+y.sq()).sqrt()
    dc=(one+h.sq()).sqrt()
    assert (db.sq()+d.sq()).l>(r0.sq()*4).u
    combined=d*(r0.sq()*4-db.sq()).sqrt()+db*(r0.sq()*4-d.sq()).sqrt()
    assert combined.l>(r0*dc*2).u
    xlo=(one+y.sq())/(r1*2)-r1
    xhi=d.sq()/(r0*2)-r0
    assert (xlo.sq()*2).l>r1.sq().u and xlo.u<xhi.l<r0.l
    ylo=(r0.sq()-xhi.sq()).sqrt()
    yhi=(r1.sq()-xlo.sq()).sqrt()
    assert (db+ylo*2).l>(t-y).u
    def integral(x):
        n,d=x.as_integer_ratio()
        return n*M//d
    def down(z):return integral(z.l)
    def up(z):return integral(z.u)+1
    xl,xh,yl,yh=down(xlo),up(xhi),down(ylo),up(yhi)
    # For fixed x an outside point has y >= sqrt(1-(x-a)^2)-b.
    todo=[(-r,r)]
    seen=0
    while todo:
        x,X=todo.pop()
        seen+=1
        assert seen<30000
        y=max(0,isqrt(M*M-max((x-a)**2,(X-a)**2))-b)
        lower=max(0,x,-X)**2+y*y
        if lower>r*r:continue
        A=max(l+x,0)**2+y*y
        B=max(xl-X,0)**2+max(y-yh,0)**2
        C=max(max(xl-X,0)**2+(y+yl)**2,
              l*l+lower+2*(y*yl-max(X*xl,X*xh)))
        if max(A,B,C)>D*D:continue
        # Compare squared sums without separately rounding the two q's.
        def over(U,W,k):
            return k<0 or U+W>k*k or 4*U*W>(k*k-U-W)**2
        if over(max(0,A-M*M),max(0,C-M*M),T-p):continue
        if over(A,min(B,C),T-p):
            if over(B,C,2*T-down(db*2+PI*dec(v))):continue
            if l+xl+down(xhi+ylo)+y-X>cap:continue
        mid=(2*x+X)//3
        if mid<=x:mid=x+1
        assert x<mid<X,(row,x,X,y)
        todo.extend([(x,mid),(mid,X)])
    w=dec(max(v,V))
    u=one-dec(v)
    assert (u*d.sq()/(d.sq()+u.sq()-one)).l>r1.u
    floor=I(3)+I(3).sqrt()/2+w*2
    assert ((t-floor*(PI/4-I('.25')))/sin_di(I('.25'))-w*3).u<dec(cap).l
    for bound in [dec(b)*I(15).sqrt()/2,(dec(a)+dec(b)*I(15).sqrt())/4+one-r1,
                  (dec(a)+dec(b))/I(2).sqrt()+one-r1,I('.2')]:
        assert (w+bound).l>=dec(J).u
    return seen

def main():
    if not __debug__:raise SystemExit('Assertions required')
    assert ROWS[0][0]==R0 and ROWS[-1][1]==R1
    assert all(m[1]==n[0] for m,n in zip(ROWS,ROWS[1:]))
    counts=[verify_row(row) for row in ROWS]
    u=I(1)-dec(J)/2
    assert (u*dec(D).sq()/(dec(D).sq()+u.sq()-I(1))).l>dec(R0).u
    j=dec(J)
    floor=I(3)+I(3).sqrt()/2+j
    val=floor*(PI/4-I('.25'))+sin_di(I('.25'))*(I(4)+j)
    assert val.l>dec(T).u
    print("PASS vertical sections",counts,"total",sum(counts),"angular",val.l)

if __name__=='__main__':main()
