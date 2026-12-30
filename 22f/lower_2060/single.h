#pragma once
#include "disk.h"

// SINGLE-GATE (1)-(5). A describes BD, B describes AD. This leaf
// only uses the orientation beta>=0. M is a certified lower bound on N.
namespace single_gate {

struct Lower {
    const Tdata &A;
    I E,px,py,v0,tf;
    double M;
    Lower(const Tdata &a,double m):A(a),M(m){
        E=sq(A.l)-sq(A.y)-sq(A.v);
        I r=A.t/A.p;
        px=2*(A.a-r*A.x);
        py=2*r*A.H;
        v0=2*(A.K+A.b);
        tf=r*A.F;
    }
    // V>=v, X>=-R. The caller also checks X<=-m when m>0.
    bool guards(double m,double v,double R)const{
        if(v<=0)return false;
        if(m==0)return true;
        I g0=I(v)-4*I(m)*(I(m)+R);
        return g0.l>0&&(A.y*g0-2*I(m)*A.J).l>=0;
    }
    I excess(double m)const{return E-4*I(m)*(A.y+m);}

    // Disk centered at (-u,z), lo<=u<=w. Use a lower bound on each
    // affine factor at -w, and QUADRANT (3) for the product.
    bool disk(double lo,double w,double z,double d)const{
        I U=px*(A.x-w)-py*z-tf,V=v0*(A.H-z);
        I norm=len(px,py),v=V-v0*d;
        if((U-norm*d).l<=0||v.l<=0)return false;
        I J=U*V-d*len(V*px,U*v0+V*py)+sq(I(d))*v0*(py-norm)/2;
        if(J.l>E.h)return true;
        double m=min(M,(I(lo)-d).l),R=(I(w)+d).h;
        if(m<=0)return false;
        if(guards(m,v.l,R)&&J.l>excess(m).h)return true;
        m=min(m,.125);
        return guards(m,v.l,R)&&J.l>excess(m).h;
    }

