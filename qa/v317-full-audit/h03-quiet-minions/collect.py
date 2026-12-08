import json
from pathlib import Path
from PIL import Image,ImageDraw
r=json.loads(Path('proof-fixed/WALK.json').read_text());assert not r['errors'] and r['uses']==[1,1]
cols={}
for c in r['trace']:
 w=c['width']; observed={p[0] for f in c['words'] for p in f['words']}
 assert not {'KEMİK DUVARI','EMİLDİ','5'}.intersection(observed)
 assert all(x['x']<=w*.10 or x['x']>=w*.90 for x in c['enqueues'])
 hits=len({p['id'] for f in c['frames'] for p in f['rows'] if p['hit']>0});assert hits==18
 protected=sum(p['absorb']>0 for f in c['frames'] for p in f['rows']);assert protected>0
 cols[str(w)]={'overMinionWordsInFixture':0,'portalCanvasLabels':sorted(observed),'renderFrames':len(c['words']),'unitsWithHit':hits,'protectedSamples':protected}
portal=json.loads(Path('../h03-quiet-portal/proof-fixed/PORTAL.json').read_text());assert portal=={'hp':['39819','38708'],'damageNumber':'-1111'}
for d in ('melee','archer'):
 p=json.loads(Path(d+'/clip.json').read_text());c=p['trace'];i=p['first'];assert c[i-1]['enemyHp']-c[i]['enemyHp']==72
 cols[d]={'width':p['w'],'fixtureDamage':72}
Path('SONUC.json').write_text(json.dumps({'squads':cols,'portal':portal},indent=2)+'\n')
o=Image.new('RGB',(830,263),'#172636');d=ImageDraw.Draw(o)
for j,(p,label) in enumerate(((Path('../h03-netnum-before/proof-fixed/A-17.png'),'ONCE · 740 px'),(Path('proof-fixed/A-17.png'),'SONRA · 740 px'))):
 im=Image.open(p).convert('RGB');im.thumbnail((400,220));x=j*415+8
 d.text((x,10),label,fill='#ffdf94');o.paste(im,(x,34))
o.save('TEMIZ-SAHA.webp',quality=80)
print(cols,portal)
