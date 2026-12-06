from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);R=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='01d9860a6c69a4b4ab23c16e1a3dab69f929518641d9ac2b81188d81f6f3db65'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:180]);s=s.replace(a,b);ed.append((a,b))
def i(a,b):e(a,b+a)
i('let afM01ArcBudget=0;','const M49_WRISTS='+json.dumps(json.loads((R/'keys.json').read_text()),separators=(',',':'))+';\n'+(R/'chain.js').read_text()+'\n')
e("const labelX=(f.card===afM47Kind","const labelX=(f.card===afM49Kind||f.card===afM47Kind")

e("function af285ResetBattleEffects(){\n","function af285ResetBattleEffects(){\n  afM49Roots=new WeakMap();\n")
e("  onCast(u,c){af285Emit('chain_hop',u,{x0:u.x,x1:c.x,life:.42});},",
  "  onCast(u,c){afM49Cue(u,c,u.x,c.x,u.lane,0);},")
e("const strike=(v,i,from)=>{","const strike=(v,i,from,cue)=>{")
e("""      af285Dmg(u,v,u.atk*def.hops[i],false,'#bfe3ff');
      if(!rooted&&v.hp>0&&!v.isBarrier){rooted=!!af264Root(v,.6);if(rooted)af285LibEmit(u,'fx_storm_bind',v.x,v.lane,.62,3,11,1.5);}""","""      const damage=af285Dmg(u,v,u.atk*def.hops[i],false,'#bfe3ff');
      let root=false;
      if(!rooted&&v.hp>0&&!v.isBarrier){rooted=root=!!af264Root(v,.6);if(root){afM49Roots.set(v,{end:v._af264RootUntil});af285LibEmit(u,'fx_storm_bind',v.x,v.lane,.62,3,11,1.5);}}
      afM49Confirm(cue,v,damage,root);""")
e("      af285Emit('chain_hop',u,{x0:v.x,x1:next.x,lane:v.lane,life:.42});","      const cueNext=afM49Cue(u,c,v.x,next.x,v.lane,i+1);")
e("strike(next,i+1,v);","strike(next,i+1,v,cueNext);")
e("    strike(t,0,u);","    strike(t,0,u,afM49Opening.get(u));")
# Original charge atlas remains; sampled hand position supplies the small crystal only.
e("  // ellerin arasında titreşen küçük kıvılcımlar\n  const cx=pos.x+af285Dir(u)*pos.px*.12,cy=pos.y-pos.top*.62;","  // Keep the strong original atlas and add the sampled wrist core.\n  afM49Charge(u,p);\n  const cx=pos.x+af285Dir(u)*pos.px*.12,cy=pos.y-pos.top*.62;")
e("AF285_VFX.chain_hop=function(f,p){\n","AF285_VFX.chain_hop=function(f,p){\n  if(f.card===afM49Kind&&afM49Travel(f,p))return;\n")
e("\n}\n\n/* ---- ortak \u00e7izim par\u00e7alar\u0131 ---- */\nfunction af285Text(x,y,txt,f","\n  afM49RootDraw();\n}\n\n/* ---- ortak \u00e7izim par\u00e7alar\u0131 ---- */\nfunction af285Text(x,y,txt,f")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
