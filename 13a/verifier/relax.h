// The trusted part of each LP inference is a nonnegative combination of
// checked rows. All other floating work proposes rows, weights or a split.
static I updiv(I a,I b){need(b>0);return a/b+(a%b>0);}
static I downdiv(I a,I b){return -updiv(-a,b);}
static Z ratio(I a,I b){ // outward upper bound for S*a/b
    need(b>0);
    if(a>=b)return S;
    if(a< -b)return -S-1;
    while(b>(I(1)<<71)){
        b=(b+(a<0))/2;
        a=updiv(a,2);
    }
    return small(updiv(a*S,b));
}
static long long rows_tested,lp_calls,narrow_calls;
struct Mix{
    I w=0,c=0,g[15]{},credit=0;
    void add(const Row& r,Z t,int n){
        need(t>0&&t<=(Z(1)<<41));w+=t;
        c+=I(t)*r.c;credit+=I(t)*r.credit;
        for(int j=0;j<n;j++)g[j]+=I(t)*r.g[j];
    }
    I slack(int n)const{
        need(w<=(I(1)<<45));
        I h=updiv(I(num)*S*w,den)-c;
        for(int j=0;j<n;j++)h+=mag(g[j]);
        return h;
    }
};
static double q;
static void require(bool t){need(t);}
struct Line{
    double v,g[16];
    Row exact;
    Cycle cyc;
};
struct D2 {double x,y;};
static double cross(D2 o,D2 a,D2 b){return (a.x-o.x)*(b.y-o.y)-(a.y-o.y)*(b.x-o.x);}
static int wheel(const D2* p,int m,int* a){
    int z[31],u=0;need(m<=31);
    for(int i=0;i<m;i++){
        if(!isfinite(p[i].x)||!isfinite(p[i].y))return 0;
        z[i]=i;
    }
    sort(z,z+m,[&](int i,int j){return p[i].x!=p[j].x?p[i].x<p[j].x:p[i].y<p[j].y;});
    for(int d=0;d<2;d++){
        int start=u;
        for(int h=0;h<m;h++){
            int i=z[d?m-1-h:h];
            while(u>start+1&&cross(p[a[u-2]],p[a[u-1]],p[i])<=0)--u;
            a[u++]=i;
        }
        if(u>0)--u;
    }
    return u;
}
struct Relax {
    const Space& b;Chart h;
    Line r[112];
    int n,k,best=-1,pivot=0,idx[16]{};
    double u[16][16]{},x[16]{},y[16]{},score=-1e40;
    explicit Relax(const Space& z):b(z),h(z),n(b.d),k(2*n){
        need(n==9||n==12||n==15);
        for(int i=0;i<k;i++){
            Line& a=r[i];a.v=-1;
            fill_n(a.g,n+1,0.);a.g[i/2]=i%2?1:-1;
        }
    }
    int include(const Cycle& c){
        if(c.n<3||c.n>31||k>=111)return 0;
        for(int i=2*n;i<k;i++)if(c.n==r[i].cyc.n&&!memcmp(c.index,r[i].cyc.index,c.n))return 0;
        Line& a=r[k];a.exact=Row{};
        if(!linearize(b,h,a.exact,c))return -1;
        a.cyc=c;a.g[n]=1;
        double z=a.v=double(a.exact.c)/S;
        for(int i=0;i<n;i++){a.g[i]=double(a.exact.g[i])/S;z-=abs(a.g[i]);}
        if(z>score){score=z;best=k;}
        ++k;return 1;
    }
    int hull(D2* p,int* a) const{
        for(int i=0;i<b.count;i++){
            auto& v=h.w[i];double X=v.p.x,Y=v.p.y;
            if(v.j>=0)for(int j=0;j<3;j++){
                double s=max(-1.,min(1.,y[v.j+j]));
                X-=v.a[j].x*s;Y-=v.a[j].y*s;
            }
            p[i]={X/S,Y/S};
        }
        return wheel(p,b.count,a);
    }
    void separate(){
        D2 p[31];int a[64];int m=hull(p,a);
        if(m<3||m>31)return;
        for(;m>=3;m--){
            Cycle c;c.n=m;copy_n(a,m,c.index);
            if(include(c)>=0)break;
            int f=0;double z=1e30;
            for(int i=0;i<m;i++){
                double v=cross(p[a[(i+m-1)%m]],p[a[i]],p[a[(i+1)%m]]);
                if(v<z){z=v;f=i;}
            }
            for(int i=f;i<m-1;i++)a[i]=a[i+1];
        }
    }
    #include "simplex.h"
    Mix weights(int sign=0,int j=0)const{
        Mix m;
        if(best<0)return m;
        double a=1;
        if(sign)for(int i=0;i<=n;i++)if(sign*u[i][j]>1.e-11)
            a=min(a,x[i]/(sign*u[i][j]));
        for(int i=0;i<=n;i++){
            int t=idx[i];need(t>=0&&t<k);
            if(t<2*n)continue;
            double v=x[i]-sign*a*u[i][j];
            if(v>0&&v<2){
                Z w=llround(v*0x1p40);
                if(w>0)m.add(r[t].exact,w,n);
            }
        }
        return m;
    }
    bool contradiction(const Seeds& warm){
        ++lp_calls;
        for(auto& c:warm)include(c);
        if(best<0)separate();
        if(best<0)return false;
        for(int j=0;j<n;j++){
            int t=r[best].g[j]>0?-1:1;
            idx[j]=2*j+(t>0);u[j][j]=t;
            x[j]=u[j][n]=-t*r[best].g[j];
        }
        idx[n]=best;u[n][n]=x[n]=1;
        for(int a=0;a<25;a++){
            solve();
            if(y[n]>q-1.e-10&&weights().slack(n)<0)return true;
            if(pivot>90||!all_of(y,y+n,[](double v){return isfinite(v)&&abs(v)<2;}))break;
            int old=k;separate();
            if(k<=old)break;
        }
        return false;
    }
    int update(Seeds& dest)const{
        double z[15]{};
        if(best>=0)for(int i=0;i<=n;i++){
            int t=idx[i];need(0<=t&&t<k);
            if(t<2*n||!(x[i]>1.e-11))continue;
            dest.push_back(r[t].cyc);
            for(int j=0;j<n;j++)z[j]+=x[i]*abs(r[t].g[j]);
        }
        if(dest.empty()&&best>=0)dest.push_back(r[best].cyc);
        int a=0;double bestval=-1;
        for(int j=0;j<n;j++){
            double r=double(b.x[j].r)/S*(j%3?1:.38);
            double s=r*r+.02*z[j];
            if(s>bestval){bestval=s;a=j;}
        }
        return a;
    }
    int tighten(Space& dest)const{
        if(best<0)return 0;
        ++narrow_calls;
        bool changed=false;
        Mix init=weights();
        for(int j=0;j<n;j++)if(b.x[j].r){
            Z l=-S,h=S;
            for(int sign:{0,-1,1}){
                if(sign){
                    double a=1;
                    for(int i=0;i<=n;i++)if(sign*u[i][j]>1.e-11)a=min(a,x[i]/(sign*u[i][j]));
                    if(a<1.e-13)continue;
                    double e=q-y[n]+a*sign*y[j],d=-a*sign;
                    for(int i=0;i<=n;i++)if(idx[i]/2==j){
                        double w=x[i]-a*sign*u[i][j];
                        e-=w;d-=(idx[i]%2?1:-1)*w;
                    }
                    if(e>.95*abs(d)+1.e-10)continue;
                }
                Mix m=sign?weights(sign,j):init;
                I g=m.g[j];if(!g)continue;
                Z t=::ratio(m.slack(n)-mag(g),mag(g));
                if(g>0)h=min(h,t);else l=max(l,-t);
                if(h<l)return -1;
            }
            auto f=b.x[j];
            if(j%3==0){
                Z cost=small(updiv(I(f.r)*f.r,6*S));
                l=max(-S,l-cost);h=min(S,h+cost);
            }
            if(h-l>19*S/10)continue;
            Z low=f.c+floorS(I(f.r)*l),high=f.c+ceilS(I(f.r)*h);
            Z center=(low+high)/2,radius=max(center-low,high-center);
            if(radius>=f.r)continue;
            dest.x[j]={center,radius};
            changed|=radius*I(100)<=f.r*I(72);
        }
        return changed?1:0;
    }
};
