from pathlib import Path
import json,sys
S,C,N,M=[json.loads((Path(d)/'trace.json').read_text()) for d in sys.argv[1:5]]
assert S['sha']==N['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert C['sha']==M['sha']=='efb4b21056228f9ce808a2c05bdaa05d79d5b91d3c9ceabdb01bcb6bd46dc77e'
assert len(C['rows'])==4 and set(N['rows'])==set(M['rows'])=={'740-ally-single','740-ally-blue'}
def mech(r):return {k:r[k] for k in ('ts','state','portal','gameRng','fallen')}
def dome(r):return [q for q in r['draws'] if q['active'][0]=='dome']
def geo(r):return [(q['active'],q['z'],q['t']) for q in dome(r)]
def maxv(rows,key):return max(s[key] for r in rows for s in r['overlay'] if s)
h={}
for k,Q in C['rows'].items():
 P=S['rows'][k]
 assert len(P)==len(Q)==145 and all(mech(p)==mech(q) and geo(p)==geo(q) for p,q in zip(P,Q))
 a,b=maxv(P,'max'),maxv(Q,'max')
 assert a>=200 and b<=111 and maxv(P,'high')==160 and maxv(Q,'high')==0
 h[k]={'ticks':145,'peakAlpha':[a,b],'peakMeanAlpha':[maxv(P,'mean'),maxv(Q,'mean')],'highArea':[maxv(P,'high'),maxv(Q,'high')]}
for k,P in N['rows'].items():
 Q=M['rows'][k]
 assert len(P)==len(Q)==145 and any(dome(r) for r in P)
 assert max(len(dome(r)) for r in P)==1
 assert all(mech(p)==mech(q) and dome(p)==dome(q) and p['overlay']==q['overlay'] for p,q in zip(P,Q)),k
 h[k]={'unchangedTicks':len(P),'drawTicks':sum(bool(dome(r)) for r in P)}
print(json.dumps(h,indent=2))
