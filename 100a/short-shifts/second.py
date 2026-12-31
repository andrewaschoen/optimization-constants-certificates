"""An alternative enclosure based on the scalar cosine recurrence."""
from flint import arb,ctx
from pathlib import Path
import subprocess,sys,json,hashlib
ctx.prec=150
Q=2**60
def check(ok):
    if not ok:raise ValueError('check failed')
def fixed(a):
    z=int(a.floor().unique_fmpz()) if a.floor().is_exact() else None
    if z is None:z=int(a.mid().floor().unique_fmpz())
    check(abs(a-z)<1)
    return z
def radius(key):
    k,i,j=key
    if k=='rat':return arb(i)/j
    if k=='sqrt_rat':return (arb(i)/j)**arb('0.5')
    check(k=='q33')
    return ((arb(i)+j*arb(33).sqrt())/1296).sqrt()
def verify(exe,data,start,end,step,block):
    check(hashlib.sha256(data).hexdigest()=='f6f2e5ebb6895cd4970864f42106628ad3bd7c2df4b2381d444ac28b4d383c6f')
    c=json.loads(data);n=(end-start)*step
    check(start>0 and end>start and (end-start)%block==0)
    out=[(294,n,step*block)]
    err=arb(0);W=arb(0)
    for tag,w in zip(c['bessel_radii'],c['bessel_weights'],strict=True):
        r=radius(tag);check(r>0)
        a=w*(2/(arb.pi()*r)).sqrt()
        b=r*start-arb.pi()/4
        u=r/step
        out.append((fixed(Q*b.cos()),fixed(Q*(b+u).cos()),fixed(Q*u.cos()),fixed(a)))
        W+=abs(a)
        err+=3+abs(a)*(1/(4*start*r)+u*u/8+arb(4)*(n+2)**2/Q)
    check(len(out)==295)
    E=fixed(err)+2; B=fixed(W)+2
    check(E>err and B>W)
    print('scalar cosine audit',start,end,step,block,n,'error',E,'absolute',B,flush=True)
    inp=''.join(' '.join(map(str,line))+'\n' for line in out)
    vals=list(map(int,subprocess.check_output([str(Path(exe).resolve())],input=inp.encode()).split()))
    check(len(vals)*block*step==n)
    M=19725641835
    check((start,end,step,block)==(3960,1003960,5,20))
    den=100000000
    parameters=((16850076694,34593422,535),(1998059070,25211532,22910),(4975406960,25205756,23552))
    terms=[]
    left=M*den
    for w,a,q in parameters:
        check(w>0 and den<4*a<2*den)
        u=q*start*start
        p=u**128
        def num(z,p=p,u=u,a=a):
            y=(u+z)**128; h=(u+4*z)**128
            return den*(y-p)*h-a*(h-p)*y,y*h
        check(num(start**2)[0]<0)
        terms.append((w,num))
        left-=w*(den-a)
    check(left>0 and left**2*end>=(den*B)**2)
    # Round each weighted term upwards to a multiple of 10^-8.
    for j,observed in enumerate(vals):
        x=start+block*j
        y=x+block
        slack=M*den
        for w,fn in terms:
            p,d=fn(y*y)
            slack+=min(0,(-w*p)//d)
        rem=max(0,E-observed)
        check(slack>0 and x*slack*slack>=(rem*den)**2)
    print('scalar PASS',len(vals),'closed blocks and tail, upper rounding per term 1/100000000',flush=True)
if __name__=='__main__':
    verify(sys.argv[1],Path(sys.argv[2]).read_bytes(),*map(int,sys.argv[3:7]))
