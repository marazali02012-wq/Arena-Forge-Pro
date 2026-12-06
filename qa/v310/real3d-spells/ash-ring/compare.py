from pathlib import Path
import json,sys
a,b=(json.loads(Path(f).read_text()) for f in sys.argv[1:3])
assert a['low']==b['low']
assert [r['key'] for r in a['rows']]==[r['key'] for r in b['rows']]
count={k:0 for k in ['cases','ticks','draws','sameOpening','newDraw','doubleDraw','nativeZones']}
exclude={'mesh','base','layer','atlas','failCount'}
for p,q in zip(a['rows'],b['rows']):
 x,y=p['trace'],q['trace'];assert len(x)==len(y),p['key']
 assert {i:j for i,j in p['pre'].items() if i!='real'}=={i:j for i,j in q['pre'].items() if i!='real'},p['key']
 count['cases']+=1
 for i,(r,s) in enumerate(zip(x,y)):
  if 'meteor' in p['key']: exclude={'mesh','base','layer','atlas','flights','failCount'}
  else: exclude={'mesh','base','layer','atlas','failCount'}
  assert {i:j for i,j in r.items() if i not in exclude}=={i:j for i,j in s.items() if i not in exclude},(p['key'],i,{k:(r[k],s[k]) for k in r if k not in exclude and r[k]!=s[k]})
  assert r['atlas']==s['atlas'],(p['key'],i,'opening atlas changed')
  count['ticks']+=1;count['draws']+=r['render'];count['sameOpening']+=r['atlas']
  count['newDraw']+=len(s['mesh']);count['doubleDraw']+=len(s['mesh'])==2
  count['nativeZones']+=len(r['zones'])
print(json.dumps(count))
