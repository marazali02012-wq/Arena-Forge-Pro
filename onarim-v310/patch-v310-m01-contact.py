#!/usr/bin/env python3
"""Isolated M01 contact candidate; exact original v309 input, no UI changes."""
import argparse, hashlib
from pathlib import Path
BASE='44660d8b0817349fa932c7ee7b77ffd0e8cecd41eedf1eafd1ab170b86817908'
OLD='    if(!hostileBarrier&&other.team!==u.team)continue;'
NEW='''    if(!hostileBarrier&&other.team!==u.team){
      // M01: ordinary visible sword cards cannot walk through an opposing sword card.
      // Preserve intentional siege, portal locks, captive/hidden units and other roles.
      if(u.heroType==='af37_kilicli_asker'&&other.heroType==='af37_kilicli_asker'&&
          af290Unit(u)&&af290Unit(other)&&!u._afPortalLock&&!other._afPortalLock&&
          !u._afp177CaptiveBy&&!other._afp177CaptiveBy&&
          !af264Hidden(u)&&!af264Hidden(other)&&!af264Buried(u)&&!afp179IsBuried(u)&&!afp179IsBuried(other)){
        const gap=Math.min(requiredUnitGap(u,other,u.lane),unitAttackRange(u)*.90,unitAttackRange(other)*.90);
        if(delta>0&&other.x>=u.x&&next>=other.x-gap)next=Math.min(next,other.x-gap);
        else if(delta<0&&other.x<=u.x&&next<=other.x+gap)next=Math.max(next,other.x+gap);
      }
      continue;
    }'''
def patch(raw):
    if hashlib.sha256(raw).hexdigest()!=BASE:raise ValueError('unexpected baseline')
    s=raw.decode('utf-8');a=s.index('function moveUnitWithSpacing(u, delta){');b=s.index('let af316Raf=0;',a)
    body=s[a:b]
    if body.count(OLD)!=1:raise ValueError('movement anchor mismatch')
    return (s[:a]+body.replace(OLD,NEW,1)+s[b:]).encode('utf-8')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    if a.source.resolve()==a.output.resolve():p.error('separate output required')
    a.output.write_bytes(patch(a.source.read_bytes()))
