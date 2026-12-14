'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]),s=raw.toString(),pin='3d705f1db28107cca05f57cabf8dc465d143ddd502a92200fcad54f7d651353f';a.equal(sha(raw),pin);
const fn=name=>{const p='function '+name+'(';a.equal(s.split(p).length,2);const i=s.indexOf(p);return s.slice(i,s.indexOf('\n}',i)+2)};
const old='const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;';
const repl='const d=(u.x-st.x)*facing,advanced=st.lane===u.lane&&d>.00001&&d<.13;\n const moving=advanced||(d===0&&st.lane===u.lane&&st.walkAt===elapsed&&st.walkFacing===facing&&st.walkScreenX===x);\n st.walkAt=moving?elapsed:null;st.walkFacing=facing;st.walkScreenX=x;';
const wk=s.slice(s.indexOf('const afWK=(()=>'),s.indexOf('function afA06Draw'));
const fl=s.match(/const afFL3E=\{[^}]+\};/)[0]+s.slice(s.indexOf('function afFL3('),s.indexOf('/* CLAUDE-WK2:'));
let output=s,cases=0,red=0;const records=[];
for(const k of ['A13','A14','A15']){
 const name='af'+k+'Draw',orig=fn(name);a.equal(orig.split(old).length,2);let next=orig.replace(old,repl);
 if(k==='A15')next=next.replace('if(moving)st.gait=','if(advanced)st.gait=').replace(" if(!(key==='walk'", " if(key!=='walk')st.wkX=x;\n if(!(key==='walk'");
 else next=next.replace("&&moving)st.gait=","&&advanced)st.gait=");
 a.notEqual(next,orig);output=output.replace(orig,()=>next);new vm.Script(next);
 function fixture(code,width,lane,dir){let info,paint;const p='af'+k,c={window:{['__'+k+'Audit']:{set:(u,v)=>info=v}},ctx:{globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(im,...args){paint=args}},Image:class{complete=true;naturalWidth=1056},af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Scale:()=>.25,af321Mode:'2d',af285PoseOf:u=>u.pose,AF285_WIND:1,AF285_CAST:2,units:[],[p+'Sprite']:{complete:true,naturalWidth:100},[p+'State']:new WeakMap(),[p+'Bounds']:JSON.parse(s.match(new RegExp('const '+p+'Bounds=(\\[.*?\\]),'+p+'State'))[1])};vm.createContext(c);vm.runInContext(fl+wk+code,c);const target={hp:100};c.units=[target];const u={x:.5,lane,hp:100,facingDir:dir,_afTgt:target,team:dir===1?'ally':'enemy'};return {u,draw(t,dx=0){c.elapsed=t;u.x+=dx*dir/width;info=null;paint=null;c[name](u,{kind:k},{},u.x*width,100,80,0);return {key:info?.key,frame:info?.frame,paint,gait:c[p+'State'].get(u)?.gait}}};}
 for(const width of [740,800])for(const lane of [0,1,2])for(const dir of [-1,1]){
  const o=fixture(orig,width,lane,dir),n=fixture(next,width,lane,dir);o.draw(1);n.draw(1);const x=o.draw(1.05,4),y=n.draw(1.05,4);a.equal(x.key,'walk');a.equal(y.key,'walk');a.equal(o.draw(1.05).key,'idle');red++;const z=n.draw(1.05);a.deepEqual(z,y);cases++;a.equal(n.draw(1.06).key,'idle');cases++;
  for(const mode of ['hurt','stun','normal','turn','lane','dead','special']){if(mode==='special'&&k==='A13')continue;const f=fixture(next,width,lane,dir),g=fixture(orig,width,lane,dir);for(const q of [f,g]){q.draw(2);q.draw(2.05,4);if(mode==='hurt'||mode==='stun')q.u.hp=80;if(mode==='stun')q.u.stunUntil=2.5;if(mode==='normal')q.u['_af'+k+'ContactAt']=2.05;if(mode==='turn')q.u.facingDir*=-1;if(mode==='lane')q.u.lane=(lane+1)%3;if(mode==='dead')q.u.hp=0;if(mode==='special')q.u.pose={s:1,p:.5};}const old=g.draw(2.05),now=f.draw(2.05);a.equal(now.key,old.key,k+' '+mode);if(['hurt','stun','normal','dead','special'].includes(mode))a.equal(now.frame,old.frame);cases++;}
  if(k==='A15'){const f=fixture(next,width,lane,dir);f.draw(3);f.draw(3.05,4);f.u.hp=80;f.draw(3.1,6);f.draw(3.25,12);f.draw(3.44,12);const back=f.draw(3.48,3);a.equal(back.key,'walk');a.deepEqual(f.draw(3.48),back);cases++;}
 }
 records.push({name,old:sha(orig),new:sha(next),delta:next.length-orig.length});
}
let rev=output;for(const r of records){const i=rev.indexOf('function '+r.name+'('),j=rev.indexOf('\n}',i)+2;rev=rev.slice(0,i)+fn(r.name)+rev.slice(j);}a.equal(rev,s);if(process.argv[3])fs.writeFileSync(process.argv[3],output,{flag:'wx'});console.log(JSON.stringify({source:pin,candidate:sha(output),cases,red,records,scope:'extracted draw functions, mock canvas, not natural matches'}));
