"use strict";
// Tiny exact rational checks for Shifted.md. No third-party libraries.
// Fractions are pairs of integers. Inputs are written as integer or decimal strings.
function Q(a) {
    if(Array.isArray(a))return a;
    const [s,t=""]=String(a).split(".");
    return [BigInt(s+t),10n**BigInt(t.length)];
}
function add(...a){return a.map(Q).reduce(([x,y],[w,z])=>[x*z+y*w,y*z],[0n,1n])}
function mul(...a){return a.map(Q).reduce(([x,y],[w,z])=>[x*w,y*z],[1n,1n])}
const sub=(a,b)=>add(a,mul(-1,b)),sq=a=>mul(a,a);
function div(a,b){const [p,q]=Q(b);if(p<=0n)throw Error("bad divisor");return mul(a,[q,p])}
function gt(a,b,label){const [x,y]=sub(a,b);if(x<=0n||y<=0n)throw Error("Failed: "+label)}
function eq(a,b,label){if(sub(a,b)[0]!==0n)throw Error("Failed identity: "+label)}
const b=".38196",h=".069",D=".5093",r=".94";
const H0=add(D,mul(sub(4,D),sq(sub(1,r)))),H1=add(D,mul(sub(4,D),sub(1,r)));
gt(sq(sub(3,mul(2,b))),5,"face apothem");
gt(20,mul(9,sq(sub(2,D))),"rounded squared distance");
gt(sq(b),sub(sq("1.069"),1),"sector");
gt(div("2.069","1.069"),"1.93","axial minimum");
gt(".8",mul("2.069",b),"tangent maximum");
gt(add(4,sq(b)),sq("2.03614"),"disk seam lower");
gt(sq("2.037"),add(4,sq(b)),"disk seam upper");
gt(add(1,sq(b)),sq("1.069"),"disk derivative domain");
const rows=[
 [1,".088",".87","1.32",".01823",".02784",".03968"],
 [2,".088",".84","1.1655",".01993",".02054",".01993"],
 [3,".088",".74",".97",".02441",".02707",".02568"],
 [1,".16",1,"1.1",".02326",".02475",".02594"]
];
for(const [k,p,q,u,L,A0,A1] of rows) {
    const single=p===".16";
    const X=single?".44":".668",z=single?"-.00169":"-.0418",e=single?".046":h;
    gt(sub(1,sq(sub(X,b))),sq(add(1,z)),"root endpoint");
    gt(add(sq(X),sq(add(2,z))),sq(add(2,e)),"radial endpoint");
    gt(sq(b),mul(sq(sub(X,b)),add(1,sq(b))),"chosen endpoint before the maximum");
    const d=k===3?0:div(4,3*k);
    const A=sub(div(1,mul("4.037",k)),div(p,mul(2,q)));
    const B=div(mul(p,r,d),mul(2,q));
    const C=mul(p,sub(1,div(add(q,div(H0,q)),2)));
    gt(A,0,"convex leading coefficient");
    gt(mul(4,A,sub(C,L)),sq(B),"quadratic lower bound");
    function outer(x,z,e){
        const H=add(H0,mul(sub(H1,2),z),mul(add(mul(2,b),mul(r,d)),x),mul(-1,b,b));
        return add(div(e,k),mul(p,sub(1,div(add(u,div(H,u)),2))));
    }
    gt(outer(b,0,".03614"),A0,"outer left");
    gt(outer(X,z,e),A1,"outer right");
}
for(let a=0;a<=3;a++){
    if(a<3)gt(add(".0398",mul(".0182",a)),mul(".023",sub(2+a,[".4",".5",1][a])),"leaf group 2");
    gt(add(".0732",mul(".0182",a)),mul(".023",sub(3+a,"1.2")),"leaf group 3");
}
gt(sq("1.428"),mul(4,D),"adjacency baseline");
gt(sq(".391"),mul(2,"4.019",".019"),"adjacency displacement");
gt(sq(".139"),mul("1.005",".019"),"direction root");
gt(".67",add(div("2.071",4),mul(".503",".019"),".139"),"direction bound");
gt(mul(3,sq("1.19574")),sq("2.071"),"linear frame term");
gt(sq(".13029"),mul("1.005",".019",div(8,9)),"quadratic frame term");
gt("1.333",add("1.19574",mul(".503",".67",".019"),".13029"),"frame contradiction");
const T=div(663,550);
const F=e=>{const d=add(1,div(e,2));gt(T,d,"active model cap");return mul(sq(sub(T,d)),add(mul(2,T),d))};
for(const [pattern,lower] of [
    [[[7,0],[1,".019"],[1,".050"],[3,".069"],[1,".244"]],"5.6851458"],
    [[[8,0],[4,".071"],[1,".236"]],"5.6859296"]
]){
    eq(add(...pattern.map(([n,e])=>mul(n,e))),".52","total excess");
    const sphere=mul(4,T,T,T),cuts=add(...pattern.map(([n,e])=>mul(n,F(e))));
    gt(mul("3.1415926",div(sub(sphere,cuts),3)),lower,"cap volume");
}
gt(mul(5,sq(12600)),sq(sub(28200,sq("5.054057"))),"icosahedron volume");
gt(mul(".888994","5.6851458"),"5.054057","density upper bound");
console.log("PASS: the rational margins in Shifted.md")


