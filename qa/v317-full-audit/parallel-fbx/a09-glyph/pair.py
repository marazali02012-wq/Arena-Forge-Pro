from pathlib import Path
from PIL import Image, ImageDraw
import json,sys,math
p=Path(sys.argv[1]); a,b=(json.loads((p/n/'trace.json').read_bytes()) for n in ('before','after-v2'))
assert a['sha']=='556fbd30d24e5ad427c405631aba9fd501e20313dc3f6789dc5d3d63104ed269'
assert b['sha']=='c0e3546039a570b115565d34dd6c5b32fd6e0b5aef3d284292658b21dc294f82'
assert a['rows'].keys()==b['rows'].keys() and len(a['rows'])==60
nsteps=old_stale=old_false=new_false=after_draw=0; old_gap=new_gap=0; samples=[]
for key in a['rows']:
 case=key.rsplit('-',1)[1] if not key.endswith('pull-cut') else 'pull-cut'
 u,v=a['rows'][key],b['rows'][key]
 assert len(u)==len(v)==86
 peak=0; old_bad=old_place=new_bad=0; kept=0
 nsteps+=len(u)
 for i,(s,t) in enumerate(zip(u,v,strict=True)):
   assert {k:v for k,v in s.items() if k not in ('glyph','netGlyph')}=={k:v for k,v in t.items() if k not in ('glyph','netGlyph')},(key,i)
   assert t['hp']==[3000,3000] and t['portal']==[39819,39819] and t['attacks']==[0,0],(key,i)
   canceled=case=='pull-cut' and t['hookCut']
   unsafe=case in ('miss','cut') or canceled
   if unsafe:
     old_bad+=len(s['glyph']);new_bad+=len(t['glyph'])
     assert not t['glyph'] and not t['netGlyph'],(key,i,t['glyph'],t['netGlyph'])
   if case in ('special','overlap') and s['glyph']:
     assert len(s['glyph'])==len(t['glyph']), (key,i)
   for g in s['glyph']:
     d=abs(g['x']-g['tgtX']);old_place+=int(d>.01);peak=max(peak,d);old_gap=max(old_gap,d)
   for g in t['glyph']:
     assert g['owner']==g['tgt']==702 and g['owner']!=g['decoy'] and g['lane']==g['tgtLane'],(key,i,g)
     assert abs(g['x']-g['tgtX'])<1e-8,(key,i,g)
     new_gap=max(new_gap,abs(g['x']-g['tgtX']));kept+=1
     assert len(t['netGlyph'])==1 and abs(t['netGlyph'][0]['x0']-t['xs'][1])<1e-8,(key,i,t['netGlyph'])
 delta=abs(v[-1]['xs'][1]-v[0]['xs'][1])
 if case in ('special','overlap'): assert abs(delta-.063)<1e-8 and peak>35 and kept>25,(key,delta,peak,kept)
 if case in ('cut','miss'): assert delta<1e-8
 if case=='pull-cut': assert .008<delta<.063 and kept,(key,delta,kept)
 after_draw+=kept; old_stale+=old_place; old_false+=old_bad; new_false+=new_bad
 samples.append({'case':key,'delta':delta,'old_stale':old_place,'old_gap':peak,'old_false':old_bad,'after_valid':kept})
assert old_false>0 and new_false==0 and after_draw>0 and new_gap<1e-8
r={'stock_sha':a['sha'],'candidate_sha':b['sha'],'cases':len(samples),'exact_steps':nsteps,'old_stale_frames':old_stale,'old_invalid_frames':old_false,'new_invalid_frames':new_false,'after_valid_draws':after_draw,'old_max_css_gap':old_gap,'new_max_css_gap':new_gap,'samples':samples}
(p/'RESULT.json').write_text(json.dumps(r,indent=2)+'\n')
print({k:v for k,v in r.items() if k!='samples'})
out=Image.new('RGB',(960,524),(13,19,29)); d=ImageDraw.Draw(out)
d.text((15,11),'A09 - purple target glyph | identical pull | offline Chromium',fill='white')
for i,k in enumerate(('740-ally-1-overlap','800-enemy-1-overlap')):
 for j,n in enumerate(('before','after-v2')):
  im=Image.open(p/n/(k+'-moving.webp')).convert('RGB')
  w,h=im.size; cy=round(h*.43);cx=round(w*(.55 if i==0 else .45))
  out.paste(im.crop((cx-220,cy-120,cx+220,cy+80)),(15+j*480,47+i*231))
  d.text((15+j*480,28+i*231),f'{k} / {n} / actual scene',fill='white')
out.save(p/'A09-GLYPH-AB.webp',quality=91)
