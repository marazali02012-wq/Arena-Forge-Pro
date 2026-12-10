#!/usr/bin/env python3
import argparse, hashlib
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('input',type=Path); p.add_argument('output',type=Path); p.add_argument('--sha',required=True)
a=p.parse_args(); b=a.input.read_bytes(); assert hashlib.sha256(b).hexdigest()==a.sha
s=b.decode()
old="let af316Lane=-1;af320Order.forEach(u=>"
new="""let af316Lane=-1;let af320BodyOrder=af320Order;
 // Solo Colossus: a directly adjacent, grounded M01 with an actual melee lock is in front.
 // Only swap adjacent body draws; ground shadows, simulation order and HUD order stay untouched.
 if(af321Mode==='2d'&&gameMode==='boss'&&!window.__AFPOnlineContext?.active&&window.__AFPColossusPvEContext?.active){
  const i=af320Order.findIndex(u=>u.team==='enemy'&&u.hp>0&&(u.isBoss||u.enemyType==='boss')&&!af290Unit(u)&&!u._afp177CaptiveBy&&!(u._afp177CaptiveUntil>elapsed));
  const boss=af320Order[i],m=af320Order[i-1];
  if(m?.heroType==='af37_kilicli_asker'&&m.team==='ally'&&m.lane===boss.lane&&m._afTgt===boss&&af316DepthOrdinary(m)
     &&Math.abs(boss.x-m.x)<=unitAttackRange(m)&&['idle','walk','attack','hurt'].every(afpColossusAtlasImageV36074)){
    af320BodyOrder=af320Order.slice();af320BodyOrder[i-1]=boss;af320BodyOrder[i]=m;
  }
 }
 af320BodyOrder.forEach(u=>"""
assert s.count(old)==1
out=s.replace(old,new);assert out.replace(new,old)==s
a.output.write_bytes(out.encode());print(hashlib.sha256(out.encode()).hexdigest())
