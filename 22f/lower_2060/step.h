#pragma once
#include "data.h"
#include "overshoot.h"
// Reverse product test on AC. A refers to BD, B to AD.
inline bool actual(const Tdata &A,const Tdata &B,double n,double S){
 if(B.support(n,A.F)>S)return true;
 if((A.H-n*A.y).l<=0||(A.x-n*A.v).l<=0)return false;
 I X=A.x-S,R=g(I(n)),N=A.H+n*A.x,K=A.K;
 I b0=A.a*(2*A.H*X-n*A.F)/N,b1=2*(A.a*n*A.p/N-A.t);
 I dmax=1+sq(A.p+A.b)-sq(A.x)-sq(A.v);
 I d0=(2*A.x*K*X-(n*A.x+A.v)*A.F)/N,d1=-2*(A.b+K*A.p/N);
 double lo=max(0.,(X/R).l),hi=min(A.p.h,(A.p-(n*A.H-S)/R).h);
 auto clip=[&](I c,I b){
   // Necessary c+b*u<=0 and u>=0, so use lower line.
   if(b.l>1e-8)hi=min(hi,up(-c.l/b.l));
   if(b.l< -1e-8)lo=max(lo,dn(-c.l/b.l));
   if((I(c.l)+b.l*I(max(0.,lo),max(lo,hi))).l>0&&lo<=hi)hi=-1;
 };
 if(lo>hi)return true;
 clip(b0-A.J,b1);
 if(lo>hi)return true;
 clip(d0,d1);
 if(lo>hi)return true;
 double hurt=(sq(A.l)-sq(A.y)-sq(A.v)).h;
 if(hurt>4)return false;
 auto ok=[&](double u){
    I f=b0+b1*u,h=dmax+d0+d1*u;
    return f.l>0&&h.l>0&&(f*h).l>hurt;
 };
 return ok(lo)&&ok(hi);
}
inline bool bent(const Tdata& A,const Tdata& B,double n,double m=.5,double lambda=.5){
 // STEP (5). Slopes and lambda are exact dyadics.
 double w=up(((A.h-A.a)/2).h);
 if(w>=A.x.l||m*lambda>1)return false;
 I zl(shortHeight(B)),Z(max(zl.h,shortHeight(A)));
 I den=A.H+lambda*A.x,tmp=(1+sq(I(lambda)))*A.F;
 I dl=tmp/((rt(sq(den)+tmp)+den)*(2*(1+n*I(lambda))));
 I dr=A.G/(2*(rt(sq(A.H)+A.G)+A.H));
 double R=(m*mx(Z+dr,zl+dl-I(w)/m)).h;
 if(A.support(m,A.G)<=R)return false;
 I an=(n*A.v-A.y+rt(sq(A.y+n*A.v)+(1+sq(I(n)))*(sq(A.l)-sq(A.y)-sq(A.v))))/2;
 double C=max({(w+n*zl).h,min(an.h,cornerSupport(A,w,n)),(n*(Z+dr)).h});
 if(B.support(n,B.J)<=C)return false;
 return actual(A,B,n,max(C,(w+n*(zl+dl)).h));
}
inline bool step(const Tdata& A,const Tdata& B,double n,double N,double m=.5625){
 // STEP (1)-(4), with the restricted left height.
 double w=up(((A.h-A.a)/2).h);
 if(w>=A.x.l||N<=n)return false;
 double zl=shortHeight(B),Z=max(zl,shortHeight(A));
 if(A.support(m,A.G)<=up(m*Z))return false;
 I t=(I(N)-n)/(1+I(n)*N);
 if((A.G*(1+sq(t))).h>=(4*A.y*(A.H-Z)*t-sq(A.H)*sq(t)).l)return false;
 I an=(N*A.v-A.y+rt(sq(A.y+N*A.v)+(1+sq(I(N)))*(sq(A.l)-sq(A.y)-sq(A.v))))/2;
 double C=(I(w)+n*mx(zl,mn(Z,(an-w)/N))).h;
 if(B.support(n,B.J)<=C || !actual(A,B,n,C))return false;
 if((zl/A.H+w/A.x).h>=1)return false;
 auto rad=[&](double d,double z){
   return (len(A.x-d,z)+len(d,A.H-z)).l>A.p.h;
 };
 if(rad(w,zl))return true;
 if(A.b.l<=0)return false;
 double x=w;
 for(int j=7;j>=0;j--){
    double l=w*j/8;
    double z=min(zl,max(0.,(A.v+(B.J/2-A.b*l)/A.K).h));
    if(!rad(x,z))return false;
    x=l;
 }
 return true;
}
