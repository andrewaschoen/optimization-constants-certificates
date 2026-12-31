#pragma once
#include "polar.h"
// Only the AC boundary arc uses the annular comparison. Its diagonal
// and all other pieces use their ordinary focal sum inequalities.
inline bool orbit(const Tdata&A,const Tdata&B,double u,double r){
 if(!(A.p.l>0&&A.t.l>=0&&A.p.l>A.t.h))return false;
 I xa=A.x+u,xb=A.y-u,Y=A.H-r,z=r-A.v;
 if(min({xa.l,xb.l,Y.l,z.l,r})<=0)return false;
 if(min({(A.x*z-u*A.v).l,(A.y*z+u*A.v).l,
         (A.x*Y+u*A.H).l,(A.y*Y-u*A.H).l})<=0)return false;
 I a=len(xa,r),b=len(xb,r),c=len(u,Y),d=len(u,z);
 I L=g(B.r),R=mx(A.q,g(A.r));
 if(min({(a+d-B.l).l,(b+d-A.l).l,(a+c-L).l,(b+c-R).l})<=0)return false;
 I q=A.t/A.p,P=A.a-q*A.x,Q=q*A.H;
 I norm=len(P,Q);if(norm.l<=0)return false;
 I rad=(P*u+Q*Y-(1-q)*A.F/2)/norm;
 if(rad.l<=0)return false;
 I k=(1/a+1/c)/2;
 I gain=k*rad.l-pos(A.p-a-c)/rad.l;
 if(gain.l<=0)return false;
 // V_AC <= pi-gain. Any smaller gain is valid too.
 I t=min(.5,gain.l);
 I s=t/2;
 I e=max(0.,(s-sq(s)*s/6).l);
 I h=rt(1-sq(e)),co=rt((1+h)/2);
 Angle arc={co,e/(2*co)};
 auto sine=[](I dot,I prod){return rt((1-dot/prod)/2).l;};
 Angle base=halfdef(a,d,B.l)*halfdef(b,d,A.l),right=halfdef(b,c,R);
 Angle cut=halfdef(a,c,L);
 // Both AC prices when testing AB, only actual AC when testing AC.
 double baseSin=sine(sq(I(r))-xa*xb,a*b);
 if((base*arc*right).c.h>=baseSin||(base*cut*right).c.h>=baseSin)return false;
 if((base*arc*right).c.h>=sine(u*xa-r*Y,a*c))return false;
 Angle rim=halfdef(b,c,A.q);
 double rightSin=sine(-u*xb-r*Y,b*c);
 return (base*arc*rim).c.h<rightSin&&(base*cut*rim).c.h<rightSin;
}
inline bool tryOrbit(const Tdata&A,const Tdata&B,int level){
 // All unverified scalar calculations below select dyadic centers only.
 if(A.p.h<g(B.r).l)return false;
 double x=A.x.mid(),y=A.y.mid(),H=A.H.mid(),v=A.v.mid();
 double p=A.p.mid(),q=A.q.mid(),R=max(q,gd(A.r.mid())),l=A.l.mid();
 double u0=(y-x)/2+(p-R)/sqrt(3.),r0=(H+v+l-R)/2;
 double t=A.t.mid(),a=A.a.mid(),P=a-t*x/p,Q=t*H/p,F=A.F.mid();
 if(!(P>.01&&Q>=0&&p>.5&&l>.1))return false;
 for(double i:{0.,-.016,.016,-.032,.032}){
    double u=u0+i,r=r0-(u*u)*.5;
    if(orbit(A,B,u,r)||orbit(A,B,u,r+.011)||orbit(A,B,u,r-.011))return true;
 }
 if(level<1)return false;
 double best=-1e30,U=u0,V=r0;
 auto trial=[&](double u,double r){
    if(r<=v||u>=y||u<=-x||r>=H)return;
    double a0=hypot(x+u,r),b=hypot(y-u,r),c=hypot(u,H-r),d=hypot(u,r-v);
    double rad=(P*u+Q*(H-r)-(1-t/p)*F/2)/hypot(P,Q);
    double score=min({b+d-l,b+c-R,a0+c-p+.5*(1/a0+1/c)*rad*rad,
                      a0+c-gd(B.r.mid()),rad});
    if(score>best)best=score,U=u,V=r;
 };
 for(int i=-5;i<=5;i++)for(int j=-3;j<=3;j++)trial(u0+.024*i,r0+.019*j);
 for(double h:{.008,.003,.001,.00035}){
    double u=U,r=V;
    for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)if(i||j)trial(u+h*i,r+h*j);
 }
 return best>0&&orbit(A,B,U,V);
}
