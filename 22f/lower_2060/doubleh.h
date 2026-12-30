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
    double outer(double lo,double e,double tilt=0.,double hi=0.)const{
        I q=I(e),loss=bm*q+sq(q)/2;
        I drop=bm+q+R.K*tilt;
        I val=j+bp*R.l-drop*lo;
        if(j.l>1.e-6){
            I gap=f/j;
            I corner=j+bp*(R.l-gap)-drop*(R.y-gap);
            I start=mn(j,f/(R.y-lo))+bp*(R.l-R.y+lo)-drop*lo;
            I end=j+bp*R.l-drop*R.y;
            val=mn(val,mx(start,mx(corner,end)));
        }
        return (R.v+(val-loss)/R.K+I(tilt)*hi).h;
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

    bool upperClear(const Side& other,double lo,double hi,double m0,double z,
                    double oppositeZ)const{
        const Tdata& L=other.R;
        if(z>=R.H.l||
           (!other.focal(0.,oppositeZ)&&!other.quadrantClear(*this,0.,oppositeZ)))return false;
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

    // Exclude points on the exterior base portion at height >= height.
    // X+e is a lower bound on suffix horizontal variation.
    bool outerBelow(double lo,double e,double height,double tilt=0.,double hi=0.)const{
        const auto threshold=[&](double x){
            return tilt==0.?height:(I(height)+I(tilt)*(I(x)-hi)).l;
        };
        if(threshold(lo)<R.v.h)return false;
        double xmax=((R.l+R.y-e)/2).h;
        if(xmax<lo)return true;
        auto check=[&](auto&& self,double left,double right,int depth)->bool{
            I x(left,right),d=R.y-x;
            double lowerY=threshold(left);
            I rise=I(lowerY)-R.v;
            I prefix=len(d,lowerY),suffix=len(x+e,rise);
            if((prefix+suffix).l>R.l.h)return true;
            I second=R.K*rise-bp*(R.l-prefix)+bm*suffix+x*e+sq(I(e))/2;
            if(second.l>j.h)return true;
            I first=R.a*d+R.t*prefix;
            if(first.l>0&&second.l>0&&(4*first*second).l>R.F.h)return true;
            // The two endpoint slacks differ by 2*l*(s-s0).
            // Majorize Y in the lower bound on the prefix slack, and
            // minorize it everywhere else. Test the two affine pieces
            // at their endpoints rather than minimizing each factor
            // at a different arclength.
            I halfLoss=x*e+sq(I(e))/2;
            I s0=(sq(R.l)+R.y*(R.y-2*x)+R.v*(2*I(lowerY)-R.v))/(2*R.l);
            double begin=prefix.l,end=(R.l-suffix).h;
            if(begin>end)return true;
            I turn=mn(mx(s0-halfLoss/R.l,begin),end);
            I deduction=R.v*pos(I(cap)-lowerY);
            auto factors=[&](I s){
                I balance=R.l*(s-s0);
                return std::array<I,2>{
                    R.a*d+R.t*s+pos(halfLoss+balance)-deduction,
                    R.K*rise-R.b*(R.l-s)+mx(halfLoss,-balance)
                };
            };
            auto excludes=[&](I start,I finish){
                auto a=factors(start),b=factors(finish);
                if(min(a[1].l,b[1].l)>j.h)return true;
                return min({a[0].l,a[1].l,b[0].l,b[1].l})>0&&
                    4*mn(a[0]*a[1],b[0]*b[1]).l>R.F.h;
            };
            if(excludes(begin,turn)&&excludes(turn,end))return true;
            if(depth==0)return false;
            double mid=x.mid();
            return left<mid&&mid<right&&
                self(self,left,mid,depth-1)&&self(self,mid,right,depth-1);
        };
        return check(check,lo,xmax,8);
    }

    // The central point can divide the required backtracking between
    // its prefix and suffix. Keep that allocation coupled to its X.
    bool innerBelow(double hi,double e,double height,bool positiveWindow)const{
        if(height<R.v.h)return false;
        I rise=I(height)-R.v;
        double xmin=((R.y+(positiveWindow?I(e):I(0.))-R.l)/2).l;
        xmin=min(0.,xmin);
        auto check=[&](auto&& self,I x,I share,int depth)->bool{
            I d=R.y-x,away=mx(x,-x);
            I extra=positiveWindow?I(e):pos(I(e)+2*mn(x,0));
            I alpha=extra*share,nu=extra*(1-share);
            I prefix=len(d+alpha,height),suffix=len(away+nu,rise);
            if((prefix+suffix).l>R.l.h)return true;
            I second=R.K*rise-bp*(R.l-prefix)+bm*suffix+away*nu+sq(nu)/2;
            if(second.l>j.h)return true;
            I first=R.a*d+R.t*prefix+d*alpha+sq(alpha)/2;
            if(first.l>0&&second.l>0&&(4*first*second).l>R.F.h)return true;
            if(depth<=0)return false;
            if(x.wid()>=extra.h*share.wid()){
                double middle=x.mid();
                return x.l<middle&&middle<x.h&&self(self,I(x.l,middle),share,depth-1)
                    &&self(self,I(middle,x.h),share,depth-1);
            }
            double middle=share.mid();
            return self(self,x,I(share.l,middle),depth-1)
                &&self(self,x,I(middle,share.h),depth-1);
        };
        return check(check,I(xmin,hi),I(0.,1.),11);
    }

    bool clear(const Side& other,double W,double lo,double hi,bool pay=false,
               bool sharpen=false,bool* used=nullptr)const{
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
        double otherE=max(0.,(2*I(m0)).l);
        double zr=whole(e),zl=other.whole(otherE);
        double inside=min(zr,inner(hi,e));
        double roof=max(inside,min(zl,other.base(opposite)));
        double out=max(0.,min(zr,outer(lo,e)));
        double z=max(roof,(I(out)+dy).h);
        if(upperClear(other,lo,hi,m0,z,z))return true;
        if(!sharpen)return false;
        double otherInside=min(zl,other.inner(opposite,otherE));
        roof=max(inside,otherInside);
        // An upward exterior ray measures height in the direction
        // Y - tilt*(X-hi), keeping the interior roof horizontal.
        I reach=other.R.G/(2*(rt(sq(other.R.y)+other.R.G)+other.R.y));
        for(double tilt:{0.,.5,.25,1.,.125,1.5,2.}){
            I span=R.H+I(tilt)*R.y,excess=(1+sq(I(tilt)))*R.G;
            I band=excess/(2*(rt(sq(span)+excess)+span));
            double outerRoof=max(0.,min(outer(lo,e,tilt,hi),
                (I(zr)+I(tilt)*(I(hi)-lo)).h));
            double ray=(I(outerRoof)+band).h;
            double start=max(roof,ray);
            double oppositeZ=max(roof,(I(ray)+I(tilt)*pos(reach-lo)).h);
            if(upperClear(other,lo,hi,m0,start,oppositeZ)){
                if(used)*used=true;
                return true;
            }
        }
        if(lev>=2&&roof>(I(out)+dy).h&&e+otherE>.12){
            double lower=max((I(out)+dy).h,R.v.h),upper=roof;
            if(upperClear(other,lo,hi,m0,lower,lower)){
                for(int i=0;i<7;++i){
                    double mid=I(lower,upper).mid();
                    if(upperClear(other,lo,hi,m0,mid,mid))lower=mid;
                    else upper=mid;
                }
                if((inside<=lower||innerBelow(hi,e,lower,true))&&
                   (otherInside<=lower||other.innerBelow(opposite,otherE,lower,false))){
                    if(used)*used=true;
                    return true;
                }
            }
        }
        for(double tilt:{.5,0.,1.}){
            I span=R.H+I(tilt)*R.y,excess=(1+sq(I(tilt)))*R.G;
            double band=(excess/(2*(rt(sq(span)+excess)+span))).h;
            double extra=(I(tilt)*pos(reach-lo)).h;
            auto clearAt=[&](double ray){
                return upperClear(other,lo,hi,m0,max(roof,ray),
                                  max(roof,(I(ray)+extra).h));
            };
            double floor=(R.v+I(tilt)*(I(hi)-lo)+band+1.e-10).h;
            double ceiling=(I(z)+I(tilt)*(I(hi)-lo)).h;
            if(floor>=ceiling||!clearAt(floor))continue;
            // All candidate ray heights are checked by clearAt.
            for(int i=0;i<6;++i){
                double mid=I(floor,ceiling).mid();
                if(clearAt(mid))floor=mid;
                else ceiling=mid;
            }
            if(outerBelow(lo,e,(I(floor)-band).l,tilt,hi)){
                if(used)*used=true;
                return true;
            }
        }
        return false;
    }
    bool cover(const Side& other,double W,int depth,bool sharpen,bool* used)const{
        auto split=[&](auto&& self,double lo,double hi,int n)->bool{
            if(clear(other,W,lo,hi))return true;
            if(lev>=1&&n<=2&&clear(other,W,lo,hi,true))return true;
            if(sharpen&&n<=2&&(clear(other,W,lo,hi,false,true,used)||
                (lev>=1&&clear(other,W,lo,hi,true,true,used))))return true;
            double mid=.5*(lo+hi);
            if(n<=0){
                if(!sharpen||lev<3||n<=-8)return false;
                if(n%2==0&&!clear(other,W,mid,mid,false,true)&&
                   !clear(other,W,mid,mid,true,true))return false;
            }
            return lo<mid&&mid<hi&&self(self,lo,mid,n-1)&&self(self,mid,hi,n-1);
        };
        return split(split,0.,W,depth);
    }
};

inline bool test(const Tdata& A,const Tdata& B,int level,bool sharpen=true,bool* used=nullptr){
    double W=((A.h-A.a)/2).h;
    if(!(W>0&&W<min(A.x.l,A.y.l)-1.e-6&&A.t.l>=0&&
         min({A.x.l,A.y.l,A.K.l,A.H.l,A.a.l,A.p.l,A.q.l})>.05&&
         max(A.F.h,A.G.h)<=4))return false;
    if(!single_gate::section(A,B,sharpen,used))return false;
    Side R(A,level),L(B,level);
    auto valid=[](const Side& i,const Side& other){
        const Tdata& r=i.R;
        return i.E.h<=4 && r.q.l>r.t.h && (r.q+other.R.b).l>0 &&
               (r.a-r.t*r.y/r.q).l>0 &&
               (r.K+other.bp-other.bm*r.H/r.q).l>0;
    };
    if(!valid(R,L)||!valid(L,R))return false;
    int depth=level>=3?7:(level>=2?6:(level>=1?5:3));
    if(sharpen&&A.y.mid()>B.y.mid())
        return L.cover(R,W,depth,sharpen,used)&&R.cover(L,W,depth,sharpen,used);
    return R.cover(L,W,depth,sharpen,used)&&L.cover(R,W,depth,sharpen,used);
}
} // namespace double_horizontal
