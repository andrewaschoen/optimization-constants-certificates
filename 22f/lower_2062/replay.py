#!/usr/bin/env python3
"""Rebuild the 22f verifier and run all 190 dyadic subintervals, once each."""
import argparse, concurrent.futures, hashlib, os, platform, subprocess, tempfile, time
from fractions import Fraction
from pathlib import Path

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def plan():
    jobs = [tuple(map(int,line.split())) for line in Path('pieces.txt').read_text().splitlines()]
    require(len(jobs)==190, 'piece count')
    intervals=[]
    for n,i in jobs:
        require(n in (128,512,1024,2048,4096) and 0<=i<n, 'bad grid')
        intervals.append((Fraction(i,n),Fraction(i+1,n)))
    x=Fraction(0)
    for l,h in sorted(intervals):
        require(l==x,'gap or overlap')
        x=h
    require(x==1, 'end')
    return jobs

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path,help='new directory for receipts')
    parser.add_argument('--jobs',type=int,default=1)
    args=parser.parse_args()
    require(1<=args.jobs<=min(8,int(os.environ.get('MINI_THREADS',8))), 'worker count')
    out=args.output.resolve()
    os.chdir(Path(__file__).resolve().parent)
    queue=plan()
    out.mkdir()
    logs=out/'pieces'
    logs.mkdir()
    compiler=os.environ.get('CXX','clang++')
    flags=['-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','-Wall','-Werror=return-type']
    build=subprocess.check_output([compiler,'--version'],text=True)+platform.machine()+'\n'+' '.join(flags)+'\n'
    sources=sorted([*Path('.').glob('*.h'),Path('main.cpp'),Path('control.cpp'),Path('pieces.txt'),Path('replay.py')])
    (out/'inputs.sha256').write_text(''.join(f'{digest(p)}  {p}\n' for p in sources))
    with tempfile.TemporaryDirectory() as temp:
        os.environ['CLANG_MODULE_CACHE_PATH']=str(Path(temp)/'modules')
        binary=Path(temp)/'verify'
        control=Path(temp)/'control'
        for name,exe in [('main.cpp',binary),('control.cpp',control)]:
            subprocess.run([compiler,*flags,name,'-o',str(exe)],check=True)
            build+=f'{digest(exe)}  {exe.name}\n'
        (out/'build.txt').write_text(build)
        print(build,flush=True)
        # Preserve any diagnostic and carry on with all pieces even if a control fails.
        ctl=subprocess.run([str(control)],capture_output=True,text=True,timeout=60)
        (out/'control.txt').write_text(ctl.stdout+ctl.stderr+f'exit {ctl.returncode}\n')
        print('control',ctl.returncode,ctl.stdout,ctl.stderr,flush=True)
        start=time.monotonic()
        def check(pair):
            n,i=pair
            name=f'{n}-{i}'
            log=logs/(name+'.log')
            with log.open('x') as fp:
                try:
                    r=subprocess.run([str(binary),'2062','tree',str(n),str(i),str(i+1),
                                      '12000000','10800'],stdout=fp,stderr=subprocess.STDOUT,timeout=21600)
                    return name,r.returncode
                except subprocess.TimeoutExpired:
                    return name,124
        fails=[]
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool, (out/'status.txt').open('x') as status:
            pending=[pool.submit(check,p) for p in queue]
            for done,future in enumerate(concurrent.futures.as_completed(pending),1):
                name,code=future.result()
                print(name,code,file=status,flush=True)
                print(done,name,code,round(time.monotonic()-start,2),flush=True)
                if code: fails.append(name)
        require(not fails and ctl.returncode==0, f'failed pieces {fails}, control {ctl.returncode}')
if __name__=='__main__':
    main()
