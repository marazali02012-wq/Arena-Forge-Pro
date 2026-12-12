from pathlib import Path
import hashlib,json,base64,sys
D=Path(__file__).resolve().parent
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
def sha(b):return hashlib.sha256(b).hexdigest()
def build(raw,atlas,manifest):
 assert sha(raw)==BASE and sha(atlas)==manifest['atlas_sha256'] and sha(atlas)=='ed52abf088a31b5ad4af873169c5276937e2099157bf06637bd4a61f368f0bf3' and sha((D/'manifest.json').read_bytes())=='c3f2e7b9f687a5693db15e81e5f9264dfefc3cbe6788f62708e60045b2f5e613'
 s=raw.decode(); edits=[]
 def replace(a,b):
  nonlocal s
  assert s.count(a)==1,a[:100];s=s.replace(a,b,1);edits.append((a,b))
 js=(D/'draw.js').read_text().replace('__ATLAS__',json.dumps('data:image/webp;base64,'+base64.b64encode(atlas).decode())).replace('__BOXES__',json.dumps([x['bbox'] for x in manifest['frames']]))
 a='function afpDrawAtlasUnit(u,R,C,x,y,px,k2){';replace(a,js+'\n'+a)
 a='  const custom=window.AFNewMinions.has(u.heroType);';replace(a,"  if(u.heroType==='af37_iskelet_savasci'&&afA13Draw(u,R,C,x,y,px,k2))return;\n"+a)
 for a,amount in [("af264CombatEvent('damaged',target,u,dealt,'hit');",'dealt'),('try{af334NoteSiege(af327E,u.lane,beforeTower-enemyHP[u.lane]);','beforeTower-enemyHP[u.lane]'),('try{af334NoteSiege(af327S,u.lane,af327real);','af327real')]:replace(a,"if(u.heroType==='af37_iskelet_savasci'&&(%s)>0)u._afA13ContactAt=elapsed;"%amount+a)
 marker='const afBatch2DData=Object.freeze(';start=s.index(marker)+len(marker);obj,n=json.JSONDecoder().raw_decode(s[start:]);before=s[start:start+n];assert before==json.dumps(obj,separators=(',',':'),ensure_ascii=False)
 old=obj['af37_iskelet_savasci'];assert len(old[-1])>0;assert s.count(marker+before)==1
 rev=s
 for a,b in reversed(edits):assert rev.count(b)==1;rev=rev.replace(b,a,1)
 assert rev.encode()==raw
 out=s.encode();return out,{'base':BASE,'output':sha(out),'before_bytes':len(raw),'after_bytes':len(out),'delta':len(out)-len(raw),'retained_batch_uri_bytes':len(old[-1]),'retained_batch_sha256':sha(before.encode()),'new_atlas_bytes':len(atlas),'rollback_exact':True}
if __name__=='__main__':
 src,atlas,manifest,out=map(Path,sys.argv[1:]);data,r=build(src.read_bytes(),atlas.read_bytes(),json.loads(manifest.read_text()));
 with out.open('xb') as f:f.write(data)
 (D/'build-report.json').write_text(json.dumps(r,indent=2));print(r)
