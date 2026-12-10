from pathlib import Path
import subprocess as sp, json, csv
A=Path('previous-art'); B=Path('new-art'); O=Path('proof'); O.mkdir(exist_ok=True)
old,new=[json.loads((q/'trace.json').read_text()) for q in (A,B)]
assert len(old['runs'])==len(new['runs'])==20
a={x['key']:x for x in old['runs']}; b={x['key']:x for x in new['runs']}
fields='t stones alive hp xs phase jaw captive pulls travel targetDead offset attacks portal'.split()
metrics={}
for k in a:
 left=a[k]['steps'];right=b[k]['steps'];assert len(left)==len(right) and a[k]['dims'][4]==b[k]['dims'][4]=='2d'
 def m(t):
  non=[(i,z['hp'],z['frames']) for i,z in enumerate(t) if i and z['hp']!=t[i-1]['hp']]
  return dict(firstDamage=non[0] if non else None, hpEnd=t[-1]['hp'], drawStates={s:sorted({f['frame'] for row in t for f in row['frames'] if f['state']==s}) for s in ('idle','walk','attack','skill','hurt')}, graveTicks=sum(bool(z['stones']) for z in t), walkAttack=next((i for i,z in enumerate(t) if i and any(f['state']=='walk' for f in t[i-1]['frames']) and any(f['state']!='walk' for f in z['frames'])),None))
 metrics[k]={'before':m(left),'after':m(right),'mechanicalDiffs':[(i,fl) for i,(x,y) in enumerate(zip(left,right)) for fl in fields if x[fl]!=y[fl]]}
(O/'SONUC.json').write_text(json.dumps({'before':old['sha'],'after':new['sha'],'runs':metrics},indent=2)+'\n')
caps={'idle':'BEKLEME','advance':'YURUYUS / NORMAL ISABET','charge':'YURUYUS / GOLGE CENESI','hurt':'HASAR ALMA','grave':'ESKI MEZAR TASI'}
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def ff(*args):
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-threads','1','-filter_complex_threads','1',*args],check=True)
def build(w,team,cmp):
 out=O/f'{w}-{team}-'+Path('') if False else O/f'{w}-{team}-{"AB" if cmp else "YENI"}'
 out.mkdir(exist_ok=True); clip_list=[]
 marks=[]
 for kind,label in caps.items():
  k=f'{w}-{team}-L1-{kind}'; step=metrics[k]['after']; n=len(b[k]['steps']); end=len(range(0,n,2)); 
  # clip durations all scripted; include complete movement and death in the scene.
  inputs=[]
  for j,p in enumerate((A,B) if cmp else (B,)):
   target=out/(kind+f'-src{j}');target.mkdir(exist_ok=True)
   files=sorted(p.glob(k+'-t*.webp')); assert len(files)==end,(k,len(files),end)
   for i,f in enumerate(files):
    dest=target/f'{i:03d}.webp'
    if not dest.exists():dest.symlink_to(f.resolve())
   inputs+=['-framerate','125/4','-i',str(target/'%03d.webp')]
  if cmp:
   fx=f"[0:v]crop=iw*0.72:ih*0.55:iw*0.14:ih*0.23,scale=480:180[a];[1:v]crop=iw*0.72:ih*0.55:iw*0.14:ih*0.23,scale=480:180[b];[a][b]hstack,pad=960:214:0:34:color=0x142034,drawtext=fontfile={font}:text='ONCE | {label}':x=8:y=8:fontsize=17:fontcolor=white,drawtext=fontfile={font}:text='YENI 32 KARE | {label}':x=488:y=8:fontsize=17:fontcolor=white"
  else:
   fx=f"scale={w}:360,pad={w}:394:0:34:color=0x142034,drawtext=fontfile={font}:text='YENI 32 KARE | {label}':x=8:y=8:fontsize=17:fontcolor=white"
  name=f'{kind}.mp4'
  ff(*inputs,'-filter_complex',fx,'-r','30','-c:v','libx264','-threads','1','-preset','fast','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart',str(out/name));clip_list.append(name)
  marks.append((kind,n*.016,step['firstDamage'][0] if step['firstDamage'] else None,step['walkAttack']))
 manifest=out/'concat.txt';manifest.write_text(''.join(f'file {name}\n' for name in clip_list))
 dest=O/f'A01-32-{w}-{team}-{"once-sonra" if cmp else "savas"}.mp4'
 ff('-f','concat','-safe','0','-i',str(manifest),'-c','copy','-movflags','+faststart',str(dest))
 ff('-i',str(dest),'-f','null','-')
 with (O/(dest.stem+'-zaman.csv')).open('w') as q:
  writer=csv.writer(q);writer.writerow(['state','nominal_seconds','isabet_tik','walk_out_tik']);writer.writerows(marks)
 print(dest, dest.stat().st_size,flush=True)
build(800,'ally',False)
build(740,'enemy',True)
build(800,'ally',True)
