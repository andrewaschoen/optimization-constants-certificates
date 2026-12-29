// Standalone integer checker. Input consists of two preorder trees, no counts.
// Clang/GCC with signed 128-bit extension. No search, floating point or LP.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Z=long long;
using I=__int128_t;
constexpr Z S=1LL<<20, B=531629, W=459725, T=2048;
FILE *infile;
Z nodes,paths,arcs;
[[noreturn]] void reject(int line){
    fprintf(stderr,"Reject at line %d after %lld spatial nodes, %lld arcs\n",line,nodes,arcs);
    exit(2);
}
#define need(x) do { if(!(x))reject(__LINE__); } while(false)
int octet(){int b=getc_unlocked(infile);need(b>=0);return b;}
int word(){int l=octet();return l+256*octet();}
struct P {
    Z x,y;
    Z dot(P t) const {return x*t.x+y*t.y;}
    Z det(P t) const {return x*t.y-y*t.x;}
    P operator-(P t) const {return {x-t.x,y-t.y};}
};
P direction(){
    P p={word()-4096,word()-4096};
    need(p.x<=4096&&p.y<=4096&&p.dot(p)>0);
    return p;
}
using Chain=vector<P>;
const vector<Chain> tests={
#include "Chains.h"
};
const Chain strip={{0,0},{-171594,-131725},{-358336,-374525},
                   {-97151,-450530},{-32601,-459731},{156110,-459731}};
