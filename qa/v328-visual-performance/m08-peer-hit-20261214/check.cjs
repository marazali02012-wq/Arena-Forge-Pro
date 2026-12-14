'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),sha=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');
const pins=['4f4d1a7d9e0ddc23727419274d5de006d20a8d5cea571d2b98cc3a150688d353','4ca74fced840c49d96077627ee0d41ec8e40224af8396222debe464548305337'];
const ID='af37_golge_suikastci';
function load(path,pin){const raw=fs.readFileSync(path);a.equal(sha(raw),pin);const s=raw.toString();
 const cut=(x,y,tail=0)=>{const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j+tail)};
 const line=x=>cut(x,'\n');
 const def=cut(s.includes('const afM08HitOwner=new WeakMap();')?'const afM08HitOwner=new WeakMap();':'AF285_DEFS.af37_golge_suikastci={','\n};',3);
 return [line('function afp179IsBuried('),cut('function af264Type(','function af264Victims('),line('function af285Dir('),line('function af285Hittable('),cut('const af310RamLabelOwners=','/* ---- yetenek akışı'),cut('function af285LibEmit(','const afM53PostImpactOwners='),cut('function af285Pos(','function af285Unit('),def,cut('AF285_VFX.lib=function(f,p){','\n};',3),'({def:AF285_DEFS.af37_golge_suikastci,draw:AF285_VFX.lib,net:af285NetFx,apply:af285ApplyNetFx,at:af285At,pos:af285Pos})'].join('\n');}
