#pragma once
#include "single.h"
#include "null-prefix.h"

// DOUBLE-HORIZONTAL. A side R uses its own base (l,y,b,F,J), its
// upper arc (q,G), and the opposite base L for the product test.
namespace double_horizontal {
struct Side {
    const Tdata& R;
    I bp,bm,f,j,delta,E;
    double cap,dy;

    int lev;
    NullTable prices;
    Side(const Tdata& r,int level):R(r),lev(level),prices(r,level){
        bp=pos(R.b);bm=pos(-R.b);
        f=R.F/(4*(R.a+R.t));j=R.J/2;
        delta=(R.l-R.y)/2;
        E=sq(R.l)-sq(R.y)-sq(R.v);
        cap=R.zcap();
        dy=(R.G/(2*(rt(sq(R.H)+R.G)+R.H))).h;
    }

    // For h <= w, no prefix extension beyond y-w is used.
    double earned(double w)const{
        Prefix P(R,w,lev);
        P.w=w;
        prices.apply(R,w,P);
        // At D the full suffix recovery is available. The time guard
        // uses the geometric upper bracket w, never the reduced P.w.
        return prefixInside(R,P,w)?P.loss:0.;
    }
    // Entire base half, given horizontal variation at least y+e.
    double whole(double e)const{
        return min(cap,((R.v+rt(sq(R.l)-sq(R.y+e)))/2).h);
    }
    // (2) with h at most w. Use only nonnegative w<y.
    double base(double w)const{
        return (R.v+(f/(R.y-w)+bp*(R.l-R.y+w))/R.K).h;
    }
    // (1) and the switch in section 6, for the entire outer portion
    // X>=h>=lo. The excess e is forced on every such point's suffix.
    double outer(double lo,double e)const{
        I q=I(e),loss=bm*q+sq(q)/2;
        I val=j+bp*R.l-(bm+q)*lo;
        if(j.l>1.e-6){
            I gap=f/j;
            I corner=j+bp*(R.l-gap)-(bm+q)*(R.y-gap);
            I start=mn(j,f/(R.y-lo))+bp*(R.l-R.y+lo)-(bm+q)*lo;
            I end=j+bp*R.l-(bm+q)*R.y;
            val=mn(val,mx(start,mx(corner,end)));
        }
        return (R.v+(val-loss)/R.K).h;
    }
    // Section 6, inner portion in [0,w]. The secant slope of the
    // reciprocal is B*P/U. Beyond the axis use the uncharged cap.
    double inner(double w,double e)const{
        double z=base(w);
        if(e<=0)return z;
        I q(e),add=(7*R.t-R.a).l>=0?q/2:I(0.);
        auto at=[&](double x){
            I d=R.y-x,U=(R.a+R.t)*d,P=R.t+d+add;
            I B=R.F/(4*(U+q*P)),coef=B*P/U+R.b-x;
            I nu(min(e,max(0.,coef.h)));
            return (R.v+(B+bp*(R.l-d-q)-bm*x+coef*nu-sq(nu)/2)/R.K).h;
        };
        return min(z,max({base(0.),at(0.),at(w)}));
    }
    // Focal sum at a point strictly inside the triangle. Its two
    // partial derivatives are negative there, hence the lower-left
    // quadrant also misses the actual upper arc if the sum exceeds q.
    bool focal(double x,double z)const{
        return (R.H*(R.y-x)-R.y*z).l>0 &&
               (len(R.y-x,z)+len(x,R.H-z)-R.q).l>0;
    }
    // QUADRANT at (w,z), for this upper arc and the opposite base.
    // Its two factors can only improve towards smaller X and Y.
    I quadrant(const Side& other,double w,double z,I& first,I& second)const{
        I t=R.t/R.q,gap=R.y-w;
        first=2*(R.a-t*R.y)*gap-t*(R.G+2*R.H*z);
        I j0=(R.G+2*R.y*gap+2*R.H*z)/(2*R.q);
        second=2*(R.K+other.bp)*(R.H-z)-2*other.bm*(R.q-j0);
        return first*second;
    }
    bool quadrantClear(const Side& other,double w,double z)const{
        I U,V;
        I product=quadrant(other,w,z,U,V);
        return U.l>other.R.J.h || (U.l>0 && V.l>0 && product.l>other.E.h);
    }

