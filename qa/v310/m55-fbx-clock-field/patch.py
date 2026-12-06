from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='c6705f6d34b6378b2cdee815bb16d8ba71eb5530712f62c0e6e4a141f2470151'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M55_INTERACT='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'clock.js').read_text()+'\n')
i('  afM54Fly();','  afM55Draw();\n')
e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM55Winds=new WeakMap();afM55Marks=new WeakMap();\n")
e("  onCast(u,c){c.data.launchX=u.x;af285Bolt(u,c,this.cast,3,.56);},","  onCast(u,c){c.data.launchX=u.x;af285Bolt(u,c,this.cast,3,.56);afM55Begin(u,this.cast);},")
e("""      if(!t.isBoss&&!field.seen.has(t)){
        field.seen.add(t);
        if(af285Stun(field.source,t,.52))af291Effect(field.source,t,3);
      }
      t.slowUntil=Math.max(t.slowUntil||0,elapsed+span);
      af327Timed(t,'tslow','tslowUntil',t.isBoss?1.15:1.55,span);""","""      let confirmed=false;
      if(!t.isBoss&&!field.seen.has(t)){
        field.seen.add(t);
        if(af285Stun(field.source,t,.52)){confirmed=true;af291Effect(field.source,t,3);}
      }
      t.slowUntil=Math.max(t.slowUntil||0,elapsed+span);
      af327Timed(t,'tslow','tslowUntil',t.isBoss?1.15:1.55,span);
      afM55Mark(t,span,confirmed);""")
e("""  ctx.restore();
};
AF285_DEFS.afn_kirik_saat_efendisi={""","""  ctx.restore();
  afM55Dial(f,p,at.x,at.y,r);
};
AF285_DEFS.afn_kirik_saat_efendisi={""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
