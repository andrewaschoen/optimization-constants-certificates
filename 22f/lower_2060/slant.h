#pragma once
#include "windows.h"
// SLOPING-ANNULAR (1)-(5), for one left window.
inline bool slant(const Tdata&A,const Tdata&B,double w,int level){
   if(w<=0||w>=A.x.l-1.e-6||A.x.l<.01)return false;
   double zl=shortHeight(B),Z=max(zl,shortHeight(A));
   double dr=(A.G/(2*(rt(sq(A.H)+A.G)+A.H))).h;
   if(A.support(.5,A.G)<=(.5*(I(Z)+dr)).h)return false;
   // Corner optimization for the ordinary TENT cap on AD.
   I f=A.G/(4*(A.a+A.t)),b=pos(B.b);
   double D=(zl-A.v.h)*A.K.l-b.h*B.l.h;
   double den=D+sqrt(D*D+4*f.h*b.h);
   if(den<=1.e-8)return false;
   double corner=A.x.l-max(1.e-5,2*f.h/den);
   if(corner<=w+1.e-6||corner>=A.x.l-1.e-6)return false;
   auto cap=[&](double s){return (A.v+(f/(A.x-s)+b*(B.l-A.x+s))/A.K).h;};
   double top=max(zl,cap(corner)),z=max(0.,cap(w));
   if(z>=zl||(z/A.H+w/A.x).h>=1||(A.H-z).l<.001)return false;
   double lambda=max(0.,((I(top)-z)/(I(corner)-w)).h);
   if(lambda>=.75)return false;
   double m=.5;
   for(double q:{.0078125,.015625,.03125,.0625,.125,.1875,.25,.375})
      if(A.support(q,A.G)>up(q*z)){m=q;break;}
   I gain=I(1.5625)-2*I(m)-2*I(lambda);
   if(gain.l<=0)return false;
   I R=len(A.x-w,z),T=len(w,A.H-z),s=w/(A.H-z);
   if(R.l<.001||T.l<.001)return false;
   gain=gain+s-sq(s)*s/3;
   if(gain.l<=0)return false;
   I need=pos(A.p-R-T),k=(1/len(A.x,z)+1/T)/2;
   double d=max(1.e-7,(2*need/(gain+rt(sq(gain)+4*k*need))).h);
   if(((A.x-w)/R).l<=((I(w)+d)/(A.H-z)).h)return false;
   auto left=[&](double n){
       double S=(I(w)+n*I(z)+g(I(n))*d).h;
       return actual(A,B,n,S);
   };
   bool ok=false;
   for(double n:{.59375,.625,.5625,.65625,.53125,.6875,.75,.5,.875,1.})
      if(left(n)){ok=true;break;}
   if(!ok&&level>=2)for(int i=26;i<70;i++)if(left(i/64.)){ok=true;break;}
   if(!ok)return false;
   auto right=[&](double n){
      I an=(n*A.v-A.y+rt(sq(A.y+n*A.v)+(1+sq(I(n)))*(sq(A.l)-sq(A.y)-sq(A.v))))/2;
      double C=max({(I(w)+n*I(zl)).h,min(an.h,cornerSupport(A,w,n)),(n*(I(Z)+dr)).h});
      if(B.support(n,B.J)<=C)return false;
      return actual(A,B,n,C);
   };
   for(double n:{.59375,.625,.5625,.65625,.53125,.6875,.75,.5,.875,1.})if(right(n))return true;
   if(level>=2)for(int i=26;i<=80;i++)if(right(i/64.))return true;
   return false;
}
