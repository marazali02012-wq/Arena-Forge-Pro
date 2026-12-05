"""Pixel isolate battle region from unrelated guest portraits/decks."""
import json,sys
from pathlib import Path
from PIL import Image
import numpy as np
a,b,f=map(Path,sys.argv[1:])
names=['ally-1-740-soft-plain-wind','ally-1-740-soft-plain-hit','ally-1-740-soft-plain-recover','enemy-2-800-soft-night-hit','ally-1-740-cancel-plain-late']
out={}
for i,n in enumerate(names):
 def im(t):return np.asarray(Image.open(t/(n+'.png')).convert('RGB'))[67:215,120:660]
 stock,own=im(a),im(b)
 dy,dx=np.where((stock!=own).any(2))
 if i in (1,2,3):assert 1800<len(dx)<4400 and np.ptp(dx)<150 and np.ptp(dy)<45
 else:assert len(dx)==0
 if i<3:assert np.array_equal(im(f),stock)
 out[n]={'battlePixelsChanged':int(len(dx)),'fallbackBattlefieldExact':True if i<3 else None}
print(json.dumps(out,indent=2))
