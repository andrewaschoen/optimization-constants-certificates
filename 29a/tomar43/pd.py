def positive(A):
    # Each current integer matrix differs from its parent target by at most
    # one in each entry. Subtract its dimension times I to get a lower
    # bound in the PSD order. A positive pivot reduces PD to PD of its
    # Schur complement. Store its lower triangle with floor error < 1.
    n=len(A)
    smallest=None
    for k in range(n):
        r=n-k
        for i in range(k,n): A[i][i]-=r
        pivot=A[k][k]
        if pivot<=0:return False,k,pivot
        smallest=pivot if smallest is None else min(pivot,smallest)
        col=[row[k] for row in A[k+1:]]
        for i,x in enumerate(col):
            if not x: continue
            row=A[k+i+1]
            for j,y in enumerate(col[:i+1],k+1):
                row[j]+=(-x*y)//pivot
    return True,n,smallest
assert positive([[8,0],[2,8]])[0]
assert not positive([[10**45,0],[2*10**45,10**45]])[0]
from parse import *
count=0
for p in files('Z')+files('S'):
    text=read(p)
    M=matrix(text)
    N=len(M)
    if p.name.startswith('S'):
        for pre,V in polynomials(text,N):
            D,R=integer(V)
            top=max(abs(c) for v in R for w,c in v)
            assert max(deg(w) for w,c,d in pre)+2*max(deg(w) for v in R for w,c in v)<=20
            print('STATS',p.name,D,top,max(abs(x) for row in M for x in row).bit_length(),len(pre),flush=True)
    A=[[M[j][i-j]*10**20 for j in range(i+1)] for i in range(N)]
    ok,k,piv=positive(A)
    print('PD',p.name,ok,k,piv,flush=True)
    count+=ok
print('POSITIVE',count)
assert count==138
