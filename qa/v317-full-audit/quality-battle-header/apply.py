from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:])
data=src.read_bytes()
assert hashlib.sha256(data).hexdigest()=='7c8ce8badbd2c22fc9174135bd0a1cfffc70c7f767b7322e0582c0ca4e9d52fe'
anchor=b'<style id="afp36086-hud-layout">'
patch=b'''<style id="afp-v317-commander-label-clip">
/* Keep the same HUD boxes and horizontal bounds; let the last line finish painting. */
@supports (clip-path:inset(0 0 -10px 0)){
  @media (orientation:landscape) and (min-width:650px) and (max-height:420px){
    #hud.battle-live #duelHeader,#hud.battle-live #duelHeader .duelProfile{
      overflow:visible;
      clip-path:inset(0 0 -10px 0);
    }
  }
}
</style>
'''
assert data.count(anchor)==1
data=data.replace(anchor,patch+anchor)
dst.write_bytes(data)
print(hashlib.sha256(data).hexdigest())