// Additional margins in Polygon.md
const U="1.247",S=sub(sq(T),1),kappa=".224",piLo="3.1415926",piHi="3.1415927";
const A=div(add(1,div(mul(2,T),U)),mul(6,sq(add(U,T))));
gt(sub(sq(U),sq(T)),mul(kappa,S),"edge target");
gt(div(1,U),sub(1,div(1,mul(2,U,U))),"hull exposed");
const zLo=".61512468",zHi=".61512469",z2=div(mul(3,kappa),sub(2,kappa));
gt(z2,sq(zLo),"angle endpoint low");gt(sq(zHi),z2,"angle endpoint high");
const atan=(x,n)=>{let sum=Q(0),t=Q(x);for(let i=0;i<=n;i++){sum=add(sum,div(t,2*i+1));t=mul(t,-1,x,x)}return sum};
const piBound=(i,j)=>sub(mul(16,atan(div(1,5),i)),mul(4,atan(div(1,239),j)));
gt(piBound(7,2),piLo,"pi lower");gt(piHi,piBound(6,3),"pi upper");
const Jhi=mul(2,add(mul(sub(sq(kappa),1),atan(zLo,11)),mul(sub(1,div(kappa,2)),zHi)));
gt(mul(2,piLo,A,S,S,kappa,kappa),".00526","edge baseline");
gt(".00075",mul(A,S,S,Jhi),"edge integral");
const eta=R=>sq(div(sub(sq(T),sq(R)),S));
const G=(R,pi)=>sub(mul(div(pi,3),sq(sub(T,R)),add(mul(2,T),R)),mul(".00301",eta(R)));
gt(G("1.122",piLo),".025","G lower");gt(".026",G("1.122",piHi),"G upper");
gt(mul(".26",sub(sq(T),sq("1.122")),sub(piLo,div(mul(".00301",4,"1.122"),sq(S)))),".15","G gradient");
gt(mul(2,piLo),div(mul(".00301",8,T,T),sq(S)),"G convex");
gt(div(add(".025",".00225"),div(69,130)),".051","slope lower");
gt(".054",div(add(".026",".00225"),div(69,130)),"slope upper");
for (const [pat,vol,weight] of [
   [[[7,0],[1,".019"],[1,".050"],[3,".069"],[1,".244"]],"5.6851458","11.0328"],
   [[[8,0],[4,".071"],[1,".236"]],"5.6859296","11.0270"]
]) {
    gt(add(...pat.map(([n,e])=>mul(n,eta(add(1,div(e,2)))))),weight,"aggregate eta");
    gt(sub(add(vol,mul(".00301",weight)),mul(27,".00075")),"5.698104","truncated cell");
}
gt(mul(".886972","5.698104"),"5.054057","density sharp");
console.log("PASS: planar correction and preceding scalar bounds")

