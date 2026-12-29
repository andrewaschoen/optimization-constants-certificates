// Interval calculations for the periodic part of problem 22b.
// Requires C++20, 64-bit long long, signed __int128. No floating point.
// All failures stop the run. See the mathematical notes in README.md.
#include <algorithm>
#include <array>
#include <string_view>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <map>
#include <tuple>
#include <utility>
using std::min; using std::max;
using Z=long long;
using H=__int128;
constexpr int K=50;
constexpr Z Q=Z(1)<<K;
static_assert(sizeof(Z)==8 && std::numeric_limits<int>::digits>=31);
void check(bool valid,const char* name){
    if(!valid){ std::cerr<<"FAIL "<<name<<"\n"; std::exit(1); }
}
Z fit(H n){
    check(n>=-H(std::numeric_limits<Z>::max()) &&
          n<= H(std::numeric_limits<Z>::max()),"range");
    return Z(n);
}
Z floorq(H x,Z y){
    check(y>0,"denominator");
    return fit(x/y-(x%y<0));
}
Z ceilq(H x,Z y){return -floorq(-x,y);}
struct I{
    Z l,r;
    I(Z n=0):l(fit(H(n)*Q)),r(l){}
    I(Z a,Z b):l(a),r(b){check(l<=r,"interval");}
};
I raw(Z x){return I(x,x);}
I rat(Z n,Z d){return I(floorq(H(n)*Q,d),ceilq(H(n)*Q,d));}
I operator+(I a,I b){return I(fit(H(a.l)+b.l),fit(H(a.r)+b.r));}
I operator-(I a){return I(-a.r,-a.l);}
I operator-(I a,I b){return a+(-b);}
I operator*(I a,I b){
    H x=H(a.l)*b.l,y=H(a.l)*b.r,z=H(a.r)*b.l,w=H(a.r)*b.r;
    return I(fit(min({x,y,z,w})>>K),fit(-((-max({x,y,z,w}))>>K)));
}
I operator/(I a,I b){
    check(b.l>0,"division domain");
    return a*I(floorq(H(Q)*Q,b.r),ceilq(H(Q)*Q,b.l));
}
Z absmax(I x){return max(x.r,-x.l);}
I bound(I x){return raw(absmax(x));}
I sq(I x){
    const Z y=absmax(x), z=max(Z(0),max(x.l,-x.r));
    return I(fit((H(z)*z)>>K),fit(-((-H(y)*y)>>K)));
}
Z isqrt(H n){
    check(n>=0,"sqrt");
    if(!n)return 0;
    int bits=0;
    for(H a=n;a;a>>=1) ++bits;
    H x=H(1)<<((bits+1)/2);
    for(;;){
        H y=(x+n/x)/2;
        if(y>=x){check(x*x<=n && n<(x+1)*(x+1),"root"); return fit(x);}
        x=y;
    }
}
I root(I a){return I(isqrt(H(a.l)*Q),isqrt(H(a.r)*Q)+1);}
void printI(const char *name,I a){
    std::cout<<name<<" ["<<a.l<<", "<<a.r<<"] / "<<Q<<"\n";
}
I ataninv(int d){
    I q=rat(1,d), term=q, sum=0;
    for(int i=0;i<16;i++){sum=sum+term*rat(1,2*i+1);term=-term*q*q;}
    return sum+I(0,absmax(term));
}
const I pi=16*ataninv(5)-4*ataninv(239), turn=2*pi, quarter=pi*rat(1,2);
struct CS{I c,s;};
CS trig(I t){
    Z k=fit((H(t.l)+t.r)/(2*H(quarter.l)));
    I u=t-k*quarter;
    if(H(u.l)+u.r>quarter.l) {++k;u=t-k*quarter;}
    if(H(u.l)+u.r< -quarter.l) {--k;u=t-k*quarter;}
    check(absmax(u)<=Q,"reduction");
    I c=1,s=1,m=-sq(u);
    for(int j=10;j>=1;--j){
        c=1+m*c*rat(1,(2*j)*(2*j-1));
        s=1+m*s*rat(1,(2*j)*(2*j+1));
    }
    // cos through degree 20 and sin through degree 21 on [-1,1].
    // Each Taylor remainder < 1/21! < 1/Q.
    c=c+I(-1,1);s=s*u+I(-1,1);
    for(int j=0;j<(k%4+4)%4;j++){I old=c;c=-s;s=old;}
    return {c,s};
}
struct V{I x,y,z;};
V operator+(V a,V b){return {a.x+b.x,a.y+b.y,a.z+b.z};}
V operator-(V a,V b){return {a.x-b.x,a.y-b.y,a.z-b.z};}
V operator*(V a,I t){return {a.x*t,a.y*t,a.z*t};}
I dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
I norm2(V a){return sq(a.x)+sq(a.y)+sq(a.z);}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
V rot(V a,CS t){return {a.x*t.c-a.y*t.s,a.x*t.s+a.y*t.c,a.z};}
using Jet=std::array<V,3>;
I coeff[2][3][19];
constexpr Z U=1000000000;
I invN=rat(2,31);
const I shear=rat(11,25);
I R, pitch, scale, h, slant, rise;
void setup(bool old){
    R=rat(old?2849087083:2849133300,U);
    pitch=rat(old?336954606:336988175,U);
    scale=I(1);
    invN=old?rat(2,31):rat(25,387);
    h=pitch*(old?rat(29,2):rat(362,25));slant=root(sq(R)+sq(h));
    rise=scale*h*turn*invN;
}

