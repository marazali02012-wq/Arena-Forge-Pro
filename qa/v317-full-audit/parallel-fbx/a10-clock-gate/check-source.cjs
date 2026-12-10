const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const bytes=fs.readFileSync(process.argv[2]),s=bytes.toString('utf8');assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),process.argv[3]);
const a=s.indexOf('function af285ClockStep(){'), b=s.indexOf('\nAF285_VFX.clock_field=',a);
const c=s.indexOf('AF285_DEFS.afn_kirik_saat_efendisi={'), d=s.indexOf('{',c), e=s.indexOf('\n};',d)+2;
assert(a>=0&&b>a&&d>=0&&e>d);
let elapsed=10;let AF285_CLOCKS=[],units=[],trail=[],markers=new Map();
const af285Foes=(u,l,x,r)=>units.filter(v=>v.team!==u.team&&v.lane===l&&Math.abs(x-v.x)<=r&&v.hp>0);
const af285ValidTarget=(u,v,r)=>!!v&&units.includes(v)&&v.hp>0&&v.team!==u.team&&v.lane===u.lane&&Math.abs(v.x-u.x)<=r;
const af285Emit=(k,u,v)=>trail.push({k,v});
const af285Stun=(u,v,d)=>{if(v.immuneUntil>elapsed)return false;v.stunUntil=elapsed+d;return true;};
const af291Effect=()=>{};
const af327Timed=(t,k,ku,v,span)=>{t[k]=v;t[ku]=elapsed+span;};
const afM55Mark=(t,span,stun)=>markers.set(t,{at:elapsed,span,stun});
const tick=eval('('+s.slice(a,b).trim()+')'),def=eval('('+s.slice(d,e)+')');
for(const scene of ['positive','pre-depart','immune','post-depart','post-immune','boss','barrier','expired']){
 elapsed=10;AF285_CLOCKS=[];trail=[];markers=new Map();
 const u={x:.4,lane:1,team:'ally',hp:3000},t={x:.56,lane:1,team:'enemy',hp:3000},near={x:.625,lane:1,team:'enemy',hp:3000},other={x:.57,lane:2,team:'enemy',hp:3000};
 units=[u,t,near,other];
 if(scene==='pre-depart')t.lane=2;
 if(scene==='immune')t.immuneUntil=20;
 if(scene==='boss')t.isBoss=true;
 if(scene==='barrier')t.isBarrier=true;
 def.impact(u,{t,lane:1,x:.56,data:{launchX:.4}});tick();
 if(scene==='pre-depart'){assert.equal(AF285_CLOCKS.length,0);assert.equal(markers.size,0);assert.equal(trail.length,0);continue;}
 assert.equal(trail.length,1);assert.equal(trail[0].k,'clock_field');assert.equal(trail[0].v.life,2.6);assert.equal(trail[0].v.lane,1);
 assert(markers.has(near)&&!markers.has(other));
 if(scene==='immune'||scene==='barrier')assert(!markers.has(t));
 else if(scene==='boss'){assert.equal(t.stunUntil,undefined);assert.equal(t.tslow,1.15);assert.equal(markers.get(t).span,.20);}
 else {assert.equal(t.stunUntil,10.52);assert.equal(t.tslow,1.55);assert.equal(markers.get(t).span,.38);}
 if(scene==='post-depart'||scene==='post-immune'){
   if(scene==='post-depart')t.lane=2;else t.immuneUntil=20;
   elapsed=10.2;tick();
   assert.equal(markers.get(t).at,10);
   assert.equal(markers.get(near).at,10.2);
 }else if(scene==='expired'){
   elapsed=12.7;tick();assert.equal(AF285_CLOCKS.length,0);assert.equal(markers.get(t).at,10);
 }
}
console.log('A10 8/8 isolated exact-handler branch checks, mocked world; no browser claim');
