"""Complete Section 8 replay at 7.84. Python 3.10+, clang++ with C++20.
Run python3 -IBS replay.py --workers 8 --output NEW_DIRECTORY.
Pass --compare to require byte agreement with the distributed logs as well.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Python assertions required")
HERE = Path(__file__).resolve().parent
SRC = HERE / 'src'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--workers', type=int, default=1)
parser.add_argument('--output', type=Path, required=True)
parser.add_argument('--compare', action='store_true')
args = parser.parse_args()
if not 1 <= args.workers <= 8:
    parser.error('use one to eight workers')
workers = min(args.workers, int(os.environ.get('MINI_THREADS', args.workers)))
out = args.output.resolve()
out.mkdir(parents=True, exist_ok=False)

def save(name, data):
    name += '.log'
    (out / name).write_bytes(data.encode('utf-8'))
    if args.compare:
        assert (HERE/'saved'/name).read_bytes() == data.encode('utf-8'), name

def invoke(cmd):
    p = subprocess.run(cmd, cwd=SRC, stdout=subprocess.PIPE, text=True)
    if p.returncode:
        label = '-'.join(Path(c).name for c in cmd)
        (out/('exception-'+label+'.txt')).write_text(p.stdout)
        print('UNRESOLVED',label,p.stdout[-430:],flush=True)
        p.check_returncode()
    return p.stdout

def check(name, cmd, last):
    s = invoke(cmd)
    line = s.strip().splitlines()[-1]
    if name in ('pre','pb-in','pb-out'):
        spec = re.escape(last).replace(re.search('[0-9]+ boxes',last)[0].split()[0], '[1-9][0-9]*')
        assert re.fullmatch(spec,line), (name,line,s[-300:])
    else:
        assert line == last, (name,line,s[-300:])
    save(name, s)
    print(line, flush=True)

def paths(p=()):
    if len(p) <= 5 and (0,10,0,2,10)[:len(p)] == p:
        for i in range(8 if not p else 16):
            yield from paths(p+(i,))
    else:
        yield p

def leaf(p):
    label = ' '.join(map(str,p))
    s = invoke([fixed, *map(str,p)])
    m = re.fullmatch(r'path (.+)\n(?:visited [0-9]+ boxes \(failure stage [0-9]+\)\n)*Q in 784000 ([1-9][0-9]*) boxes PASS', s.strip())
    assert m and m[1] == label, s
    return int(m[2]), s

def prefixes(part, p=''):
    depth = 3 if part else (24 if p.startswith('001010110000000000') else 18 if p.startswith('001010110000') else 14 if p.startswith('001010') else
                              12 if p.startswith('100000') else
                              10 if p.startswith('100010') else 6)
    if len(p) == depth:
        yield (part, p)
    else:
        yield from prefixes(part,p+'0')
        yield from prefixes(part,p+'1')

def transverse(word):
    j,p = word
    s = invoke([smark, str(j), p])
    lines = s.strip().splitlines()
    assert lines[0] == 'part %d prefix %s' % (j,p)
    m = re.fullmatch(r'used (\d+)',lines[-2])
    n = re.fullmatch(r'nodes (\d+) inner \d+ pass',lines[-1])
    assert m and n, s
    used, count = int(m[1]), int(n[1])
    assert 0 <= used <= len(p) and count > used
    assert used == len(p) or count == used+1
    return (used, count-used), s

def cover(part,p=''):
    # Merge identical early stops. Otherwise count the shared node once.
    if (part,p) in counts:
        return counts[part,p]
    a,b = cover(part,p+'0'),cover(part,p+'1')
    if min(a[0],b[0]) <= len(p):
        assert a == b and a[1] == 1
        return a
    assert a[0] == b[0] == len(p)+1
    return len(p), 1+a[1]+b[1]

tests = [
    ('locations','locations_strict','Locations PASS 784000','784000'),
    ('post','post782_7832','f782 common PASS'),
    ('exterior','s782_7832','s782 Python branches PASS'),
    ('rt','rt782_7832','PASS'),
    ('margins','margins','extension margins PASS'),
    ('scalar','scalar','784000 two-ball PASS'),
    ('op2','op2_verify','op2_verify PASS: 26 entries'),
]
with tempfile.TemporaryDirectory() as tmp:
    def build(name):
        trans = name=='smark780'
        dest = str(Path(tmp)/name)
        invoke(['clang++','-pipe','-fno-modules','-O3','-ftrapv',
                '-std=c++17' if trans else '-std=c++20',
                '-DBUDGET=784000' if trans else '-DLIMIT=784000',
                name+'.cpp','-o',dest])
        return dest
    with ThreadPoolExecutor(max_workers=workers) as pool:
        fixed,pre,pb,smark = pool.map(build, ['fixed','pre_strict','pb782','smark780'])
        tasks = [pool.submit(check,name,[sys.executable,'-BESs',file+'.py',*extra],last)
                 for name,file,last,*extra in tests]
        tasks += [pool.submit(check,'pre',[pre],'pre 784000 633625 boxes PASS (0)'),
                  pool.submit(check,'pb-in',[pb,'in'],'PB in 784000 2407 boxes PASS'),
                  pool.submit(check,'pb-out',[pb,'out'],'PB out 784000 4599 boxes PASS')]
        leaves = list(paths())
        assert len(set(leaves)) == len(leaves) == 83
        jobs = {p:pool.submit(leaf,p) for p in leaves}
        words = list(prefixes(0)) + list(prefixes(1))
        assert len(words) == len(set(words)) == 61+256+64+16+8+60+63
        branches = {word:pool.submit(transverse,word) for word in
                    sorted(words,key=lambda x:(len(x[1]),x[1][::-1]))}
        for task in tasks:
            task.result()
        results = [jobs[p].result() for p in leaves]
        assert jobs[0,8].result()[0] > 0
        insum = sum(n for n,s in results)
        save('inside',''.join(s for n,s in results))
        print('83 leaves, %d boxes PASS'%insum, flush=True)
        counts = {w:branches[w].result()[0] for w in words}
        print('001010',cover(0,'001010'),flush=True)
        totals = [cover(j) for j in (0,1)]
        assert all(x==0 and y>0 for x,y in totals),totals
        save('transverse',''.join(branches[w].result()[1] for w in words))
        print('Transverse nodes',totals[0][1],'and',totals[1][1],'PASS')
print('Complete cutoff 7.84 PASS')
