"""Negative controls for the new data, including the pruning implementation."""
import gzip
from check import HERE, prepare, clearing, finite, need, PIN
import subprocess, json, sys, hashlib
from pathlib import Path

def reject(name,call):
    try:call()
    except ValueError as e:print('rejected',name, str(e),flush=True)
    else:raise RuntimeError('control accepted: '+name)

src=Path(sys.argv[2]).read_bytes()
need(hashlib.sha256(src).hexdigest()==PIN,'input hash')
c=json.loads(src);d=json.loads(gzip.open(HERE/'overlaps.json.gz').read())
claim=json.loads((HERE/'claim.json').read_bytes())
b,e,t,K,G=prepare(c,d)
u=d[0];x=u[2]
reject('repeated site',lambda:prepare(c,[[*u[:2],[x[0],*x[:1],*x[2:]],*u[3:]]]))
reject('wrong ordered match',lambda:prepare(c,[[*u[:2],[x[1],x[0],*x[2:]],*u[3:]]]))
reject('bit out of range',lambda:prepare(c,[[*u[:4],[1<<len(x)],[1]]]))
reject('repeated key',lambda:prepare(c,[[*u[:4],[1,1],[3,-3]]]))
reject('overflow risk',lambda:prepare(c,[[*u[:4],[1],[1<<63]]]))
reject('fractional transfer',lambda:prepare(c,[[*u[:4],[1],[0.5]]]))
reject('bad clearing endpoint',lambda:clearing(dict(claim,numerator=claim['numerator']-1),K,G))
c['bessel_weights'][0]+=1
reject('spectral coefficient',lambda:prepare(c,d))
c['bessel_weights'][0]-=1
# A deliberately wrong, one-unit-lower finite cap. Exercise just the first probe.
# Supply all input to a temporary file, so early rejection cannot break the pipe.
import tempfile
def bad_max():
    i=0;p=c['probes'][i]
    with tempfile.TemporaryFile(mode='w+') as f:
        print(p['n'],p['nC'],p['nL'],claim['maxima'][i]-1,len(t[i]),*t[i],file=f)
        for group in (b[i],e[i]):
            print(len(group),file=f)
            for x,keys,values,s in group:
                print(len(x),*x,len(keys),file=f)
                f.write(' '.join(f'{k} {s*v}' for k,v in zip(keys,values,strict=True))+'\n')
        f.seek(0)
        r=subprocess.run([str(Path(sys.argv[1]).resolve())],text=True,stdin=f,capture_output=True)
    need(r.returncode!=0 and 'Counterexample 0 mask' in r.stderr and
         f"score {claim['maxima'][0]}\n" in r.stderr,'expected explicit violation')
    print('rejected lower cap',r.stderr.splitlines()[0])
bad_max()
print('PASS 9 rejection controls')
