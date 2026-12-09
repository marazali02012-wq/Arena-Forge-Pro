from pathlib import Path
import hashlib,sys
BASE='7923f4fc81b403ca9c4ff3919cd4cce167cc4bad717ccbca5a1e766469909556'
def apply(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 start=b' function colossusStep(){\n  const c=onlineCtx(),s=window.__AFPColossusState;\n  if(!c||c.modeId!==\'colossus\'||!c.authority||!s||!playing||gameMode!==\'duel\')return;\n  const nowElapsed=Number(elapsed)||0,dt='
 assert raw.count(start)==1
 a=raw.index(start); b=raw.index(b' const tickWithColossus=tick;',a)
 original=raw[a:b]
 core=original.replace(start,b' function afpColossusObjectiveStep(s,nowElapsed,units,showBattleEvent,af327DealDamage,endGame){\n  const dt=',1)
 wrapper=b''' function colossusStep(){
  const c=onlineCtx(),s=window.__AFPColossusState;
  if(!c||c.modeId!=='colossus'||!c.authority||!s||!playing||gameMode!=='duel')return;
  return afpColossusObjectiveStep(s,Number(elapsed)||0,units,showBattleEvent,af327DealDamage,endGame);
 }
'''
 out=raw[:a]+core+wrapper+raw[b:]
 old=b"   const result=oldStart.call(this,'arena',seed,opponent,matchId,seat);"
 new=b"   if(modeId==='colossus'&&![1,2].includes(Number(seat)))throw new Error('D\xc3\xb6rt oyunculu Kolosus motoru hen\xc3\xbcz haz\xc4\xb1r de\xc4\x9fil.');\n"+old
 assert out.count(old)==1
 out=out.replace(old,new,1)
 assert out.replace(new,old,1).replace(core+wrapper,original,1)==raw
 return out
if __name__=='__main__':
 src,dst=map(Path,sys.argv[1:]); assert not dst.exists();out=apply(src.read_bytes());dst.write_bytes(out);print(hashlib.sha256(out).hexdigest())
