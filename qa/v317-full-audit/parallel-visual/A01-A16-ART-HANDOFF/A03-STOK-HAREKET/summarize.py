from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,collections,sys
base,out=map(Path,sys.argv[1:3])
r=json.loads((base/'trace.json').read_text());assert len(r['runs'])==36 and r['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
md=json.loads((out/'ALFA.json').read_text())['states'];m07=json.loads((out/'M07-ALFA.json').read_text())['frames'];q={};stats={}
for a in r['runs']:
 kind=a['scenario'];mode={'walk':'walk','normal':'attack','hurt':'hurt'}[kind];samples={}
 s=stats.setdefault(kind,{'runs':0,'draws':0,'actualHits':0,'native':set(),'m07':set(),'gaps':[],'stops':[],'bases':collections.Counter()})
 assert a['dims'][4]=='2d' and not a['dims'][5]
 for n,t in enumerate(a['steps']):
  for f in t['frames']:
   if f['state']!=mode:continue
   assert f['team']==a['team'] and f['facing']==(1 if a['team']=='ally' else -1)
   c=f['candidate'];ix=c['frame'] if c else f['frame']
   if c:
    assert mode=='attack',a['key']
    b=m07[str(ix)]['boundsAlpha64'];cs=f['idleH']*f['scale']/c['referenceHeight']
    gap=f['groundY']-f['y']+f['hover']*f['px']+(c['anchor']-b[3])*cs
    source='m07'
   else:
    b=md[mode]['frames'][ix]['bbox64'];gap=f['groundY']-f['y']+f['hover']*f['px']+(f['feet']-b[3])*f['scale']
    source='native'
   s['draws']+=1;s[source].add(ix);s['gaps'].append(gap);s['bases'][source]+=1
   samples.setdefault(ix,{'tick':n,'source':source,'phase':f['frame'],'x':f['x'],'groundY':f['groundY'],'gap64':round(gap,3),'hp':t['hp'],'attacks':t['attacks']})
 hits=a['steps'][-1]['attacks'][1 if kind=='hurt' else 0]
 assert (hits>=1) if kind!='walk' else (hits==0),a['key']
 s['actualHits']+=hits;s['runs']+=1;s['stops'].append(a['steps'][-1]['hp'])
 assert sorted(samples)==a['recorded']
 q[a['key']]=samples
stats={k:{**{a:z for a,z in s.items() if a not in ('native','m07','gaps','stops')},'native':sorted(s['native']),'m07':sorted(s['m07']),'lowestCoreMinusLane':list(reversed([round(-min(s['gaps']),2),round(-max(s['gaps']),2)])),'hpEnds':sorted({tuple(x) for x in s['stops']})} for k,s in stats.items()}
print(json.dumps(stats,indent=2));(out/'SONUC.json').write_text(json.dumps({'sourceSHA':r['sha'],'summary':stats,'firstSeen':q},indent=2)+'\n')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
for w in (740,800):
 sheet=Image.new('RGB',(720,488),'#172330');d=ImageDraw.Draw(sheet)
 for row,sc in enumerate(('walk','normal','hurt')):
  for j,team in enumerate(('ally','enemy')):
   key=f'{w}-{team}-L1-{sc}';s=q[key]
   if sc=='normal':
    ids=sorted(s);chosen=[ids[1],next((j for j in ids if s[j]['attacks'][0]>=1),ids[len(ids)//2]),ids[-1]]
   else:chosen=[i for i in ([0,3,6] if sc=='walk' else [0]) if i in s]
   for z,f in enumerate(chosen):
    v=s[f]; im=Image.open(base/f'{key}-F{f}.webp').convert('RGB');sx=im.width/w;sy=im.height/360
    x0=(j*3+z)*120+3;y0=row*158+25
    box=tuple(round(c) for c in ((v['x']-64)*sx,(v['groundY']-91)*sy,(v['x']+64)*sx,(v['groundY']+13)*sy))
    pix=im.crop(box);pix.thumbnail((114,128));sheet.paste(pix,(x0+(114-pix.width)//2,y0))
    d.text((x0,y0-19),f'{"D" if j==0 else "R"} {sc.upper()} {"M07" if v["source"]=="m07" else "F"}{f}',font=font,fill='white')
 sheet.save(out/f'A03-{w}-MOTOR.webp',quality=93)
