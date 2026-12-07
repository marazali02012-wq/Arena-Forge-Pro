from pathlib import Path
import hashlib,json,base64,sys
src,assets,out=map(Path,sys.argv[1:4]);b=src.read_bytes()
assert hashlib.sha256(b).hexdigest()=='9e8ddd4757a53a1c66e42c14cad7ed4bcddf41f7b8031da167d6c4cac60483db'
s=b.decode()
begin=s.index('const afBatch2DData=Object.freeze(')+len('const afBatch2DData=Object.freeze(')
end=s.index('),afLegacyBatchIds=',begin)
reg=json.loads(s[begin:end]);assert len(reg)==32
ids=set('af37_muhendis_nisanci af37_savas_muhendisi'.split())
assert {p.stem for p in assets.glob('*.webp')}==ids and not ids&reg.keys()
for id in sorted(ids):
 f=assets/(id+'.webp')
 m=json.loads(f.with_suffix('.json').read_text());l,t,w,h=m['crop']
 assert m['x']==128 and m['y']==170 and m['px']==128 and len(m['frames'])==17
 assert m['effectiveStyle']=='cast' and m['style'] in ('bow','cast') and all(len(f['muzzle'])==2 for f in m['frames'])
 reg[id]=[m['style'],w,h,l-128,t-170,'data:image/webp;base64,'+base64.b64encode(f.read_bytes()).decode(),[f['muzzle'] for f in m['frames'][1:]]]
s=s[:begin]+json.dumps(reg,separators=(',',':'))+s[end:]
out.write_bytes(s.encode());print(hashlib.sha256(out.read_bytes()).hexdigest())
