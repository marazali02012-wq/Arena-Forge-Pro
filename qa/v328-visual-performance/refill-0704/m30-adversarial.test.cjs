'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]);a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const s=raw.toString(), start=s.indexOf('function afA06Draw('),stock=s.slice(start,s.indexOf('\n}',start)+2),wk=s.slice(s.indexOf('const afWK='),start);
const before='const d=(u.x-st.x)*facing,moving=st.lane===u.lane&&d>.00001&&d<.13;\n if(moving)st.gait=(st.gait+d/.065)%1;';
const after='const d=(u.x-st.x)*facing,advanced=st.lane===u.lane&&d>.00001&&d<.13;\n const moving=advanced||(d===0&&st.lane===u.lane&&st.walkAt===elapsed&&st.walkFacing===facing&&st.walkScreenX===x);\n st.walkAt=moving?elapsed:null;st.walkFacing=facing;st.walkScreenX=x;\n if(advanced)st.gait=(st.gait+d/.065)%1;';
const tok=" if(!(key==='walk'&&afWK.draw(",ins=" if(elapsed>(st.wkDrawAt??-Infinity)){const screenStep=(x-st.wkDrawX)*facing;if(key==='hurt'&&moving&&Number.isFinite(st.wkX)&&screenStep>0&&screenStep<px*.5)st.wkX=x;st.wkDrawAt=elapsed;st.wkDrawX=x;}\n";
a.equal(stock.split(before).length,2);a.equal(stock.split(tok).length,2);
const A=t=>t.replace(tok,ins+tok), R=t=>t.replace(before,after);
a.equal(A(R(stock)),R(A(stock)));a(Buffer.from(s.replace(stock,()=>A(R(stock))).replace(A(R(stock)),()=>stock)).equals(raw));
const src={stock,redraw:R(stock),anchor:A(stock),combined:A(R(stock))};
function harness(code,w,dir,offset=0){
 let last,paint;
 const ctx={save(){},restore(){},translate(x){this.x=x},scale(f){this.f=f},globalAlpha:1,drawImage(im,...v){paint={atlas:im.kind,frame:v[0]/v[2]+4*v[1]/v[3],offset:v[4],screen:this.x,facing:this.f}}};
 const states=new WeakMap(),c={ctx,Image:class{complete=true;naturalWidth=1056;kind='WK2'},afA06Sprite:{complete:true,naturalWidth:1408,kind:'legacy'},afA06Bounds:JSON.parse(s.match(/const afA06Bounds=(\[.*?\]),afA06State/)[1]),afA06State:states,af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Scale:()=>1,af321Mode:'2d',af285PoseOf:u=>u.pose,window:{__A06Audit:{set:(u,v)=>last=v}}};
 vm.createContext(c);vm.runInContext(wk+code,c);
 const u={x:.5,hp:100,team:dir===1?'ally':'enemy',lane:1,facingDir:dir};
 const draw=(t,dx=0,screen=offset)=>{u.x+=dir*dx/w;c.elapsed=t;a(c.afA06Draw(u,{kind:'af37_ates_elementali'},{},u.x*w+dir*screen,170,80,1));const st=states.get(u);return {pose:last.key,...paint,wkX:st.wkX,phase:st.wk||0,gait:st.gait}};
 return {u,draw};
}
function run(code,w,dir,kind){
 const {u,draw}=harness(code,w,dir);
 const idle=draw(0),first=draw(.05,4);
 if(kind==='redraw'||kind==='screen'){
   const repeated=draw(.05,0,kind==='screen'?-80:0),next=draw(.10,3);
   return {idle,first,repeated,next};
 }
 if(kind==='face'){u.facingDir=-dir;return {idle,first,repeated:draw(.05)};}
 if(kind==='hurt'||kind==='stun'){u.hp=90;if(kind==='stun')u.stunUntil=.4;}
 if(kind==='wind'){u._af290WindAt=.065;u._af290WindEnd=.35;}
 if(kind==='contact')u._afA06ContactAt=.10;
 if(kind==='special')u.pose={s:1,p:.5};
 const step=[draw(.10,6),draw(.10),draw(.21,14),draw(.33,14)];
 u._af290WindEnd=0;u._afA06ContactAt=null;u.pose=null; // leave hurt naturally; explicit cut of strike bridge after its sample
 const resume=draw(.47,3),repeated=draw(.47),next=draw(.51,3);
 return {idle,first,step,resume,repeated,next};
}
const rows=[];
for(const w of [740,800])for(const dir of [-1,1])for(const type of ['redraw','screen','face','hurt','stun','wind','contact','special']){
 const m=Object.fromEntries(Object.entries(src).map(([k,v])=>[k,run(v,w,dir,type)]));const {stock:S,redraw:R,anchor:A,combined:C}=m;
 for(const v of Object.values(m))a.deepEqual(v.first,S.first);
 if(type==='redraw'){a.equal(S.repeated.pose,'idle');a.equal(A.repeated.pose,'idle');a.deepEqual(R.repeated,R.first);a.deepEqual(C.repeated,C.first);a.deepEqual(C.next,S.next);}
 else if(type==='screen'){for(const v of Object.values(m))a.equal(v.repeated.pose,'idle');a.deepEqual(R.next,S.next);a.deepEqual(C.next,A.next);a.deepEqual(C.next,S.next);}
 else if(type==='face'){for(const v of Object.values(m))a.equal(v.repeated.pose,'idle');}
 else{
  const pose=type==='hurt'||type==='stun'?'hurt':type==='special'?'special':'normal';
  for(const v of Object.values(m)){a.equal(v.step[0].pose,pose);a.equal(v.step[1].pose,pose);a.equal(v.step[0].frame,v.step[1].frame);}
  a.deepEqual(A.resume,C.resume);a.deepEqual(S.resume,R.resume);
  a.deepEqual(C.repeated,C.resume);a.deepEqual(R.repeated,R.resume);
  if(type==='hurt'||type==='stun')a(A.resume.phase<S.resume.phase);else a.deepEqual(A.resume,S.resume);
 }
 rows.push({w,dir,type,m});
}
console.log(JSON.stringify({base:sha(raw),fn:Object.fromEntries(Object.entries(src).map(([k,v])=>[k,sha(v)])),composedHTML:sha(s.replace(stock,()=>src.combined)),rows},null,2));
