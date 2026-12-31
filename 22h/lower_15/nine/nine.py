"""Closed integer comparison for nine exterior vertices. Scale Q for all lengths and squared lengths, H per radian."""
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
def tip(k,u2,pe,xi,b,escape):
    # k angular budget, u2 lower squared radius, pe upper on U excess
    if k<pi:return -10*Q
    if 2*k>=3*pi:return 4*Q
    X=upper_axis(k,u2)
    if escape:return Q+X
    def radial(m):
        if m<=Q+u2+2*X:return Q+X
        return upper_axis(k+angle(u2,m,Q),m)
    cap=min(Q+X,radial(Q+(Q-b)**2//Q))
    if pe<2*(Q-b):
        p=ceil(Q*pe,Q-b)
        g=xi-X
        M=(Q+p)*Q
        if 2*g>p:
            if g*g>M:return min(cap,radial(9*Q//4))
            dot=ceil(Q*(g*p+isqrt((M-g*g)*(4*M-p*p))+1),2*M)
            cap=min(cap,max(X+dot,radial(9*Q//4)))
    return cap
def side(x,y,z,p,q,S,M):
    a,b=x;c,d=y;r=r2(a,b)
    H0=angle(S,r+q[0],uu(d));T=angle(r,r,Q);Tq=angle(r+q[0],r,Q)
    f=ceil(max((Q-a)*(Q-2*a),(Q-b)*(Q-2*b)),Q)
    n=a*c//Q+z[0]-p[1]
    delta=c-ceil(b*d,Q)-z[1]
    if b and n>0:delta=max(delta,(Q-b)*n//b)
    t=(delta-f)*Q//up(M)
    j=0
    if t>0:
        for _ in range(6):j=max(0,t*down(r-Q//4+j)//Q-f)
    xx=max(a,min(b,Q//4))
    w=n-ceil(xx*(Q-2*xx),Q)
    xi=max(-b,w*Q//(2*(up(M) if w>=0 else down(S))))
    if t>0 and a<Q:xi=max(xi,t*a//(2*(Q-a)))
    def beta(L):return min(H0+angle(r+q[0],r+L,Q),angle(S,r+L,uu(Q+d)))
    B=beta(0);Bj=beta(j);F=angle(r+j,r,Q)
    def part(L,U,levels):
        K=B+F+angle(r+j,r+L,Q)
        if Bj+F>=pi:K=max(K,Bj+F+angle(r,r+L,Q))
        cap=tip(K,r+L,U,xi,b,False)
        if not j or U<j:return cap
        A=max(L,j)
        top=-1
        for i in range(levels):
            lo=j*i//levels;hi=ceil(j*(i+1),levels)
            k=B+angle(r,r+lo,Q)+angle(r+lo,r+A,Q)
            if k<=top or k<pi:continue
            if hi<j:
                length=ceil((U-j)*Q,U-hi)
                cos2=Q-length*length//(r+A)-1
                if cos2>0:k=min(k,pi+1+bisect_left(tab,-down(cos2)))
            top=max(top,k)
        return max(cap,tip(top,r+A,U,xi,b,False))
    cap=part(0,3*Q//2,2)
    if cap>Q//5 and b-a+d-c<13*Q//100:
        levels=[n*(Q//1000) for n in (0,20,65,140,240,360,510,700,1000,1500)]
        cap=max(part(l,u,5) for l,u in zip(levels,levels[1:]))
    if cap>Q//4 and b-a+d-c<4*Q//1000:
        cap=max(part(i*(Q//50),(i+1)*(Q//50),20) for i in range(75))
    far=angle(r,9*Q//4,Q)
    return max(cap,tip(angle(S,9*Q//4,uu(d))+far+2*T,r,0,0,b,True),
               tip(H0+2*far+T,r,0,0,b,True),tip(H0+Tq+T+far,9*Q//4,0,0,b,True))
def cover():
    stack=[([(0,Q),(0,Q),(0,3*Q//2),(0,6*Q),(0,6*Q)],0)]
    cuts=[0]*4;depth=0;margin=Q
    while stack:
        box,n=stack.pop()
        depth=max(n,depth)
        x,y,z,p,q=box
        a,b=x;c,d=y
        S=r2(a,b)+r2(c,d)-Q+a*c//Q+z[0]
        M=Rhi(a,b)+Rhi(c,d)-Q+ceil(b*d,Q)+z[1]
        if a>d or S>169*Q//100:cuts[0]+=1;continue
        if b<Q:p=box[3]=(p[0],min(p[1],ceil(z[1]*Q,Q-b)))
        if d<Q:q=box[4]=(q[0],min(q[1],ceil(z[1]*Q,Q-d)))
        if p[0]>p[1] or q[0]>q[1]:cuts[1]+=1;continue
        A=side(x,y,z,p,q,S,M)
        if A< -5*Q:cuts[2]+=1;continue
        D=side(y,x,z,q,p,S,M)
        gap=down(S)-A-D
        if gap>0:
            cuts[3]+=1;margin=min(margin,gap);continue
        if n>=106 or sum(cuts)>300000:
            raise ArithmeticError((n,box,S,A,D,gap,cuts))
        i=max(range(5),key=lambda j:(box[j][1]-box[j][0])*(100,100,60,18,18)[j])
        v,w=box[i]
        m=(v+w)//2
        assert v<m<w
        right=box[:];box[i]=(v,m);right[i]=(m,w)
        stack.extend([(right,n+1),(box,n+1)])
    print("nine closed",sum(cuts),"leaves",cuts,"depth",depth,"min gap units",margin)
if __name__=='__main__':cover()
