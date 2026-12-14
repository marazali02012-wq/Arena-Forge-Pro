'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),sha=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');
const pins=['4ca74fced840c49d96077627ee0d41ec8e40224af8396222debe464548305337','1d383aa043e67847a1fb366419a26c5243f9bdefad69fe8d6219140776062a84'];
const ID='af37_mavi_buyucu';
function load(file,pin){const raw=fs.readFileSync(file);a.equal(sha(raw),pin);const s=raw.toString();const cut=(x,y,tail=0)=>{const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j+tail)};const fn=(n)=>cut('function '+n+'(','\n}',2);const line=n=>cut(n,'\n');
 const def=cut(s.includes('const afM40BoltOwners=new WeakMap();')?'const afM40BoltOwners=new WeakMap();':'AF285_DEFS.af37_mavi_buyucu={','\n};',3);
 const clean=line('(function(){const n=function(){};for(const k of ["glow",');
 const m40map=line("af37_mavi_buyucu:['crystal_burst'").trim();
 const paint=cut('function paint(ctx,img,fw,fh,frame,x,y,width,height,anchorX,anchorY,flip,blend,alpha){','\n }',3);
 const element=cut('function element(u){','\n }',3);const shot=cut('function shot(p){','\n }',3);
 return new vm.Script([fn('af285Emit'),fn('af285NetFx'),fn('af285ApplyNetFx'),line('function af285At('),fn('af285Foes'),fn('af285Dir'),fn('af285Bolt'),fn('af285Dmg'),fn('af285Later'),fn('af285Impact'),def,cut('AF285_VFX.ability_bolt=function(f,p){','\n};',3),`const MAGE_FX={${m40map}};`,paint,element,shot,'const AFX={shot};',clean,'({def:AF285_DEFS.af37_mavi_buyucu,draw:AF285_VFX.ability_bolt,emit:af285Emit,net:af285NetFx,apply:af285ApplyNetFx,impact:af285Impact,at:af285At})'].join('\n'));
}
const scripts=pins.map((p,i)=>load(process.argv[i+2],p));const plain=x=>JSON.parse(JSON.stringify(x));
function run(script,w,lane,team,low,mode){const dir=team==='ally'?1:-1,foe=team==='ally'?'enemy':'ally';const u={uid:1,heroType:ID,team,lane,x:.5-dir*.15,hp:100,maxHp:100,atk:20},t={uid:2,heroType:'other',team:foe,lane,x:.5,hp:100,maxHp:100},v={uid:3,heroType:'other',team:foe,lane,x:.5+dir*.06,hp:100,maxHp:100};const calls=[],hits=[],draws=[],sheetLookups=[],stack=[];let transform=[0,0,0],depth=0;
 const ctx={globalAlpha:1,globalCompositeOperation:'source-over',save(){stack.push([transform.slice(),this.globalAlpha,this.globalCompositeOperation]);depth++},restore(){[transform,this.globalAlpha,this.globalCompositeOperation]=stack.pop();depth--},translate(x,y){transform[0]+=x;transform[1]+=y},rotate(r){transform[2]+=r},scale(){},drawImage(im,...args){a.equal(im.name,'orb');draws.push({pos:transform.slice(),args,blend:this.globalCompositeOperation})}};
 const E={elapsed:1,units:[u,t,v],AF285_DEFS:{},AF285_VFX:{sheetfx(){},label(){},fizzle(){}},AF222_DRAW:{},AF285_CUE:{},window:{},LOW_POWER_DEVICE:low,af285Fx:[],af285FxSeq:0,AF285_LATER:[],af291EffectSource:null,afA09GlyphFX:new WeakMap(),afA09GlyphLive:()=>true,afM37ShotLive:()=>true,af310RamLabelOwners:new WeakMap(),af285Hittable:q=>!!q&&q.hp>0&&!q._afp177CaptiveBy&&!q.hidden,af327DealDamage:(q,amount)=>{hits.push([q.uid,amount]);if(q.immune)return 0;if(q.absorb>0){q.absorb=0;return 0}q.hp-=amount;return amount},af285Stat(){},af291Effect(){},af291Observe:(source,fn)=>fn(),laneX:x=>w*x,laneY:(l,x)=>80+l*60+(x/w)*3,af320PxFor:()=>40,ctx,SPELL_ARCHETYPE:{[ID]:'mage'},sheet:key=>{sheetLookups.push(key);return mode==='cold'?null:{ok:true,img:{name:'orb'},fw:96,fh:96,n:8,dur:.6,blend:'lighter'}}};
 const api=script.runInNewContext(E);const c={t,x:t.x,lane,data:{},done:false};u._af285C=c;
 if(mode==='same-target')E.units=[u,t];if(mode==='other-lane')v.lane=(lane+1)%3;if(mode==='first-immune')t.immune=true;if(mode==='both-immune'){t.immune=true;v.immune=true}if(mode==='shield'){t.absorb=100;t.absorbUntil=4}
 E.AF285_DEFS.other={};
 if(mode.startsWith("queue-"))for(let i=0;i<35;i++)api.emit("fizzle",{heroType:"other",team,lane,x:.1+i*.01},{life:1});
 api.def.onCast(u,c);const original=E.af285Fx.filter(f=>f.k==='ability_bolt');a.equal(original.length,2);a.equal(c.data.second,mode==='same-target'||mode==='other-lane'?t:v);
 const extra=api.emit('ability_bolt',{heroType:'other',team,lane,x:u.x},{life:.5,x1:t.x});E.AF285_DEFS.other={};
 if(mode.startsWith("queue-"))for(let i=0;i<6;i++)api.emit("fizzle",{heroType:"other",team,lane,x:.8-i*.01},{life:1});
 const cancelled=['cancel','dead','removed','new-cast','queue-cancel'].includes(mode);if(mode==='cancel'||mode==='queue-cancel')u._af285C=null;if(mode==='dead')u.hp=0;if(mode==='removed')E.units=E.units.filter(x=>x!==u);if(mode==='new-cast')u._af285C={done:false};
 if(mode==='done-dead'){E.elapsed=1.01;api.impact(u,api.def,c);u.hp=0;u._af285C=null;}
 E.elapsed=mode==='expired'?2:1.10;
 const wire=plain(api.net());const local=[];
 for(const f of original){const before=draws.length,p=(E.elapsed-f.t0)/f.life;api.draw(f,p);local.push(plain(draws.slice(before)));a.equal(depth,0)}
 const before=draws.length;api.draw(extra,.25);a.equal(draws.length,before,'foreign ability_bolt must remain disabled');
 if(!cancelled&&mode!=='done-dead'&&mode!=='expired'){E.elapsed=1.26;api.impact(u,api.def,c)}
 if(mode==='reset')E.AF285_LATER.length=0;
 if(!cancelled&&mode!=='expired'){E.elapsed=1.5;for(const job of E.AF285_LATER.splice(0))job.fn()}
 const state={hits:plain(hits),hp:[u.hp,t.hp,v.hp],shield:t.absorb||0,impact:plain(E.af285Fx.filter(f=>f.k==='sheetfx'))};
 E.elapsed=mode==='expired'?2:1.10;api.apply(wire);const peer=[];for(const f of E.af285Fx.filter(f=>f.card===ID&&f.k==='ability_bolt')){const n=draws.length;api.draw(f,(E.elapsed-f.t0)/f.life);peer.push(plain(draws.slice(n)));a.equal(depth,0)}
 return {wire,local,peer,state,lookups:sheetLookups,original:plain(original),cancelled};
}
let cases=0,visible=0,cancel=0,controls=0,frames=0;for(const w of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy'])for(const low of [true,false])for(const mode of ['hit','same-target','other-lane','first-immune','both-immune','shield','cancel','dead','removed','new-cast','done-dead','expired','reset','cold','queue-active','queue-cancel']){
 const [old,n]=scripts.map(s=>run(s,w,lane,team,low,mode));a.deepEqual(n.state,old.state);a.deepEqual(n.original,old.original);a(old.local.every(x=>!x.length)&&old.peer.every(x=>!x.length));
 const strip=x=>x.filter(f=>!(f.card===ID&&f.k==='ability_bolt'));a.deepEqual(strip(n.wire),strip(old.wire));a(n.wire.length<=24);
 if(n.cancelled){a.equal(n.wire.filter(f=>f.card===ID&&f.k==='ability_bolt').length,0);a(n.local.every(x=>!x.length));a.equal(n.peer.length,0);cancel++;}
 else {a.deepEqual(n.wire,old.wire);if(mode==='expired'||mode==='cold'){a(n.local.every(x=>!x.length)&&n.peer.every(x=>!x.length));controls++;}else{a.equal(n.local.length,2);a.equal(n.peer.length,2);for(let i=0;i<2;i++){const [l]=n.local[i],[p]=n.peer[i];a(l&&p);a.equal(l.blend,'lighter');a.equal(p.blend,'lighter');a(Math.abs(l.pos[0]+p.pos[0]-w)<1e-7);a(l.args[2]===96&&l.args[3]===96);a.deepEqual(l.args,p.args);frames+=2}a(n.lookups.every(k=>k==='energy_orb_arcane'));visible++;}}
 cases++;
}
console.log(JSON.stringify({cases,visible,cancel,controls,frames,scope:'exact source M40 onCast/impact/emit/net/apply/cleanup/AFX.shot and paint; scripted targets, mock damage and Canvas/Image; no native gameplay or FPS'}));
