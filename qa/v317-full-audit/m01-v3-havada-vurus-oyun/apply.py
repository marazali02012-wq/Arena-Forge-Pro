"""Opt-in M01 aerial first-hit display; no changes to damage, hit timing or collision."""
import sys,json,hashlib,base64
from pathlib import Path
src,out=map(Path,sys.argv[1:3]);p=Path(__file__).parent; raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='f6f75c744684ba3a05741b34c16389f84476f1472e3e650c77303661c5468ca1'
key='af37_kilicli_asker';s=raw.decode();asset=(p/'aerial.webp').read_bytes(); meta=json.loads((p/'aerial.json').read_text())['meta']
assert len(meta)==8 and asset[:4]==b'RIFF' and asset[8:12]==b'WEBP'
hook=' const frames = 8;'
q=' const m01Air= m01AtlasV3 && window.__AF_M01_AIR_CANDIDATE===true;\n if(m01Air){geometry["'+key+'"].aerial='+json.dumps(meta,separators=(',',':'))+';embedded["'+key+'/aerial"]='+json.dumps('data:image/webp;base64,'+base64.b64encode(asset).decode())+';}\n'
a="   if (battle && type === 'afn_ayaz_kalkanlisi')"
needle="   const alpha = u._afBattleGhost ? (u._afBattleGhostValid ? .63 : .42) : (u.isEcho ? .67 : 1);"
# Using the same attack frame index keeps frame 3 exactly on the original hit.
b="   if(m01Air && type==='af37_kilicli_asker' && state==='attack' && hits===(frame<3?0:1) && ready(get(type,'aerial')))state='aerial';\n"
for x,y in [(hook,q+hook),(a,"   if (battle && m01Air && type==='af37_kilicli_asker') get(type, 'aerial');\n"+a),(needle,b+needle)]:
 assert s.count(x)==1
 s=s.replace(x,y)
out.write_bytes(s.encode())
