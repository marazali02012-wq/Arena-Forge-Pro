const fs=require('fs'),A=require('assert/strict'),C=require('crypto')
const raw=fs.readFileSync(process.argv[2]);
const sha=C.createHash('sha256').update(raw).digest('hex'); A.equal(sha,'aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd');
function cut(x,y,last=false){const i=last?raw.lastIndexOf(x):raw.indexOf(x),j=raw.indexOf(y,i+x.length);A(i>=0&&j>i,x);return raw.subarray(i,j).toString()}
const ascii=raw.toString('latin1');const captionRules=[...ascii.matchAll(/\.battleCaption/g)].map(m=>ascii.slice(m.index,ascii.indexOf('}',m.index)+1)).filter(s=>s.indexOf('{')>=0&&s.indexOf('{')<45&&!s.slice(0,s.indexOf('{')).includes('}')&&s.length<350);
A(captionRules.length>=7);
A.deepEqual(captionRules.filter(s=>s.split('{')[0].trim().endsWith('.battleCaption')&&/display\s*:/.test(s)),captionRules.filter(s=>s.includes('display:flex')||s.includes('display:none!important')));
A.equal(captionRules.filter(s=>s.includes('display:none!important')).length,1);
function fn(x){return cut('function '+x,'\nfunction ',true)}
const data=cut('var AF332_HEROES={','var AF332_SPELLS={')+cut('var AF332_SPELLS={','\n};')+'\n};';
const cloneEdit=require('../discount-and-target-hint/target-hint/edit.json');
const rawAt=raw.indexOf(cloneEdit.old), endAt=rawAt+Buffer.byteLength(cloneEdit.old);
A.equal(C.createHash('sha256').update(raw.subarray(0,rawAt)).update(cloneEdit.new).update(raw.subarray(endAt)).digest('hex'),cloneEdit.candidate);
const parity=require('./edit.json');
const wardEdit=require('./pointer-edit.json');A.equal(cloneEdit.candidate,wardEdit.base);
const key=cut("// v2.76: keyboard controls with focus-safe handling","// v2.76: optional Gamepad");
const touch=cut("canvas.addEventListener('pointerdown',e=>{\n  if(!playing||battlePaused||e.button!==0)return;","  if(x<W*.075||x>W*.925)return;")+"});";
const drop=cut('window.__afp263SpellDrop=function(slot,cx,cy)','/* v3.60.263 AE */');
const real=[
fn('af332P()'),fn('af332SpellOpen('),fn('af333SpellsOk('),fn('af333DefSpells('),
fn('af333S()'),fn('af333Cur()'),cut('function af333Apply(i)','/* mevcut düzenleyiciler'),
fn('af333Op('),fn('af332SetLoad('),cut('function af333OnLoad(id)','/* kilitli destede'),
fn('af332SpellIcon('),fn('af332IconSvg('),cut('function af332TabSpells(id)','/* v3.41.40'),
fn('af332DeckLoadout('),fn('truncateAtWord('),fn('conciseNotice('),fn('showNotice('),fn('af330Command('),fn('af330CommandRaw('),fn('af327Own('),fn('af327CastWhy('),fn('af327Arm(').replace(cloneEdit.old,cloneEdit.new),fn('af327HandleTap('),fn('af327Cast('),fn('af332CastOriginX('),fn('af334Eff('),
fn('af332MakeSide('),cut('function af327StartBattle(){','/* startGame portalları',true),
cut('function af327UpdateButtons(){','function af327ReportHtml(){',true)]
const start=cut("function startGame(mode='arena'){","function chooseLane");
A(start.indexOf('af333Apply(af333S().sel);')<start.indexOf('af327StartBattle();'));
const lang=cut("(function(){'use strict';if(window.AFPLang)return;",'</script>');
const wire=cut(" const lg=$i('af328Lang');","\n const box=$i('af363SnapList');");
const scope=new Function('A',data+cut('var AF334_DEF=', '/* seviyeye göre etkin büyü')+`
const AF332_ORDER=Object.keys(AF332_HEROES), AF332_MAX_LV=20,AF332_SPELL_MAX=10,AF332_SLOTS=[];
const AF332_OUTFITS=Object.fromEntries(AF332_ORDER.map(h=>[h,{default:{}}]));
const AF332_SPELL_ART=new Proxy({}, {get:(_,s)=>'asset:'+s});
const AF332_RAR=new Proxy({}, {get:(_,s)=>({n:s})}),AF332_CLS_ICON={};
const AF332UI={esc:String,fmt:String,ico:()=>'',btnAttrs:t=>t?' disabled':''};
const PREP_HERO_TYPES=Array.from({length:12},(_,i)=>'unit'+i),HERO_INFO={};
let profile,store,af327S,af327E,af332B;
let playing=false,battlePaused=false,gameMode='duel',af327OTOn=false,af327OTDamageFrame=null,af332PendingEnemy=null,af330Match={id:'test',seq:0,seen:new Set(),log:[]},window={},matchStats={};
let activeDeckPresetIndex=0,preparedDeckTypes=PREP_HERO_TYPES.slice(),preparedDeckPresets=Array(5).fill(null);
const afDeckFilterCopies=a=>a,normalizePreparedDeck=a=>a,isUnlocked=()=>true,af333Now=()=>0;
const saveProfile=()=>{store=JSON.stringify(profile);return true};
const af332CheckUnlocks=()=>{},af332SpellCost=()=>({credits:1,dust:1}),afpStock=()=>'',afpBookMat=()=>0,af332Describe=()=>'',af332Svg=()=>'',af332GearOf=()=>[];
const af332Totals=(hero)=>({hero,minionAtk:0,spellMul:1,spellCd:0});
const af327EnemyTier=()=>({lv:3}),af330Rand=()=>0,af327OrientationGuard=()=>{},setTimeout=()=>{},af332DataUrl=()=>'',af368BotOpponent=()=>true;
const af332PrepBattle=()=>{af332B={ally:af332Totals(af332P().sel)}},af332EnemyLoad=h=>AF332_HEROES[h].spells.slice(0,2);
const af327EnsureHud=()=>{},af327HudFill=()=>{},document={getElementById:()=>null};
const el=new Map();
function $(id){if(!el.has(id)){const c=new Set();el.set(id,{dataset:{},attr:{},style:{setProperty(){}},setAttribute(k,v){this.attr[k]=v},classList:{add(k){c.add(k)},contains:k=>c.has(k),toggle(k,v){v?c.add(k):c.delete(k)},remove(k){c.delete(k)}}})}return el.get(id)}

let noticeClock=0,noticePillRestoreText=null,W=740,H=360,elapsed=1,af327LastActionMs=0;
const canvas={getBoundingClientRect:()=>({top:10,left:20,width:W*.75,height:270}),addEventListener:(k,v)=>canvas[k]=v};document.querySelector=()=>null;
const af310FieldTop=()=>80,af310DragonOnField=()=>true,laneY=l=>[110,155,195][l];
const units=[{team:'enemy',lane:1}],af281CanPickUnit=()=>true,af331CombatUnitCount=()=>0,MAX_UNITS=99;
const af332Mods=()=>({cd:1}),af327SpellMul=()=>1,afV310EagleStart=()=>{},afV310HornLaunch=()=>{},af327Fx=()=>{},af332CastBanner=()=>{};
const allyTowerHP=[23,1,42],enemyHP=[10,20,30];const AFPReplay={cmd(){}};const AFP_LocalMatchAdapter={send:af330Command};

const localStorage={db:{},getItem(k){return this.db[k]??null},setItem(k,v){this.db[k]=v}};
const location={reloaded:0,reload(){this.reloaded++}};
document.documentElement={};document.body={};document.addEventListener=(k,v)=>{if(k==='keydown')document.keydown=v};document.createTreeWalker=()=>({nextNode:()=>null});
const NodeFilter={};class MutationObserver{observe(){}}
const $i=$;
$('af328Lang').addEventListener=(k,fn)=>$('af328Lang').change=fn;
const af327DefaultX=()=>.5;const updateHUD=()=>{$('laneHint').textContent='';af327UpdateButtons()};
`+real.join('\n')+'\n'+lang+'\n'+wire+'\n'+key+'\n'+touch+'\n'+drop+`
const out=[];
for(const input of ['canvas-touch','keyboard','drag-bridge'])for(const locale of ['tr','en'])for(const [hero,sid] of [['valen','va_cyclone'],['ruul','ru_wave']])for(const width of [740,800])for(const slot of [0,1])for(const deadLane of [0,1,2]){
 localStorage.setItem('arenaForgeProLangV1',locale); const other=AF332_HEROES[hero].spells.find(x=>x!==sid),pair=slot?[other,sid]:[sid,other];W=width;
 A.equal(AF332_SPELLS[sid].aim,'portal');
 af330Match={id:'test',seq:0,seen:new Set(),log:[]};af327S=af332MakeSide('ally',hero,20,null,pair,{});playing=true;
 allyTowerHP.fill(10);allyTowerHP[deadLane]=0;
 af327S.abil[slot].cd=0;af327Arm(slot);
 const target=(lane)=>{const y=[110,155,195][lane];let prevented=false;
 if(input==='canvas-touch'){canvas.pointerdown({pointerType:'touch',button:0,clientX:20+W*.375,clientY:10+y*.75});return 'tap';}
 if(input==='drag-bridge')return window.__afp263SpellDrop(slot,20+W*.375,10+y*.75);
 document.keydown({key:String(lane+1),target:{tagName:'BODY'},preventDefault(){prevented=true;}});
 A.equal(prevented,!battlePaused);return 'keyboard';};
 if(input==='keyboard'){af327S.armed=-1;document.keydown({key:slot?'w':'q',target:{tagName:'BODY'},preventDefault(){}});A.equal(af327S.armed,slot);}
 const pre=$('battleProEvent').textContent;
 if(input==='keyboard'){
   let stopped=false;document.keydown({key:String(deadLane+1),target:{tagName:'SELECT'},preventDefault(){stopped=true;}});A(!stopped);
 }
 battlePaused=true;
 const before=af330Match.log.length;target(deadLane);
 A.equal(af330Match.log.length,before);A.equal($('battleProEvent').textContent,pre);
 battlePaused=false;
 const expected=af327CastWhy(slot,deadLane,af327S);
 A.equal(expected,'Bu koridordaki portal yıkıldı; korunamaz.');
 const rejected=target(deadLane);
 if(input==='drag-bridge')A.equal(rejected,'reddedildi');
 const dead=$('battleProEvent').textContent;
 A.equal(dead,'BU KORİDORDAKİ PORTAL…');A.equal($('battleProEvent').attr['aria-live'],'polite');
 A.equal(af327S.abil[slot].cd,0);A.equal(af327S.armed,input==='drag-bridge'?-1:slot);A.equal(af327S.casts,0);A.equal(af327S.events.length,0);A.equal(af330Match.log.at(-1).ok,false);
 const liveLane=(deadLane+1)%3;
 if(input!=='drag-bridge'){af327S.abil[slot].cd=5;target(liveLane);A.equal(af330Match.log.at(-1).code,'ability');
 A.equal(af327S.armed,slot);A.notEqual($('battleProEvent').textContent,'PORTAL YIKILDI');af327S.abil[slot].cd=0;}

 const accepted=target(liveLane);if(input==='drag-bridge')A.equal(accepted,'atıldı');
 A.equal(af327S.armed,-1);A.equal(af327S.casts,1);A.equal(af327S.abil[slot].cd,AF332_SPELLS[sid].cd);
 A.equal(af327S.events.length,1);A.equal(af327S.events[0].lane,liveLane);A.equal(af327S.events[0].sp.id,sid);A.equal(af327S.events[0].x,0);
 A.equal(af330Match.log.at(-1).ok,true);
 out.push({input,locale,sid,width,slot:slot+1,deadLane,liveLane,pre,full:expected,pill:dead,lost:'yıkıldı; korunamaz',deadCasts:0,liveCasts:1});
}
 return out;
`)
const red=scope(A);A.equal(red.length,144);
const handle=cut('function af327HandleTap(x,y)','function af327EnsureHud(){',true);A(handle.includes(wardEdit.old));const body=scope.toString();
const green=new Function('A',body.slice(body.indexOf('{')+1,-1).replace(handle,handle.replace(wardEdit.old,wardEdit.new)).replace("A.equal(dead,'BU KORİDORDAKİ PORTAL…');","A.equal(dead,input!=='keyboard'&&locale==='tr'&&sid==='va_cyclone'?'PORTAL YIKILDI':'BU KORİDORDAKİ PORTAL…');"));
const out=green(A);
const legacyPredicate="input!=='keyboard'&&locale==='tr'&&sid==='va_cyclone'";
const body2=green.toString();
const shared=new Function('A',body2.slice(body2.indexOf('{')+1,-1).replace(parity.changes[0].old,parity.changes[0].new).replace(parity.changes[1].old,parity.changes[1].new).replace(legacyPredicate,"locale==='tr'&&sid==='va_cyclone'"));
A(body2.includes(parity.changes[0].old));A(body2.includes(parity.changes[1].old));
const next=shared(A),target=x=>x.input==='keyboard'&&x.locale==='tr'&&x.sid==='va_cyclone';
A.deepEqual(next.filter(x=>!target(x)),out.filter(x=>!target(x)));
A.deepEqual(next.map(({pill,...x})=>x),out.map(({pill,...x})=>x));
const helper=new Function('window','showNotice',parity.helper+';return af327SpellRejectNotice;');
const notices=[],f=helper({},s=>notices.push(s));
const why='Bu koridordaki portal yıkıldı; korunamaz.';
f(null,null);f({ok:true,msg:why},{id:'va_cyclone'});f({ok:false},undefined);
f({ok:false,code:'ability',msg:why},undefined);f({ok:false,code:'custom',msg:why},{id:'va_cyclone'});
A.deepEqual(notices,[why,why]);
console.log(JSON.stringify({base:parity.base,candidate:parity.candidate,total:next.length,newKeyboardCorrected:next.filter(target).length,pointerAndControlsSame:next.filter(x=>!target(x)).length,overlayControls:next.length,missingSpellAndWrongCode:true,example:next.find(target)},null,2));
