from pathlib import Path
import hashlib,json,base64,sys
src,assets,out=map(Path,sys.argv[1:4]);b=src.read_bytes()
assert hashlib.sha256(b).hexdigest()=='34cf6b04aa51652fd4b4244ee1c976e68790983cd6eb5b48bc69e59f57268014'
s=b.decode()
begin=s.index('const afBatch2DData=Object.freeze(')+len('const afBatch2DData=Object.freeze(')
end=s.index('),afLegacyBatchIds=',begin)
reg=json.loads(s[begin:end]);assert len(reg)==20
ids=set('af37_arbaletci af37_kesifci af37_orman_okcu'.split())
assert {p.stem for p in assets.glob('*.webp')}==ids and not ids&reg.keys()
for id in sorted(ids):
 f=assets/(id+'.webp')
 m=json.loads(f.with_suffix('.json').read_text());l,t,w,h=m['crop']
 assert m['x']==128 and m['y']==170 and m['px']==128 and len(m['frames'])==17
 assert m['style']=='bow' and all(len(f['muzzle'])==2 for f in m['frames'])
 reg[id]=[m['style'],w,h,l-128,t-170,'data:image/webp;base64,'+base64.b64encode(f.read_bytes()).decode(),[f['muzzle'] for f in m['frames'][1:]]]
s=s[:begin]+json.dumps(reg,separators=(',',':'))+s[end:]
out.write_bytes(s.encode());print(hashlib.sha256(out.read_bytes()).hexdigest())
