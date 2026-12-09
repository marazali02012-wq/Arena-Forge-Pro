const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const s=fs.readFileSync(process.argv[2],'utf8');const head=s.indexOf('<script id="AFP_GUIDE">'),i=s.indexOf('function tick(){',head),j=s.indexOf('function start(){if(timer)',i);assert(head>=0&&i>head&&j>i);
const profile={battles:1,credits:250,battleChests:[]},guide={started:false,off:false,done:false}, ft={stage:0,done:false};
const ring={style:{display:'block'}},ring2={style:{display:'block'}},card={hidden:false,classList:{remove(){}},innerHTML:''};
const t={card,ring,ring2,warning:null,noteUntil:0, noteText:'blip',Date, profile,guide,window:null, ft,overlay:false,hide:false,noResult:false,denyHidden:false,play:false, started:0,saves:0,battleTicks:0,lastKey:'',rendered:0, hold:true};
const el={get hidden(){return t.denyHidden;},classList:{contains:n=>n==='hide'&&t.hide}};
Object.assign(t,{window:t,document:{hidden:false,getElementById:k=>k==='end'&&!t.noResult?el:null,documentElement:{classList:{contains:()=>true}},querySelector:()=>null},host:()=>({profile:()=>profile,playing:()=>t.play}),ensureUi(){},G:()=>guide,FT:()=>ft,hideUi(){card.hidden=true;ring.style.display=ring2.style.display='none';},battleTick(){t.battleTicks++;},holdEnemy(v){t.hold=v;},
 overlayOpen:()=>t.overlay,ftueEligible:()=>false,ftueEl:null,eligible:g=>!g.started,begin(n){guide.started=true;guide.step=n;t.started++;},STEPS:{1:{done:()=>false,view:()=>({text:'chest'})}},screenId:()=>t.hide?'home':'other',renderCard(){t.rendered++;card.hidden=false;},placeRing(){ring.style.display='block';},esc:x=>x,save(){t.saves++;},console:{warn:(...v)=>{t.warning=v;}}});
vm.createContext(t);vm.runInContext(s.slice(i,j),t);
t.tick();assert.equal(t.warning,null);
assert.equal(card.hidden,true,'post-match guide still overlays the result');
assert.equal(t.started,0);assert.equal(ring.style.display,'none');
t.noteUntil=Date.now()+10000;t.tick();assert.equal(card.hidden,true);
t.noteUntil=0;t.hide=true;t.tick();assert.equal(card.hidden,false);assert.equal(t.started,1);assert.equal(guide.step,1);
t.hide=false;t.__afpFtueBattle=true;t.__afpFtueSeen=true;ft.stage=2;t.tick();
assert.equal(ft.done,true,'FTUE completion still saves under visible result');assert.equal(t.saves,1);assert.equal(card.hidden,true);
t.play=true;t.tick();assert.equal(t.battleTicks,1,'actual battle guide still routed');
console.log('PASS: result modal and guide notes are mutually exclusive; same step resumes, FTUE saved, battle route preserved');