// Variable.md. A cost shared by faces of all radii.
gt(atan(zLo,11),".551","angle at kappa");
gt(sq(".474"),kappa,"square root upper");
gt(div(".551",".474"),div(piHi,3),"endpoint 1");
gt(mul(8,sq(div(".551",".474"))),sq(piHi),"endpoint 2");
gt(mul(div(piLo,3),F(".296")),".00526","model G positive");
gt(mul(div(piLo,3),sub(mul(4,T,T,T),mul(3,F(0)))),6,"N at most 3");
const fifth=x=>mul(x,x,x,x,x);
const lowerPsi=(e,f)=>{
    if(e===0){eq(f,1,"full weight");return 1}
    gt(eta(add(1,div(e,2))),fifth(f),"fifth power at "+e);
    return f;
};
for(const [base,tail,psi,cap,sums] of [
    [[[7,0,1],[1,".019",".982929"],[1,".05",".953715"],[3,".069",".934894"]],".244",
     [".712601",".667418",".616490"],["5.6851458","5.69248","5.69861","5.70352"],
     ["12.45392","12.40874","12.35781"]],
    [[[8,0,1],[4,".071",".932869"]],".236",
     [".725572",".681857",".632882"],["5.6859296","5.69363","5.70013","5.70542"],
     ["12.45704","12.41333","12.36435"]]
]){
    for(let m=0;m<=3;m++){
        const last=add(tail,mul(m,".026"));
        const data=[...base,[1,last,psi[m]]];
        eq(add(...data.map(([n,e])=>mul(n,e)),mul(m,".494")),mul(".52",m+1),"total");
        const raw=sub(mul(4,T,T,T),add(...data.map(([n,e])=>mul(n,F(e)))));
        gt(mul(div(piLo,3),raw),cap[m],"rounded cap volume");
        if(m<3){
            gt(add(...data.map(([n,e,f])=>mul(n,lowerPsi(e,f)))),sums[m],"psi sum");
            gt(sub(add(cap[m],mul(".00526",sums[m])),mul(".00075",66+6*m)),"5.70115","volume");
        }else gt(cap[m],"5.70115","volume large N");
    }
}
gt(mul(".886498","5.70115"),"5.054057","variable density");
console.log("PASS: variable targets");

// Sharp.md. The cube-complement construction and the elongated annulus.
const al=".356822089",ah=".356822090",bl=".934172358",bh=".934172359";
gt(sq(sub(3,mul(6,sq(al)))),5,"a lower");
gt(5,sq(sub(3,mul(6,sq(ah)))),"a upper");
gt(5,sq(sub(mul(6,sq(bl)),3)),"b lower");
gt(sq(sub(mul(6,sq(bh)),3)),5,"b upper");
const dl="1.75896652",dh="1.75896654",el=".0233544",eh=".0233546";
gt(sub(2,ah),mul(bh,dl),"d lower");gt(mul(bl,dh),sub(2,al),"d upper");
gt(add(1,sq(dl)),sq(add(2,el)),"optimal e lower");
gt(sq(add(2,eh)),add(1,sq(dh)),"optimal e upper");
gt(add(1,sq(dl),sq(sub(dl,1))),4,"cross pair distance");
gt(".628",mul(ah,dh),"component w");
gt(bl,mul(ah,dh),"positive x0");gt(b,sub(bh,mul(al,dl)),"inner seam");
gt(mul(".163",add(2,el),bl),sub(bh,mul(al,dl)),"p upper");
gt(4,mul(".47","2.037","2.037","2.037"),"inner curvature");
gt(".070064",mul(3,eh),"upper cutoff");gt(mul(3,el),".07006","lower cutoff");
gt(sq(b),sub(sq("1.070064"),1),"caps disjoint");
gt(div("2.070064","1.070064"),"1.93","axial minimum");
gt(2,add(mul(2,".702"),".141"),"one ball per label");
for (const [x,z,E] of [[".702","-.05260",".070064"],[".445","-.00199",".0469"]]){
    gt(sub(1,sq(sub(x,b))),sq(add(1,z)),"disk bound at "+x);
    gt(add(sq(x),sq(add(2,z))),sq(add(2,E)),"disk range at "+x);
    gt(sq(b),mul(sq(sub(x,b)),add(1,sq(b))),"increasing branch");
}
gt(sub(".0469",mul(div(".163",2),sub(add(sq(".357"),sq(add(".445",".628"))),1))),".0241","pair endpoint");
gt(sq(".08862"),sub(add(sq(".094"),sq(".082")),mul(".094",".082")),"weighted chord");
for(const [k,l,d,lo] of [
   [1,1,".094",".01899"],[2,0,".082",".0379"],[2,1,".08862",".0396"],[2,2,".094",".034"],
   [3,0,0,".067"],[3,1,".012",".067"],[3,2,".012",".067"],[3,3,0,".067"]
]){
    const W=add(mul(l,".094"),mul(k-l,".082")),q=[0,".87",".84",".74"][k],
       v=[0,"1.32","1.1655",".97"][k],lin=mul(div(4,3),r,d);
    const a=sub(div(1,"4.037"),div(W,mul(2,q))),B=div(lin,mul(2,q)),
      C=mul(W,sub(1,div(add(q,div(H0,q)),2)));
    gt(a,0,"positive quadratic");gt(mul(4,a,sub(C,lo)),sq(B),"weighted inner "+k+l);
    const score=(X,z,e)=>{
       const H=add(H0,mul(sub(H1,2),z),mul(2,b,X),mul(-1,b,b));
       return add(e,mul(W,sub(1,div(v,2))),mul(-1,div(add(mul(W,H),mul(lin,X)),mul(2,v))));
    };
    gt(score(b,0,".03614"),lo,"weighted seam "+k+l);
    const flag=k===2&&l===1;
    gt(flag?score(".668","-.0418",".069"):score(".702","-.0526",".070064"),lo,"weighted outer "+k+l);
}
const leaf=".01899";
for (let n=0;n<=2;n++)gt(add([".0379",".0396",".034"][n],mul(leaf,n)),mul(eh,sub(2+n,[".4",".5",1][n])),"degree two payment");
for (let n=0;n<=3;n++)gt(add(".067",mul(leaf,n)),mul(eh,sub(3+n,"1.2")),"degree three payment");
gt(sq(".066"),mul(".001064","4.001064"),"leaf position");
gt(mul(4,"1.13621"),sub(add(sq("2.070064"),4),sq("1.934")),"leaf forces projection");
gt(5,mul(9,sq(".74535")),"c lower");gt(mul(9,sq(".74536")),5,"c upper");
gt(mul("1.5",sub(mul(".74535","1.9474"),"1.13621")),".472","first tangent");
gt(sq(add(".215",div(".472",2))),mul(".75",sub(sq(".702"),sq(".472"))),"second tangent");
gt(sq("1.118"),sub(add(sq("2.070064"),mul(2,r,r,"1.74536")),mul(2,r,sub(mul("1.74535","1.9474"),div(mul(2,".215"),3)))),"remaining reference");
gt(sub(".069",mul(".082",".118")),mul("2.5",eh),"exceptional allowance");
console.log("PASS: sharp annulus and matching construction");

