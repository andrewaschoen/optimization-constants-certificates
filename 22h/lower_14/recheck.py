"""Second verifier. Exact fractions with rational square root brackets.
No symmetry. Different scale, subdivision rule and angle evaluation."""
from fractions import Fraction as F
from math import isqrt

def root(x):
    assert x>=0
    return F(isqrt(x.numerator*10**20//x.denominator),10**10)
def above(x):return root(x)+F(1,10**10)
half=F(1,2)
q=F(1,4)
cut=F(1,10)
fee=F(16,9)
def radial(x):
    a,b=x
    mid=min(b,max(a,half))
    return 1-mid*(1-mid),1-min(a*(1-a),b*(1-b))
def add(u,v):
    assert 0<=u<=1 and 0<=v<=1
    return max(-1,u*v-above((1-u*u)*(1-v*v)))
def bound(x,y,S,U,delta,D,small,large,refine):
    l,r=x
    m,n=y
    a,A=radial(x)
    b,B=radial(y)
    # Initial angular cosine via two monotone pieces and AM-GM
    h=a-n*n
    if S>=a+n*n:H=root(1-n*n/S)
    elif S>=h:H=(S+h)/(2*above(S*a))
    elif U<=h:H=(U+h)/(2*above(U*a))
    else:H=root(h/a)
    assert 0<=H<=1
    def cost(p):
        return (2*a+p-1)/(2*above(a*(a+p)))
    base=1-half/a
    clip=D<l*(half+root(3*(b-q)))
    f=max((1-l)*(1-2*l),(1-r)*(1-2*r))
    gain=[]
    if clip:gain.append(fee*m-D)
    if small and l and delta>cut:gain.append((1-r)*(delta-cut)/r)
    j=0
    if gain and max(gain)>f:
        t=(max(gain)-f)/above(U)
        # If t h > f, the larger solution of d^2 - t d - (h^2-f)=0
        # is a lower bound. At h the quadratic is then strictly negative.
        if t*root(a-q)>f:
            d=(t+root(t*t+4*(a-q-f)))/2
            j=min(1,max(0,t*d-f))
    def aux(L,M):
        if not clip or M is None or r==1 or n>half:return -1
        P=root(b)*max(0,root(1-n*n)-above(3*n*n))/2
        k=fee*m-D-2*(1-l)**2-M
        P+=min(l*k/(2*(1-l)),r*k/(2*(1-r)))
        return min(1,P/above(U*(A+M))) if P>=0 else max(-1,P/root(S*(a+L)))
    def piece(L,M):
        u=max(add(H,cost(max(L,cut if large else 0))),aux(L,M))
        v=add(base,cost(max(j,L)))
        if u+v>0:return 5
        t=root((1-u*u)*(1-v*v))-u*v
        if t<=0:return -5
        return root(a)*t
    # Try the entire E range first. Refine only when needed.
    if not refine:return piece(0,None)
    cuts=[0,F(1,50),F(1,25),F(1,16),F(1,12),F(1,7),None]
    return min(piece(L,M) for L,M in zip(cuts,cuts[1:]))
def ok(box):
    x,y,z=box
    A,B=radial(x)
    C,D=radial(y)
    e=fee*x[0]*y[0]+z[0]
    f=fee*x[1]*y[1]+z[1]
    s=A+C-1+e
    t=B+D-1+f
    d=root(s)
    for small in (True,False):
        for large in (True,False):
            for refine in (False,True):
                X=bound(x,y,s,t,e,f,small,large,refine)
                if X==5:break
                Y=bound(y,x,s,t,e,f,not large,not small,refine)
                if Y==5 or (X>=0 and Y>=0 and d+X+Y>2):break
            else:return False
    return True
def main():
    splits=high=0
    stack=[([(F(0),F(1)),(F(0),F(1)),(F(0),F(10))],0)]
    while stack:
        box,depth=stack.pop()
        high=max(high,depth)
        if ok(box):continue
        assert depth<60 and splits<300000,(depth,splits,box)
        k=max(range(3),key=lambda i:(box[i][1]-box[i][0])*(F(9,10) if i==2 else 1))
        a,b=box[k]
        p=(a+b)/2
        for interval in ((p,b),(a,p)):
            kid=box.copy()
            kid[k]=interval
            stack.append((kid,depth+1))
        splits+=1
    print('PASS all rational boxes,',splits,'splits,',splits+1,'leaves, depth',high)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('assertions required')
    main()
