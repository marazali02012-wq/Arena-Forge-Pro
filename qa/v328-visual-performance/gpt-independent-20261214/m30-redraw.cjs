'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const raw=fs.readFileSync(process.argv[2]);
const sourceHash=sha(raw);
assert(['bcd7f00e339883499fba614eb1c5e0ba45a8d32c272341adcb5dbc6a45ca119b','c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'].includes(sourceHash),'unrecognized source');
const src=raw.toString(), extract=(a,b)=>{let i=src.indexOf(a),j=src.indexOf(b,i);assert(i>=0&&j>i);return src.slice(i,j);};
const wk=extract('const afWK=','function afA06Draw');
const original=extract('function afA06Draw(','\n}')+'\n}';
const before='const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;\n if(moving)st.gait=(st.gait+d/.065)%1;';
const after='const d=(u.x-st.x)*facing,advanced=st.lane===u.lane&&d>.00001&&d<.13;\n const moving=advanced||(d===0&&st.lane===u.lane&&st.walkAt===elapsed&&st.walkFacing===facing&&st.walkScreenX===x);\n st.walkAt=moving?elapsed:null;st.walkFacing=facing;st.walkScreenX=x;\n if(advanced)st.gait=(st.gait+d/.065)%1;';
assert.equal(original.split(before).length,2);const candidate=original.replace(before,after);assert.equal(candidate.replace(after,before),original);
const bounds=JSON.parse(src.match(/const afA06Bounds=(\[.*?\]),afA06State/)[1]);
function fixture(code,width,lane,team){
 let paint,last;const c={ctx:{save(){},restore(){},translate(){},scale(){},globalAlpha:1,drawImage(im,...args){paint=[im.kind,...args];}},Image:class{complete=true;naturalWidth=1056;kind='WK2';},afA06Sprite:{complete:true,naturalWidth:1408,kind:'legacy'},afA06Bounds:bounds,afA06State:new WeakMap(),af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Scale:()=>.25,af321Mode:'2d',af285PoseOf:u=>u.pose,window:{__A06Audit:{set:(u,v)=>{last=v;}}}};
 vm.createContext(c);vm.runInContext(wk+code,c);const direction=team==='ally'?1:-1,u={x:.5,hp:100,lane,team,facingDir:direction};
 function draw(t,delta=0){c.elapsed=t;u.x+=delta*direction/width;paint=null;last=null;const handled=c.afA06Draw(u,{kind:'af37_ates_elementali'},{},u.x*width,100+lane*20,80,1);return {handled,key:last?.key,frame:last?.frame,paint,gait:c.afA06State.get(u)?.gait};}
 return {draw,u,direction};
}
let cases=0,oldFailures=0;
for(const width of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy']){
 const old=fixture(original,width,lane,team),next=fixture(candidate,width,lane,team);
 for(const f of [old,next])assert.equal(f.draw(1).key,'idle');
 const a=old.draw(1.05,4),b=next.draw(1.05,4);assert.deepEqual(a,b);assert.equal(a.key,'walk');
 assert.equal(old.draw(1.05).key,'idle');oldFailures++;
 assert.deepEqual(next.draw(1.05),b);cases++;
 assert.equal(next.draw(1.06).key,'idle');cases++;
 const f=fixture(candidate,width,lane,team);f.draw(2);f.draw(2.05,4);f.u.facingDir*=-1;assert.equal(f.draw(2.05).key,'idle');cases++;
 const g=fixture(candidate,width,lane,team);g.draw(3);g.draw(3.05,4);g.u.lane=(lane+1)%3;assert.equal(g.draw(3.05).key,'idle');cases++;
 for(const kind of ['hurt','special','normal','dead']){
   const x=fixture(original,width,lane,team),y=fixture(candidate,width,lane,team);
   for(const v of [x,y]){v.draw(4);v.draw(4.05,4);if(kind==='hurt')v.u.hp=90;if(kind==='special')v.u.pose={s:1,p:.8};if(kind==='normal')v.u._afA06ContactAt=4.05;if(kind==='dead')v.u.hp=0;}
   assert.deepEqual(x.draw(4.05),y.draw(4.05));cases++;
 }
}
console.log(JSON.stringify({sourceHash,functionHash:sha(original),candidateFunctionHash:sha(candidate),oldFailures,cases,scope:'actual extracted JS, mock Canvas, no native battle'}));
