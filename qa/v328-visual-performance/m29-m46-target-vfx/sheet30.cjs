const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]||0);const source=sha(raw);
a(['9ece550909d808eb384f1a69159a5e9f3a4762a40163720a0f38e4257f88bab8','a865dcc751e25a2bd225c55efa2f5c33de96c5ff139676360d1b3e5c9f9c31c2'].includes(source));let s=raw.toString();
function cut(start,end){const p=s.indexOf(start),q=s.indexOf(end,p+1);a(p!==-1&&q>p);return s.slice(p,q)}
function fn(n){let p=s.indexOf('function '+n+'('),line=s.slice(p,s.indexOf('\n',p));a(p>=0);return line.endsWith('}')?line:cut('function '+n+'(','\n}')+'\n}'}
const card='afn_kok_titani';
a.match(s,/"afn_kok_titani":\{"id":29,/);a.match(s,/afn_kok_titani:\{"name":"Kök Titanı"/);
a(JSON.parse(cut('const AF59_SELECTED_IDS=Object.freeze(',');').split('Object.freeze(')[1]).includes(card));
const atlas=JSON.parse(cut('const afA02Atlas = ',';\n').split('const afA02Atlas = ')[1]);
const art=Buffer.from(atlas.src.split(',')[1],'base64');a(art.length>1000);
const defCode=cut('const afA02VineVictims=','AF285_DEFS.afn_kutup_kiricisi=');
const renderer=cut('AF285_VFX.lib=function','/* ---- Buz şifası');
const section=b=>s.match(b)[0];
const map=section(/^  afn_kok_titani:\s*\[\{s:30.*$/m);
const meta=cut('const AFP298_META =','const AFP298_MAP');
const sheet=cut('const AFP298_IMG = [];','(function(){const P=afp296Preload');
const sheetBlob=JSON.parse(cut('const AFP298_SHEETS = ',';   // [dataURL]').split('const AFP298_SHEETS = ')[1])[30];
a(sheetBlob?.startsWith('data:image/webp;base64,'));
const cardReg=cut('const AF290_ROLES=','function af290Unit');
const afA02=cut('let afA02Image;',' /* CLAUDE-FL1');
const normal=cut('function attack(u,target){','// v1.57: soft same-lane formation spacing');
const functions=['af290Unit','af290BasicReady','af290CancelBasic','af321MarkHit','af285Dir','af285Hittable','af285Foes','af285Front','af285Emit','af285NetFx','af285Begin','af285Retarget','af285BeginCast','af285Impact','af285At','af285Pos','laneX','laneY','af285LibEmit','af264Targetable','af264Ready','af264Root','af285Dmg','af264OnHit'].map(fn).join('\n');
const code=cardReg+functions+defCode+renderer+meta+'\nconst AFP298_MAP={'+map+'};\n'+sheet+afA02+normal;
const recipe=require('./sheet30-edit.json');a.equal(source,recipe.base);
const changes=recipe.changes.map(({old,new:n})=>{
 const b=Buffer.from(old),out=Buffer.from(n),i=raw.indexOf(b);a(i>=0&&i===raw.lastIndexOf(b));return {i,j:i+b.length,out};
}).sort((a,b)=>a.i-b.i);
let cursor=0;const h=require('crypto').createHash('sha256');
for(const e of changes){a(e.i>=cursor);h.update(raw.subarray(cursor,e.i)).update(e.out);cursor=e.j;}
h.update(raw.subarray(cursor));const candidate=h.digest('hex');
if(recipe.candidate)a.equal(candidate,recipe.candidate);
const fixed=recipe.changes.reduce((s,e)=>{a(s.includes(e.old)&&s.indexOf(e.old)===s.lastIndexOf(e.old));return s.replace(e.old,e.new);},code);
a.equal([...recipe.changes].reverse().reduce((s,e)=>{a(s.includes(e.new)&&s.indexOf(e.new)===s.lastIndexOf(e.new));return s.replace(e.new,e.old);},fixed),code);
let rows=[];
function run(W,lane,side,scenario,patched){
 const dir=side==='ally'?1:-1,opp=dir===1?'enemy':'ally',x=.5-dir*.1;
 const u={heroType:card,team:side,lane,x,hp:324,maxHp:324,attackPeriod:1.88,atk:45,cd:0,facingDir:dir},t={team:opp,lane,x:x+dir*.080,hp:200},b={team:opp,lane,x:x+dir*.15,hp:150},wrong={team:opp,lane:(lane+1)%3,x:t.x,hp:100};
 const paints=[], roots=[],hits=[],posePaint=[],imageLoads=[];let xPaint=0;
 const ctx={globalAlpha:1,save(){},restore(){},scale(s){posePaint.push(s);},translate(x){xPaint=x;},drawImage(im,...args){paints.push({image:im.src,x:xPaint,args});}};
 const no=()=>{},e={W,H:360,ctx,AF_LANE_CENTERS:[.38,.53,.68],af310DragonLayout:null,AF285_DEFS:{},AF285_VFX:{},af285Fx:[],af285FxSeq:0,afA09GlyphFX:new WeakMap(),af310RamLabelOwners:new WeakMap(),AF285_WIND:1,AF285_CAST:2,elapsed:2,LOW_POWER_DEVICE:false,
 AFP298_SHEETS:Array(31).fill('sheet'),afA02Atlas:{...atlas,src:'A02'},Image:class{complete=true;naturalWidth=512;naturalHeight=512;set src(v){this.path=v;imageLoads.push(v);}get src(){return this.path;}},
 ready:i=>i.complete,af285Phase:(z,p,d)=>{z._af285S=p;z._af285A=e.elapsed;z._af285B=e.elapsed+d;},af285Stat:no,af291Observe:(z,f)=>f(),af222Ok:()=>false,af264Buried:()=>false,af264Hidden:()=>false,afp179IsBuried:()=>false,af320PxFor:()=>60,
 af264Fx:(k,t)=>roots.push([k,t]),af285FxFrame:(name,frame,x,y,h,al,flip)=>paints.push({image:name,x,frame}),AF285_LIBKEYS:['fx_vines12'],afM53PostImpactOwners:new WeakMap(),afM43HolyOwners:new WeakMap(),afM46FlaskOwners:new WeakMap(),afM22BreakOwners:new WeakMap(),afM51HealFxOwner:new WeakMap(),
 af214MemberCount:()=>1,HERO_INFO:{},af378InLoop:false,af268Gun:()=>null,af34033IsCloseCombat:()=>true,unitAttackRange:()=>.097,afp177Devour:()=>false,af264CombatEvent:no,af264Type:u=>u.heroType,AF264:{assassin:'assassin',titan:card},af222AttackSound:no,af222HitSound:no,af320ChestY:()=>35,
 af323IsShooter:()=>false,af327AttackMods:(u,t,n)=>n,AF264_PASSIVES:{[card]:true},af334TryAreaPortalSplash:no,af264Pierce:()=>0,counterDamageMultiplier:()=>1,af327Incoming:(u,t,n)=>n,
 af327OnHit:(...a)=>e.af264OnHit(...a),matchStats:{damage:0,unitDamage:{}},af317QuietMinion:()=>false,addCombatText:no,AFX:{hit:(owner,target)=>hits.push(target)},af264Victims:()=>[],AF285_CONVERTED:new Set([card]),units:[u,t,b,wrong]};
 vm.createContext(e);vm.runInContext(patched?fixed:code,e);
 const m={hurtAt:-Infinity};
 const draw=(state,age=-1,wind=false)=>e.afA02Draw(ctx,u,m,e.elapsed,e.laneX(u.x),180,60,dir,1,state,0,false,wind,age,.33);
 a.equal(e.af290Unit(u).range,.097);
 a.equal(e.af290BasicReady(u,t),false);const wind=draw('attack',-1,true);a.equal(wind.state,'attack_A');a.equal(wind.frame,0);
 a.equal(t.hp,200);a.equal(roots.length,0);a.equal(hits.length,0);a.equal(u._afHits,undefined);
 e.elapsed=u._af290WindEnd;u.cd=0;a(e.af290BasicReady(u,t));e.attack(u,t);
 const strike=draw('attack',0,false);a.equal(strike.state,'attack_A');a.equal(strike.frame,6);a.equal(u._afHitAt,e.elapsed);a.equal(t.hp,155);a.equal(hits.length,1);a.equal(hits[0],t);a.equal(roots.length,0);
 if(scenario==='pre-invalid'){t.lane=wrong.lane;b.lane=wrong.lane;}
 e.elapsed+=1;
 const def=e.AF285_DEFS[card],p=def.plan(u);
 if(scenario==='pre-invalid'){a(!p);return {W,lane,side,scenario,normalFrames:[wind.frame,strike.frame],special:false};}
 a.equal(p.t,t);e.af285Begin(u,def,p);const sw=draw('idle');a.equal(sw.state,'skill');a.equal(sw.frame,0);
 e.elapsed=u._af285B;e.af285BeginCast(u,def);
 const c=u._af285C,sc=draw('idle');a.equal(sc.state,'skill');a.equal(sc.frame,6);a.equal(roots.length,0);
 const tele=e.af285Fx.find(f=>f.k==='lib'&&f.b===3);a(tele);a.equal(tele.x0,t.x);a.equal(tele.lane,lane);
 if(scenario==='immune-prime'||scenario==='immune-both')t.immuneUntil=100;
 if(scenario==='gated-prime')t._af264RootGate=100;
 if(scenario==='immune-both')b.immuneUntil=100;
 if(scenario==='lane-shift')t.lane=wrong.lane;
 e.elapsed=c.hitAt;e.af285Impact(u,def,c);const after=e.af285FxSeq;e.af285Impact(u,def,c);a.equal(e.af285FxSeq,after);
 const effect=e.af285Fx.filter(f=>f.k==='lib'&&f.b===411),alts=e.af285Fx.filter(f=>f.k==='sheetfx'&&f.a===30);
 const eligible=scenario==='immune-both'?[]:scenario==='normal'?[t,b]:[b];a.equal(roots.length,eligible.length);
 a.equal(effect.length,eligible.length);a.equal(alts.length,patched?Number(!!eligible.length):1);
 const target=patched?eligible[0]:t;
 if(alts.length){a.equal(alts[0].t0,c.hitAt);a.equal(alts[0].lane,lane);a.equal(alts[0].x0,target.x);a.equal(alts[0].life,1.1);if(patched)a.equal(alts[0].x1,target.x);}
 a.equal(imageLoads.filter(x=>x==='sheet').length,alts.length);
 const onWire=e.af285NetFx().filter(x=>x.k==='sheetfx');a.equal(onWire.length,alts.length);
 if(alts.length){a.equal(onWire[0].x0,target.x);a.equal(onWire[0].lane,lane);a.equal(onWire[0].life,1.1);if(patched)a.equal(onWire[0].x1,target.x);}
 a.equal(tele.t0,c.hitAt-def.cast);a.equal(tele.life,def.cast);
 e.elapsed+=.1;paints.length=0;
 if(alts.length)e.AF285_VFX.sheetfx(alts[0],.1/1.1);
 for(let i=0;i<eligible.length;i++){a.equal(roots[i][1],eligible[i]);a.equal(effect[i].x0,eligible[i].x);a.equal(effect[i].lane,lane);e.AF285_VFX.lib(effect[i],.1/.60);}
 if(alts.length){a.equal(paints[0].image,'sheet');a.equal(paints[0].x,e.laneX(target.x));}a.equal(paints.length,alts.length+eligible.length);a.equal(wrong._af264RootUntil,undefined);a.equal(t.hp,155);a.equal(u._afHits,1);
 return {W,lane,side,scenario,normalFrames:[wind.frame,strike.frame],specialFrames:[sw.frame,sc.frame],normalX:e.laneX(t.x),roots:eligible.map(z=>e.laneX(z.x)),telegraph:[tele.x0,tele.lane,tele.t0,tele.life],rootTimers:eligible.map(z=>[z._af264RootUntil,z._af264RootGate]),rootFX:effect.map(z=>[z.x0,z.t0,z.life,z.lane]),sheetX:alts.length?paints[0].x:null,sheetWithoutAnyRoot:!!alts.length&&!eligible.length,sheetTargetsUnrooted:!!alts.length&&!eligible.includes(target),sheetCount:alts.length};
}
for(const W of [740,800])for(const lane of [0,1,2])for(const side of ['ally','enemy'])for(const scenario of ['normal','immune-prime','gated-prime','immune-both','lane-shift','pre-invalid']){
 const old=run(W,lane,side,scenario,false),next=run(W,lane,side,scenario,true);
 for(const k of ['normalFrames','specialFrames','normalX','roots','telegraph','rootTimers','rootFX'])a.deepEqual(old[k],next[k]);
 a(!next.sheetWithoutAnyRoot&&!next.sheetTargetsUnrooted);
 rows.push({old,next});
}
const rollback=changes.reduce((n,e)=>n+(e.out.length-(e.j-e.i)),0);
const rollbackH=require('crypto').createHash('sha256');cursor=0;
for(const e of changes){const pair=recipe.changes.find(r=>Buffer.from(r.new).equals(e.out));a(pair);rollbackH.update(raw.subarray(cursor,e.i)).update(pair.old);cursor=e.j;}
a.equal(rollbackH.update(raw.subarray(cursor)).digest('hex'),source);
console.log(JSON.stringify({source,candidate,delta:rollback,sourceRegions:changes.map(x=>[x.i,x.j-x.i,x.out.length]),card,bodyAtlas:sha(art),sheet30:sha(Buffer.from(sheetBlob.split(',')[1],'base64')),testedCode:sha(code),rows,scope:'Source comparison, exact local normal timing/attack/mark and special plan→root→sheet/draw paths. Controlled unrelated incoming modifiers, unit placements, image decode and draw sinks.'},null,2));
