from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='d708e4ce52391a949e084f8c02e1049e9d2760647a758d1862c75d8904f0766b'
s=src.decode()
def once(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b)
once("const afG06FrozenArrowVisual=new WeakMap();","const afG06FrozenArrowVisual=new WeakMap(),afG06MirroredArrows=new WeakMap();")
once("const f=af285Emit('scout_arrow',u,{x1:c.x,life:this.cast});afG06FrozenArrowVisual", "const f=af285Emit('scout_arrow',u,{x1:c.x,life:this.cast,a:u.uid||0,b:c.t?.uid||0});afG06FrozenArrowVisual")
once("""  const visual=afG06FrozenArrowVisual.get(f);
  if(!visual||f.card!=='af37_orman_okcu')return old(f,p);
  const {u,c}=visual,v=u._vis,t=c.t;""","""  if(f.card!=='af37_orman_okcu')return old(f,p);
  let visual=afG06FrozenArrowVisual.get(f);
  const net=window.__AFPOnlineContext;
  if(!visual&&net?.active&&!net.authority){
    if(!Number.isSafeInteger(f.a)||f.a<1||!Number.isSafeInteger(f.b)||f.b<1)return;
    let arrows=afG06MirroredArrows.get(net);
    if(!arrows)afG06MirroredArrows.set(net,arrows=new Map());
    const key=f.id+':'+f.t0+':'+f.a;
    visual=arrows.get(key);
    if(!visual){
      const u=af285Unit(f.a,f.team);
      if(!u||u.heroType!==f.card||u.lane!==f.lane)return;
      visual={u,c:{},mirrored:true};
      if(arrows.size>=32)arrows.delete(arrows.keys().next().value);
      arrows.set(key,visual);
    }
    visual.c.t=af285Unit(f.b,f.team==='ally'?'enemy':'ally');
  }
  if(!visual)return old(f,p);
  const {u,c}=visual,v=u._vis,t=c.t;""")
Path(sys.argv[2]).write_bytes(s.encode())
