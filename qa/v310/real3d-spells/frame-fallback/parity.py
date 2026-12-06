import json,sys
exclude=set('drawCalls shots2 syntheticLost crest flight layer aim ember orb vis'.split())
def clean(r):
 for k in ('init','after'):
  r[k]=[{i:j for i,j in d.items() if i not in exclude} for d in r[k]]
 r['frame']={i:j for i,j in r['frame'].items() if i not in exclude}
 return r
base=clean(json.load(open(sys.argv[1]+'/row.json')))
for p in sys.argv[2:]:
 cur=clean(json.load(open(p+'/row.json')))
 assert cur==base,p
 print('EXACT gameplay/other impacts:',p,'frames',len(cur['init'])+1+len(cur['after']))
