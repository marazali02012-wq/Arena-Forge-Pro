import re,sys,io,base64,json,hashlib
from PIL import Image
s=open(sys.argv[1],'rb').read()
assert hashlib.sha256(s).hexdigest()=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
S=json.loads(re.search(rb'const afA05Sheets = (\{.*?\});\n',s,re.S)[1])
g=json.loads(re.search(rb'"afn_sicrayan_kocbasi":(\{"cell":80,"cols":4,.*?\})',s,re.S)[1])
p={}
for name,z in S.items():
 raw=base64.b64decode(z['src'].split(',',1)[1]); im=Image.open(io.BytesIO(raw)).convert('RGBA')
 n=z['cell'];w=z['cols'];alpha=im.getchannel('A')
 p[name]={'source':hashlib.sha256(raw).hexdigest(),'size':im.size,'cell':n,'cols':w,'box':z['boxes'],'bounds':[[alpha.crop(((x:=i%w*n),(y:=i//w*n),x+n,y+n)).point(lambda a:255 if a>=t else 0).getbbox() for i in range(len(z['boxes']))] for t in (64,128,192)]}
json.dump({'sheets':p,'g':g},open('art.json','w'))
for k in ('idle','special'):
 print(k,p[k]['source'],[(i,None if not x else x[3]) for i,x in enumerate(p[k]['bounds'][1])])
