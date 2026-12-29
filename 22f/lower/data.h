#pragma once
#include "interval.h"
// Working coordinates t, f, j, beta, v. Rational target L between 2 and 2.20.
inline int target=2010;
inline I lengthL(){assert(target>=2000&&target<=2200);return I(target)/1000;}
struct Box {
 I X[5];
 Box(){X[0]=I(0,1);X[1]=X[2]=I(-1,1);X[3]=I(-1,1);X[4]=I(0,.22);}
 void show()const{for(auto a:X)a.show();cout<<endl;}
 double width()const{double w=0;for(auto a:X)w=max(w,a.wid());return w;}
};
struct Tdata {
 I t,f,j,b,v,a,K,H,E,d,o,x,y,p,q,l,r,F,G,J,Jr,h;
 bool set(Box box){
    t=box.X[0];f=box.X[1];j=box.X[2];b=box.X[3];v=box.X[4];
    I L=lengthL(),T=(sq(L)-1)/(2*L),t0=(5-sq(L))/(2*L); t.meet(I(t0.l,T.h));if(t.empty())return false;
    I F0=(sq(L)+2*L*t-5)/4,J0=(sq(L)-2*L*t-1)/4;
    a=g(t);h=L-t;K=g(b);H=K+v;E=sq(b)+v*(2*K+v);
    if(E.l>min(F0.h,J0.h))return false;
    I C;
    for(int round=0;round<2;++round){
       d=(f+j)/(2*L);double db=((L-rt(3))/2).h;d.meet(I(-db,db));if(d.empty())return false;
       o=((L+t)*j-(L-t)*f)/(2*L*a);
       o.meet(I(-.375,.375));if(o.empty())return false;
       C=sq(d)-sq(o)-E;
       double tf=(F0+C).h,tj=(J0+C).h;
       f.meet({-tf,tf});j.meet({-tj,tj});
       if(f.empty()||j.empty())return false;
       if(round==0){
          I bound=mn(mn(F0,J0),mn(F0+sq(d)-sq(o)-mx(f,-f),J0+sq(d)-sq(o)-mx(j,-j)));
          if(E.l>bound.h)return false;
          double vb=((bound-sq(b))/(2*K+v)).h;
          v.meet({0,vb});if(v.empty())return false;
          double bb=rt(bound-v*(2*K+v)).h;
          b.meet({-bb,bb});if(b.empty())return false;
          K=g(b);H=K+v;E=sq(b)+v*(2*K+v);
       }
    }
    p=(L+t)/2+d;q=(L+t)/2-d;
    r=p-t;r.meet(h/2+d);
    l=h/2+d+b;
    F=F0+C+f;G=F0+C-f;J=J0+C+j;Jr=J0+C-j;
    for(I* A:{&F,&G,&J,&Jr}){A->l=max(0.,A->l);if(A->empty())return false;}
    x=a/2+o;y=a/2-o;
    I lm=h/2-d-b;
    x.meet({.125,min({T.h,rt(sq(lm)-sq(v)).h,rt(sq(p)-sq(H)).h,rt(sq(h/2-d)-E).h})});
    y.meet({.125,min({T.h,rt(sq(l)-sq(v)).h,rt(sq(q)-sq(H)).h,rt(sq(r)-E).h})});
    x.meet(a-y);y.meet(a-x);if(x.empty()||y.empty())return false;
    l.l=max(l.l,len(y,v).l);lm.l=max(lm.l,len(x,v).l);
    if(l.empty()||lm.empty())return false;
    l.meet(h-lm);if(l.empty())return false;
    b.meet(l-r);b.meet(h/2-d-lm);if(b.empty())return false;
    lm.meet(h-l);lm.meet(h/2-d-b);if(lm.empty())return false;
    K=g(b);H=K+v;
    return true;
 }
 Tdata flip()const{
    Tdata R=*this;
    R.f=-f;R.j=-j;R.b=-b;R.d=-d;R.o=-o;
    R.x=y;R.y=x;R.p=q;R.q=p;R.r=h/2-d;
    R.l=isect(h-l,h/2-d-b);R.l.l=max(R.l.l,len(x,v).l);
    R.F=G;R.G=F;R.J=Jr;R.Jr=J;
    return R;
 }
 // Upper bound on height on BD
 double zcap()const{
    return min((v+(J/2+pos(b)*(l-v))/(K+mx(b,-b))).h,((rt(sq(l)-sq(y))+v)/2).h);
 }
 // Upper bound on c=2Z-v
 double ccap()const{
    return min((v+(J+2*pos(b)*(l-v))/(K+mx(b,-b))).h,rt(sq(l)-sq(y)).h);
 }
 // Upper on variation excess sqrt(l^2-c^2)+k c-l, increasing in l
 double price(double k,double c)const{
    I L(l.h),U=mn(c,k*L/g(I(k)));
    return (rt(sq(L)-sq(U))+k*U-L).h;
 }
 double arc(double m)const{
    return rt(sq(m*H-y)+(1+sq(I(m)))*G).h;
 }
 double diag(double m)const{
    return rt(sq(m*H-y)+(1+sq(I(m)))*J).h;
 }
 // lower bound on right threshold
 double support(double m,I excess)const{
    return ((y+m*H-rt(sq(m*H-y)+(1+sq(I(m)))*excess))/2).l;
 }
};
inline double shortHeight(const Tdata&A){
   double z=A.zcap();
   if(A.b.h<=0&&A.J.l>1.e-6){
      I c=A.F/(4*(A.a+A.t)),u=A.J/2;
      z=min(z,(A.v+mx(c/A.y,u+A.b*(A.y-c/u))/A.K).h);
   }
   return z;
}
