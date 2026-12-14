"""Rebase Dot 2001af12 peer release receipt on isolated 56-minion V328.
The common candidate already rebases all release draw anchors; keep its renderer.
"""
import hashlib,os,re,subprocess,sys
from pathlib import Path
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='a4d3fb835237d311c18c8217315b94c4d9094bcd0feb4baf375b230c0972ee1c'
EDITS=[
 (b'    const mirrored=[];\n    for(const raw of snapshot.units.slice(0,60)){',b'    const mirrored=[],a13Released=new Set();\n    for(const raw of snapshot.units.slice(0,60)){'),
 (b"      const u=old&&old.heroType===String(raw.type||'')?old:{};\n      const x=1-clamp",b"      const u=old&&old.heroType===String(raw.type||'')?old:{};\n      if(u===old&&u.heroType==='af37_iskelet_savasci'&&u.hp>0&&u._afp177CaptiveBy&&u._afp177CaptiveBy._afp177Held===u&&Number(raw.hp)>0&&clamp(raw.af291Captor,0,100000000,0)===0&&clamp(raw._afp177CaptiveUntil,0,3600,0)===0)a13Released.add(u);\n      const x=1-clamp"),
 (b'      }else {u.af291Captor=0;u._afp177CaptiveUntil=0;}\n    }\n    units=mirrored;',b'      }else {u.af291Captor=0;u._afp177CaptiveUntil=0;if(a13Released.has(u))afA13ReleaseGait.set(u,{x:u.x,lane:u.lane,peer:true});}\n    }\n    units=mirrored;')]
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b,1)
 return s
if __name__=='__main__':
 s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE
 assert b'st.fl3X=x-(st.lane===u.lane?laneX(u.x)-laneX(st.x):0);\n  st.walkAt=null;st.restoreWalkTime=null;st.drawAt=null;' in s
 out=apply(s,EDITS);assert apply(out,[(b,a) for a,b in EDITS[::-1]])==s
 pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==[33]
 subprocess.run(['node','--check'],input=b[33][1],check=True)
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
 print(sha(out),len(out),changed,'reverse PASS')