// Matching.md. Prefix comparisons and the four new lists.
gt(mul(3,sq("1.198")) ,sq("2.074"),"frame linear 2");
gt(sq(".116"),mul("1.005",".015",div(8,9)),"frame root 2");
gt(div(4,3),add("1.198",mul(".503",".67",".015"),".116"),"frame contradiction 2");
gt(".67",add(div("2.074",4),mul(".503",".015"),".139"),"projection 2");
const models=[
  [[[7,0,1],[1,".019",".982929"],[1,".0572",".946669"],[3,".069",".934894"],[1,".2368",".724293"]],"5.6874137","12.45857"],
  [[[7,0,1],[3,".0467",".956911"],[2,".07006",".933821"],[1,".23978",".719493"]],"5.6874785","12.45786"],
  [[[7,0,1],[1,".015",".986573"],[4,".069",".934894"],[1,".229",".736607"]],"5.6893526","12.46274"],
  [[[8,0,1],[4,".074",".929815"],[1,".224",".744319"]],"5.6891230","12.46357"]
];
for (const [data,v,z] of models){
    eq(add(...data.map(([n,e])=>mul(n,e))),".52","weight budget");
    const raw=sub(mul(4,T,T,T),add(...data.map(([n,e])=>mul(n,F(e)))));
    gt(mul(div(piLo,3),raw),v,"model volume");
    gt(add(...data.map(([n,e,f])=>mul(n,lowerPsi(e,f)))),z,"model target sum");
    gt(sub(add(v,mul(".00526",z)),mul(".00075",66)),"5.70344","density denominator");
}
for(const [m,v,z] of [[1,"5.69248","12.40874"],[2,"5.69861","12.35781"]]){
    gt(sub(add(v,mul(".00526",z)),mul(".00075",66+6*m)),"5.70344","extra planes");
}
gt("5.70352","5.70344","large N");
gt(mul(".886142","5.70344"),"5.054057","matching density");
console.log("PASS: prefix comparison and density");

