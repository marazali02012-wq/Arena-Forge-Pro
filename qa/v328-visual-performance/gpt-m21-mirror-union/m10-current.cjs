'use strict';
// QA only. No game assets; checks overlap between existing GPT phase cache and Dot M10 release.
const fs=require('node:fs'),a=require('node:assert/strict'),vm=require('node:vm'),crypto=require('node:crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const pins={baseline:'bcd7f00e339883499fba614eb1c5e0ba45a8d32c272341adcb5dbc6a45ca119b',combined:'fe3676c0e82d28c075e8d2c041365353c3c2334e3a5c0def75b9e6cdd380519f'};
const raw=fs.readFileSync(process.argv[2]),pin=sha(raw);a(Object.values(pins).includes(pin),'unknown source');
const s=raw.toString();
function fn(name){const start='function '+name+'(';a.equal(s.split(start).length,2);const i=s.indexOf(start),j=s.indexOf('\n}',i);a(j>i);return s.slice(i,j+2);}
function edit(s,old,next){a.equal(s.split(old).length,2,'anchor');return s.replace(old,()=>next);}
const orig=fn('af318SkinDraw'),begin=fn('af318SkinBegin');
const oldChanged=' const changed=!e||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane;';
const phaseChanged=` // Refresh at discrete attack/ability edges; keep the existing bounded bake scheduler.
 const tauPhase=Number.isFinite(st?.tau)?(st.tau<0?1:2):0;
 const specialPhase=key._af285S|0,specialStart=specialPhase?(key._af285A||0):0;
 const grip=(st?.P?.bulkGrip?1:0)|(st?.P?.m03Grip?2:0);
 const changed=!e||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane||
   e.poseState!==st||e.tauPhase!==tauPhase||e.specialPhase!==specialPhase||
   e.specialStart!==specialStart||e.grip!==grip;`;
const meta='     e.phase=phase;e.side=side;e.planted=!!walking;';
const phaseMeta='     e.poseState=st;e.tauPhase=tauPhase;e.specialPhase=specialPhase;e.specialStart=specialStart;e.grip=grip;';
const due=' const due=changed||age>48||(walking&&simAge>=30&&phase!==e.phase);';
const dotDue=` const m10Rec=key.heroType==='af37_kizil_duellocu'&&K.name===key.heroType&&key._af285S===3&&!!st?.P?.bulkGrip;
 const m10Released=e?.m10Rec&&!key._af285S&&!st?.P?.bulkGrip&&st?.tau==null;
 const due=changed||m10Released||age>48||(walking&&simAge>=30&&phase!==e.phase);`;
const gpt=pin===pins.baseline?edit(edit(orig,oldChanged,phaseChanged),meta,meta+'\n'+phaseMeta):orig;
a(gpt.includes("const tauPhase=Number.isFinite(st?.tau)?(st.tau<0?1:2):0;")&&gpt.includes("const changed=!e||bowMismatch||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane||")&&gpt.includes(phaseMeta),'phase cache metadata differs; manual inspection required');
const both=edit(edit(gpt,due,dotDue),meta,meta+' e.m10Rec=m10Rec;');
a.equal(edit(edit(both,dotDue,due),meta+' e.m10Rec=m10Rec;',meta),gpt);
function fixture(code){
 let now=100,paint=[],calls=[],fail=false;
 const c={performance:{now:()=>now},diag:{},af318SkinCache:new WeakMap(),af318SkinMade:0,af318SkinBudgetStart:0,afSkinTurn:null,afSkinNext:null,afSkinWait:0,clamp:(v,a,b)=>Math.max(a,Math.min(v,b)),afSkinAnkle:()=>0,af318SkinBake:(K,M,V,cl,e)=>{calls.push(M.id);return fail?null:{K,time:now,q:.5,x0:0,y0:0,canvas:{id:M.id,width:64,height:64}}},ctx:{globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(im){paint.push(im.id)}}};
 vm.createContext(c);vm.runInContext(begin+'\n'+code,c);
 function actor(name){return {heroType:name,hp:100,lane:1,_afHits:0,_af321:{p:.1,wW:0,wA:0,hurt:0,lastT:0,tau:null,P:{}}};}
 function frame(t,actors){now=100+t;c.af318SkinBegin(actors);}
 function draw(u,K,id,t,V){u._af321.lastT=t/1000;const p=paint.length,b=calls.length,handled=c.af318SkinDraw(c.ctx,K,{id},V,1,null,null,u,null);return {handled,paint:paint[p],attempts:calls.length-b,bakes:c.af318SkinMade};}
 return {c,actor,frame,draw,clock(t){now=100+t;},fail(v){fail=v;}};
}
const m10='af37_kizil_duellocu',other='af37_kilicli_asker';let cases=0,releaseCases=0,oldRed=0;
for(const width of [740,800])for(const side of [-1,1])for(const lane of [0,1,2])for(const team of ['ally','enemy'])for(const name of [m10,other])for(const state of [0,1,2,3])for(const grip of [false,true])for(const tau of [null,-.1,.1])for(const block of ['none','count','time','turn','fail']){
 const K={name,mesh:{},img:{complete:true},rig:{fL:[0,0],fR:[0,0]},Hs:128};const V=[side*width/800,0,0,width/800,0,0];
 function run(code){const f=fixture(code),u=f.actor(name);u.team=team;u.lane=lane;u._af285S=3;u._af285A=.001;u._af321.P.bulkGrip=true;f.frame(0,[u]);const start=f.draw(u,K,'recovery',0,V);a.equal(start.paint,'recovery');u._af285S=state;u._af321.P.bulkGrip=grip;u._af321.tau=tau;f.frame(17,[u]);
 if(block==='count')f.c.af318SkinMade=4;
 if(block==='time'){f.c.af318SkinMade=1;f.c.af318SkinBudgetStart-=8;}
 if(block==='turn')f.c.afSkinTurn={};
 if(block==='fail')f.fail(true);
 const first=f.draw(u,K,'next',17,V);f.fail(false);f.frame(33,[u]);const second=f.draw(u,K,'retry',33,V);return {first,second};}
 const x=run(gpt),y=run(both);a.deepEqual(x,y,JSON.stringify({width,side,lane,team,name,state,grip,tau,block}));cases++;
 if(name===m10&&state===0&&!grip&&tau===null){releaseCases++;a.equal(x.first.paint,block==='none'?'next':'recovery');a.equal(x.second.paint,block==='none'?'next':'retry');if(pin===pins.baseline&&block==='none'){a.equal(run(orig).first.paint,'recovery');oldRed++;}}
}
a.equal(cases,5760);a.equal(releaseCases,120);if(pin===pins.baseline)a.equal(oldRed,24);
console.log(JSON.stringify({source:pin,mode:pin===pins.baseline?'older real source with exact published GPT/Dot edits':'actual current combined source',cases,releaseCases,oldRed,exactReverse:true,scope:'mock scheduler/paint; no native raster, match or FPS claim'},null,2));
