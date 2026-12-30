#pragma once
#include "prefix.h"
#include "other.h"
#include "charges.h"
// OBLIQUE-PAIR (4)-(6). Returns the minimum admissible inclination nu,
// or 2 if the branch was not proved. Conditions on opposite arcs separate.
inline double firstSame(const TentHalf&R,double w,double m,const Prefix& P,int level){
   const Tdata&A=R.A;
   I b=pos(A.b),absb=mx(A.b,-A.b);
   if((2*m*b).h>A.K.l||(m*absb).h>A.K.l)return 2;
   I d=1+sq(I(m)),U=(A.y+m*A.H)/2;
   // Complete the square instead of inserting the stationary point twice.
   I Rb=A.b*w+sq(pos(A.b-w))/2;
   // min G = K/m*(U-w-mv) - Rb - J/2 -
   //         (y-mH)^2/(2*d) - d*K^2/(8*m^2).
   I price=A.K/m*(U-w-m*A.v)-Rb-A.J/2-sq(A.y-m*A.H)/(2*d)-d*sq(A.K)/(8*sq(I(m)));
   I gain=((A.K/m+mn(0.,A.b))/2-b)*P.loss;
   if(price.l<=0&&(price+gain).l<=0){
      I k=(A.K/m+mn(0.,A.b))/2;
      I Rp=A.b*P.w+sq(pos(A.b-P.w))/2;
      I pg=A.K/m*(U-P.w-m*A.v)-Rp-A.J/2-sq(A.y-m*A.H)/(2*d)-d*sq(A.K)/(8*sq(I(m)));
      if(pg.l<=0&&!signedPrice(A,P.w,m,k,d,U,pg.l,P.loss,level))return 2;
   }
   return (absb/A.K).h;
}
// OBLIQUE-PAIR (8), no other prices taken on this branch.
// A low marker under the no-cut hypothesis forces a loss in the right
// material width. Recheck the opposite support at the reduced endpoint.
inline bool firstOther(const TentHalf&R,const TentHalf&L,double w,double nu,
                       double m,double t0,double s0){
   const Tdata&A=R.A;
   if(m*nu>=1||s0>=A.y.l||s0>=(m*A.H).l-1.e-6||A.r.l<=.001)return false;
   I d=1+sq(I(m)),e=A.y-s0,C=m*A.H-s0;
   I H=A.J/2-2*e*C/d;
   if(H.h<0)return true;
   I gamma=(A.x+s0)/C,rho=A.t/A.r;
   I q=rt(A.F*gamma+sq(A.F)*d/(4*sq(C)));
   I Q=mx(q+pos(rho-gamma)*pos(H),(gamma+rho)*pos(H));
   I Y=(Q-(A.a+rho*A.y)*e-rho*A.J/2)/(A.a*m+rho*(A.H+m*A.y));
   if(Y.h>=0)return false;
   // CROSS-CONTACT (13)-(14). All earlier points are outside the
   // selected scarce interval. Charge the prefix through this marker.
   I eta(-Y.h),dX=e-m*eta;
   I start=len(dX,eta)-dX;
   I at=mx(eta,m*e/d);
   I room=A.l-len(e-m*at,at),rise=A.v+eta;
   if(room.h<rise.l)return true;
   I loss=start+I(room.h)-rt(sq(I(room.h))-sq(rise));
   double reduced=(I(w)-mx(loss/2,sq(A.v-2*I(Y.h))/(4*A.l))).h;
   if(reduced<=0)return true;
   double O=pastTip(L,reduced,nu,t0);
   return (I(reduced)+m*I(O)).h<A.support(m,A.J);
}
