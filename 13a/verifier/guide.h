// Choice of the next path. Floating estimates can alter search efficiency
// only. Clip in a rotation plane for a guessed hull and order by radius.
static double dot(D2 a,D2 b){return a.x*b.x+a.y*b.y;}
static D2 cmul(D2 p,D2 n){return {p.x*n.x+p.y*n.y,p.x*n.y-p.y*n.x};}
static double det2(D2 a,D2 b){return a.x*b.y-b.x*a.y;}
static D2 plus2(D2 a,D2 b){return {a.x+b.x,a.y+b.y};}
static D2 times(D2 a,double x){return {a.x*x,a.y*x};}
struct Priority{
    struct Test{int i,j,k;double a,b,c;};
    int n;vector<Test> use;
    D2 h[31];
    explicit Priority(const Relax& l){
        D2 p[31];int a[64];n=l.hull(p,a);
        if(n<3||n>31)return;
        double area=0,proj[31];
        for(int i=0;i<n;i++){
            D2 u=p[a[i]],v=p[a[(i+1)%n]];
            h[i]={v.y-u.y,u.x-v.x};
            proj[i]=dot(u,h[i]);area+=proj[i];
        }
        double gap=.76*max(0.,q-area);
        for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){
            double x=det2(h[j],h[k]),y=det2(h[k],h[i]),z=det2(h[i],h[j]);
            if(min({x,y,z})<0)continue;
            double d=x*proj[i]+y*proj[j]+z*proj[k]+max({x,y,z})*gap;
            if(d>1.e-15)use.push_back({i,j,k,x/d,y/d,z/d});
        }
    }
    void rank(TestPath& t)const{
        t.witness=t.miss;t.rank=10;
        if(use.empty())return;
        D2 xy[15];
        for(int i=0;i<t.n;i++)xy[i]={double(t.p[i].x)/W,double(t.p[i].y)/W};
        D2 b[96]={{-2,-2},{2,-2},{2,2},{-2,2}},g[96];
        int m=4;
        for(int s=0;s<36&&m;s++){
            D2 p=b[0];double r=dot(p,p);
            for(int i=1;i<m;i++)if(double v=dot(b[i],b[i]);v>r){r=v;p=b[i];}
            D2 w[31];double v[31];
            for(int i=0;i<n;i++){
                D2 dir=cmul(p,h[i]);int pos=0;v[i]=dot(xy[0],dir);
                for(int j=1;j<t.n;j++)if(double a=dot(xy[j],dir);a>v[i]){pos=j;v[i]=a;}
                w[i]=cmul(xy[pos],h[i]);
            }
            const Test* h0=nullptr;double val=1.0000003;
            for(auto& z:use){
                double a=z.a*v[z.i]+z.b*v[z.j]+z.c*v[z.k];
                if(a>val){val=a;h0=&z;}
            }
            if(!h0||s==35){
                if(!isfinite(r)||!isfinite(p.x)||!isfinite(p.y))return;
                t.rank=r;
                double a=atan2(p.y,p.x);
                if(a<0)a+=2*M_PI;
                int d=min(3,max(0,int(a*(2/M_PI))));
                t.witness=d*U+max(0,min(int(U)-1,int(U*tan((a-d*M_PI/2)/2))));
                return;
            }
            const auto& z=*h0;
            D2 L=plus2(plus2(times(w[z.i],z.a),times(w[z.j],z.b)),times(w[z.k],z.c));
            int count=0;
            if(m>46)return;
            for(int i=0,j=m-1;i<m;j=i++){
                double x=dot(L,b[j])-1,y=dot(L,b[i])-1;
                if((x>0)!=(y>0))g[count++]=plus2(times(b[j],y/(y-x)),times(b[i],x/(x-y)));
                if(y<=0)g[count++]=b[i];
            }
            m=count;copy_n(g,m,b);
        }
    }
};
