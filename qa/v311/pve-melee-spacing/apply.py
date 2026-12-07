"""Extend the proven ranked stand-off to ordinary PvE melee, not boss bodies."""
import hashlib
import sys
from pathlib import Path

source = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(source).hexdigest() == '578fe00ea5c89c52a969d9122fbcd68e8bcdf9f08ce187b3ccbdd94ab275881e'
before = b"""  // First rollout only in 1v1 lane modes; special teleport, bosses, carries and barriers keep their old rules.
  if((gameMode!=='arena'&&gameMode!=='duel')||afHeroicSpecialClearance(a)||afHeroicSpecialClearance(b))return old;"""
after = b"""  // PvE uses the same movement-only clearance as the ranked lane. Boss/carry/barrier rules stay unchanged.
  const standardLane=gameMode==='arena'||gameMode==='duel';
  const soloLane=(gameMode==='tower'||gameMode==='sky'||gameMode==='echo'||gameMode==='campaign')
    &&!window.__AFPOnlineContext?.active&&!afpGuildRun();
  if((!standardLane&&!soloLane)||afHeroicSpecialClearance(a)||afHeroicSpecialClearance(b))return old;
  if(soloLane&&(a._af205Boss||b._af205Boss||a._afp263Boss||b._afp263Boss||a._afpColossus||b._afpColossus))return old;
  // The front-line rule is not a rear/flank attack interrupt.
  if(soloLane&&((a.team==='ally'?1:-1)*(b.x-a.x)<=0||a.isAir||b.isAir))return old;"""
assert source.count(before) == 1
Path(sys.argv[2]).write_bytes(source.replace(before,after))
