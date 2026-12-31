#!/usr/bin/env python3
"""Fail-closed audit of a complete 2062 replay. Python 3, standard library."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
TARGET = 'Target 2062/1000'
CONTROL = TARGET+'\nexcluded exterior 0 inner 0 upper 0 high 1\nexit 0\n'
NUM = r'-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d{1,3})?'
ROW = re.compile(r'interval (\d+) \[('+NUM+'),('+NUM+r')\] CLEAR nodes (\d+) fails 0 depth (\d+) cpu ('+NUM+r') leaves (\d+(?: \d+){22})')
HARD = re.compile('narrowest unsplit-parent '+NUM+r' depth (\d+)'+(r' \['+NUM+','+NUM+r'\]')*5)
def need(ok, why):
    if not ok:
        raise ValueError(why)

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

def parse(n,i,s):
    lines=s.splitlines()
    need(len(lines) in (3,4) and lines[0]==TARGET,'target or receipt format')
    m=ROW.fullmatch(lines[1])
    need(m is not None,'expected one complete CLEAR row')
    a,lo,hi,N,D,cpu,v=m.groups()
    need(int(a)==i and F(lo)==F(i,n) and F(hi)==F(i+1,n),'wrong exact interval')
    footer=re.fullmatch(r'cover N='+str(n)+r' \['+str(i)+','+str(i+1)+r'\) passed 1 / 1 cpu ('+NUM+r')',lines[-1])
    need(footer is not None and F(cpu)>=0 and F(footer[1])>=0,'wrong completion or CPU time')
    nodes,depth=int(N),int(D)
    leaves=tuple(map(int,v.split()))
    need(0<=depth<=160 and 2*depth+1<=nodes<2**(depth+1),'impossible depth')
    need(2*sum(leaves)==nodes+1,'tree identity')
    if depth:
        match=HARD.fullmatch(lines[2].rstrip())
        need(len(lines)==4 and match is not None and int(match[1])<depth,'parent diagnostic')
        hard=lines[2].rstrip()
    else:
        need(len(lines)==3,'unexpected diagnostic')
        hard=''
    return (nodes,depth,*leaves,sha256(hard.encode()).hexdigest()),F(cpu)

def partition(pairs):
    need(len(pairs)==len(set(pairs))==190,'duplicate or missing piece')
    spans=[[] for _ in range(128)]
    for n,i in pairs:
        need(n in (128,512,1024,2048,4096) and 0<=i<n,'invalid grid')
        spans[128*i//n].append((F(i,n),F(i+1,n)))
    for r,part in enumerate(spans):
        pos=F(r,128)
        for a,b in sorted(part):
            need(a==pos and a<b, f'gap or overlap in root {r}')
            pos=b
        need(pos==F(r+1,128),f'wrong end of root {r}')

def plan():
    rows=[tuple(map(int,line.split())) for line in (ROOT/'pieces.txt').read_text().splitlines()]
    partition(rows)
    return rows

def read_inputs(path):
    actual=sorted([*ROOT.glob('*.h'),ROOT/'main.cpp',ROOT/'control.cpp',ROOT/'pieces.txt',ROOT/'replay.py'])
    need(path.read_text()==''.join(f'{digest(f)}  {f.name}\n' for f in actual),'input source hashes')

def check(folder):
    pairs=plan()
    read_inputs(folder/'inputs.sha256')
    need((folder/'control.txt').read_text()==CONTROL,'endpoint controls')
    status=(folder/'status.txt').read_text().splitlines()
    need(sorted(status)==sorted(f'{n}-{i} 0' for n,i in pairs),'process exit list')
    paths=folder/'pieces'
    need(sorted(p.name for p in paths.iterdir())==sorted(f'{n}-{i}.log' for n,i in pairs),'receipt set')
    reference=(ROOT/'reference.tsv').read_text().splitlines()
    need(len(reference)==len(pairs),'reference count')
    counts=[0]*23
    nodes=depth=cpu=0
    for (n,i),ref in zip(pairs,reference):
        row,seconds=parse(n,i,(paths/f'{n}-{i}.log').read_text())
        need('\t'.join(map(str,(n,i,*row)))==ref,f'{n}-{i} differs from reference')
        nodes+=row[0]
        depth=max(depth,row[1])
        cpu+=seconds
        counts=[a+b for a,b in zip(counts,row[2:-1])]
    need((nodes,sum(counts),depth,counts[22])==(43759238,21879714,38,13396135),'aggregate totals')
    print('PASS 2062/1000, 128 roots, 190 pieces, no gaps, overlaps or failures')
    print('Counts by denominator',sorted(Counter(n for n,_ in pairs).items()))
    print('Nodes',nodes,'leaves',sum(counts),'maximum piece depth',depth,'CPU seconds',round(float(cpu),3))
    print('Counters 0..22',*counts)
    print('All process exits, endpoints, trees, per-code counts, parent fingerprints and controls match.')

def negative(folder):
    pairs=plan()
    n,i=pairs[0]
    s=(folder/'pieces'/f'{n}-{i}.log').read_text()
    def reject(fn,*args):
        try:
            fn(*args)
        except ValueError:
            return
        raise RuntimeError('accepted malformed evidence')
    reject(partition,pairs[:-1])
    reject(partition,pairs[:-1]+pairs[:1])
    reject(partition,[(2*n,2*i)]+pairs[1:])
    for bad in [s.replace('2062/1000','2060/1000'),s.replace(' CLEAR ',' OPEN '),
                s.replace('fails 0','fails 1'),s.replace('passed 1','passed 0'),
                s.replace(f'N={n}',f'N={2*n}'),re.sub(r'\[[^,]+,','[0,',s,count=1),
                s.replace(' leaves ',' leaves 1 '),s.replace(' leaves ',' leaves 123',1),
                s+s]:
        reject(parse,n,i,bad)
    print('PASS 12 malformed coverage or receipt controls rejected')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('folder',type=Path,nargs='?',default=ROOT/'receipts')
    opt=parser.parse_args()
    check(opt.folder)
    negative(opt.folder)
