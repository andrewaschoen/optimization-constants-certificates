"""Independent high-frequency enclosure supplement. Run after radial.py."""
import hashlib,json,subprocess,sys,math
from pathlib import Path
from flint import arb,ctx
from radial import rad,PIN
ctx.prec=128
def need(ok,reason):
    if not ok: raise ArithmeticError(reason)
def integer(x):
    a=round(float(x))
    need(abs(x-a)<1,'approximation')
    return a
Q=1<<50
M=19725641835
def cover(c,exe,T,end,step,block):
    need(0<T<end and step>0 and (end-T)%block==0,'range')
    root=(2/arb.pi()).sqrt()
    terms=[]; W=B=E=arb(0)
    for key,w in zip(c['bessel_radii'],c['bessel_weights'],strict=True):
        r=rad(key);need(r>0 and type(w)==int,'row')
        weight=root*w/r.sqrt()
        W+=abs(weight); E+=abs(weight)/(4*r); B+=abs(weight)*r*r
        a=T*r-arb.pi()/4; b=r/step
        terms.append([integer(x) for x in (weight,Q*a.cos(),Q*a.sin(),Q*b.cos(),Q*b.sin())])
    n=len(terms); k=(end-T)*step
    need(n==294 and k<=16000000,'term count')
    # Render upper integer enclosures. No floating approximation is trusted.
    def up(x):
        a=math.ceil(float(x))+2
        need(x<a,'up')
        return a
    total=up(W); phase=up(E/T); interp=up(B/(8*step*step))
    rounding=up(W*(2+6*k)/Q+3*n)
    error=phase+interp+rounding
    print('input',T,end,step,block,k,n,'absolute',total,'errors',phase,interp,rounding,flush=True)
    data='\n'.join(' '.join(map(str,row)) for row in [[n,k,block*step]]+terms)+'\n'
    scores=subprocess.check_output([str(Path(exe).resolve())],input=data.encode()).decode().splitlines()
    need(len(scores)==(end-T)//block,'missing block')
    # L is a lower bound for H on that closed block.
    blocks=[]
    for j,line in enumerate(scores):
        u=T+j*block
        a,idx=map(int,line.split())
        need((u-T)*step<=idx<=(u+block-T)*step,'index')
        loss=max(0,error-a)
        lower=-1-math.isqrt(loss**2//u)
        need(lower<0 and lower**2*u>loss**2,'square root')
        blocks.append((u,u+block,lower,idx))
    # The same absolute bound as radial.py, normalized by sqrt(t).
    tail=-1-math.isqrt(total**2//end)
    need(tail<0 and tail**2*end>total**2,'infinite tail')
    print('lowest finite',min(blocks,key=lambda x:x[2]),'tail lower',tail)
    return blocks,tail
rows=[(535,34593422,16850076694),(22910,25211532,1998059070),(23552,25205756,4975406960)]
from fractions import Fraction as F
def compare(bounds,tail):
    def psi(t,q,a):
        u=q*3960**2
        return 1-a-F(u,u+t*t)**128+a*F(u,u+4*t*t)**128
    data=[(q,F(A,10**8),lam) for q,A,lam in rows]
    for q,a,lam in data:
        need(F(1,4)<a<F(1,2) and lam>0,'sign')
        need(psi(0,q,a)==0 and psi(3960,q,a)<0,'low range')
    worst=M+tail
    reserve=worst-sum(lam*(1-a) for q,a,lam in data)
    need(reserve>=0,'tail')
    margins=[]
    # max(0,psi) is nondecreasing. Later blocks with lower floors
    # also certify all earlier blocks with higher floors.
    for u,v,lo,_ in reversed(bounds):
        if M+lo>=worst:continue
        worst=M+lo
        rem=worst-sum(lam*max(0,psi(v,q,a)) for q,a,lam in data)
        need(rem>=0,'block')
        margins.append((math.floor(10**6*rem),u,v))
    print('complex PASS',len(bounds),'blocks,',len(margins),'record minima, smallest slack in millionths and location',min(margins),'tail millionths',math.floor(10**6*reserve))
if __name__=='__main__':
    src=Path(sys.argv[2]).read_bytes()
    need(hashlib.sha256(src).hexdigest()==PIN,'source checksum')
    params=tuple(map(int,sys.argv[3:7]))
    need(params==(3960,1003960,8,16),'mesh')
    compare(*cover(json.loads(src),sys.argv[1],*params))
