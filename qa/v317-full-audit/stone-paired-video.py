import io, json, subprocess, sys, zipfile
from pathlib import Path
from PIL import Image, ImageDraw
z=zipfile.ZipFile(sys.argv[1]); assert z.testzip() is None
out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
rows=json.loads(z.read('target-parity.json'))
assert len(rows)==8 and {(r['width'],r['team'],r['side']) for r in rows}=={(w,t,s) for w in (740,800) for t in ('ally','enemy') for s in ('front','rear')} and all(r['ticks']==90 for r in rows)
for w in (740,800):
 p=out/f'stone-target-{w}.mp4'; tmp=p.with_suffix('.tmp.mp4')
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{2*w}x384','-r','25','-i','-','-an','-c:v','libx264','-preset','ultrafast','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart',str(tmp)]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for t in ('ally','enemy'):
   for s in ('front','rear'):
    for n in range(90):
     frame=Image.new('RGB',(2*w,384),(18,18,18)); d=ImageDraw.Draw(frame)
     for j,v in enumerate(('v4','v7')):
      im=Image.open(io.BytesIO(z.read(f'{v}/{w}-{t}-{s}/{n:03}.jpg'))); assert im.size==(w,360)
      frame.paste(im.convert('RGB'),(j*w,24));d.text((j*w+8,5),f'{v.upper()} | {w}x360 | {t} | {s} | {n:02}/89',fill='white')
     proc.stdin.write(frame.tobytes())
  proc.stdin.close(); assert proc.wait()==0
  m=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,nb_frames,r_frame_rate','-of','json',str(tmp)]))['streams'][0]
  assert (m['width'],m['height'],int(m['nb_frames']),m['r_frame_rate'])==(2*w,384,360,'25/1');tmp.replace(p);print(p,m)
 finally:
  if proc.poll() is None: proc.kill();proc.wait()
  if tmp.exists(): tmp.unlink()
