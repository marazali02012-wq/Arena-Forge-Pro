"""Reversible, byte-exact V317 delta. No gameplay, reward or server changes."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3])
base=src.read_bytes()
assert hashlib.sha256(base).hexdigest()=='88b03a5daf2b6c41b0e3866c5d7eddec6d01b0ee53d4b7438b966122d81a7008'
key="function af327Text(u,txt,color){\n  if(af317QuietMinion(u))return;"
impl=r"""// Only confirmed minion HP loss. Never replicate status text or mutate the battle.
function af317MinionDamage(u,x,y,txt,color){
  if(!/^-[1-9]\d{0,5}(?:\.\d{1,3})?$/.test(txt))return;
  addCombatText(x,y,txt,color);
  const c=window.__AFPOnlineContext;
  if(!c?.active||!c.authority||!Number.isInteger(u.lane)||u.lane<0||u.lane>2||
     !Number.isFinite(u.x)||u.x<0||u.x>1)return;
  const offset=y-laneY(u.lane,laneX(u.x));
  if(!Number.isFinite(offset)||offset< -160||offset>0)return;
  const q=c.af317DamageNumbers||(c.af317DamageNumbers=[]);
  const id=c.af317DamageSeq=(c.af317DamageSeq||0)+1;
  q.push({id,txt,x:u.x,lane:u.lane,offset,t:elapsed,color:/^#[0-9a-f]{6}$/i.test(color)?color:'#ffb35a'});
  if(q.length>36)q.shift();
}
function af317PresentMinionDamage(c,events,at){
  if(!Array.isArray(events)||!Number.isFinite(at))return;
  let last=c.af317LastDamageNumber||0;
  for(const v of events.slice(-36)){
    if(!v||!Number.isSafeInteger(v.id)||v.id<=last||v.id>100000000||
       !Number.isFinite(v.t)||v.t>at||at-v.t>=.68||
       typeof v.txt!=='string'||!/^-[1-9]\d{0,5}(?:\.\d{1,3})?$/.test(v.txt)||
       !Number.isInteger(v.lane)||v.lane<0||v.lane>2||
       !Number.isFinite(v.x)||v.x<0||v.x>1||
       !Number.isFinite(v.offset)||v.offset< -160||v.offset>0)continue;
    const x=laneX(1-v.x);
    last=v.id;
    c.af317LastDamageNumber=last;
    addCombatText(x,laneY(v.lane,x)+v.offset,v.txt,
      typeof v.color==='string'&&/^#[0-9a-f]{6}$/i.test(v.color)?v.color:'#ffb35a');
  }
}
function af327Text(u,txt,color){
  if(af317QuietMinion(u)){
    const x=laneX(u.x);
    return af317MinionDamage(u,x,laneY(u.lane,x)-48,txt,color);
  }"""
melee="if(dealt>0&&!af317QuietMinion(target))addCombatText(x,y-20,'-'+dealt,ally?'#ffe08b':'#ffaaa0');"
snapshot="af285Fx:af285NetFx(),graves:"
changes=[
(key,impl),
(melee,"""if(dealt>0){
    const color=ally?'#ffe08b':'#ffaaa0';
    if(af317QuietMinion(target))af317MinionDamage(target,x,y-20,'-'+dealt,color);
    else addCombatText(x,y-20,'-'+dealt,color);
  }"""),
(snapshot,"af285Fx:af285NetFx(),minionDamage:(octx?.af317DamageNumbers||[]).filter(v=>elapsed-v.t<.68),graves:"),
("    units=mirrored;","    units=mirrored;\n    af317PresentMinionDamage(ctx,snapshot.minionDamage,Math.max(elapsed,Number(snapshot.elapsed)||0));"),
]
out=base
for a,b in changes:
    assert out.count(a.encode())==1,a
    out=out.replace(a.encode(),b.encode(),1)
rev=out
for a,b in reversed(changes):
    assert rev.count(b.encode())==1,b
    rev=rev.replace(b.encode(),a.encode(),1)
assert rev==base
dst.write_bytes(out)
print(hashlib.sha256(out).hexdigest())
