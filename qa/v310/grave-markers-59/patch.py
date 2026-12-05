from pathlib import Path
import sys,json,hashlib,base64
p,q=map(Path,sys.argv[1:3]); old=p.read_bytes(); s=old.decode();edits=[]
assert hashlib.sha256(old).hexdigest()=='a4c26b9d5e3536d2600c4dbebc087d2dfa5ddb16beeeda9b8603f01a7b3bde21'
data=Path(__file__).with_name('markers.webp').read_bytes()
assert data[:4]==b'RIFF' and data[8:12]==b'WEBP' and len(data)<160000
rows=json.loads(Path(__file__).with_name('markers.json').read_text())
ids={r['id']:r['index'] for r in rows if '--pilot' not in sys.argv or r['id']=='af37_kilicli_asker'}
assert len(ids)==(1 if '--pilot' in sys.argv else 59)
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);edits.append((a,b))
edit('function drawFallenUnits(dt){',"""// Per-minion memorial: appearance only, anchored to the real last position.
const afGraveArt=new Image(),afGraveIndex=Object.freeze("""+json.dumps(ids,separators=(',',':'))+""");
afGraveArt.src='data:image/webp;base64,"""+base64.b64encode(data).decode()+"""';
function afGraveTile(u){
  if(!u||u.isBoss||u.isCommander||u.isBarrier||u.isSummon||u._afBattleGhost||
     !Object.prototype.hasOwnProperty.call(afGraveIndex,u.heroType))return null;
  return afGraveArt.complete&&afGraveArt.naturalWidth===576&&afGraveArt.naturalHeight===576?afGraveIndex[u.heroType]:null;
}
function afGraveDraw(f,y){
  const idx=f.graveTile, age=f.max-f.life;
  if(!(f.life>0))return;
  const px=f.ref?af320BodyPx(f.ref,f.lane):32;
  const size=Math.max(24,Math.min(41,px*.88)), x=laneX(f.x);
  const rise=Math.min(1,Math.max(0,age)/.14),lift=.86+.14*(1-(1-rise)**3);
  const a=ctx.globalAlpha;ctx.globalAlpha=a*Math.min(1,f.life/.19)*(.72+.28*rise);
  try{ctx.drawImage(afGraveArt,(idx%8)*72,Math.floor(idx/8)*72,72,72,x-size*.49,y-size*.885*lift,size,size*lift);}
  finally{ctx.globalAlpha=a;}
}
function drawFallenUnits(dt){""")
edit("  if(LOW_POWER_DEVICE&&playing&&window.__AFPOnlineContext?.active&&units.length>=16&&fallenUnits.length>12){\n    fallenUnits=fallenUnits.slice(-12);\n  }","""  if(LOW_POWER_DEVICE&&playing&&window.__AFPOnlineContext?.active&&units.length>=16){
    if(!fallenUnits.some(f=>f.graveTile!=null)){
      if(fallenUnits.length>12)fallenUnits=fallenUnits.slice(-12);
    }else{
      let n=0;fallenUnits=fallenUnits.filter((f,i,a)=>f.graveTile!=null||a.slice(i+1).filter(x=>x.graveTile==null).length<12);
    }
  }""".replace("      let n=0;fallenUnits=fallenUnits.filter((f,i,a)=>f.graveTile!=null||a.slice(i+1).filter(x=>x.graveTile==null).length<12);","      let n=0;for(let i=fallenUnits.length-1;i>=0;i--)if(fallenUnits[i].graveTile==null&&++n>12)fallenUnits.splice(i,1);"))
edit("    if(f.bossRig&&afp286DrawFallen(f,t,x,y))continue; /* v3.60.286 */",
"""    if(f.graveTile!=null){afGraveDraw(f,laneY(f.lane,laneX(f.x))+1);continue;}
    if(f.bossRig&&afp286DrawFallen(f,t,x,y))continue; /* v3.60.286 */""")
edit("if(fallenUnits.length<16&&!u.isBarrier){const afpColBoss=",
"""const graveWanted=afGraveTile(u),graveTile=graveWanted!=null&&fallenUnits.filter(f=>f.graveTile!=null).length<36?graveWanted:null;
      if((graveTile!=null||(graveWanted==null&&fallenUnits.filter(f=>f.graveTile==null).length<16))&&!u.isBarrier){const afpColBoss=""")
# Boss rigs, PvE special units and late fallback keep their original corpse route.
edit("bossRig:afp286Fb});}try{AFX.death(u);}catch(_){}", "bossRig:afp286Fb,graveTile});}try{if(graveWanted==null)AFX.death(u);}catch(_){}")
t=s
for a,b in reversed(edits):t=t.replace(b,a,1)
assert t.encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
