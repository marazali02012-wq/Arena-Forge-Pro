'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),vm=require('node:vm'),crypto=require('node:crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const pins=['c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743','4ca74fced840c49d96077627ee0d41ec8e40224af8396222debe464548305337'];
const names=['af37_kizil_duellocu','af37_dovus_ustasi'];
function source(path,pin){const raw=fs.readFileSync(path);a.equal(sha(raw),pin);const s=raw.toString();const fn=n=>{const m='function '+n+'(';a.equal(s.split(m).length,2);const i=s.indexOf(m),j=s.indexOf('\n}',i);a(j>i);return s.slice(i,j+2)};return fn('af318SkinBegin')+'\n'+fn('af318SkinDraw');}
const src=pins.map((p,i)=>source(process.argv[i+2],p));const compiled=src.map(s=>new vm.Script(s));
function run(script,name,width,side,lane,team,transition,blocked){
 let now=100,paint=[],calls=[],fail=false;
 const c={performance:{now:()=>now},diag:{},af318SkinCache:new WeakMap(),af318SkinMade:0,af318SkinBudgetStart:0,afSkinTurn:null,afSkinNext:null,afSkinWait:0,clamp:(v,l,h)=>Math.max(l,Math.min(v,h)),afSkinAnkle:()=>0,af318SkinBake:(K,M,V,cl,e)=>{calls.push(M.id);return fail?null:{K,time:now,q:.5,x0:0,y0:0,canvas:{id:M.id,width:64,height:64}}},ctx:{globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(im){paint.push(im.id)}}};
 script.runInNewContext(c);
 const u={heroType:name,team,hp:100,lane,_afHits:0,_af285S:transition[1],_af285A:.001,_af321:{p:.1,wW:0,wA:0,hurt:0,lastT:0,tau:transition[2],P:{bulkGrip:transition[3]}}};
 const K={name,mesh:{},img:{complete:true},rig:{fL:[0,0],fR:[0,0]},Hs:128};const V=[side*width/800,0,0,width/800,0,0];
 function frame(t){now=100+t;c.af318SkinBegin([u]);}
 function draw(id,t){u._af321.lastT=t/1000;const n=paint.length,b=calls.length;const handled=c.af318SkinDraw(c.ctx,K,{id},V,1,null,null,u,null);return {handled,paint:paint[n],attempts:calls.length-b,bakes:c.af318SkinMade};}
 frame(0);a.equal(draw('start',0).paint,'start');u._af285S=transition[4];u._af285A=transition[4]?.002:0;u._af321.tau=transition[5];u._af321.P.bulkGrip=transition[6];frame(17);
 if(blocked==='count')c.af318SkinMade=4;if(blocked==='time'){c.af318SkinMade=1;c.af318SkinBudgetStart-=8;}if(blocked==='turn')c.afSkinTurn={};if(blocked==='fail')fail=true;
 const first=draw('edge',17);fail=false;frame(33);const second=draw('retry',33);return {first,second};
}
const transitions=[['wind-start',0,null,false,1,-.8,true],['wind-cast',1,-.8,true,2,-.4,true],['impact',2,-.4,true,2,.1,true],['cast-recovery',2,.2,true,3,.5,true],['recovery-exit',3,.8,true,0,null,false],['normal-wind',0,null,false,0,-.4,false],['normal-hit',0,-.4,false,0,.2,false],['normal-exit',0,.2,false,0,null,false],['grip-only',0,null,true,0,null,false]];
let cases=0,red=0,correct=0,blockedCount=0;const by={};
for(const n of names)for(const w of [740,800])for(const side of [-1,1])for(const lane of [0,1,2])for(const team of ['ally','enemy'])for(const t of transitions)for(const block of ['none','count','time','turn','fail']){
 const [old,next]=compiled.map(c=>run(c,n,w,side,lane,team,t,block));
 a.equal(next.first.paint,block==='none'?'edge':'start',JSON.stringify([n,t[0],block]));a.equal(next.second.paint,block==='none'?'edge':'retry');a(next.first.bakes<=4&&next.second.bakes<=4);a.equal(old.first.paint,'start');if(block==='none') {red++;correct++;}else blockedCount++;cases++;by[n]=(by[n]||0)+1;
}
console.log(JSON.stringify({pins,cases,red,correct,blockedCount,by,scope:'exact current CPU cache scheduler and R4 comparison; mock bake and paint, no native raster, real match or FPS; no new patch'},null,2));
