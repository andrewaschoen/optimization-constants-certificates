'use strict';
const fs = require('node:fs');
const assert = require('node:assert/strict');
const s=fs.readFileSync(__dirname+'/Yamaguchi.txt','utf8');
const direct=require('./verify.cjs'), independent=require('./crosscheck.cjs');
const V=direct(s), C=independent(s);
console.log(V,C);
const intervals=[['origin',-387181977946n,-387181977945n,37n],['F0',113830553718n,113830553719n,37n],['F1',2345679062183n,2345679062184n,43n],['F2',22400020273n,22400020274n,46n]];
for(const [k,lo,hi,n] of intervals){
 const [a,b]=V[k].map(BigInt);
 assert(a===lo*10n**n && b===hi*10n**n);
}
const n=510n,t=(n**3n-n)/6n,a=(n**5n-n)/30n;
assert.deepEqual(C[1],[n,a,a-t,t].map(String));
const damaged=s.replace('Int.negSucc','Int.ofNat');
for(const check of [direct,independent]) assert.throws(()=>check(damaged));
console.log('PASS two exact checks, four strict intervals and both sign-flip controls');