// Compute laboratory derivatives by repeatedly differentiating a moving frame.
Jet evaluate(int j,I u,int order){
    Jet f{},v{},out{};
    f[0].x=coeff[j][0][0];
    for(int k=1;k<=18;k++){
        auto [c,s]=trig(k*u);
        V term{coeff[j][0][k]*c,coeff[j][1][k]*s,coeff[j][2][k]*s};
        V next{-coeff[j][0][k]*s,coeff[j][1][k]*c,coeff[j][2][k]*c};
        f[0]=f[0]+term;
        f[1]=f[1]+next*k;
        if(order>=2){
            f[2]=f[2]-term*(k*k);
        }
    }
    for(int i=0;i<=order;i++){
        v[i]=V{-f[i].x,(h*f[i].y-R*f[i].z)/slant,
                      (R*f[i].y+h*f[i].z)/slant};
    }
    v[0].x=v[0].x+R;
    v[0].z=v[0].z+h*invN*u; v[1].z=v[1].z+h*invN;
    CS spin=trig(-u*invN);
    for(int n=0;n<=order;n++){
        out[n]=rot(v[0]*scale,spin);
        for(int i=0;i<order-n;i++){
            v[i]=v[i+1]+V{v[i].y,-v[i].x,0}*invN;
        }
    }
    return out;
}
struct Bounds{
    I speed=0, acc=0, osc=0, k2=0, length=0;
};
Bounds b[2];
I maxhi(I x,I y){return raw(max(x.r,y.r));}
constexpr int M=16384;
void geometry(int j,bool old){
    auto &z=b[j];
    z=Bounds{};
    I du=turn*rat(1,M);
    H slo=0,shi=0;
    const I c2=j?rat(1,4):I(4);
    for(int i=0;i<M;i++){
        I mid=turn*rat(2*i+1,2*M), all=I(fit(H(du.l)*i),fit(H(du.r)*(i+1)));
        auto [p,v,a]=evaluate(j,all,2);
        V vm=evaluate(j,mid,1)[1];
        I g2=norm2(v),g=root(g2), gm=root(norm2(vm));
        check(g.l>0,"regularity");
        I curv=norm2(cross(v,a))/(g2*g2*g2);
        check(curv.r<Q,"curvature");
        z.k2=maxhi(z.k2,curv);
        z.speed=maxhi(z.speed,g);
        z.acc=maxhi(z.acc,root(norm2(a)));
        z.osc=maxhi(z.osc,bound(p.z-scale*h*invN*all));
        // The degree-400 polynomial enclosure has frequencies below M.
        // Its period mean is the midpoint mean; see Section 7.
        check((10*g2).l>=c2.r && g2.r<=c2.l,"speed range");
        slo+=gm.l; shi+=gm.r;
        CS undo=trig(p.z/(scale*h));
        V w=rot(p,undo), dv=rot(v,undo);
        I sv=v.z-shear*(dv.y+w.x*v.z/(scale*h));
        I x=w.x-scale*R, y=w.y;
        I r2=sq(x)+sq(y);
        auto ref=trig(all);
        check(w.x.l>rat(4,5).r && sv.l>0,"shear");
        if(j==1){
            check(r2.r<rat(1,25).l,"inner side");
            check(v.z.l>rat(23,100).r && g.r<rat(46,100).l &&
                  rise.l>rat(197,100).r,"inner spacing");
        } else {
            check(r2.l>3*Q && (x*ref.c+y*ref.s).l>Q,"outer winding");
        }
    }
    z.length=turn*I(floorq(slo,M)-1,ceilq(shi,M)+1);
    std::cout<< (old?"original unscaled ":"revised ") <<(j?"inner":"outer")<<"\n";
    printI("length",z.length);printI("curvature squared upper",z.k2);
    printI("speed upper",z.speed);printI("acceleration upper",z.acc);
    check((2*rise-2*z.osc).l>2*Q,"distant turns");
}

