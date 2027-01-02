// Short contact with the connector Q, case Y < 1.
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

I capN(I t,I d,I eta,I dl){
    I old=d+dl-N;
    if(eta>=pl/2||dl>=pl/2||old>=ml(t,co(eta)))return old;
    I sq=su(mu(d,Sn(eta)));
    if(sq>=N)return old;
    return min(old,d-rl(N-sq));
}

I shift(I i,I iz,I hw,I hhw,I eta,I ncap,I dmax){
    I gap=G(u(hhw)),top=max(0LL,pu-2*il(min(N,l(hw)/2)));
    I bound=iz-eta-mu(eta,max(0LL,Co(max(0LL,gap-eta))));
    bound=max(bound,i-eta+sn(min(pl/2,max(0LL,gap-eta))));
    if(eta>=pl/2||dmax>=pl/2||hw>=1825||ncap<N)return bound;
    I pitch=mu(ncap,Sn(eta));
    if(pitch>=N)return bound;
    I arc=iu(pitch);
    if(gap-arc<dmax)return bound;
    I sinz=min(sn(gap-arc),sn(top)),v=max(0LL,co(eta));
    I win=eta-arc+ml(v,sinz);
    I slope=N>su(pitch)?U(Sn(eta),rl(N-su(pitch))):100*N;
    if(ml(v,sinz)>mu(slope,N+mu(ncap,max(0LL,Co(gap-arc)))))
        win=max(win,ml(v,min(sn(gap-eta),sn(top))));
    return max(bound,max(i,iz-Sn(min(up(pu,2),top)))+win);
}
I zturn(I i,I iz,I w,I h,I eta,I q,I b,I fv){
    if(eta>l(500)||G(h)-eta<up(pu,3)||mu(b,Sn(eta))>co(eta))return 0;
    I step=N-up(su(h),2);
    I r=N+ml(step,step>=0?co(eta):N)-Sn(eta);
    if(r<l(420))return 0;
    I a0=min(5*r,max(0LL,pl-q-eta));
    I a=min(2*(pl/3),a0);
    I bonus=dn(a0+a-4*Sn(up(a,2)),5);
    I Ghi=pu-2*il(w/2);
    I ff=max({fv,l(920)+E(w),i-Ghi,iz-Ghi-Sn(min(up(pu,2),Ghi))});
    return ff+min(pl,pl/2+r+bonus);
}
int stage=-1;
// Use the bound on the axial component of T at c, and a supporting plane towards m.
I cturn(I p,I q,I y,I eta,I room){
    if(p<=0||q+eta>pl/2||room<=0||su(y)>=2*N)return 0;
    I ca=L(2*N,y)-y, tr=ru(N-sl(ca));
    I r=Co(p),b=N-sn(p);
    I U0=mu(r,tr)+b;
    if(ml(sn(p),N)+N>=2*su(tr))U0=min(U0,mu(r,tr)+mu(b,ca));
    // cos(gamma)/norm >= tr since norm^2=2-2sin(gamma)
    I A=max(pl/4+dn(p-eta,2),pl/2-iu(min(N,up(U0+eta,2))));
    I best=0;
    for(I cut:{1000,900,800}){
         I d=min({room,p,ml(l(cut),A/2)});
         I cost=2*d-Sn(A)+sn(A-2*d)-up(mu(d,su(d)),6);
         best=max(best,cost-eup(y));
    }
    return best;
}
I misshw=-1,misshhw=-1;
bool omitQ(I a,I b,I t,I d,I x,I y,I p,I q,I w,I h,I eta,I dl,I f,I lc,I l2,I lim,I st,I fLZ,I psi,I yl,I yh,I budget,I ac){
    auto fail=[](int v){stage=v;return false;};
    if(q+eta>=pl/2||d+dl<2*N)return fail(1);
    I nn=d+dl-N,ga=G(nn),bn=rl(N+sl(a)+2*ml(a,co(eta)));
    I shift=iu(min(N,U(mu(max(N,capN(t,d,eta,dl)),Sn(eta)),bn)));
    I delta=min(eta,shift);
    I dn=ml(x+N,sn(max(0LL,p-delta)));
    I star=rl(sl(max(0LL,bn-y))+2*ml(ml(bn,x),N-Co(max(0LL,p-delta))));
    I hn=rl(N+sl(max(0LL,bn-ru(su(y)-N)))),hd=rl(N+sl(dn));
    I gain=E(max(N,min(star,hn)))+E(max(N,min(star,hd)));
    if(sl(bn)+N<su(y))gain=0;
    if(st+max(gain,dn+max(bn,pl-eta+E(a))-pu-eup(y))<=lim)return fail(2);
    if(A-f-x-2*E(x)-l2+dl>=pl+ga)return fail(3);
    I low=0,cap=A-f-x-2*E(x)-l2,high=pl/2;
    for(int k=0;k<9;k++){
        I b0=(low+high)/2,angle=max(0LL,pl-q-b0);
        if(angle+ml(a,sn(min(pl/2,angle)))+radial(t,angle)>cap)low=b0;
        else high=b0;
    }
    I p0=min(pl/2+N,low+ml(w,sn(low)))+E(w);
    if(p0+p+G(max(N,capN(t,d,eta,dl)))<=B)return fail(4);
    I vh=min(pl/4,low);
    I nlo=max({l(920),vh+E(2*co(vh))+ml(l(860),w-N),L(sl(w),ru(N+su(w))),ml(w,sn(low))>=Co(low)?w:0LL});
    I a0=max(p0,min(low+nlo+E(w),pl/2+at(w,N)+E(rl(N+sl(w)))+E(w)));
    I allowance=min(psi-eta,pl/2-iu(min(N,yh+u(240))));
    I gt=ga+(nn<=2*N?radial(nn,allowance):0);
    if(a0+2*E(x)+dn+gt+lc<=A){
        I ang=max(0LL,p-delta), hi=b+max(N,capN(t,d,eta,dl));
        I dc=hi>=mu(x,Co(ang))?ang+at(ml(x,sn(ang)),hi-ml(x,co(ang))):pl-iu(min(N,U(hi,x)));
        dn=max(dn,dc+radial(max(N,star),dc));
    }
    if(a0+2*E(x)+dn+gt+lc<=A){
        I top=A-2*E(x)-dn-gt-lc;
        if(top>=pl/2+N||eta>l(500)||G(h)-eta<up(pu,3)||mu(b,Sn(eta))>co(eta))return fail(5);
        I betaTop=min(up(pu,2),top-nlo-E(w));
        I dnz=max(0LL,pl-betaTop-q-delta);
        I sep=nlo+E(w)+2*E(x)+dn-q-delta+radial(bn,dnz)+radial(w,dnz-up(pu,2)+il(L(N,bn)))+Ftail(phi(h,a)-eta)+lc;
        if(betaTop>=low&&sep<=A){
            I hproj=ml(w,max(0LL,co(betaTop)));
            I chord=ru(max(0LL,su(h)+su(y)-2*ml(x,hproj)));
            I angle=max(0LL,pl-betaTop-q-eta);
            chord=min(chord,wMul(Co(angle),w,h)+wMul(Co(max(0LL,p-eta)),x,y));
            I fixed=ac+pl+2*N+2*ml(a,co(eta))-chord;
            I rm=N+ml(N-up(su(h),2),N)-Sn(eta);
            I levelc=wMul(Co(p),x,y)-a;
            I room=max(N-yh,N-mu(levelc,levelc<0?co(eta):N)-mu(y,Sn(eta)));
            if(room>0){
                I t0=min({5*room,5*p,pl/2+p-eta});
                I t1=min(2*(pl/3),t0);
                fixed+=max(cturn(p,q,y,eta,room),::dn(t0+t1-4*Sn(up(t1,2)),5)-eup(y));
            }
            if(rm<0||fixed<=budget)return fail(5);
        }
    }
    I aproj=pl-up(q,2)-2*eta+E(rl(N+sl(a)+2*ml(a,co(q))))+E(a);
    if(aproj+E(x)>B||aproj-up(pu,2)-min(y,u(1250))+l2+phi(h,a)+radial(t,phi(h,a))>budget)return true;
    if(sl(bn)+N<su(h)+2*mu(u(4100),max(0LL,min(y,u(1250))-ml(bn,co(q+eta)))))return fail(6);
    I zn=2*sn(max(0LL,G(h)-eta)/2);
    I h0=min({y,u(1250),h}),gain2=0,rad=N,rad2=N;
    for(int repeat=0;repeat<6;repeat++){
    I x0=0,old=h0;
    for(int k=0;k<9;k++){
        I center=(x0+h0)/2;
        I tilt=at(sl(w)+center,ru(max(0LL,su(h)-sl(center))));
        if(pl/2+tilt+E(rl(N+sl(w)+2*center))+E(w)+gain2+E(x)>B)h0=center;
        else x0=center;
    }
    I beta0=pl/2-iu(min(N,U(h0,w)));
    I kz=max(N,lowerD(a,b,w,h,Co(max(0LL,beta0-q))));
    I zc=min(N,U(max(0LL,su(h)-sl(a)),2*ml(a,kz))-L(kz,2*b));
    // If H <= W then (W^2 - H^2 - kz^2)/(2 H kz) decreases as H increases
    // at fixed kz only for kz^2 <= W^2 + H^2. Use interval endpoints instead.
    I numz=su(h)-sl(a)-sl(kz);
    if(numz>=0)zc=min(zc,U(numz,2*ml(a,kz)));
    I pg=max(G(h),pl/2+(zc>=0?-iu(zc):il(min(N,-zc))));
    I level=f+pg+l2+max(radial(t,pg)+radial(kz,pg-up(pu,2)+il(L(N,t))),
                              radial(kz,pg)+radial(t,pg-up(pu,2)+il(L(N,kz))));
    if(level>budget)return true;
    st=max(st,lim+level-budget);
    zn=max(zn,lowerD(N,nn,kz,10*N,Co(max(0LL,pg-eta))));
    I angl=max(0LL,beta0-q-delta);
    zn=max(zn,lowerD(bn,5*N,w,h,Co(angl)));
    rad=rl(N+sl(max(0LL,bn-ru(su(h)-N))));
    I hgap=ml(bn,co(q+delta))-h0;
    I num=sl(bn)+N-su(h)+2*ml(hgap,hgap<0?u(4100):N);
    I spare=0;
    if(num>0&&sl(a)>=N)spare=L(num,2*u(4100)+nn+u(3800)+h);
    I radial0=max(h0,ru(su(h)+2*h0)-N);
    spare=max(spare,min(hgap,rl(N+sl(bn)+2*ml(bn,co(q+delta)))-N-radial0));
    rad2=rl(N+sl(spare));

    gain2=E(max(N,min(zn,rad)))+E(max(N,min(zn,rad2)));
    if(st+gain2>lim)return true;
    if(aproj-up(pu,2)-h0+l2+phi(h,a)+radial(t,phi(h,a))>budget)return true;
    if(d+dl<=l(2600)&&aproj-up(pu,2)-h0+Ftail(phi(h,a)-eta)>lim)return true;
    I inclined=0,gainAngle=0;
    if(h0<w){
        for(I m0:{280,420,550,680,800}){
            I om=l(m0);
            I radius=rl(sl(w)-su(h0));
            I shift=min(ml(w,sn(om))-mu(y,N-co(om)),ml(radius,sn(om))-mu(y-h0,N-co(om)))-om;
            inclined=max(inclined,shift);
            I before=ml(radius,sn(om))+ml(max(0LL,x-h0),co(om));
            I z0=N-up(su(h),2);
            I after=N+ml(z0,z0>=0?co(eta):N)-Sn(eta);
            I t0=min(4*min(before,after),max(0LL,pl-q-eta-om));
            if(t0>0)gainAngle=max(gainAngle,shift+::dn(2*t0-4*Sn(up(t0,2)),4));
        }
        if(level+gain2+min(inclined,ac-f)>budget)return true;
    }
    // Sum the projections at n* from the two sides of w.
    if(eta<=l(500)&&mu(b,Sn(eta))<=co(eta)){
        I step=N-up(su(h),2);
        I r=N+ml(step,step>=0?co(eta):N)-Sn(eta);
        if(r>=0){
            I a0=min(5*r,max(0LL,pl-q-eta));
            I a1=min(2*(pl/3),a0);
            I bonus=::dn(a0+a1-4*Sn(up(a1,2)),5);
            I frame=pl/2+N+ml(a,co(eta)),start=max(fLZ,level-l2+G(d));
            I endroom;
            I levelc=wMul(Co(p),x,y)-a;
            endroom=max(N-yh,N-mu(levelc,levelc<0?co(eta):N)-mu(y,Sn(eta)));
            I turnc=0;
            if(endroom>0){
                I b0=min({5*endroom,5*p,pl/2+p-eta});
                I b1=min(2*(pl/3),b0);
                turnc=max(cturn(p,q,y,eta,endroom),::dn(b0+b1-4*Sn(up(b1,2)),5)-eup(y));
            }
            I len=min(r,max(0LL,x-h0));
            bonus=max(bonus,gainAngle);
            I c0=min(4*len,max(0LL,pl-q-eta)),c1=min(2*(pl/3),c0);
            bonus=max(bonus,::dn(c0+c1-4*Sn(up(c1,2)),4));
            for(I weight:{0,1000,500,750,250,875,625,375,125}){
                I tau=l(weight);
                I chord=su(mu(tau,h))+su(y);
                I cost=min(ml(tau,bonus)-ru(chord+2*mu(y,mu(tau,h0))),ml(tau,ac-f)-ru(chord));
                if(ml(N-tau,start)+ml(tau,f)+gain2+ml(N+tau,frame)+cost+turnc>budget)return true;
            }
        }
    }
    if(repeat&&old==h0)break;
    }
    // Offset at the common middle point. Use the cut with respect to c or z.
    if(h0<=ml(a,co(q))&&Co(psi)<=0&&h<2*N){
        for(I degree:{500,650,770,850}){
            I ct=l(degree),zt=ru(N-sl(ct));
            I cm=mu(Co(psi),max(0LL,co(eta)))+mu(ct,Sn(eta));
            I km=pl/2+(cm>0?-iu(min(N,cm)):il(min(N,-cm)));
            I need=max(Ftail(km),pshort(km,yl,yh));
            if(fLZ+gain2+need<=budget)continue;
            I cz=max(Sn(eta),max(0LL,Co(G(h)))+mu(zt,Sn(eta)));
            I z1=max(zn,rl(max(0LL,2*(N-cz))));
            I gain3=E(max(N,min(z1,rad)))+E(max(N,min(z1,rad2)));
            if(st+gain3>lim)return true;
        }
    }
    return fail(7);
}