// Radii.md. Use two radii and keep the factor r in the local integral.
{
const t="1.208",u="1.256",k=".2575",s=sub(sq(t),1),
    a=div(add(1,div(mul(2,t),u)),mul(6,sq(add(t,u))));
gt(sub(sq(u),sq(t)),mul(k,s),"larger cutoff");
gt(div(1,u),sub(1,div(1,mul(2,u,u))),"exposure");
const zl=".6658292205",zu=".6658292206",v=div(mul(3,k),sub(2,k));
gt(v,sq(zl),"angle lower");gt(sq(zu),v,"angle upper");
const al=atan(zl,21);
gt(al,".587","arctangent");gt(sq(".508"),k,"sqrt k");
gt(mul(8,sq(div(".587",".508"))),sq(piHi),"comparison of angular factors");
const j=mul(2,add(mul(sub(sq(k),1),al),mul(sub(1,div(k,2)),zu)));
gt(mul(2,piLo,a,s,s,k,k),".0070524","new face credit");
gt(".0010709",mul(a,s,s,j),"new edge cost");
const roots=[
    [1,".985022",".952771",".942180",".745575"],
    [1,".961937",".941213",".740977"],
    [1,".988231",".942180",".757352"],
    [1,".937596",".764715"]
];
const Fc=R=>mul(sq(sub(t,R)),add(mul(2,t),R));
gt(mul(div(piLo,3),Fc("1.12")),".0070524","active effective caps");
for(let i=0;i<4;i++){
    const data=models[i][0];let vol=mul(4,t,t,t),total=Q(0);
    data.forEach(([n,e],z)=>{
        const R=add(1,div(e,2)),f=roots[i][z];
        gt(t,R,"active cap");
        if(e!==0)gt(mul(R,sq(div(sub(sq(t),sq(R)),s))),fifth(f),"revised face root");
        else eq(f,1,"central root");
        total=add(total,mul(n,f));
        vol=sub(vol,mul(n,Fc(R)));
    });
    gt(mul(div(piLo,3),vol),["5.6871434","5.6872083","5.6890823","5.6888527"][i],"large volume");
    gt(total,["12.50989","12.50920","12.51429","12.51509"][i],"large target");
}
gt(sub(add("5.6871434",mul(".0070524","12.50920")),mul(".0010709",66)),"5.70468","large sphere");
for(const [m,dx,inc,dec] of [[0,".008",".00244",".014"],[1,".026",".00752",".045"],[2,".052",".01385",".095"],[3,".078",".01896",null]]){
    const p=".23978",q=add(p,dx),end=add(1,div(q,2));
    gt(mul(div(piLo,3),sub(F(p),F(q))),inc,"least extra volume");
    const vol=add("5.6874137",inc);
    if(m===3){gt(vol,"5.70468","many planes");continue}
    gt(fifth(".719494"),eta(add(1,div(p,2))),"upper old power");
    gt(eta(end),fifth(sub(".719494",dec)),"lower new power");
    gt(mul(div(piLo,3),F(q)),".00526","active last cap");
    gt(sub(add(vol,mul(".00526",sub("12.45786",dec))),mul(".00075",66+6*m)),"5.70468","small sphere");
}
gt(mul(".88595","5.70468"),"5.054057","two radii");
}
console.log("PASS: two radii and revised face credits");

