#pragma once
#include "prefix.h"

// NULL-REVIEW (5)-(7). A price f at time s is paid by D(s) plus
// ordinary deficit from s to ANY later point of height >= v, including
// the endpoint. In general D(s) alone need not pay f. Use one prefix.
inline bool prefixInside(const Tdata&A,const Prefix&P,double limit){
    if(P.loss==0.)return P.s==0.;
    return P.loss>0.&&P.s>0.&&P.s<A.l.l&&P.s<=(A.y-limit).l;
}

struct NullTable {
 struct Trial {
    double c,alpha,price,S;
    I d,top,C,h,Lambda;
 };
 Trial tab[24]; int n=0;
 bool residual;
 NullTable(const Tdata&A,int level):residual(level>=2){
    if(level<1||A.F.h>.24||A.t.l<.1||A.t.h>.57||A.H.l<.99||A.x.l<=0)return;
    auto add=[&](double c,double alpha){
       I G=A.a*c-A.t;
       if(G.l<=0)return;
       I d=rt(1-sq(I(c))),den=A.p+c*A.x+d*A.H;
       if(den.l<=0)return;
       I Delta=(A.F+sq(d*A.x-c*A.H))/den,nu=d/(1+I(c));
       // Retain the old trial separately: a larger trial may fail the
       // terminal guard even though a smaller bound is certifiable.
       Trial best{};
       auto tilt=[&](double S){
          I C=S==0.?I(1.):rt(1-sq(I(S)));
          if(C.l<=0)return;
          I h=S==0.?A.a+A.t:C*A.a+A.t;
          I Lambda=S==0.?I(alpha)*(1+I(c)):I(alpha)*(1+C*c-d*S);
          if(Lambda.l<=0||h.l<=0)return;
          I m=mn(h,alpha*G),sigma;
          if(S==0.)sigma=h*rt((1-I(c))/(1+I(c)));
          else {
             I tau=I(S)/(1+C),ratio=1-nu*tau;
             if(ratio.l<=0)return;
             I numerator=(A.a+A.t)*nu-(A.a-A.t)*tau;
             sigma=pos(mx(numerator,-numerator))/ratio;
          }
          I M=rt(2*Lambda),norm=M*(1+sigma);
          if(norm.l<=0)return;
          I z=2*m/norm;
          if(z.l<=0)return;
          I v(z.l); v=v/(1+::g(v));
          I v2=sq(v),sum=I(1)/11;
          for(int i=9;i>=1;i-=2)sum=I(1)/i-v2*sum;
          I Q=M*(2*v*sum)-m-alpha*Delta;
          I value=S==0.?Q:(Q+S*A.v-(1-C)*A.l)/C;
          if(value.l<=0)return;
          Trial item{c,alpha,value.l,S,d,G+Delta,C,h,Lambda};
          if(S==0.){assert(n<24);tab[n++]=item;}
          else if(item.price>best.price)best=item;
       };
       tilt(0.);
       tilt(.0625);
       if(level>=2)tilt(.125);
       if(level>=3){tilt(.03125);tilt(.1875);tilt(.25);}
       if(best.price>0.){assert(n<24);tab[n++]=best;}
    };
    add(.6875,2.);add(.625,2.75);add(.75,1.5);
    if(level>=2){
       add(.5625,3.5);add(.65625,2.25);add(.71875,1.75);
       add(.625,2.25);add(.59375,3.);
    }
    if(level>=3){
       add(.5,4.5);add(.8125,1.);add(.53125,4.);add(.6875,2.5);
    }
 }
 void apply(const Tdata&A,double w,Prefix&P)const{
    if(n==0||P.w<=0)return;
    // Fixed throughout. In Asym the old reduced width is legitimate
    // under the signed bracket. Double-horizontal resets it to w.
    double s=(A.y-P.w).l;
    if(s<=.001||s>=A.l.l)return;
    for(int i=0;i<n;i++){
       const Trial& b=tab[i];
       double f=b.price;
       if(f<=P.loss)continue;
       I u=(A.a+A.t)*s-A.a*f;
       if(u.l<=1.e-7)continue;
       I Y=((A.r-A.y)*s+A.y*f+A.F/(4*u)-A.J/2)/A.H;
       I end=b.top-(1+I(b.c))*s+I(b.c)*f+b.d*Y;
       if(end.h>0.){
          if(!residual)continue;
          // Branch D(s)<b.price only. In the other branch the original
          // b.price has been earned. Use |Y(s)|<=s for h1.
          I g1=pos(b.alpha*end);
          I h1=b.h+(1-b.C)*s+b.C*f+I(b.S)*s;
          I sigma=rt(1-2*h1*g1/b.Lambda);
          I T=mn(h1,g1)*pos(1-sigma)/(1+sigma);
          f=min(f,(I(f)-T/b.C).l);
          if(f<=P.loss)continue;
       }
       P.s=s;P.loss=f;
       P.w=max(0.,(I(w)-I(f)/2).h);
    }
 }
};
