"""Stream Tomar v3's original 5D matrices. Verify exact PD by lower Schur bounds."""
from pathlib import Path
import tarfile, urllib.request, hashlib, sys, re, os, time
if not __debug__: raise RuntimeError("Assertions required")
start=time.monotonic()
class Reader:
    def __init__(self,f):self.f=f;self.size=0;self.h=hashlib.sha256()
    def read(self,n):
        data=self.f.read(n)
        self.size+=len(data)
        assert self.size<=1003556801
        self.h.update(data)
        return data
def interval(d):
    assert d.isdigit() and d[:1]!=b'0'
    return int(d[:80]),max(0,len(d)-80)
def quantize(raw):
    # Enclose the input fraction by truncating each positive decimal string
    # to 80 digits and adding one unit to the respective upper endpoints.
    if raw in (b'0',b'0//1'):return 0
    sign=-1 if raw.startswith(b'-') else 1
    a,sep,b=raw.lstrip(b'-').partition(b'//')
    assert raw==(b'-' if sign<0 else b'')+a+sep+b
    x,e=interval(a)
    y,f=interval(b if sep else b'1')
    shift=45+e-f
    if shift < -90:return 0
    assert shift<145
    p,q=10**max(shift,0),10**max(-shift,0)
    lo=x*p//((y+(f>0))*q)
    hi=((x+(e>0))*p+y*q-1)//(y*q)
    assert hi-lo<=2
    z=(lo+hi)//2
    assert lo>=z-1 and hi<=z+1
    return sign*z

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
url='https://github.com/tejasvi/kissing-numbers-lasserre/releases/download/v3/proof_5_43.tgz'
nblock=0
nsos=0
bad=[]
seen=set()
with urllib.request.urlopen(url,timeout=120) as f:
    data=Reader(f)
    with tarfile.open(fileobj=data,mode='r|gz',bufsize=512*1024) as tar:
        for p in tar:
            if not p.isfile() or '/dense_' not in p.name:continue
            assert p.name.startswith('proofs/5_43/dense_') and p.size<120000000 and p.name not in seen
            seen.add(p.name)
            b=tar.extractfile(p)
            n,m=map(int,b.readline().split())
            assert n==m and 0<n<2500
            raw=b.read().split()
            assert len(raw)==n*n
            if p.name.endswith('/dense_0_0.txt'):
                assert raw[0]==b'4399//100'
            print('block',nblock,p.name,n,flush=True)
            assert all(raw[n*i+j]==raw[n*j+i] for i in range(n) for j in range(i))
            mat=[[quantize(raw[n*i+j]) for j in range(i+1)] for i in range(n)]
            del raw
            ok,k,minimum=positive(mat)
            print('PD',ok,k,minimum,'elapsed',round(time.monotonic()-start,2),flush=True)
            if not ok:bad.append((p.name,k))
            nblock+=1
            nsos+=int('sos' in p.name)
    while data.read(524288):pass
    assert data.size==1003556801 and data.h.hexdigest()=='abe0c8f9e432766e64a853d9bd23c68590501531e0ab81897ae85aa7b16c57dd'
    print('SHA256 OK',data.h.hexdigest())
print(nblock,nsos,'unresolved',bad)
assert nblock==138 and nsos==78 and not bad
print('PASS all 60 kernel blocks and 78 SOS blocks positive definite')
