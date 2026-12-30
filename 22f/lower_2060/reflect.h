#pragma once
#include "other.h"
// PREFIX-REVIEW secs 3-5. Unique positive level, attaining point on AD.
// This replaces both the BC ellipse and BC angular test, giving V<pi.
// The diagonal cut must also pass, and the right fan width must be >=pi/4.
inline bool reflected(const TentHalf&R,const TentHalf&L,double g,double nu,
                      double m,double t0,double O,int level){
  const Tdata&A=R.A;
  if(m*nu>=1||g<=0)return false;
  double s1=(I(g)+m*I(O)).h;
  if(s1>=A.y.l||s1>=(m*A.H).l||s1>=A.support(m,A.J))return false;
  double s0=A.support(m,A.G);
  if(s1<s0)return true;
  if(s0<=(I(g)+m*A.v).h)return false;
  double z=(I(s0)-g).l;
  I z0=I(z)/m;
  // X<=0: use the zero-axis tent. For 0<=X<=x0 maximize the
  // convex cap minus the linear penalty at the two endpoints.
  if((I(max(t0,L.cap(0.)))-nu*I(g)).h>=z0.l)return false;
  auto trial=[&](double x0){
      if(x0<0||x0>=g)return false;
      if((I(L.cap(-x0))-nu*(I(g)-x0)).h>=z0.l)return false;
      I B=2*(A.a+A.t)*(A.x+x0)-2*I(nu)*(I(g)-x0)*(A.y-x0);
      I C=2*(A.K*(z0-A.v)+pos(A.b)*x0-pos(-A.b)*(L.A.l-A.x-x0));
      if(B.l<=0||C.l<=0)return false;
      if((4*(A.y+m*A.H-2*I(s0))).h<=(2*A.K*B*(1+sq(I(m)))/m).l)return true;
      return (A.G-4*(A.y-s1)*(m*A.H-s1)/(1+sq(I(m)))).h<(B*C).l;
  };
  if(trial(g*.625)||trial(g*.375)||trial(0.)||trial(g*.78125))return true;
  if(level>=2){
      double x0=0.,x1=g;
      for(int i=0;i<9;i++){
         double t=(x0+x1)/2;
         if((I(L.cap(-t))-nu*(I(g)-t)).h<z0.l)x0=t;else x1=t;
      }
      if(trial(x0))return true;
  }
  return false;
}
