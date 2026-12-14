'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const a=fs.readFileSync(process.argv[2],'utf8'),b=fs.readFileSync(process.argv[3],'utf8');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
assert.equal(sha(a),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
assert.equal(sha(b),'2d86a78ef57f0cf42d47bce18f10dffd813cf91464bdfa59ea78024495220513');
const read=s=>JSON.parse(s.match(/const afA05Sheets = (\{.*?\});\n/s)[1]);
const x=read(a),y=read(b);let cases=0;
const old=a.match(/ctx\.drawImage\(im,frame%sh\.cols\*c,Math\.floor\(frame\/sh\.cols\)\*c,c,c,-c\*scale\/2,-ground\*scale,c\*scale,c\*scale\);/)[0];
const start=b.indexOf('if(sh.trim){const [tx,ty,tw,th]=sh.trim;');
const end=b.indexOf('ctx.restore();',start);const next=b.slice(start,end);
function run(code,sh,frame,scale){let args;new Function('ctx','im','sh','frame','c','ground','scale',code)({drawImage:(...v)=>{args=v.slice(1)}},null,sh,frame,sh.cell,sh.cell*453/555,scale);return args;}
for(const k of Object.keys(x))for(let f=0;f<x[k].count;f++)for(const scale of [.15,.4,1,2]){
 const p=run(old,x[k],f,scale),q=run(next,y[k],f,scale),[tx,ty,tw,th]=y[k].trim;
 assert.deepEqual(q.slice(0,4),[f%y[k].cols*tw,Math.floor(f/y[k].cols)*th,tw,th]);
 for(const [v,w] of [[q[4],p[4]+tx*scale],[q[5],p[5]+ty*scale],[q[6],tw*scale],[q[7],th*scale]])assert(Math.abs(v-w)<1e-9);
 cases++;
}
assert.equal(cases,656);console.log(JSON.stringify({cases,scope:'mock Canvas drawImage geometry, all 164 frames and four scales'}));
