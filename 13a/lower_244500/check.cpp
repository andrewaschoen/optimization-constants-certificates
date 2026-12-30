// Alternative placement proof, starting from our smaller strict.cpp.
#include <string>
#include <utility>
#include <ctime>
#include <cstring>
#include <numeric>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
#include <vector>
using namespace std;
using I=__int128_t; using Z=int64_t;
const Z S=Z(1)<<51, step=S>>24;
static Z num; const Z den=1000000; // bound on twice the area
static long long leaves, splits, clips, chords, additions, lists, dropped, used;
static void fail(int ln){
    fprintf(stderr,"Reject line %d after %lld leaves at %ld\n",ln,leaves,ftell(stdin));
    exit(3);
}
#define need(b) do{if(!(b))fail(__LINE__);}while(0)
Z small(I a){need(a>-(I(1)<<61)&&a<(I(1)<<61));return Z(a);}
I mag(I a){return a<0?-a:a;}
Z floorS(I a){return small(a>>51);}
Z ceilS(I a){return -floorS(-a);}
Z top(I a){ // upper bound for sqrt(a)
    need(a>=0&&a<(I(1)<<116));
    Z z=Z(sqrt(double(a)))+8;
    need(z>0&&I(z)*z>=a);
    need(z<=128 || I(z-128)*(z-128)<=a);
    return z;
}
struct P{
    Z x=0,y=0;
    P operator+(P b)const{return {x+b.x,y+b.y};}
    P operator-(P b)const{return {x-b.x,y-b.y};}
    P J()const{return {-y,x};}
    I dot(P b)const{return I(x)*b.x+I(y)*b.y;}
    I det(P b)const{return I(x)*b.y-I(y)*b.x;}
    P scale(Z h)const{return {floorS(I(x)*h),floorS(I(y)*h)};}
};
int byte1(){int a=getchar_unlocked();need(a>=0);return a;}
uint64_t word(int size){
    uint64_t v=0;
    for(int i=0;i<size;i++)v|=uint64_t(byte1())<<(8*i);
    return v;
}
struct Coordinate{Z c=0,r=0;};
struct Space{
    int count=0,d=0;
    Coordinate x[15]{};
    P v[31]{};
    int id[31]{};
    void vertex(P p,int j){
        need(count<31&&p.dot(p)<=I(S)*S);
        v[count]=p; id[count++]=j;
    }
};
map<int,vector<P>> models;
map<int,bool> halfturn;
void model(Space& b,int key,bool narrow,bool turn=false){
    need(b.d<=12 && key>=-100000&&key<=100000&&abs(key)>0 && models.count(abs(key)));
    int j=b.d;b.d+=3;additions++;
    b.x[j]={0,101*S/32};b.x[j+1]={0,7*S/8};b.x[j+2]={7*S/32,5*S/8};
    auto& w=models.at(abs(key));
    P ctr=w[0]+w.back(),avg{};
    for(auto e:w)avg=avg+e;
    need((!ctr.x&&!ctr.y)||(!avg.x&&!avg.y));
    if(narrow){
        for(int i=0;i<(int)w.size();i++){
            P z=w[i]+w[w.size()-1-i];need(!z.x&&!z.y);
        }
        need(w.back().y==0&&200*w.back().x>=77*S);
        b.x[j]={5*S/32,27*S/32};
    }
    for(P p:w){if(key<0)p.y=-p.y;if(turn)p=p.J();b.vertex(p,j);}
}
void read_models(){
    ifstream f("points");
    int key,n,narrow;
    while(f>>key>>n>>narrow){
        if(narrow)halfturn[key]=true;
        need(key>0&&!models.count(key)&&n>=2&&n<=12);
        vector<P> w(n);Z r=S;
        for(int i=0;i<n;i++){
            P& p=w[i];need(f>>p.x>>p.y);
            need(-S<=p.x&&p.x<=S&&-S<=p.y&&p.y<=S&&p.dot(p)<=I(S)*S);
            if(i){
                P e=p-w[i-1];I q=e.dot(e);
                Z v=top(q);
                while(v&&I(v-1)*(v-1)>=q)--v;
                need(I(v)*v>=q&&v<=r);r-=v;
            }
        }

        // Only models with origin in their hull may use the translation box.
        // Verify this later at insertion (some parameter records are unused).
        models.emplace(key,move(w));
    }
    need(f.eof());
}
// Horner evaluation. Error < 56 grid units for |x| <= 4.
P cs(Z x){
    struct Cache{Z key=5*S;P v;};
    static Cache a[32768];
    Cache& q=a[(uint64_t(x)*0xd6e8feb86659fd93ULL)>>49];
    need(abs(x)<=4*S);
    if(q.key!=x){
        const P u[]={{S,0},{0,S},{-S,0},{0,-S}};
        P v{};
        for(int k=40;k>=0;k--){
            Z t=(k+1)*S;
            v=u[k%4]+P{small(I(v.x)*x/t),small(I(v.y)*x/t)};
        }
        q={x,v};
    }
    return q.v;
}
struct Point{P p,a[3];int j;Z e,r;};
struct Chart{
    Point w[31]{};
    explicit Chart(const Space& b){
        P r[15];
        for(int j=0;j<b.d;j+=3){
            need(b.x[j].r>=0&&b.x[j].r<=4*S);
            r[j]=cs(b.x[j].c);
        }
        for(int i=0;i<b.count;i++){
            P z=b.v[i];auto& v=w[i];int j=v.j=b.id[i];
            if(j<0){v.p=z;v.r=v.e=(i==3);continue;}
            Z h=b.x[j].r,f=ceilS((I(h)*h+3)/4);
            P y{floorS(z.dot({r[j].x,-r[j].y})),floorS(z.dot({r[j].y,r[j].x}))};
            v.p=y-y.scale(f)+P{b.x[j+1].c,b.x[j+2].c};
            v.a[0]=y.J().scale(h);
            P d{b.x[j+1].r,b.x[j+2].r};
            need(d.x>=0&&d.y>=0);
            v.a[1]={d.x,0};v.a[2]={0,d.y};
            Z L=top(y.dot(y))+132;
            v.e=ceilS(I(f)*L+I(132)*(S+h+f))+8;
            v.r=top(v.a[0].dot(v.a[0]))+top(d.dot(d))+v.e;
        }
    }
};
static const P ax[]={{1,0},{0,1},{1,1},{1,-1},{2,1},{2,-1},{1,2},{-1,2},{4,1},{4,-1},{1,4},{-1,4}};
bool monotone(Point** v,int n){
    if(n<=5)return true;
    for(P u:ax){
        Z L=top(I(S)*S*u.dot(u));
        unsigned known=0,maybe=0;
        for(int i=0;i<n;i++){
            const Point &a=*v[i],&b=*v[i+1];
            I c=u.dot(b.p-a.p),r=ceilS(I(L)*(a.e+b.e));
            for(int k=0;k<3;k++)
                r+=a.j==b.j ? mag(u.dot(a.a[k]-b.a[k])) : mag(u.dot(a.a[k]))+mag(u.dot(b.a[k]));
            if(c>r)known|=1u<<i;
            else if(c>=-r)maybe|=1u<<i;
            if(maybe&(maybe-1))break;
        }
        auto good=[&](unsigned a){
            unsigned b=(a>>1)|((a&1)<<(n-1));return __builtin_popcount(a^b)<=2;
        };
        if(!(maybe&(maybe-1)) && good(known)&&good(known|maybe))return true;
    }
    return false;
}
struct Row { Z c=0,g[15]{},credit=0; };
struct Cycle{int n=0; unsigned char index[31]{};};
using Seeds=vector<Cycle>;
Cycle load_cycle(int u,int m){
    Cycle r;
    do{need(u>0&&u<=m&&r.n<31);r.index[r.n++]=u-1;u=byte1();}while(u);
    need(r.n>=3);return r;
}
bool linearize(const Space& b,Chart& h,Row& row,const Cycle& r){
    Point* a[32];int n=r.n;
    need(n>=3&&n<=31);
    for(int i=0;i<n;i++){need(r.index[i]<b.count);a[i]=&h.w[r.index[i]];}
    a[n]=a[0];lists++;
    if(!monotone(a,n)){dropped++;return false;}
    I c=0,g[15]{},H[15][15]{};
    for(int i=0;i<n;i++){
        const Point &v=*a[i],&t=*a[i+1],&p=*a[i?i-1:n-1];
        P d=t.p-p.p;
        c+=v.p.det(t.p);
        if(v.e)c-=I(v.e)*(top(d.dot(d))+p.r+t.r);
        if(v.j<0)continue;
        for(int j=0;j<3;j++){
            int x=v.j+j;
            g[x]+=v.a[j].det(d);
            if(t.j>=0)for(int k=0;k<3;k++){
                int y=t.j+k;
                H[min(x,y)][max(x,y)]+=v.a[j].det(t.a[k]);
            }
        }
    }
    for(int i=0;i<b.d;i++){
        c+=min(I(0),H[i][i]);
        for(int j=0;j<i;j++)c-=mag(H[j][i]);
        row.g[i]=floorS(g[i]);
        if(I(row.g[i])*S!=g[i])c-=S;
    }
    row.c=floorS(c);
    if(n<=4){
        Z d=n==3?257858:253500;
        row.credit=small(I(num)*(2*d-num)*S/(2*I(den)*d));
        row.c+=row.credit;
    }
    return true;
}
void contract(Space& b){
    clips++;Chart ch(b);int a=0;
    Row rows[32]{};
    for(int k=byte1();k;k=byte1()){
        need(a<32);
        if(linearize(b,ch,rows[a],load_cycle(k,b.count)))a++;
    }
    Z lo[15],hi[15];fill_n(lo,b.d,-S);fill_n(hi,b.d,S);bool gone=false;
    for(int t=0;t<6&&!gone;t++)for(int i=0;i<a;i++){
        const Row& r=rows[i];
        I slack=(I(num)*S*S+den-1)/den-I(r.c)*S;
        for(int j=0;j<b.d;j++)slack-=I(r.g[j])*(r.g[j]<0?hi[j]:lo[j]);
        if(slack<0){gone=true;break;}
        for(int j=0;j<b.d;j++)if(Z g=r.g[j]){
            I w=(slack+abs(g)-1)/abs(g);
            if(w>=hi[j]-lo[j])continue;
            if(g<0)lo[j]=hi[j]-Z(w);
            else hi[j]=lo[j]+Z(w);
        }
    }
    for(int j=0;j<b.d;j++){
        int A=byte1(),B=256-byte1();need(A<B);
        auto& x=b.x[j];
        if(!gone){
            Z e=j%3?0:ceilS((I(x.r)*x.r+5)/6);
            A=min(A,int((S+max(-S,lo[j]-e))/(S/128)));
            B=max(B,int((S+min(S,hi[j]+e)+S/128-1)/(S/128)));
        }
        if(!A&&B==256)continue;
        // center and radius before outward re-rounding, in 1/(256*S) units
        I p=256*I(x.c)+(A+B-256)*I(x.r),h=I(B-A)*x.r;
        Z c=small(((mag(p)+128*step)/(256*step))*step);
        if(p<0)c=-c;
        Z w=small(((h+mag(p-256*I(c))+256*step-1)/(256*step))*step);
        need(w>=0&&256*I(w)>=h+mag(p-256*I(c)));
        x={c,w};
    }
}
#include "adaptive.h"
void exclude(Space b){
    leaves++;
    Seeds hints;
    Chart ch(b);
    I g[15]{},c=0,sum=0;
    int n=0;
    for(int k=byte1();k;k=byte1()){
        Cycle t=load_cycle(k,b.count);Row r;bool valid=linearize(b,ch,r,t);hints.push_back(t);
        I w=word(8);need(w>0&&w<=(I(1)<<43)&&++n<=32);
        if(!valid)continue;
        c+=w*r.c;sum+=w;
        for(int j=0;j<b.d;j++)g[j]+=w*r.g[j];
    }
    for(int j=0;j<b.d;j++)c-=mag(g[j]);
    if(sum>0&&c>(I(num)*S*sum)/den)return;
    // Intersection with the proved angle domain (the endpoints stay closed).
    auto& u=b.x[0];Z l=max(Z(0),u.c-u.r),h=min(15*S/64,u.c+u.r);
    if(l>h)return;
    u.c=(l+h)/2;u.r=max(h-u.c,u.c-l);
    test_leaf(b,hints);

}
void tree(Space b,int depth){
    need(depth<500);
    int op=byte1();
    if(op==255){exclude(b);return;}
    if(op==253)contract(b);
    else if(op==254){
        int k=word(2);if(k>=32768)k-=65536;
        model(b,k,halfturn.count(abs(k)));
    }else if(op==252){
        need(b.d==9);chords++;
        Z x=int32_t(word(4)),y=int32_t(word(4));
        const Z D=1<<25;
        need(abs(x)<=D && abs(y)<=D);
        need(I(400000000000000LL)*(x*x+y*y)<=I(4384384)*4384384*D*D);
        P t{x*(S/D),y*(S/D)};
        b.vertex(t,9);b.vertex({-t.x,-t.y},9);
        b.x[9]={};b.x[10]={0,7*S/8};b.x[11]={7*S/32,5*S/8};
        if(y*100000>20999*D && 25*(abs(b.x[0].c)+b.x[0].r)<S)b.x[11].r=S/8;
        b.d=12;
    }else{
        need(op<b.d);splits++;
        Coordinate& x=b.x[op];
        x.r=(x.r+1)/2;x.c-=x.r;
        tree(b,depth+1);x.c+=2*x.r;
    }
    tree(b,depth+1);
}
int main(int argc,char**argv){
    need(argc==9);num=2*atoi(argv[8]);need(488900<=num&&num<=491200);begin_proof();
    for(int i=1;i<8;i++){
        const char* s=argv[i];if(*s=='-')s++;need(*s);
        int k=0;while(*s){need(*s>='0'&&*s<='9'&&k<6);++s;++k;}
    }
    int k=atoi(argv[1]),z=atoi(argv[2]),l=atoi(argv[3]),r=atoi(argv[4]),
        x=atoi(argv[5]),y=atoi(argv[6]),turn=atoi(argv[7]);
    need(0<=l&&l<r&&r<=20&&-27<=x&&x<y&&y<=27&&(turn==0||turn==1));
    read_models();Space b;
    b.vertex({-S/2,0},0);b.vertex({S/2,0},0);
    b.vertex({-S/4,0},-1);
    Z topy=top(I(3)*(S/4)*(S/4));
    while(I(topy)*topy>I(3)*(S/4)*(S/4))topy--;
    need(topy>0&&I(topy+1)*(topy+1)>I(3)*(S/4)*(S/4));
    b.vertex({0,topy},-1);b.vertex({S/4,0},-1);
    b.d=3;b.x[0]={(l+r)*(S/128),(r-l)*(S/128)};
    b.x[1]={(x+y)*(S/128),(y-x)*(S/128)};
    b.x[2]={7*S/32,5*S/8};
    model(b,k,false,turn);model(b,z,true);
    tree(b,0);
    need(leaves==splits+1&&getchar_unlocked()==EOF&&feof(stdin)&&!ferror(stdin));
    finish_proof();
    printf("PASS %lld leaves %lld lists %lld clips %lld inserts %lld chords %lld dropped\n",
           leaves,lists,clips,additions-2,chords,dropped);
}
