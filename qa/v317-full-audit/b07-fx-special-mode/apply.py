"""On explicit result-to-mode returns, release the same idle FX even with the main menu hidden."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3]); d=src.read_bytes()
assert hashlib.sha256(d).hexdigest()=='2ec02331548e7f81eacba81acfec81a8c1c616cea4b31dc1b15c13da85d44ad8'
def edit(a,b):
 global d
 assert d.count(a)==1,a
 d=d.replace(a,b)
edit(b'function afQueueRigGpuIdleRelease(){',b'function afQueueRigGpuIdleRelease(explicitModeReturn=false){')
edit(b"""    // Same idle boundary as rig textures; keep warm while a new match is opening.
    if(!playing && $('menu') && !$('menu').classList.contains('hide') &&
       $('end')?.classList.contains('hide') && !$('af332Vs'))afp298ReleaseIdle();
""",b"""    // An explicit result-to-mode return can leave the main menu hidden.
    const idleMenu=explicitModeReturn || ($('menu') && !$('menu').classList.contains('hide'));
    if(!playing && idleMenu && $('end')?.classList.contains('hide') &&
       !$('af332Vs'))afp298ReleaseIdle();
""")
edit(b'releaseResultBattleArt:()=>{if(playing)return false;afBatchBitmapPool?.releaseReady();window.AFNewMinions?.releaseHD?.();afQueueRigGpuIdleRelease();return true;}',
     b'releaseResultBattleArt:()=>{if(playing)return false;afBatchBitmapPool?.releaseReady();window.AFNewMinions?.releaseHD?.();afQueueRigGpuIdleRelease(true);return true;}')
dst.write_bytes(d);print(hashlib.sha256(d).hexdigest())
