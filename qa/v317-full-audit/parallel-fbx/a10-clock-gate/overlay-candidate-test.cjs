/* Exact handler comparison in isolated mocked state. Does not modify or rerun the real stock RED browser validation. */
const fs=require('node:fs'),A=require('node:assert/strict'),crypto=require('node:crypto');
const dig=x=>crypto.createHash('sha256').update(x).digest('hex');
const fair=[];
for(let n=2;n<4;n++){
 const candidate=n===3,raw=fs.readFileSync(process.argv[n]),src=raw.toString('utf8');
 A.equal(dig(raw),candidate?'f7183f309a8829bf29589a2f11ac91ed065c3bdd21ce36ce48d01e39b5b73714':'6126d7f6fd8ab65e4aff34c9d8a9db792c734f34588bd4aac4bf7c7dde8af930');
 const defTag='AF285_DEFS.afn_kirik_saat_efendisi=';
 const start=src.indexOf('function af285ClockStep(){'), end=src.indexOf('\nAF285_VFX.clock_field=',start);
 const p=src.indexOf('{',src.indexOf(defTag)),q=src.indexOf('\n};',p)+2;
 const b=src.indexOf('function afp298Emit(u, c, when) {'),e=src.indexOf('\nAF285_VFX.sheetfx',b);
 A(start>=0&&end>start&&p>=0&&q>p&&b>=0&&e>b);
 const m=src.indexOf('afn_kirik_saat_efendisi:',src.indexOf('const AFP298_MAP'))+'afn_kirik_saat_efendisi:'.length;
 const atlas=eval(src.slice(m,src.indexOf(']',m)+1));
 const AFP298_MAP={afn_kirik_saat_efendisi:atlas,mage:[{s:29,an:'ground',at:'tgt',when:'impact',w:1.8,life:1}]};
 A.deepEqual(atlas,[{s:18,an:'center',at:'tgt',when:'impact',w:1.4,life:1}]);
 const afA10ClockFieldReceipt=new WeakSet();
 let elapsed=10, AF285_CLOCKS=[],units=[],events=[],marks=[];
 const af285Foes=(u,l,x,r)=>units.filter(v=>v.team!==u.team&&v.lane===l&&Math.abs(x-v.x)<=r&&v.hp>0);
 const af285ValidTarget=(u,v,r)=>!!v&&units.includes(v)&&v.hp>0&&v.team!==u.team&&v.lane===u.lane&&Math.abs(v.x-u.x)<=r;
 const af285Emit=(k,u,v)=>{events.push({k,v});return v;};
 const afp298Img=()=>1,af291Effect=()=>{};
 const af285Stun=(u,t,d)=>{if(t.immuneUntil>elapsed)return false;t.stunUntil=elapsed+d;return true;};
 const af327Timed=(t,k,ku,v,span)=>{t[k]=v;t[ku]=elapsed+span;};
 const afM55Mark=(t,span,stun)=>marks.push([t.uid,elapsed,span,stun]);
 const tick=eval('('+src.slice(start,end).trim()+')'),def=eval('('+src.slice(p,q)+')'),emit=eval('('+src.slice(b,e).trim()+')');
 const results={};
 for(const method of ['valid','pre-depart','immune-near-hit','post-depart','post-immune','capacity','cancel','other-map']){
  elapsed=10;AF285_CLOCKS=[];events=[];marks=[];
  const u={heroType:method==='other-map'?'mage':'afn_kirik_saat_efendisi',x:.4,lane:1,team:'ally',uid:701,hp:3000}, t={x:.55,lane:1,team:'enemy',uid:702,hp:3000}, v={x:.61,lane:1,team:'enemy',uid:703,hp:3000}, ally={x:.55,lane:1,team:'ally',uid:704,hp:3000};
  units=[u,t,v,ally];
  if(method==='pre-depart')t.lane=2;
  if(method==='immune-near-hit')t.immuneUntil=20;
  if(method==='capacity')for(let i=0;i<8;i++)AF285_CLOCKS.push({lane:0,x:.9,until:15,next:12,seen:new WeakSet(),source:u});
  const clock={t,lane:1,x:.55,data:{launchX:.4}};
  if(method!=='cancel'&&method!=='other-map')def.impact(u,clock);
  emit(u,clock,'impact');tick();
  if(method.startsWith('post-')){
   if(method==='post-depart')t.lane=2;else t.immuneUntil=20;
   elapsed=10.2;tick();
   const tmarks=marks.filter(x=>x[0]===702);
   A.equal(tmarks.length,1);
  }
  const valid=['valid','immune-near-hit','post-depart','post-immune'].includes(method);
  A.equal(events.filter(e=>e.k==='clock_field').length,+valid);
  const expected18=method!=='other-map'&&(!candidate||valid);
  A.equal(events.filter(e=>e.k==='sheetfx'&&e.v.a===18).length,+expected18);
  A.equal(events.filter(e=>e.k==='sheetfx'&&e.v.a===29).length,+(method==='other-map'));
  if(method==='immune-near-hit'){A(!marks.some(m=>m[0]===702));A(marks.some(m=>m[0]===703));}
  A(!marks.some(m=>m[0]===704));A(units.every(v=>v.hp===3000));
  results[method]={fields:AF285_CLOCKS.map(f=>[f.lane,f.x,f.until]),targetStatuses:units.map(v=>[v.uid,v.hp,v.lane,v.slowUntil||0,v.stunUntil||0,v.tslow||0]),marks,
                   events:events.filter(e=>!(e.k==='sheetfx'&&e.v.a===18))};
 }
 fair.push(results);
}
A.deepEqual(fair[0],fair[1]);
console.log('8/8 mocked stock↔candidate source scenarios: same real fields, HP, recipient receipts, expiry and other overlay; suppress #18 only when no observed field admission.');
