from pathlib import Path
s=Path('../night-wing/test.cjs').read_text()
s=s.replace('afnew_al_blades','afnew_al_drain').replace("'al_blades'","'al_drain'")
a=s.index(' const snap=');b=s.index(" ctx.drawImage=",a)
s=s[:a]+""" const snap=u=>[u.uid,u.team,u.lane,u.x,u.hp,u.maxHp,u.absorb||0,u.immuneUntil||0,u.stunUntil||0,units.includes(u),!!u.isBarrier];
 const nativePush=af327Push;
 af327Push=function(u,d,team){
  const x=u?.x,t=elapsed,ret=nativePush(u,d,team);
  if(g&&u&&u.x!==x)g.pushes.push([u.uid,team,u.lane,x,u.x,t]);
  return ret;
 };
 af327Resolve=function(ev){
  if(!g||ev.sp?.id!=='al_drain')return resolve(ev);
  const before=g.tracked.map(snap),was=af378InLoop,ql=af378Pushes.length;let v;
  try{if(g.mode==='defer')af378InLoop=true;v=resolve(ev);}finally{af378InLoop=was;}
  g.acts.push({team:ev.side.team,now:elapsed,lane:ev.lane,queued:af378Pushes.length-ql,hits:ev.hits,before,after:g.tracked.map(snap)});
  return v;
 };
 if(typeof afV310HornMesh==='function'){
  const original=afV310HornMesh,seen=new WeakSet();
  afV310HornMesh=function(s){
   const m=original(s),{gl,u}=s;
   if(!seen.has(m)){seen.add(m);const draw=gl.drawArrays;
    gl.drawArrays=function(...argv){
     if(g&&gl.getParameter(gl.ARRAY_BUFFER_BINDING)===m.buffer){
      const p=gl.getParameter(gl.CURRENT_PROGRAM),xy=gl.getUniform(p,u.Center),q=gl.getUniform(p,u.Horn);
      const ee=afV310Horns.filter(a=>a.ev.side.team===(q[2]===1?'ally':'enemy'));
      const a=ee.find(a=>q[1]===0?!a.ev.done:Math.abs(a.ev.t1-elapsed)<2&&Array.from(a.hits.values()).some(r=>r.flags===q[3]&&Math.abs(laneX(q[1]===1?r.x:(r.from+r.to)/2)-xy[0])<.015));
      const e=a&&q[1]!==0?Array.from(a.hits.values()).find(r=>r.flags===q[3]&&Math.abs(laneX(q[1]===1?r.x:(r.from+r.to)/2)-xy[0])<.015):null;
      mesh.push([argv[2]/3,...xy,...q,a?[a.ev.lane,a.ev.t0,a.ev.t1]:null,e?[e.e.uid,e.x,e.from??null,e.to,e.t,e.flags]:null]);
     }
     return draw.apply(this,argv);
    };
   }
   return m;
  };
 }
"""+s[b:]
s=s.replace("if(mode==='edge'){foes[0].x=at(.85);foes[1].x=at(.9);foes[2].x=at(.95);foes[3].x=at(.943);foes[4].x=at(.934);}","if(mode==='edge'){foes[0].x=at(.965);foes[1].x=at(.86);foes[2].x=at(.918);foes[3].x=at(.94);foes[4].x=at(.934);}\n   if(mode==='barrier')Object.assign(foes[0],{isBarrier:true,barrierKind:'stone',speed:0});\n   if(mode==='prior')for(const f of foes)f.stunUntil=22;")
s=s.replace('event,acts:[]','event,acts:[],pushes:[]')
s=s.replace("zones:[af327S.zones.map(zone),af327E.zones.map(zone)],","pushes:g.pushes.slice(),zones:[af327S.zones.map(zone),af327E.zones.map(zone)],")
s=s.replace("'enemy',2,7,800,'natural'","'enemy',2,7,800,'defer'").replace("'ally',0,1,740,'natural'","'ally',0,1,740,'prior'").replace("'ally',1,4,740,'move'","'ally',1,7,740,'barrier'").replace("'ally',1,4,740,'refresh'","'ally',1,4,740,'refresh'")
a=s.index(" const last=t.at(-1)");b=s.index(" fs.writeFileSync(path.join(out,'result.json')",a)
s=s[:a]+""" const last=t.at(-1),a=last.acts.find(x=>x.team===side);
 assert.equal(last.acts.length,['dual','refresh'].includes(mode)?2:mode==='blocked'?0:1,key);
 for(const A of last.acts){
  const foes=A.before.filter(e=>e[1]!==A.team&&e[2]===lane&&e[4]>0&&e[9]);
  if(!foes.length){assert.equal(A.hits,0,key);continue;}
  const others=A.after.filter(e=>!foes.some(f=>f[0]===e[0]));
  assert.deepEqual(others,A.before.filter(e=>!foes.some(f=>f[0]===e[0])),key+' other allies and lanes');
  if(A.team===side){
   for(const e of foes){
    const after=A.after.find(v=>v[0]===e[0]);
    assert.ok(after[8]>=e[8],key);
    if(mode==='prior')assert.equal(after[8],22,key);
    else assert.ok(after[8]>A.now,key+' stun');
    if(lv===1)assert.equal(after[4],e[4],key+' no low-level damage');
   }
   if(mode==='defer')assert.ok(A.queued>=1,key+' queued path covered');
  }
 }
 assert.equal(last.units[8][4],617,key);assert.deepEqual(last.portal,t[0].portal,key);
 assert.ok(t.every(r=>!r.errors&&r.layer<=1));
 let draws=0,atlas=0;const phases=new Set();
 for(const [i,r] of t.entries()){
  const {mesh}=r;draws+=mesh.length;atlas+=r.atlas;
  if(!changed||process.env.NOGL||process.env.LOSS&&i>12&&i<=15||mode==='blocked')assert.equal(mesh.length,0,key);
  for(const [count,x,y,age,phase,dir,flags,event,hit] of mesh){
   assert.equal(count,(low?[236,24,8]:[284,40,14])[phase],key);
   assert.ok(event&&Number.isFinite(y)&&age>=-.00001&&age<=1.0001,key+' mesh bounds');
   const team=dir===1?'ally':'enemy';
   if(phase!==0){
    assert.ok(hit,key+' real receipt');
    const [uid,cx,from,to,at,f]=hit;
    const A=r.acts.find(v=>v.team===team&&v.lane===event[0]&&Math.abs(v.now-at)<.05);
    assert.ok(A,key+' owner native event');
    const before=A.before.find(v=>v[0]===uid),after=A.after.find(v=>v[0]===uid);
    if(phase===1){
     assert.ok((flags&1)&&after[8]>before[8]||(flags&2)&&(after[4]<before[4]||after[6]<before[6]),key+' native effect');
     assert.ok(Math.abs(x-width*(.08+.84*cx))<.012,key+' impact anchor');
    }else{
     assert.ok((flags&4)&&r.pushes.some(v=>v[0]===uid&&v[1]===team&&v[3]===from&&v[4]===to&&v[5]>=at-.05),key+' actual movement');
     assert.ok(Math.abs(x-width*(.08+.84*(from+to)/2))<.012,key+' native push anchor');
    }
   }else assert.ok(r.now<=event[2]+.00001,key+' charge ends');
   phases.add(phase);
  }
 }
 if(mode==='empty'||mode==='prior')assert.ok(!phases.has(1)&&!phases.has(2),key+' no fake contact');
 if(changed&&pre.cast&&!process.env.NOGL){
  assert.ok(phases.has(0),key+' charge');
  if(!['empty','prior'].includes(mode))assert.ok(phases.has(1),key+' impact');
  if(lv===7&&!['empty'].includes(mode)&&!process.env.FAIL)assert.ok(phases.has(2),key+' push');
 }
 if(process.env.FAIL)assert.ok(t[13].failCount===1&&t[13].layer===0&&t[13].mesh.length>0,key);
 rows.push({key,pre,trace:t});
"""+s[b:]
s=s.replace("JSON.stringify({target:a?.x,hits:a?.hits,phases:[...phases],draws,atlas})","JSON.stringify({hits:a?.hits,pushes:last.pushes.length,queued:a?.queued,phases:[...phases],draws,atlas})")
Path('test.cjs').write_text(s)
