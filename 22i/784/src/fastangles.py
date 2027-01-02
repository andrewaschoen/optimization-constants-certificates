from bounds import *
# Evaluate the same signed Taylor polynomials by directed Horner steps.
def coeff(sin,upward):
    d=1 if not upward else -1
    return tuple((d*((-1)**j)*(N<<20))//factorial(2*j+sin)
                 for j in range(9+upward,-1,-1))
def horner(x,c):
    v=0
    z=x*x
    for a in c:v=a+((z*v)>>84)
    return v
def sinl(x,c=coeff(1,0)):
    assert 0<=x<=2*N
    return (x*horner(x,c))>>62
def cosl(x,c=coeff(0,0)):
    assert 0<=x<=2*N
    return horner(x,c)>>20
def cosu(x,c=coeff(0,1)):
    assert 0<=x<=2*N
    return -(horner(x,c)>>20)
def atan_series(upward):
    return tuple((((-1)**(j+upward))*(N<<20))//(2*j+1)
                 for j in range(9+upward,-1,-1))
def al(x,c=atan_series(0)):
    assert 0<=x<=N
    y=L(x,N+ru(N+su(x)))
    z=L(y,N+ru(N+su(y)))
    assert 0<=z<=N//5
    return (z*horner(z,c))>>60
def au(x,c=atan_series(1)):
    assert 0<=x<=N
    y=U(x,N+rl(N+sl(x)))
    z=U(y,N+rl(N+sl(y)))
    assert 0<=z<=N//5
    return -((z*horner(z,c))>>60)

