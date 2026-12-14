'use strict';
const fs=require('node:fs'), vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const raw=fs.readFileSync(process.argv[2]);
const base='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743';
assert.equal(hash(raw),base);
const src=raw.toString(), wk=src.slice(src.indexOf('const afWK=(()=>'),src.indexOf('function afA06Draw'));
const edits=['A06','A07','A15'].map(k=>{const a=src.indexOf('function af'+k+'Draw('), original=src.slice(a,src.indexOf('\n}',a)+2);
const token=" if(!(key==='walk'&&afWK.draw("; assert.equal(original.split(token).length,2);
return {k, original, next:original.replace(token," if(elapsed>(st.wkDrawAt??-Infinity)){const screenStep=(x-st.wkDrawX)*facing;if(key==='hurt'&&moving&&Number.isFinite(st.wkX)&&screenStep>0&&screenStep<px*.5)st.wkX=x;st.wkDrawAt=elapsed;st.wkDrawX=x;}\n"+token)};});
let patched=src;
for(const {original,next} of edits){assert.equal(patched.split(original).length,2);patched=patched.replace(original,()=>next);}
let reverse=patched;
for(const {original,next} of edits.slice().reverse())reverse=reverse.replace(next,()=>original);
assert(Buffer.from(reverse).equals(raw));
function trial(e,facing,variant,dup,scenario,width){
 const {k,original,next}=e,prefix='af'+k, name=prefix+'Draw';
 let last;
 const c={window:{['__'+k+'Audit']:{set:(u,v)=>last=v}},ctx:{globalAlpha:1,save(){},restore(){},translate(){},scale(v){this.facing=v},drawImage(im,...a){this.draw={atlas:im.kind,frame:a[0]/a[2]+4*a[1]/a[3],x:a[4],y:a[5]}}},Image:class{kind='WK2';complete=true;naturalWidth=1056},af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Scale:()=>1,af321Mode:'2d',af285PoseOf:()=>null,afA07IceContact:new WeakMap(),af321Heals:[],units:[],[prefix+'Sprite']:{kind:'legacy',complete:true,naturalWidth:100},[prefix+'State']:new WeakMap(),[prefix+'Bounds']:JSON.parse(src.match(new RegExp("const "+prefix+"Bounds=(\\[.*?\\]),"+prefix+"State"))[1])};
 vm.createContext(c);vm.runInContext(wk+(variant?next:original),c);
 const target={hp:100},u={x:.5,lane:1,hp:100,facingDir:facing,_afTgt:target,team:facing===1?'ally':'enemy'}; c.units=[target];
 const states=c[prefix+'State'];
 function tick(t,dx=0,hp=u.hp){u.x+=facing*dx/width;u.hp=hp;c.elapsed=t;
 assert(c[name](u,{kind:k},{},u.x*width,170,80,1)); assert.equal(c.ctx.facing,facing);
 return {pose:last.key,...c.ctx.draw,phase:states.get(u).wk||0};}
 const idle=tick(0),walk=tick(.05,4);
 if(scenario==='normal')return {idle,walk,after:tick(.10,3)};
 if(scenario==='stun')u.stunUntil=.45;
 const h1=tick(.10,6,90),same=dup?tick(.10):null,h2=tick(.21,14),h3=tick(.33,14),resume=tick(.47,3);
 const resumeDup=dup?tick(.47):null,after=tick(.51,3);
 return {idle,walk,h1,same,h2,h3,resume,resumeDup,after};
}
const rows=[];
for(const e of edits)for(const width of [740,800])for(const direction of [-1,1])for(const scenario of ['normal','hurt','stun']){
 const original=trial(e,direction,false,true,scenario,width),candidate=trial(e,direction,true,true,scenario,width);
 if(scenario==='normal') {assert.deepEqual(original,candidate);}
 else {
  for(const h of ['h1','same','h2','h3']){assert.equal(original[h].pose,'hurt');assert.equal(original[h].frame,candidate[h].frame);}
  assert.deepEqual(candidate.h1,candidate.same);
  assert.equal(original.resume.atlas,'WK2');assert.equal(candidate.resume.atlas,'WK2');
  assert(original.resume.phase-candidate.resume.phase>.17);
  assert(original.resume.frame>candidate.resume.frame);
  assert.equal(candidate.resumeDup.pose,'idle'); // Existing duplicate-walk pose quirk, intentionally not fixed here.
  assert.deepEqual(candidate.after,trial(e,direction,true,false,scenario,width).after);
 }
 rows.push({k:e.k,width,direction,scenario,original,candidate});
}
if(process.argv[3])fs.writeFileSync(process.argv[3],Buffer.from(patched),{flag:'wx'});
console.log(JSON.stringify({base,candidate:hash(Buffer.from(patched)),bytes:Buffer.byteLength(patched),reverse:true,rows},null,2));
