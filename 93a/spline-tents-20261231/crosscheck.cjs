'use strict';
// Independent direct Bernstein moment calculation. Common scale M for complex numbers.
function crosscheck(text) {
  const check=(v,msg)=>{if(!v) throw Error(msg)};
  const C=Array.from(text.matchAll(/(ofNat|negSucc)\s+([0-9]+)/g),
    m=>m[1]==='ofNat'?BigInt(m[2]):~BigInt(m[2]));
  const widths=text.trim().split(':= [').pop().slice(0,-1).split(',').map(n=>BigInt(n));
  const Z=1n<<147n,M=1n<<192n, X=190519n,Y=800000n;
  const abs=x=>x<0n?-x:x;
  check(C.length===448 && widths.length===64 && C.every(n=>abs(n)<12000n*Z),'extract');
  C.push(0n);
  const pow10=k=>10n**BigInt(k), den=pow10(28), R=5506545251146566894554925347n;
  let pi=0n;
  for(const b of [2n,3n]) for(let l=0n;l<64n;l++){
    let odd=2n*l+1n;
    pi+=(l%2n===0n?4n:-4n)*(M/(odd*b**odd))
  }
  const errPi=1n<<62n, nominal=X*M*den*den;
  check(200000n*(pi+errPi)*R**2n<nominal &&
        200000n*(pi-errPi)*(R+1n)**2n>nominal,'second radius test');
  function precompute(w){
    let u=0n,v=0n, top=M,bot=1n;
    for(let j=0n;j<=55n;j++){
      let term=top/bot;
      if(j%2n===0n)u+=term; else v+=term;
      top*=(j%2n===0n?1n:-1n)*X*w; bot*=Y*(j+1n)
    }
    const rows=[];
    for(let n=0;n<=9;n++){
      const row=[];
      for(let j=0;j<=n;j++){
        const prev=k=>(k<0||k>=n)?[0n,0n]:rows[n-1][k];
        const a=prev(j-1),b=prev(j);
        const re=(j===n?u:0n)-(j===0?M:0n)-BigInt(n)*(a[0]-b[0]);
        const im=(j===n?v:0n)-BigInt(n)*(a[1]-b[1]);
        row.push([im*Y/(w*X),-re*Y/(w*X)])
      }
      rows.push(row)
    }
    return {u,v,rows}
  }
  const db=new Map([[1n,precompute(1n)],[3n,precompute(3n)]]);
  let x=M,y=0n,m=0n, val=0n,sl=0n,curv=0n,orig=0n,bd3=0n;
  for(let k=0;k<64;k++){
    const w=widths[k],{u,v,rows}=db.get(w);
    check(w===(k%4===0||k%4===3?1n:3n),'width');
    for(let j=0;j<8;j++){
      const z=C[7*k+j]*w, a=BigInt(j+1)*w;
      const part=(order,imag)=>{
        const [p,q]=rows[7+order][j+order];
        return imag?x*q+y*p:x*p-y*q
      };
      val+=z*part(0,false);
      sl-=z*(8n*m*part(0,true)+a*part(1,true));
      curv-=z*(72n*m*m*part(0,false)+18n*m*a*part(1,false)+a*(a+w)*part(2,false));
      orig+=z; bd3+=abs(z)*(m+w)**3n
    }
    [x,y]=[(x*u-y*v)/M,(x*v+y*u)/M]; m+=w
  }
  check(m===128n && bd3<32n*512n*Z*93400n,'moment');
  for(let j=21;j<=25;j++)
    check(abs(C[j+3]-3n*C[j+2]+3n*C[j+1]-C[j])<Z,'third difference');
  const D=pow10(18);
  const test=(num,bot,poly,L,U)=>{
    // Error in the transform below 10^-25. Reserve 10^-23.
    const min=num<0n?R+1n:R, max=2n*R+1n-min;
    const a=bot*den*poly,b=bot*den*Z;
    check((L*100000n+1n)*b<(a+min*num)*D*100000n &&
          (U*100000n-1n)*b>(a+max*num)*D*100000n,'jet '+L)
  };
  test(orig,32n,C[0],-387181977946n,-387181977945n);
  test(val,4n*M*M,C[28],113830553718n,113830553719n);
  test(sl*X,32n*M*M*Y,56n*(C[28]-C[27]),2345679062183000000n,2345679062184000000n);
  test(curv*X*X,288n*M*M*Y*Y,2688n*(C[26]+C[28]-2n*C[27]),22400020273000000000n,22400020274000000000n);
  const reserve=387181977945n, value=113830553718n, slope=2345679062184000000n;
  const run=(n,d,w,num,bot,limit)=>{
    let a0=0n,a1=0n,t=0n,prev=0n;
    for(let k=1n;k<n;k++){
      const z=k*(n-k);
      a0+=z*z; a1+=z*prev; t+=z; prev=z
    }
    const tent=n===510n, area=tent?w:D/32n;
    const loss=(tent?8000n:16000000n);
    check((reserve-loss)*bot*den>num*(a0*D*den+(R+1n)*area*t*t),'origin '+n);
    const lower=e=>value*D-slope*e+11n*e*e;
    if(tent){
      const slack=170000n*D;
      check(w<d && d<220000000000n && slope>22n*d,'width');
      check(4n*(lower(d-w)-slack)>11n*w*w,'left '+n);
      check(4n*((lower(d)-slack)*bot+num*a1*D*D)>11n*bot*w*w,'right '+n)
    } else {
      check(8n*d<D && d<220000000000n,'support');
      check((lower(d)-9000000n*D)*bot*D**6n+num*a1*(D-8n*d)**7n*D>0n,'degree seven')
    }
    check((R+1n)**2n*(D-d)**2n<limit*den**2n*D,'product '+n);
    return [n,a0,a1,t].map(String)
  };
  return [run(9n,186180000000n,0n,201450000n,1n<<60n,303220293123000000n),
          run(510n,213580100000n,165052500000n,33664233n,pow10(26),303220276505573000n)]
}
if(typeof module==='object') module.exports=crosscheck;
