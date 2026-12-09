"""Find an actually visible native/WebView accessibility label."""
import re,sys,unicodedata
import xml.etree.ElementTree as e
def normal(s):
 return ''.join(c for c in unicodedata.normalize('NFKD',s.casefold().replace('ı','i')) if not unicodedata.combining(c))
nodes=e.parse(sys.argv[1]).iter('node')
p=[]
for n in nodes:
 lab=normal((n.get('text') or '')+' '+(n.get('content-desc') or '')).strip()
 coords=list(map(int,re.findall(r'-?\d+',n.get('bounds',''))))
 if len(coords)==4 and coords[2]>coords[0] and coords[3]>coords[1] and sys.argv[2] in lab:
  if sys.argv[2]=='savasa basla' and not n.get('clickable')=='true':continue
  p.append(coords)
if not p:raise SystemExit(1)
x,y,X,Y=min(p,key=lambda box:(box[2]-box[0])*(box[3]-box[1]))
print((x+X)//2,(y+Y)//2)
