'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const raw=fs.readFileSync(process.argv[2]);a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const src=raw.toString(),extract=(p,q)=>{let i=src.indexOf(p),j=src.indexOf(q,i);a(i>=0&&j>i);return src.slice(i,j);};
const wk=extract('const afWK=','function afA06Draw');
const orig=extract('function afA07Draw(','\n}')+'\n}';
const before='const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;\n if(moving)st.gait=(st.gait+d/.065)%1;';
const after='const d=(u.x-st.x)*facing,advanced=st.lane===u.lane&&d>.00001&&d<.13;\n const moving=advanced||(d===0&&st.lane===u.lane&&st.walkAt===elapsed&&st.walkFacing===facing&&st.walkScreenX===x);\n st.walkAt=moving?elapsed:null;st.walkFacing=facing;st.walkScreenX=x;\n if(advanced)st.gait=(st.gait+d/.065)%1;';
const mark=" if(!(key==='walk'", anchor=" if(key!=='walk')st.wkX=x;\n"+mark;
a.equal(orig.split(mark).length,2);a.equal(orig.split(before).length,2);
const phase=orig.replace(mark,anchor),candidate=phase.replace(before,after);
a.equal(candidate.replace(after,before).replace(anchor,mark),orig);
const bounds=JSON.parse(src.match(/const afA07Bounds=(\[.*?\]),afA07State/)[1]);
function fixture(code,width,lane,team){
 let paint,last;const c={ctx:{save(){},restore(){},translate(){},scale(){},globalAlpha:1,drawImage(im,...args){paint=[im.kind,...args];}},Image:class{complete=true;naturalWidth=1056;kind='WK2';},afA07Sprite:{complete:true,naturalWidth:1408,kind:'legacy'},afA07Bounds:bounds,afA07State:new WeakMap(),afA07IceContact:new WeakMap(),af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Scale:()=>1,af321Mode:'2d',af285PoseOf:u=>u.pose,window:{__A07Audit:{set:(u,v)=>{last=v;}}}};
 vm.createContext(c);vm.runInContext(wk+code,c);const direction=team==='ally'?1:-1,u={x:.5,hp:100,lane,team,facingDir:direction};
 function draw(t,delta=0){c.elapsed=t;u.x+=delta*direction/width;paint=null;last=null;const handled=c.afA07Draw(u,{kind:'af37_buz_elementali'},{},u.x*width,100+lane*20,80,1);return {handled,key:last?.key,frame:last?.frame,paint,gait:c.afA07State.get(u)?.gait};}
 return {draw,u,c};
}
let cases=0,reproduced=0;const comparisons=[];
for(const width of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy']){
 const old=fixture(phase,width,lane,team),next=fixture(candidate,width,lane,team);
 for(const f of [old,next])a.equal(f.draw(1).key,'idle');
 const x=old.draw(1.05,4),y=next.draw(1.05,4);a.deepEqual(x,y);a.equal(x.key,'walk');
 const fail=old.draw(1.05),fixed=next.draw(1.05);a.equal(fail.key,'idle');reproduced++;a.deepEqual(fixed,y);cases++;
 comparisons.push({width,lane,team,original:fail,candidate:fixed});
 a.equal(next.draw(1.06).key,'idle');cases++;
 const f=fixture(candidate,width,lane,team);f.draw(2);f.draw(2.05,4);f.u.facingDir*=-1;a.equal(f.draw(2.05).key,'idle');cases++;
 const g=fixture(candidate,width,lane,team);g.draw(3);g.draw(3.05,4);g.u.lane=(lane+1)%3;a.equal(g.draw(3.05).key,'idle');cases++;
 for(const kind of ['hurt','special','normal','wind','dead']){
  const p=fixture(phase,width,lane,team),q=fixture(candidate,width,lane,team);
  for(const v of [p,q]){v.draw(4);v.draw(4.05,4);if(kind==='hurt')v.u.hp=90;if(kind==='special'){v.u.pose={s:2,p:.8};v.u._af285C={};v.c.afA07IceContact.set(v.u._af285C,4.05);}if(kind==='normal')v.u._afA07ContactAt=4.05;if(kind==='wind'){v.u._af290WindAt=4;v.u._af290WindEnd=4.3;}if(kind==='dead')v.u.hp=0;}
  const p1=p.draw(4.05),q1=q.draw(4.05);a.deepEqual(p1,q1);a.equal(q1.key,({hurt:'hurt',special:'special',normal:'normal',wind:'normal',dead:undefined})[kind]);cases++;
 }
 const z=fixture(candidate,width,lane,team);z.draw(0);z.draw(.05,4);z.u.hp=90;z.draw(.10,6);z.draw(.21,14);z.draw(.33,14);const resume=z.draw(.35,3);a.equal(resume.key,'walk');a.equal(resume.paint[1]/264+4*resume.paint[2]/264,0);a.deepEqual(z.draw(.35),resume);cases++;
}
console.log(JSON.stringify({sourceHash:sha(raw),originalFunctionHash:sha(orig),phaseFunctionHash:sha(phase),candidateFunctionHash:sha(candidate),reproduced,cases,comparisons,scope:'extracted actual R4 renderer, mock Canvas only'}));
if(process.argv[3]){const out=src.replace(orig,()=>candidate);a.equal(out.replace(candidate,()=>orig),src);fs.writeFileSync(process.argv[3],out,{flag:'wx'});console.error(sha(out));}