    bool clear(const Side& other,double W,double lo,double hi,bool pay=false)const{
        const Tdata& L=other.R;
        double opposite=min(W,(I(W)-lo).h);
        double fa=0.,fb=0.;
        if(pay){
            fa=earned(hi);fb=other.earned(opposite);
            if(fa<=0&&fb<=0)return false;
            I W1=I(W)-(I(fa)+fb)/2;
            if(W1.h<lo)return true;
            opposite=min(opposite,(W1-lo).h);
            hi=min(hi,W1.h);
        }
        double e=max(0.,(2*(I(lo)-other.delta)+fb).l);
        double m0=max(0.,(I(lo)-delta+I(fa)/2).l);
        double zr=whole(e),zl=other.whole(max(0.,(2*I(m0)).l));
        double roof=max(min(zr,inner(hi,e)),min(zl,other.base(opposite)));
        double out=max(0.,min(zr,outer(lo,e)));
        double z=max(roof,(I(out)+dy).h);
        if(z>=R.H.l||(!other.focal(0.,z)&&!other.quadrantClear(*this,0.,z)))return false;
        if(focal(hi,z))return true;

        // QUADRANT (1)-(2) for the upper arc on this side. In that
        // chart X=-hi, x=R.y, p=R.q and the stem slope is L.b.
        I U,V;
        I product=quadrant(other,hi,z,U,V);
        if(U.l>L.J.h)return true;
        if(U.l<=0||V.l<=0)return false;
        if(product.l>other.E.h)return true;
        if(m0<=0)return false;

        // Choose a small enough trial m for the focal test and guards.
        // The proof uses only the rechecked inequalities below.
        I deficit=pos(other.E-product);
        double m=min(m0,(deficit/(2*(rt(sq(L.y)+deficit)+L.y))).h+1.e-8);
        if(!(m>0&&m<=lo&&(focal(m,z)||quadrantClear(other,m,z))))return false;
        I guard=V-4*I(m)*(I(m)+hi);
        return guard.l>0&&(L.y*guard-2*I(m)*L.J).l>0&&
               (product+4*I(m)*(L.y+m)-other.E).l>0;
    }
    bool cover(const Side& other,double W,int depth)const{
        auto split=[&](auto&& self,double lo,double hi,int n)->bool{
            if(clear(other,W,lo,hi))return true;
            if(lev>=1&&n<=2&&clear(other,W,lo,hi,true))return true;
            if(n<=0)return false;
            double mid=.5*(lo+hi);
            return lo<mid&&mid<hi&&self(self,lo,mid,n-1)&&self(self,mid,hi,n-1);
        };
        return split(split,0.,W,depth);
    }
};

inline bool test(const Tdata& A,const Tdata& B,int level){
    double W=((A.h-A.a)/2).h;
    if(!(W>0&&W<min(A.x.l,A.y.l)-1.e-6&&A.t.l>=0&&
         min({A.x.l,A.y.l,A.K.l,A.H.l,A.a.l,A.p.l,A.q.l})>.05&&
         max(A.F.h,A.G.h)<=4))return false;
    if(!single_gate::section(A,B))return false;
    Side R(A,level),L(B,level);
    auto valid=[](const Side& i,const Side& other){
        const Tdata& r=i.R;
        return i.E.h<=4 && r.q.l>r.t.h && (r.q+other.R.b).l>0 &&
               (r.a-r.t*r.y/r.q).l>0 &&
               (r.K+other.bp-other.bm*r.H/r.q).l>0;
    };
    if(!valid(R,L)||!valid(L,R))return false;
    int depth=level>=3?7:(level>=2?6:(level>=1?5:3));
    return R.cover(L,W,depth)&&L.cover(R,W,depth);
}
} // namespace double_horizontal
