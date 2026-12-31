"""Second arm constraints for ten exterior vertices, s<=1.3."""
from high import Q,pi,down,up,ceil,r2,Rhi,uu,cosup,upper_axis,angle,cutoff,tab,bisect_left,isqrt

def crossing(v,m,l):
    # Upper component after hitting -e and travelling at most l of the final unit step.
    y=uu(l)
    b=v-l+l*l//Q
    if m-y>=b:return -down(m-y)
    f=y-m-b
    return ceil(Q*f,2*(up(b) if f<=0 else down(b)))
def arm(x,y,s,p,q,D,M,A,C):
    a,b=x;c,d=y;lo,hi=s;r=r2(a,b)
    sr=lo*lo//Q
    t1=min(A*(Q-c)+C*c,A*(Q-d)+C*d)//Q
    f=ceil(max((Q-a)*(Q-2*a),(Q-b)*(Q-2*b)),Q)
    delta=t1-M
    if b and D>p[1]:delta=max(delta,(Q-b)*(D-p[1])//b)
    t=(delta-f)*Q//(hi if delta>=f else lo)
    fp=ceil(max(a*(2*a-Q),b*(2*b-Q)),Q)
    tp=p[0]-M-fp
    tp=tp*Q//(hi if tp>=0 else lo)
    j=0
    for tilt,sub in ((t,f),(tp,fp)):
        if tilt>0:
            for _ in range(7):j=max(j,tilt*down(r-Q//4+j)//Q-sub)
        elif sub<0:j=max(j,tilt*up(Rhi(a,b)-sub)//Q-sub)
    xx=max(a,min(b,Q//4))
    w=D-p[1]-ceil(xx*(Q-2*xx),Q)
    xi=max(-b,w*Q//(2*(hi if w>=0 else lo)))
    if t>0 and a<Q:xi=max(xi,t*a//(2*(Q-a)))
    H0=angle(sr,r+q[0],uu(d))
    T=angle(r,r,Q);G=angle(r,9*Q//4,Q);Tq=angle(r+q[0],r,Q)
    def large(K,u2):
        if K<pi:return -8*Q
        if 2*K>=3*pi:return 3*Q
        return upper_axis(K,u2)
    esc=max(large(max(H0+2*G+2*T,angle(sr,9*Q//4,uu(d))+G+3*T),r),
            large(H0+Tq+2*T+G,9*Q//4))
    support=pi+1
    if a and c and b<Q and d<Q and b-a+d-c<Q//6:
        ell=max(0,min(ceil(q[1]*Q-a*A,Q-b),ceil(p[1]*Q-c*A,Q-d)))
        xx=max(a,min(b,Q//4))
        for i in (0,1,2,3,4,5):
            for z in (1,2,3,4,5,6):
                # Same supports on a 1/12 grid
                n=12+i-z
                k=(12+i)*(r+q[0]-Q)+z*(Q-uu(b))
                if k>n*r:temp=isqrt(n*k*Q)
                else:temp=(n*r+k)*Q//(2*(up(r) if n*r+k>=0 else down(r)))
                N=144*d*d+i*i*Rhi(x[0],x[1])*Q+12*i*d*Q+z*z*b*b
                N+=12*(z-i)*(M if z>=i else D)*Q+(12+i)*(i-z)*(q[1] if i>=z else q[0])*Q
                N+=((12+i)*z*ell-12*z*p[0])*Q-i*z*xx*(2*xx-Q)
                if N>=0:
                    w=temp-isqrt(N)-1
                    support=min(support,bisect_left(tab,-(w*Q//(12*(hi if w>=0 else lo)))))
    def beta(L):
        value=min(support,H0+angle(r+q[0],r+L,Q),angle(sr,r+L,uu(Q+d)))
        if not a or b==Q or d-c+b-a>Q//5:return value
        # Translate an estimate at E. Since |EQ|>=1.5 the cosine is nonnegative.
        Ce=r2(c,d)+max(t1,D+delta)
        CeHi=min(uu(hi+Q-a),Rhi(c,d)+ceil(M*Q-(Q-b)*p[0],a))
        ge=angle(Ce,Q+A,uu(d))+angle(Q+A,Q,Q)
        if 2*ge>pi or CeHi<Ce:return value
        base=down(Ce)*max(0,-tab[ge]-2)//Q
        result=0
        for l in [10,35,75,150,300,560,1000,2000,36000]:
            U=l*Q//1000
            if U<=L:continue
            z=base+(sr-CeHi-ceil(b*(Q-a),Q)-ceil((Q-a)*U,a))//2
            co=z*Q*Q//(hi*up(Rhi(a,b)+U) if z>=0 else lo*down(r+L))
            result=max(result,min(H0+angle(r+q[0],r+L,Q),bisect_left(tab,-co)))
            if result>=value:return value
            L=U
        return min(value,result)
    B=beta(0);Bj=beta(j);F=angle(r+j,r,Q)
    original=j
    step0=26*Q//100
    small=pi+1+bisect_left(tab,-isqrt(Q*Q-ceil(Q*step0*step0,r)))
    central=B+T+small<2*pi
    if central:
        for tilt,sub in ((t,f),(tp,fp)):
            if tilt>=0 or sub>=0:continue
            # Solve z + sub <= tilt sqrt(upper-r + z - variance) by a quadratic.
            vv=Rhi(a,b)-step0*(Q-step0)//Q
            # Negative side forces z+sub<=0. Quadratic in w=-(z+sub).
            # w^2+tilt^2*w-tilt^2*(vv-sub)>=0
            z2=ceil(tilt*tilt,Q)
            w=ceil(isqrt(z2*z2+4*z2*(vv-sub))+1-z2,2)
            j=max(j,-sub-w)
        Bj=beta(j);F=angle(r+j,r,Q)
    def part(L,U,n):
        k=B+F+angle(r+j,r+L,Q)
        if Bj+F>=pi:k=max(k,Bj+F+angle(r,r+L,Q))
        yield k,r+L,U
        if U<j or j==0:return
        h=max(L,j);top=-1
        for i in range(n):
            l=j*i//n;z=ceil(j*(i+1),n)
            k=B+angle(r,r+l,Q)+angle(r+l,r+h,Q)
            if k<=top or k<pi:continue
            length=Q if z>=j else ceil((U-j)*Q,U-z)
            X=crossing(r+j,r+h,length)
            co=ceil(X*Q,up(Rhi(a,b)+U) if X<=0 else down(r+h))
            # An upper cosine on [pi,2pi] means a lower angle subtracted from 2 pi.
            lower=max(0,bisect_left(tab,-(co+2))-1)
            k=min(k,2*(pi+1)-lower)
            cos2=Q-ceil(length*length,r+h)
            if cos2>0:k=min(k,pi+1+bisect_left(tab,-down(cos2)))
            top=max(top,k)
        yield top,r+h,U
    def cap(rows,amount):
        m=r+amount*(Q-b)//Q
        best=crossing(r+original,m,Q)
        for k,u2,U in rows:
            if k<pi:continue
            if 2*k>=3*pi:return 4*Q
            X=upper_axis(k,u2)
            v=Q+X
            if v<=best:continue
            if m>Q+u2+2*X:v=min(v,upper_axis(k+angle(u2,m,Q),m))
            if U<3*(Q-b):
                rr=Q+ceil(Q*U,Q-b)
                P=Q*rr
                g=xi-X
                f=rr-amount
                if 2*g>f:
                    if g*g>P:continue
                    dot=ceil(Q*(g*f+isqrt((P-g*g)*(4*P-f*f))+1),2*P)
                    v=min(v,X+dot)
            best=max(best,v)
        return best
    rows=list(part(0,36*Q,2))
    if b-a+d-c<22*Q//100 and cap(rows,0)>-Q//4:
        grid=[Q*i//1000 for i in [0,15,50,100,170,250,360,500,700,1000,1500,36000]]
        rows=[rec for l,h in zip(grid,grid[1:]) for rec in part(l,h,6)]
    if b-a+d-c<Q//400 and cap(rows,0)>-Q//5:
        grid=[i*Q//60 for i in range(91)]+[36*Q]
        rows=[rec for l,h in zip(grid,grid[1:]) for rec in part(l,h,16)]
    if j>original:rows.append((small,r,36*Q))
    return lambda z:cap(rows,z),esc
def solve(start,end,budget):
    stack=[([(0,Q),(0,Q),(start,end),(0,5*Q),(0,5*Q)],0)]
    n=depth=0;margin=10*Q;pair=pierced=0
    while stack:
        W,k=stack.pop();x,y,s,p,q=W
        a,b=x;c,d=y
        depth=max(depth,k);n+=1
        if a>d:continue  # reflection
        A=B=5*Q//4
        C=max(Q,cutoff(s[1],a+c-Q,True))
        center=(a*(Q-d)*A+c*(Q-b)*B+a*c*C)//(Q*Q)
        low=max(16*a*c//(9*Q),center)
        s=W[2]=(max(s[0],down(r2(a,b)+r2(c,d)-Q+low)),s[1])
        if s[0]>s[1]:continue
        M=uu(s[1])+Q-r2(a,b)-r2(c,d)
        D=max(low,s[0]*s[0]//Q+Q-Rhi(a,b)-Rhi(c,d))
        p=W[3]=(max(p[0],c*B//Q),min(p[1],ceil(M*Q*Q-a*((Q-d)*A+c*C),Q*(Q-b))) if b<Q else p[1])
        q=W[4]=(max(q[0],a*A//Q),min(q[1],ceil(M*Q*Q-c*((Q-b)*B+a*C),Q*(Q-d))) if d<Q else q[1])
        if p[0]>p[1] or q[0]>q[1]:continue
        left,large=arm(x,y,s,p,q,D,M,A,C)
        right,other=arm(y,x,s,q,p,D,M,B,C)
        U=left(0);V=right(0);cap=U+V
        target=s[0]-Q-10
        assert M<3*Q//2
        if cap>=target and b<Q and d<Q:
            E=min(ceil(Q*q[1]-a*A,Q-b),ceil(Q*p[1]-c*B,Q-d),
                  ceil(Q*Q*(M-center),(Q-b)*(Q-d)))
            need=5*Q//2-2*up(Q+max(0,E))
            forced=max(min(U,large)+V,U+min(V,other))
            if E<0:continue
            if a>0 and c>0:
                # First-order coefficients in the moving parameters.
                d1=ceil(M*Q-(Q-b)*p[0],a);d2=ceil(M*Q-(Q-d)*q[0],c)
                maxC=min(ceil(d1*Q-(Q-d)*A,c),ceil(d2*Q-(Q-b)*B,a))
                first=s[1]**2-2*Q**2-max(0,Q-b-d,a+c-Q)**2
                final_coeff=(maxC-2*Q)*Q
                twice=(d1+d2-2*Q-a-c)*Q
                if maxC<=5*Q//2:
                    for K in (Q//10,Q//8,Q//5,3*Q//10,42*Q//100):
                        if maxC+Q>=3*Q//2+K+46*isqrt((3*Q//4)*(3*Q//4+K))//27:continue
                        u=min(a,c)
                        z1=8*K*u-5*first
                        z2=8*K*Q-5*final_coeff
                        z3=5*twice-8*K*(Q+u)
                        if z1<0 or z2<0 or max(z3,0)**2>4*z1*z2:continue
                        cap1=(Q-u)*up(Q+E)+u*(Q-down(Q-2*K))+max(b-c,d-a)*Q
                        if s[0]>cap and s[0]*(s[0]-cap)>cap1:
                            pierced+=1
                            cap=-10*Q
                        break
            if need>0 and forced<target and cap>=target:
                pair+=1
                bins=7 if b-a+d-c>Q//100 else 21
                ae=ceil(Q*(2*Q-a-c+p[1]+q[1]),2*s[0])
                for _ in range(4):
                    total=forced
                    for i in range(bins):
                        h=i*need//bins;hp=(bins-1-i)*need//bins
                        total=max(total,min(U,left(h))+min(V,right(hp)))
                        if total>=cap:break
                    cap=min(cap,total)
                    if cap<target:break
                    g=s[0]-cap
                    bound=up(Q+E)
                    for t in (Q//8,Q//4,Q//2,Q,2*Q,4*Q,8*Q,16*Q,32*Q):
                        bound=min(bound,isqrt(Q*(Q+E)+2*t*ae+t*t)+1-t*g//Q)
                    larger=min(Q//2,5*Q//2-2*bound)
                    if larger<=need+50:break
                    need=larger
        if cap<target:margin=min(margin,s[0]-Q-cap);continue
        if k>94 or n>budget:
            print('unresolved',W,k,n,U,V,large,other,s[0]-Q-cap,pair,flush=True)
            return False
        h=max(range(5),key=lambda i:(W[i][1]-W[i][0])*(100,100,150,27,27)[i])
        a,b=W[h];m=(a+b)//2
        if not a<m<b:raise ArithmeticError(W)
        R=W[:];W[h]=(a,m);R[h]=(m,b)
        stack.extend([(R,k+1),(W,k+1)])
    print('ten low',start,end,'nodes',n,'depth',depth,'paired',pair,'piercing',pierced,'gap',margin,flush=True)
    return True
if __name__=='__main__':
    for i in range(10,13):
        if not solve(i*Q//10,(i+1)*Q//10,65000):raise ArithmeticError(i)
