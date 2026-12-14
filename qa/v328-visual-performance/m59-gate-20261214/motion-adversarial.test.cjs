'use strict';
const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict'),crypto=require('crypto');
const raw=fs.readFileSync(process.argv[2]);
assert.equal(crypto.createHash('sha256').update(raw).digest('hex'),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const src=raw.toString();
const body=name=>{let a=src.indexOf('function '+name+'(');return src.slice(a,src.indexOf('\n}',a)+2)};
const wk=src.slice(src.indexOf('const afWK=(()=>'),src.indexOf('function afA06Draw'));
const motion='const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;';
function trial(k,variant,scenario){
 const prefix='af'+k,name=prefix+'Draw';
 let f=body(name);
 if(variant!=='original'){
  const next='const d=(u.x-st.x)*facing,advanced=d>.00001&&d<.13,moving=st.lane===u.lane&&(advanced||(d===0&&st.walkAt===elapsed'+(variant==='guarded'?'&&st.walkFacing===facing':'')+'));\n st.walkAt=moving?elapsed:null;'+(variant==='guarded'?'st.walkFacing=facing;':'');
  f=f.replace(motion,next).replace(k==='A15'?'else if(hurt>=0&&hurt<.36)':'else if(elapsed-st.hurt<.24)',k==='A15'?(variant==='guarded'?'else if(!(moving&&(u.stunUntil||0)<=elapsed)&&hurt>=0&&hurt<.36)':'else if(!moving&&hurt>=0&&hurt<.36)'):'else if(!moving&&elapsed-st.hurt<.24)');
 }
 let last=null,c={window:{['__'+k+'Audit']:{set:(u,v)=>{last=v}}},ctx:{globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(...a){c.paint=a.slice(1)}},Image:class{complete=true;naturalWidth=1056},af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Scale:()=>0.25,af321Mode:'2d',af285PoseOf:u=>u.pose,AF285_WIND:1,AF285_CAST:2,units:[],[prefix+'Sprite']:{complete:true,naturalWidth:100},[prefix+'State']:new WeakMap(),[prefix+'Bounds']:JSON.parse(src.match(new RegExp("const "+prefix+"Bounds=(\\[.*?\\]),"+prefix+"State"))[1])}; 
 vm.createContext(c);vm.runInContext(wk+f,c);
 const target={hp:100};c.units=[target];const u={x:.1,lane:1,hp:100,facingDir:1,_afTgt:target,team:'ally'};
 const draw=t=>{c.elapsed=t;c[name](u,{kind:k},{},u.x*740,100,80,0);return {key:last.key,cell:c.paint.slice(0,4),offset:c.paint[4],y:c.paint[5]}};
 draw(1);u.x=.107;draw(1.04);u.x=.114;u.hp=90;
 if(scenario==='stun')u.stunUntil=1.24;
 if(scenario==='priority')u.pose={s:1,p:.5};
 const first=draw(1.08);if(scenario==='turn')u.facingDir=-1;const again=draw(1.08);
 return [first,again];
}
for(const k of ['A06','A15'])for(const s of ['health','stun','turn','priority']){
 let result=Object.fromEntries(['original','proposed','guarded'].map(v=>[v,trial(k,v,s)]));console.log(k,s,JSON.stringify(result));
 if(s==='health'){assert.equal(result.original[0].key,'hurt');assert.equal(result.proposed[0].key,'walk');assert.deepEqual(result.proposed[0],result.proposed[1]);}
 if(s==='stun'&&k==='A15'){assert.equal(result.original[0].key,'hurt');assert.equal(result.proposed[0].key,'idle');assert.equal(result.guarded[0].key,'hurt');}
 if(s==='turn'){assert.equal(result.proposed[1].key,'walk');assert.equal(result.guarded[1].key,'hurt');}
 if(s==='priority'){assert.deepEqual(result.original,result.proposed);assert.deepEqual(result.original,result.guarded);}
}
