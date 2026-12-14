from PIL import Image
import re,io,base64,hashlib,json,sys
s=open(sys.argv[1]).read();i=s.index('const AFP298_SHEETS = ')+len('const AFP298_SHEETS = ')
seq=json.JSONDecoder().raw_decode(s[i:])[0]
blob=base64.b64decode(seq[8].split(',')[1]);im=Image.open(io.BytesIO(blob)).convert('RGBA')
w,h=im.size
cells=[]
for p in range(16):
 cw,ch=w//4,h//4; x,y=p%4*cw,p//4*ch
 a=im.crop((x,y,x+cw,y+ch)).getchannel('A')
 cells.append(sum(q>=32 for q in a.getdata()))
print(hashlib.sha256(blob).hexdigest(),im.size,cells)
assert all(cells)
