from pathlib import Path
import sys,hashlib,json
b=Path(sys.argv[1]).read_bytes();sha=lambda x:hashlib.sha256(x).hexdigest()
assert sha(b)=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
parts=[
(b'AF285_DEFS.afn_mantar_davulcusu={',b'const afM56TempoReceipt=new WeakSet();\nAF285_DEFS.afn_mantar_davulcusu={'),
(b"""      af327Timed(t,'_af267Tempo','_af267TempoUntil',.73,2.7,true);
      af285Emit('ability_burst',u,{lane:origin.lane,x0:t.x,life:.57,a:4,b:.65});""",
 b"""      const prev=t._af267Tempo,until=t._af267TempoUntil||0;
      af327Timed(t,'_af267Tempo','_af267TempoUntil',.73,2.7,true);
      if(t._af267Tempo!==prev||(t._af267TempoUntil||0)!==until)afM56TempoReceipt.add(c);
      af285Emit('ability_burst',u,{lane:origin.lane,x0:t.x,life:.57,a:4,b:.65});"""),
(b"    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'&&!afA10ClockFieldReceipt.has(c))continue;",
 b"""    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'&&!afA10ClockFieldReceipt.has(c))continue;
    if(u.heroType==='afn_mantar_davulcusu'&&e.s===34&&when==='impact'&&!afM56TempoReceipt.has(c))continue;""")]
def apply(v,ps):
 for a,z in ps:
  assert v.count(a)==1
  v=v.replace(a,z,1)
 return v
q=apply(b,parts);assert apply(q,[(z,a) for a,z in reversed(parts)])==b
if len(sys.argv)==3:sys.stdout.buffer.write(apply(Path(sys.argv[2]).read_bytes(),parts))
else:print(json.dumps({'baseline':sha(b),'candidate':sha(q),'delta':len(q)-len(b),'exact_reverse':True}))