// SolidGap.md. A disjoint neighboring solid forbids the equality mechanism.
{
const gap=".00001",beta=".035",dy=".000039",u=".0000625";
gt(".307",sub(bh,mul(al,dl)),"contact transverse maximum");
gt(sub(bl,mul(ah,dh)),mul(".16",add(2,eh),bh),"p minimum");
gt(".0469",add(mul(2,eh),gap),"pair in range");
gt(sub(".47",".163"),".30","pair strong convexity");
gt(mul(".15",sq(sub(b,".307"))),gap,"seam gap");
gt(".0241",add(eh,gap),"outer endpoint gap");
gt(mul(".15",sq(sub(".316",".307"))),gap,"small transverse");
gt(mul(".16",sub(2,ah),dy),gap,"axial gap");
gt(1,mul(sq(".794"),sub(15,mul(6,"2.23606"))),"cover cosine low");
gt(5,sq("2.23606"),"sqrt(5) low");
gt(sq(".321"),div(sub(1,".794"),2),"half sine");
gt(div(add(1,".794"),2),sq(".947"),"half cosine");
gt(sub(mul(b,".947"),".321"),beta,"support modulus");
gt(mul(".000592",sub(b,".316")),dy,"tilt sine");
gt(sq(".00084"),mul(2,sq(".000592")),"normal chord");
gt(".002",add(".00084",div(dy,beta)),"first label");
eq(gap,mul(".16",u),"pair gap fraction");
gt(sq(".00791"),add(u,div(sq(u),4)),"center direction");
gt(".00179",div(u,beta),"second label");
gt("1.000032",add(1,div(u,2)),"direction length");
const dev=add(".00791",mul(".002","1.000032"),".00791",".00179");
gt(sub(al,dev),div(1,3),"forbidden lower cosine");
gt(".74535",add(ah,dy,dev),"forbidden upper cosine");
gt(".070079",mul(3,add(eh,".000005")),"solid cutoff high");
gt(mul(3,add(el,".000005")),".070078","solid cutoff low");
}
gt(sq(b),sub(sq("1.070079"),1),"caps disjoint");
gt(div("2.070079","1.070079"),"1.93","axial minimum");
gt(2,add(mul(2,".703"),".141"),"one ball per label");
for (const [x,z,E] of [[".703","-.05294",".070079"],[".445","-.00199",".0469"]]){
    gt(sub(1,sq(sub(x,b))),sq(add(1,z)),"disk bound at "+x);
    gt(add(sq(x),sq(add(2,z))),sq(add(2,E)),"disk range at "+x);
    gt(sq(b),mul(sq(sub(x,b)),add(1,sq(b))),"increasing branch");
}
gt(sub(".0469",mul(div(".163",2),sub(add(sq(".357"),sq(add(".445",".628"))),1))),".0241","pair endpoint");
gt(sq(".08862"),sub(add(sq(".094"),sq(".082")),mul(".094",".082")),"weighted chord");
for(const [k,l,d,lo] of [
   [1,1,".094",".01899"],[2,0,".082",".0379"],[2,1,".08862",".0396"],[2,2,".094",".0338"],
   [3,0,0,".067"],[3,1,".012",".067"],[3,2,".012",".067"],[3,3,0,".067"]
]){
    const W=add(mul(l,".094"),mul(k-l,".082")),q=[0,".87",".84",".74"][k],
       v=[0,"1.32","1.1655",".97"][k],lin=mul(div(4,3),r,d);
    const a=sub(div(1,"4.037"),div(W,mul(2,q))),B=div(lin,mul(2,q)),
      C=mul(W,sub(1,div(add(q,div(H0,q)),2)));
    gt(a,0,"positive quadratic");gt(mul(4,a,sub(C,lo)),sq(B),"weighted inner "+k+l);
    const score=(X,z,e)=>{
       const H=add(H0,mul(sub(H1,2),z),mul(2,b,X),mul(-1,b,b));
       return add(e,mul(W,sub(1,div(v,2))),mul(-1,div(add(mul(W,H),mul(lin,X)),mul(2,v))));
    };
    gt(score(b,0,".03614"),lo,"weighted seam "+k+l);
    const flag=k===2&&l===1;
    gt(flag?score(".668","-.0418",".069"):score(".703","-.05294",".070079"),lo,"weighted outer "+k+l);
}
const leafS=".01899";
for (let n=0;n<=2;n++)gt(add([".0379",".0396",".0338"][n],mul(leafS,n)),mul(".0233596",sub(2+n,[".4",".5",1][n])),"degree two payment");
for (let n=0;n<=3;n++)gt(add(".067",mul(leafS,n)),mul(".0233596",sub(3+n,"1.2")),"degree three payment");
gt(sq(".066"),mul(".001079","4.001079"),"leaf position");
gt(mul(4,"1.13622"),sub(add(sq("2.070079"),4),sq("1.934")),"leaf forces projection");
gt(5,mul(9,sq(".74535")),"c lower");gt(mul(9,sq(".74536")),5,"c upper");
gt(mul("1.5",sub(mul(".74535","1.94706"),"1.13622")),".472","first tangent");
gt(sq(add(".216",div(".472",2))),mul(".75",sub(sq(".703"),sq(".472"))),"second tangent");
gt(sq("1.119"),sub(add(sq("2.070079"),mul(2,r,r,"1.74536")),mul(2,r,sub(mul("1.74535","1.94706"),div(mul(2,".216"),3)))),"remaining reference");
gt(sub(".069",mul(".082",".119")),mul("2.5",".0233596"),"exceptional allowance");
console.log("PASS: solid improvement");

