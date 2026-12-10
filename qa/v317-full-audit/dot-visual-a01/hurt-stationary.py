"""Build trace-only hurt harness for a real arrow against a stationary minion."""
from pathlib import Path
import sys
root,out=map(Path,sys.argv[1:])
out.mkdir(exist_ok=True)
js=(root/'fixture.js').read_text()
py=(root/'verify.py').read_text()
def edit(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
js=edit(js,"v.speed=w.speed=0;v.mass=w.mass=.65;","u.speed=v.speed=w.speed=0;v.mass=w.mass=.65;")
js=edit(js,"enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();","window.__qaA01HurtPaint=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();")
js=edit(js,"p:[allySharedHP,enemySharedHP],e:window.__afLastDrawError||null","p:[allySharedHP,enemySharedHP],paint:window.__qaA01HurtPaint.slice(),e:window.__afLastDrawError||null")
py=edit(py,"doc=doc_source.replace(marker,(folder/'fixture.js').read_bytes()+marker)","""doc=doc_source.replace(marker,(folder/'fixture.js').read_bytes()+marker)
look=b'return {top: y - y0 - top * scale, muzzleX:'
assert doc.count(look)==1
log=b\"if(type==='afn_gece_yirticisi' && window.__qaA01HurtPaint)window.__qaA01HurtPaint.push({state,frame,team});\"
doc=doc.replace(look,log+look)
""")
py=edit(py,"assert case['rows'][0]['unit'][0]!=case['rows'][-1]['unit'][0], (width,team,lane,'no movement')","assert case['rows'][0]['unit'][0]==case['rows'][9]['unit'][0], (width,team,lane,'stationary pre-hit fixture moved')")
py=edit(py,"assert case['firstHit'], (width,team,lane,'no real attack')","assert case['firstHurt'], (width,team,lane,'no real incoming damage')")
(out/'fixture.js').write_text(js)
(out/'verify.py').write_text(py)
