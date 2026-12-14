from pathlib import Path
import hashlib,os,sys,re,subprocess,json
sha=lambda s:hashlib.sha256(s).hexdigest()
BASE='e4845a0336570e7fa6b016edb9abb7170940e82a0b997bbd18bdb8aa35442b31'
DOT='6b0f20f8de036a2d315c0d6d573523692aaa07aedbc1ef0333697c53e0311099'
DOTNEXT='0df03858d3a09a4588f03abbf60babb7f9bcc110c520f17bc9459a55a75215a7'
COMMONNEXT='86885436d9c1a619c8a9c46d63284b6db12c6689f04bb098eff65f75841bba0f'
a=b'function afA13Draw(u,R,C,x,y,px,k2){'
b=b' let st=afA13State.get(u);if(!st){st={x:u.x,lane:u.lane,hp:u.hp,gait:0,hurt:-Infinity};afA13State.set(u,st);}'
c=b"    held.x=Math.max(.035,Math.min(.965,eater.x+(held.team==='ally' ? -.042 : .042)));"
d=b"    af327Timed(t,'hot','hotUntil',t.maxHp*.16/3,3,false,c);"
base_edits=[(a,b'const afA13ReleaseGait=new WeakMap();\n'+a),(c,c+b"\n    if(held.heroType==='af37_iskelet_savasci')afA13ReleaseGait.set(held,{x:held.x,lane:held.lane});"),(d,b"    const rate=t.maxHp*.16/3,prior=t.hotUntil,owner=afM47HotOwner.get(t);\n    const overlap=prior>elapsed&&owner?.until===prior&&t.hot===rate;\n    af327Timed(t,'hot','hotUntil',rate,3,false,c);\n    if(overlap)afM47HotOwner.set(t,{cast:c,until:t.hotUntil});")]
dot=(b,b+b'\n const releaseGait=afA13ReleaseGait.get(u);if(releaseGait){afA13ReleaseGait.delete(u);st.x=releaseGait.x;st.lane=releaseGait.lane;}')
common=(b,b+b'''\n const releaseGait=afA13ReleaseGait.get(u);
 if(releaseGait){
  afA13ReleaseGait.delete(u);st.x=releaseGait.x;st.lane=releaseGait.lane;
  // Release is a world teleport, not a step. Preserve only displacement since release.
  st.fl3X=x-(st.lane===u.lane?laneX(u.x)-laneX(st.x):0);
  st.walkAt=null;st.restoreWalkTime=null;st.drawAt=null;
 }''')
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b,1)
 return s
for idx,(src,dst) in enumerate(zip(sys.argv[1:3],sys.argv[3:5])):
 s=Path(src).read_bytes();assert sha(s)==[DOT,BASE][idx];ops=base_edits+[dot if idx==0 else common];out=apply(s,ops);assert apply(out,[(b,a) for a,b in ops[::-1]])==s
 assert sha(out)==[DOTNEXT,COMMONNEXT][idx],sha(out)
 pat=rb'<script\b[^>]*>(.*?)</script\s*>'
 a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==[33]
 subprocess.run(['node','--check'],input=b[33][1],check=True)
 with os.fdopen(os.open(dst,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(dst).read_bytes())==sha(out)
 print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),changed=changed,anchors=len(ops),reverse=True)))
