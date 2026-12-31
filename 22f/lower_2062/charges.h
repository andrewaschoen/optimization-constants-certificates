#pragma once
#include "prefix.h"
// SIGNED-PREFIX (6). Polynomial in z=S-S*. The slope choices are
// proposals only. All acceptances use interval bounds on coefficients.
inline bool signedPrice(const Tdata&A,double w,double m,I k,I d,I U,
                        double minimum,double f,int level){
   if(k.l<=.0001||minimum<-.10||A.r.l<=0)return false;
   I S=U-d*A.K/(4*I(m)),D=A.y-S,C=m*A.H-S;
   I rad=rt(d*(-minimum)/2);
   if((S+rad).h<(m*A.v).l||(S-rad).l>=min(A.y.h,(m*A.H).h))return true;
   I h=A.H+m*A.y-m*A.r,zeta=pos(1-pos(A.b)/k);
   I p0=A.y-A.r+2*C/d,p1=p0+2*D/d;
   auto trial=[&](double a0,double a1){
      I A0=::g(I(a0)),A1=::g(I(a1)),B0=A0-1,B1=A1-1;
      I e=B0/A0,q=(I(a0)+B0*m)/A0;
      I den=h+A.r*q;
      if(den.l<.0001)return false;
      I lambda=(I(a1)-B1*m+A1*q)/den,mu=A1-lambda*A.r;
      if(lambda.l<0||mu.l<0)return false;
      I chi=B1-mu*e,a2=rt(sq(B1)+2*B1*zeta);
      I slope=(I(a1)+a2)/m;
      I tau(max(0.,min(1.,(slope/2).l)));
      I c0=(1-tau)*minimum+k*(lambda*D*p0+chi*D+slope*(S-w)-B1*A.l-a2*A.v-f);
      if(c0.l<=0)return false;
      I c1=k*(slope-chi-lambda*p1),c2=2*(1-tau+k*lambda)/d;
      return c2.l>0&&(4*c0*c2-sq(c1)).l>0;
   };
   if(trial(.375,.1875)||trial(.75,.3125)||trial(.1875,.09375))return true;
   if(level<2)return false;
   for(double a1:{.125,.25,.375,.50,.0625})
     for(double a0:{.25,.5,1.,2.})if(trial(a0,a1))return true;
   return false;
}

