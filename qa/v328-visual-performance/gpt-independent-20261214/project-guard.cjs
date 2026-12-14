'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]),s=raw.toString();a.equal(sha(raw),'18b02991c5d9b14cc5f3837cf086305ff9302adc7e7113240d84ac9a6b56f483');
const fn=name=>{const p='function '+name+'(';a.equal(s.split(p).length,2);const i=s.indexOf(p);return s.slice(i,s.indexOf('\n}',i)+2)};
const old=' const d=(u.x-st.x)*facing,advanced=';
const add=` // A second projection of the same simulation state must not change the stride anchor.
 if(st.drawAt===elapsed&&st.x===u.x&&st.lane===u.lane&&st.hp===u.hp&&st.drawFacing===facing&&st.drawScreenX!==x){
  st={...st,wkX:x,fl3X:x,walkScreenX:x};
 }
 st.drawAt=elapsed;st.drawFacing=facing;st.drawScreenX=x;
`;
const wk=s.slice(s.indexOf('const afWK=(()=>'),s.indexOf('function afA06Draw')).replace(/data:image\/webp;base64,[A-Za-z0-9+/=]+/g,'mock-atlas');
const fl=s.match(/const afFL3E=\{[^}]+\};/)[0]+s.slice(s.indexOf('function afFL3('),s.indexOf('/* CLAUDE-WK2:'));
let output=s,cases=0,red=0;const records=[];
for(const k of ['A06','A07','A13','A14','A15']){
 const name='af'+k+'Draw',orig=fn(name);a.equal(orig.split(old).length,2);const next=orig.replace(old,add+old);output=output.replace(orig,()=>next);new vm.Script(next);
 const compiled=new Map([orig,next].map(code=>[code,new vm.Script(fl+wk+code)]));
 const bounds=JSON.parse(s.match(new RegExp('const af'+k+'Bounds=(\\[.*?\\]),af'+k+'State'))[1]);
 function fixture(code,width,lane,dir){let info,paint;const p='af'+k,c={window:{['__'+k+'Audit']:{set:(u,v)=>info=v}},ctx:{globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(im,...args){paint=[im.kind,...args]}},Image:class{complete=true;naturalWidth=1056;kind='WK2'},af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Scale:()=>1,af321Mode:'2d',af285PoseOf:u=>u.pose,AF285_WIND:1,AF285_CAST:2,units:[],[p+'Sprite']:{complete:true,naturalWidth:1536,kind:'legacy'},[p+'State']:new WeakMap(),[p+'IceContact']:new WeakMap(),[p+'Bounds']:bounds};vm.createContext(c);compiled.get(code).runInContext(c);const target={hp:100};c.units=[target];const u={x:.5,lane,hp:100,facingDir:dir,_afTgt:target,team:dir===1?'ally':'enemy'};return {u,draw(t,dx=0,off=0){c.elapsed=t;u.x+=dx*dir/width;info=null;paint=null;c[name](u,{kind:k},{},u.x*width+dir*off,100,80,0);const st=c[p+'State'].get(u);return {key:info?.key,frame:info?.frame,paint,gait:st?.gait,wk:st?.wk||0}}};}
 for(const width of [740,800])for(const lane of [0,1,2])for(const dir of [-1,1]){
  for(const off of [-80,-10,0,10,80])for(const mode of ['walk','hurt','normal']){
   function run(code,repeat){const f=fixture(code,width,lane,dir);f.draw(0);if(mode==='hurt')f.u.hp=90;if(mode==='normal')f.u['_af'+k+'ContactAt']=.05;const first=f.draw(.05,4);const repaint=repeat?f.draw(.05,0,off):null;const after=f.draw(.10,3);return {first,repaint,after};}
   const o=run(orig,false),op=run(orig,true),n=run(next,false),np=run(next,true);a.deepEqual(n,o);a.deepEqual(np.after,n.after,k+' '+off+' '+mode);a.deepEqual(np.repaint,n.first);if(JSON.stringify(op.after)!==JSON.stringify(o.after))red++;cases++;
  }
 }
 records.push({name,old:sha(orig),new:sha(next)});
}
let rev=output;for(const r of records){const i=rev.indexOf('function '+r.name+'('),j=rev.indexOf('\n}',i)+2;rev=rev.slice(0,i)+fn(r.name)+rev.slice(j);}a.equal(rev,s);if(process.argv[3])fs.writeFileSync(process.argv[3],output,{flag:'wx'});console.log(JSON.stringify({source:sha(raw),candidate:sha(output),cases,red,records,scope:'extracted five draw functions, mock Canvas, transient projection only'}));
