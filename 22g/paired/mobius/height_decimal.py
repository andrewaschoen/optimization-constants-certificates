"""Second implementation of the vector inequalities. Use python3 -B height_decimal.py.

Shares the older Decimal interval primitives with checked_dec.py. Uses a
different subdivision, a Bernstein quadratic test and normalized clearance.
"""
from checked_dec import DI as I, PI, dmin, dmax, sin_di as sin
from decimal import Decimal as D

L = I('3.36299','3.363')
T = I('3.363')
one = I(1)
B = I('.53')
B0= I('.37')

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
        grid=[I('-.37'),I('-.185'),I(0),q/2,q]
        if any(polar(i,i).l<=0 for i in grid): return False
        if any(polar(i,j).l<=0 for i,j in zip(grid,grid[1:])): return False
        ad=margin/(g+s)
        if (ad*(r-g+(one+s.sq()).sqrt()-s)).l<=t.u: return False
        if (ad*r-t).l<=0: return False
        # At this stage Q_d has negative x-component
        if (B*margin).l<=(t*(r+q)).u:return False
        den=margin*r-t*(r+q)
        if den.l<=0:return False
        loss=t*(r+q).sq()/den
        if (loss.sq()+B.sq()).u>=1: return False
        if (one+b.sq()/a.sq()-loss.sq()-(loss-b/a.sq()).pos()*q*2).l<=0: return False
        return clearance(d,r,t,margin,yp)
    if (path.sq()+d*(d-margin*2)).u<(path*2).l and localized(margin,yp): return True
    slope=k/(one-k.sq()).sqrt()
    if not yp.u:return False
    # Cover the fraction of the largest possible half vertical variation.
    todo=[(D(0),D(1),0)]
    while todo:
        low,high,dep=todo.pop()
        y0,y1=yp*I(low),yp*I(high)
        w=y1+yr
        margin1=margin
        if low>0:
            tan=y0*2/d
            al=one/(one+tan.sq()).sqrt()
            proj=al*(one-slope*tan)
            if proj.l<=0:return False
            left=(one+slope.sq())*9
            a2=proj.sq()*8
            a1=proj*16-left*al*2
            a0=I(8)-left
            root=((a1.sq()-a2*a0*4).sqrt()-a1)/(a2*2)
            rr=I(max(root.u,(one/(proj*2)).u,(((one+slope.sq())*I('1.5')-one)/proj).u))+I('.0001')
            mu=(one+rr*proj)*2/3 / (one+slope.sq())
            if mu.l>=1 and (rr*proj).l>=D('.5') and ((one+rr*proj).sq()*8).l>(left*(one+rr*al*2)).u:
                loss=yp.sq()*(one-I(low).sq())*4/(path+(d.sq()+y0.sq()*4).sqrt())
                vv=rr*loss+I('0.000001')
                margin1=dmax(margin,(d-vv)/2)
        piece=((d-margin1).sq()+y1.sq()).u<1 or (path.sq()+d*(d-margin1*2)).u<(path*2).l
        if piece and localized(margin1,y1):continue
        if dep>=4:return False
        mid=(low+high*2)/3
        todo.extend([(low,mid,dep+1),(mid,high,dep+1)])
    return True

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

def main():
    start='0'
    cap=None
    for end,value,c in [('0.059', '0.152829', '4.106875'), ('0.062', '0.1555', '4.087302'), ('0.064', '0.157277', '4.07428'), ('0.066', '0.15905', '4.061287'), ('0.068', '0.160821', '4.048309'), ('0.07', '0.162589', '4.035353'), ('0.071', '0.163471', '4.028889'), ('0.072', '0.164353', '4.022426'), ('0.073', '0.165234', '4.01597'), ('0.074', '0.166114', '4.009521'), ('0.075', '0.166994', '4.003072'), ('0.076', '0.167873', '3.996631'), ('0.0765', '0.168312', '3.993414'), ('0.077', '0.168751', '3.990197'), ('0.0775', '0.169189', '3.986987')]:
        stage(start,end,cap)
        start=end
        cap=I(c) if c else None
        scalars(end,I(value),cap)

    assert start=='0.0775'

if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    main()
