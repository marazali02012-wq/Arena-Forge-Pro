from pathlib import Path
import json,sys
a,b,out=map(Path,sys.argv[1:])
a,b=[json.loads((x/'checks.json').read_text()) for x in (a,b)]
assert len(a['runs'])==len(b['runs'])==12
events=[]
for x,y in zip(a['runs'],b['runs'],strict=True):
 assert x==y,(x['width'],x['team'],x['lane'])
 w,t,l=x['width'],x['team'],x['lane'];i=x['deadTick'];rows=x['rows']
 assert i>1 and rows[i-2]['unit'][1]>0 and rows[i-1]['unit'][1]<=0
 assert all(r['alive'] for r in rows[:i-1])
 assert all(not r['alive'] for r in rows[i-1:])
 g=[r for r in rows if r['graves']]
 assert g and all(len(r['graves'])==1 for r in g), (w,t,l)
 assert all(r['graves'][0][:2]==[t,l] for r in g)
 assert any(r['painted'] for r in g)
 assert all(p[:2]==[t,l] for r in g for p in r['painted'])
 assert not rows[-1]['graves'],(w,t,l,'grave did not expire')
 events.append(dict(width=w,team=t,lane=l,death_tick=i,previous_hp=rows[i-2]['unit'][1],hp=rows[i-1]['unit'][1],visible_ticks=sum(bool(r['painted']) for r in g)))
out.write_text(json.dumps(events,indent=2))
print('12/12 real lethal hits; single lane/team grave, painted and expired; 2,880 matching rows')
