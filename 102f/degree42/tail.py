"""Recheck the full closed outer chart with downward-rounded coefficients of -P."""
from collections import defaultdict
from math import comb,lcm
import json,runpy
from pathlib import Path
from itertools import product
a=runpy.run_path('ordered.py')
need=a['require']
def outer(K,tree):
    # T=4/x^2, U=(y/x)^2, V=(z/y)^2. Clear T^21 and 81^21.
    ex=range(22)
    mult=lcm(*(comb(21,j) for j in ex))
    v=defaultdict(int)
    for (i,j,k),c in K.items():
        d=i+j+k
        v[21-d,j+k,k]+=c*256**d*81**(21-d)
    for _ in range(3):
        u=defaultdict(int)
        for (i,j,k),c in v.items():
            for s in range(i,22):
                u[j,k,s]+=c*comb(s,i)*(mult//comb(21,i))
        v=u
    need(len(v)==22**3,'incomplete tensor')
    def verify(T,node):
        if node==-1:
            need(min(T.values())>0,'bad outer sign')
            return 1,0
        n,left,right=node
        need(n in (0,1,2),'axis')
        L,R=a['divide'](T,n)
        i,k=verify(L,left)
        j,l=verify(R,right)
        return i+j,max(k,l)+1
    return verify(v,tree)
if __name__=='__main__':
    K,p0=a['coefficients']('witness.json')
    tree=json.loads(Path('witness.json').read_text())['chart1_tree']
    print('closed outer and tail',outer(K,tree))
    for t in (-1,[0,-1,-1]):
        try: outer(K,t)
        except ArithmeticError as e:
            need('bad outer sign' in str(e),'unexpected rejection')
        else: raise ValueError('missed bad chart')
    print('unsplit and undersplit outer chart rejected')
