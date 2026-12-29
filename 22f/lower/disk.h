#pragma once
#include "slant.h"
// QUADRANT (1)-(3). A is oriented to the right; here we test actual AC.
inline bool clearDisk(const Tdata&A,double w,double z,double d){
    I hurt=sq(A.l)-sq(A.y)-sq(A.v);
    if(hurt.h>4||A.p.l<=0||A.t.l<0||A.t.h>A.p.l||A.b.l< -A.p.l)return false;
    I r=A.t/A.p, bp=pos(A.b),bm=mn(A.b,0);
    I px=2*(A.a-r*A.x),py=-2*r*A.H;
    I qx=-2*bm*A.x/A.p,qy=-2*(A.K+bp+bm*A.H/A.p);
    if(px.l<0||qy.h>0)return false; // qx>=0 and py<=0 identically
    I gap=A.x-w,j=(A.F+2*A.x*gap+2*A.H*z)/(2*A.p);
    I b=2*(A.a*gap-A.t*j),c=2*((A.K+bp)*(A.H-z)+bm*(A.p-j));
    I np=len(px,py),nq=len(qx,qy);
    if(b.l<=(np*d).h||c.l<=(nq*d).h)return false;
    I corr=(px*qx+py*qy-np*nq)/2;
    return (b*c-d*len(b*qx+c*px,b*qy+c*py)+sq(I(d))*corr).l>hurt.h;
}
// A necessary partition for one unique left level with charged width W.
// lo<=u<=w, u+D_L^*/2<W. PROPAGATION (3)-(4), reflected.
inline bool diskPart(const Tdata&A,const Tdata&B,double W,double lo,double w,int level){
    if(!(0<=lo&&lo<=w&&w<=W&&W<A.x.l-1.e-6&&A.H.l>.9&&A.x.l>.01))return false;
    double ZL=shortHeight(B),Z=max(ZL,shortHeight(A));
    double dr=(A.G/(2*(rt(sq(A.H)+A.G)+A.H))).h;
    if(A.support(.5,A.G)<=(.5*(I(Z)+dr)).h)return false;
    I b=pos(B.b),neg=pos(A.b),e=pos(B.l-A.x-2*(I(W)-lo));
    I loss=lo*e+sq(e)/2+neg*(lo+e),f=A.G/(4*(A.a+A.t));
    auto baseCap=[&](double s){return f/(A.x-s)+b*(B.l-A.x+s);};
    auto cap=[&](double s){return (A.v+(baseCap(s)-loss)/A.K).h;};
    double top=min(ZL,(A.v+(B.J/2+b*B.l-loss)/A.K).h);
    double z=max(0.,min(top,cap(w)));
    if(z>ZL||(z/A.H+w/A.x).h>=1||(A.H-z).l<.001)return false;
    double lambda=0;
    if(z<top){
       // Guess a corner; all inequalities rechecked in interval arithmetic.
       double D=(top-A.v.h)*A.K.l+loss.l-b.h*B.l.h;
       double den=D+sqrt(D*D+4*f.h*b.h);
       double gap=(den>1.e-9)?max(1.e-5,2*f.h/den):.5*(A.x.l-w);
       double corner=max((A.x.l+w)*.5,A.x.l-gap);
       if(!(corner>w+1.e-7&&corner<A.x.l-1.e-7))return false;
       lambda=max(0.,((I(max(top,cap(corner)))-z)/(I(corner)-w)).h);
    }
    if(lambda>=.75)return false;
    double m=.5;
    for(double q:{.00390625,.0078125,.015625,.03125,.0625,.125,.1875,.25,.375})
       if(A.support(q,A.G)>up(q*z)){m=q;break;}
    I R=len(A.x-w,z),T=len(w,A.H-z);
    if(R.l<=1.e-5||T.l<=1.e-5)return false;
    auto atanlow=[](I s){s=mn(s,1);return s-sq(s)*s/3;};
    I gain=I(1.5703125)-2*I(m)-2*I(lambda)+atanlow(z/(A.x-lo));
    if(gain.l<=0)return false;
    gain=gain+atanlow(w/(A.H-z));
    if(gain.l<=0)return false;
    I need=pos(A.p-R-T),k=(1/len(A.x-lo,z)+1/T)/2;
    double d=max(1.e-7,(2*need/(gain+rt(sq(gain)+4*k*need))).h);
    if(((A.x-w)/R).l<=((I(w)+d)/(A.H-z)).h)return false;
    bool ok=clearDisk(A,w,z,d);
    auto left=[&](double n){
       double S=(I(w)+n*I(z)+g(I(n))*d).h;
       return actual(A,B,n,S);
    };
    if(!ok)for(double n:{.5625,.59375,.625,.53125,.65625,.5,.6875,.75,.875,1.})
       if(left(n)){ok=true;break;}
    if(!ok&&level>=2)for(int i=23;i<68;i++)if(left(i/64.)){ok=true;break;}
    if(!ok)return false;
    // P(w) is the uncharged reflected cap at -w. Convexity on [0,w]
    // controls -X+nY on the AD part to the right of the unique hit.
    double zw=max(z,min(ZL,(A.v+(baseCap(w)-neg*w)/A.K).h));
    auto right=[&](double n){
      I an=(n*A.v-A.y+rt(sq(A.y+n*A.v)+(1+sq(I(n)))*(sq(A.l)-sq(A.y)-sq(A.v))))/2;
      double C=max({(I(w)+n*I(zw)).h,min(an.h,cornerSupport(A,w,n)),(n*(I(Z)+dr)).h,
             (n*(A.v+baseCap(0)/A.K)).h});
      if(B.support(n,B.J)<=C)return false;
      return actual(A,B,n,C);
    };
    for(double n:{.59375,.625,.5625,.65625,.53125,.6875,.75,.5,.875,1.})if(right(n))return true;
    if(level>=2)for(int i=26;i<=80;i++)if(right(i/64.))return true;
    return false;
}
inline bool diskTest(const Tdata&A,const Tdata&B,int level){
   double W=up(((A.h-A.a)/2).h);
   if(W<=0||W>=A.x.l-1.e-6)return false;
   if(diskPart(A,B,W,0,W,level))return true;
   if(level<1)return false;
   double lo=0;
   for(double h:{.625,.875,.96875,1.}){
      double w=W*h;
      if(!diskPart(A,B,W,lo,w,level))return false;
      lo=w;
   }
   return true;
}
