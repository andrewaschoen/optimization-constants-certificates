"""Rank constraints for the three common rays of the eight-fold limit."""
from itertools import permutations,combinations
A=(0,3,6)
B=(1,5)
C=(2,4,7)
def between(r,i,j):return (r[i-1]-r[j])*(r[i]-r[j])<0
def cross(r,i,j):
    if (i-j)%8 in (0,1,7):return False
    return between(r,i,j-1)!=between(r,i,j)
def local(r):
    return all(between(r,i,j) for i,j in ((3,0),(3,4),(7,1),(7,5),(6,1),(4,0)))
def mirror(r):
    return tuple(r[(1-i)%8] for i in range(8))
def flip(r):
    return tuple(r[(5-i)%8] for i in range(8))
def orbit(r):return [r,mirror(r),flip(r),mirror(flip(r))]
def diagram(r,X,Y):return [(i,j) for i in X for j in Y if cross(r,i,j)]
def nontrivial(r):
    return len(diagram(r,A,B))>=3 and len(diagram(r,B,C))>=3
def allowed(r):
    return not any(cross(r,i,j) for P in [A,B,C] for i,j in combinations(P,2))
def canonical(r):
    return min(tuple(k if sign==1 else 7-k for k in x) for x in orbit(r) for sign in [-1,1])
def main():
    stack=[p for p in permutations(range(8)) if allowed(p)]
    rem=[p for p in stack if nontrivial(p)]
    print('page-compatible',len(stack),'crossing test survivors',len(rem))
    circ=(0,3,6,1,5,2,7,4)
    cases=set()
    for j in range(8):
        order=circ[j:]+circ[:j]
        r=tuple(order.index(t) for t in range(8))
        cases.update([r,tuple(7-k for k in r)])
        if j<3:
            pairs=[[(3,1),(7,1),(3,5),(7,5),(0,1),(4,5)],
                   [(3,1),(7,1),(3,5),(7,5),(0,4),(2,5)],
                   [(3,0),(3,4),(7,1),(7,5),(6,1),(4,0)]][j]
            assert all(between(r,*p) for p in pairs),(j,r,pairs)
    assert set(rem)==cases and len(cases)==16
    assert len(set(map(canonical,rem)))==3
    print('PASS 40320 permutations, 16 specified orders in 3 classes, 18 comparisons')
if __name__=='__main__':main()
