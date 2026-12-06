from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='7474d7a14db80c9194f91f65aa641f8357c30103d88cb5c38dc3fe74cabb7d10'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i(' function drawFrame(ctx, type, state, frame,',' const m38Keys='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('m29Key=null,m37Key=null) {','m29Key=null,m37Key=null,m38Key=null) {')
e("    m37Muzzle=-direction*v*Math.min(0,muzzleY*scale-upper);\n   }else","""    m37Muzzle=-direction*v*Math.min(0,muzzleY*scale-upper);
   }else if(Number.isFinite(m38Key)&&type==='afn_donuk_mizrakci'&&state==='attack'){
     const j=Math.min(41,Math.floor(m38Key)),t=m38Key-j,v=m38Keys[j]*(1-t)+m38Keys[Math.min(41,j+1)]*t;
     const src=bm||img,sc=bm?img._afBmCell:meta.cell,cut=Math.round(sc*.55),upper=size*cut/sc;
     const ox=col*sc,oy=row*sc;
     ctx.save();
     ctx.transform(1,0,v,1,-v*upper,0);
     ctx.drawImage(src,ox,oy,sc,cut,-size*.5,0,size,upper);
     ctx.restore();
     ctx.drawImage(src,ox,oy+cut,sc,sc-cut,-size*.5,upper,size,size-upper);
     m37Muzzle=-direction*v*Math.min(0,muzzleY*scale-upper);
   }else""")
i("   const sprite = drawFrame(ctx, type, useSpecial",'''   const m38Key=type==='afn_donuk_mizrakci'&&state==='attack'&&!hurtRecent?window.__afM38Pose?.(u,now):null;
''')
e('m24Key,m25Key,m29Key,m37Key);','m24Key,m25Key,m29Key,m37Key,m38Key);')
i('let afM01ArcBudget=0;', (H/'spear.js').read_text()+'\n')
i("  afM36Burns();", "  afM38Draw();\n")
e('function af285ResetBattleEffects(){','function af285ResetBattleEffects(){\n  afM38Contacts.length=0;')
e("""      if(valid(next,.37)&&af285Dir(u)*(next.x-origin())>0)
        af285Dmg(u,next,u.atk*.63,true,'#9ae6ff');""","""      if(valid(next,.37)&&af285Dir(u)*(next.x-origin())>0){
        const before=next.absorb||0;
        const d=af285Dmg(u,next,u.atk*.63,true,'#9ae6ff');
        if(d>0||(next.absorb||0)<before)afM38Record(u,next,c.lane);
      }""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
