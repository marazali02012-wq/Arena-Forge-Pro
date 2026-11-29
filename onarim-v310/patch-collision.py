#!/usr/bin/env python3
"""v310-01: clamp ordinary movement against live, targetable opponents."""
from pathlib import Path
import sys

path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1] / 'app/src/main/assets/www/index.html'
old = b'''    if(!hostileBarrier&&other.team!==u.team)continue;
    if(other.isBarrier&&other.team===u.team)continue;'''
new = b'''    if(!hostileBarrier&&other.team!==u.team){
      // v310-01: ordinary marching may not cross a living, targetable opponent.
      // Keep intentional hidden/airborne/burrow/captive movement and ability impacts intact.
      if(af264Hidden(u)||af264Hidden(other)||af264Buried(u)||afp179IsBuried(u)||afp179IsBuried(other)||u._afp177CaptiveBy||other._afp177CaptiveBy)continue;
      // Physical clearance cannot exceed either combatant's attack reach: avoid melee deadlock.
      const gap=Math.max(0,Math.min(requiredUnitGap(u,other,u.lane),unitAttackRange(u)*.96,unitAttackRange(other)*.96));
      if(!Number.isFinite(gap))throw new Error('v310-01 invalid hostile clearance');
      if(delta>0&&other.x>u.x&&next>=other.x-gap)next=Math.min(next,other.x-gap);
      else if(delta<0&&other.x<u.x&&next<=other.x+gap)next=Math.max(next,other.x+gap);
      continue;
    }
    if(other.isBarrier&&other.team===u.team)continue;'''
data=path.read_bytes()
if data.count(new)==1 and data.count(old)==0:
    print('v310-01 already applied');sys.exit(0)
if data.count(old)!=1 or data.count(new):raise SystemExit('v310-01 expected exactly one original movement anchor')
path.write_bytes(data.replace(old,new,1));print('v310-01 hostile movement guard applied')
