"""Offline exact-file proof. Compares ordinary gameplay boundaries without running them."""
from pathlib import Path
from contextlib import ExitStack
import hashlib,json,mmap,re,stat,subprocess,sys
base,candidate=map(Path,sys.argv[1:])
here=Path(__file__).parent
sha=lambda b:hashlib.sha256(b).hexdigest()
hosts={
 'cast_spend':('function af332CastOriginX(team)','/* ---------------- etki çözümü'),
 'combat_damage':('function af327DealDamage(tgt,amount,o){','function af264HealAmount'),
 'mode_authority':('function af267CanSim(){','function af267Friends'),
 'm49_confirmation':('function afM49Confirm(','function afM49'),
 'm41_marker_packet':('function afp298Emit(u, c, when) {','/* Lav Golemi:'),
 'game_save':('function saveProfile(','function loadProfile(')
}
# Choose observed boundaries; don't synthesize absent functions.
def blocks(v):
 out={}
 for name,(a,b) in hosts.items():
  aa=a.encode();bb=b.encode()
  i=v.find(aa)
  if i<0:continue
  j=v.find(bb,i+len(aa))
  if j>i:out[name]=sha(v[i:j])
 return out
with ExitStack() as st:
 a,b=[st.enter_context(mmap.mmap(st.enter_context(z.open('rb')).fileno(),0,access=mmap.ACCESS_READ)) for z in (base,candidate)]
 pa,pb=sha(a),sha(b)
 assert pa=='54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8'
 assert pb=='aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd'
 assert stat.S_IMODE(candidate.stat().st_mode)==0o600
 m=json.loads((here/'hud-manifest.json').read_text())
 edits=[(e['old'].encode(),e['new'].encode()) for e in m['changes']]
 edits.append(tuple(x.encode() for x in json.loads((here/'drag-edit.json').read_text())))
 located=sorted((a.find(x),x,y) for x,y in edits)
 assert len(located)==3
 offset=0
 old_at=new_at=0
 for i,x,y in located:
  assert i>=old_at and a.find(x,i+1)<0
  j=i+offset
  assert a[old_at:i]==b[new_at:j] and b[j:j+len(y)]==y
  old_at=i+len(x);new_at=j+len(y);offset+=len(y)-len(x)
 assert a[old_at:]==b[new_at:] and len(b)-len(a)==offset
 out=blocks(a);assert out==blocks(b) and {'cast_spend','combat_damage','mode_authority','m49_confirmation','m41_marker_packet'}<=set(out)
 scripts=[m[1] for m in re.finditer(rb'<script\b[^>]*>(.*?)</script\s*>',b,re.I|re.S) if any(y in m[1] for _,y in edits)]
 assert len(scripts)==1
 subprocess.run(['node','--check'],input=scripts[0],check=True)
 print(json.dumps({'base':pa,'candidate':pb,'bytes':len(b),'delta':offset,'layout_mode':'0600','matchedAnchors':3,'otherBytesExact':True,'invariants':out,'inline':sha(scripts[0])}))
