// Test of (ZF6) alone, with the scalar tables checked by f780.py.
#include "arith.hpp"
#if !defined(LIMIT) || LIMIT!=784000
#error missing_or_wrong_threshold
#endif
#ifndef LIMIT
#define LIMIT 7822
#endif
constexpr I A=(I(LIMIT)*N+99999)/100000, B=(A+1)/2;
I kap;
I grid[513];
I Ecap(I v){
    need(0<=v&&v<kap);
    I lo=N,hi=2*N;
    for(int f=0;f<16;f++){I mid=(lo+hi)/2;if(E(mid)>v)hi=mid;else lo=mid;}
    return hi;
}
I inv(I v){
    I i=2*N,j=3*N;
    need(v<E(j));
    for(int f=0;f<7;f++){I t=(i+j)/2;if(E(t)>v)j=t;else i=t;}
    return j;
}
I gs(I x){
    if(x>l(1200))return G(x);
    I c=ru(max(0LL,N-sl(L(2*N,x)-x))),q=G(x);
    for(I v:{60,110,160,210,260}){
        I t=l(v);
        q=max(q,2*t+G(ru(su(x)+4*su(t)+4*mu(x,mu(c,t)+su(t)))));
    }
    return q;
}
I cap(I a,I b){
    I rt[][2]={{100,4990},{150,4980},{200,4960},{250,4940},{300,4910},{350,4880},
      {400,4850},{450,4820},{500,4780},{550,4710},{600,4700},{620,4700},{635,4700},{650,4700},{660,4650},{670,4650},{680,4650},{690,4650},
      {700,4650},{750,4600},{800,4450},{850,4390},{900,4330},{920,4300}};
    for(auto [k,v]:rt)if(b<=l(k))return min(B-a,((I(LIMIT)-100*v)*N+99999)/100000);
    return B-a;
}
I angle(I b,I r,I w){
   I d=r-ml(w,co(b));
   return d>=0?at(ml(w,sn(b)),d):pl/2+at(-d,mu(w,Sn(b)));
}
I qtable(I Q,I a,I b,I c){
    if(Q<=u(3650)||a<l(650)||b>pl/2)return 0;
    I large[][2]={{560,2990},{570,3005},{580,3020},{590,3035},{600,3050},{605,3058},
       {610,3065},{615,3073},{620,3082},{625,3090},{630,3100},{635,3107},{640,3115},
       {645,3122},{650,3130},{655,3137},{660,3145},{665,3152},{670,3160},{690,3180},
       {710,3200},{730,3220},{750,3250},{780,3280},{830,3320},{900,3390}};
    I small[][2]={{340,2320},{400,2500},{450,2630},{480,2710},{500,2760},{520,2810},{540,2860}};
    I res=0;
    for(auto [k,v]:large)if(c>=u(k))res=max(res,l(v));
    if(a>=l(930))for(auto [k,v]:small)if(c>=u(k))res=max(res,l(v));
    return res;
}
I charge(I c,I v,I V){
    I l0=max(0LL,N+c),s=sn(l(650));
    I j=ml(pl-2*N,L(s,2*s+Co(l(650))));
    I w=max(l(650),min(l(1230),dn(pl+N+j+2*v-V,2)));
    return l(990)+min({pl/2,w+2*E(rl(N+sl(l0))),l0+w+co(w)-up(pu,3)});
}
I lower(I x,I y,I c,I C,I s){
   return rl(sl(max({0LL,x-C,c-y}))+ml(2*ml(x,c),max(0LL,N-Co(min(pu,s)))));
}
I turn(I x,I y,I r,I w,I t,I T,I js,I s){
   if(js>pl/2)return 0;
   I ux=ml(w,co(js))+ml(r,max(0LL,co(T)));
   I a=pl/2-iu(U(N,x))+il(min(N,L(ux,y)));
   I dw=min(a/4,rl(sl(x)-N));
   I best=2*dw-Sn(up(a,2))+sn(a/2-2*dw);
   I f=il(min(N,L(ux,y))),ev=eup(y);
   for(I i=650;i<=1550;i+=25){
       I h=l(i),ang=h+f,del=ml(x,sn(h)),d=min(ang/4,del);
       best=max(best,2*d-Sn(up(ang,2))+sn(ang/2-2*d)+del-h-ev);
   }
   return max(0LL,best+min(ml(r,co(T))+T,ml(r,co(t))+t)-up(pu,2)-s);
}
I gainY(I g,I hi,I j,I loss){
   if(g<u(900)||hi>l(2250))return -10*N;
   I a=max(0LL,pl-j-max(up(pu,2)-g,hi-pl/2));
   if(j<pl/2&&co(j)>=max(0LL,loss))
      a=max(a,pl/2+il(max(0LL,min(N,co(j)-max(0LL,loss)))));
   a=min({a,l(2080),5*(g-up(pu,4)),5*(3*(pl/4)-hi)});
   return dn(2*a-4*Sn(up(a,2)),5);
}
I cone(I t,I T,I g,I hi,I j,I avail,I W){
   if(j>pl/2||t<l(400))return -10*N;
   I c=min(N,max(0LL,Co(t))),best=-10*N;
   for(I v=0;v<=320;v+=16){
      I x=max(0LL,pl/2-T+l(v)),X=max(0LL,up(pu,2)-t+u(v));
      if(X>g||hi-x>pl/2)continue;
      I d=min(avail,sn(x)),v0=co(j)-mu(c,max(0LL,Co(g)));
      if(v0<0)continue;
      I dot=mu(c,Sn(X))-ml(co(X),v0);
      I a=pl/2+(dot<0?il(-dot):-iu(dot));
      d=min(d,a/4);
      I z=2*d-Sn(up(a,2))+sn(a/2-2*d);
      I dw=min({a/4,avail,g}),loss=max(0LL,dw-x);
      z=max(z,2*dw-Sn(up(a,2))+sn(a/2-2*dw)-up(mu(loss,su(loss)),6)+radial(W,g-max(dw,X)));
      best=max(best,z-u(v)+2*ml(co(up(pu-2*t+u(v),2)),sn(l(v)/2)));
   }
   return best;
}
I shrink(I J,I x,I y,I s,I t,I v,I z,I H,I a,I h0,I Q,I q0,I C,I c,I jmin){
   if(h0<=-N||J<=0)return J;
   I low=0,hi=min(J,pu);
   for(int i=0;i<14;i++){
      I m=(low+hi)/2,e=Co(m);
      I rr=sl(x)+sl(v)-su(t)-2*mu(a>=0?mu(t,H):s,a)-2*mu(e>=0?mu(z,H):v,e);
      I hh=max(h0,L(rr,2*(rr>=0?y:x)));
      I gain=0,b0=0,a0=0;
      if(hh>=-N/2&&m<pl&&m>=l(300)){
         b0=2*sn(m/2);
         a0=hh>0?pl/2+il(min(N,L(hh,J))):max(0LL,pl/2-iu(min(N,U(-hh,b0))));
         I dw=min({a0/4,b0,N+hh});
         gain=max(gain,b0-m+2*dw-Sn(up(a0,2))+sn(a0/2-2*dw));
      }
      if(Q+q0+max(jmin,m+gain)+N+hh>A+up(pu,2)){hi=m;continue;}
      if(hh>=-N/2&&m<pl&&m>=l(720)&&c>0){
         I low0=min(c,pl/4),base=max(N,2*c+2*low0+co(2*low0));
         for(I v0:{350,420,480,520,560,620,680}){
            I a1=l(v0);
            if(q0>base+2*E(L(N,Sn(a1))))continue;
            I ca=co(a1),sa=sn(a1),x1=ml(b0,ca);
            if(hh<b0){
                I y1=rl(max(0LL,sl(b0)-su(hh)));
                x1=min(x1,ml(hh,hh>=0?ca:Co(a1))+ml(y1,sa));
            }
            I e1=max(0LL,min(pl-a1,a0+a1)-AT(mu(max(H,z)-N,Co(m/2)),b0));
            I d1=min({e1/4,sn(m/2),ca+x1});
            if(d1<=0)continue;
            gain=max(gain,ca+x1-N-hh-a1+sn(m/2)-up(m,2)+2*d1-Sn(up(e1,2))+sn(e1/2-2*d1));
         }
      }
      if(m>=l(500)&&J<=l(2070)&&hh>=-N/2&&c>0){
         I de=l(500),ux=C-hh;
         I dot=mu(max(ux,0LL),Co(m-de))-ml(c,co(de));
         if(dot<0){
            a0=pl/2+il(min(N,-dot));
            I dw=min(a0/4,sn(de));
            gain=max(gain,sn(de)-de+2*dw-Sn(up(a0,2))+sn(a0/2-2*dw));
         }
      }
      if(Q+q0+max(jmin,m+gain)+N+hh>A+up(pu,2))hi=m;
      else low=m;
   }
   return hi;
}
I cn(I h){
   return max(rl(max(0LL,2*N+2*h)),pl/2+(h>=0?h:ml(h,up(pu,2))));
}
int fault;
I edgegap(I j,I c){ // c >= cosine between zw and direction to a (on Q), or y (on P)
    I raw=gs(j)+E(j);
    if(c>N/2||j<N||j>2*N)return raw;
    I limit=4*N;
    for(I i=0;i<32;i++){
        I lo=N+((j-N)*i)/32,hi=N+up((j-N)*(i+1),32);
        I D=lo+N,z=mu(D,c),V=rl(sl(D)+N-2*z-su(max(0LL,z-N)));
        I cl=hi<=l(1050)?l(3000):hi<=l(1100)?l(2950):hi<=l(1300)?l(2700):hi<=l(1600)?l(2500):hi<=l(1700)?l(2400):pl/2+E(2*N);
        limit=min(limit,min(cl+E(lo),G(hi)+E(hi)+2*E(max(N,V/2))));
    }
    return max(raw,limit);
}
bool miss(int stage){fault=stage;return false;}
bool pre(const Box& box){
    auto [a,b]=box[0];auto [x,y]=box[1];auto [w,h]=box[2];auto [t,T]=box[3];
    I V=cap(a,b),c=co(b),C=Co(a);
    I r=rl(max(N,sl(x)+sl(w)-2*mu(C>=0?mu(y,h):ml(x,w),C)));
    I t1=ru(max(0LL,su(y)+su(h)-2*ml(c>=0?ml(x,w):mu(y,h),c)));
    if(t1<N)return true;
    I alpha=min(angle(a,y,w),angle(b,y,w)),g=a+alpha;
    I ex=E(x),base=alpha+ex,e=radial(w,g),er=E(r);
    if(base+er+E(w)>V)return true;
    if(b<=pl/2&&max(ml(w,c),ml(w,sn(a))>=Co(a)?w:0LL)+E(w)>V)return true;
    if(er+G(y)+ex>V+b)return true;
    I s=radial(r,pl/2-T);
    I f=max({e,kap-eup(h),radial(2*N,g),G(y)-alpha-b,G(h)-alpha-b-T});
    I d=V-base-N-s-f;
    if(d<0)return true;
    if(b>l(1500)||h>l(2250))return miss(1);
    I ht=t<=pl/4?t+E(max(N,2*co(t))):N;
    I angleCost=min(2*sn(t)-t,2*sn(T)-T);
    f=max(f,angleCost+e);
    for(int i=0;i<3;i++){
       d=V-base-N-s-f;
       if(d<0)return true;
       if(d>=kap)return miss(2);
       f=max(f,min(ht-eup(h),pl/2+G(Ecap(d))-T+e));
    }
    d=V-base-N-s-f;
    if(d<0)return true;
    if(d<=l(570)&&t>=up(pu,3)&&g+t>=up(pu,2)){
        d=min(d,up(V-base-2*N-s-radial(w,g+t-up(pu,2)),2));
        if(d<0)return true;
    }
    I H=N+d,J=Ecap(d);
    c=ml(w,co(b));C=mu(h,Co(a));
    I si=ml(w,sn(a)),la=pl-b+N+radial(w,pl/2-b),lb=pl-b+E(w);
    I q0=la+lb-pu;
    if(b<=l(1200)){
       I v=min(a,pl/4),s0=sn(v);
       q0=max(q0,pl+N-2*b+ml(pl-2*N,L(s0,2*s0+Co(v))));
    }
    I ew=min(pl/4,c);
    q0=max(q0,2*c+2*ew+co(2*ew));
    I radius=rl(sl(2*N+c)+sl(si)),q=max(0LL,min(pu,alpha+at(si,2*N+C))-T);
    I nd=rl(sl(max(0LL,radius-H))+ml(2*radius,max(0LL,N-Co(q))));
    I uppera=x<=C?up(pu,2):AT(mu(h,Sn(b)),x-C);
    I opt=Co(max({0LL,t-uppera,alpha-T})),hh=c-mu(opt>=0?H:N,opt);
    I ndp=hh>=-N?max(nd,pl/2+N+hh):nd;
    I p=g+N+s+f, j0=max(0LL,pl+edgegap(J,Co(t))-(pu+V+b-ex-(pl-T+N+s)));
    I bn=sn(min(j0,pl/2)),an2=su(t1)+su(H)+2*mu(mu(t1,H),Co(t)),hx=sl(x)+sl(bn)-an2;
    hh=max(hh,L(hx,2*(hx>=0?y:x)));
    if(hh>=-N)ndp=max(ndp,pl/2+N+hh);
    I Q=p+ex,limit=min(V+b,B);
    if(Q+q0>A)return true;
    I qe=Q>u(3650)?max({q0,qtable(Q,a,b,c),charge(c,ex,limit)}):q0;
    if(pl-T+G(J)+max(G(h),t+g+f)+ex<=limit)return miss(3);
    if(pl-T+N+s+G(J)+ex<=limit)return miss(4);
    if(max(p-T+H-N+G(H)+er,t+g+f+G(J)+G(N)-pu)+la<=A){
        hx=sl(x)+N-an2;
        I hq=max(hh,L(hx,2*(hx>=0?y:x)));
        if(p+cn(hq)-T+er<=limit){
           I ef=V-base-N-s+eup(h)-angleCost;
           if(ef<0)return true;
           I Tcap=ef<kap?Ecap(ef):(ef<E(3*N)?inv(ef):10*N);
           I barrier=mu(Tcap,max(0LL,Co(t)));
           if(barrier>N||la+pl/2+H+G(H)+G(J)+E(J)+g+e-barrier<=A+pu){
               if((barrier>N&&t<up(pu,3)&&(t<up(pu,4)||Tcap>3*N))||g+t<up(pu,2))return miss(5);

               I wtail=radial(w,g+t-up(pu,2));
               if(la+t+g+N+G(N)+G(J)+E(J)+wtail<=A+pu){
                   for(I k=0;k<16;k++){
                       I lo=N+d*k/16,hi=N+up(d*(k+1),16);
                       I xQ=sl(x)+N-su(t1)-su(hi)-2*mu(mu(t1,hi),Co(t));
                       I cQ=cn(max(hq,L(xQ,2*(xQ>=0?y:x))));
                       I short0=limit+T-er-cQ-g-s;
                       I eu=min({d+N-lo,short0-lo-f,dn(short0-2*lo-wtail,2)});
                       if(eu<0)continue;
                       I capU=Ecap(eu);
                       I F0=max(f,lo+wtail);
                       if(la+g+lo+s+F0-T+er+gs(hi)>A)continue;
                       if(la+t+g+lo+gs(hi)+edgegap(capU,min(0LL,-co(T)))+wtail>A+pu)continue;
                       return miss(6);
                   }
               }

           }
        }
    }
    if(Q+min(la+max(0LL,N+c-H),nd+lb)+G(H)<=A)return miss(7);
    if(hh>=-N&&qe+ex+N+s-T+edgegap(J,Co(t))+pl/2+N+hh>A)return true;
    if(q0+ex+N+s-T+edgegap(J,Co(t))+ndp>A)return true;
    if(alpha>=T&&hh>=-N){
        for(I tilt:{350,480,620}){
            I a1=l(tilt),sk=min(qe,q0+2*E(L(N,Sn(a1))));
            I plane=pl/2-a1+ml(N+hh,co(a1))+ml(si+sn(alpha-T),sn(a1));
            if(sk+ex+N+s-T+edgegap(J,Co(t))+plane>A)return true;
        }
    }
    I j1=A+pu-Q-q0-ndp;
    if(hh>=-N)j1=min(j1,A-Q-qe+up(pu,2)-N-hh);
    if(j1<j0)return true;
    if(hh>0){
       for(I w0:{100,200,300,350,400,450,500,550,600,650,700,750,800}){
          I dw=l(w0),c1=min(pu,2*(j1+dw)),c2=min(pl,2*(j1+dw));
          if(2*hh>Sn(2*dw)-min(sn(c1),sn(c2))+max(0LL,2*(j1+dw)-pl)){
             ndp=max(ndp,pl/2+N+hh+dw-up(Sn(2*dw),2));
             if(q0+ex+N+s-T+edgegap(J,Co(t))+ndp>A)return true;
             j1=A+pu-Q-q0-ndp;
             if(j1<j0)return true;
          }
       }
    }
    I ef=V-base-N-s+eup(h)-angleCost;
    if(ef<0)return true;
    I Tcap=ef<kap?Ecap(ef):10*N;
    if(t<l(400))return miss(8);
    I lo=N,hi=Tcap;
    for(int i=0;i<16;i++){
       I mid=(lo+hi)/2;
       if(lower(2*N,10*N,mid,hi,t)+E(mid)>ef+angleCost+T)hi=mid;
       else lo=mid;
    }
    Tcap=hi;
    I c0=min(N,max(0LL,Co(t))),avail=N-mu(Tcap,c0);
    if(mu(Tcap,max(0LL,Co(t)))>=l(1640))return miss(9);
    auto capPsi=[&](I ju,I hu,I hmin,I floor,I jl){
        return shrink(ju,x,y,r,t1,w,h,hu,Co(t),hmin,floor,qe,C,co(b),jl);
    };
    auto gain=[&](I js,I J0){
        I inc=-10*N;
        if(avail>=l(420))
            inc=gainY(g,b+uppera,js,mu(max(0LL,Co(g)),c0))+pl/2-T-mu(Tcap,c0);
        for(I tilt:{0,150,300,450,600,750}){
            I z0=l(tilt);
            if(tilt&&(g+j0<up(pu,2)||mu(J0,Sn(z0))>N))continue;
            I av=avail+sn(z0);
            if(av<=0)continue;
            inc=max(inc,cone(t,T,g,b+uppera,js,av,w)-(z0-sn(z0)));
        }
        return inc;
    };
    I js=capPsi(j1,H,hh,Q,j0);
    I inc=gain(js,J)+turn(x,y,r,w,t,T,js,s);
    I extra=up(V-base-N-s-N-inc,2);
    if(extra<0)return true;
    if(extra>=d)return miss(10);
    I J2=Ecap(extra), H2=N+extra, Q2=max(Q,g+2*N+s+inc+ex);
    I h2=hh, j2=j1, anew=0;
    for(int iter=0;iter<5;iter++){
      J2=Ecap(extra);
      if(q0+ex+N+s-T+edgegap(J2,Co(t))+ndp>A)return true;
      H2=N+extra;
      if(Q2>u(3650))qe=max({q0,qtable(Q2,a,b,c),charge(c,ex,limit)});
      j0=max(j0,edgegap(J2,Co(t))+pl-T+N+s-limit+ex);
      bn=sn(min(j0,pl/2));
      hx=sl(x)+sl(bn)-su(t1)-su(H2)-2*mu(mu(t1,H2),Co(t));
      h2=max({h2,L(hx,2*(hx>=0?y:x)),c-mu(opt>=0?H2:N,opt)});
      if(h2>=-N)j2=min(j2,A+up(pu,2)-Q2-qe-N-h2);
      if(j2<j0)return true;
      js=capPsi(j2,H2,h2,Q2,j0);
      anew=max(anew,turn(x,y,r,w,t,T,js,s));
      if(j2<j0+anew)return true;
      js=capPsi(j2,H2,h2,Q2,j0+anew);
      anew=max(anew,turn(x,y,r,w,t,T,js,s));
      I gnew=gain(js,J2);
      if(j2<j0+anew||anew+gnew>V-base-2*N-s)return true;
      I next_extra=up(V-base-2*N-s-(anew+gnew),2);
      if(next_extra<0)return true;
      Q2=max(Q2,g+2*N+s+anew+gnew+ex);
      if(next_extra>=extra)break;
      extra=next_extra;
    }
    if(y-x<4)std::printf("limits %.8f %.8f a %.8f y %.8f need %.8f\n",double(j0)/N,double(j2)/N,double(anew)/N,double(gain(js,J2))/N,double(V-base-2*N-s)/N);
    return miss(11);
}
int main(){
    static_assert(770000<=LIMIT&&LIMIT<=784000);
    for(int j=0;j<=512;j++)grid[j]=E(N+j*(N/512));
    kap=grid[512];
    Box rootbox={{{0,pu},{N,u(4100)},{N,u(2400)},{0,up(pu,2)}}};
    I count=0;
    bool ok=cover(rootbox,pre,count,3000000,4);
    std::printf("pre %d %lld boxes %s (%d)\n",LIMIT,count,ok?"PASS":"FAIL",ok?0:fault);
    return !ok;
}
