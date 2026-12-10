import base64,io,json,sys,hashlib
from pathlib import Path
from PIL import Image
source=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(source).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
key=b' const embedded=';i=source.index(key)+len(key);entries=json.JSONDecoder().raw_decode(source[i:source.index(b'\n',i)].decode())[0]
def frame(state,n):
 s=entries['afn_kehribar_sovalye/'+state].split(',',1)[1]
 x=(n%4)*80;y=(n//4)*80
 p=Image.open(io.BytesIO(base64.b64decode(s))).convert('RGBA').crop((x,y,x+80,y+80))
 return list(p.get_flattened_data() if hasattr(p,'get_flattened_data') else p.getdata())
rows=[]
for n in range(8):
 m=[(x,y) for x,y in zip(frame('idle',n),frame('hurt',0)) if max(x[3],y[3])>=64]
 changed=sum(max(abs(x[c]*x[3]-y[c]*y[3])/65025 for c in range(3))>.15 or abs(x[3]-y[3])/255>.15 for x,y in m)
 rows.append({'idle_frame':n,'hurt_frame':0,'pixels_changed':changed,'visible_union_pixels':len(m),'percent':round(100*changed/len(m),2)})
assert rows[0]['pixels_changed']==21 and rows[0]['visible_union_pixels']==909
Path(sys.argv[2]).write_text(json.dumps({'nativeCell':[80,80],'alphaMinUnion':64,'strictPremultipliedChannelOrAlphaThreshold':.15,'rows':rows},indent=2)+'\n')
