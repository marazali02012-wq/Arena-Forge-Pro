from pathlib import Path
import sys
s=Path(__file__).with_name('crowd-overlay-audit.cjs').read_text()
# Record independent geometric features; not a runtime patch.
old='g.oldErr+=old.sum;g.newErr+=now.sum;'
new='''if(i%2===0){const live=A.tipPoint(K,M,[Math.abs(V[0]),0,0,V[3],0,0]), cached=u.lastTip, handGap=Math.hypot(hand[0]-u.lastHand[0],hand[1]-u.lastHand[1])*Math.abs(V[3]); rows.push({n,width,phase,age,lag:f-u.lastBake,handGap,tipGap:Math.hypot(live[0]-cached[0],live[1]-cached[1]),old:old.sum,next:now.sum});}g.oldErr+=old.sum;g.newErr+=now.sum;'''
assert s.count(old)==1;s=s.replace(old,new)
s=s.replace('report=[],images=[]','report=[],images=[],rows=[]')
s=s.replace('u.lastBake=f;u.lastHand=hand;','u.lastBake=f;u.lastHand=hand;u.lastTip=A.tipPoint(K,M,[Math.abs(V[0]),0,0,V[3],0,0]);')
s=s.replace('JSON.stringify({report,scope:', 'JSON.stringify({report,rows,scope:')
# Two different workloads. Keep original for discovery and shifted timing/order for validation.
if '--holdout' in sys.argv:
 s=s.replace('[10,20,30,50]','[12,24,36,48]').replace('((f+i*3)%30)/30','((f+i*7+5)%30)/30').replace('i%3!==0','i%4!==0')
if '--validation' in sys.argv:
 s=s.replace('[10,20,30,50]','[8,18,32,44]').replace('((f+i*3)%30)/30','((f+i*11+9)%30)/30').replace('i%3!==0','i%5!==0').replace('i%4<2?1:-1','i%3===0?1:-1')
Path(sys.argv[1]).write_text(s)