I fknown(I hw,I hhw){
    bool full=hw<0;if(full)hw=-hw;
    I w=l(hw),h=u(hhw);
    I n=w;
    for(I v=0;!full&&v<800;v+=20){
        I a=min(pl/4,l(v)),b=u(v+20);
        I z=max(ml(w,co(b)),a+E(2*co(a))+ml(l(860),w-N));
        n=min(n,z);
    }
    n+=E(w);
    if(hw>=1825)return n;
    const bool bothBalls=hw>=1275&&hhw<=1550;
    const I step=bothBalls?1:5;
    for(I k=0;k<1250;k+=step){
        I x=l(k),y=u(k+step);
        if(x>h)break;
        I P=at(sl(w)+x,ru(max(0LL,su(h)-sl(x))))+E(rl(N+sl(w)+2*x))+E(w);
        if(P+pl/2>B)break;
        // Use (C2) as a separate bound in each surviving cell.
        if(bothBalls){
            I num=ml(sl(w)+x,rl(sl(w)+2*x))+rl(max(0LL,sl(w)-su(y)));
            P=max(P,il(L(x,h))+E(w)+L(num,N+su(h)+2*y));
        }
        n=min(n,P-y);
    }
    return n;
}
I fk(I a,I b){
    struct Rec{I x,y,f;};
    static Rec table[32768];
    unsigned long long j=(static_cast<unsigned long long>(a)*0x9e3779b97f4a7c15ULL+static_cast<unsigned long long>(b)*0x1715609f7c746c69ULL)>>49;
    for(int k=0;k<32768;k++){
        auto& r=table[j];
        if(!r.x)r={a,b,fknown(a,b)};
        if(a==r.x&&b==r.y)return r.f;
        j=(j+1)&32767;
    }
    return fknown(a,b);
}
#define fknown(x,y) fk(x,y)

