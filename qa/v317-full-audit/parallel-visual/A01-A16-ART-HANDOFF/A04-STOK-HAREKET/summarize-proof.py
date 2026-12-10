from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,collections,sys
primary,out=map(Path,sys.argv[1:3]);walk=primary
a=json.loads((primary/'trace.json').read_text());b=json.loads((walk/'trace.json').read_text())
assert a["sha"]==b["sha"] and len(a["runs"])==12 and len(b["runs"])==12
meta=json.loads((out/'ALFA.json').read_text()); md={s:j['frames'] for s,j in meta['states'].items()}
active=[(primary,r) for r in a['runs'] if r['scenario']!='walk']+[(walk,r) for r in b['runs'] if r["scenario"]=="walk"]
sums=collections.defaultdict(lambda:{'runs':0,'frames':set(),'lift':[],'core_gap':[],'draw_from_lane':[],'frontreach':[],'frontHalfGap':[],'rearHalfGap':[],'shear_draws':0,'hits':0})
scenarios={}
for folder,r in active:
 kind=r['scenario'];target={'walk':'walk','normal':'attack','hurt':'hurt'}[kind];group=sums[kind];group['runs']+=1
 assert r['dims'][4]=='2d' and not r['dims'][5],r['key']
 hits=r['steps'][-1]['attacks'][1 if kind=='hurt' else 0];group['hits']+=hits
 want=list(range(8)) if kind!='hurt' else [0]
 assert r['recorded'] and all(k in want for k in r['recorded']),(r['key'],r['recorded'])
 assert (hits>=1) if kind!='walk' else (hits==0),r['key']
 scen={}
 for idx,step in enumerate(r['steps']):
  for f in step['frames']:
   if f['state']!=target:continue
   assert not f['atlas'] and f['team']==r['team'] and f['facing']==(1 if r['team']=='ally' else -1)
   k=f['frame'];box=md[target][k]['bbox64'];expected=f['px']*f['hover']
   actual=f["groundY"]-f["y"]+expected+(f["feet"]-box[3])*f["scale"]*(1-f["extra"]["y"] if f["extra"] else 1)
   front=(40-box[0])*f["scale"]
   side=[round(f['groundY']-f['y']+expected+(f['feet']-low)*f['scale']*(1-f['extra']['y'] if f['extra'] else 1),2) for low in md[target][k]['alphaHalfBottom64']]
   group['frontHalfGap'].append(side[0]);group['rearHalfGap'].append(side[1]);group['shear_draws']+=int(bool(f['extra']))
   group['lift'].append(expected);group['core_gap'].append(actual);group['draw_from_lane'].append(f['groundY']-f['y']);group["frontreach"].append(front) if front is not None else None;group['frames'].add(k)
   scen.setdefault(k,{'tick':idx,'elapsed':step['t'],'gap64':round(actual,2),'logicalLift':round(expected,2),'drawAnchorDelta':round(f['groundY']-f['y'],2),'frontreach64':round(front,2) if front is not None else None,'extraPose':f['extra'],'sourceHalfGaps':side,'hp':step['hp'],'facing':f['facing'],'x':f['x'],'groundY':f['groundY']})
 scenarios[r['key']]=scen
summary={k:{**{a:b for a,b in v.items() if a not in ('lift','core_gap','draw_from_lane','frontreach','frontHalfGap','rearHalfGap','frames')},'frames':sorted(v['frames']),'draws':len(v['lift']),**{n:[round(min(v[n]),2),round(max(v[n]),2)] for n in ('lift','core_gap','draw_from_lane','frontreach','frontHalfGap','rearHalfGap')}} for k,v in sums.items()}
print(json.dumps(summary,indent=2))
(out/'SONUC.json').write_text(json.dumps({'sha':a['sha'],'mode':'Chromium Canvas 2D','summary':summary,'perFrameFirst':scenarios},indent=2)+'\n')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
for w in (740,800):
 sheet=Image.new('RGB',(720,488),'#172330');d=ImageDraw.Draw(sheet)
 for row,(sc,frames) in enumerate([('walk',[0,3,6]),('normal',[1,3,7]),('hurt',[0])]):
  for j,team in enumerate(('ally','enemy')):
   key=f'{w}-{team}-L1-{sc}';folder=walk if sc=='walk' else primary
   for i,f in enumerate(frames):
    if f not in scenarios[key]:continue
    v=scenarios[key][f]; im=Image.open(folder/f'{key}-F{f}.webp').convert('RGB')
    sx=im.width/w;sy=im.height/360
    x0=(j*3+i)*120+3;y0=row*158+25
    box=tuple(round(z) for z in ((v['x']-53)*sx,(v['groundY']-96)*sy,(v['x']+53)*sx,(v['groundY']+13)*sy))
    pix=im.crop(box);pix.thumbnail((114,128));sheet.paste(pix,(x0+(114-pix.width)//2,y0))
    d.text((x0,y0-19),f'{"DOST" if j==0 else "RAKİP"} {sc.upper()} F{f}',font=font,fill='white')
 sheet.save(out/f'A04-{w}-MOTOR.webp',quality=93)


