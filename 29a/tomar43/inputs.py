"""Fetch and check Tomar's v3 data. Never execute the upstream sources."""
import os,sys,tarfile,hashlib,gzip,urllib.request,re
from pathlib import Path
if not __debug__:raise RuntimeError("run without -O")
base='https://github.com/tejasvi/kissing-numbers-lasserre/releases/download/v3/'
class Stream:
    def __init__(self,f,limit):
        self.f=f;self.h=hashlib.sha256();self.n=0;self.limit=limit
    def read(self,n):
        b=self.f.read(n)
        self.h.update(b); self.n+=len(b)
        assert self.n<=self.limit
        return b
def source(name):
    if len(sys.argv)==2: return open(Path(sys.argv[1])/name,'rb')
    return urllib.request.urlopen(base+name,timeout=150)
with source('zonal_5.tgz') as f:
    dat=f.read(755089)
    assert len(dat)==755088 and hashlib.sha256(dat).hexdigest()=='4f51a18c0d7f731861eb80443ba5e2d93a2cfb1d3692f173f4d2476111b7b824'
    Path('zonal_5.tgz').write_bytes(dat)
out=Path('data')
out.mkdir()
with source('lean_proofs.tar.gz') as f:
    raw=Stream(f,1983534784)
    total=0
    with tarfile.open(fileobj=raw,mode='r|gz',bufsize=512*1024) as a:
        for p in a:
            m=re.fullmatch('cos13-lean/Cos13D543R/([SZ]_[a-z0-9_]+[.]lean)',p.name)
            if not m:continue
            total+=p.size
            assert p.isfile() and p.size<52000000 and total<250000000
            with open(out/(m.group(1)+'.gz'),'xb') as dst:
                dst.write(gzip.compress(a.extractfile(p).read(),compresslevel=1,mtime=0))
    while raw.read(524288):pass
    assert raw.n==1983534784 and raw.h.hexdigest()=='163da70e2bb61619634cac863473188621053ca4c6388c6fc4ee7efb10375f6b'
assert len(list(out.glob('Z_*')))==60 and len(list(out.glob('S_*')))==78
print('Input archive hashes OK. Selected 138 rounded data files.')
