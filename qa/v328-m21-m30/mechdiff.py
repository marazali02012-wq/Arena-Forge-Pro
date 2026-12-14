import json,sys
a=json.load(open(sys.argv[1]));b=json.load(open(sys.argv[2]))
K=('t','ph','st','x','hp')
diff=0;tot=0
for side in a['rec']:
  for p,q in zip(a['rec'][side],b['rec'][side]):
    tot+=1
    if any(p.get(k)!=q.get(k) for k in K): diff+=1
  if len(a['rec'][side])!=len(b['rec'][side]): diff+=999
print('mech rows',tot,'diff',diff,'ev',a['ev']==b['ev'],'death',a['deathAt']==b['deathAt'],'flags',a['flags'],'->',b['flags'])
