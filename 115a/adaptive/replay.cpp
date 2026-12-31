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
        insist(q==2875 && m==1000000000 && n==109023);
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
    for(int j:{10,9,6,5,2,1}){
        Batch y(x.size());
        for(size_t i=0;i<x.size();i++){
            int r[12];for(int k=0;k<12;k++)r[k]=(twelve.words[i]>>(4*k))&15;
            int a=r[j],b=r[j+1];
            int side=(j%4==2?b:a);
            int rate=(side>=2&&count(r,r+12,side)==1?h.q:3160);
            int m=(b==0)?a:0,n=(b==1)?a:1;
            for(int &c:r)if(c==b)c=a;
            int t=m==n?-1:twelve.map.find(norm_raw(r,12,m,n));
            insist((t<0)==(m==n));
            for(int k=0;k<19;k++)y[i][k]=((10000-rate)*x[i][k]+(t<0?0:rate*x[t][k]))/10000;
        }
        x.swap(y);
    }
    // Build the extra simultaneous transfer from the six labelled merge
    // maps, in reverse side order, reading eligibility before any join.
    {
        array<vector<int>,6> link;
        for(int l=0;l<6;l++)link[l].resize(x.size());
        vector<unsigned char> select(x.size());
        for(int i=0;i<int(x.size());i++){
            int a[12];for(int k=0;k<12;k++)a[k]=(twelve.words[i]>>(4*k))&15;
            for(int t=0;t<3;t++){
                int v=4*t+2;
                if(a[v]==a[v+1]||a[v]==a[v-1])continue;
                if(a[v]>=2&&count(a,a+12,a[v])==1)continue;
                select[i]|=3<<(2*t);
            }
            for(int l=0;l<6;l++){
                int r[12];copy(a,a+12,r);
                int pos=4*(l/2)+2,old=r[pos],now=r[pos+(l%2?1:-1)];
                int m=(old==0?now:0),n=(old==1?now:1);
                for(int &v:r)if(v==old)v=now;
                int t=(m==n?-1:twelve.map.find(norm_raw(r,12,m,n)));
                insist((t<0)==(m==n));
                link[l][i]=t;
            }
        }
        Batch y(x.size());
        for(int i=0;i<int(x.size());i++){
            if(!select[i]){y[i]=x[i];continue;}
            int id[64],n=1;ll prob[64],sum=1;id[0]=i;prob[0]=1;
            for(int l=5;l>=0;l--)if((select[i]>>l)&1){
                int m=n;sum*=400;
                for(int j=0;j<m;j++){
                    int v=link[l][id[j]];
                    if(v>=0){id[n]=v;prob[n++]=11*prob[j];}
                    prob[j]*=389;
                }
            }
            array<BIG,19> val{};
            for(int j=0;j<n;j++)
                for(int k=0;k<19;k++)val[k]+=BIG(prob[j])*x[id[j]][k];
            for(int k=0;k<19;k++)y[i][k]=ll(val[k]/sum);
        }
        x.swap(y);
    }
    vector<char> seen(x.size());
    Poly worst;worst.fill(20*SCALE);int n=0,ok=0;
    for(int i=0;i<int(x.size());i++)if(!seen[i]){
        Poly total{};n++;
        for(int r:{0,4,8})for(int direction:{-1,1}){
            int w[12];
            for(int j=0;j<12;j++)w[j]=15&(twelve.words[i]>>(4*((12+r+j*direction)%12)));
            int k=twelve.map.find(norm_raw(w,12,0,1));insist(k>=0);seen[k]=1;
            for(int j=0;j<=18;j++)total[j]+=x[k][j];
        }
        if(!one_gap(twelve.words[i]))continue;
        ok++;
        for(int j=0;j<=18;j++)worst[j]=min(worst[j],total[j]);
    }
    cout<<"p "<<h.p<<" side "<<h.sign<<" orbits "<<n<<" cofacial "<<ok<<" six-image minima (units 1e-13 after dividing by dv)"<<endl;
    for(auto v:worst)cout<<v<<" ";
    cout<<endl;insist(n==648906 && ok==328066 && *min_element(worst.begin(),worst.end())>20000);
    cout<<"COFACIAL REPLAY PASS "<<name<<endl;
}
int main(int argc,char**argv){insist(argc>1);for(int i=1;i<argc;i++)replay(argv[i]);}
