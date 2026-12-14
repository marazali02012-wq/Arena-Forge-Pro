'use strict';
// Geometry comparison using exact R4 and isolated trimmed HTML, not a browser FPS test.
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const a=fs.readFileSync(process.argv[2],'utf8'),b=fs.readFileSync(process.argv[3],'utf8');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
assert.equal(sha(a),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
assert.equal(sha(b),'1d755de8914dba529e7950e22463c9a9d63d929234a3e5fb78480e5e29e1a49f');
const match=s=>s.match(/const afA05Sheets = (\{.*?\});\n/s)[1];
const s=JSON.parse(match(a)),t=JSON.parse(match(b));let cases=0;
const old=a.match(/ctx\.drawImage\(im,frame%sh\.cols\*c,Math\.floor\(frame\/sh\.cols\)\*c,c,c,-c\*scale\/2,-ground\*scale,c\*scale,c\*scale\);/)[0];
const start=b.indexOf('if(sh.trim){const [tx,ty,tw,th]=sh.trim;');
const end=b.indexOf('ctx.restore();',start),next=b.slice(start,end);
const run=(code,sh,frame,scale)=>{
 let args;
 new Function('ctx','im','sh','frame','c','ground','scale',code)({drawImage:(...v)=>{args=v.slice(1)}},null,sh,frame,sh.cell,sh.cell*453/555,scale);
 return args;
};
for(const k of Object.keys(s))for(let f=0;f<s[k].count;f++)for(const scale of [.15,.4,1,2]){
 const x=run(old,s[k],f,scale),y=run(next,t[k],f,scale);
 if(k!=='transition')assert.deepEqual(x,y);
 else{
  const [tx,ty,tw,th]=t[k].trim;
  assert.equal(y[0],f%t[k].cols*tw);
  assert.equal(y[1],Math.floor(f/t[k].cols)*th);
  for(const [v,w] of [[y[4],x[4]+tx*scale],[y[5],x[5]+ty*scale],[y[6],tw*scale],[y[7],th*scale]])assert(Math.abs(v-w)<1e-9);
 }
 cases++;
}
assert.equal(cases,656);
console.log(JSON.stringify({cases,scope:'mock Canvas drawImage coordinate equivalence; not native pixels/FPS'}));
