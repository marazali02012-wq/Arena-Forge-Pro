#!/usr/bin/env python3
"""Transmit only a currently active M01 assist visual timestamp; no combat state changes."""
from pathlib import Path
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'app/src/main/assets/www/index.html'
s=p.read_bytes()
if b'/* AF310_M01_SNAPSHOT */' in s:
    print('M01 snapshot already applied');sys.exit(0)
def replace(a,b):
    global s
    if s.count(a)!=1:raise SystemExit('M01 snapshot anchor mismatch: '+str(a[:100]))
    s=s.replace(a,b,1)
replace(b'      if(u._afTgt?.hp>0)item.attackTargetId=af330Uid(u._afTgt);',b'''      /* AF310_M01_SNAPSHOT */ 
      if(u.heroType==='af37_kilicli_asker'&&Number.isFinite(u._af310M01AssistAt)&&elapsed-u._af310M01AssistAt>=0&&elapsed-u._af310M01AssistAt<.26)item._af310M01AssistAt=u._af310M01AssistAt;
      if(u._afTgt?.hp>0)item.attackTargetId=af330Uid(u._afTgt);''')
replace(b'      u.af291Captor=clamp(raw.af291Captor,0,100000000,0);',b'''      if(u.heroType!=='af37_kilicli_asker'||!Number.isFinite(raw._af310M01AssistAt)||raw._af310M01AssistAt<0||raw._af310M01AssistAt>snapshot.elapsed||snapshot.elapsed-raw._af310M01AssistAt>=.26)delete u._af310M01AssistAt;
      u.af291Captor=clamp(raw.af291Captor,0,100000000,0);''')
p.write_bytes(s)
print('M01 active assist snapshot visual field applied')
