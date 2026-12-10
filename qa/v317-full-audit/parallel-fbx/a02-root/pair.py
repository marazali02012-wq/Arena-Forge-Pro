from pathlib import Path
import hashlib,json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).resolve().parent
archive=Path(sys.argv[1])
a,b=[json.loads((p/n/'trace.json').read_bytes()) for n in ('before','after')]
assert b['sha']=='26f383f5919e4ab15811f934289704eb5fa7ec64f4e392f6e2ec52b61fd745fc'
subprocess.run([sys.executable,str(p/'analyze.py'),str(p/'before'),str(archive),str(p/'BEFORE.json')],check=True)
assert a['rows'].keys()==b['rows'].keys() and len(a['rows'])==48
tot={'checks':48,'exact_mechanical_ticks':0,'foreign_attachment_before':0,'foreign_attachment_after':0,'bound_body_pose_ticks':0,'samples':[]}
for k,pair in ((k,(a['rows'][k],rs)) for k,rs in b['rows'].items()):
 case=k.rsplit('-',1)[1]; old,new=pair
 for i,(u,v) in enumerate(zip(old,new,strict=True)):
    assert {q:m for q,m in u.items() if q!='marks'}=={q:m for q,m in v.items() if q!='marks'},(k,i)
    assert len(u['marks'])==len(v['marks']),(k,i)
    tot['exact_mechanical_ticks']+=1
    tot['bound_body_pose_ticks']+=int(any(x['shear'] is not None for x in v['poses']))
    for m,n in zip(u['marks'],v['marks'],strict=True):
      assert all(m[q]==n[q] for q in ('from','to','frame','lane','x','ground')),(k,i)
      if n['from']==0:
        assert n['uid'] is None and n['pos']==n['ground']
        continue
      source=[z for z in v['vs'] if z[2]==n['x'] and z[3]==n['lane'] and z[4]>v['t']]
      assert len(source)==1 and n['uid']==source[0][0],(k,i,source,n)
      tot['foreign_attachment_before']+=int(m['uid']!=source[0][0])
      tot['foreign_attachment_after']+=int(n['uid']!=source[0][0])
      if m['uid']!=n['uid'] and not any(x['case']==k for x in tot['samples']):
        tot['samples'].append({'case':k,'tick':i,'old_uid':m['uid'],'new_uid':n['uid'],'old_position_css':m['pos'],'new_position_css':n['pos']})
assert tot['exact_mechanical_ticks']==3648 and tot['bound_body_pose_ticks']>0 and tot['foreign_attachment_before']==288 and tot['foreign_attachment_after']==0
assert len(tot['samples'])==12 and all(m['old_uid']==710 and m['new_uid']==702 for m in tot['samples'])
(p/'RESULT.json').write_text(json.dumps({'before_sha':a['sha'],'candidate_sha':b['sha'],**tot},indent=2)+'\n')
sheet=Image.new('RGB',(960,500),(15,21,30));d=ImageDraw.Draw(sheet)
d.text((15,12),'A02 ROOT - true target binding | Offline Chromium',fill='white')
for i,c in enumerate(('740-ally-0-overlap','800-enemy-2-overlap')):
 for j,n in enumerate(('before','after')):
  im=Image.open(p/n/(c+'-impact.webp')).convert('RGB'); ww,hh=im.size
  y=102 if i==0 else 165
  origin_y=max(0,round(y*hh/360)-90)
  crop=im.crop((ww//2-215,origin_y,ww//2+215,min(hh,origin_y+173)))
  sheet.paste(crop,(14+j*480,50+i*231))
  d.text((16+j*480,33+i*231),c+' / '+n+' / '+('wrong uid710' if j==0 else 'rooted uid702'),fill='white')
sheet.save(p/'A02-ROOT-AB.webp',quality=90)
print('A02 confirmed same mechanical ticks, no foreign targets:',tot['exact_mechanical_ticks'])
