// P and B locations.
#include "arith.hpp"
#if !defined(LIMIT) || LIMIT!=784000
#error missing_or_wrong_threshold
#endif
#ifndef LIMIT
#define LIMIT 7820
#endif

// Bounded direct-mapped caches. Every hit requires exact integer key equality.
template<I(*Function)(I)> I saved(I x){
    struct Record {I key,value;bool valid;};
    static Record table[4096];
    unsigned long long j=(static_cast<unsigned long long>(x)*0x9e3779b97f4a7c15ULL)>>52;
    auto& row=table[j];
    if(!row.valid||row.key!=x)row={x,Function(x),true};
    return row.value;
}
template<I(*Function)(I,I)> I saved(I x,I y){
    struct Record {I key,key2,value;bool valid;};
    static Record table[4096];
    unsigned long long j=(static_cast<unsigned long long>(x)*0x9e3779b97f4a7c15ULL+static_cast<unsigned long long>(y)*0x1715609f7c746c69ULL)>>52;
    auto& row=table[j];
    if(!row.valid||row.key!=x||row.key2!=y)row={x,y,Function(x,y),true};
    return row.value;
}
#define co(x) saved<co>(x)
#define Co(x) saved<Co>(x)
#define sn(x) saved<sn>(x)
#define Sn(x) saved<Sn>(x)
#define E(x) saved<E>(x)
#define eup(x) saved<eup>(x)
#define il(x) saved<il>(x)
#define iu(x) saved<iu>(x)
#define G(x) saved<G>(x)
#define at(x,y) saved<at>(x,y)
#define AT(x,y) saved<AT>(x,y)
#define radial(x,y) saved<radial>(x,y)

