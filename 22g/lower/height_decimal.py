"""Second implementation of the vector inequalities. Use python3 -B height_decimal.py.

Shares the older Decimal interval primitives with checked_dec.py. Uses a
different subdivision, a Bernstein quadratic test and normalized clearance.
"""
from checked_dec import DI as I, PI, dmin, dmax, sin_di as sin
from decimal import Decimal as D

L = I('3.33999','3.340')
T = I('3.340')
one = I(1)
B = I('.50')
B0= I('.42')

def clearance(d,r,t,m,yp):
    # Divide distances by tau. qx cannot exceed either bound.
    start = (m/(r-B)).l
    if not 0 < start < 1: return False
    todo = [(start,D(1),0)]
    while todo:
        lo,hi,depth = todo.pop()
        tau = I(lo,hi)
        h = (one-tau)*r
        x = dmin(d-m, r-m/tau).pos()
        e = dmin(t,h)
        diag = (e*(h*2-e)).pos()
        # Disk intersection abscissa
        xc = (d.sq()+(tau*2-one)*r.sq())/(d*2)
        yc = h
        if xc.l >= 0 and xc.u <= d.l:
            # Factor the difference of squares to avoid interval cancellation.
            y2 = t*(r+d)*(d+(tau*2-one)*r)*(d-(tau*2-one)*r)/(d.sq()*4)
            yc = dmin(h,y2.pos().sqrt())
        if (x.sq()+dmax((yc+yp).sq(),diag)/tau.sq()).u < 1: continue
        if depth >= 17: return False
        mid = (lo+hi)/2
        if not lo < mid < hi: return False
        todo.extend([(lo,mid,depth+1),(mid,hi,depth+1)])
    return True

def certify(z,f,cap):
    d = (L+one/L)/2-z
    g0 = (L-one/L)/2+z
    r0 = (one+g0.sq()).sqrt()
    t = f*L*z*2/(r0+d)
    r = d+t
    g = (r.sq()-one).sqrt()
    s = L-I(2)
    if not d.l>g.u or not g.l>s.u: return False
    # Alternative form of the rim deficit
    e = (one-f)*L*z*2/(g0+g)*(one+t/(r0+d))
    path = d+e
    yp = ((d+path)*e).sqrt()/2
    yr = ((r+d)*t).sqrt()/2
    w = yp+yr
    a = g/d
    b = (I(2)-t*(r+d))/(d*2)
    if b.l<=B0.u or a.u>=1: return False
    upper = (a*s-b).pos().u
    if cap:
        left = D(0)
        for _ in range(10):
            cut = (left+upper)/2
            h = I(cut)
            y = (one+((b+h)/a).sq()-h.sq()).sqrt()
            if ((d+h).sq()+(d+y).sq()).l > cap.sq().u:
                upper = cut
            else:
                left = cut
    q=I(upper)
    k=q/(one+((b+q)/a).sq()).sqrt()
    if k.u>=1: return False
    rho=one/(I(3)/(one+k.sq()*8).sqrt()-one)
    margin=(d-rho*e-I('.000001'))/2
    if margin.l<=0 or path.u>=2: return False
    def localized(margin,yp):
        if (k*w).u >= (margin*(one-k.sq()).sqrt()).l: return False
        # Polar form of the quadratic. The Bernstein coefficients on [u,v]
        # are P(u,u), P(u,v), P(v,v).
        def polar(u,v):
            return margin.sq()*(one+(u+b)*(v+b)/a.sq()-u*v)-w.sq()*(r+u)*(r+v)
        for cut in [B0,B]:
            if ((one-cut.sq()).sqrt()*margin).l <= (w*(r-cut)).u: return False
        grid=[I('-.42'),I('-.21'),I(0),q/2,q]
        if any(polar(i,i).l<=0 for i in grid): return False
        if any(polar(i,j).l<=0 for i,j in zip(grid,grid[1:])): return False
        ad=margin/(g+s)
        if (ad*(r-g+(one+s.sq()).sqrt()-s)).l<=t.u or (B*ad).l<=t.u: return False
        if (ad*r-t).l<=0: return False
        loss=t*(r+q)/(ad*r-t)
        if (loss.sq()+B.sq()).u>=1: return False
        if (one+b.sq()/a.sq()-loss.sq()-(loss-b/a.sq()).pos()*q*2).l<=0: return False
        return clearance(d,r,t,margin,yp)
    if (path.sq()+d*(d-margin*2)).u<(path*2).l and localized(margin,yp): return True
    if yp.l<=0: return False
    slope=k/(one-k.sq()).sqrt()
    # Select the largest eligible vertical range rounded down.
    excess=one-(d-margin).sq()
    if excess.l<=0: return False
    trial=min((excess.sqrt()/yp).l,D('.995'))
    for choice in [trial-D('.001'),D('.97'),D('.94'),D('.91'),D('.88'),D('.85'),D('.96'),D('.93'),D('.90'),D('.87')]:
        ratio=I(choice)
        if ratio.l<=0: continue
        Y=ratio*yp
        if (Y.sq()+(d-margin).sq()).u>=1: continue
        xlow=(d-path*(one-ratio.sq()).sqrt())/2
        if xlow.l<=0: continue
        tan=Y/xlow
        al=one/(one+tan.sq()).sqrt()
        proj=al*(one-slope*tan)
        if proj.l<=0: continue
        left=(one+slope.sq())*9
        # Solve the quadratic in r, taking the larger root.
        a2=proj.sq()*8
        a1=proj*16-left*al*2
        a0=I(8)-left
        root=((a1.sq()-a2*a0*4).sqrt()-a1)/(a2*2)
        rr=I(max(root.u,(one/(proj*2)).u,(((one+slope.sq())*I('1.5')-one)/proj).u))+I('.0001')
        mu=(one+rr*proj)*2/3 / (one+slope.sq())
        if mu.l<1 or (rr*proj).l<D('.5'): continue
        if ((one+rr*proj).sq()*8).l <= (left*(one+rr*al*2)).u: continue
        # Rationalize the difference of lengths.
        loss=(yp.sq()-Y.sq())*4/(path+(d.sq()+Y.sq()*4).sqrt())
        vv=rr*loss+I('0.000001')
        if (path.sq()+d*vv).u >= (path*2).l: continue
        if localized((d-vv)/2,yp) and localized(margin,Y): return True
    return False

