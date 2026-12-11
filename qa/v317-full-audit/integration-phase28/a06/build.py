from pathlib import Path
import hashlib,json,base64,sys
D=Path(__file__).resolve().parent
BASE='f32027e3647bfcc5d1e1d6d51dc80047743053ac542cc3c12a7b2820908850f9'
def sha(b):return hashlib.sha256(b).hexdigest()
def build(source,atlas,manifest,output):
 raw=source.read_bytes();assert sha(raw)==BASE
 m=json.loads(manifest.read_text());img=atlas.read_bytes();assert sha(img)==m['atlas_sha256']
 js=(D/'draw.js').read_text().replace('__ATLAS__',json.dumps('data:image/png;base64,'+base64.b64encode(img).decode())).replace('__BOUNDS__',json.dumps([x['bbox'] for x in m['frames']]))
 a='function afpDrawAtlasUnit(u,R,C,x,y,px,k2){';h='  const custom=window.AFNewMinions.has(u.heroType);'
 edits=[(a,js+'\n'+a),(h,"  if(u.heroType==='af37_ates_elementali'&&afA06Draw(u,R,C,x,y,px,k2))return;\n"+h)]
 for a,amount in [("af264CombatEvent('damaged',target,u,dealt,'hit');",'dealt'),('try{af334NoteSiege(af327E,u.lane,beforeTower-enemyHP[u.lane]);','beforeTower-enemyHP[u.lane]'),('try{af334NoteSiege(af327S,u.lane,af327real);','af327real')]:edits.append((a,"if(u.heroType==='af37_ates_elementali'&&(%s)>0)u._afA06ContactAt=elapsed;"%amount+a))
 s=raw.decode()
 for a,b in edits:assert s.count(a)==1,a;s=s.replace(a,b,1)
 rev=s
 for a,b in reversed(edits):assert rev.count(b)==1;rev=rev.replace(b,a,1)
 assert rev.encode()==raw
 with output.open('xb') as f:f.write(s.encode())
 print('source',sha(raw),'output',sha(s.encode()),'rollback exact')
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
