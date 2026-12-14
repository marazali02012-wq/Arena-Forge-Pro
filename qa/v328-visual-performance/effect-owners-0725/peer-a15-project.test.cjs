'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
const [base,changed,guard]=process.argv.slice(2).map(p=>fs.readFileSync(p));
assert.equal(sha(base),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
assert.equal(sha(guard),'33dd25fa7e1459d5fda8ebbc9550b16cfd6f85e428fd82478f049ee163a0af14');
const bs=base.toString(),wk=bs.slice(bs.indexOf('const afWK=(()=>'),bs.indexOf('function afA06Draw'));
const bounds=JSON.parse(bs.match(/const afA15Bounds=(\[.*?\]),afA15State/)[1]);
function read(x){const s=x.toString(),mark='function afA15Draw(';const i=s.indexOf(mark),j=s.indexOf('\n}',i)+2;assert(i>=0&&j>i&&s.indexOf(mark,i+1)<0);return s.slice(i,j);}
const src=[read(base),read(changed),read(guard)];
assert(src[1].includes("if(key!=='walk')st.wkX=x;")&&src[1].includes('st.walkScreenX===x'));
function run(code,dir,width,displacement,repeat){
 let paint,receipt;
 const model={ctx:{save(){},restore(){},translate(){},scale(s){assert.equal(s,dir)},drawImage(i,sx,sy,w){paint={atlas:i.kind,frame:sx/w+4*sy/w};},globalAlpha:1},Image:class{kind='wk2';complete=true;naturalWidth=1056;},afA15Sprite:{kind:'legacy',complete:true,naturalWidth:1536},af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Scale:()=>1,afA15Bounds:bounds,afA15State:new WeakMap(),af321Mode:'2d',af285PoseOf:()=>null,units:[],window:{__A15Audit:{set:(u,v)=>receipt=v}}};
 vm.createContext(model);vm.runInContext(wk+code,model);
 const target={hp:100},u={x:.5,lane:1,team:dir===1?'ally':'enemy',facingDir:dir,hp:100,_afTgt:target};model.units=[target];
 const draw=(t,dx=0,off=0)=>{u.x+=dx*dir/width;model.elapsed=t;assert(model.afA15Draw(u,{kind:'af37_tas_devi'},{},u.x*width+dir*off,170,80,1));return {...paint,key:receipt.key,phase:model.afA15State.get(u).wk||0};};
 const idle=draw(0),walk=draw(.05,4),repaint=repeat?draw(.05,0,displacement):null,next=draw(.10,3);
 return {idle,walk,repaint,next};
}
const cases=[];let divergent=0;
for(const w of [740,800])for(const dir of [-1,1])for(const jump of [-80,80,0]) {
 const noPaint=src.map(c=>run(c,dir,w,jump,false));
 const result=src.map(c=>run(c,dir,w,jump,true));
 assert.deepEqual(result[0].next,noPaint[0].next);
 assert.deepEqual(result[2].next,noPaint[2].next);
 if(jump===-80){assert.notDeepEqual(result[1].next,noPaint[1].next);divergent++;}
 if(jump===0)assert.deepEqual(result[1].repaint,result[1].walk);
 cases.push({w,dir,jump,noPaint,result});
}
console.log(JSON.stringify({stock:sha(base),candidate:sha(changed),guarded:sha(guard),total:cases.length,divergent,cases},null,2));
