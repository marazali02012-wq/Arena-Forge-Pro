import json,sys,subprocess
from pathlib import Path
root=Path(sys.argv[1]); mode=sys.argv[2]
out=root/'clips';out.mkdir(exist_ok=True)
modes={'arena':'Arena','flag':'Bayrak','boss':'Kolosus solo','echo':'Yankı','tower':'Kule','campaign':'Hikâye','sky':'Gökyüzü','dark':'Karanlık Geçit','secret':'Gizli Bölge'}
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
rows=[]; failures=[]; storyboard=[]
for f in sorted(root.glob(f'*/{mode}.json'),key=lambda p:int(p.parent.name)):
 d=json.loads(f.read_text());t=d.get('tally') or [];summ=d.get('summary') or {}
 status='complete' if len(t)==1 and not d.get('errors') and not d.get('error') and not summ.get('errors') else 'needs_review'
 frames=f.parent/mode
 seed=f.parent.name
 codestatus=None
 if frames.is_dir():
  opens=sorted((frames/'open').glob('*.jpg'))
  fights=sorted((frames/'combat').glob('*.jpg'))
  last=frames/'end/0000.jpg'
  if opens and fights and last.is_file():
   # Full game simulated; clip shows opening, one engagement, and actual end. Each frame is captured from the game.
   a=out/f'{seed}-seq';a.mkdir(exist_ok=True)
   order=opens+fights+[last]*9
   storyboard.append(fights[len(fights)//2])
   for i,x in enumerate(order):
    y=a/(str(i).zfill(4)+'.jpg')
    if y.exists(): y.unlink()
    y.hardlink_to(x.resolve())
   filter=f"pad=800:390:0:30:color=0x101925,drawtext=fontfile={font}:text='{modes[mode]}  |  Maç {len(rows)+1:02d}/20  |  Tohum {seed}':x=14:y=6:fontcolor=white:fontsize=16"
   file=out/f'{mode}-{seed}.mp4'
   subprocess.run(['ffmpeg','-v','error','-y','-framerate','25/3','-i',str(a/'%04d.jpg'),'-vf',filter,'-threads','2','-c:v','libx264','-preset','fast','-crf','26','-pix_fmt','yuv420p','-movflags','+faststart','-an',str(file)],check=True)
   codestatus=file.stat().st_size
   for x in a.glob('*.jpg'):x.unlink()
   a.rmdir()
  if status=='complete' and not codestatus: status='needs_review'
 if status!='complete':failures.append(seed)
 states=d.get('trace',[]);one=t[0] if len(t)==1 else {}
 boss_seen=any(x.get('bosses') for x in states)
 visible_frames=d.get('video',{}).get('combat',[])
 def pack(x):
  # Horizontal crowd estimate; silhouettes must still be visually checked, not assumed to overlap.
  aa=x.get('actors',[])
  return max([sum(1 for q in aa if a[1]==q[1] and abs(a[2]-q[2])<.037) for a in aa]+[0])
 row={'seed':int(seed),'level':d.get('level'),'status':status,'t':summ.get('time'),'win':one.get('result'),'why':one.get('why'),'terminal_count':len(t),'boss_seen':boss_seen,'boss_peak':d.get('peak'),'max_crowd_band':max(map(pack,visible_frames),default=0),'errors':d.get('errors',[]),'engine_errors':summ.get('errors'),'file_bytes':codestatus,'flag':one.get('snap',{}).get('flag',{}),'sha':d.get('sha')}
 if mode in ('dark','tower','sky','campaign','boss','echo') and one.get('result') is True and not boss_seen: row['boss_check']='winning_boss_not_observed'
 rows.append(row)
if storyboard:
 review=root/'contact-input';review.mkdir(exist_ok=True)
 for i,x in enumerate(storyboard):
  f=review/(str(i).zfill(3)+'.jpg')
  if f.exists():f.unlink()
  f.hardlink_to(x.resolve())
 subprocess.run(['ffmpeg','-v','error','-y','-framerate','5','-i',str(review/'%03d.jpg'),'-vf',f'scale=250:112,tile=5x4:nb_frames={len(storyboard)}:padding=3:color=black','-frames:v','1','-update','1',str(root/'combat-contact.jpg')],check=True)
 for x in review.glob('*.jpg'):x.unlink()
 review.rmdir()
# Keep JSON trace evidence, per-match MP4 clips and mode summary only, not duplicate JPEGs.
(root/'summary.json').write_text(json.dumps({'mode':mode,'complete':sum(r['status']=='complete' for r in rows),'total':len(rows),'needs_review':failures,'matches':rows},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'mode':mode,'count':len(rows),'ok':len(rows)-len(failures),'needs_review':failures,'boss_unobserved_wins':[r['seed'] for r in rows if r.get('boss_check')]},ensure_ascii=False))
if len(rows)!=20 or failures:sys.exit(1)
