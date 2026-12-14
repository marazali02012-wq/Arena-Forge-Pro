'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const id='afn_buz_zurnacisi',S=raw.toString('utf8');
function cut(x,y){const i=S.indexOf(x),j=S.indexOf(y,i+x.length);a(i>=0&&j>i,x);return S.slice(i,j);}
const roster=JSON.parse(cut('const AF59_SELECTED_IDS=Object.freeze(',');').slice('const AF59_SELECTED_IDS=Object.freeze('.length));a.equal(roster.length,59);a.equal(roster.indexOf(id)+1,40);
const order=fs.readFileSync('/tmp/g2-r4/order.txt','utf8');a.equal(order.trim().split('\n').length,59);a.equal(order.trim().split('\n')[49],'M50 '+id);
const anim=cut('const M50_BREATH=','// V310 M51 sample');
const original='  if(!go&&!fr)continue;';
const modified="  if((!go&&!fr)||!af264Targetable(v)||(v._afp177CaptiveUntil||0)>elapsed||af264Buried(v)||(playing&&v.team==='enemy'&&af264Hidden(v)))continue;";
a.equal(anim.split(original).length,2);const patch=anim.replace(original,modified);
const ability=cut('AF285_DEFS.afn_buz_zurnacisi={','const afM38Contact=');
a(!/Portal|af285Dmg|af327DealDamage/.test(ability));
const exact=[
 ['function af285Dir(u)','function af285Death('],
 ['function af264Hidden(u)','function af264Victims('],
 ['function af264Ready(u','function af264Root('],
 ['function af285Emit(k','function af285NetFx('],
 ['function af285Pos(u){','function af285Unit(uid'],
 ['function af285Bolt(u','AF285_VFX.ability_bolt='],
 ['const afM47HotOwner','function af327AddDot(']
].map(z=>cut(...z)).join('\n');
const reset=cut('function af285ResetBattleEffects(){','function af285Step(');
const resetBits=reset.split('\n').filter(x=>/afM50/.test(x)).join('\n');
for(const name of ['afM50Tempo','afM50Slow','afM50Flights'])a(resetBits.includes(name+'=new WeakMap()'));
function run(P,V){
 const {side,lane,width,caseName,low}=P,d=side==='ally'?1:-1,enemy=side==='ally'?'enemy':'ally';
 const pos=x=>side==='ally'?x:1-x;
 const mk=(uid,team,base,l,hp=100)=>({uid,team,lane:l,x:pos(base),hp,maxHp:100,heroType:'fixture',_vis:{x:width*pos(base)+uid/32,y:160+l*40,px:42}});
 const u={...mk(1,side,.3,lane),heroType:id};
 const friends=[.37,.380,.39,.40,.42].map((q,i)=>mk(i+2,side,q,lane));
 const foes=[.39,.405,.425,.455,.49].map((q,i)=>mk(i+9,enemy,q,lane));
 const far=mk(20,enemy,.55,lane),cross=mk(21,enemy,.386,(lane+1)%3);
 const portal=mk(22,enemy,.94,lane,430);portal.isPortal=true;portal.isBarrier=true;
 const units=[u,...friends,cross,...foes,far,portal];
 let output=[], depth=0;
 const ctx={globalAlpha:1,save(){depth++;},restore(){depth--;},
 beginPath(){},moveTo(...x){output.push(['p',...x]);},lineTo(...x){output.push(['l',...x]);},closePath(){},fill(){output.push(['f',this.fillStyle,this.globalAlpha]);}};
 const E={ctx,units,playing:true,elapsed:1,AF264:{assassin:'stealth',earth:'earth'},af264Type:u=>u.heroType,afp179IsBuried:u=>!!u._afp179Buried,
 af285Fx:[],af285FxSeq:0,AF285_DEFS:{},LOW_POWER_DEVICE:low,af285Lite:()=>low,
 laneX:x=>width*x,laneY:(l,x)=>140+l*52+x/50,af320PxFor:()=>40, af273Signal(){},af264Fx(){}, allySharedHP:430,enemySharedHP:430};
 const api=vm.runInNewContext(exact+'\n'+(V?patch:anim)+'\n'+ability+`\n({def:AF285_DEFS.afn_buz_zurnacisi, afM50Draw, state:()=>[afM50Tempo,afM50Slow,afM50Flights],reset(){${resetBits}}})`,E);
 const plan=api.def.plan(u);a.equal(plan.t,foes[0]);
 const c={t:plan.t,x:plan.t.x,lane,data:{}};
 api.def.onCast(u,c);
 const bolt=E.af285Fx[0];a.equal(bolt.k,'ability_bolt');a.equal(bolt.x1,foes[0].x);a.equal(bolt.lane,lane);a.equal(bolt.life,.29);
 const rec=(n)=>{output=[];const marks=JSON.parse(JSON.stringify(api.afM50Draw()));a.equal(depth,0);return {n,marks,commands:output};};
 const views=[];
 E.elapsed=1.10;views.push(rec('in-flight'));a.equal(views[0].marks[0][0],'wind');
 if(caseName==='caster-crosslane'){u.lane=(lane+1)%3;u.x=pos(.70);}
 if(caseName==='target-crosslane'){foes[0].lane=(lane+1)%3;}
 if(caseName==='target-immune'){foes[0].immuneUntil=10;}
 if(caseName==='ally-strong-existing'){friends[0]._af267Tempo=.70;friends[0]._af267TempoUntil=5;}
 if(caseName==='foe-strong-existing'){foes[0].slowUntil=5;}
 if(caseName==='foe-blocked-gate'){foes[0]._af285ArrowSlow=5;}
 E.elapsed=1.29001;
 api.def.impact(u,c);
 a.equal(E.allySharedHP,430);a.equal(E.enemySharedHP,430);a.equal(portal.hp,430);
 a.equal(foes[0].hp,100);a.equal(friends[0].hp,100);a.equal(far.hp,100);
 a.equal(cross.slowUntil,undefined);a.equal(far.slowUntil,undefined);
 const [tempo,slow]=api.state();
 a.equal(!!tempo.get(friends[0]),caseName!=='ally-strong-existing');
 a.equal(!!slow.get(foes[0]),!['target-crosslane','target-immune','foe-strong-existing','foe-blocked-gate'].includes(caseName));
 a.equal(!!slow.get(foes[4]),caseName==='target-crosslane');a.equal(!!tempo.get(friends[4]),false);
 const burst=E.af285Fx.at(-1);a.equal(burst.k,'ability_burst');a.equal(burst.lane,lane);a.equal(burst.x0,c.data.launchX);
 views.push(rec('impact'));a(!views[1].marks.some(r=>r[0]==='wind'));
 const a0=friends[0],e0=foes[0];
 if(caseName==='post-captive-timer'){a0._afp177CaptiveUntil=e0._afp177CaptiveUntil=8;a0._vis=e0._vis=null;}
 if(caseName==='post-captive'){a0._afp177CaptiveBy=foes[3];e0._afp177CaptiveBy=friends[2];a0._vis=e0._vis=null;}
 if(caseName==='post-buried'){a0._afp179Buried=true;e0._af285TunnelUntil=8;a0._vis=e0._vis=null;}
 if(caseName==='post-hidden'){a0._af285AirUntil=8;e0.heroType='stealth';e0._af264Stealth=8;a0._vis=e0._vis=null;}
 if(caseName==='visible-no-vis'){a0._vis=e0._vis=null;}
 if(caseName==='post-ghost'){a0._afBattleGhost=e0._afBattleGhost=true;}
 if(caseName==='post-lane-move'){a0.lane=e0.lane=(lane+1)%3;a0._vis=e0._vis=null;}
 if(caseName==='post-reset')api.reset();
 if(caseName==='post-slow-foreign-extension')e0.slowUntil=9;
 if(caseName==='post-tempo-overwrite'){a0._af267Tempo=.70;a0._af267TempoUntil=8;}
 E.elapsed=1.41;views.push(rec('visibility'));
 if(caseName==='post-captive-timer'){delete a0._afp177CaptiveUntil;delete e0._afp177CaptiveUntil;}
 if(caseName==='post-captive'){delete a0._afp177CaptiveBy;delete e0._afp177CaptiveBy;}
 if(caseName==='post-buried'){delete a0._afp179Buried;delete e0._af285TunnelUntil;}
 if(caseName==='post-hidden'){delete a0._af285AirUntil;delete e0._af264Stealth;}
 E.elapsed=1.52;views.push(rec('reappear'));
 E.elapsed=1.29001+1.5;views.push(rec('slow deadline'));
 a(!views.at(-1).marks.some(r=>r[0]==='slow'));
 E.elapsed=1.29001+2.4;views.push(rec('tempo deadline'));
 a(views.at(-1).marks.length===0);
 return {views,bolt:{...bolt},burst:{...burst},portal:[portal.hp,E.allySharedHP,E.enemySharedHP],
 receipts:[...friends,...foes].map(v=>({uid:v.uid,hp:v.hp,tempo:v._af267Tempo,tempoUntil:v._af267TempoUntil,slowUntil:v.slowUntil}))};
}
const names=['baseline','caster-crosslane','target-crosslane','target-immune','ally-strong-existing','foe-strong-existing','foe-blocked-gate','post-captive','post-captive-timer','post-buried','post-hidden','visible-no-vis','post-ghost','post-lane-move','post-reset','post-slow-foreign-extension','post-tempo-overwrite'];
let count=0,falseMarkers=0,unchangedViews=0;
for(const side of ['ally','enemy'])for(const lane of [0,1,2])for(const width of [740,800])for(const low of [false,true])for(const caseName of names){
 const P={side,lane,width,caseName,low},stock=run(P,false),next=run(P,true);
 a.deepEqual({...stock,views:null},{...next,views:null});
 for(let i=0;i<stock.views.length;i++){
  const old=stock.views[i],p=next.views[i];
  if(old.n==='visibility'&&['post-captive','post-captive-timer','post-buried','post-hidden'].includes(caseName)){
   const check=caseName==='post-hidden'?(side==='ally'?[9]:[2]):[2,9];
   const removed=old.marks.filter(m=>check.includes(m[1]));
   a.equal(removed.length,check.length);a.deepEqual(p.marks,old.marks.filter(m=>!check.includes(m[1])));a(p.commands.length<old.commands.length);falseMarkers+=removed.length;
  }else{a.deepEqual(old,p);unchangedViews++;}
 }
 count++;
}
const at=raw.indexOf(Buffer.from(anim));a(at>=0);a.equal(raw.indexOf(Buffer.from(anim),at+1),-1);
const candidateBytes=Buffer.concat([raw.subarray(0,at),Buffer.from(patch),raw.subarray(at+Buffer.byteLength(anim))]);
const rollback=Buffer.concat([candidateBytes.subarray(0,at),Buffer.from(anim),candidateBytes.subarray(at+Buffer.byteLength(patch))]);a(raw.equals(rollback));
if(process.argv.includes('--write'))fs.writeFileSync('R4-M50-visible-receipt.html',candidateBytes,{flag:'wx',mode:0o600});
console.log(JSON.stringify({count,falseMarkers,unchangedViews,registry:{id,motionNumber:50,activeRegistryIndex:40,activeRosterSize:59},base:sha(raw),oldAnimation:sha(anim),candidateAnimation:sha(patch),candidateHTML:sha(candidateBytes),candidateBytes:candidateBytes.length,rollbackHTML:sha(rollback),
scope:'Exact M50 plan/tempo/slow/status receipt + Wave and draw VM; mock Canvas geometry, lanes and clocks, not natural match/browser/device. No portal mutation or game write.'},null,2));
