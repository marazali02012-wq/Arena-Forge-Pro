import re,json,io,base64
from PIL import Image
s=open('original.html').read().split('data-bundled="af_new_minions.js"',1)[1].split('</script>',1)[0]
def obj(name):return json.loads(re.search(r'const '+name+r'\s*=\s*(\{[^\n]+\});',s).group(1))
g=obj('geometry'); e=obj('embedded')
print('kinds',len(g),'embedded',len(e))
for state in ('idle','walk','attack','hurt','death'):
 missing=[]; stalled=[]
 for key,meta in g.items():
  if key=='af37_golge_suikastci': continue
  data=e.get(key+'/'+state)
  if not data:missing.append(key);continue
  im=Image.open(io.BytesIO(base64.b64decode(data.split(',')[1]))).convert('RGBA')
  c=meta['cell']; assert im.width>=4*c and im.height>=2*c,(key,im.size,c)
  frames=[im.crop((i%4*c,i//4*c,(i%4+1)*c,(i//4+1)*c)).tobytes() for i in range(8)]
  n=len(set(frames))
  if n<8:stalled.append((key,n))
 print(state,'missing',missing,'duplicate frames',stalled)
