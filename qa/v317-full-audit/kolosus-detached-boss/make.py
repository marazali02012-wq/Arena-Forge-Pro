"""Derive the isolated linked-portal regression from the long QA sweep."""
from pathlib import Path
here=Path(__file__).resolve().parent
s=(here.parent/'kolosus-lane-parity'/'browser.py').read_text()
s=s.replace(' cycle:()=>window.h10OwnQA.advance(elapsed),',""" portalProbe:()=>{
  const hp=Math.floor(enemySharedHP*.68);
  enemySharedHP=hp;enemyLaneHP=[hp,hp,hp];enemyHP.fill(hp);
  return {portal:hp,boss:qaNeutralBoss.hp};
 },
 cycle:()=>window.h10OwnQA.advance(elapsed),""")
s=s.replace('window.__h10Probe={','window.__afpQaDetachedColossus=u=>!!(window.h10OwnQA&&u&&u===qaNeutralBoss);\nwindow.__h10Probe={')
a=s.index('for a,b in patches.items():')
s=s[:a]+'''if os.getenv('QA_LINK_LEGACY')!='1':
 patches.update({
 b"function syncLinkedObjective(queen,b){\\n      if(!queen||!queenStage(state.stage))":
 b"function syncLinkedObjective(queen,b){\\n      if(!queen||root.__afpQaDetachedColossus?.(queen)||!queenStage(state.stage))",
 b"if(b.portalHP<=0){\\n        if(queen){":b"if(b.portalHP<=0&&!root.__afpQaDetachedColossus?.(objectiveQueen)){\\n        if(queen){",
 b"if(mode==='boss'&&wasPlaying&&isColossusRun()&&!isGuildRun()){\\n        const c=raid(),stage=stageNow(),queen=queenStage(stage);":
 b"if(mode==='boss'&&wasPlaying&&isColossusRun()&&!isGuildRun()){\\n        const qaBoss=liveQueen();if(root.__afpQaDetachedColossus?.(qaBoss)&&outcome===true&&!options.forfeit)return;\\n        const c=raid(),stage=stageNow(),queen=queenStage(stage);",
 })
'''+s[a:]
s=s.replace('   side_phase=[]','   side_phase=[];probe=None')
s=s.replace("    if state['at']<24:","""    if state['at']>=10 and state['at']<20 and probe is None:
     pre=p.evaluate('window.__h10Probe.portalProbe()')
     p.wait_for_timeout(130)
     after=p.evaluate('window.__h10Probe.boss()')
     probe=dict(pre=pre,after=after)
     print('PORTAL-TRACE',probe,flush=True)
     (out/'PORTAL.json').write_text(json.dumps(probe)+'\\n')
     assert after['hp']==pre['boss'],probe
    if state['at']<24:""")
s=s.replace("pageErrors=errors,finished=False,sidePhase=side_phase","pageErrors=errors,finished=False,sidePhase=side_phase,portalControl=probe")
s=s.replace("assert report['finished'] and not errors", "assert probe and report['finished'] and not errors")
(here/'browser.py').write_text(s)