// Reuse a dyadic center only when exact parameter and strand match.
using Key=std::tuple<int,int,int>;
std::map<Key,std::pair<V,V>> samples;
std::pair<V,V> center(int j,int i,int n){
    Key key{j,i,n};
    auto iter=samples.find(key);
    if(iter!=samples.end()) return iter->second;
    check(samples.size()<200000,"center budget");
    Jet jet=evaluate(j,turn*rat(2*i+1,2*n),1);
    return samples.emplace(key,std::make_pair(jet[0],jet[1])).first->second;
}
struct Move{CS angle; I dz; int k; bool opp;};
Move moveFor(int k,bool opp){
    I n=rat(2*k+int(opp),2);
    return {trig(-(n*turn*invN+(opp?pi:I(0)))),n*rise,k,opp};
}
V moved(V p,Move m){
    V ans=rot(p,m.angle);
    ans.z=ans.z+m.dz;
    return ans;
}
Z boxes=0;
int maxN=0;
void certify(int j,int l,int i,int t,int n,const Move& m){
    check(++boxes<12000000,"box budget");
    maxN=max(maxN,n);
    if(!m.opp && j==l){
        if(j==1) return; // Analytic rise test checked in geometry().
        Z span=std::abs(m.k*n+t-i)+1;
        if((b[j].speed*turn*rat(span,n)).r < pi.l) return;
    }
    I w=raw((turn*rat(1,2*n)).r);
    auto [p,v]=center(j,i,n);
    auto [q,u]=center(l,t,n);
    V r=p-moved(q,m);
    I d=norm2(r);
    if(d.l>=sq(2+(b[j].speed+b[l].speed)*w).r) return;
    // |r+e|^2 >= |r|^2+2r.e. Bound the linear term with the
    // two center velocities. Both position errors are <= A*w^2/2.
    I loss=2*w*(bound(dot(r,v))+bound(dot(r,rot(u,m.angle))))
              +root(d)*(b[j].acc+b[l].acc)*sq(w);
    if((d-loss).l>=4*Q) return;
    if(n>=(1<<20) || (d.r<4*Q && (j!=l || m.opp))){
        std::cerr<<"unresolved "<<j<<l<<" "<<m.opp<<" "<<m.k<<" "<<i<<" "<<t<<" "<<n<<" "<<d.l<<" "<<d.r<<"\n";
        check(false,"separation");
    }
    for(int x=0;x<=1;x++)for(int y=0;y<=1;y++)
        certify(j,l,2*i+x,2*t+y,n*2,m);
}