void length(const Chain& c){
    need(c.size()>=2&&c.size()<=8);
    Z len=0;
    for(size_t i=0;i<c.size();++i){
        P v=c[i];
        need(v.x>=-S&&v.x<=S&&v.y>=-S&&v.y<=S);
        if(!i)continue;
        P d=v-c[i-1];Z l=-1,h=S;
        need(d.dot(d)<=h*h);
        while(h-l>1){Z t=(l+h)/2;if(t*t<d.dot(d))l=t;else h=t;}
        len+=h;
    }
    need(len<=S);
}
void width(){
    length(strip);
    for(P p:strip)for(P q:strip){
        P d=q-p;
        if(!d.dot(d))continue;
        Z u=0,v=0;
        for(P a:strip){Z x=d.det(a-p);u=min(u,x);v=max(v,x);}
        need(I(v-u)*(v-u)>I(W)*W*d.dot(d));
    }
    need(32*B<38*W);
}
struct Span {Z l,h;};
Span round_out(Z a,Z b){
    Z s=a/b,r=a%b;
    return {s-(r<0),s+(r>0)};
}
struct Rect {
    Span x,y;
    Z projection(P n) const {return n.x*(n.x<0?x.l:x.h)+n.y*(n.y<0?y.l:y.h);}
};
using Box=array<Span,4>;
using Shape=array<Rect,4>;
// Direct rational coordinates, each rounded outwards once. All inputs are
// parameter numerators in units 1/S. The result uses the same grid.
Shape corner(const Box& box,bool side,int k){
    auto pick=[&](int i){return (k>>i)&1?box[i].h:box[i].l;};
    Z d=pick(0),p=pick(1),q=pick(2),r=pick(3);
    Shape t{};
    t[1].x={d,d};
    t[2].x=round_out(d*q,S);
    if(side){
        t[2].y=round_out(B*S*S,d*(S+r));
        t[3].x=round_out(d*(p*q-r*S),S*S);
        t[3].y=round_out(B*p*S,d*(S+r));
    }else{
        t[2].y=round_out(B*(S-r),d);
        t[3].x=round_out(d*p,S);
        t[3].y=round_out(-B*r,d);
    }
    return t;
}
Z support(const Shape& t,P n){
    Z m=0;for(int i=1;i<=3;i++)m=max(m,t[i].projection(n));return m;
}
void geometry(const Box& b,bool side,bool strip_test){
    P u{};if(strip_test)u=direction();
    if(side&&b[1].h*b[2].h<b[3].l*S)return;
    if(W*b[0].l*(side?S+b[3].l:S)>B*S*S)return;
    Shape t=corner(b,side,0);
    auto merge=[](Span& z,Span w){z={min(z.l,w.l),max(z.h,w.h)};};
    for(int k=1;k<16;k++){
        auto c=corner(b,side,k);
        for(int i=1;i<=3;i++){
            merge(t[i].x,c[i].x);merge(t[i].y,c[i].y);
        }
    }
    t[3].x.l=max(0LL,t[3].x.l);  // each vertex projects onto the diameter
    if(strip_test){
        Z r=support(t,u)+support(t,{-u.x,-u.y});
        if(I(r)*r<I(W)*W*u.dot(u))return;
    }
    auto gap=[](Span v,Span w){return max({0LL,v.l-w.h,w.l-v.h});};
    for(Rect a:t)for(Rect z:t){
        P d={gap(a.x,z.x),gap(a.y,z.y)};
        if(d.dot(d)>b[0].h*b[0].h)return;
    }
    reject(__LINE__);
}
void challenge(const Box& b,bool side){
    ++paths;size_t id=word();need(id<tests.size());
    const Chain& c=tests[id];
    P n[4];for(P &v:n)v=direction();
    Z h[16][4],w[4][3],cap[4]{};
    for(int k=0;k<16;k++){
        Shape t=corner(b,side,k);
        for(int i=0;i<4;i++)h[k][i]=support(t,n[i]);
    }
    bool good[4]{};
    for(int i=0;i<4;i++){
        P a=n[i],x=n[(i+1)%4],y=n[(i+2)%4];
        Z f=x.det(y),g=y.det(a),j=a.det(x);
        if(min({f,g,j})<0||f+g+j==0)continue;
        need(f*a.x+g*x.x+j*y.x==0&&f*a.y+g*x.y+j*y.y==0);
        good[i]=true;w[i][0]=f;w[i][1]=g;w[i][2]=j;
        for(auto &v:h)cap[i]=max(cap[i],f*v[i]+g*v[(i+1)%4]+j*v[(i+2)%4]);
    }
    // Every piece specifies one triple and three vertices. Evaluate the
    // corresponding sinusoid at rational endpoints without rounding.
    for(Z pos=0;pos<4*T;){
        ++arcs;
        int z=word(),row=(z>>9)&3;need(good[row]&&(z>>11)<=11);
        Z dt=1LL<<(z>>11),t=pos%T;need(t+dt<=T);
        I A=0,C=0,H=cap[row];
        for(int j=0;j<3;j++){
            size_t v=(z>>(j*3))&7;need(v<c.size());
            P q=n[(row+j)%4];
            A+=I(w[row][j])*q.dot(c[v]);
            C+=I(w[row][j])*c[v].det(q);
        }
        for(int j=0;j<pos/T;j++){I e=A;A=C;C=-e;}
        for(Z s:{t,t+dt})need(A*(T*T-s*s)+C*(2*T*s)>H*(T*T+s*s));
        pos+=dt;
    }
}
void visit(Box b,bool side,int dep){
    need(dep<=64&&++nodes<=10000000);
    int op=octet();
    if(op<4){
        Span &s=b[op];Z m=(s.l+s.h)/2;need(s.l<m&&m<s.h);
        Box a=b;a[op].h=m;s.l=m;
        visit(a,side,dep+1);visit(b,side,dep+1);
    }else if(op==4||op==5)geometry(b,side,op==5);
    else {need(op==6);challenge(b,side);}
}
int main(int argc,char** argv){
    if(argc!=2||!(infile=fopen(argv[1],"rb")))return 1;
    width();for(const Chain& c:tests)length(c);
    for(bool side:{false,true}){
        nodes=paths=arcs=0;
        Box root={Span{S,38*S/32},Span{0,S},Span{0,side?S:S/2},Span{0,side?6*S/32:S/2}};
        visit(root,side,0);
        printf("%s %lld nodes %lld path leaves %lld angular pieces\n",side?"side":"diagonal",nodes,paths,arcs);
    }
    need(getc_unlocked(infile)==EOF&&feof(infile)&&!ferror(infile));
    need(fclose(infile)==0);
    printf("QUADRILATERAL ACCEPTED above %lld/%lld\n",B,2*S);
}