def stage(begin,end,cap):
    pending=[(I(begin,end),I(0,1),0)]
    accepted=n=0
    while pending:
        z,f,depth=pending.pop()
        n+=1
        if n>30000 or depth>45: raise ValueError(('unfinished',z.l,z.u,f.l,f.u))
        if certify(z,f,cap):
            accepted+=1
            continue
        # Prefer cuts in lambda for narrow bands
        first=(z.u-z.l)*D(40)>f.u-f.l
        i=z if first else f
        middle=(i.l+i.u)/2
        assert i.l<middle<i.u
        for j in [I(i.l,middle),I(middle,i.u)]:
            pending.append((j,f,depth+1) if first else (z,j,depth+1))
    assert n==2*accepted-1
    print('PASS DEC30 gap through',end,'nodes',n,'leaves',accepted,flush=True)

def scalars(z,v,next_cap):
    d=(T+one/T)/2-I(z)
    p=(d.sq()-one).sqrt()
    q=T-p*2
    assert d.sq().l>2 and d.u<2 and 0<q.l and q.u<p.l
    r=d.sq()/(d.sq()*4-one-q.sq()).sqrt()
    u=one-v
    assert (d/2).u<r.l and r.u<1 and (r-u).u<(one-r.sq()).sqrt().l
    assert (r*(d.sq()+u.sq()-one)).u<(u*d.sq()).l
    floor=I(3)+I(3).sqrt()/2+v*2
    for item in [one,v+(one-((one+v)/2).sq()).sqrt(),
                 (one+v*3)/4+(one-((I(3)+v)/4).sq()).sqrt()]:
        assert (I(2)+(I(5)-r.sq()*4).sqrt()+item).l>floor.u
    if next_cap:
        assert ((T-floor*(PI/4-I('.25')))/sin(I('.25'))-v*3).u<next_cap.l
    else:
        big=I(4)+v*2
        def cos(x): return sin(PI/2-x)
        z0,h=I('.2437'),I('.0336')
        p=z0-h*2
        k=I('.0685')
        delta=p/2-k
        w=I('.249')
        assert 0<delta.l<w.l and w.u<(PI/8).l and (p*3).u<(PI/2).l
        assert (z0+h*2+p).u<(PI/2).l and (z0+h).u<(PI/4).l
        ordinary=floor*(PI/4-w)+big*sin(w)
        high=ordinary+big*sin(w)*(one/cos(k)-one)
        pair=ordinary+big*sin(delta)-floor*delta
        balanced=(cos(h*2)*2+v)*sin(z0)*2+big*h+floor*(PI/4-z0-h)
        assert min(high.l,pair.l,balanced.l)>T.u
        print('PASS DEC30 angular lower endpoints',high.l,pair.l,balanced.l)

def main():
    start='0'
    cap=None
    for end,value,c in [('.060','.1645','3.929'),('.066','.1699','3.890'),('.070','.1734','3.864'),('.073','.1760','3.845'),('.0752','.1780',None)]:
        stage(start,end,cap)
        start=end
        cap=I(c) if c else None
        scalars(end,I(value),cap)

if __name__=='__main__':
    test=certify(I('.075199998950958251953125','.0752'),I('.2690981328487396240234375','.26909816265106201171875'),I('3.845'))
    print('Local clearance regression',test,flush=True)
    assert test
    if not __debug__: raise SystemExit('Assertions required')
    main()
