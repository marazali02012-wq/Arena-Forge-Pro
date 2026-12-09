"""V317 H02: dismiss reconnect notice without tearing down the active match."""
import hashlib,sys
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
basis='591a4bb8d0caa207abd48b1bb4871dca928bd3b1e6a84d6ac919286e48b94b7b'
assert hashlib.sha256(raw).hexdigest()==basis,'Unexpected input; use exact V317 HTML'
s=raw.decode('utf-8')
def once(t,a,b):
    assert t.count(a)==1,a
    return t.replace(a,b,1)
s=once(s,"if(c&&!c.disabled){c.click();if(x)x.click();}else if(x&&q.dataset.stage==='done')x.click();",
         "if(q.dataset.stage==='reconnect'){if(x)x.click();}else if(c&&!c.disabled){c.click();if(x)x.click();}else if(x&&q.dataset.stage==='done')x.click();")
rule="#afpModeOnlineQueueOverlay #afpMOQCancel{flex:1;background:#26374f}"
s=once(s,rule,rule+"\n#afpModeOnlineQueueOverlay[data-stage=reconnect] #afpMOQCancel,#afpModeOnlineQueueOverlay[data-stage=reconnect] .afpmoq-stage,#afpModeOnlineQueueOverlay[data-stage=reconnect] .afpmoq-meta{display:none!important}")
start=s.index(" function stopClock(){if(queueClock){")
end=s.index(" function clearChoices()",start)
t=s[start:end]
t=once(t,"   e.dataset.stage=stage;","   e.dataset.stage=stage;\n   if(stage==='reconnect')e.querySelector('#afpMOQCancel').disabled=true;")
t=once(t," function closeOverlay(){\n  terminal=true;", " function closeOverlay(){\n  if(overlay?.dataset.stage==='reconnect'){dismissOverlay();return;}\n  terminal=true;")
t=once(t," function cancelQueue(){\n  const c=active;", " function cancelQueue(){\n  if(overlay?.dataset.stage==='reconnect')return;\n  const c=active;")
data=(s[:start]+t+s[end:]).encode('utf-8')
Path(sys.argv[2]).write_bytes(data)
print(hashlib.sha256(data).hexdigest())
