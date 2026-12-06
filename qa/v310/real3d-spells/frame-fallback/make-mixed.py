from pathlib import Path
s=Path('in-frame.cjs').read_text().replace('syntheticLost=false;', 'syntheticLost=false,ember=0,orb=0;',1)
s=s.replace(" af327Ring=function",''' const glow=af327Glow;
 af327Glow=function(...a){if(g&&a[3]==='#ffe08a'&&a[4]===1)orb++;return glow(...a);};
 af327Ring=function''').replace("if(g&&a[6]===1.5", "if(g&&a[4]==='#ff692b'&&a[6]===2)ember++;if(g&&a[6]===1.5")
s=s.replace("'#ff692b'", "'#ffb347'")
s=s.replace("const id=other?'ru_wave':'ru_lava';return af332MakeSide(t,'ruul',12,t==='enemy'?{abil:2,lv:12}:null,[id],{[id]:lv});",'''const id=other?(mode==='hammer'?'va_bolt':'ru_wave'):'ru_lava';
    return af332MakeSide(t,id==='va_bolt'?'valen':'ruul',12,t==='enemy'?{abil:2,lv:12}:null,
      mode==='ember'&&t===team?[id,'ru_spirit']:[id],{[id]:lv,ru_spirit:7});''')
s=s.replace("other=make(foe);", "other=make(foe,mode==='hammer');")
s=s.replace("tracked.slice(0,mode==='dual'?8:7)","tracked")
s=s.replace("   const cast=af327Cast(0,lane,x,side);",'''   if(mode==='ember'){
    side.abil[1].cd=0;elapsed=9.2;
    if(!af327Cast(1,lane,.5,side))throw Error('ember cast failed');
    elapsed=9.41;af327TickSide(side,.04);elapsed=10;
    if(friend.buffDamage!==1.3)throw Error('native ember buff absent');
   }
   const cast=af327Cast(0,lane,x,side);''')
s=s.replace("crest=[];onset=[];aim=[];flight=wave=layer=0;enemyClock","crest=[];onset=[];aim=[];flight=wave=layer=orb=ember=0;enemyClock")
s=s.replace("if(i===2)af327Cast(0,(g.lane+1)%3,.5,g.other);", "if(g.mode==='hammer'&&i===2)af327Cast(0,(g.lane+1)%3,.5,g.other);")
s=s.replace("return {drawCalls,shots2,syntheticLost,now", "return {drawCalls,shots2,syntheticLost,orb,ember,buff:g.tracked.map(u=>[u.buffDamage||0,u._af327BuffUntil||0]),now")
s=s.replace("  const pre=await p.evaluate(()=>dotQA.setup('ally',1,7,'dual'));", "  const mode=process.env.MIX||'ember';\n  const pre=await p.evaluate(m=>dotQA.setup('ally',1,7,m),mode);")
s=s.replace("assert.equal(frame.aim.length,2);","assert.equal(frame.aim.length,1);")
a=s.index("  if(!kind){"); b=s.index("  assert.deepEqual(errors",a)
s=s[:a]+'''  if(!kind){assert.equal(frame.crest.length,1);assert.equal(frame.layer,1);assert.equal(frame.flight,0);assert.equal(frame.ember+frame.orb,0);}
  else {
   assert.equal(frame.layer,0);
   if(mode==='ember'){assert.equal(frame.ember,process.env.FIX==='1'?1:0);assert.equal(frame.flight,1);}
   if(mode==='hammer'){assert.equal(frame.orb,process.env.FIX==='1'?1:0);assert.equal(frame.flight,process.env.FIX==='1'?1:0);}
  }
'''+s[b:]
s=s.replace("assert.ok(after.at(-1).hp[0]<700&&after.at(-1).hp[7]<700);","if(mode==='hammer')assert.ok(after.some(r=>r.hp.some(h=>h<700)));")
s=s.replace('low,flight:frame.flight','low,mode,orb:frame.orb,ember:frame.ember,flight:frame.flight')
Path('mixed.cjs').write_text(s)
