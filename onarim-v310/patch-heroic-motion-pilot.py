#!/usr/bin/env python3
"""Experimental clean-room animation easing: 3 existing AF321 rig cards only."""
from pathlib import Path
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'app/src/main/assets/www/index.html'
s=p.read_bytes()
old=b'env.dbg={tau:-1+.99*phase};'
new=b'''// AF310_REPLICA_PILOT: visual anticipation only; keep the real hit clock.
      let motionPhase=phase;
      if(!env.stun){
        if(u.heroType==='af37_kilicli_asker')motionPhase=phase*phase*(3-2*phase);
        else if(u.heroType==='af37_agir_zirhli')motionPhase=phase*phase;
        else if(u.heroType==='af37_orman_okcu')motionPhase=1-(1-phase)*(1-phase);
      }
      env.dbg={tau:-1+.99*motionPhase};'''
if s.count(new)==1 and s.count(old)==0:print('motion pilot already applied');sys.exit(0)
if s.count(old)!=1:raise SystemExit('unexpected motion anchor')
p.write_bytes(s.replace(old,new,1));print('3-card visual anticipation pilot applied')
