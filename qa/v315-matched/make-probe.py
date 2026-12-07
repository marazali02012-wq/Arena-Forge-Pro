from pathlib import Path
import sys

source, output = map(Path, sys.argv[1:3])
original = source.read_bytes()
anchor = b"   start(forceCanvas,classic){"
assert original.count(anchor) == 1
extra = b'''   startMatched(forceCanvas,classic){
     if(active||playing)throw Error('matched setup requires an idle game');
     profile.trophies=0;profile.battles=0;
     const r=this.start(forceCanvas,classic);
     return {...r,map:af349ArenaKeyForCurrentMode(),trophies:profile.trophies,battles:profile.battles,seed:window.__afSeed};
   },
   mapState:()=>({playing,map:af349ArenaKeyForCurrentMode(),paintedMap:AFP295_STATE.activeKey||null,ready:!!window.__AFPBattleSceneFrameReady}),
'''
result = original.replace(anchor, extra + anchor)
assert result.replace(extra + anchor, anchor) == original
output.write_bytes(result)
