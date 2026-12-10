#!/usr/bin/env python3
import json,sys
from pathlib import Path
def rows(s):return json.loads(Path(s,'trace.json').read_text())['rows']
old,new=map(rows,sys.argv[1:3])
bad=[]
for k,o in old.items():
 n=new[k];prev={};max_d=0;max_x=0;max_stock_jump=0;max_new_jump=0
 for i,(a,b) in enumerate(zip(o,n,strict=True)):
  for q,r in zip(a['paint'],b['paint'],strict=True):
   assert q['layout']==r['layout'] and q['layout'],(i,q,r)
   key=q['layout']['id'];d=r['x']-q['x']
   assert abs(d)<=28.01
   max_x=max(max_x,abs(d))
   if key in prev and prev[key][0]==i-1:
    jump=abs(d-prev[key][1]);max_d=max(max_d,jump)
    s_jump=abs(q['x']-prev[key][2]);c_jump=abs(r['x']-prev[key][3])
    max_stock_jump=max(max_stock_jump,s_jump);max_new_jump=max(max_new_jump,c_jump)
    if jump>3.25 and c_jump>max(s_jump,3.25)+.05:
     bad.append((k,i,key,q['t'],round(jump,3),round(s_jump,3),round(c_jump,3),round(q['alpha'],3)))
   prev[key]=(i,d,q['x'],r['x'])
 print(k,'max deviation',max_x,'max induced transition',max_d,'raw stock/after max',max_stock_jump,max_new_jump)
print('temporal > 3.25 px / 16ms while visible:',bad[:20], 'count',len(bad))
raise SystemExit(bool(bad))
