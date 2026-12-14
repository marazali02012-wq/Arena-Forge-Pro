import json,sys
a=json.load(open(sys.argv[1]));b=json.load(open(sys.argv[2]))
keys=['t','ph','st','x','hp']
d=0;n=0
for team in ('ally','enemy'):
  for r1,r2 in zip(a['rec'][team],b['rec'][team]):
    n+=1
    if any(r1.get(k)!=r2.get(k) for k in keys): d+=1
  if len(a['rec'][team])!=len(b['rec'][team]): d+=1000
print('rows',n,'mechDiff',d,'ev',a['ev']==b['ev'],a['ev'],'deathAt',a['deathAt']==b['deathAt'],'flags',a['flags'],'->',b['flags'])
