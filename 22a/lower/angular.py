"""Independent power-series tests of the joint tensor angular inequalities."""
import runpy
from pathlib import Path
basis=runpy.run_path(str(Path(__file__).with_name("joint.py")))
V,val,pi,F,D,pkg,req,zero,berncheck=(basis[z] for z in 'V val pi F D pkg req zero berncheck'.split())
def eneg(x):
    d=0
    while x>1:
        d+=1
        x=x/2
    t=s=val(1)
    for j in range(1,75):
        t=t*(-x.numerator)/(x.denominator*j)
        s=s+t
    return V(s.l-t.mag(),s.r)**(2**d)
def terms(pkg):
    for j in [1,2]:
        for a,c in zip(pkg['a'+str(j)],pkg['c'+str(j)]):
            p=[F(1),F(-2),F(0)] if j==1 else [F(1),F(-8,3),F(4,3)]
            z=[4*a, -8*a if j==2 else 0,0]
            w=[4*a,0,0]
            f=[p[1]-p[0],2*p[2]-p[1],-p[2]]
            t=[2*a*l for l in f]
            # r(x)=t(x)+2x(t'-t)
            r=[t[0],3*t[1]-2*t[0],5*t[2]-2*t[1],-2*t[2]]
            norms=[]
            for l in [z,w]:
                norms.append([-r[i]+(F(38,5)*l[i-1]/a if i else 0) for i in range(4)])
            yield a,(16*pi/5 if j==1 else 8*pi/7)*c,[z,w,[-x for x in t],*norms,p]
def checks(pkg=pkg,limit=F(331,10000),bound=F(42,1000)):
    # slots 0,1 are P/u and U/u. Slots 2--4 use the cost the specified limit.
    # slot 5 checks the linear tail. For u>=1024 the slowest exponential
    # is positive in slots 0 and 1 and dominates all others there.
    T=list(terms(pkg));amin=T[0][0]
    targets=[0,0,-limit,-limit,-limit,-bound]
    l=F(0)
    leaves=0
    while l<1024:
        w=min(max(F(1),l/2),1024-l)
        if l<6:w=min(w,6-l)
        M=99
        polys=[[zero]*(M+4) for i in targets]
        err=[0]*6
        for a,c,functions in T:
            x=a*l
            y=a*w
            e=c*eneg(x)
            if x>=36:
                for j,f in enumerate(functions):
                    err[j]+=e.mag()*sum(abs(v)*x**i for i,v in enumerate(f))
                continue
            req(y<=18,'exp size')
            ep=[e]
            for n in range(1,M+2):ep.append(ep[-1]*(-y.numerator)/(y.denominator*n))
            for j,f in enumerate(functions):
                err[j]+=ep[-1].mag()*sum(abs(v)*(x+y)**i for i,v in enumerate(f))
                for i in range(len(f)):
                    z=val(y**i*sum(f[k]*basis['comb'](k,i)*x**(k-i) for k in range(i,len(f))))
                    if not z.mag():continue
                    for n in range(M+1):polys[j][i+n]=polys[j][i+n]+z*ep[n]
        for j,p in enumerate(polys):
            if j==5 and l<6:continue
            try: berncheck(p,F(0),F(1),targets[j]+F(err[j],D))
            except ArithmeticError:
                print('failure',l,w,j,'error bound',val(F(err[j],D)));raise
        leaves+=1; l+=w
    for j in range(6):
        h=zero
        for a,c,functions in T:
            if a==amin and j<2:
                h=h+c*functions[j][0]
                continue
            decay=(a-amin if j<2 else a)*1024
            req(decay>3,'tail monotonic')
            h=h-V(0,c.mag())*eneg(decay)*val(sum(abs(k)*(1024*a)**i for i,k in enumerate(functions[j])))
        req(h.l>val(targets[j]).r,'tail',j,h)
    print('Angular inequalities and tail passed on',leaves,'intervals and the ray.')
if __name__=="__main__":checks()
