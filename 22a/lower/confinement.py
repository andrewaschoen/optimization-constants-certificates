"""Piecewise linear minorant of the elliptic calibration and final estimates."""
import runpy
from pathlib import Path
from math import comb
from fractions import Fraction as F
base=Path(__file__).parent
J=runpy.run_path(str(base/'joint.py'))
val,pi,req,D,pkg=(J[k] for k in ('val','pi','req','D','pkg'))
pts=[[0,2140],[20,1880],[40,1690],[60,1550],[80,1438],[100,1346],[120,1268],[140,1201],[150,1160],[155,1110],[160,1095],[180,1090],[190,1065],[200,1040],[204,1040]]
nodes=[(F(s,100),F(y,1000)) for s,y in pts]
def check_calibration():
    z=[F(comb(2*n,n)**2,16**n) for n in range(101)]
    # For each interval in the fine mesh use the right endpoint for
    # the decreasing elliptic integral and the left for the minorant.
    deficit=F(1)
    avg=F('1.04')
    for (l,a),(u,b) in zip(nodes,nodes[1:]):
        slope=(a-b)/(u-l)
        def cap(t):return t**4/4-9*t**5/80+t**7/224
        avg+=slope*(cap(u)-cap(l))
        for j in range(int(l*500),int(u*500)):
            x=F(j,500)
            v=val(1-((x+F(1,500)+F('.33'))/F('2.57'))**2)
            h=J['sumat'](list(map(val,z)),v)
            deficit=min(deficit,F(h.l,D)-(a-(x-l)*slope))
    print('Mean of minorant',val(avg),'margin',val(deficit))
    req(deficit>0 and avg>F('1.35848'),'elliptic profile')
    return avg

def core():
    G,Gk,H,m0,m2=J['build'](pkg)
    # Verify decreasingness of K(s) and of K(s)-.0181 F(s)
    # up to 2. On [2,sqrt(6)] verify decreasingness of K alone.
    for k in [0,pkg['alpha_th']/pkg['R_min']**2]:
        p=J['add'](J['add'](H[0],G,-1),Gk,-k)
        A=[J['zero'],J['zero']]+[12*j*p[j] for j in range(1,J['N']+1)]
        for l,u,slope in [('0','.5','1.3'),('.5','1.5','1'),('1.5','1.55','1'),('1.55','1.6','.3'),('1.6','1.8','.025'),('1.8','2','.25'),('2','2.45','0')]:
            l,u,slope=map(F,(l,u,slope))
            A[0]=8*(F('.055') if l==0 else F('.963'))/(3*pi)
            J['berncheck'](A,l*l/6,min(F(1),u*u/6),F('0.00001')+F('.0181')*slope*u**3)
        def K(s):
            s=F(s)
            return 4/(3*pi*s*s)-J['sumat'](p,val(s*s/6))
        print('Edge, drops',K(2),K(2)-K('2.04'),K(2)-K('2.24'))
        for u,goal in [('2.04','.002'),('2.24','.022')]:
            req((K(2)-K(u)).l>val(F(goal)).r,'drop',u)
        req(K(2).l>val(F('.167')).r,'edge')
    return m0,m2
if __name__=='__main__':
    core()
    check_calibration()
