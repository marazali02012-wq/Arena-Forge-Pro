from pathlib import Path
import hashlib,sys,json
a,b=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=a.read_bytes();s=raw.decode()
assert hashlib.sha256(raw).hexdigest()=='4fea9957e9e315357b0ff9ec31e3831a05c69c1a69534a6f89b634536a2c0148'
ed=[]
def rep(x,y):
 global s
 assert s.count(x)==1,(s.count(x),x[:140])
 s=s.replace(x,y,1);ed.append((x,y))
def add(x,pre):rep(x,pre+x)
add(' function drawFrame(ctx, type, state, frame, x, y, px, team, alpha, invalid = false,',
 ' const m22BraceKeys='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
rep('m06Cell=-1, m07Cell=-1, m08Cell=-1) {','m06Cell=-1, m07Cell=-1, m08Cell=-1, m22Key=null) {')
add('   const bm = img.naturalWidth >= 1000 ? hdUse(img, type) : null;','''   if(Number.isFinite(m22Key)&&type==='afn_ayaz_kalkanlisi'&&state==='attack'){
     const i=Math.floor(m22Key),f=m22Key-i,A=m22BraceKeys[i],B=m22BraceKeys[Math.min(37,i+1)];
     const blend=k=>A[k]+(B[k]-A[k])*f;
     const base=feet*scale,lean=blend(0);
     ctx.translate(0,base);ctx.transform(1,0,-lean,1-blend(1),0,0);ctx.translate(0,-base);
   }
''')
rep("   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir,m04Cell,m05Cell,m06Cell,m07Cell,m08Cell);",
'''   const m22Key=type==='afn_ayaz_kalkanlisi'&&state==='attack'&&!hurtRecent?window.__afM22Brace?.(u,now):null;
   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir,m04Cell,m05Cell,m06Cell,m07Cell,m08Cell,m22Key);''')
add('let afM01ArcBudget=0;', (H/'shatter.js').read_text()+'\n')
add("      if(f.card===afM21Kind&&f.k==='gold_burst'&&afM21Filament(f,p))continue;",
 "      if(f.card===afM22Kind&&f.k==='lib'&&afM22Shatter(f,p))continue;\n")
rep("const labelX=f.card===afM21Kind?","const labelX=f.card===afM22Kind?afM17CaptionX(pos,half,f.team):f.card===afM21Kind?")
rep("    af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);",
 "    const f=af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);if(f)afM22Breaks.set(f,{px:af285Pos(u).px});")
z=s
for x,y in reversed(ed):z=z.replace(y,x,1)
assert z.encode()==raw
b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
