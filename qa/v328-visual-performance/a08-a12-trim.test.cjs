'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const a=fs.readFileSync(process.argv[2],'utf8'),b=fs.readFileSync(process.argv[3],'utf8');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
assert.equal(sha(a),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
assert.equal(sha(b),'0ea845ce8f162335e919a39cc870660165b0d91b74cbdc45103ce726f65b4e30');
const specs=[['afA08Image',352,176,310,25,28,298,286],['afA09Image',352,176,310,16,11,290,303],['afA10SpriteImage',352,176,310,24,17,292,297],['afA11Image',400,235,350,27,76,339,278],['afA12Image',384,190,340,28,55,298,289]];
let cases=0;
for(const [img,c,ax,ay,tx,ty,w,h] of specs){
 const prefix='ctx.drawImage('+img+',',cut=s=>{const i=s.indexOf(prefix);assert(i>=0&&s.indexOf(prefix,i+1)<0);return s.slice(i,s.indexOf(';',i)+1);};
 const run=(code,frame,scale)=>{let args;new Function('ctx',img,'frame','scale',code)({drawImage:(...v)=>{args=v.slice(1)}},null,frame,scale);return args;};
 for(let frame=0;frame<20;frame++)for(const scale of [.15,.4,1,2]){
  const p=run(cut(a),frame,scale),q=run(cut(b),frame,scale);
  assert.deepEqual(p.slice(0,4),[frame%4*c,Math.floor(frame/4)*c,c,c]);
  assert.deepEqual(q.slice(0,4),[frame%4*w,Math.floor(frame/4)*h,w,h]);
  for(const [v,z] of [[p[4],-ax*scale],[p[5],-ay*scale],[q[4],p[4]+tx*scale],[q[5],p[5]+ty*scale],[q[6],w*scale],[q[7],h*scale]])assert(Math.abs(v-z)<1e-9);
  cases++;
 }
}
assert.equal(cases,400);console.log(JSON.stringify({cases,scope:'mock drawImage geometry, 100 frames x 4 scales'}));
