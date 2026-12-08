const fs=require('node:fs'),assert=require('node:assert/strict');
const root=process.argv[2]||'evidence';
const versions=['316','v5','v6'];
const data=Object.fromEntries(versions.map(v=>[v,JSON.parse(fs.readFileSync(root+'/'+v+'/results.json','utf8'))]));
const fields=['t','x','enemyX','hp','enemyHp','hits','facing','phase','enemyStun','effects','quake'];
const report={scope:'Controlled real tick comparison; not physical Android, visual foot lock or natural match acceptance',comparisons:[],failures:[]};
const check=(ok,detail)=>{if(!ok)report.failures.push(detail);};
for(const v of versions){
 const d=data[v];
 check(Array.isArray(d.rows)&&d.rows.length===2&&Array.isArray(d.errors)&&d.errors.length===0,{version:v,error:'missing scenarios or browser errors'});
 for(const row of d.rows){
  const walk=new Set(row.trace.filter(p=>p.atlas?.state==='walk').map(p=>p.atlas.frame));
  const attack=new Set(row.trace.filter(p=>p.atlas?.state==='attack').map(p=>p.atlas.frame));
  const known=row.trace.every(p=>fields.every(k=>Object.hasOwn(p,k))&&!p.err&&p.vis);
  check(known,{version:v,team:row.team,error:'missing trace fields or visual anchor'});
  check(row.trace.length===125,{version:v,team:row.team,error:'incomplete trace'});
  check(walk.size>=2&&attack.size>=2&&row.summary.maxHits>0&&row.summary.minEnemyHp<10000,{version:v,team:row.team,error:'no real movement or damage'});
  report.comparisons.push({version:v,team:row.team,walk:[...walk].sort(),attack:[...attack].sort(),hits:row.summary.maxHits,enemyHp:row.summary.minEnemyHp});
 }
}
for(const v of ['v5','v6']){
 for(const base of data['316'].rows){
  const row=data[v].rows.find(r=>r.team===base.team&&r.width===base.width&&r.lane===base.lane);
  if(!row){check(false,{version:v,team:base.team,error:'missing paired scenario'});continue;}
  let mismatch=0,examples=[];
  for(let i=0;i<Math.min(base.trace.length,row.trace.length);i++){
   for(const k of fields){
    const a=base.trace[i][k],b=row.trace[i][k];
    const same=typeof a==='number'&&typeof b==='number'?Math.abs(a-b)<=1e-8:JSON.stringify(a)===JSON.stringify(b);
    if(!same){mismatch++;if(examples.length<12)examples.push({tick:i,field:k,base:a,candidate:b});}
   }
  }
  report.comparisons.push({version:v,against:'316',team:base.team,ticks:Math.min(base.trace.length,row.trace.length),mismatch,examples});
  check(mismatch===0&&base.trace.length===row.trace.length,{version:v,team:base.team,error:'simulation parity not established',mismatch});
 }
}
fs.writeFileSync(root+'/parity.json',JSON.stringify(report,null,2));
console.log(JSON.stringify(report,null,2));
assert.equal(report.failures.length,0,'Controlled parity failed; inspect parity.json; fixture nondeterminism must be ruled out before changing gameplay');