int main(int argc,char** argv){
    bool control=argc==2 && std::string_view(argv[1])=="--negative";
    check(control || argc==1,"usage");
    std::cout<<std::unitbuf;
    for(int j:{0,1}) for(int f:{0,1,2}) for(int k=(f==0?0:1);k<=18;k++){
        Z m=0;check(bool(std::cin>>m) && m>=-2000000000 && m<=2000000000,"input");
        coeff[j][f][k]=rat(m,U);
    }
    printI("pi",pi);
    // Apply integer increments only to the new model, restoring the inputs for the comparison.
    I base[2][3][19]{};
    for(int j:{0,1})for(int f:{0,1,2})for(int k=0;k<=18;k++)base[j][f][k]=coeff[j][f][k];
    if(!control) {
        std::cout<<"R3 BASELINE\n";
        // R3 opposite outer pair upper distance at its published scale.
        setup(false);
        R=rat(2849092083,U); pitch=rat(336954856,U);
        invN=rat(2,31); h=pitch*rat(29,2); slant=root(sq(R)+sq(h));
        rise=h*turn*invN;
        V p=evaluate(0,rat(289925,100000),1)[0];
        V q=moved(evaluate(0,rat(3384075,1000000),1)[0],moveFor(0,true));
        I witness=norm2(p-q);
        printI("R3 outer witness squared",witness);
        check(witness.r<rat(4000018,1000000).l,"R3 witness");
        geometry(0,false);geometry(1,false);
        I r3price=(b[0].length+b[1].length)*rat(1,2);
        I comparison=2*r3price/root(witness);
        printI("R3 scaled lower bound uses left endpoint",comparison);
        check(comparison.l>rat(6961966,1000000).r,"R3 strict comparison");
        std::cout<<"NEW PARAMETERS\n";
    }
    for(bool old:{false,true}){
        if(control && !old)continue;
        for(int j:{0,1})for(int f:{0,1,2})for(int k=0;k<=18;k++)coeff[j][f][k]=base[j][f][k];
        if(!old){
            coeff[0][0][0]=coeff[0][0][0]+rat(170000,U);
            coeff[0][0][1]=coeff[0][0][1]+rat(6801,U);
            coeff[0][0][2]=coeff[0][0][2]+rat(-170000,U);
            coeff[0][0][3]=coeff[0][0][3]+rat(9089,U);
            coeff[0][0][4]=coeff[0][0][4]+rat(94445,U);
            coeff[0][0][5]=coeff[0][0][5]+rat(89600,U);
            coeff[0][0][6]=coeff[0][0][6]+rat(-170000,U);
            coeff[0][1][1]=coeff[0][1][1]+rat(-170000,U);
            coeff[0][1][2]=coeff[0][1][2]+rat(98402,U);
            coeff[0][1][3]=coeff[0][1][3]+rat(-170000,U);
            coeff[0][1][4]=coeff[0][1][4]+rat(158375,U);
            coeff[0][1][5]=coeff[0][1][5]+rat(-65626,U);
            coeff[0][1][6]=coeff[0][1][6]+rat(163050,U);
            coeff[0][1][7]=coeff[0][1][7]+rat(-5667,U);
            coeff[0][2][1]=coeff[0][2][1]+rat(170000,U);
            coeff[0][2][2]=coeff[0][2][2]+rat(170000,U);
            coeff[0][2][3]=coeff[0][2][3]+rat(170000,U);
            coeff[0][2][4]=coeff[0][2][4]+rat(-13412,U);
            coeff[0][2][5]=coeff[0][2][5]+rat(39177,U);
            coeff[0][2][6]=coeff[0][2][6]+rat(-25462,U);
            coeff[0][2][7]=coeff[0][2][7]+rat(32622,U);
            coeff[1][0][0]=coeff[1][0][0]+rat(-1488,U);
            coeff[1][0][1]=coeff[1][0][1]+rat(19515,U);
            coeff[1][0][2]=coeff[1][0][2]+rat(34270,U);
            coeff[1][0][3]=coeff[1][0][3]+rat(-33784,U);
            coeff[1][0][4]=coeff[1][0][4]+rat(3345,U);
            coeff[1][0][5]=coeff[1][0][5]+rat(74937,U);
            coeff[1][0][6]=coeff[1][0][6]+rat(24777,U);
            coeff[1][1][1]=coeff[1][1][1]+rat(-170000,U);
            coeff[1][1][2]=coeff[1][1][2]+rat(170000,U);
            coeff[1][1][3]=coeff[1][1][3]+rat(170000,U);
            coeff[1][1][4]=coeff[1][1][4]+rat(-49140,U);
            coeff[1][1][5]=coeff[1][1][5]+rat(-22231,U);
            coeff[1][1][6]=coeff[1][1][6]+rat(-73071,U);
            coeff[1][1][7]=coeff[1][1][7]+rat(-7659,U);
            coeff[1][2][1]=coeff[1][2][1]+rat(-170000,U);
            coeff[1][2][2]=coeff[1][2][2]+rat(-170000,U);
            coeff[1][2][3]=coeff[1][2][3]+rat(-65134,U);
            coeff[1][2][4]=coeff[1][2][4]+rat(58591,U);
            coeff[1][2][5]=coeff[1][2][5]+rat(170000,U);
            coeff[1][2][6]=coeff[1][2][6]+rat(-132715,U);
            coeff[1][2][7]=coeff[1][2][7]+rat(15481,U);
        }
        setup(old);
        geometry(0,old);geometry(1,old);
        if(control){
            // Old unscaled outer strands are too close. The box around
            // the witness must be rejected as a pair of distinct strands.
            certify(0,0,30237,35298,65536,moveFor(0,true));
            check(false,"negative control accepted");
        }
        I price=(b[0].length+b[1].length)*rat(1,2);
        printI("body cost",price);
        if(!old){
            check(price.r<=7838459279528379LL,"body cost ceiling");
        }else{
            V p=evaluate(0,rat(28990218,10000000),1)[0];
            V q=moved(evaluate(0,rat(33841635,10000000),1)[0],moveFor(0,true));
            I gap=norm2(p-q);
            printI("old outer witness squared",gap);
            I lower=price*2/root(gap);
            printI("old cost lower endpoint applies",lower);
            check(gap.r<=4503576253236835LL && price.l>=7838493654245587LL && lower.l>=7838513995608793LL,"old comparison");
            Jet inner=evaluate(1,0,2);
            check(norm2(cross(inner[1],inner[2])).l>0,"inner bend");
        }
        samples.clear();boxes=0;maxN=0;
        for(bool opp:{false,true}) for(int j:{0,1}) for(int l:{0,1}){
            if(old && !j && !l) continue;
            if(!opp && j && l) continue;
            for(int k=-3;k<=3;k++){
                auto m=moveFor(k,opp);
                for(int i=0;i<32;i++) for(int t=0;t<32;t++) certify(j,l,i,t,32,m);
            }
        }
        std::cout<<"boxes "<<boxes<<" max dyadic denominator "<<maxN<<" samples "<<samples.size()<<"\n";
    }
    std::cout<<"PASS\n";
}
