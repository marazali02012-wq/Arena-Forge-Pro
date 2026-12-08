"""Independent check of an extracted native Android tutorial QA artifact."""
import argparse,json,re,hashlib
from pathlib import Path
from PIL import Image
a=argparse.ArgumentParser()
a.add_argument('dir',type=Path)
a.add_argument('--with-result-overlay',action='store_true')
p=a.parse_args().dir
fl=p/'fragment-emulator'
sha='15f5f99701fa1d33c22d6e464483710114c928027e04e11ff4cef38ea23d86cb'
if a.parse_args().with_result_overlay:sha='54e968e575d1647cd0b98317ce16b6212cb870774f34139d2204eb6e9f9c861b'
assert (p/'expected-html.txt').read_text().strip()==sha
for w in (740,800):
 read=lambda f:json.loads((fl/f'{f}-{w}.json').read_text())
 run,before,after=map(read,('training','guest-before','guest-after'))
 assert run['variant']=='fallback' and run['outcome']=='natural-win'
 assert before==after and re.fullmatch('[0-9a-f]{64}',before['identitySHA256'])
 assert run['touch']['source']=='Android input' and run['touch']['viewport']==[w,360]
 if a.parse_args().with_result_overlay:
  v=run['victory'];assert v['won'] and v['resultContinueHit'] and all(abs(x-y)<=1 for x,y in zip(v['resultPanel'],[0,0,w,360]))
 assert run['intro']['introHit'] and run['gift']['giftHit']
 assert run['gift']['overlay']==[0,0,w,360]
 fields={'battles':1,'wins':1,'credits':50,'xp':50}
 assert all(run['after'][k]-run['before'][k]==d and before[k]==run['after'][k] for k,d in fields.items())
 stages=('android','tutorial-story','tutorial-gift','tutorial-training','tutorial-deployed','tutorial-victory','reentered')
 files=[fl/f'{stage}-{w}.png' for stage in stages]
 assert len({hashlib.sha256(f.read_bytes()).digest() for f in files})==len(stages),'repeated frame'
 for f in files:
  with Image.open(f) as i:
   assert i.size==(w,360),(f,i.size)
   i.verify()
 print(w, 'natural win, earned rewards, persisted guest, distinct valid screenshots', flush=True)
