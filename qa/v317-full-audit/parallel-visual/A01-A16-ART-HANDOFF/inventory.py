from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from io import BytesIO
import re,json,base64,hashlib,sys
src,snaps,out=map(Path,sys.argv[1:4]);out.mkdir(exist_ok=True)
p=src.read_bytes();lines=p.splitlines();runtime=json.loads((snaps/'ENGINE.json').read_text())
assert runtime['sha']==hashlib.sha256(p).hexdigest()
paired=Path(sys.argv[4]) if len(sys.argv)>4 else snaps
pair_records=json.loads((paired/'ENGINE.json').read_text())
assert pair_records['sha']==runtime['sha']
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
A=lambda name:next(x for x in lines if x.lstrip().startswith(name))
def obj(name):
 line=A(name).lstrip()[len(name):]
 return json.JSONDecoder().raw_decode(line[line.index(b'{'):].decode())[0]
geo=obj(b'const geometry=');meta=obj(b'var AF37_META=');rigs=obj(b'try{Object.assign(AF321_RIGS,'); atl=obj(b'const embedded='); bulk=obj(b'const afBulkAtlases=')
ids=('afn_gece_yirticisi afn_kok_titani afn_toprak_yarici afn_kehribar_sovalye afn_sicrayan_kocbasi af37_ates_elementali af37_buz_elementali afn_zincir_kiran afn_kirik_kuklaci afn_kirik_saat_efendisi afn_donuk_mizrakci afn_kapi_ustasi af37_iskelet_savasci af37_iskelet_kalkanli af37_tas_devi af37_orman_ruhu').split()
def dec(d):return base64.b64decode(d.split(',',1)[1]) if d else None
def stock(d):
 raw=dec(d)
 return {} if raw is None else {'nativeSize':Image.open(BytesIO(raw)).size,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
sheet=Image.new('RGB',(840,584),'#141c27');draw=ImageDraw.Draw(sheet)
for width in (740,800):
  sheet=Image.new('RGB',(840,584),'#141c27');draw=ImageDraw.Draw(sheet)
  for i,id in enumerate(ids):
   code=f'A{i+1:02}'; step=pair_records['shots'][f'{width}-{code}'];img=Image.open(paired/f'{width}-{code}.png').convert('RGB')
   sx=img.width/step['W'];sy=img.height/step['H']; a,e=[v for v in step['alive'] if v['lane']==1]
   box=(round((a['x']-72)*sx),round((min(a['y']-a['px'],e['y']-e['px'])-5)*sy),round((e['x']+73)*sx),round((max(a['y'],e['y'])+12)*sy))
   tile=img.crop(box);tile.thumbnail((197,106)); x=(i%4)*210+7;y=(i//4)*146+8
   draw.text((x,y),code+' / '+step['name'],fill='white',font=font)
   draw.text((x,y+16),f"{a['px']:.1f} CSS px: dost / rakip",fill='#acc7de',font=font)
   sheet.paste(tile,(x+(197-tile.width)//2,y+33))
  sheet.save(out/f'{width}-ORTA-KORIDOR.webp',quality=92)
rows=[]
for i,id in enumerate(ids):
 code=f'A{i+1:02}';q=runtime['shots'][f'740-{code}'];q8=runtime['shots'][f'800-{code}']
 md=meta.get(id); rg=rigs.get(id);g=geo.get(id);bl=bulk.get(id)
 row={'code':code,'id':id,'name':q['name'],'render':('AFNewMinions atlas' if q['custom'] else 'AF37/AF321 atlas mesh'),'artMeta':md,'rig':{k:rg.get(k) for k in ('f','body','atk','flat','wings','hd','fL','fR','hL','hR','w')} if rg else None,
      'atlasGeometry':{k:g[k] for k in ('cell','cols','height','width','stride','hover','idle') if k in g} if g else None,
      'bodyCSS':{str(w):[round(v['px'],3) for v in s['alive'][::2]] for w,s in ((740,q),(800,q8))},
      'canvasFrame':{str(w):f'{w}-{code}.png' for w in (740,800)},
      'atlasFrames':{state:stock(atl.get(f'{id}/{state}')) for state in ('idle','walk','attack','skill','hurt','death')},
      'bulk':{k:bl[k] for k in ('m','file','sha256','cell','normal','phases','anchor') if k in bl} if bl else None,
      'stage':{w:{'mode':s['mode'],'actualVisible':s['vis'],'teamsAndLane':s['alive']} for w,s in (('740',q),('800',q8))}}
 if md:row['af37Origin']='AF37_META.file (pack name; not a repository path); embedded AF37_IMG, AF321_ATLAS/rig via same kind.'
 if g:row['customOrigin']='af_new_minions.js bundled embedded+geometry keyed by ID/action; AFP94 portraits separate.'
 assert all(q['vis']) and all(q8['vis']),code
 rows.append(row)
(out/'REFERANS-ENVANTER.json').write_text(json.dumps({'sha':runtime['sha'],'cards':rows},ensure_ascii=False,indent=2)+'\n')
for row in rows:print(row['code'],row['name'],row['render'],row['bodyCSS']['740'],row['artMeta'] and [row['artMeta']['file'],row['artMeta']['look']],row['bulk'] and row['bulk']['file'],row['atlasGeometry'] and {k:row['atlasGeometry'][k] for k in ('cell','stride','hover')},flush=True)
