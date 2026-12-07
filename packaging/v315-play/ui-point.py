import re,sys,unicodedata
from xml.etree import ElementTree as ET
nodes=[]
for n in ET.parse(sys.argv[1]).iter('node'):
 label=' '.join((n.get('text',''),n.get('content-desc',''))).casefold()
 label=''.join(x for x in unicodedata.normalize('NFKD',label) if not unicodedata.combining(x))
 pts=list(map(int,re.findall(r'\d+',n.get('bounds',''))))
 if len(pts)==4 and pts[2]>pts[0] and pts[3]>pts[1]:nodes.append((label,pts))
what=sys.argv[2]
if what=='home':
 texts=' '.join(s for s,_ in nodes)
 assert 'desteler' in texts and ('arena' in texts or 'gunluk gorevler' in texts) and 'sifremi unuttum' not in texts
else:
 term='misafir' if what=='guest' else 'atla'
 choices=[p for s,p in nodes if term in s]
 if not choices:sys.exit(1)
 x,y,r,b=min(choices,key=lambda q:(q[2]-q[0])*(q[3]-q[1]))
 print((x+r)//2,(y+b)//2)
