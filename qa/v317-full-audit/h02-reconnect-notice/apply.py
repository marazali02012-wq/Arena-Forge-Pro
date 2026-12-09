"""V317 H02: dismiss reconnect notice without tearing down the active match."""
import hashlib,sys
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
basis='56fc91b8d440702c63b22076376bf91df7a243ccd5f9402e74e405e84d2af886'
assert hashlib.sha256(raw).hexdigest()==basis,'Unexpected input; apply the checked bot-consent patch first'
s=raw.decode('utf-8')
def once(t,a,b):
    assert t.count(a)==1,a
    return t.replace(a,b,1)
s=once(s,"if(c&&!c.disabled){c.click();if(x)x.click();}else if(x&&q.dataset.stage==='done')x.click();",
         "if(q.dataset.stage==='reconnect'){if(x)x.click();}else if(c&&!c.disabled){c.click();if(x)x.click();}else if(x&&q.dataset.stage==='done')x.click();")
rule="#afpModeOnlineQueueOverlay #afpMOQCancel{flex:1;background:#26374f}"
s=once(s,rule,rule+"\n#afpModeOnlineQueueOverlay[data-stage=reconnect] :is(#afpMOQCancel,.afpmoq-stage,.afpmoq-meta){display:none!important}")
start=s.index(" function stopClock(){if(queueClock){")
end=s.index(" function clearChoices()",start)
t=s[start:end]
t=once(t,"   e.dataset.stage=stage;","   e.dataset.stage=stage;\n   if(stage==='reconnect')e.querySelector('#afpMOQCancel').disabled=true;")
t=once(t," function closeOverlay(){\n  terminal=true;", " function closeOverlay(){\n  if(overlay?.dataset.stage==='reconnect'){dismissOverlay();return;}\n  terminal=true;")
t=once(t," function cancelQueue(){\n  const c=active;", " function cancelQueue(){\n  if(overlay?.dataset.stage==='reconnect')return;\n  const c=active;")
data=(s[:start]+t+s[end:]).encode('utf-8')
Path(sys.argv[2]).write_bytes(data)
print(hashlib.sha256(data).hexdigest())
