from pathlib import Path
import hashlib,base64,json,sys
D=Path(__file__).resolve().parent
BASE='3a0e1b150a166fd39b2d395ad2244480c2a2ff431bc8a94b723c862875e5ed6c'
def sha(b):return hashlib.sha256(b).hexdigest()
def build(source,atlas,manifest,output):
 raw=source.read_bytes();assert sha(raw)==BASE,'wrong A09 source'
 m=json.loads(manifest.read_text());img=atlas.read_bytes();assert sha(img)==m['atlas_sha256']
 js=(D/'draw.js').read_text().replace('__ATLAS__',json.dumps('data:image/png;base64,'+base64.b64encode(img).decode())).replace('__BOXES__',json.dumps([x['bbox'] for x in m['frames']]))
 anchor="   if (type === 'afn_kok_titani' && !u._afBattleGhost)"
 edits=[('let afA02Image;',js+'\nlet afA02Image;'),('   if(battle)afBulkAtlasGet(type);',"   if(battle&&type==='afn_kirik_saat_efendisi')afA10SpritePreload();\n   if(battle)afBulkAtlasGet(type);"),(anchor,"   if(type==='afn_kirik_saat_efendisi'){const sp=afA10SpriteDraw(u,ctx,st,now,x,y,px,facing,alpha,moving,realWind,recovery);if(sp)return sp;}\n"+anchor)]
 a="function af323Launch(u,target,damage,tower){"
 edits.append((a,a+"\n  if(u.heroType==='afn_kirik_saat_efendisi')u._afA10LaunchAt=elapsed;"))
 a='afA10ClockFieldReceipt.add(c);'
 edits.append((a,a+'\n    u._afA10FieldCast=c;'))
 s=raw.decode()
 for a,b in edits:assert s.count(a)==1,a;s=s.replace(a,b,1)
 rev=s
 for a,b in reversed(edits):assert rev.count(b)==1,a;rev=rev.replace(b,a,1)
 assert rev.encode()==raw,'rollback mismatch'
 with output.open('xb') as f:f.write(s.encode())
 print('source',sha(raw),'candidate',sha(s.encode()),'rollback exact')
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
