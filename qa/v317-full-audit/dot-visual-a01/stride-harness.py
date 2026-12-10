"""Read-only renderer trace for supported paw drift inside held walk frames."""
from pathlib import Path
import sys
root,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
js=(root/'fixture.js').read_text();py=(root/'verify.py').read_text()
def edit(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
js=edit(js,"const u=spawn(id,team,lane,.5-dir*.10,701)","const u=spawn(id,team,lane,.5-dir*.39,701)")
js=edit(js,"units=[u,v,w];const rows=[],frames=[];","u.speed=dir*Math.abs(u.speed);units=[u];const rows=[],frames=[];")
js=edit(js,"for(let i=1;i<=240;i++){","for(let i=1;i<=150;i++){")
js=edit(js,"enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();","window.__qaA01Stride=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();")
js=edit(js,"p:[allySharedHP,enemySharedHP],e:window.__afLastDrawError||null","p:[allySharedHP,enemySharedHP],paint:window.__qaA01Stride.slice(),e:window.__afLastDrawError||null")
py=edit(py,"doc=doc_source.replace(marker,(folder/'fixture.js').read_bytes()+marker)","""doc=doc_source.replace(marker,(folder/'fixture.js').read_bytes()+marker)
look=b'return {top: y - y0 - top * scale, muzzleX:'
assert doc.count(look)==1
log=b\"if(type==='afn_gece_yirticisi' && window.__qaA01Stride)window.__qaA01Stride.push({state,frame,team,x,y,px,direction,extraPose:!!extraPose});\"
doc=doc.replace(look,log+look)
""")
py=edit(py,"assert case['firstHit'], (width,team,lane,'no real attack')","assert not case['firstHit'] and not case['firstHurt'], (width,team,lane,'solo movement unexpectedly fought')")
(out/'fixture.js').write_text(js);(out/'verify.py').write_text(py)
