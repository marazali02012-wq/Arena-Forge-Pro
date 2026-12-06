from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='82155934c7c613b7b8ed94b529a06c62383ebadbbde2035f8e2561a68306590c'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M56_WORK='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'drum.js').read_text()+'\n')
i('  afM47Draw();','  afM56Draw();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM56Hands=new WeakMap();afM56Spore=new WeakMap();\n")
x=s.index("AF285_DEFS.afn_mantar_davulcusu=");z=s.index("\n};",x);body=s[x:z]
a="onWind(u,c){c.data.launchX=u.x;af285Effect(u,'ability_burst',u.x,this.wind,5,.78);},"
b="onWind(u,c){c.data.launchX=u.x;af285Effect(u,'ability_burst',u.x,this.wind,5,.78);afM56Begin(u,this.wind,this.cast);},"
c="      af327Timed(t,'_af267Tempo','_af267TempoUntil',.73,2.7,true);"
d="      const prev=t._af267TempoUntil||0,prior=t._af267Tempo;\n      if(af327Timed(t,'_af267Tempo','_af267TempoUntil',.73,2.7,true))afM56Touch(t,prior===.73?prev:0);"
assert body.count(a)==body.count(c)==1
e(body,body.replace(a,b,1).replace(c,d,1))
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
