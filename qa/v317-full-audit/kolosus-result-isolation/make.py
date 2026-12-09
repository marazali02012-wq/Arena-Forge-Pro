"""Build an isolated H10 QA candidate that never enters the solo result path."""
from pathlib import Path
here=Path(__file__).resolve().parent
s=(here.parent/'kolosus-poison-owner'/'browser.py').read_text()
def swap(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)

swap('const qaPoisonTicks=[];', '''const qaPoisonTicks=[];
let qaFrozenAt=null;
window.__h10InterceptSoloEnd=()=>{
 if(gameMode!=='boss'||!window.h10OwnQA||!qaNeutralBoss||window.__h10LegacyEnd)return false;
 if(qaNeutralBoss.hp===0&&qaFrozenAt===null){
  qaFrozenAt=elapsed;
  playing=false;
  try{afBattleDragAbort('qa-boss-end');}catch(_){}
 }
 return true;
};
const qaRewardFields=()=>({
 credits:profile.credits,trophies:profile.trophies,xp:profile.xp,wins:profile.wins,battles:profile.battles,
 colossus:Object.fromEntries(['level','highest','wins','losses','history','lastResult'].map(k=>[k,profile.afpColossusRaid?.[k]??null]))
});
''')
swap('window.__h10Probe={poisonTicks:', '''window.__h10Probe={
 endState:()=>({playing,elapsed,frozenAt:qaFrozenAt,legacy:!$('end').classList.contains('hide'),
  message:document.querySelector('#h10-neutral-result')?.textContent??null,
  enemyPortal:enemySharedHP,rewards:qaRewardFields()}),
 controlledFinish:()=>af327DealDamage(qaNeutralBoss,qaNeutralBoss.hp*100,{team:'ally',kind:'spell'}),
 presentReceipt:r=>{
  if(qaFrozenAt===null||qaNeutralBoss.hp!==0||r?.kind!=='boss_defeated'||r.receipt?.event_id!==r.eventId||
     r.eventId!=='boss_defeated:'+r.atRevision||r.receipt.revision!==r.atRevision)return false;
  const current=document.querySelector('#h10-neutral-result');
  if(current)return current.dataset.event===r.eventId;
  const panel=document.createElement('div');panel.id='h10-neutral-result';panel.setAttribute('role','status');panel.dataset.event=r.eventId;
  panel.textContent='Kolosus yenildi';panel.style.cssText='position:fixed;top:20%;left:50%;transform:translateX(-50%);z-index:2147483647;padding:12px 22px;background:#231a17;color:#ffe9b5;border:1px solid #987448;border-radius:8px;font:bold 16px system-ui';
  document.body.append(panel);return true;
 },
 poisonTicks:''')
swap("for a,b in patches.items():",'''patches.update({
 b"function endGame(v,customText='',options={}){":b"function endGame(v,customText='',options={}){if(window.__h10InterceptSoloEnd?.())return;",
 b"if(wasQueen&&target.hp<=0&&isBoss()){":b"if(wasQueen&&target.hp<=0&&isBoss()&&!root.__h10InterceptSoloEnd?.()){",
 b"function finishLinkedWin(reason){":b"function finishLinkedWin(reason){if(root.__h10InterceptSoloEnd?.())return false;",
})
key=next(k for k in patches if k.startswith(b"if(mode==='boss'&&wasPlaying&&isColossusRun()"))
patches[key]=patches[key].replace(b"const qaBoss=liveQueen();",b"if(root.__h10InterceptSoloEnd?.())return;const qaBoss=liveQueen();")
for a,b in patches.items():''')
swap('   initial=p.evaluate("window.__h10Probe.init()")', '''   end_variant=os.getenv('QA_RESULT_VARIANT','fixed')
   p.evaluate('flag=>window.__h10LegacyEnd=flag',end_variant=='legacy')
   initial=None if end_variant=='solo' else p.evaluate("window.__h10Probe.init()")
   start_end=p.evaluate('window.__h10Probe.endState()')''')
swap("   if os.getenv('QA_CONTROL_POISON')=='1':",'''   if os.getenv('QA_CONTROL_END')=='1':
    p.evaluate('window.__h10Probe.controlledFinish()')
    p.wait_for_function('!window.__h10Probe.endState().playing')
    end=p.evaluate('window.__h10Probe.endState()')
    p.wait_for_timeout(200)
    late=p.evaluate('window.__h10Probe.endState()')
    result=dict(width=width,variant=end_variant,start=start_end,end=end,late=late,pageErrors=errors)
    (out/'CONTROL.json').write_text(json.dumps(result,indent=2)+'\\n')
    p.screenshot(path=str(out/'after.png'))
    assert not errors
    if end_variant=='solo':assert end['legacy'] and end['rewards']['wins']==start_end['rewards']['wins']+1,result
    else:assert not end['legacy'] and start_end['rewards']==end['rewards'] and end['frozenAt']==late['elapsed'] and end['message'] is None,result
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   if os.getenv('QA_CONTROL_POISON')=='1':''')
swap("    rev+=1;broadcast(final,rev,dict(views=4",'''    p.wait_for_function('!window.__h10Probe.endState().playing')
    report['beforeReceipt']=p.evaluate('window.__h10Probe.endState()')
    p.screenshot(path=str(out/'waiting.png'))
    assert not report['beforeReceipt']['legacy'] and report['beforeReceipt']['message'] is None,report['beforeReceipt']
    assert report['beforeReceipt']['rewards']==start_end['rewards'],report['beforeReceipt']
    assert not p.evaluate("window.__h10Probe.presentReceipt({kind:'boss_defeated',eventId:'boss_defeated:1',atRevision:1})")
    assert call(json.dumps(dict(op='finish'))) is None
    rev+=1;broadcast(final,rev,dict(views=4''')
swap("    report['finished']=True",'''    assert p.evaluate('r=>window.__h10Probe.presentReceipt(r)&&window.__h10Probe.presentReceipt(r)',outcome)
    assert p.locator('#h10-neutral-result').count()==1
    report['afterReceipt']=p.evaluate('window.__h10Probe.endState()')
    assert report['afterReceipt']['message']=='Kolosus yenildi' and not report['afterReceipt']['legacy']
    assert report['afterReceipt']['rewards']==start_end['rewards']
    report['finished']=True''')
(here/'browser.py').write_text(s)
