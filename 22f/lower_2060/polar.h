#pragma once
#include "data.h"
// Candidate center coordinates are arbitrary dyadics (binary64).
struct Angle {
 I c,s;
 Angle operator*(const Angle& b)const{return {c*b.c-s*b.s,s*b.c+c*b.s};}
};
inline Angle halfdef(I r,I s,I d){
 // A lower bound on sin f, where f=(pi-Phi)/2.
 I u=min(1.,rt(((r+s-d)*(r+s+d))/(4*r*s)).l);
 I t=rt(1-sq(u)),c=rt((1+t)/2);
 return {c,u/(2*c)};
}
inline bool polar(const Tdata& A,const Tdata& B,double u,double r){
 I xa=A.x+u,xb=A.y-u,Y=A.H-r,z=r-A.v;
 if(min({xa.l,xb.l,Y.l,z.l,r})<=0)return false;
 if(min({(A.x*z-u*A.v).l,(A.y*z+u*A.v).l,
         (A.x*Y+u*A.H).l,(A.y*Y-u*A.H).l})<=0)return false;
 I a=len(xa,r),b=len(xb,r),c=len(u,Y),d=len(u,z);
 I L=mx(A.p,g(B.r)),R=mx(A.q,g(A.r));
 if(min({(a+d-B.l).l,(b+d-A.l).l,(a+c-L).l,(b+c-R).l})<=0)return false;
 Angle base=halfdef(a,d,B.l)*halfdef(b,d,A.l),left=halfdef(a,c,L),right=halfdef(b,c,R);
 auto sine=[](I dot,I prod){return rt((1-dot/prod)/2).l;};
 if((base*left*right).c.h>=sine(sq(I(r))-xa*xb,a*b))return false;
 if((base*halfdef(a,c,A.p)*right).c.h>=sine(u*xa-r*Y,a*c))return false;
 return (base*left*halfdef(b,c,A.q)).c.h<sine(-u*xb-r*Y,b*c);
}
// Cheap center candidates. No assertion based on the search arithmetic.
inline bool findpolar(const Tdata&A,const Tdata&B,int steps){
 double x=A.x.mid(),y=A.y.mid(),H=A.H.mid(),v=A.v.mid();
 double p=A.p.mid(),q=A.q.mid(),L=max(p,gd(B.r.mid())),R=max(q,gd(A.r.mid()));
 double e=A.l.mid(),f=B.l.mid();
 double u0=(y-x)/2+(L-R)/sqrt(3.),r0=(x+y)*sqrt(.75)+2*H-L-R-.012;
 if(polar(A,B,u0,r0))return true;
 if(polar(A,B,u0,r0-.017))return true;
 if(steps==0)return false;
 double best=-1e9,uo=0,ro=.30;
 auto sf=[](double a,double b,double d){
   return asin(sqrt(clamp((sqd(a+b)-d*d)/(4*a*b),0.,1.)));
 };
 for(int i=-steps;i<=steps;i++){
   double u=u0+.17*i/steps;
   for(int j=-steps;j<=steps;j++){
     double r=r0+.14*j/steps;
     if(r<=v||u>=y||u<=-x||r>=H)continue;
     double a=hypot(x+u,r),b=hypot(y-u,r),c=hypot(u,H-r),d=hypot(u,r-v);
     double margin=min({a+c-L,b+c-R,b+d-e,a+d-f});
     if(margin<=best||margin<0)continue;
     double s=sf(a,d,f)+sf(b,d,e),sl=sf(a,c,L),sr=sf(b,c,R);
     double val=s+min({sl+sr-atan(r/(x+u))-atan(r/(y-u)),
           sr+sf(a,c,p)-atan((x+u)/r)-atan(u/(H-r)),
           sl+sf(b,c,q)-atan((y-u)/r)+atan(u/(H-r))});
     margin=min(margin,val*.095);
     if(margin>best)best=margin,uo=u,ro=r;
   }
 }
 return best>0&&polar(A,B,uo,ro);
}