constexpr I A=(I(LIMIT)*N+99999)/100000, B=(A+1)/2;
I Wmul(I v,I a,I b){return ml(v,v>=0?a:b);}
I wMul(I v,I a,I b){return mu(v,v>=0?b:a);}
I lowerD(I x,I y,I a,I b,I c){
    I d=max({x-b,a-y,0LL});
    return rl(max(0LL,sl(d)+2*ml(ml(x,a),N-c)));
}
I upperD(I x,I y,I a,I b,I c){
    I r=0;
    for(I f:{x,y})for(I g:{a,b})r=max(r,su(f)+su(g)-2*Wmul(c,ml(f,g),mu(f,g)));
    return ru(r);
}
I phi(I i,I h){
    if(Z(h)*h>Z(N)*N+Z(i)*i)return pl-iu(U(i,h));
    I x=max(-N,min(N,L(sl(h)+N-su(i),2*h)));
    return pl/2+(x>=0?il(x):-iu(-x));
}
I C(I h){
    if(Z(h)*h<=Z(2*N)*N)return max(0LL,il(h/2)-up(pu,6));
    return pl/3-iu(U(N,h));
}
I extra(I y){
    I t=G(y);
    if(y>=2*N)return 2*N-y;
    if(t>=up(pu,2))return t;
    I ans=4*N,a=N;
    for(I v:{1500,1750,2000,2500,2700}){
       I b=u(v);
       ans=min(ans,max(N+a-y-eup(a),t+radial(b,t)-eup(b)));
       a=l(v);
    }
    return ans;
}
I Ftail(I t){return max(0LL,t)+sn(max(0LL,min(pl/2,t)));}
I pshort(I g,I a,I b){
    if(a<=0||a>b||b>=N||g<=0)return 0;
    auto sharp=[](I g,I a,I b)->I{
        if(g<=0||a<Co(g))return 0;
        I c=Co(g);
        I x=min(max(a,N+co(g)),b),y=min(max(a,N+c),b);
        I rad=rl(max(0LL,N+sl(x)-2*wMul(c,x,y)));
        return pl-AT(mu(y,Sn(g)),N-mu(y,c))+E(max(N,rad));
    };
    I best=sharp(g,a,b);
    for(I k:{80,140,190,240}){
        I d=l(k),h=iu(b)+d;
        if(h>=pl/2||b+d>=N)continue;
        I diff=AT(mu(d,Sn(h)),a+ml(d,co(h)));
        best=max(best,d+sharp(g-diff,a,b+d));
    }
    return best;
}
I cutfirst(I th,I t,I d,I cap){
    th=max(0LL,min(th,pl));
    if(cap<0)return 0;
    I w=2*rl(2*t),low=G(d);
    if(low>cap)return low;
    if(d<2*N&&cap>2*N-d){
        I zz=L(sl(2*N-d),su(cap));
        w=L(w,ru(N-zz));
    }
    I apex=ml(w,sn(th/2));
    auto use=[&](I r){return r+Ftail(th-2*iu(min(N,U(r,w))));};
    I c=min(rl(3*N),low),chi=c-iu(up(c,2));
    I val=th+chi+sn(min(pl/2,max(0LL,th-cap+chi)));
    return max(val,min(cap>=apex?max(low,apex):use(cap),use(low)));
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

template<I(*Function)(I,I,I)> I saved3(I x,I y,I z){
    struct Record {I key,key2,key3,value;bool valid;};
    static Record table[4096];
    unsigned long long j=(static_cast<unsigned long long>(x)*0x9e3779b97f4a7c15ULL+static_cast<unsigned long long>(y)*0x1715609f7c746c69ULL+static_cast<unsigned long long>(z)*0x3c6ef372fe94f82bULL)>>52;
    auto& row=table[j];
    if(!row.valid||row.key!=x||row.key2!=y||row.key3!=z)row={x,y,z,Function(x,y,z),true};
    return row.value;
}
#define extra(x) saved<extra>(x)
#define Ftail(x) saved<Ftail>(x)
#define gs(x) saved<gs>(x)
#define C(x) saved<C>(x)
#define phi(x,y) saved<phi>(x,y)
#define pshort(x,y,z) saved3<pshort>(x,y,z)

I fullrad(I i,I j,I ang){
    return ang+radial(i,ang)+radial(j,ang-up(pu,2)+il(L(N,i)));
}
I acosLower(I x){
    x=min(N,max(-N,x));
    return pl/2+(x<0?il(-x):-iu(x));
}
I zplus(I z,I g){
    if(g<=0||z<=0||z<2*Co(g))return 0;
    I c=Co(g),y=rl(max(N,N+sl(z)-2*mu(z,c)));
    return z+pl-AT(mu(z,Sn(g)),N-mu(z,c))+E(y);
}
int stage;
bool omitB(I bsup,I a,I t,I d,I x,I y,I p,I q,I psi,I beta,I a0,I mdc,I b2,I l2,I cap,I eta){
    auto miss=[](int j){stage=j;return false;};
    if(q>=pl/2||eta>=pl/2||q+2*eta>=pl)return miss(1);
    I T=max(N,d+cap-N),ga=G(T);
    if(a0+l2+pl+ga<=A)return miss(2);
    if(a0+mdc+x+pl+ga<=A)return miss(3);
    I am=rl(N+sl(a)+2*ml(a,co(q)));
    if(pl-up(q,2)+min(0LL,cap-2*eta)+E(am)+mdc+b2<=A)return miss(4);
    I bn=rl(N+sl(a)+2*ml(a,co(eta)));
    if(a0+l2+ga+max(bn,pl-eta+E(a))<=A)return miss(5);
    I alpha=min(beta,pl/2),p0=min(pl/2+N,alpha+ml(bsup,sn(alpha)))+E(bsup);
    I nn=T;
    if(cap<pl/2 && nn<ml(t,co(eta)) && mu(d,Sn(eta))<N)
        nn=min(nn,d-rl(N-su(mu(d,Sn(eta)))));
    if(nn<N)return true;
    I iota=min(eta,iu(min(N,U(mu(nn,Sn(eta)),bn))));
    I nc=lowerD(bn,20*N,x,y,Co(max(0LL,p-iota)));
    ga=max(ga,nc+Ftail(psi-eta)-pu);

    I tau=pl-q-iota-up(pu,2)+il(L(N,bn));
    if(tau>0){
        I high=ml(bsup,sn(min(pl/2,alpha+tau)));
        I low=ml(bsup,sn(alpha))+radial(max(N,L(bsup,max(u(250),Co(alpha)))),tau);
        p0=max(p0,min(pl/2+N,alpha+min(high,low))+E(bsup));
    }
    if(p0+mdc+x+max(ga+pl-q-iota,Ftail(psi-eta)+radial(bn,p-iota))+radial(bn,pl-q-iota)<=A)return miss(6);
    return true;
}
I flipbound(I a,I t,I delta){
    if(delta<l(1120))return 0;
    I d=delta-up(N,3);
    return min(delta,3*pl/4)+(pl-2*N)/3+radial(a,d)+radial(a+t,d);
}
I jointX(I t,I ph,I ps){
    if(t<l(1250))return 0;
    I w=l(240),arc=iu(U(w,t)),ac=min(ph,ps)-arc;
    if(ac<0)return 0;
    I radius=t-su(Sn(w));
    return ph+ps+2*w-2*arc+2*radial(radius,ac);
}
I viaZ(I t,I d,I rz,I ang,I cap){
    if(cap<0)return 10*N;
    I floor=G(d);
    for(int k=0;k<6;k++){
        if(cap<G(d))return 10*N;
        I eta=2*iu(min(N,U(cap,2*rl(2*t))));
        if(cap<t)eta=min(eta,iu(U(cap,t)));
        I zn=lowerD(N,max(N,d+cap-N),rz,10*N,Co(max(0LL,ang-eta)));
        I h=E(max(N,zn));
        if(floor>=G(d)+h)break;
        cap-=G(d)+h-floor;floor=G(d)+h;
    }
    return floor;
}
I phiA(I a,I h,I t){
    I d=h-ml(a,co(t));
    if(h>=mu(a,min(N,Co(t))))return t+at(ml(a,sn(t)),d);
    return pl-iu(min(N,U(h,a)));
}
I hfun(I ang){
    I t=min(ang,pl/4);
    return t+E(2*co(t));
}

#define fullrad(x,y,z) saved3<fullrad>(x,y,z)
#define flipbound(x,y,z) saved3<flipbound>(x,y,z)
#define jointX(x,y,z) saved3<jointX>(x,y,z)
#define phiA(x,y,z) saved3<phiA>(x,y,z)
#define hfun(x) saved<hfun>(x)
I wlow,whigh;
template<bool inside>bool pb(const Box& box){
    static I ncount=0;
    if(++ncount%50000==0){std::printf("visited %lld at stage %d\n",ncount,stage);std::fflush(stdout);}
    auto [a,b]=box[0];auto [t,d]=box[1];auto [x,y]=box[2];auto [p,q]=box[3];
    I c=co(q),ca=Co(p);
    I Y=upperD(x,y,a,b,c);
    if(Y<N)return true;
    I D=a+t,l2=D-y;
    if(y<2*N){
        I tau=phi(y,a);
        l2=max(l2,tau+radial(t,tau));
    }
    l2=max({l2,lowerD(x,y,D,b+d,ca),p});
    if(a>wMul(ca,x,y)){
        I ps=pl-AT(mu(y,q>=pl/2?N:Sn(q)),a-wMul(ca,x,y));
        l2=max(l2,ps+radial(t,ps));
    }
    I ym=max(N,lowerD(x,y,a,b,ca));
    I trans0=ml(a,min(sn(p),sn(q)));
    I psi=p+at(trans0,y-Wmul(c,a,b)),et=E(t);
    if(!inside)psi=max(psi,phiA(a,y,p));
    l2=max({l2,fullrad(t,ym,psi),fullrad(ym,t,psi)});
    l2=max(l2,p+ml(a,sn(min(p,pl/2)))+radial(t,p));
    I b2=max(l(3090)+C(a)+et,l2+x+2*E(x));
    I beta=0,a0=0,l1=0,w=max(N,a-N);
    if(inside){
        l1=pl/2+max(gs(d),a>=2*N?et:min(et,E(a)));
        if(l1+l(920)+b2>A)return true;
        beta=max({0LL,(Z(a)*a<=2*Z(N)*N?pl/2+il(a/2):pl-iu(U(N,a)))-q,pl-q+dn(l(920)+et+b2-A,2)});
        if(beta>pu)return true;
        a0=max(N,min(N+pl/2,max(l(920),hfun(beta))+beta));
        if(beta>=up(pu,2)){
            I hh=ml(w,-Co(beta));
            I angle=at(w-Co(beta),Sn(beta));
            a0=max({a0,pl/2+angle+E(rl(N+sl(w)+2*hh))+E(w),pl/2+N+min(N/2,-Co(beta))});
            if(a0>B)return true;
            if(a>=2*N||pl/2+at(a,N)+E(rl(N+sl(a)))+E(a)>B)
                if(l(920)+pl/2+et+b2>A)return true;
        }
    }else{
        if(l(y<=l(1350)?2910:2900)+C(a)+et+b2>A)return true;
        a0=max(N,min(N+pl/2,l(1840)+N+pl-q+b2-A));
        for(I t0=0;t0<=2650;t0+=25){
            I angle=l(t0),delta=max(0LL,pl-q-angle);
            if(l(920)+delta+ml(a,sn(min(pl/2,delta)))+radial(t,delta)+b2<=A)break;
            beta=angle;a0=max(a0,min(max(l(920),hfun(angle))+angle,N+pl/2));
            if(angle>=up(pu,2))a0=max(a0,pl/2+N+min(N/2,-Co(angle)));
        }
    }
    I g1=gs(b),g2=gs(d);
    if(a0+g1+g2+E(x)+l2>A)return true;
    I f=inside?l(920)+l1:l(2900)+C(a)+et;
    I dc=wMul(ca,a,b),chord=rl(sl(max(0LL,x+N-dc))+sl(trans0));
    I extraP=g1+max(chord,x+N-b)-eup(y);
    bool fail=!inside&&f+b2+extraP<=A;
    I dz=(x>=dc?pl/2:N)-dc,tdim=pl/2-iu(min(N,max(0LL,dc-x)));
    I mdc=max({chord-y,dz,tdim+radial(ym,tdim)-y});
    if(x>=dc){
        I trans=mu(b,q<pl/2?Sn(q):N);
        if(trans>0)mdc=max(mdc,pl/2+at(x-dc,trans)+E(ym)-y);
    }
    if(!fail&&a0+mdc+g2+b2>A)return true;

    if(!inside){
        if(!fail&&A-mdc-b2-g2<pl/2+N){
            I bh=min(pl/2,A-mdc-b2-g2-l(920));
            for(int i=0;i<6;i++){
                if(bh<beta)return true;
                I delta=max(0LL,pl-q-bh);
                I n=max({l(920),co(bh),hfun(beta)});
                I leg=delta+ml(a,sn(min(pl/2,delta)))+radial(t,delta);
                if(n+leg+b2>A)return true;
                I cap=A-mdc-b2-n,leg2=max(leg+radial(a,delta),flipbound(a,t,delta));
                if(leg2-q>cap)return true;
                bh=min(bh,cap-max(g2,leg2+delta-pu));
            }
            if(bh<beta)return true;
        }
        auto one=[&](I i,I j){
            I lo=l(i),hi=u(j);
            if(lo>=u(1825)&&beta>=up(pu,2))return true;
            I tau=phi(hi,a),ell=max(tau+radial(t,tau),a+t-hi);
            I f1=max(l(920),lo-u(325))+E(lo)+max(ell,jointX(t,tau,psi)-b2+x+2*E(x));
            I g=max(g2,N+ell-pu);
            if(f1+b2>A)return true;
            if(!fail&&a0+mdc+b2+ell>A){
                ell=max(ell,cutfirst(tau,t,d,A-a0-mdc-b2));
                f1=max(f1,l(920)+E(lo)+ell);
                g=max({g2,N+ell-pu,viaZ(t,d,N,tau,A-a0-mdc-b2)});
                if(f1+b2>A)return true;
            }
            if(!fail&&a0+mdc+g+b2>A)return true;
            if(fail&&f1+b2+extraP<=A){
                if(beta>=up(pu,2)&&pl/2+at(lo-Co(beta),Sn(beta))+E(rl(N+sl(lo)-2*mu(lo,Co(beta))))+E(lo)>B)return true;
                stage=11;return false;
            }
            if(lo<u(1825)){
                I obt=max(a0,pl/2+at(lo,N)+E(rl(N+sl(lo)))+E(lo));
                if(obt+mdc+g+b2<=A){stage=12;return false;}
            }
            if(beta>up(pu,2))return true;
            I n=max({l(920),hfun(beta)+ml(l(860),lo-N),L(sl(lo),ru(N+su(lo))),beta>=up(pu,4)||ml(lo,sn(beta))>=Co(beta)?lo:0LL});
            if(l(2980)+C(a)+et+b2>A||n+E(lo)+ell+b2>A||max(a0,n+E(lo)+beta)+mdc+g+b2>A)return true;
            I bh=A-n-E(lo)-mdc-b2-g;
            tau=max(0LL,pl-q-bh);
            ell=max(ell,tau+ml(a,sn(min(tau,pl/2)))+radial(t,tau));
            I rz=max(N,lowerD(a,b,lo,hi,Co(tau)));
            I az=max({phi(hi,a),phiA(a,hi,tau),acosLower(U(max(0LL,su(hi)-sl(a)),2*ml(a,rz))-L(rz,2*b))});
            ell=max({ell,fullrad(t,rz,az),fullrad(rz,t,az)});
            if(n+E(lo)+jointX(t,az,psi)+x+2*E(x)>A)return true;
            if(n+E(lo)+beta+mdc+b2+ell>A)ell=max(ell,cutfirst(max(tau,az),t,d,A-n-E(lo)-beta-mdc-b2));
            for(int k=0;k<6;k++){
                if(bh<beta)return true;
                n=max(n,ml(lo,co(min(pl/2,bh))));
                I delta=max(0LL,pl-q-bh);
                ell=max(ell,delta+ml(a,sn(min(delta,pl/2)))+radial(t,delta));
                g=max({g,delta+radial(a,delta)+ell-pu,delta+flipbound(a,t,delta)-pu});
                bh=min(bh,A-n-E(lo)-mdc-b2-g);
            }
            if(bh<beta||n+E(lo)+radial(lo,pl/2-bh)+ell+b2>A)return true;
            I stride=j-i>10?25:5;
            for(I r=(beta*1000/N/stride)*stride;r<1571&&l(r)<=bh;r+=stride){
                I a1=max(beta,l(r)),b1=min({bh,u(r+stride),up(pu,2)});
                if(a1>b1)continue;
                I theta=max(0LL,pl-q-b1);
                I zz=max(N,lowerD(a,b,lo,hi,Co(theta)));
                I ang=max({phi(hi,a),phiA(a,hi,theta),acosLower(U(max(0LL,su(hi)-sl(a)),2*ml(a,zz))-L(zz,2*b))});
                I n1=max({n,ml(lo,co(min(pl/2,b1))),hfun(a1)+ml(l(860),lo-N),ml(lo,sn(a1))>=Co(a1)?lo:0LL});
                I cap=A-n1-E(lo)-a1-mdc-b2;
                if(cap<g2)continue;
                I nnew=max({ell,fullrad(t,zz,ang),fullrad(zz,t,ang),
                          theta+ml(a,sn(min(pl/2,theta)))+radial(t,theta)});
                if(n1+E(lo)+radial(lo,pl/2-b1)+nnew+b2>A)continue;
                if(cap<theta+max(radial(a,theta)+nnew,flipbound(a,t,theta))-pu)continue;
                if(nnew>cap){
                    if(viaZ(t,d,zz,ang,cap)>cap)continue;
                    nnew=max(nnew,cutfirst(ang,t,d,cap));
                }
                if(n1+E(lo)+radial(lo,pl/2-b1)+jointX(t,ang,psi)+x+2*E(x)>A)continue;
                if(cap<theta+max(radial(a,theta)+nnew,flipbound(a,t,theta))-pu)continue;
                if(n1+E(lo)+radial(lo,pl/2-b1)+nnew+b2<=A){stage=13;return false;}
            }
            return true;
        };
        for(I j=1000;j<2400;j+=25)if(!one(j,j+25))for(I k=j;k<j+25;k+=5)if(!one(k,k+5)){wlow=k;whigh=k+5;return false;}
        return true;
    }

    auto hitpsi=[&](I a1,I dl){
        if(dl<0||dl>=t)return false;
        I ps=psi-iu(U(dl,t));
        return ps>=up(pu,2)&&pl+G(max(N,d+dl-N))>=ps+N&&a1+mdc+x+2*E(x)+ps+N>A;
    };
    if(hitpsi(a0,A-a0-mdc-b2))return true;
    auto test=[&](I i,I j){
        I lo=max(w,l(i)),hi=u(j);if(lo>hi)return true;
        I fs=lo>=u(1825)?max(l(920),L(sl(lo),ru(N+su(lo)))):l(920);
        if(pl/2+N+l(500)+mdc+g2+b2>A&&beta>=up(pu,4))fs=max(fs,N-E(lo));
        I m0=pl/2+max(N,at(lo,N)+E(rl(N+sl(lo)))+E(lo));
        I dl=A-m0-mdc-b2;
        bool acute=(dl<g2||hitpsi(m0,dl));
        if(acute){
            if(beta>=up(pu,2))return true;
            if(beta>=up(pu,4)||ml(lo,sn(beta))>=Co(beta))fs=max(fs,lo);
            fs=max(fs,L(sl(lo),ru(N+su(lo))));
        }
        if(beta>=up(pu,2)&&pl/2+at(lo-Co(beta),Sn(beta))+E(rl(N+sl(lo)-2*mu(lo,Co(beta))))+E(lo)>B)return true;
        I cap=A-b2-E(lo)-fs;
        if(cap<pl/2+g2)return true;
        I rz=sn(min(pl/2,max(0LL,pl+g2-cap)));
        I az=0;
        if(hi<=a)az=pl-iu(U(hi,a));
        else if(rz>0)az=acosLower(U(max(0LL,su(hi)-sl(a)-sl(rz)),2*ml(a,rz)));
        if(su(hi)<=sl(a)+sl(rz)){
            if(rz>0&&su(b)<=sl(lo)+sl(rz))az=max(az,acosLower(U(su(hi)-sl(a)-sl(rz),2*mu(b,rz))));
            az=max(az,acosLower(U(su(hi)-sl(a)-sl(rz),2*b)));
        }
        if(cutfirst(az,t,d,A-a0-mdc-b2)>cap)return true;
        if(hi<=a+N&&pl-iu(U(hi,a+N))>cap)return true;
        if(az+et>cap)return true;
        for(bool obt:{true,false}){
            if(obt&&(acute||lo>=u(1825)))continue;
            if(!obt&&beta>up(pu,2))continue;
            I a1,f0,n=0;
            if(obt){
                a1=max(a0,m0);
                f0=max(l(920)+ml(l(400),min(lo-N,l(300))),lo-u(325))+E(lo);
                if(pl/2+N+l(500)+mdc+g2+b2>A)f0=max(f0,N);
            }else{
                n=max({l(920),hfun(beta)+ml(l(860),lo-N),L(sl(lo),ru(N+su(lo))),beta>=up(pu,4)||ml(lo,sn(beta))>=Co(beta)?lo:0LL});
                a1=max(a0,n+E(lo)+beta);f0=n+E(lo);
            }
            I dl=A-a1-mdc-b2;
            if(dl<g2)continue;
            I bound=A-b2-f0,rmin=rz,ang=az;
            if(min(bound,cap)<pl/2+g2)continue;
            I minimum=0;
            for(int k=0;k<80;k++){
                I eta=2*iu(min(N,U(dl,2*rl(2*t))));
                if(dl<t)eta=min(eta,iu(U(dl,t)));
                if(omitB(lo,a,t,d,x,y,p,q,psi,beta,a1,mdc,b2,l2,dl,eta))break;
                I wc=min(pl,Ftail(psi-eta)),amax=A-mdc-max(b2+g2,x+2*E(x)+wc)-minimum;
                bound=min(bound,A-f0-x-2*E(x)-wc+dl);
                if(amax<a1)break;
                I bh;
                if(obt){
                    if(amax>=pl/2+l(1500))bh=pu;
                    else{
                        bh=up(pu,2)+iu(min(N,U(amax-pl/2-N,lo)));
                        bound=min(bound,A-b2-N);
                    }
                }else{
                    bh=min(up(pu,2),amax-n-E(lo));
                    bound=min(bound,A-b2-n-E(lo)-radial(lo,pl/2-bh));
                }
                if(bh<beta||bound<pl/2+g2)break;
                I tau=max(0LL,pl-q-bh);
                rmin=max({rmin,sn(min(pl/2,max(0LL,pl+g2-bound))),lowerD(a,b,lo,hi,Co(tau))});
                if(rmin>N)break;
                if(rmin>0)ang=max(ang,acosLower(U(max(0LL,su(hi)-sl(a)),2*ml(a,rmin))-L(rmin,2*b)));
                if(ang+et>bound||cutfirst(ang,t,d,dl)>bound||jointX(t,ang,psi)+f0+x+2*E(x)>A)break;
                if(a1+mdc+b2+2*tau+radial(a+t,tau)-pu>A)break;
                I gain=Ftail(ang-eta);
                if(lo<=u(1500)&&rmin>0&&ang-eta>=l(1100)){
                    I bottom=rmin,joint=4*N;
                    for(I point:{450,550,650,750,850,950,1000}){
                        I top=u(point);if(bottom>top)continue;
                        I a0s=max(ang,acosLower(U(max(0LL,su(hi)-sl(a)),2*ml(a,bottom))-L(bottom,2*b)));
                        joint=min(joint,max(Ftail(a0s-eta),pshort(a0s-eta,bottom,top)));
                        bottom=top;
                    }
                    gain=max(gain,joint);
                }
                I zn=lowerD(N,max(N,d+dl-N),rmin,N,Co(max(0LL,ang-eta)));
                minimum=max({minimum,E(max(N,zn)),rmin+gain-pu,zplus(rmin,ang-eta)-pu});
                I decrease=min({dl,bound-gain,A-b2-a1-mdc-minimum});
                if(decrease<G(d))break;
                if(decrease>=dl||k==79)return false;
                dl=decrease;
            }
        }
        return true;
    };
    auto visit=[&](auto&& self,I i,I j)->bool{
        if(test(i,j))return true;
        if(j-i<=1){wlow=i;whigh=j;return false;}
        I mid=(i+j)/2;
        return self(self,i,mid)&&self(self,mid,j);
    };
    return visit(visit,1000,2400);
}
template<bool inside>int run(){
    Box init={{{N,u(3800)},{N,u(3800)},{N,u(2700)},{0,pu}}};
    I count=0;
    bool ok=cover(init,pb<inside>,count,2000000,128);
    std::printf("PB %s %d %lld boxes %s",inside?"in":"out",LIMIT,count,ok?"PASS":"FAIL");
    if(!ok)std::printf(" stage %d W=[%lld,%lld]",stage,wlow,whigh);
    std::puts("");
    return !ok;
}
int main(int argc,char**argv){if(argc>1)return argv[1][0]=='i'?run<true>():run<false>();return run<false>()||run<true>();}

