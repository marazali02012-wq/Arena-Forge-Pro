"""RC1.2 isolated M47 QA candidate, never writes HTML. Scope: actual heal attribution for vine flash."""
import hashlib,json,sys,mmap,runpy
from pathlib import Path
D=Path(__file__).resolve().parent
X=runpy.run_path(str(D/'extract-m47.py'))
helper="""const afM47HotOwner=new WeakMap(),afM47HotForeign=new WeakMap(),afM47Current=new WeakMap(),afM47Queue=new WeakMap();
function afM47Confirm(u,cast,gained,foreign){
 if(cast&&afM47Current.get(u)===cast&&gained-foreign>.4)u._af285VineCastFlashAt=elapsed;
}
function afM47Heal(u,n,by,cast,foreign=0){
 const start=af378Heals.length,h=af327HealUnit(u,n,by);
 if(!cast)return h;
 const q=af378Heals.length>start?af378Heals[start]:null;
 if(q&&q[0]===u&&q[1]===n&&q[2]===by)afM47Queue.set(q,{u,cast,foreign});
 else afM47Confirm(u,cast,h,foreign);
 return h;
}
function afM47Commit(q,h){
 const v=afM47Queue.get(q);
 if(v){afM47Queue.delete(q);afM47Confirm(v.u,v.cast,h,v.foreign);}
}
function afM47HotTick(u,dt){
 if(!((u.hotUntil||0)>elapsed&&u.hp>0))return;
 const prev=u._hotAcc||0,add=u.hot*dt,owner=afM47HotOwner.get(u),own=!!owner&&owner.until>elapsed;
 const foreign=(afM47HotForeign.get(u)??prev)+(own?0:add);
 u._hotAcc=prev+add;
 if(u._hotAcc>=2){
  const h=Math.floor(u._hotAcc);u._hotAcc-=h;
  afM47Heal(u,h,null,own?owner.cast:null,Math.min(foreign,h));
 }
 afM47HotForeign.set(u,Math.min(foreign,u._hotAcc));
}
"""
ed={
 'timed':[
 ('function af327Timed(u,vk,uk,val,dur,lowerIsStronger){',helper+'function af327Timed(u,vk,uk,val,dur,lowerIsStronger,m47Cast){'),
 (' if(stronger){u[vk]=val;u[uk]=elapsed+dur;return true;}',
 ''' if(stronger){u[vk]=val;u[uk]=elapsed+dur;
  if(vk==='hot'&&uk==='hotUntil'){
   if(m47Cast)afM47HotOwner.set(u,{cast:m47Cast,until:u[uk]});else afM47HotOwner.delete(u);
  }
  return true;}''')],
 'hot':[
 ('  if((u.hotUntil||0)>elapsed&&u.hp>0){u._hotAcc=(u._hotAcc||0)+u.hot*dt;if(u._hotAcc>=2){const h=Math.floor(u._hotAcc);u._hotAcc-=h;af327HealUnit(u,h,null);}}','  afM47HotTick(u,dt);')],
 'def':[
 ("    af327HealUnit(t,t.maxHp*.04,u);\n    af327Timed(t,'hot','hotUntil',t.maxHp*.16/3,3);",
 """    afM47Current.set(t,c);t._af285VineCastFlashAt=-9;
    afM47Heal(t,t.maxHp*.04,u,c);
    af327Timed(t,'hot','hotUntil',t.maxHp*.16/3,3,false,c);""")],
 'draw':[
 ("""    const healed=Number.isFinite(u._af285LastHp)&&u.hp>u._af285LastHp+.4;
    if(healed)u._af285HealFlash=elapsed;
    const flash=elapsed-(u._af285HealFlash||-9)<.32;
    frame=flash?8+Math.min(3,Math.floor((elapsed-u._af285HealFlash)/.08)):4+(Math.floor(elapsed*7+u.x*13)%4);
  }
  u._af285LastHp=u.hp;""",
 """    const flashAt=u._af285VineCastFlashAt??-9;
    const flash=elapsed>=flashAt&&elapsed-flashAt<.32;
    frame=flash?8+Math.min(3,Math.floor((elapsed-flashAt)/.08)):4+(Math.floor(elapsed*7+u.x*13)%4);
  }""")],
 'commit':[('afM51Commit(q,h);','afM51Commit(q,h);afM47Commit(q,h);')]
}
def main():
 with open(sys.argv[1],'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as x:
  assert X['sha'](x)==X['base']
  spans=X['extract'](x);fixed=spans.copy();sites=[]
  for kind,pairs in ed.items():
   i,j,orig=spans[kind];changed=orig
   for a,b in pairs:
    a=a.encode();b=b.encode();assert changed.count(a)==1
    changed=changed.replace(a,b,1)
   fresh=changed
   for a,b in reversed(pairs):
    a=a.encode();b=b.encode();assert fresh.count(b)==1
    fresh=fresh.replace(b,a,1)
   assert fresh==orig
   fixed[kind]=(i,j,changed)
   sites.append((i,j,orig,changed))
   if kind=='hot':
    j2=x.find(orig,j);assert j2>j and x.find(orig,j2+1)<0
    sites.append((j2,j2+len(orig),orig,changed))
  a,b=X['fixture'](spans),X['fixture'](fixed)
  assert len(a)==len(b)
  for old,new in zip(a,b,strict=True):
   assert {k:v for k,v in old.items() if k not in ('immediate','after')}=={k:v for k,v in new.items() if k not in ('immediate','after')}
   k=new['k'];expected=k in ('own-periodic','queued-periodic','mixed','poison')
   assert (8<=new['immediate']<=11)==(k!='blocked') and (8<=new['after']<=11)==expected,(old,new)
  V=runpy.run_path('/tmp/afp-m44-rc12/m44_rc12_delta.py')
  View=V['View'];s=View([memoryview(x)]);chunks=[];inv=[];cur=p=0;proof=[]
  for i,j,old,replacement in sorted(sites):
   assert i>=cur and s.read(i,j)==old
   pieces=list(s.segments(cur,i));chunks.extend([*pieces,replacement]);inv.extend([*(q[:] for q in pieces),old])
   p+=i-cur
   proof.append({'source_offset':i,'source_span':j-i,'source_sha':X['sha'](old),'target_offset':p,'target_span':len(replacement),'target_sha':X['sha'](replacement)})
   p+=len(replacement);cur=j
  pieces=list(s.segments(cur,s.size));chunks.extend(pieces);inv.extend(q[:] for q in pieces)
  t=View(chunks);u=View(inv);assert u.digest()==s.digest() and u.size==s.size
  print(json.dumps(dict(source=s.digest(),candidate=t.digest(),bytes=t.size,virtual_inverse=True,placements=proof,rows=len(a),all_mechanics_equal=True,stock_first=a[:len(a)//6],candidate_first=b[:len(b)//6]),indent=2))
  for z in (t,u,s):V['closeview'](z)
if __name__=='__main__':main()
