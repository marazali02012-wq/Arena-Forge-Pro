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
const real=[
fn('af332P()'),fn('af332SpellOpen('),fn('af333SpellsOk('),fn('af333DefSpells('),
fn('af333S()'),fn('af333Cur()'),cut('function af333Apply(i)','/* mevcut düzenleyiciler'),
fn('af333Op('),fn('af332SetLoad('),cut('function af333OnLoad(id)','/* kilitli destede'),
fn('af332SpellIcon('),fn('af332IconSvg('),cut('function af332TabSpells(id)','/* v3.41.40'),
fn('af332DeckLoadout('),fn('truncateAtWord('),fn('conciseNotice('),fn('showNotice('),fn('af327CastWhy('),fn('af327Arm('),fn('af327HandleTap('),fn('af327Cast('),fn('af332CastOriginX('),fn('af334Eff('),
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
let playing=false,battlePaused=false,gameMode='duel',af327OTOn=false,af327OTDamageFrame=null,af332PendingEnemy=null,af330Match={},window={},matchStats={};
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
const canvas={getBoundingClientRect:()=>({top:0,height:360})};document.querySelector=()=>null;
const af310FieldTop=()=>80,af310DragonOnField=()=>true,laneY=l=>[110,155,195][l];
const units=[{team:'enemy',lane:1}],af281CanPickUnit=()=>true,af327Own=()=>[10,10,10],af331CombatUnitCount=()=>0,MAX_UNITS=99;
const af332Mods=()=>({cd:1}),af327SpellMul=()=>1,afV310EagleStart=()=>{},afV310HornLaunch=()=>{},af327Fx=()=>{},af332CastBanner=()=>{};
const AFP_LocalMatchAdapter={send(m){return {ok:af327Cast(m.slot,m.lane,m.x)}}};

const localStorage={db:{},getItem(k){return this.db[k]??null},setItem(k,v){this.db[k]=v}};
const location={reloaded:0,reload(){this.reloaded++}};
document.documentElement={};document.body={};document.addEventListener=()=>{};document.createTreeWalker=()=>({nextNode:()=>null});
const NodeFilter={};class MutationObserver{observe(){}}
const $i=$;
$('af328Lang').addEventListener=(k,fn)=>$('af328Lang').change=fn;
const updateHUD=()=>{$('laneHint').textContent='';af327UpdateButtons()};
`+real.join('\n')+'\n'+lang+'\n'+wire+`
const out=[];
A.equal(window.AFPLang.get(),'tr');A.equal($('af328Lang').value,'tr');
$('af328Lang').value='en';$('af328Lang').change();
A.equal(window.AFPLang.get(),'en');A.equal(location.reloaded,1);
$('af328Lang').change();A.equal(location.reloaded,1);
const notice=()=>$('battleProEvent').textContent;
 const entry=(hero,spells,i)=>({hero,spells,cards:PREP_HERO_TYPES.slice(),no:i+1,locked:false});
for(const hero of AF332_ORDER)for(const sid of AF332_HEROES[hero].spells)for(const slot of [0,1]){
 const heroSpells=AF332_HEROES[hero].spells, partner=heroSpells.find(x=>x!==sid), old=AF332_ORDER.find(h=>h!==hero),oldPair=AF332_HEROES[old].spells.slice(0,2);
 const pair=slot?[partner,sid]:[sid,partner];
 const heroes=Object.fromEntries(AF332_ORDER.map(h=>[h,{lv:20,unlocked:true,load:AF332_HEROES[h].spells.slice(0,2),spells:Object.fromEntries(AF332_HEROES[h].spells.map((s,i)=>[s,i+1]))}]));
 profile={af332:{heroes,sel:old,migrated:true,items:[]},af333:{sel:0,decks:[entry(old,oldPair,0),entry(hero,pair.slice().reverse(),1),null,null,null]}};
 playing=false;af333Op('select',0);af333Apply(0);af327StartBattle();playing=true;updateHUD();
 af327S.abil[slot].cd=0;af327Arm(slot);A($('laneHint').textContent.includes(AF332_SPELLS[oldPair[slot]].n.toLocaleUpperCase('tr-TR')));
 playing=false;A.equal(af333Op('select',1),'');A.equal(af332SetLoad(hero,slot,sid),'');
 A.deepEqual(JSON.parse(store).af333.decks[1].spells,pair);
 A.deepEqual(JSON.parse(store).af333.decks[0].spells,oldPair);
 profile=JSON.parse(store);activeDeckPresetIndex=0;
 const menu=af332TabSpells(hero), summary=af332DeckLoadout();
 for(let k=0;k<2;k++){const s=pair[k],article=menu.split('<article ').find(t=>t.includes('src="asset:'+s+'"'));A(article.includes('YUVA '+(k+1)+'</span>'));A(summary.includes('src="asset:'+s+'"'));}
 A(summary.indexOf('asset:'+pair[0])<summary.indexOf('asset:'+pair[1]));
 af333Apply(af333S().sel);af332PrepBattle();af327StartBattle();playing=true;updateHUD();
 A.equal(af327S.armed,-1);A.equal($('laneHint').textContent,'');
 for(let k=0;k<2;k++){const s=pair[k],b=$(k?'skill2':'skill'),sp=AF332_SPELLS[s];A.equal(af327S.abil[k].sp.id,s);A.equal(af327S.abil[k].sp.slot,k);A(b.innerHTML.includes('src="asset:'+s+'"'));A(b.innerHTML.includes(sp.n));A.equal(b.attr['aria-label'],b.title);A(b.title.includes('seviye '+(1+heroSpells.indexOf(s))+' · '+sp.cd0+' sn kaldı'));A.equal(b.attr['aria-disabled'],'true');A(!b.classList.contains('is-armed'));}
 const selected=$(slot?'skill2':'skill');af327S.abil[slot].cd=0;updateHUD();A.equal(selected.attr['aria-disabled'],'false');
 af327Arm(slot);A(selected.classList.contains('is-armed'));A(!$(slot?'skill':'skill2').classList.contains('is-armed'));A($('laneHint').textContent.includes(AF332_SPELLS[sid].n.toLocaleUpperCase('tr-TR')));
 
 if(sid==='al_clone'){
  const hint=$('laneHint').textContent;
  for(const width of [740,800])for(const wx of [.02,.33,.85]){
   W=width;af327S.abil[slot].cd=0;if(af327S.armed!==slot)af327Arm(slot);
   A(af327HandleTap(W*.08+W*.84*wx,155));
   const e=af327S.events.at(-1);
   A.equal(e.sp.id,'al_clone');A.equal(e.slot,slot);
   A.equal(notice(),'GÖLGE DİKİLİTAŞI: KENDİ…');
   A.equal(window.AFPLang.t(notice()),notice());
   A.equal($('notice').style.opacity,'0');A.equal($('battleProEvent').attr['aria-live'],'polite');
   const target=Math.max(.035,Math.min(.49,wx));
   A(Math.abs(e.x-target)<1e-9,JSON.stringify({actual:e.x,target,wx,aim:e.sp.aim,slot}));A.equal(af327S.armed,-1);
   out.push({hero,sid,slot:slot+1,notice:notice(),hint,width,wx,actual:e.x,captionDisplay:'none',modelLayoutPx:[0,0]});
  }
 }else out.push({hero,sid,slot:slot+1,notice:notice(),hint:$('laneHint').textContent});
 }
 return out;
`)
const results=scope(A);
const edit=require('./edit.json');
const arm=fn('af327Arm(');A.equal(real.filter(s=>s.includes(edit.old)).length,1);
const green=new Function('A',scope.toString().slice(scope.toString().indexOf('{')+1,-1).replace(arm,arm.replace(edit.old,edit.new)).replace("A.equal(notice(),'GÖLGE DİKİLİTAŞI: KENDİ…');","A.equal(notice(),'KENDİ YARI SAHANA DOKUN');"));
const changed=green(A);
A.deepEqual(changed.filter(r=>r.sid!=='al_clone'),results.filter(r=>r.sid!=='al_clone'));
A.equal(changed.filter(r=>r.sid==='al_clone').length,12);
A.deepEqual(changed.map(({notice,...r})=>r),results.map(({notice,...r})=>r));
console.log(JSON.stringify({base:edit.base,candidate:edit.candidate,red:results.filter(r=>r.sid==='al_clone').length,green:changed.filter(r=>r.sid==='al_clone').length,otherNoticesUnchanged:48,sample:changed.find(r=>r.sid==='al_clone')},null,2));return;A.equal(results.length,60);console.log(JSON.stringify({sha,cases:results.length,unique:new Set(results.map(x=>x.sid)).size,clone:results.filter(x=>x.sid==='al_clone'),results},null,2));