const src=pins.map((p,i)=>load(process.argv[i+2],p));
const plain=v=>JSON.parse(JSON.stringify(v));
function run(code,w,lane,team,mode){const dir=team==='ally'?1:-1,enemy=team==='ally'?'enemy':'ally',hitX=.5+dir*.1,paint=[],damage=[];
 const actor=(uid,kind,team,x,dx=0)=>({uid,heroType:kind,team,x,lane,hp:100,maxHp:100,atk:30,isRoster:true,_vis:{x:x*w+dx,y:90+lane*60+dx/2,px:40}});
 const u=actor(1,ID,team,.5),t=actor(2,'enemy',enemy,hitX,7),decoy=actor(3,'decoy',team,hitX+.003*dir,-9);
 const E={elapsed:1,units:[decoy,t,u],AF285_DEFS:{},AF285_VFX:{shadow_dash:()=>{}},AF285_LIBKEYS:['fx_shadow_strike','fx_ice_slash','fx_frost_heal','fx_poison_flask','fx_holy_light','fx_storm_bind','fx_vines12'],AF264:{assassin:'stealth',earth:'burrow'},LOW_POWER_DEVICE:false,af285Fx:[],af285FxSeq:0,afA09GlyphFX:new WeakMap(),afA09GlyphLive:()=>true,afM49Kind:'m49',afM49RootGlyphs:new WeakMap(),afM53PostImpactOwners:new WeakMap(),afM43HolyOwners:new WeakMap(),afM46FlaskOwners:new WeakMap(),afM22BreakOwners:new WeakMap(),afM51HealFxOwner:new WeakMap(),afM42ContactOwner:new WeakMap(),afM14CounterOwners:new WeakMap(),afA02VineVictims:new WeakMap(),playing:true,laneX:x=>x*w,laneY:(l,x)=>90+l*60,af320PxFor:()=>40,requiredUnitGap:()=>.04,af323IsShooter:()=>false,af329Role:()=>'',af285FxFrame:(...args)=>paint.push(args),af285Dmg:(u,t,d)=>{damage.push([u.uid,t.uid,d]);if(mode==='no-contact')return 0;if(mode==='shield'){t.absorb=0;return 0}if(mode==='ice'){t._af264Ice=0;return 0}t.hp-=d;return d;}};
 if(mode==='shield')t.absorb=100;if(mode==='ice')t._af264Ice=100;
 const api=vm.runInNewContext(code,E);if(mode==='target-first')E.units=[t,decoy,u];if(mode==='invalid-target')t.hp=0;
 const c={t,lane,x:hitX};api.def.onWind(u,c);api.def.impact(u,c);
 const wire=plain(api.net());const wind=E.af285Fx.find(f=>f.k==='lib'&&f.b===2),hit=E.af285Fx.find(f=>f.k==='lib'&&f.b===308);
 const state=()=>[u.x,t.hp,t.absorb||0,t._af264Ice||0,damage];const mechanical=plain(state());
 api.draw(wind,.2);const windDraw=plain(paint.at(-1));
 if(!hit){a(['no-contact','invalid-target'].includes(mode));return {mechanical,wire,windDraw,local:null,peer:null,expectLocal:null,expectPeer:null};}
 if(mode==='dead-after')t.hp=0;if(mode==='removed-after')E.units.splice(E.units.indexOf(t),1);if(mode==='lane-after')t.lane=(lane+1)%3;if(mode==='moved-after')t.x+=dir*.025;if(mode==='captured-after')t._afp177CaptiveBy=u;if(mode==='hidden-after')t._af285AirUntil=5;if(mode==='buried-after')t._af285TunnelUntil=5;
 api.draw(hit,.4);const local=plain(paint.at(-1));
 const regression=[];
 if(mode==='hit'){
  for(const [card,idx,from,to,map,owner] of [
   ['af37_golge_buyucusu',0,9,11,'afM42ContactOwner',t],['af37_samuray',1,3,9,'afM14CounterOwners',t],
   ['afn_kar_fenercisi',2,5,15,'afM51HealFxOwner',decoy],['af37_zehirci',3,3,11,'afM46FlaskOwners',t],
   ['af37_isik_sifacisi',4,4,11,'afM43HolyOwners',decoy],['afn_kiragi_dokuyucusu',5,3,11,null,null],
   ['afn_kok_titani',6,0,3,null,null],['afn_alize_bicakli',1,3,10,null,null],
   ['af37_golge_suikastci',0,0,2,null,null],['af37_golge_suikastci',0,4,8,null,null]]){
   const f={...hit,card,a:idx+.2,b:from*100+to};if(map)E[map].set(f,owner);const n=paint.length;api.draw(f,.4);regression.push(plain(paint.slice(n)));
  }
 }
const good=!['dead-after','removed-after','lane-after','moved-after','captured-after','hidden-after','buried-after'].includes(mode);const lp=good?api.pos(t):api.at(lane,hitX);const expectLocal=[lp.x,lp.y+2];
 // Real wire encoder and decoder. Mirrored renderer lacks the local WeakMap owner.
 E.units=[actor(30,'decoy',enemy,1-hitX,-11),actor(20,'enemy',team,1-hitX,6)];api.apply(wire);
 const p=E.af285Fx.find(f=>f.k==='lib'&&f.b===308);a(p);api.draw(p,.4);const peer=plain(paint.at(-1)),pp=api.at(lane,1-hitX);return {mechanical,wire,windDraw,regression,local,peer,expectLocal,expectPeer:[pp.x,pp.y+2]};}
let cases=0,redLocal=0,redPeer=0,correctLocal=0,correctPeer=0,controls=0;
for(const w of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy'])for(const mode of ['hit','target-first','shield','ice','no-contact','invalid-target','dead-after','removed-after','lane-after','moved-after','captured-after','hidden-after','buried-after']){
 const [old,next]=src.map(s=>run(s,w,lane,team,mode));a.deepEqual(next.mechanical,old.mechanical);a.deepEqual(next.wire,old.wire);a.deepEqual(next.windDraw,old.windDraw);a.deepEqual(next.regression,old.regression);
 if(!old.local){a.deepEqual(next,old);controls++;}else{const coords=x=>x.slice(2,4);a.deepEqual(coords(next.local),next.expectLocal);a.deepEqual(coords(next.peer),next.expectPeer);a.equal(next.local[1],old.local[1]);a.equal(next.peer[1],old.peer[1]);
  if(JSON.stringify(coords(old.local))!==JSON.stringify(old.expectLocal)){redLocal++;correctLocal++;}if(JSON.stringify(coords(old.peer))!==JSON.stringify(old.expectPeer)){redPeer++;correctPeer++;}}
 cases++;
}
console.log(JSON.stringify({cases,redLocal,redPeer,correctLocal,correctPeer,controls,otherRendererChecks:120,scope:'actual impact/emit/lib renderer/net encode/decode and target guards; controlled damage and Canvas fixture, not full match or real network'}));
