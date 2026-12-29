"""Final scalar tests with outward intervals and an integer crossing split."""
from pathlib import Path
from fractions import Fraction as F
import runpy
base=Path(__file__).parent
J=runpy.run_path(str(base/'joint.py'))
val,pi,req,D,pkg=(J[k] for k in ('val','pi','req','D','pkg'))
def dec(x):return val(F(x))
def exp_upper(x):
    req(x.l>0,'positive')
    p=val(1)
    for i in range(38,0,-1):p=1+x*p/i
    return 1/p
def final():
    A,a,c,s,h,al=[val(pkg[u]) for u in ('Ms','a','c1_sub','s2','c2_sub','alpha_th')]
    H=8*pi*a*c/3
    p=16/(9*pi*pi)
    E=p*h/(4*pi.sqrt()*s*s.sqrt())
    B=p*(A-H-h)
    T=p*(H*9*a/32+3*h/(2*(pi*s).sqrt()))+al*dec('.095618547')+2*dec('.0331')/9
    D0=E+p*H*(a**3)/128
    R=dec('4.3')
    g=4*dec('1.143909')/(3*dec('2.57'))
    req((g*9/16/R**2).r<dec('.0181').l and (g*dec('1.35848')).l>dec('.80621').r,'calibration')
    req((4*pi*dec('1.238254')).l>dec('15.56035').r,'curvature')
    print('B,T,D0,E',B,T,D0,E)
    m,b,t,d0,e,q=map(dec,['1.635843697','.076970327','1.018564514','1.14580161','1.13813712','.80621'])
    req(B.r<b.l and T.r<t.l and D0.l>d0.r and E.r<e.l,'master coefficients')
    d=d0+dec('15.56035')
    def f(w,i):
        return m+b*w+(t-(0 if i==1 else q))*w**2-(d if i==1 else d0)*w**4+e*w**4*exp_upper(4*s/w**2)
    def test(cross,ratio,branch):
        C=dec(ratio)
        v=(3*C/4)**4*cross**3
        lo,hi=0,10**14
        while hi-lo>1:
            mid=(hi+lo)//2
            if (val(F(mid,10**13))**12).r<v.l:lo=mid
            else:hi=mid
        r=J['V'](val(F(lo,10**13)).l,val(F(hi+1,10**13)).r)
        req((val(F(hi+1,10**13))**12).l>v.r,'root')
        y=1/r
        if branch==1:
            req((4*(d-e)*y**3-b-2*t*y).l>0 and (12*(d-e)*y**2-2*t).l>0,'first derivative')
        else:
            req(r.l>R.r and (t-q).l>0 and (b-4*d0*y**3).l>0,'second derivative')
        M=f(y,branch)
        margin=(val(4)/3)**4*(4*pi)**3-C**4*M**3
        req(margin.l>0,'target',cross,margin)
        print('Excluded',cross,ratio,'R',r,'fourth-power margin',margin)
    test(48,'6.08175',1)
    test(49,'6.08170',1)
    test(50,'6.08175',2)
    r=dec('4.387788')
    req((r**12-(3*dec('6.08175')/4)**4*49**3).l>0,'outer radius')
    req(((3*dec('6.08170')/4)**4*49**3-dec('4.3877')**12).l>0,'inner radius')
    slack=f(1/r,1)*r**4-4*pi*49
    req(slack.r<dec('.0065').l,'budget',slack)
    print('Slack at the rounded outer endpoint',slack)
    req(((val(4)/3)**4*(4*pi)**3-dec('6.15268')**4*dec('1.635719964')**3).l>0,'leading coefficient')
    print('Uniform 6.08170, large-crossing liminf 6.15268 and near-equality tests passed.')
if __name__=='__main__':final()