bool check(const Box& box){
    static I count=0;
    if(++count%20000==0){std::printf("visited %lld boxes (failure stage %d)\n",count,stage);std::fflush(stdout);}
    auto [a,b]=box[0];auto [t,d]=box[1];auto [x,y]=box[2];auto [p,q]=box[3];
    I yl=lowerD(x,y,a,b,Co(p));
    if(yl>=N)return true;
    I e=E(t)+C(a),bo=l(y<=l(1350)?2910:2900),base=bo+e;
    I trial=bo;
    if(y<=l(1350)&&C(b)<=l(109)){
        I aa=min(2*(pl/3),max(0LL,pl-q-u(480)));
        I w=min(aa/6,l(160));
        trial=max(bo,min(l(2980),bo+2*w+dn(2*(sn(aa/2-3*w)-Sn(up(aa,2))),3)));
    }
    if(trial+e+x+E(x)+pl-q+gs(d)>A)return true;
    I D=a+t,chord=lowerD(x,y,D,b+d,Co(p));
    I Y=upperD(x,y,a,b,co(q)),yh=min(N,Y);
    I psi=p+at(ml(a,min(sn(p),sn(q))),y-Wmul(co(q),a,b));
    I l2=max({chord,G(y),pl+gs(d)-iu(yh),psi+E(t),pl-iu(min(N,U(y,a+N)))});
    I Fy=0;
    if(yl>=Co(psi)){
        I yhcos=wMul(Co(psi),yl,yh);
        I ll=rl(max(0LL,N+sl(yl)-2*yhcos));
        Fy=pl-AT(psi>=up(pu,2)?mu(yh,Sn(psi)):yh,N-yhcos)+E(max(N,ll));
    }
    Fy=max(Fy,pshort(psi,yl,yh));
    l2=max({l2,Fy,cutfirst(psi,t,d,A-base-x-2*E(x)-pl/2)});
    if(base+x+2*E(x)+l2>A)return true;
    I end=min(iu(yh),A-max(l(2900),bo-eup(b))-e-x-E(x)-l2+q);
    I budget=A-x-2*E(x),wz=budget+end-pl;
    I data[][4]={{2980,3980,1000,1200},{2965,3965,1200,1275},
        {2949,3949,1275,1350},
        {2949,3949,1350,1425},
        {2949,3949,1425,1475},{2949,3949,1475,1500},{2949,3949,1500,1550},
        {2980,3940,1550,1800},{2980,3950,1800,1825},{2980,0,1825,2400}};
    for(auto [i,iz,ilo,j]:data){
        base=l(i)+e;
        if(base+l2>budget)continue;
        I dl=wz-base;
        for(int k=0;k<8;k++){
            if(dl<G(d))break;
            I eta=2*iu(min(N,U(dl,2*rl(2*t))));
            dl=min(dl,budget-base-max(Fy-eta,Ftail(psi-eta)));
        }
        if(dl<G(d)||d+dl<2*N)continue;
        I eta=2*iu(min(N,U(dl,2*rl(2*t))));
        if(dl<t)eta=min(eta,iu(U(dl,t)));
        I lim=min(wz,budget-max(Fy-eta,Ftail(psi-eta))),gap=G(u(j));
        if(l(i)+sn(min(pl/2,max(0LL,gap-eta)))-eta>lim)continue;
        if(l(iz)-eta-mu(eta,max(0LL,Co(max(0LL,gap-eta))))>lim)continue;
        for(int k=0;k<4;k++){
            I xj=max({Ftail(psi-eta),Fy-eta,pshort(psi-eta,yl,yh)});
            lim=min(lim,budget-xj);
            dl=min(dl,lim-base);
            if(dl<G(d)||d+dl<2*N)break;
            eta=min(eta,2*iu(min(N,U(dl,2*rl(2*t)))));
            if(dl<t)eta=min(eta,iu(U(dl,t)));
        }
        if(dl<G(d)||d+dl<2*N)continue;
        I lc=max({pl-end,Fy-eta,Ftail(psi-eta),pshort(psi-eta,yl,yh)});
        auto test=[&](I hw,I hhw,I dl,I eta,I lim,I lc){
            I w0=l(hw),w1=u(hhw);
            I fv=max(l(920),w0-u(hw>=1825?225:325))+E(w0);
            if(max(fv+extra(w1)+e,fv+a+t-w1)+l2>budget)return true;
            if(hw>=1825){
                I delta=max(0LL,pl/2-q),cost=lowerD(a+t,b+d,w0,w1,Co(delta));
                if(fv+cost+l2>budget)return true;
            }
            if(eta<pl/2){
                I bn=rl(N+sl(a)+2*ml(a,co(eta)));
                if(w1<=bn&&fv+pl-iu(U(w1,bn))-eta>lim)return true;
                if(d+dl<=l(2600)&&fv+Ftail(phi(w1,a)-eta)>lim)return true;
            }
            fv=max(fv,fknown(hw,hhw));
            I amin=max(0LL,pl-q-AT(N,w0));
            bool fw=fv+amin+ml(a,sn(min(pl/2,amin)))+radial(t,amin)+l2>budget;
            if(fw)fv=max(fv,fknown(-hw,hhw));
            if(max(fv+extra(w1)+e,fv+a+t-w1)+l2>budget)return true;
            I i2=max(l(i),fv+G(w1)),z2=max(l(iz),fv+Ftail(G(w1)));
            I base2=max({base,fv+extra(w1)+e,fv+a+t-w1});
            for(int k=0;k<5;k++){
                if(dl<=lim-base2)break;
                dl=lim-base2;
                if(dl<G(d)||d+dl<2*N)return true;
                eta=min(eta,2*iu(min(N,U(dl,2*rl(2*t)))));
                if(dl<t)eta=min(eta,iu(U(dl,t)));
                lc=max({lc,Fy-eta,Ftail(psi-eta),pshort(psi-eta,yl,yh)});
                lim=min(lim,budget-lc);
            }
            I st=shift(i2,z2,hw,hhw,eta,d+dl-N,dl);
            if(st>lim)return true;
            I ac=max(fv,E(w0)+(fw?w0:L(sl(w0),ru(N+su(w0)))));
            I al=max(ac+extra(w1)+e,ac+a+t-w1);
            I qo=zturn(i2,z2,w0,w1,eta,q,b,fv);
            if(al+l2<=budget)
                qo=min(qo,shift(max(l(2980),ac+G(w1)),max(hw>=1825?0LL:l(3950),ac+Ftail(G(w1))),hw,hhw,eta,d+dl-N,dl));
            st=max(st,qo);
            if(st>lim)return true;
            I fLZ=st;st=max(st,lim+base2+l2-budget);

            if(eta<=l(500)&&dl<pl/2){
                I ncap1=capN(t,d,eta,dl);
                if(ncap1<N)return true;
                I off=mu(ncap1,Sn(eta));
                if(off<N){
                    I cd=min(N,U(max(0LL,Co(G(w1))),N-off));
                    I th=max(0LL,pl/2-iu(cd));
                    if(th>=dl){
                        I both=fv+th+ml(co(eta),sn(th))+max(Fy,psi+sn(min(pl/2,max(0LL,psi-eta))));
                        if(both>budget)return true;
                        st=max(st,lim+both-budget);
                    }
                }
            }
            return omitQ(a,b,t,d,x,y,p,q,w0,w1,eta,dl,fv,lc,l2,lim,st,fLZ,psi,yl,yh,budget,ac);
        };
        auto visit=[&](auto&& self,I hw,I hhw)->bool{
            if(test(hw,hhw,dl,eta,lim,lc))return true;
            if(hhw-hw<=1){misshw=hw;misshhw=hhw;return false;}
            I mid=(hw+hhw)/2;
            return self(self,hw,mid)&&self(self,mid,hhw);
        };
        if(!visit(visit,ilo,j))return false;
    }
    return true;
}
int main(int argc,char**argv){
    Box initial={{{N,u(3800)},{N,u(3800)},{N,u(2700)},{0,up(pu,3)}}};
    for (int arg=1;arg<argc;++arg){
        int axis=arg==1 ? 3 : 4;
        long mask=std::strtol(argv[arg],nullptr,10);
        if(mask<0 || mask >= (1L<<axis))return 2;
        for(int i=0;i<axis;++i){
            auto &v=initial[i];
            I mid=(v[0]+v[1])/2;
            v[(mask>>i&1)?0:1]=mid;
        }
    }
    std::printf("path");
    for (int arg=1;arg<argc;++arg)std::printf(" %s",argv[arg]);
    std::puts("");
    I count=0;
    bool good=cover(initial,check,count,900000,N/30000);
    std::printf("Q in %d %lld boxes %s",LIMIT,count,good?"PASS":"FAIL");
    if(!good)std::printf(" branch %d W=[%lld,%lld]",stage,misshw,misshhw);
    std::puts("");return !good;
}

