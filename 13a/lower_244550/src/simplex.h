template<int N> inline void kernel_solve(){
  // The pivot search uses double precision only to propose nonnegative
  // combinations or a split. All accept/reject tests retain integer checks.
  auto dot=[](const double *p,const double *q){
    double sum=0;
    #pragma omp simd reduction(+:sum)
    for(int j=0;j<=N;j++)sum+=p[j]*q[j];
    return sum;
  };
  while(1){
   fill_n(y,N+1,0.);
   for(int i=0;i<=N;i++){
    double v=r[idx[i]].v;
    #pragma omp simd
    for(int j=0;j<=N;j++) y[j]+=v*u[i][j];
   }
   if(y[N]>q+2e-10 || ++pivot>90) return;
   int t=-1;double mv=2e-12;
   for(int i=0;i<N;i++){
    double v=abs(y[i])-1.;
    if(v>mv)mv=v,t=2*i+(y[i]<0);
   }
   for(int i=2*N;i<k;i++){
    auto &a=r[i];double v=a.v-dot(a.g,y);
    if(v>mv)mv=v,t=i;
   }
   if(t==-1)return;
   double d[16],w=1e25;int h=-1;
   if(t<2*N){
    int c=t/2;double sign=t%2?1.:-1.;
    for(int i=0;i<=N;i++)d[i]=u[i][c]*sign;
   }else for(int i=0;i<=N;i++)d[i]=dot(u[i],r[t].g);
   for(int i=0;i<=N;i++)if(d[i]>1e-11&&x[i]<d[i]*w)h=i,w=x[i]/d[i];
   if(h<0)return;
   double inv=1/d[h];
   #pragma omp simd
   for(int j=0;j<=N;j++)u[h][j]*=inv;
   for(int i=0;i<=N;i++)if(i!=h){
    #pragma omp simd
    for(int j=0;j<=N;j++)u[i][j]-=d[i]*u[h][j];
    x[i]=max(0.,x[i]-d[i]*w);
   }
   idx[h]=t;x[h]=w;
  }
 }
 void solve(){
   if(n==15)kernel_solve<15>();
   else if(n==12)kernel_solve<12>();
   else {require(n==9);kernel_solve<9>();}
 }
