'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const BASE='ad2639674332739ab035d35e9cf76f4226fb2687843a1307a88c1b2d716046f6';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
// Dedicated grounded walkers: keep real strike and skill priority, never substitute a stationary hurt cell while advancing.
const WALKERS=['afA13Draw','afA14Draw','afA15Draw','afA06Draw','afA07Draw'];
function functionSlice(s,name){const start=s.indexOf('function '+name+'(');assert(start>=0&&s.indexOf('function '+name+'(',start+1)<0,name);const end=s.indexOf('\n}',start);assert(end>start,name);return s.slice(start,end+2);}
function patch(raw){assert.equal(sha(raw),BASE);let s=raw.toString('utf8');assert(Buffer.from(s).equals(raw));const edits=[];
 function replace(a,b){assert.equal(s.split(a).length,2,a.slice(0,100));s=s.replace(a,()=>b);edits.push([a,b]);}
 for(const name of WALKERS){const original=functionSlice(s,name);
  const move='const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;';
  const nextMove='const d=(u.x-st.x)*facing,advanced=d>.00001&&d<.13,moving=st.lane===u.lane&&(advanced||(d===0&&st.walkAt===elapsed));\n st.walkAt=moving?elapsed:null;';
  assert(original.includes(move));let next=original.replace(move,nextMove);
  const hurt=name==='afA13Draw'||name==='afA06Draw'||name==='afA07Draw'?'else if(elapsed-st.hurt<.24)':'else if(hurt>=0&&hurt<.36)';
  assert(next.includes(hurt));next=next.replace(hurt,hurt.replace('else if(','else if(!moving&&'));
  replace(original,next);
 }
 // If the budget cannot refresh a changed hit/turn/lane, allow the existing same-frame alternate renderer rather than paint stale geometry.
 const original=functionSlice(s,'af318SkinDraw');
 const old='if(!e)return false;\n // Only compensate short holds';
 const next='if(!e||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane)return false;\n // Only compensate short holds';
 assert(original.includes(old));replace(original,original.replace(old,next));
 let rev=s;for(const [a,b] of edits.slice().reverse()){assert.equal(rev.split(b).length,2);rev=rev.replace(b,()=>a);}assert(Buffer.from(rev).equals(raw));
 return {out:Buffer.from(s),edits:edits.length};
}
if(require.main===module){const {out,edits}=patch(fs.readFileSync(process.argv[2]));fs.writeFileSync(process.argv[3],out,{flag:'wx'});console.log(JSON.stringify({sha:sha(out),bytes:out.length,edits,reverse:true}));}
module.exports={patch,functionSlice,WALKERS,BASE};
