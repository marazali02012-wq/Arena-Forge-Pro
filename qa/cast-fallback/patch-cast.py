from pathlib import Path
import hashlib,json,base64,sys
src,assets,out=map(Path,sys.argv[1:4]);b=src.read_bytes()
assert hashlib.sha256(b).hexdigest()=='dcf88a0a64e4473ac180dc07e7dae625efd79711a3cf9650d16e2cf6fe619066'
s=b.decode()
begin=s.index('const afBatch2DData=Object.freeze(')+len('const afBatch2DData=Object.freeze(')
end=s.index('),afLegacyBatchIds=',begin)
reg=json.loads(s[begin:end]);assert len(reg)==23
ids=set('af37_alev_silahcisi af37_ates_buyucusu af37_golge_buyucusu af37_isik_sifacisi af37_mavi_buyucu af37_nekromanci af37_ruh_cagirici af37_zehirci mage'.split())
assert {p.stem for p in assets.glob('*.webp')}==ids and not ids&reg.keys()
for id in sorted(ids):
 f=assets/(id+'.webp')
 m=json.loads(f.with_suffix('.json').read_text());l,t,w,h=m['crop']
 assert m['x']==128 and m['y']==170 and m['px']==128 and len(m['frames'])==17
 assert m['style']=='cast' and all(len(f['muzzle'])==2 for f in m['frames'])
 reg[id]=[m['style'],w,h,l-128,t-170,'data:image/webp;base64,'+base64.b64encode(f.read_bytes()).decode(),[f['muzzle'] for f in m['frames'][1:]]]
s=s[:begin]+json.dumps(reg,separators=(',',':'))+s[end:]
# The bake used V with rig.f; applying signed V again double-mirrors f=-1.
old='ctx.translate(x,y);ctx.scale((V[0]<0?-1:1)*scale,scale);'
new='ctx.translate(x,y);ctx.scale((V[0]<0?-1:1)*K.rig.f*scale,scale);'
assert s.count(old)==1
s=s.replace(old,new)
out.write_bytes(s.encode());print(hashlib.sha256(out.read_bytes()).hexdigest())
