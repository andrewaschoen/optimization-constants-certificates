"""Reproduce the finite checks. Run with Python 3.10+ from this directory."""
import sys
if not __debug__:
    raise SystemExit("Please run with assertions enabled")
sys.path.insert(0, '.')
import book
import linear
from linear import s, R, F, d, dot

def packet_test(j):
    circle = (0,3,6,1,5,2,7,4)
    order = circle[j:] + circle[:j]
    rank = list(map(order.index, range(8)))
    def inside(outer, inner):
        return book.between(rank,outer,inner-1) and book.between(rank,outer,inner)
    if j == 2:
        long_rims = [(6,1),(4,0),(3,4),(7,5)]
        nested = [(3,0),(7,2)]
    else:
        long_rims = [(3,1),(7,5)]
        nested = [(7,2),(3,6)]
        if j == 0:
            nested.extend([(0,3),(4,7)])
        else:
            long_rims.extend([(0,4),(6,1),(2,5)])
            nested.append((4,7))
    for a,b in long_rims:
        assert book.between(rank,a,b)
        assert (a in book.A and b in (1,4)) or (a in book.C and b in (0,5))
    for a,b in nested:
        assert inside(a,b) and not inside(b,a)
        assert (a in book.A and b in book.A) or (a in book.C and b in book.C)
    r = 1/s
    c,k,i = (4*s-3)/8,(2+s)/8,3*(2+s)/16
    if j == 2:
        margins = [(12-7*s)/16-k*(r-F(1,2)),(3*s-4)/16,i-k/2,k]
    else:
        if j == 0:
            price = [R(F(7,10))]*2+[r+F(3,10)]*2
        else:
            p,q = R(F(7,50)),R(F(9,25))
            price = [p+(1-q)*r,p*r+1-q,1-p+q*r,(1-p)*r+q]
        assert (4+s)/16-k*(r-F(1,2)) == F(1,4)
        margins = [k,i-k/2]+[v-c*a for v,a in zip([F(1,4)]*2+[F(3,8)]*2,price)]
        # Giving all of h+y unit price on m2 (cut 0) or m6 (cut 1) would fail.
        assert (c-F(1,4)).positive()
    assert all((x-F(1,1000)).positive() for x in margins)
    print(j,'PASS packet comparisons and remaining prices > 1/1000')

def packets():
    r = 1/s
    normal = {**{i:(-r,r) for i in book.A},**{i:(R(),R(-1)) for i in book.C}}
    for i,n in normal.items():
        b = R(1) if i in (3,7) else r
        assert dot(d[i-1],n)==b and dot(d[i],n)==-b
    for j in [2,0,1]:
        packet_test(j)

if __name__ == '__main__':
    book.main()
    linear.main()
    packets()
