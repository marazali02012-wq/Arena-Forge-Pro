"""Local private fixture extractor; never commit generated JSON or RGBA."""
from pathlib import Path
from PIL import Image
import hashlib,re,io,base64,json,sys
PINS=['8aebbf54fcb4c9e02d9d7ea8cfa05b1a3de7b2997a4c4b5ad87f266ecb862250','582a746f8705155797b2fd751e90f28b22d86dd528ae20eb339c23eb8a8037ef']
assert len(sys.argv)==3
for p,n,pin in zip(sys.argv[1:],['union_context_v2','union_m03'],PINS):
 b=Path(p).read_bytes();assert hashlib.sha256(b).hexdigest()==pin;s=b.decode();m='Object.assign(AF321_RIGS,';rigs=json.JSONDecoder().raw_decode(s[s.index(m)+len(m):])[0];id='af37_orman_okcu';rig=rigs[id];a=base64.b64decode(re.search(rb'unit.atlas.'+id.encode()+rb'":"data:image/webp;base64,([^"]+)',b)[1]);im=Image.open(io.BytesIO(a)).convert('RGBA');assert im.size==(512,256)
 if n=='union_context_v2':Path('atlas.rgba').write_bytes(im.tobytes())
 else:assert Path('atlas.rgba').read_bytes()==im.tobytes()
 i=s.index('const AF321=(()=>{');test=s[i:s.index('</script>',i)];i=s.index('  const afGhostAlpha=u._afBattleGhost?',s.index('function drawHero('));dispatch=s[i:s.index('  if(u._afHealAt',i)];Path(n+'.json').write_text(json.dumps({'rig':rig,'test':test,'dispatch':dispatch,'sha':pin}))
 print(n,pin,len(test))
