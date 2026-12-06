from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='812b8e4e01922aad14fa1a4d739a4aefdf5a986a25cfc8c4822b27b8f25e1f52'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M50_BREATH='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'song.js').read_text()+'\n')
i('  afM49RootDraw();','  afM50Draw();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM50Tempo=new WeakMap();afM50Slow=new WeakMap();afM50Flights=new WeakMap();\n")
e("""  onCast(u,c){c.data.launchX=u.x;af285Bolt(u,c,this.cast,0,.23);},
  impact(u,c){
    const origin=u.lane===c.lane?u:{team:u.team,lane:c.lane,x:c.data.launchX};
    for(const v of af285Allies(origin,.16).slice(0,4))af327Timed(v,'_af267Tempo','_af267TempoUntil',.78,2.4,true);
    for(const t of af285Front(origin,.20).slice(0,4))af264Slow(t,1.5,2.6,'_af285ArrowSlow');""","""  onCast(u,c){c.data.launchX=u.x;af285Bolt(u,c,this.cast,0,.23);afM50Flights.set(u,{uid:u.uid,team:u.team,lane:u.lane,x0:u.x,x1:c.x,t0:elapsed,life:this.cast});},
  impact(u,c){
    const origin=u.lane===c.lane?u:{team:u.team,lane:c.lane,x:c.data.launchX};
    for(const v of af285Allies(origin,.16).slice(0,4)){
      const prev=v._af267TempoUntil||0;
      if(af327Timed(v,'_af267Tempo','_af267TempoUntil',.78,2.4,true))afM50WaveMark(v,prev,false);
    }
    for(const t of af285Front(origin,.20).slice(0,4)){
      const prev=t.slowUntil||0;
      if(af264Slow(t,1.5,2.6,'_af285ArrowSlow'))afM50WaveMark(t,prev,true);
    }""")
e("const labelX=(f.card===afM49Kind","const labelX=(f.card===afM50Kind||f.card===afM49Kind")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
