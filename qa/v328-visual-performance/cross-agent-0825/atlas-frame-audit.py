"""Inspect every embedded AFNewMinions base page cell; no art changes or native acceptance."""
import sys, json,hashlib,base64,io
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
raw=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(raw).hexdigest()=='2bb44180063c285e1a131269a45d3128b963642a2900ad11a4c309f4312540fd';s=raw.decode()
obj=lambda marker:json.JSONDecoder().raw_decode(s[s.index(marker)+len(marker):])[0]
embedded=obj('const embedded=');g=obj('const geometry=');manifest=obj('const manifest=');assert len(manifest)==22 and len(embedded)==113
root=Path(sys.argv[2]);root.mkdir(mode=0o700);report=[];thumb={}
for key,uri in embedded.items():
 k,clip=key.split('/');assert k in manifest
 im=Image.open(io.BytesIO(base64.b64decode(uri.split(',',1)[1],validate=True))).convert('RGBA');w,h=im.size;assert w%4==0 and h%2==0 and w//4==h//2
 paw=k=='afn_gece_yirticisi' and clip=='walk';cols=8 if paw else 4;count=32 if paw else 8;cell=w//cols;assert cell%g[k]['cell']==0 and h==cell*(count//cols);frames=[];tiles=[]
 for i in range(count):
  tile=im.crop((i%cols*cell,i//cols*cell,(i%cols+1)*cell,(i//cols+1)*cell));a=np.array(tile)[:,:,3];yy,xx=np.where(a>=48);bbox=[int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1)] if len(xx) else None
  frames.append({'i':i,'alpha48':len(xx),'bounds':bbox,'boundary':bool(bbox and (0 in bbox[:2] or cell in bbox[2:])), 'sha':hashlib.sha256(tile.tobytes()).hexdigest()})
  if clip in ('walk','attack') and (not paw or i%4==0):
   tile.thumbnail((84,84));tiles.append(tile)
 report.append({'id':k,'clip':clip,'cell':cell,'nominal':g[k]['cell'],'frames':frames,'unique':len({x['sha'] for x in frames})})
 if tiles:thumb[(k,clip)]=tiles
blank=[(r['id'],r['clip'],x['i']) for r in report for x in r['frames'] if not x['bounds']]
border=[(r['id'],r['clip'],x['i']) for r in report for x in r['frames'] if x['boundary']]
assert sum(len(r['frames']) for r in report)==928
for start in range(0,22,6):
 ids=list(manifest)[start:start+6];out=Image.new('RGB',(800,len(ids)*204),'#232934');d=ImageDraw.Draw(out)
 for j,k in enumerate(ids):
  y=j*204;d.text((8,y+4),k,fill='#fff')
  for c,clip in enumerate(('walk','attack')):
   d.text((8,y+26+88*c),clip,fill='#bbc8d7')
   for i,t in enumerate(thumb[(k,clip)]):out.paste(t,(78+i*89+(84-t.width)//2,y+19+88*c+(84-t.height)//2),t)
 out.save(root/f'frames-{start//6+1}.png')
(root/'audit.json').write_text(json.dumps({'pages':len(report),'frames':928,'blank':blank,'boundary':border,'rows':report},indent=2));print(json.dumps({'pages':len(report),'frames':928,'blank':blank,'boundary':len(border),'static_clips':[(r['id'],r['clip']) for r in report if r['unique']==1],'boundary_ids':sorted({a for a,b,c in border})}))
