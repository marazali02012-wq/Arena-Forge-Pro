#!/usr/bin/env python3
"""M01 only: do not start speculative attack pose while feet are still marching."""
from pathlib import Path
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'app/src/main/assets/www/index.html'
s=p.read_bytes()
a=b"  if(!eng&&!shooter&&!stun&&u._afTgt&&u._afTgt.hp>0&&u._afGap!=null){"
b=b"""  // AF310_M01_LOCOMOTION: M01 must plant its feet before speculative anticipation.
  // Actual wind-up, impact and ability pose still follow the existing simulation events.
  const m01Approaching=u.heroType==='af37_kilicli_asker'&&st.lastX!=null&&Math.abs(x-st.lastX)>.05;
  if(!eng&&!m01Approaching&&!shooter&&!stun&&u._afTgt&&u._afTgt.hp>0&&u._afGap!=null){"""
if s.count(b)==1 and s.count(a)==0:print('M01 locomotion already applied');sys.exit(0)
if s.count(a)!=1:raise SystemExit('unexpected approach pose anchor')
p.write_bytes(s.replace(a,b,1))
print('M01 approach pose guard applied')
