import json,sys
from pathlib import Path
from PIL import Image,ImageDraw
modes=sys.argv[1:] or ['flag','dark','secret']
summary=[]
labels={'flag':'Sancak Hakimiyeti','dark':'Karanlik Gecit','secret':'Gizli Bolge'}
board=Image.new('RGB',(1150,len(modes)*470),'#0e171e');d=ImageDraw.Draw(board)
for i,m in enumerate(modes):
 p=Path(m)/'proof-fixed'
 r=json.loads((p/'result.json').read_text());x=json.loads((p/'metrics.json').read_text());assert r['mode']==m
 assert r['sha256']=='062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a'
 assert all(a['settled']==1 and a['resultApplied'] and not a['conceded'] for a in r['result'])
 assert all(x1['peak']>=3 and x1['damage']>0 and x1['lanes'][r['main_lane']]>0 and x1['hud']==0 for x1 in x)
 mode=dict(mode=m,reported=r['reported_mode'],main_lane=r['main_lane'],seconds=r['real_seconds'],results=[],errors=r['errors'])
 assert not mode['errors']
 for j,l in enumerate('AB'):
  q,v=r['result'][j],x[j];w=740 if j==0 else 800
  mode['results'].append(dict(width=w,seat=q['seat'],result=q['consensus'],reason=q['reason'],settled=q['settled'],
      trophies=q['trophies'],wins=q['wins'],losses=q['losses'],peak=v['peak'],lanes=v['lanes'],damage_draws=v['damage'],hud_intersections=v['hud']))
  ax=j*575;ay=i*470
  d.text((ax+10,ay+6),f"{labels[m]} | {w} | {q['consensus'].upper()} | Yerel",fill='#ffe1a4')
  peak=sorted(p.glob(f'{l}-peak-*.png'),key=lambda x:int(x.stem.rsplit('-',1)[1]))[-1]
  if m=='secret':peak=sorted(p.glob(f'{l}-peak-*.png'),key=lambda x:int(x.stem.rsplit('-',1)[1]))[-2]
  for y,imfile in [(ay+28,peak),(ay+250,p/f'{l}-NORMAL-RESULT.png')]:
   im=Image.open(imfile).convert('RGB');im.thumbnail((565,213),Image.Resampling.LANCZOS)
   board.paste(im,(ax+(575-im.width)//2,y))
 summary.append(mode)
Path('SONUC.json').write_text(json.dumps(dict(candidate=r['sha256'],rounds=summary),ensure_ascii=False,indent=2)+'\n')
board.save('MACLAR.webp',quality=78)
