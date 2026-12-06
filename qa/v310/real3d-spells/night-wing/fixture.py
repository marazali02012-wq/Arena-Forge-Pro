from pathlib import Path
s=Path('prior/test.cjs').read_text()
s=s.replace('afnew_al_dark','afnew_al_blades').replace("'al_dark'","'al_blades'")
a=s.index(' const snap=');b=s.index(" ctx.drawImage=",a)
s=s[:a]+""" const snap=u=>[u.uid,u.team,u.lane,u.x,u.hp,u.maxHp,u.absorb||0,u.immuneUntil||0,u.slowUntil||0,units.includes(u)];
 af327Resolve=function(ev){
  if(!g||ev.sp?.id!=='al_blades')return resolve(ev);
  const before=g.tracked.map(snap),v=resolve(ev);
  g.acts.push({team:ev.side.team,now:elapsed,lane:ev.lane,x:ev.x,hits:ev.hits,before,after:g.tracked.map(snap)});
  return v;
 };
 if(typeof afV310EagleMesh==='function'){
  const original=afV310EagleMesh,seen=new WeakSet();
  afV310EagleMesh=function(s){
   const m=original(s),{gl,u}=s;
   if(!seen.has(m)){seen.add(m);const draw=gl.drawArrays;
    gl.drawArrays=function(...argv){
     if(g&&gl.getParameter(gl.ARRAY_BUFFER_BINDING)===m.buffer){
      const p=gl.getParameter(gl.CURRENT_PROGRAM),xy=gl.getUniform(p,u.Center),q=gl.getUniform(p,u.Eagle);
      const e=afV310Eagles.find(a=>a.ev.side.team===(q[2]===1?'ally':'enemy')&&(q[1]===0?!a.hit:a.hit&&Math.abs(laneX(a.hit.x)-xy[0])<.01));
      mesh.push([argv[2]/3,...xy,...q,e?[e.ev.lane,e.ev.t0,e.ev.t1,e.hit?.x??null,e.hit?.t??null,e.hit?.zone??false]:null]);
     }
     return draw.apply(this,argv);
    };
   }
   return m;
  };
 }
"""+s[b:]
a=s.index("   const side=make");b=s.index("  steps(n",a)
s=s[:a]+"""   const side=make(team,'al_blades',lv,'alayna'),other=make(foe,mode==='mixed'?'ru_spirit':'al_blades',7,mode==='mixed'?'ruul':'alayna');
   af327S=team==='ally'?side:other;af327E=team==='enemy'?side:other;af327E.think=af327E.laneThink=1e6;af327E.fx=af327S.fx;af332B={ally:null,enemy:null};
   const at=d=>team==='ally'?d:1-d,cross=(lane+1)%3;
   const friends=[.24,.42,.61].map((x,i)=>unit(i+1,team,lane,at(x),640));
   const foes=[.35,.41,.47,.64,.78].map((x,i)=>unit(i+11,foe,lane,at(x),636));
   const across=unit(21,foe,cross,at(.36),617),tracked=[...friends,...foes,across];
   units=tracked.slice();
   if(mode==='empty')units=[...friends,across];
   if(mode==='dead')foes[0].hp=0;
   if(mode==='shield')Object.assign(foes[0],{absorb:600,absorbUntil:25});
   if(mode==='immune')foes[0].immuneUntil=24;
   if(mode==='edge'){foes[0].x=at(.85);foes[1].x=at(.9);foes[2].x=at(.95);foes[3].x=at(.943);foes[4].x=at(.934);}
   side.abil[0].cd=other.abil[0].cd=0;if(mode==='blocked')side.abil[0].cd=7;
   if(mode==='mixed'||mode==='dual')af327Cast(0,lane,.5,other);
   const errors=window.__arenaForgeTickErrors||0,cx=at(.355);
   const cast=af327Cast(0,lane,cx,side),event=side.events.filter(x=>x.sp).at(-1);
   g={cross,foe,team,lane,mode,side,other,tracked,foes,errors,i:0,render:true,event,acts:[]};
   mesh=[];layer=atlas=failCount=0;draw(.016);last=performance.now();lastPresentedFrame=last;stop();
   return {cast,W,H,low:LOW_POWER_DEVICE,real:typeof afV310EagleDraw==='function',sp:side.abil[0].sp.id};
  },
  step(full=false){
   const i=g.i++;g.render=full||i<34&&i%2===0||i%20===0||i>=106&&i<=116;mesh=[];atlas=layer=failCount=0;enemyClock=eventClock=0;af327E.think=af327E.laneThink=1e6;
   Object.assign(af222Fps,{last:0,ema:16,low:0,lvl:0});
   if(i===6&&g.mode==='shiftbefore')g.foes[0].lane=g.cross;
   if(i===7&&g.mode==='kill')af327DealDamage(g.foes[0],1400,{team:g.team,color:'#c0ffff'});
   if(i===20&&g.mode==='move')g.foes[0].x=.65;
   if(i===27&&g.mode==='refresh'){g.side.abil[0].cd=0;af327Cast(0,g.lane,.5,g.side);}
   tick(last+40);stop();
   const zone=z=>[z.lane,z.x,z.r,z.until,z.dps,z.acc,z.tick];
   return {now:elapsed,render:g.render,mesh,layer,atlas,failCount,acts:g.acts.slice(),units:g.tracked.map(snap),
    zones:[af327S.zones.map(zone),af327E.zones.map(zone)],cd:[af327S.abil[0].cd,af327E.abil[0].cd],
    portal:[allySharedHP,enemySharedHP],errors:(window.__arenaForgeTickErrors||0)-g.errors};
  },
"""+s[b:]
s=s.replace("'ally',0,7,740,'cap'","'ally',0,7,740,'edge'").replace("mode==='natural'||mode==='refresh'?255:54","mode==='natural'||mode==='refresh'?165:54")
a=s.index(" const last=t.at(-1)");b=s.index(" fs.writeFileSync(path.join(out,'result.json')",a)
s=s[:a]+""" const last=t.at(-1),a=last.acts.find(x=>x.team===side);
 assert.equal(last.acts.length,['dual','refresh'].includes(mode)?2:mode==='blocked'?0:1,key);
 for(const A of last.acts){
  const foes=A.before.filter(e=>e[1]!==A.team&&e[2]===lane&&e[4]>0&&e[9]).sort((x,y)=>A.team==='ally'?x[3]-y[3]:y[3]-x[3]);
  if(!foes.length){assert.equal(A.x,null,key);assert.equal(A.hits,0,key);continue;}
  assert.equal(A.x,foes[0][3],key+' first alive');
  const affected=foes.filter(e=>Math.abs(e[3]-A.x)<=.09).map(e=>e[0]);
  assert.equal(A.hits,affected.length,key);
  for(const e of A.after){const prev=A.before.find(v=>v[0]===e[0]);
   if(!affected.includes(e[0]))assert.deepEqual(e,prev,key);
   else if(A.team===side&&mode!=='shield'&&mode!=='immune')assert.ok(e[4]<prev[4],key);
  }
 }
 if(mode==='empty'||mode==='blocked')assert.ok(t.every(r=>!r.zones.flat().length),key);
 if(lv===7&&['natural','preview','plain'].includes(mode))assert.ok(t.some(r=>r.zones.flat().some(z=>z[1]===a.x)),key);
 if(lv<7&&['natural','preview','plain'].includes(mode))assert.ok(t.every(r=>!r.zones.flat().length),key);
 assert.equal(last.units[8][4],617,key);assert.deepEqual(last.portal,t[0].portal,key);
 assert.ok(t.every(r=>!r.errors&&r.layer<=1));
 let draws=0,atlas=0;const phases=new Set();
 for(const [i,r] of t.entries()){
  const {mesh}=r;draws+=mesh.length;atlas+=r.atlas;
  if(!changed||process.env.NOGL||process.env.LOSS&&i>12&&i<=15||mode==='blocked')assert.equal(mesh.length,0,key);
  assert.ok(mesh.length<=(low?4:8));
  for(const [num,x,y,age,phase,dir,e] of mesh){
   assert.equal(num,(low?[140,48,12]:[188,88,22])[phase],key);
   assert.ok(e&&Number.isFinite(y)&&age>=-.00001&&age<=4.001,key+' mesh bound');
   if(phase!==0){
    const A=r.acts.find(a=>a.time!==null&&a.team===(dir===1?'ally':'enemy')&&a.now===e[4]&&a.x===e[3]&&a.hits>0);
    assert.ok(A,key+' real hit');
    assert.ok(Math.abs(x-width*(.08+.84*A.x))<.01,key+' hit position');
    if(phase===2)assert.ok(e[5]&&Math.abs(r.now-e[4]-age)<.003,key);
   }else assert.ok(r.now<=e[2]+.00001,key+' flight stops');
   phases.add(phase);
  }
 }
 if(mode==='empty')assert.ok(!phases.has(1)&&!phases.has(2),key+' no fake hit');
 if(changed&&pre.cast&&!process.env.NOGL){
  assert.ok(phases.has(0),key+' flight');
  if(a?.hits)assert.ok(phases.has(1),key+' strike');
  if(lv===7&&a?.hits&&!process.env.FAIL)assert.ok(phases.has(2),key+' zone');
 }
 if(process.env.FAIL)assert.ok(t[13].failCount===1&&t[13].layer===0&&t[13].mesh.length>0,key);
 rows.push({key,pre,trace:t});
"""+s[b:]
s=s.replace("JSON.stringify({hits:a?.affected,draws,atlas})","JSON.stringify({target:a?.x,hits:a?.hits,phases:[...phases],draws,atlas})")
Path('test.cjs').write_text(s)
