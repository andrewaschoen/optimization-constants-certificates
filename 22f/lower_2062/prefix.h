#pragma once
#include "data.h"
// BEYOND-TILT (1)-(2) with r=0. All floating point choices of (s,d)
// are proposals only, then tested by the interval formulas.
struct Prefix {
   double s=0.,loss=0.,w;
   Prefix(const Tdata&A,double u,int level):w(u){
       double r=(A.r-A.y).h, y=A.y.h, J=A.J.l/2, F=A.F.h/4;
       double a=A.a.h,b=(A.a+A.t).l,h=A.H.h,l=A.l.h,v=A.v.l;
       double cap=(A.y-u).l;
       if(cap<.0001||J<=0||b<=0||l<=cap||r<0)return;
       double t=sqrt(F/(b*max(.00001,r)));
       auto trial=[&](double p){
          p=min(cap,p);
          if(p<.0001||p>=A.l.l)return;
          double lo=0,hi=min(.18,p*b/a);
          for(int i=0;i<10;i++){
             double d=(lo+hi)/2;
             double e=(J-r*p-y*d-F/(b*p-a*d))/h;
             if(e<=0||e*e/(2*p)+(v+e)*(v+e)/(2*(l-p))<d)hi=d;
             else lo=d;
          }
          if(lo<=loss)return;
          I k=I(b)*p-I(a)*lo;
          if(k.l<1.e-6)return;
          double e=((I(J)-I(r)*p-I(y)*lo-I(F)/k)/h).l;
          if(e<=0)return;
          double value=min(lo,(sq(I(e))/(2*I(p))+sq(A.v+e)/(2*(I(l)-p))).l);
          if(value>loss){loss=value;s=p;}
       };
       trial(max(.0625,.85*t));
       if(level>=2){trial(max(.0625,.60*t));trial(max(.0625,t));trial(.125);}
       if(level>=3){trial(.1875);trial(.25);trial(.09375);trial(cap);}
       if(loss>0)w=max(0.,(I(u)-I(loss)/2).h);
   }
};
