import subprocess,json,sys,numpy as n
for d in sys.argv[1:]:
 p=d+'/clip.mp4'
 f=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_frames','-show_entries','frame=best_effort_timestamp_time','-of','json',p]))['frames']; ts=[float(x['best_effort_timestamp_time']) for x in f]
 raw=subprocess.check_output(['ffmpeg','-v','fatal','-i',p,'-vf','scale=185:90','-fps_mode','passthrough','-threads','1','-f','rawvideo','-pix_fmt','rgb24','-']); a=n.frombuffer(raw,n.uint8).reshape(-1,185*90,3);assert len(a)==len(ts)
 good=[]
 for i,frame in enumerate(a):
  m=n.median(frame,axis=0); frac=(abs(frame.astype(float)-m).max(axis=1)<=4).mean(); good.append((max(m)<=64 and frac>=.98,m.tolist(),round(frac,4)))
 ranges=[]
 for i,(yes,m,frac) in enumerate(good):
  if not yes:continue
  if i==0 or not good[i-1][0]:ranges.append([i,i,m,frac])
  else:ranges[-1][1]=i
 print(d,len(ts),[(ts[i],ts[j],ts[j+1] if j+1<len(ts) else None, m, f) for i,j,m,f in ranges])
