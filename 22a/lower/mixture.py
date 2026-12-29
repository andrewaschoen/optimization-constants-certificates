"""Certificate for a mixture of curvature tests. Standard Python 3.10+."""
from fractions import Fraction as F
from math import comb,isqrt,factorial
from pathlib import Path
import runpy
folder=Path(__file__).parent
disk=runpy.run_path(str(folder/'disk_average.py'))
req=disk['req']
P=F('1.143909')
pi0=F('3.14159265')
pi1=F('3.141593')
# Run both data sets by default. Breaks and radii in thousandths, masses
# in millionths. Profile abscissas in hundredths, ordinates in 1/100000.
case=globals().get("case",1)
if case==1:
    R=F('3.88')
    delta=F('.057')
    Rstar=F('3.92')
    offsets=[3,11,25,43,107]
    width=258
    target=F('1.02142')
    mix=[[1850,1550,14241],
         [1900,1550,24790],
         [1950,1400,45178],
         [2000,1400,26033],
         [2000,1600,39256],
         [2050,1600,87136],
         [2100,1300,68638],
         [2100,1350,53594],
         [2150,1400,30053],
         [2150,1450,51583],
         [2150,1550,51646],
         [2200,1500,114866],
         [2200,1600,10233],
         [2250,1250,18681],
         [2250,1350,37035],
         [2250,1550,28385],
         [2250,1700,45154],
         [2300,1550,25014],
         [2300,1650,94926],
         [2350,1450,89463],
         [2400,1500,39331],
         [2450,1150,88],
         [2450,1300,4676]]
    # Distances in hundredths. Values in hundred-thousandths.
    knots=[0,20,40,60,80,100,110,120,130,140,145,150,155,160,175,180,185,190,195,200]
    values=[125540,106816,93199,84844,78026,73009,71236,69337,60125,40625,34225,30375,28450,27640,26845,26120,24770,22620,19570,15470]
    plateaux=[(204,15470),(210,11435),(215,3014),(216,0)]
else:
    req(case==2)
    R=F(4)
    delta=F('.054')
    Rstar=F('4.04')
    offsets=[3,11,24,42,103]
    width=250
    target=F('1.026101')
    mix=[[1850,1350,18262],
         [1900,1550,27831],
         [1950,1450,3963],
         [1950,1700,47039],
         [2000,1350,10734],
         [2000,1400,24590],
         [2000,1600,38580],
         [2050,1500,40678],
         [2050,1600,52955],
         [2100,1600,56550],
         [2100,1650,71718],
         [2150,1550,128526],
         [2150,1650,9851],
         [2200,1300,54189],
         [2200,1400,73819],
         [2250,1450,128017],
         [2300,1500,117461],
         [2350,1350,68449],
         [2350,1450,7031],
         [2400,1650,18493],
         [2450,1350,1264]]
    # Distances in hundredths. Values in hundred-thousandths.
    knots=[0,20,40,60,80,100,110,120,130,140,145,150,155,160,175,180,185,190,195,200]
    values=[125490,106917,93449,84658,78209,72510,71297,69261,63014,41864,34849,30699,28599,27709,26779,25994,24544,22219,18894,14474]
    plateaux=[(204,14474),(210,10215),(215,1326),(216,0)]
    values=[v+14 for v in values]
    plateaux=[(s,v+14 if v>0 else 0) for s,v in plateaux]
X=[F(z,100) for z in knots]
Y=[F(z,100000) for z in values]
slope=[(a-b)/(d-c) for a,b,c,d in zip(Y,Y[1:],X,X[1:])]
req(all(s>=0 for s in slope) and X[0]==0 and X[-1]==2)
req(all(a<b and c>=d>=0 for (a,c),(b,d) in zip([(200,values[-1])]+plateaux,plateaux)))
req(sum(w for d,a,w in mix)==10**6 and all(0<a<d and w>0 for d,a,w in mix))
req(3*P/(4*R**2)<delta)
def distribution():
    H=[F(1,2),F(1),F(3,2),F(2),pi1]
    b=offsets
    mass=[w for w,_ in disk['prefixes']()]
    req(all(h*h/(24*R)<=F(j,1000) for h,j in zip(H,b)))
    gain=F(0)
    vol=F(0)
    for w,h in zip(mass,H):
        c=1-h*h/24
        # sigma >= c, so ellipsoid volume factor >= sqrt(1+c).
        stretch=F(isqrt(int((1+c)*10**18)),10**9)
        vol+=F(w,1000)*c**3*stretch
        gain+=4*pi0*P*F(w,1000)*c**3*stretch/(c+h**4/1920)
    print('symmetry credit',float(gain))
    req(gain>F('14.657') and vol>F('.9298'))
    req(3*P/(4*Rstar**2)/(1-F('.9298')/Rstar**3)<delta)
    return list(zip(mass,b))
