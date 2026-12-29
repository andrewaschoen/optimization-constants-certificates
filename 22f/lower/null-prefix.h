#pragma once
#include "prefix.h"
// NULL-PREFIX (3). Atan half-angle, alternating lower sum through x^11.
struct NullTable {
 struct Trial { double c,price; I d,top; };
 Trial tab[12]; int n=0;
 NullTable(const Tdata&A,int level){
    if(A.F.h>.24||A.t.l<.1||A.t.h>.57||A.H.l<.99||A.x.l<=0)return;
    auto add=[&](double c,double alpha){
       I G=A.a*c-A.t;
       if(G.l<=0)return;
       I d=rt(1-sq(I(c))),den=A.p+c*A.x+d*A.H;
       if(den.l<=0)return;
       I Delta=(A.F+sq(d*A.x-c*A.H))/den;
       I C=I(alpha)*(1+I(c)),h=A.a+A.t,m=mn(h,alpha*G);
       I sigma=h*rt((1-I(c))/(1+I(c)));
       I M=rt(2*C),z=2*m/(M*(1+sigma));
       if(z.l<=0)return;
       I v(z.l); v=v/(1+::g(v));
       I v2=sq(v),sum=I(1)/11;
       for(int i=9;i>=1;i-=2)sum=I(1)/i-v2*sum;
       I price=M*(2*v*sum)-m-alpha*Delta;
       if(price.l>0){assert(n<12);tab[n++]={c,price.l,d,G+Delta};}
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
    double s=(A.y-P.w).l;
    if(s<=.001||s>=A.l.l)return;
    for(int i=0;i<n;i++){
       auto b=tab[i]; double f=b.price;
       if(f<=P.loss)continue;
       I u=(A.a+A.t)*s-A.a*f;
       if(u.l<=1.e-7)continue;
       I Y=((A.r-A.y)*s+A.y*f+A.F/(4*u)-A.J/2)/A.H;
       if((b.top-(1+I(b.c))*s+I(b.c)*f+b.d*Y).h<=0){
           P.s=s;P.loss=f;
           P.w=max(0.,(I(w)-I(f)/2).h);
       }
    }
 }
};
