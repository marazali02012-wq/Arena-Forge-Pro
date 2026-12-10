from pathlib import Path
import subprocess as sp, json, csv
A=Path('previous-art'); B=Path('new-art'); O=Path('proof'); O.mkdir(exist_ok=True)
new=json.loads((B/'trace.json').read_text()); assert new['sha']=='c4e5166092458115ceda139239786023d073c0fefc1f26b1076b1a938a2d238e'
b={r['key']:r for r in new['runs']};metrics={}
for k,r in b.items():
 rows=r['steps']
 first=next(((i,x['hp']) for i,x in enumerate(rows) if i and rows[i-1]['hp']!=x['hp']),None)
 metrics[k]={'after':{'firstDamage':first,'walkAttack':next((i for i,x in enumerate(rows) if i and any(f['state']=='walk' for f in rows[i-1]['frames']) and any(f['state']!='walk' for f in x['frames'])),None)}}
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
