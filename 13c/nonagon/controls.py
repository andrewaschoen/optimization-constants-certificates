"""Exercise early checker failures on deterministic changes to the certificate."""
import gzip,sys,subprocess,tempfile
from pathlib import Path
if not __debug__: raise RuntimeError('Assertions required')
with gzip.open('certificate.txt.gz','rb') as f:
    raw=f.read(100000001)
assert len(raw)<=100000000 and raw.startswith(b'E2CERT 1 9')
head=raw[:1000000].splitlines(keepends=True)
def first(tag):
    return next(i for i,line in enumerate(head) if line.startswith(tag+b' '))
def change(i,j,fn):
    tok=head[i].split()
    tok[j]=fn(tok)
    return b''.join(head[:i])+b' '.join(tok)+b'\n'+raw[sum(map(len,head[:i+1])):]
r=first(b'R')
o=first(b'O')
idx=next(i for i in range(first(b'L')+1,len(head)) if head[i].startswith(b'2 '))
assert int(head[r].split()[5])>1
with tempfile.TemporaryDirectory() as d:
    path=Path(d)/'control.txt'
    for name,op in [
        ('duplicate branch',(r,7,lambda z:z[6])),
        ('reversed determinant',(r,3,lambda z:str(-int(z[3])).encode())),
        ('missing comparison',(o,2,lambda z:z[1])),
        ('inflated multiplier',(idx,-1,lambda z:z[-1]+b'000000000')),
    ]:
        data=change(*op)
        assert len(data)>0 and raw!=data
        path.write_bytes(data)
        del data
        res=subprocess.run([sys.executable,'-IB','check.py',str(path)],capture_output=True,text=True,timeout=25)
        assert res.returncode!=0 and 'AssertionError' in res.stderr,(name,res.stderr[-300:])
        print('REJECT',name,res.stderr.splitlines()[-2].strip(),flush=True)
