import subprocess,sys,csv
from pathlib import Path
P,Q,O=map(Path,sys.argv[1:4]); O.mkdir(exist_ok=True)
labels={'idle':'BEKLEME','walk':'YURUYUS','normal':'NORMAL SALDIRI','hurt':'HASAR ALMA','special':'GOLGE CENESI','grave':'MEZAR TASI'}
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
for team in ['ally','enemy']:
 d=O/f'clips-{team}';d.mkdir(exist_ok=True)
 n=0; track=[]
 for kind,name in labels.items():
  k=f'800-{team}-L1-{kind}';a=sorted(P.glob(k+'-t*.webp'));b=sorted(Q.glob(k+'-t*.webp'))
  assert len(a)==len(b) and len(a)>0 and [x.name for x in a]==[y.name for y in b],k
  d1=d/(kind+'-stock');d2=d/(kind+'-new')
  d1.mkdir(exist_ok=True);d2.mkdir(exist_ok=True)
  for j,(x,y) in enumerate(zip(a,b)):
   (d1/f'{j:03}.webp').symlink_to(x.resolve());(d2/f'{j:03}.webp').symlink_to(y.resolve())
  out=d/f'{kind}.mp4'; fx=(f"[0:v][1:v]hstack,pad=iw:ih+36:0:36:color=0x142034,drawtext=fontfile={font}:text='STOK | {name}':x=8:y=10:fontsize=19:fontcolor=white,drawtext=fontfile={font}:text='YENI | {name}':x=w/2+8:y=10:fontsize=19:fontcolor=white")
  subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-threads','1','-filter_complex_threads','1','-framerate','125/6','-i',str(d1/'%03d.webp'),'-framerate','125/6','-i',str(d2/'%03d.webp'),'-filter_complex',fx,'-r','30','-threads','1','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],check=True)
  track.append([name,f'{n*.048:.3f}',f'{(n+len(a))*.048:.3f}',len(a)]); n+=len(a)
 manifest=d/'concat.txt';manifest.write_text(''.join(f"file {k}.mp4\n" for k in labels))
 video=O/f'A01-stok-yeni-{team}.mp4'
 subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',str(manifest),'-c','copy','-movflags','+faststart',str(video)],check=True)
 subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(video),'-f','null','-'],check=True)
 with (O/f'A01-video-{team}-zaman.csv').open('w') as f:
  writer=csv.writer(f);writer.writerow(['poz','nominal_baslangic_s','nominal_bitis_s','frame_count']);writer.writerows(track)
 print(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=width,height,r_frame_rate,codec_name:format=duration,size','-of','json',str(video)],text=True))
