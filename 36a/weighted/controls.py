"""O18 falsification checks on four seemingly small changes and two signs."""
from verify_O18 import *
def checks():
    g=radial_delta()
    b=list(map(F,['.0053','-.00645','-.0018','.00032',0,0]))
    v,dg=gram()
    C=add(*(scale(x,2*x[0]+y)for x,y in zip(v,b)))
    p=add(scale(laguerre(1),F(1,D*factorial(37))),scale(g,-1))
    h=add(scale(laguerre(-1),F(1,D*factorial(37))),scale(fourier(g),-1))
    def lower(s):
        # Odd Taylor truncation is a lower bound even away from zero.
        e=sum((-s/2)**i/F(factorial(i)) for i in range(70))
        return evalp(p,s)+evalp(C,s)+e*evalp(dg,s)+max(0,(T-s)/(T-9))*F(local['F_L00']**2,Q**2)
    require(evalp(p,9)>F('1.77'),'pure CE sign fails at contact')
    require(lower(F(9))>F('.01977137'),'M lower by one in 1e7 fails')
    require(lower(F('16.4'))>F('.024'),'unchanged outer weights fail')
    require(0<evalp(h,F('8.982'))<F(1,10**6),'extra constant subtraction breaks Fourier sign')
    norm=sum((F(111,400)*evalp(row,9))**2 for row in v)
    require(25*F('.020077')-F('.0085')*F('.87')<norm,'affine test does not suffice at width .87')
    require(g[-1]<0 and fourier(g)[-1]>0,'separate perturbation tail signs fail')
    print('Six expected failures verified by exact scalar bounds.')
if __name__=='__main__':checks()