def profile(i):
    if i<=0:return Y[0]
    t=F(i,1000)
    for u,v,s in zip(X[1:],Y[1:],slope):
        if t<=u:return v+s*(u-t)
    for a,c in plateaux:
        if i<=10*a:return F(c,100000)
    return F(0)
def check_disk():
    masses=distribution()
    scale=10**18
    coeff=[(comb(2*n,n)**2*scale)//16**n for n in range(301)]
    g=[0]*2600
    for d in sorted(set(k[0] for k in mix)):
        group=[(a,w) for z,a,w in mix if z==d]
        W=sum(w for a,w in group)
        for i in range(d+1):
            x=scale-(i*i*scale+d*d-1)//(d*d)
            h=0
            for c in reversed(coeff):h=c+h*x//scale
            tent=sum((d*scale//(2*a) if i<a else 0)*w for a,w in group)-scale//2*W
            g[i]+=(h*W+tent)//(d*1000)
    n=128;M=32
    weight=[]
    for j in range(-n,n):
        a=F(2*j+1,2*n)
        root=F(isqrt(int((1-a*a)*scale**2)),scale)
        integral=(1+a-a*a-a*(a*a+F(1,12*n*n)))/(n*root)
        weight.append(1+int(10**12*2*integral/pi0))
    steps=[]
    for k in range(M):
        steps.append([((j+1)*width*(k+(j>=0))+M*n-1)//(M*n) for j in range(-n,n)])
    req(1/R<=F(width,1000))
    f=[(profile(i)*10**9).__ceil__() for i in range(-300,2700)]
    gaps=[(F(1),-1) for _ in range(25)]
    for i in range(2415):
        rhs=sum(w*g[i+1+j] for w,j in masses)
        lhs=max(sum(t*f[300+i-o] for t,o in zip(weight,step)) for step in steps)
        z=F(rhs,1000*scale)-F(lhs,10**21)
        gaps[i//100]=min(gaps[i//100],(z,i))
    print('minimum disk gap',float(min(gaps)[0]),'at',min(gaps)[1])
    req(min(gaps)[0]>F('.000390' if case==1 else '.000141') and plateaux[-2][0]==215 and plateaux[-1][1]==0)
def average():
    def cap(t):return t**4/4-9*t**5/80+t**7/224
    Q=4*P/3*(Y[-1]+sum(s*(cap(v)-cap(u)) for s,u,v in zip(slope,X,X[1:])))
    print('Q',float(Q))
    req(Q>target)
def check_kernel():
    J=runpy.run_path(str(folder/'joint.py'))
    val,pi,pkg=(J[k] for k in ('val','pi','pkg'))
    G,Gk,H,_,_=J['build'](pkg)
    eta=F('.091067')
    gauss=4/(3*pi0)*R**2*F('1.23110')*F('.171')**3*disk['exp_neg'](4*eta*R**2)
    req(eta/pi0<F('.171')**2 and 4*eta*R**2>1 and gauss<F('.00022'))
    req(F('.167')-gauss-delta*Y[-1]>F('.142'))
    for beta in [0,pkg['alpha_th']/R**2]:
        p=J['add'](J['add'](H[0],G,-1),Gk,-beta)
        A=[J['zero'],J['zero']]+[12*j*p[j] for j in range(1,J['N']+1)]
        for a,b,m in zip(X,X[1:],slope):
            for l,u in zip([a]+([F('.5')] if a<F('.5')<b else []),([F('.5')] if a<F('.5')<b else [])+[b]):
                x=l*l/6; y=u*u/6
                rate=(u**3-l**3)/(y-x)
                C=A[:]
                C[0]=8*(F('.055') if l<F('.5') else F('.963'))/(3*pi)-val(delta*m*(l**3-rate*x))
                C[1]=-val(delta*m*rate)
                try:J['berncheck'](C,x,y,F('.00001'))
                except ArithmeticError:
                    print('failed slope',float(l),float(u),float(m));raise
        def K(t):
            return 4/(3*pi*t*t)-J['sumat'](p,val(t*t/6))
        for j,(_,height) in enumerate(plateaux):
            s=F(([200]+[x[0] for x in plateaux])[j],100)
            loss=delta*(Y[-1]-F(height,100000))
            if s>2:
                req((K(F(2))-K(s)).l>val(gauss+loss+F('.00001')).r)
            else:req(loss==0)
        req((K(F(2))-K(F('2.15'))).l>val(gauss+delta*Y[-1]+F('.00001')).r)
    print('Kernel checks passed.')
def verify_set():
    print("Testing set",case)
    average()
    check_disk()
    check_kernel()

if __name__=='__main__':
    verify_set()
    runpy.run_path(str(folder/'mixture.py'),init_globals={'case':2})['verify_set']()

