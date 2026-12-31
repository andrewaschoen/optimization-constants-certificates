// Independent replay adapter. Include a copy of Pantano's published engine
// with the OpenMP header and pragmas removed. No optimizer is called.
#include "serial.hpp"
#include <stdexcept>
using BIG=__int128;
using ll=long long;
using Poly=array<ll,19>;
using Batch=vector<Poly>;
using SET=set<Coord>;
constexpr ll SCALE=10000000000000LL, Q0=100000000;
const BIG DEN=BIG(Q0)*Q0*Q0;
void insist(bool q){if(!q)throw runtime_error("check failed");}
struct Side {
    int p,r,q,m,n,sign;
    ll prob[2][5];
    BIG du,dv;
    Side(istream &f){
        insist(bool(f>>p>>r>>q>>m>>n));
        insist(p>=52435000 && p<=52448600 && r>=80780000 && r<=80800000);
        insist(q==3300 && m==1000000000 && n==109023);
        BIG a=p,b=r;
        BIG u[2]={b*b*Q0,a*(Q0*Q0+a*(Q0-a))},v[2]={b*b*b,a*a*(3*Q0-2*a)};
        du=u[1]-u[0];dv=v[1]-v[0];insist(du>0 && 2*du<dv);
        for(int s=0;s<2;s++){
            BIG e=DEN-3*u[s]+2*v[s],single=u[s]-v[s];
            insist(e>0 && single>0 && v[s]>0);
            insist(3*u[s]<DEN+2*v[s] && 3*u[s]<2*DEN);
            prob[s][0]=e*SCALE/DEN;prob[s][4]=v[s]*SCALE/DEN;
            for(int j=1;j<=3;j++)prob[s][j]=single*SCALE/DEN;
        }
        BIG c=3*(u[0]*SCALE/DEN)*(u[1]*SCALE/DEN)-(v[0]*SCALE/DEN)*(v[1]*SCALE/DEN)-BIG(SCALE)*SCALE;
        insist(c>10*SCALE || c< -10*SCALE);
        sign=c<0?1:-1;
    }
};
// This alternative propagates normalized Bernstein coefficients of
// -sigma L/dv, using integer truncation toward zero and an absolute error budget.
void grow(const Side& h,Batch& x,SET& V,vector<Coord> add,int& d){
    for(auto a:add)insist(V.insert(a).second);
    auto tr=build_transfer_spec(V,add);
    vector<array<ll,2>> m(tr.K);
    for(int s=0;s<=tr.deg_inc;s++){
        for(int k=0;k<tr.K;k++)for(auto [i,j]:tr.contrib[k]){
            ll u=h.prob[tr.is_A[0]?s:1][i];
            if(add.size()==2)u=BIG(u)*h.prob[tr.is_A[1]?s:1][j]/SCALE;
            m[k][s]+=u;
        }
        ll sum=0;for(auto t:m)sum+=t[s];
        insist(sum<=SCALE && sum>SCALE-100);
    }
    int D=d+tr.deg_inc;
    insist(D<=18 && x.size()==get_words(tr.nVm).words.size());
    Batch z(get_words(tr.nV).words.size());
    for(int i=0;i<int(z.size());i++){
        BIG num[19]{};
        for(int k=0;k<tr.K;k++){
            int t=tr.J[i*tr.K+k];
            if(t<0)continue;
            auto a=m[k][0],b=m[k][1];
            for(int j=0;j<=d;j++){
                BIG v=x[t][j];
                if(!tr.deg_inc)num[j]+=v*a;
                else {num[j]+=v*a*(D-j);num[j+1]+=v*b*(j+1);}
            }
        }
        for(int j=0;j<=D;j++){
            BIG yn=num[j]/((tr.deg_inc?D:1)*SCALE);
            insist(yn>=-2*SCALE && yn<=2*SCALE);
            z[i][j]=ll(yn);
        }
    }
    z.swap(x);d=D;
}
// After merging the marks, every other block must occur in a
// single cyclic gap between successive occurrences of the merged block.
bool one_gap(uint64_t w){
    int start=0;while(((w>>(4*start))&15)>1)start++;
    int gap[16]={},g=0;
    for(int i=0;i<12;i++){
        int t=15&(w>>(4*((start+i)%12)));
        if(t<2)g++;
        else if(gap[t] && gap[t]!=g)return false;
        else gap[t]=g;
    }
    return true;
}
void replay(const string& name){
    ifstream f(name);Side h(f);
    SET V{{4,-2}};
    Batch x;
    for(uint64_t w:get_words(3).words){
        bool spare=false;
        for(int i=0;i<3;i++)if(((w>>(4*i))&15)>=2)spare=true;
        Poly p{};
        p[0]=h.sign*SCALE*(spare?-h.du:h.dv-2*h.du)/h.dv;
        x.push_back(p);
    }
    int d=0;
    const vector<vector<Coord>> path={
      {{5,-1}},{{2,-1}},{{4,1}},{{1,1},{2,2}},{{7,-2}},{{5,-4}},
      {{7,-5},{8,-4}},{{5,2}},{{7,1},{8,-1}},{{8,-7}}};
    for(auto a:path)grow(h,x,V,a,d);
    insist(d==5 && V.size()==14 && x.size()==218790);
    const auto &ten=get_words(10);
    vector<int> used(ten.words.size());
    for(int e=0;e<h.n;e++){
        uint64_t w;ll a,b,c;insist(bool(f>>hex>>w>>dec>>a>>b>>c));
        insist(a>=-h.m && a<=h.m && b>=-h.m && b<=h.m && c>=-h.m && c<=h.m);
        int raw[10];for(int j=0;j<10;j++)raw[j]=15&(w>>(4*((13-j)%10)));
        int i=ten.map.find(w),k=ten.map.find(norm_raw(raw,10,0,1));
        insist(i>=0 && k>=0 && i!=k && !used[i] && !used[k]);used[i]=used[k]=1;
        for(int j=0;j<=5;j++){
            // E[c_R] for R hypergeometric with j successes, sample 2 from 5.
            BIG y=(5-j)*(4-j)*a+2*j*(5-j)*b+j*(j-1)*c;
            ll delta=y*SCALE/(20LL*h.m);x[i][j]+=delta;x[k][j]-=delta;
        }
    }
    string more;insist(!(f>>more));
    const vector<vector<Coord>> rest={
      {{7,-8}},{{4,-5},{5,-7}},{{2,-4},{1,-2}},{{-1,2}},{{-2,1},{-1,-1}}};
    SET S=V;for(auto a:rest)for(auto z:a)S.insert(z);
    auto ports=boundary_walk(S);
    set<Port> todo(ports.begin(),ports.end());insist(todo.size()==12);
    auto coins=[&](){
        auto u=boundary_walk(V);int b=u.size();
        for(int j=0;j<b;j++)if(todo.erase(u[j])){
            vector<int32_t> tab;build_del_map(b,j,tab);
            bool a=cell_sign(u[j].y)==1;
            int D=d+int(a);insist(D<=18);
            Batch y(x.size());
            for(size_t i=0;i<x.size();i++){
                int dst=tab[i];
                auto mass=[&](int k,int side){
                    BIG s=BIG(h.prob[side][4])*x[i][k];
                    if(dst>=0)s+=BIG(h.prob[side][1])*x[dst][k];
                    return s;
                };
                for(int k=0;k<=D;k++){
                    BIG value=0;
                    if(!a)value=3*mass(k,1)/(2*SCALE);
                    else{
                        if(k<D)value+=mass(k,0)*(D-k);
                        if(k>0)value+=mass(k-1,1)*k;
                        value=3*value/(2*D*SCALE);
                    }
                    insist(value>=-2*SCALE && value<=2*SCALE);
                    y[i][k]=ll(value);
                }
            }
            y.swap(x);d=D;
        }
    };
    coins();
    for(auto a:rest){grow(h,x,V,a,d);coins();}
    insist(todo.empty() && d==18 && V==S);
    auto &twelve=get_words(12);
    insist(x.size()==3879876);
    // Marked words have ordered positions, with contact labels stored as nibbles.
    // Average symmetry images before merging. No integer division at this step.
    vector<char> seen(x.size());
    vector<int> vtx;
    int n=0,ok=0;
    for(int i=0;i<int(x.size());i++)if(!seen[i]){
        int image[6],t=0;Poly total{};n++;
        for(int r:{0,4,8})for(int direction:{-1,1}){
            int w[12];
            for(int j=0;j<12;j++)w[j]=15&(twelve.words[i]>>(4*((12+r+j*direction)%12)));
            int k=twelve.map.find(norm_raw(w,12,0,1));insist(k>=0);seen[k]=1;image[t++]=k;
            for(int j=0;j<=18;j++)total[j]+=x[k][j];
        }
        if(!one_gap(twelve.words[i]))continue;
        ok++;vtx.push_back(i);
        for(int k:image){seen[k]=2;x[k]=total;}
    }
    // Each raw merge is a labelled map. The flags of all six edges are
    // frozen on the original word, independent of the intermediate states.
    vector<array<int,6>> link(x.size());
    for(int i=0;i<int(x.size());i++)if(seen[i]==2){
        for(int l=0;l<6;l++){
            int r[12];for(int j=0;j<12;j++)r[j]=(twelve.words[i]>>(4*j))&15;
            int j=4*(l/2)+1+l%2;
            int a=r[j],b=r[j+1],m=(b==0)?a:0,u=(b==1)?a:1;
            for(int &c:r)if(c==b)c=a;
            int t=m==u?-1:twelve.map.find(norm_raw(r,12,m,u));
            insist((t<0)==(m==u) && (t<0||seen[t]==2));
            link[i][l]=t;
        }
    }
    using R25=array<ll,25>;
    R25 worst;worst.fill(20*SCALE);
    for(int i:vtx){
        int r[12],q[6];
        for(int j=0;j<12;j++)r[j]=(twelve.words[i]>>(4*j))&15;
        auto free_port=[&](int a){return a>=2&&count(r,r+12,a)==1;};
        for(int s=0;s<3;s++){
            int c=4*s+2;
            bool extra=!free_port(r[c])&&r[c]!=r[c-1]&&r[c]!=r[c+1];
            q[2*s]=free_port(r[c-1])?(extra?316:288):(extra?347:316);
            q[2*s+1]=free_port(r[c+1])?(extra?316:288):(extra?347:316);
        }
        auto recur=[&](auto&& self,int l,int v)->R25{
            R25 result{};
            if(v<0)return result;
            if(l<0){copy(x[v].begin(),x[v].end(),result.begin());return result;}
            R25 a=self(self,l-1,v);
            int w=link[v][l];
            R25 b=(w==v?a:self(self,l-1,w));
            int degree=19+l;
            // The old rows have scale 10^13 and magnitude at most 12 units.
            // Each numerator is bounded by 24*1000*12*10^13 < 2^62.
            for(int j=0;j<=degree;j++){
                ll acc=(degree-j)*(670*a[j]+330*b[j]);
                if(j)acc+=j*((1000-q[l])*a[j-1]+q[l]*b[j-1]);
                result[j]=acc/(degree*1000);
            }
            return result;
        };
        R25 val=recur(recur,5,i);
        for(int j=0;j<=24;j++)worst[j]=min(worst[j],val[j]);
    }
    cout<<"p "<<h.p<<" side "<<h.sign<<" orbits "<<n<<" cofacial "<<ok<<" six-image minima (units 1e-13 after dividing by dv)"<<endl;
    for(auto v:worst)cout<<v<<" ";
    cout<<endl;insist(n==648906 && ok==328066 && *min_element(worst.begin(),worst.end())>20000);
    cout<<"COFACIAL REPLAY PASS "<<name<<endl;
}
int main(int argc,char**argv){insist(argc>1);for(int i=1;i<argc;i++)replay(argv[i]);}
