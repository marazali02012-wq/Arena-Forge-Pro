from pathlib import Path
import hashlib,json,base64,sys
src,assets,out=map(Path,sys.argv[1:4]);b=src.read_bytes()
assert hashlib.sha256(b).hexdigest()=='7eb02a66c92a97dceec4106e40af5222ccb0e74e1ef596b022af70e50c7a43fd'
s=b.decode()
begin=s.index('const afBatch2DData=Object.freeze(')+len('const afBatch2DData=Object.freeze(')
end=s.index('),afLegacyBatchIds=',begin)
reg=json.loads(s[begin:end]);assert len(reg)==10
ids=set('af37_dovus_ustasi_ii af37_elit_kadin_savasci af37_golge_avcisi af37_iskelet_kalkanli af37_iskelet_savasci af37_lav_golemi af37_ork_savasci af37_orman_ruhu af37_samuray af37_tas_devi'.split())
assert {p.stem for p in assets.glob('*.webp')}==ids and not ids&reg.keys()
for id in sorted(ids):
 f=assets/(id+'.webp')
 m=json.loads(f.with_suffix('.json').read_text());l,t,w,h=m['crop']
 assert m['x']==128 and m['y']==170 and m['px']==128 and len(m['frames'])==17
 assert m['style'] in {'smash','slash','punch','thrust','bash','stab'}
 reg[id]=[m['style'],w,h,l-128,t-170,'data:image/webp;base64,'+base64.b64encode(f.read_bytes()).decode()]
s=s[:begin]+json.dumps(reg,separators=(',',':'))+s[end:]
out.write_bytes(s.encode());print(hashlib.sha256(out.read_bytes()).hexdigest())
