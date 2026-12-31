'use strict';
// One boundary point, no search. Pass the four pinned source lines to verify().
function verify(source) {
  const ok = (test,what) => { if (!test) throw new Error(String(what)) };
  const abs = n => n<0n ? -n : n;
  const sum = xs => xs.reduce((a,b)=>a+b,0n);
  const line=source.trimEnd().split('\n');
  ok(line.length===4 && line[0].startsWith('noncomputable def coef : List Int := [') &&
    line[3].startsWith('noncomputable def gaps : List Nat := ['),'witness fields');
  const coeff = line[0].split('[')[1].slice(0,-1).split(', ').map(term=>{
    const [,which,n] = /^Int\.(negSucc|ofNat) ([0-9]+)$/.exec(term);
    return which==='negSucc' ? -1n-BigInt(n) : BigInt(n)
  });
  const gaps=line[3].split('[')[1].slice(0,-1).split(', ').map(BigInt);
  const Z=2n**147n;
  ok(coeff.length===448 && coeff.every(x=>abs(x)<12000n*Z),'controls');
  ok(gaps.length===64 && gaps.every((x,k)=>x===[1n,3n,3n,1n][k%4]),'partition');
  coeff.push(0n);
  const D=10n**55n, A=190519n, B=800000n;
  const atan = q => {
    let t=0n;
    for(let j=1n;j<=83n;j+=2n) t+=(j%4n===1n?1n:-1n)*(D/(j*q**j));
    return t
  };
  const pi=16n*atan(5n)-4n*atan(239n), eps=900n;
  const R=55065452511465668945549253472745673n*10n**20n, U=R+10n**20n;
  ok(200000n*(pi+eps)*R*R<A*D**3n && A*D**3n<200000n*(pi-eps)*U*U,'r');
  let C=D,S=A*D/B, c=C,s=S;
  for(let j=2n;j<=44n;j+=2n){
    c=-c*A*A/(j*(j-1n)*B*B); s=-s*A*A/(j*(j+1n)*B*B); C+=c; S+=s
  }
  let E=[D,0n],m=0n, mass=0n, moment=0n, h=[0n,0n,0n];
  for(let k=0;k<64;k++){
    const w=gaps[k], L=E;
    let V=coeff.slice(7*k,7*k+8);
    mass+=w*sum(V); moment+=w*(m+w)**3n*sum(V.map(abs));
    for(let p=0n;p<w;p++) E=[(E[0]*C-E[1]*S)/D,(E[0]*S+E[1]*C)/D];
    for(let j=0n;j<=7n;j++){
      const d=(j%4n<2n?1n:-1n)*B**(j+1n)*A**(7n-j)*(3n**7n/w**j);
      const endpoint=(e,b,z)=>{
        const Y=j%2n?e[0]:e[1], W=j%2n?-e[1]:e[0];
        const a=b*A, b1=(j+1n)*B;
        h[0]+=z*d*Y;
        h[1]+=z*d*(a*W-b1*Y);
        h[2]+=z*d*((b1*(b1+B)-a*a)*Y-2n*b1*a*W)
      };
      endpoint(L,m,-V[0]); endpoint(E,m+w,V[V.length-1]);
      if(k===3 && j===3n)ok(V.every(x=>abs(x)<210n*Z),'left cubic differences');
      V=V.slice(1).map((x,l)=>(x-V[l])*(7n-j))
    }
    m+=w
  }
  ok(m===128n && moment<93400n*Z*32n*512n,'third moment');
  const direct=[coeff[28],56n*(coeff[28]-coeff[27]),2688n*(coeff[28]-2n*coeff[27]+coeff[26])];
  const out={mass:String(mass),moment:String(moment)};
  const interval=(name,G,n,d,lo,hi,err)=>{
    // Enclose G/Z + r*n/d with additive absolute error err/D.
    const a=(n<0n?U:R)*n*Z + D*d*G, b=(n<0n?R:U)*n*Z + D*d*G;
    ok((lo+err)*Z*d<a && b<(hi-err)*Z*d,name);
    out[name]=[lo,hi].map(String)
  };
  const Q=4n*D*Z*A**8n*3n**7n;
  interval('origin',coeff[0],mass,32n*Z,-387181977946n*10n**37n,-387181977945n*10n**37n,0n);
  const low=[113830553718n*10n**37n,2345679062183n*10n**43n,22400020273n*10n**46n];
  const unit=[10n**37n,10n**43n,10n**46n];
  for(let i=0;i<3;i++) interval('F'+i,direct[i],h[i],Q*B**BigInt(i),low[i],low[i]+unit[i],10n**27n);
  // Fixed-point integer inequalities used in the bridges, at a single common scale.
  const f=low[0], slope=low[1]+unit[1], reserve=387181977945n*10n**37n;
  const grid=(num,den) => {ok(D%den===0n,'decimal precision'); return num*(D/den)};
  const checkSquare=(dx,target,label)=>{
    ok(A*D*(D-dx)**2n < 200000n*(pi-eps)*target*D,label);
  };
  ok(210n*512n+93400n*2n**3n*6n/10n<600000n,'third derivative');
  ok(low[2]-600000n*grid(22n,10n**8n)>22n*D,'convexity');
  // Original grid, j(9-j) for j=1,...,8.
  const e=201450000n, den=2n**60n, dx=grid(18618n,10n**11n);
  ok(reserve*den-e*(1968n*D+450n*U)>den*grid(16n,10n**12n),'old grid origin');
  ok((f*D-slope*dx)*den+e*1848n*(D-56n*dx)*D>grid(9n,10n**12n)*D*den,'old grid bridge');
  checkSquare(dx,grid(303220293123n,10n**12n),'old grid square');
  // Narrow tents, j(510-j) for j=1,...,509.
  const N=510n, a=(N**5n-N)/30n, t=(N**3n-N)/6n;
  const rho=grid(33664233n,10n**26n), b=grid(2135801n,10n**13n), w=grid(1650525n,10n**13n);
  ok(b>w && b<grid(22n,10n**8n) && D-b>2n*w,'tent geometry');
  ok(reserve*D*D-rho*(a*D*D+t*t*U*w)>grid(8n,10n**15n)*D*D,'tent origin');
  const p=x=>f*D-slope*x+11n*x*x;
  ok(p(b-w)>grid(4n,10n**13n)*D && p(b)+rho*(a-t)*D>grid(25n,10n**14n)*D,'tent endpoints');
  ok(11n*w*w<4n*grid(8n,10n**14n)*D && slope>22n*b,'tent interior');
  checkSquare(b,grid(303220276505573n,10n**15n),'tent square');
  return out
}
if(typeof module==='object') module.exports=verify;
