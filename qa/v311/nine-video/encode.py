import subprocess,shutil,json
from pathlib import Path
p=Path('video-nine-verified')
modes={'arena':'Arena','flag':'Bayrak Savaşı','boss':'Taş Kolosus · Solo','echo':'Yankı İstilası','tower':'Doruk Kulesi · Kat 5','campaign':'Hikâye Seferi · Bölüm 10','sky':'Gökyüzü Adaları · Ada 5','dark':'Karanlık Geçit','secret':'Gizli Bölge'}
out=p/'assembly'
out.mkdir(exist_ok=True)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ff(*args):subprocess.run(['ffmpeg','-v','error','-y','-threads','2',*map(str,args)],check=True)
manifest=[];timestamp=0
for i,(m,title) in enumerate(modes.items(),1):
 mode=p/m
 d=json.loads((p/(m+'.json')).read_text())
 assert not d.get('error') and not d.get('errors') and d['summary']['errors']==0,(m,d.get('error'),d.get('errors'))
 assert len(d['tally'])==1,(m,d['summary'],len(d['tally']))
 raw=out/m
 raw.mkdir(exist_ok=True)
 openings=sorted((mode/'open').glob('*.jpg'));action=sorted((mode/'combat').glob('*.jpg'))
 assert len(openings)>2 and len(action)>2,(m,openings,action)
 frames=openings+action+[mode/'end/0000.jpg']*12
 for idx,x in enumerate(frames):
  f=raw/(str(idx).zfill(4)+'.jpg')
  if f.exists():f.unlink()
  f.hardlink_to(x.resolve())
 (out/(m+'.txt')).write_text(f'{i}/9 · {title}')
 (out/(m+'-segment.txt')).write_text('AÇILIŞ\nÇATIŞMA\nSONUÇ')
 text=[f"drawtext=fontfile={font}:textfile={out/(m+'.txt')}:x=15:y=6:fontcolor=white:fontsize=17"]
 cuts=[2,1,0]
 for name,expr in [('AÇILIŞ',f'lt(n,{len(openings)})'),('SAVAŞ',f'between(n,{len(openings)},{len(openings)+len(action)-1})'),('SONUÇ',f'gte(n,{len(openings)+len(action)})')]:
  text.append(f"drawtext=fontfile={font}:text='{name}':x=w-tw-15:y=8:fontcolor=0xc3d8e6:fontsize=13:enable='{expr}'")
 vf="pad=800:392:0:32:color=0x121e2b,"+','.join(text)
 ff('-framerate','25/3','-i',raw/'%04d.jpg','-vf',vf,'-c:v','libx264','-threads','2','-crf','22','-pix_fmt','yuv420p','-an',out/(m+'.mp4'))
 duration=len(frames)*.12
 manifest.append(dict(mode=m,title=title,start=round(timestamp,2),duration=round(duration,2),t=d['summary']['time'],peak=d['peak'],result=d['tally'][0]['result']))
 timestamp+=duration
(out/'join.txt').write_text(''.join("file '"+m+".mp4'\n" for m in modes))
ff('-f','concat','-safe','1','-i',out/'join.txt','-c','copy','-movflags','+faststart','Arena-Forge-Pro-9-Mod-Savas-Denetimi.mp4')
(out/'chapters.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(manifest,ensure_ascii=False))
