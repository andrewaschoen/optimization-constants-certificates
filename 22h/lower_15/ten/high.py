"""Closed integer comparison for ten exterior vertices. Scale Q for all lengths and squared lengths, H per radian."""
from math import isqrt, factorial
from bisect import bisect_left
Q=10**8
H=10000
pi=31415 # floor(pi H)
def cosine(k): # floor(Q times degree-20 upper Taylor sum)
    t=1
    a=k*k
    for i in range(20,0,-2):
        t=t*a+(-1)**(i//2-1)*(factorial(20)//factorial(i-2))*H**(22-i)
    return t*Q//(factorial(20)*H**20)
# negative upper bound
tab=[-cosine(i)-1 for i in range(pi+1)]
assert all(a<=b for a,b in zip(tab,tab[1:]))
assert tab[0]==-Q-1 and tab[-1]>=Q-2
assert pi*5<16*H and Q*16**22<5**22*factorial(22)
def down(x):return isqrt(Q*x)
def up(x):return down(x)+1
def angle(a,b,t): # lower squared radii and upper squared chord
    if a>b:a,b=b,a
    if b>a+t:
        p=down((b-t)*Q//b)
    else:
        n=(a+b-t)*Q*Q
        d=2*(isqrt(a*b*Q*Q)+(n>=0))
        p=max(-Q,min(Q,n//d))
    return bisect_left(tab,-p)
def r2(a,b):return 3*Q//4+max(0,a-Q//2,Q//2-b)**2//Q
def uu(a):return (a*a+Q-1)//Q
def ceil(n,d):return -((-n)//d)
def Rhi(a,b):return 3*Q//4+uu(max(Q//2-a,b-Q//2))
def cosup(K): # K upper on an angle in [pi,2pi], cosine increasing
    assert pi<=K<2*pi
    return -tab[min(pi,2*pi-K)]
def upper_axis(k,u2):
    c=cosup(k)
    return ceil((down(u2) if c<=0 else up(u2))*c,Q)
def cutoff(s,d,major):
    # Tangent for a simultaneous slide, with trial lengths decreasing by 1/40.
    for k in range(8):
        L=(5*Q//3 if major else 3*Q//2)-k*Q//40
        if L*L<2*Q*Q:break
        if 3*Q*s<L*(2*Q+d)+isqrt(2*(3*Q*Q-L*L))*(Q-d):
            return L*L//Q-Q
    return 0
def side(x,y,s,p,q,D,M,A,C):
    a,b=x;c,d=y;lo,hi=s;r=r2(a,b)
    t1=min(A*(Q-c)+C*c,A*(Q-d)+C*d)//Q
    f=ceil(max((Q-a)*(Q-2*a),(Q-b)*(Q-2*b)),Q)
    delta=t1-M
    if b and D>p[1]:delta=max(delta,(Q-b)*(D-p[1])//b)
    t=(delta-f)*Q//(hi if delta>=f else lo)
    j=0
    if t>0:
        for _ in range(7):j=max(0,t*down(r-Q//4+j)//Q-f)
    elif f<0:j=max(0,t*up(Rhi(a,b)-f)//Q-f)
    xx=max(a,min(b,Q//4))
    w=D-p[1]-ceil(xx*(Q-2*xx),Q)
    xi=max(-b,w*Q//(2*(hi if w>=0 else lo)))
    if t>0 and a<Q:xi=max(xi,t*a//(2*(Q-a)))
    H0=angle(lo*lo//Q,r+q[0],uu(d))
    def beta(L):return min(H0+angle(r+q[0],r+L,Q),angle(lo*lo//Q,r+L,uu(Q+d)))
    B=beta(0);Bj=beta(j);F=angle(r+j,r,Q)
    def last(K,u2,U):
        if K<pi:return -8*Q
        if 2*K>=3*pi:return 4*Q
        X=upper_axis(K,u2)
        cap=Q+X
        if r>Q+u2+2*X:cap=min(cap,upper_axis(K+angle(u2,r,Q),r))
        if U<3*(Q-b):
            rr=Q+ceil(Q*U,Q-b);g=xi-X
            if 2*g>rr:
                P=Q*rr
                if g*g>P:return -8*Q
                dot=ceil(Q*(g*rr+isqrt((P-g*g)*(4*P-rr*rr))+1),2*P)
                cap=min(cap,X+dot)
        return cap
    def part(L,U,levels):
        K=B+F+angle(r+j,r+L,Q)
        if Bj+F>=pi:K=max(K,Bj+F+angle(r,r+L,Q))
        val=last(K,r+L,U)
        if not j or U<j:return val
        h=max(L,j);top=-1
        for i in range(levels):
            m=j*i//levels;n=ceil(j*(i+1),levels)
            k=B+angle(r,r+m,Q)+angle(r+m,r+h,Q)
            if k<=top or k<pi:continue
            if n<j:
                length=ceil((U-j)*Q,U-n)
                cos2=Q-ceil(length*length,r+h)
                if cos2>0:k=min(k,pi+1+bisect_left(tab,-down(cos2)))
            top=max(top,k)
        return max(val,last(top,r+h,U))
    # Late crossing on UW. Maximize the axial expression separately.
    late=-10*Q
    for i in range(6):
        l=i*Q//6;u=ceil((i+1)*Q,6)
        sq=r+j-Q//4+max(0,l-Q//2,Q//2-u)**2//Q
        if sq<=r-uu(u):late=max(late,-down(r-uu(u)))
        else:
            n=uu(u)-r-sq
            late=max(late,ceil(Q*n,2*(up(sq) if n<=0 else down(sq))))
    cap=part(0,36*Q,2)
    if cap>-Q//4 and b-a+d-c<22*Q//100:
        grid=[Q*i//1000 for i in [0,15,50,100,170,250,360,500,700,1000,1500,36000]]
        cap=max(part(l,h,6) for l,h in zip(grid,grid[1:]))
    return max(cap,late)
def run(lo,hi):
    stack=[([(0,Q),(0,Q),(lo,hi),(0,10*Q),(0,10*Q)],0)]
    n=depth=0;margin=10*Q
    while stack:
        W,k=stack.pop();x,y,s,p,q=W
        a,b=x;c,d=y
        depth=max(depth,k);n+=1
        if a>d:continue
        A=cutoff(s[1],a-d,False);B=cutoff(s[1],c-b,False);C=cutoff(s[1],a+c-Q,True)
        low=max(16*a*c//(9*Q),(a*(Q-d)*A+c*(Q-b)*B+a*c*C)//(Q*Q))
        s=W[2]=(max(s[0],down(r2(a,b)+r2(c,d)-Q+low)),s[1])
        if s[0]>s[1]:continue
        M=uu(s[1])+Q-r2(a,b)-r2(c,d)
        D=max(low,s[0]*s[0]//Q+Q-Rhi(a,b)-Rhi(c,d))
        p=W[3]=(max(p[0],c*B//Q),min(p[1],ceil(M*Q*Q-a*((Q-d)*A+c*C),Q*(Q-b))) if b<Q else p[1])
        q=W[4]=(max(q[0],a*A//Q),min(q[1],ceil(M*Q*Q-c*((Q-b)*B+a*C),Q*(Q-d))) if d<Q else q[1])
        if p[0]>p[1] or q[0]>q[1]:continue
        U=side(x,y,s,p,q,D,M,A,C)
        V=side(y,x,s,q,p,D,M,B,C)
        gap=s[0]-U-V-Q
        if gap>10:margin=min(gap,margin);continue
        if k>90 or n>80000:raise ArithmeticError((lo,W,k,n,U,V,gap))
        h=max(range(5),key=lambda i:(W[i][1]-W[i][0])*(100,100,150,17,17)[i])
        a,b=W[h];m=(a+b)//2
        assert a<m<b
        R=W[:];W[h]=(a,m);R[h]=(m,b)
        stack.extend([(R,k+1),(W,k+1)])
    print('ten high',lo,hi,'nodes',n,'depth',depth,'gap',margin,flush=True)
if __name__=='__main__':
    for i,j in [(15,17),(14,15),(13,14)]:run(i*Q//10,j*Q//10)