// Exact maximization of a supporting-line deficit in Icosahedra.md §§9–11.
{
const angM=".2575",zz=".6658292205";
gt(div(mul(3,angM),sub(2,angM)),sq(zz),"comparison angle");
gt(atan(zz,21),".587","angle floor");
gt(sq(".508"),angM,"root floor");
gt(mul(8,sq(div(".587",".508"))),sq(piHi),"angular derivative comparison");
for(const [t,u,zm,zp,ym,yp,credit,charge] of [
    [T,"1.247",".6094105839",".6094105840",".4887013504",".4887013505",".00526",".00075"],
    ["1.208","1.256",".6567574552",".6567574553",".5228960631",".5228960632",".0070538",".00105843"]
]){
    const w=div(mul(t,t,t),u),ell=div(mul(sq(sub(u,t)),add(u,mul(2,t))),mul(6,u));
    gt(w,1,"interior maximizing line");
    gt(angM,div(mul(2,sub(mul(u,u,u),mul(t,t,t))),mul(3,u,add(sub(sq(t),1),mul(2,ell)))),"q0 ceiling");
    const Z=div(sub(sq(u),w),sub(w,1)),sn=div(sub(sq(u),w),sub(sq(u),1)),Y=div(sn,sub(w,sn));
    gt(Z,sq(zm),"line tangent lower");gt(sq(zp),Z,"line tangent upper");
    gt(Y,sq(ym),"arcsine tangent lower");gt(sq(yp),Y,"arcsine tangent upper");
    const twoJ=mul(2,add(mul(add(ell,div(sub(mul(3,t,t),1),6)),atan(zp,22)),
           mul(-1,div(sub(w,1),6),zm),mul(-1,div(mul(t,t,t),3),atan(ym,17))));
    gt(charge,twoJ,"exact maximal line deficit");
    gt(mul(2,piLo,ell),credit,"outer target");
}
gt(sub(add("5.6871434",mul(".0070538","12.50920")),mul(66,".00105843")),"5.70552","large cell");
gt(mul(div(piLo,3),sq(sub("1.208","1.12")),add("2.416","1.12")),".0070538","large cap");
for(const [m,inc,dec] of [[0,".00244",".014"],[1,".00752",".045"],[2,".01385",".095"]]){
    gt(sub(add("5.6874137",inc,mul(".00526",sub("12.45786",dec))),mul(".00075",66+6*m)),"5.70552","small cell");
}
gt(add("5.6874137",".01896"),"5.70552","many neighbors");
gt(mul(".885819","5.70552"),"5.054057","density with exact line cost");
}
console.log("PASS: exact edge integral and density");

