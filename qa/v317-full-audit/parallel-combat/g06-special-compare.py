from pathlib import Path
import json,sys,math
P,Q=(json.loads((Path(x)/"trace.json").read_text()) for x in sys.argv[1:3])
assert P['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert Q['sha']=='d708e4ce52391a949e084f8c02e1049e9d2760647a758d1862c75d8904f0766b'
assert set(P['rows'])==set(Q['rows'])=={f'{w}-{t}-1' for w in (740,800) for t in ('ally','enemy')}
def mechanics(r):
 s=r['socket']
 return (r['ts'],r['gameRng'],r['portal'],*[tuple(r[k][x] for x in ('hp','x','stun','cd','phase','hit','hitAt')) for k in ('a','b')],r['b']['slow'],s['fx'],[a[:2]+a[4:] for a in s['arrows']],s['resolved'])
out={}
for k,a in P['rows'].items():
 b=Q['rows'][k]
 assert len(a)==len(b)==110
 assert all(mechanics(x)==mechanics(y) for x,y in zip(a,b)),k
 assert not any(x['socket']['frozen'] for x in a),k
 frames=[i for i,x in enumerate(b) if x['socket']['frozen']]
 assert frames==list(range(33,42)) and all(len(b[i]['socket']['frozen'])==1 for i in frames)
 first=b[33]['socket']
 assert math.dist(first['bow'],first['frozen'][0][:2])<.000001 and b[33]['a']['phase']==2 and first['grip']
 assert all(b[i]['socket']['frozen'][0][-2]>b[i-1]['socket']['frozen'][0][-2] for i in frames[1:])
 assert b[42]['b']['hp']-b[41]['b']['hp']==-12 and abs(b[42]['b']['slow']-b[42]['ts']-2.8)<.00001
 assert not any(s['socket']['frozen'] for s in b[:33]+b[42:])
 def reach(r):return math.dist(r['socket']['back'],r['socket']['hand'])
 assert reach(b[32])<reach(a[32])-10
 out[k]={'framesCompared':len(a),'visibleFrames':frames,'stockFrames':0,'launch':round(b[33]['ts'],2),'impact':round(b[42]['ts'],2),'realHpLoss':12,'slowSeconds':2.8,'launchGapCSS':math.dist(first['bow'],first['frozen'][0][:2]),'drawHandSeparationCSS':[reach(a[32]),reach(b[32])]}
print(json.dumps(out,indent=2))
