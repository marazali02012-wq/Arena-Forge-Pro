"""Reversible visual-only alternate animation on M01's first existing melee hit."""
import sys,json,base64,hashlib
from pathlib import Path
from PIL import Image
root=Path(sys.argv[1]); base=Path(sys.argv[2]); out=Path(sys.argv[3]); assets=Path(__file__).parent
rig=(root/'air/rig.py').read_text().split("if len(sys.argv)>2 and sys.argv[2]=='frames':")[0].replace(" return canvas.convert('RGB'),r"," return layer,r")
a=sys.argv[:];sys.argv=[str(root/'air/rig.py'),str(root)];ns={};exec(compile(rig,'air/rig.py','exec'),ns);sys.argv=a
samples=[('jump',.05),('jump',.54),('jump',.95),('aerial',.45),('aerial',.68),('aerial',.95),('land',.17),('land',.80)]
atlas=Image.new('RGBA',(960,480)); meta=[]; QA=[]
for i,(mode,t) in enumerate(samples):
 frame,r=ns['render'](mode,t,225.,False,{})
 assert r['gripError']==r['cuffError']==0
 bb=frame.getbbox(); crop=frame.crop(bb); q=.67
 x=round(120+(bb[0]-225)*q);y=round(202+(bb[1]-ns['GROUND'])*q)
 crop=crop.resize((round(crop.width*q),round(crop.height*q)),Image.Resampling.LANCZOS)
 assert x>=0 and x+crop.width<240 and y>0 and y+crop.height<240
 atlas.alpha_composite(crop,(240*(i%4)+x,240*(i//4)+y))
 meta.append([y,202,120-int((bb[2]-225)*q*.65),max(45,y+int(crop.height*.50))])
 QA.append({'clip':r['clip'],'ground_clear_source_px':ns['GROUND']-bb[3],'height':r['height']})
assert QA[3]['ground_clear_source_px']>=30 and abs(QA[0]['ground_clear_source_px'])<=2 and abs(QA[-1]['ground_clear_source_px'])<=3,QA
asset=assets/'aerial.webp';atlas.save(asset,'WEBP',quality=86,method=5)
cfg=assets/'aerial.json';cfg.write_text(json.dumps({'meta':meta,'frames':QA},indent=1))
