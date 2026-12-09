"""Extend the no-fixed-opening-card regression with a real side-lane opening."""
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root.parent/'kolosus-natural-sweep'/'browser.py').read_text()
# Keep the three anchors separate: selection, target retention, and in-flight validation.
needle='patches={'
lane_patches="""patches={
 b"const bossRaidQueenCrossLane=!!(gameMode==='boss'&&s.team":b"const bossRaidQueenCrossLane=!!(s.target!==qaNeutralBoss&&gameMode==='boss'&&s.team",
 b"const bossRaidQueen=!!(gameMode==='boss'&&u&&u.team":b"const bossRaidQueen=!!(target!==qaNeutralBoss&&gameMode==='boss'&&u&&u.team",
 b"const bossRaidQueenTarget=!!(gameMode==='boss'&&!afpGuildRun()":b"const bossRaidQueenTarget=!!(e!==qaNeutralBoss&&gameMode==='boss'&&!afpGuildRun()",
"""
assert s.count(needle)==1
s=s.replace(needle,lane_patches)
s=s.replace(' raw=raw.replace(a,b)'," if not (os.getenv('QA_LEGACY')=='1' and a.startswith(b'const bossRaidQueen')):raw=raw.replace(a,b)")
s=s.replace("state=snap()", "state=snap()")
s=s.replace("   state=first\n","   state=first\n   side_phase=[]\n")
s=s.replace("time.monotonic()-started<55 and len(trace)<48","time.monotonic()-started<100 and len(trace)<72")
old="""    if state['boss']['hp']==0 or not state['playing']:break
    rev+=1;broadcast(state,rev)"""
new="""    if state['at']<24:
     side_phase.append(dict(at=round(state['at'],3),bossHP=state['boss']['hp'],units=len(state['units'])))
    if state['boss']['hp']==0 or not state['playing']:break
    rev+=1;broadcast(state,rev)"""
assert s.count(old)==1;s=s.replace(old,new)
s=s.replace("    v.locator('button[data-lane=\"1\"]').click()", """    lane=(0 if (slot<2) else 2) if state['at']<24 else 1
    v.locator(f'button[data-lane="{lane}"]').click()""")
s=s.replace("assert row['seat']==slot+1 and row['cardId']==card['id']","assert row['seat']==slot+1 and row['cardId']==card['id'] and row['lane']==lane")
s=s.replace("trace.append(dict(seat=slot+1,name=card['name'],energy", "trace.append(dict(at=round(state['at'],3),lane=lane,seat=slot+1,name=card['name'],energy")
s=s.replace("pageErrors=errors,finished=False)","pageErrors=errors,finished=False,sidePhase=side_phase)")
s=s.replace("   p.screenshot(path=str(out/'after.png'))","""   p.screenshot(path=str(out/'after.png'))
   report['sameLanePassed']=bool(side_phase) and all(x['bossHP']==first['boss']['hp'] for x in side_phase)
   report['sidePhaseSeconds']=side_phase[-1]['at'] if side_phase else 0
   report['usedLanes']=sorted({a['lane'] for a in trace if a['ok']})""")
s=s.replace("assert report['finished'] and not errors,report", """assert report['finished'] and not errors and report['sameLanePassed'] and report['usedLanes']==[0,1,2] and report['clock']>=24,report""")
(root/'browser.py').write_text(s)