    // Test -X+nY>S by excluding equality on the actual AC arc.
    bool support(const Tdata &B,double n,double S,int depth)const{
        if(!(n>0&&S<A.x.l&&S<(n*A.H).l))return false;
        if(actual(A,B,n,S))return true;
        if(M<=0)return false;
        I gap=A.x-S;
        // Projected ellipse on X=nY-S: |P-A|_proj^2 <= (j0+j1 Y)^2.
        I j0=(A.F+2*A.x*gap)/(2*A.p),j1=(A.H+n*A.x)/A.p;
        I a=1+sq(I(n))-sq(j1),b=n*gap-j0*j1,c=sq(gap)-sq(j0);
        if(a.l<=1.e-7)return false;
        I disc=sq(b)-a*c;
        if(disc.h<0)return true;
        I s=rt(disc);
        double lo=((-b-s)/a).l,hi=((-b+s)/a).h;
        I u0=px*gap-tf,u1=px*n-py;
        // Necessary U<=J. The ordinate can have either sign.
        if(u1.l>1.e-7)hi=min(hi,((A.J-u0)/u1).h);
        if(u1.h< -1.e-7)lo=max(lo,((u0-A.J)/(-u1)).l);
        if(lo>hi)return true;
        auto part=[&](auto&& self,double l,double r,int left)->bool{
            I U0=u0+u1*l,U1=u0+u1*r,V0=v0*(A.H-l),V1=v0*(A.H-r);
            if(min({U0.l,U1.l,V0.l,V1.l})<=0)return false;
            double j=min((U0*V0).l,(U1*V1).l);
            if(j>E.h)return true;
            double m=min(M,(I(S)-n*I(r)).l);
            double R=(I(S)-n*I(l)).h;
            if(m>0){
                if(guards(m,V1.l,R)&&j>excess(m).h)return true;
                m=min(m,.125);
                if(guards(m,V1.l,R)&&j>excess(m).h)return true;
            }
            if(left<=0)return false;
            double mid=(l+r)*.5;
            if(!(l<mid&&mid<r))return false;
            return self(self,l,mid,left-1)&&self(self,mid,r,left-1);
        };
        return part(part,lo,hi,depth);
    }
};

// Explicit SECTOR-GATE (1)-(2), including the zero-slope upper supports.
// The candidate abscissae are just proposals.
inline bool section(const Tdata&A,const Tdata&B,bool focalCaps=false,bool* used=nullptr){
    I left=len(A.x,A.H),right=len(A.y,A.H),gb=g(B.r),gc=g(A.r);
    if((2*A.t+left-A.p).l<0||(2*A.t+right-A.q).l<0)return false;
    if((A.a+rt(sq(left)-1)-A.r).l<0||(A.a+rt(sq(right)-1)-B.r).l<0)return false;
    if((right*gc+sq(A.a)-sq(A.p)).l<0||(left*gb+sq(A.a)-sq(A.q)).l<0)return false;
    if((4*A.a*A.y-A.F).l<=0||(4*A.a*A.x-A.G).l<=0)return false;
    I eb=mx(A.p,gb),ec=mx(A.q,gc);
    auto at=[&](double tau,bool focal){
        I U=A.x+tau,V=A.y-tau;
        if(U.l<=0||V.l<=0)return false;
        I lowL=(sq(A.p)-sq(A.H)+sq(U)-2*A.t*A.p*U/A.a-sq(I(tau)))/(2*(A.H+A.p/A.a));
        I lowR=(sq(A.q)-sq(A.H)+sq(V)-2*A.t*A.q*V/A.a-sq(I(tau)))/(2*(A.H+A.q/A.a));
        double lower=max({0.,lowL.h,lowR.h});
        if(!focal)return lower<min((A.H+U-eb).l,(A.H+V-ec).l);
        // Both paths from an exterior endpoint to C stay above the
        // test height on X=tau. Their focal sum decreases to that
        // height over the entire half-line below it.
        double height=up(lower);
        auto above=[&](I gap,I edge){
            if(height<(A.H+gap-edge).l)return true;
            I rise=A.H-height;
            return (gap*rise-abs(tau)*I(height)).l>0&&
                (len(gap,height)+len(tau,rise)-edge).l>0;
        };
        return height<A.H.l&&above(U,eb)&&above(V,ec);
    };
    double balance=(eb.mid()-ec.mid()+A.y.mid()-A.x.mid())*.5;
    if(at(0.,false)||at(balance,false))return true;
    if(focalCaps&&(at(0.,true)||at(balance,true)||
                   at(balance-.015625,true)||at(balance+.015625,true))){
        if(used)*used=true;
        return true;
    }
    return false;
}

// h is the infimum of the regular unique negative levels, measured
// positively. Partition h, then choose the actual u as close as necessary.
inline bool part(const Tdata&A,const Tdata&B,double W,double lo,double hi,
                 bool sector,int level){
    double w=up(hi);
    if(!(0<=lo&&lo<=hi&&hi<=W&&w<A.x.l))return false;
    double M=max(0.,(I(lo)-(B.l-A.x)/2).l);
    Lower L(A,M);
    if(L.E.h>4||L.px.l<=0)return false;

    // On AD outside -u, the maximum of the two-branch cap occurs
    // at lo or at its switch. The global height is independent.
    double zl=shortHeight(B),zr=shortHeight(A);
    I f=A.G/(4*(A.a+A.t)),j=B.J/2;
    double z=zl;
    if(j.l>1.e-7){
        I first=f/(A.x-lo)-A.b*lo,corner=j-A.b*(A.x-f/j);
        z=min(z,(A.v+mx(first,corner)/A.K).h);
    }
    z=up(max(0.,z));
    // The already forced horizontal travel also reduces the possible peak.
    zr=min(zr,((A.v+rt(sq(A.l)-sq(A.y+2*I(M))))/2).h);
    double Z=max({z,zl,zr});
    I dr=A.G/(2*(rt(sq(A.H)+A.G)+A.H));
    double Zp=(I(Z)+dr+1.e-8).h;
    I dz=I(Zp)-Z;
    if(dz.l<=0||Zp>=A.H.l||(4*dz*(A.H+dz)).l<=A.G.h)return false;

    // There must be room for the right horizontal ray, at least from X=0.
    // The two-vertical variant also needs room beyond the second level.
    double reach=-1;
    for(double b:{.5,.625,.75,.875,1.,.375,.3125,.25})
        reach=max(reach,(I(A.support(b,A.G))-b*I(Zp)).l);
    if(reach<=0)return false;
    double wp=(I(W)-lo).h;
    bool dual=sector&&wp<A.y.l&&wp<reach;

    // Outward arm. Only a downward slit is required for the angular lift.
    if((w/A.x+z/A.H).h>=1||(A.H-z).l<=.001)return false;
    double slope=0;
    for(double m:{.00390625,.0078125,.015625,.03125,.0625,.125,.1875,.25,.375,.5,.625})
        if(A.support(m,A.G)>(m*I(z)).h){slope=m;break;}
    if(slope<=0)return false;
    I R=len(A.x-w,z),T=len(w,A.H-z);
    if(R.l<.00001||T.l<.00001)return false;
    auto atanlow=[](I s){s=mn(s,1);return s-sq(s)*s/3;};
    I gain=I(1.5703125)-2*I(slope)+atanlow(z/(A.x-lo))+atanlow(w/(A.H-z));
    I need=pos(A.p-R-T),k=(1/len(A.x-lo,z)+1/T)/2;
    if(gain.l<=.00001)return false;
    double d=max(1.e-7,(2*need/(gain+rt(sq(gain)+4*k*need))).h);
    if(((A.x-w)/R).l<=((I(w)+d)/(A.H-z)).h)return false;
    bool ok=L.disk(lo,w,z,d);
    int depth=level>=2?4:2;
    if(!ok)for(double n:{.625,.6875,.75,.5625,.8125,.875,.5,1.}){
        double S=(I(w)+n*I(z)+g(I(n))*d).h;
        if(L.support(B,n,S,depth)){ok=true;break;}
    }
    if(!ok)return false;

    // Inward arm. In the central slab use the uncharged cap on AD.
    I U0=A.v+f/(A.x*A.K),Uw=A.v+(f/(A.x-w)-A.b*w)/A.K;
    double zw=max(z,min(zl,Uw.h));
    auto inward=[&](double n){
        I an=(n*A.v-A.y+rt(sq(A.y+n*A.v)+(1+sq(I(n)))*L.E))/2;
        double C=max({(I(w)+n*I(zw)).h,(n*U0).h,(n*I(Zp)).h,
                      min({an.h,cornerSupport(A,w,n),(I(w)+n*I(zr)).h})});
        if(!dual&&B.support(n,B.J)<=C)return false;
        return L.support(B,n,C,depth);
    };
    for(double n:{.6875,.703125,.65625,.625,.75,.59375,.8125,.5625,.875,.5,1.})
        if(inward(n))return true;
    if(level>=2)for(int i=28;i<=76;i++)if(inward(i/64.))return true;
    return false;
}

inline bool test(const Tdata&A,const Tdata&B,int level){
    if(A.b.l<0||A.t.l<0||A.p.l<=A.t.h||A.G.h>.25||A.H.l<.9||
       min({A.x.l,A.y.l,A.a.l,A.K.l})<.05)return false;
    double W=up(((A.h-A.a)/2).h);
    if(!(W>0&&W<A.x.l-1.e-6))return false;
    bool sector=section(A,B);
    auto cover=[&](auto&& self,double lo,double hi,int depth)->bool{
        if(part(A,B,W,lo,hi,sector,level))return true;
        if(depth<=0)return false;
        double mid=(lo+hi)*.5;
        if(!(lo<mid&&mid<hi))return false;
        return self(self,lo,mid,depth-1)&&self(self,mid,hi,depth-1);
    };
    return cover(cover,0.,W,level>=3?5:(level>=2?4:2));
}
} // namespace single_gate