// EdgePairs.md. The pair of incident faces share the same nearest point
// on their intersection line. Three rows suffice for all cell radii.
{
const r0="1.115",Y=sq(r0),Umax="1.256",Tmax="1.208",W0="1.45097";
gt(1,mul(W0,sub(1,div(Y,4))),"far min W");
gt(sq(W0),2,"slope lower");
gt(mul(2,W0),add(sq(Umax),Y),"angular fraction monotone");
gt(mul(sq(".781"),sub(W0,Y)),sub(sq(Umax),W0),"circular width tangent");
gt("1.33",mul(2,atan(".781",12)),"circular width");
for(const [t,u,j,w,a,d,lo,hi,v,lim] of [
 ["1.208","1.256","1.115","1.45097",".441",".0101",".5395303240",".5395303241",".15134",".000932"],
 ["1.208","1.256","1.1175","1.45391",".447",".0067",".5287527005",".5287527006",".12243",".000910"],
 [T,"1.247","1.115","1.45097",".441",".003",".4876905147",".4876905148",".08248",".000632"]
]){
 const x=div(sub(sq(t),sq(j)),sub(sq(t),1)),e=sub(sq(t),w);
 gt(1,mul(w,sub(1,div(sq(j),4))),"rounded W");
 gt(e,0,"T^2 above W");gt(sub(sq(t),sq(j)),mul(2,e),"slope comparison");
 gt(sub(w,sq(j)),mul(a,x),"scaled slope");
 gt(mul(fifth(d),x),mul(fifth(e),sq(j)),"scaled delta");
 const H=sub(sq(u),sq(t)), F=div(mul(sq(sub(u,t)),add(u,mul(2,t))),mul(6,u));
 gt(add(H,d),mul(a,sq(lo)),"angular endpoint low");
 gt(mul(a,sq(hi)),add(H,d),"angular endpoint high");
 gt(mul(a,sq(v)),d,"inner square root");
 const coeff=sub(sq(H),sq(add(a,d)));
 gt(0,coeff,"atan coefficient");
 const top=add(mul(coeff,atan(lo,13)),mul(-1,div(sq(a),3),lo,lo,lo),mul(add(sq(a),mul(2,a,d)),hi),mul(div(8,15),sq(d),v));
 gt(mul(lim,sq(H)),mul(2,F,top),"line price");
 const x0=div(sub(sq(t),Y),sub(sq(t),1)),bnd=t===T?".00030":".00040";
 gt(fifth(".756"),mul(r0,sq(x0)),"k at r0");
 gt(mul(sub(r0,".756"),F),bnd,"circular gain");
}
// Distinct neighbor line incidences. The net claim in each row is strict.
for(const [b,b1,c,gain] of [[".00105843",".000932",".00040",".00126"],[".00105843",".000910",".00040",".00148"],[".00075",".000632",".00030",".00117"]]){
 gt(mul(2,b),gain,"inactive far");
 for(let k=2;k<=5;k++){
  const left=k===5?0:sub("6.28",mul(k,"1.33"));
  gt(add(mul(2*k,sub(b,b1)),mul(c,left)),gain,"far side savings "+k);
 }
}
const Fmin=sub(sq(T),sq("1.039"));
gt(sub(mul(div(piLo,2),Fmin),div(mul(".007054",2,"1.039"),mul(5,Fmin))),".57","first transfer derivative");
gt(".34",mul(div(piHi,2),sub(sq(Tmax),Y)),"last transfer derivative");
const leafA=sub(add("5.6871434",mul(".0070538","12.50920")),mul(66,".00105843"));
const leafC=sub(add("5.6888527",mul(".0070538","12.50920")),mul(66,".00105843"));
gt(leafA,"5.70552","first large base");gt(leafC,"5.70695","large C D");
for (const [m,inc,dec] of [[0,".00244",".014"],[1,".00752",".045"],[2,".01385",".095"]]){
 const vol=f=>sub(add(f,inc,mul(".00526",sub("12.45786",dec))),mul(".00075",66+6*m));
 gt(vol("5.6874137"),m===2?"5.70695":"5.70580","small base");
 gt(vol("5.6891230"),"5.70695","small C D");
}
const capWith=(e,pi)=>mul(div(pi,3),F(e));
gt(capWith(".31778",piLo),".00526","last cap active at m3");
gt(fifth(".73"),eta(add(1,div(".23978",2))),"psi upper m3");
gt(eta(add(1,div(".31778",2))),fifth(".56"),"psi lower m3");
gt(sub(add("5.6874137",".01896",mul(".00526",sub("12.45786",".17"))),mul(84,".00075")),"5.70695","small m3");
gt(sub(capWith(".23978",piLo),capWith(".34378",piHi)),".0228","gain m4");
gt(add("5.6874137",".0228"),"5.70695","small m4");
gt(add("5.70552",".00148"),"5.70695","far high");
gt(add("5.70552",".00126",mul(".23",".0018")),"5.70695","far intermediate");
gt(add("5.70580",".00117"),"5.70695","far small");
gt(add("5.70552",mul(".23",".0068")),"5.70695","transfer low");
gt(mul(".885597","5.70695"),"5.054057","final density");
}
console.log("PASS: coupled line costs, transfers and final density");

// Independent enclosure of V_I/5.70695, retaining all ten significant figures.
{
const diff=d=>sub(28200,sq(mul("5.70695",d)));
gt(diff(".8855967100"),0,"positive radical comparison");
gt(sq(diff(".8855967099")),mul(5,sq(12600)),"quotient lower");
gt(mul(5,sq(12600)),sq(diff(".8855967100")),"quotient upper");
}
console.log("PASS: exact I ceiling below 0.8855967100");
