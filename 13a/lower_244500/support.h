// Spatial certificates. Integrated supports have scale W^2.
const Z W=Z(1)<<21,U=4096,C=Z(1)<<20;
static Z l1(P a){return abs(a.x)+abs(a.y);}
static P right(P a){return {a.y,-a.x};}
static Z proj(P a,P b){return small(a.dot(b));}
static Z det(P a,P b){return small(a.det(b));}
static Z ceilrt(I a){
    need(0<=a&&a<(I(1)<<110));
    Z t=Z(sqrt(double(a)))+8;
    need(t>0&&I(t)*t>=a);
    while(t&&I(t-1)*(t-1)>=a)--t;
    return t;
}
static Z downrt(I a){Z x=ceilrt(a);return I(x)*x>a?x-1:x;}
struct Mark {P p;int id;};
static vector<Mark> hull_of(vector<Mark>& v){
    sort(v.begin(),v.end(),[](Mark a, Mark b){return a.p.x==b.p.x?a.p.y<b.p.y:a.p.x<b.p.x;});
    vector<Mark> m;
    for(int t=0;t<2;t++){
        auto start=m.size();
        for(auto a:v){
            while(m.size()>start+1){
                P b=m[m.size()-2].p;
                if((m.back().p-b).det(a.p-b)>0)break;
                m.pop_back();
            }
            m.push_back(a);
        }
        if(!m.empty())m.pop_back();
        reverse(v.begin(),v.end());
    }
    return m;
}
static Z low(const Point& v,P a){
    I r=v.p.dot(a)-I(v.e)*l1(a);
    for(auto t:v.a)r-=mag(t.dot(a));
    return small(downdiv(r,S/W));
}
static Z along(const Z* a,const Z* b,int m){
    Z z=0;
    for(int i=0;i<m;i++)if(a[i]>=0)z=max(z,b[i]);
    for(int i=0;i<m;i++)if(a[i]<0&&b[i]>z)for(int j=0;j<m;j++)if(a[j]>0){
        I t=I(b[i])*a[j]-I(b[j])*a[i];
        if(t>0)z=max(z,small(t/(I(a[j])-a[i])));
    }
    return z;
}
struct Budget{
    int n;
    P N[31];Z H[31],M[31],B[31],E[31],res[31];
    Z avail,excess,R;
    Z send[31][2][31],reach[31][2];
    I pairwise[31][31][2];
    struct Facet{int i,j,k;Z a,b,c;I limit;};
    vector<Facet> rows;
    bool inner(const Relax& l){
        vector<Mark> v;
        for(int i=0;i<l.b.count;i++){
            P p=l.h.w[i].p;
            v.push_back({{p.x/(S/W),p.y/(S/W)},i});
        }
        auto m=hull_of(v);
        if(m.size()<3||m.size()>31)return false;
        n=int(m.size());
        for(int i=0;i<n;i++){
            int j=(i+1)%n;
            N[i]=right(m[j].p-m[i].p);
            H[i]=min(low(l.h.w[m[i].id],N[i]),low(l.h.w[m[j].id],N[i]));
        }
        v.clear();
        for(int i=0;i<n;i++)for(int j=0;j<i;j++){
            I d=N[i].det(N[j]);if(!d)continue;
            Z a=H[i]-l1(N[i]),b=H[j]-l1(N[j]);
            I x=(I(a)*N[j].y-I(b)*N[i].y)/d,y=(I(b)*N[i].x-I(a)*N[j].x)/d;
            if(mag(x)>W||mag(y)>W)continue;
            P p{Z(x),Z(y)};int k=0;
            while(k<n&&p.dot(N[k])<=H[k])++k;
            if(k==n)v.push_back({p,0});
        }
        m=hull_of(v);if(m.size()<3||m.size()>31)return false;
        n=int(m.size());
        avail=small(updiv(I(num)*W*W,den));
        for(int i=0;i<n;i++){
            int j=(i+1)%n;
            N[i]=right(m[j].p-m[i].p);
            H[i]=proj(m[i].p,N[i]);avail-=H[i];
            for(int k=0;k<n;k++)if(k!=i&&k!=j&&proj(m[k].p,N[i])>=H[i])return false;
        }
        return avail<=(Z(1)<<40);
    }
    Z receive(int i,int j,Z z,Z L)const{
        if(!L||!M[j])return 0;
        Z D=abs(det(N[i],N[j])),d=min(E[i],B[i]);
        need(D>0&&z>0&&z<=33*C);
        Z a=B[i]?min((res[i]+3)/4,small(updiv(I(B[i]-d)*(B[i]-d),4*B[i]))):0;
        I t=I(z)*D;
        const Z F=Z(1)<<23;
        double q0=double(t)/C,h=q0+d;
        Z f=max(Z(0),min(F,Z(2*F*q0/(h+sqrt(h*h+4*a*q0)))));
        auto valid=[&](Z v){return I(v)*(I(F)*d+I(v)*a)*C<=t*F*(F-v);};
        if(!valid(f))--f;
        need(f>=0&&valid(f));
        return small(min({I(32)*C,I(L)*C/D,I(M[j])*C*f/(I(D)*F)}));
    }
    void tighten(int i){
        Z r=res[i],e=E[i];
        Z add=(r+ceilrt(I(r)*(r+4*e))+1)/2;
        B[i]=min(B[i],e+add);
    }
    void charge(const Relax& l){
        Mix w=l.weights();
        R=avail;
        if(w.w)R=small(min<I>(avail,max<I>(0,updiv(w.slack(l.n)+w.credit,w.w*(S/(W*W))))));
        Z lower[31][31];excess=avail;
        for(int i=0;i<n;i++){
            M[i]=E[i]=0;
            for(int k=0;k<l.b.count;k++){
                auto& p=l.h.w[k];
                lower[i][k]=low(p,N[i])-H[i];
                M[i]=max(M[i],lower[i][k]);
                E[i]=max(E[i],-low(p,{-N[i].x,-N[i].y})-H[i]);
            }
            excess-=M[i];E[i]=min(E[i],avail);
        }
        if(excess<0)return;
        for(int i=0;i<n;i++){
            B[i]=excess+M[i];res[i]=R;tighten(i);
            for(int d=0;d<2;d++){
                int j=(i+n+2*d-1)%n;
                reach[i][d]=along(lower[i],lower[j],l.b.count);
                need(reach[i][d]<=M[j]);
            }
        }
        for(int round=0;round<2;round++){
            for(int u=0;u<n;u++)for(int i=0;i<n;i++)for(int d=0;d<2;d++){
                int j=(i+n+2*d-1)%n;
                send[i][d][u]=u==0?0:receive(i,j,u==1?C/2:C+send[j][d][u-2],reach[i][d]);
            }
            if(!round)for(int i=0;i<n;i++){
                Z k=C+send[i][0][n-1]+send[i][1][n-1];
                res[i]=small(updiv(I(R)*C,k));tighten(i);
            }
        }
    }
    I bound(int i,int j,int k,Z a,Z b,Z c)const{
        Z m=max({a,b,c});
        if(!m)return 0;
        I t=min(I(a)*B[i]+I(b)*B[j]+I(c)*B[k],
                I(m)*excess+I(a)*M[i]+I(b)*M[j]+I(c)*M[k]);
        int idx[3]={i,j,k};Z w[3]={a,b,c},K[3],x[3],base=0;
        double v=0;
        for(int r=0;r<3;r++)if(w[r]){
            int h=idx[r],l=n,u=n;
            for(int s=0;s<3;s++)if(w[s]&&s!=r){
                l=min(l,(h+n-idx[s])%n);u=min(u,(idx[s]+n-h)%n);
            }
            need(l>0&&u>0);
            K[r]=C+send[h][0][l-1]+send[h][1][u-1];
            x[r]=small(updiv(I(w[r])*C,m));
            base=max(base,(C*x[r]+K[r]-1)/K[r]);
            v+=double(x[r])*x[r]*E[h]*C/K[r];
        }
        // Propose one multiplier. Only the integer price below has force.
        double s=.5*(base+sqrt(double(base)*base+v/max(Z(1),R)));
        Z lambda=max(base,Z(min(512.*C,s)));
        I price=I(R)*lambda;
        for(int r=0;r<3;r++)if(w[r]){
            Z f=min(Z(1)<<30,lambda*K[r]/C);
            need(x[r]<=f);
            price+=I(2)*(f-downrt(I(f)*(f-x[r])))*E[idx[r]];
        }
        return min(t,updiv(price*m,C));
    }
    void prices(){
        rows.clear();
        for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
            for(int t=0;t<2;t++){
                Z a=t?N[i].x:N[i].y,b=t?N[j].x:N[j].y;
                if(I(a)*b>0||(!a&&!b))continue;
                pairwise[i][j][t]=bound(i,j,i,abs(b),abs(a),0);
            }
            for(int k=j+1;k<n;k++){
                Z a=det(N[j],N[k]),b=det(N[k],N[i]),c=det(N[i],N[j]);
                if(min({a,b,c})<0||!(a|b|c))continue;
                I limit=I(a)*H[i]+I(b)*H[j]+I(c)*H[k]+bound(i,j,k,a,b,c);
                need(limit>=0);
                limit+=I(a)*l1(N[i])+I(b)*l1(N[j])+I(c)*l1(N[k]);
                rows.push_back({i,j,k,a,b,c,limit});
            }
        }
    }
};
