#!/usr/bin/env python3
from pathlib import Path
import hashlib, re, subprocess, sys, json
PIN='6857567ac26df82a1c6f702b8430fa7173b737277eb9ee34a62a05185966dc1c'
EDITS=[
("      closed=true;if(backgroundTimer)","      if(closed)return;closed=true;if(backgroundTimer)"),
("function stopReconnect(){if(reconnecting){clearTimeout(reconnecting.timer);try{reconnecting.sock&&reconnecting.sock.close();}catch(_){}reconnecting=null;}}", "function stopReconnect(){const r=reconnecting;if(!r)return;reconnecting=null;clearTimeout(r.timer);clearTimeout(r.deadlineTimer);clearTimeout(r.attemptTimer);try{r.sock&&r.sock.close();}catch(_){}}"),
("const retry=()=>{if(done)return;done=true;try{ns.close();}catch(_){}if(reconnecting===r)r.timer=setTimeout(attemptRejoin,1200);};", "const retry=()=>{if(done)return;done=true;clearTimeout(r.attemptTimer);try{ns.close();}catch(_){}if(reconnecting===r)r.timer=setTimeout(attemptRejoin,1200);};\n      r.attemptTimer=setTimeout(retry,Math.min(5000,Math.max(0,r.deadline-Date.now())));"),
("ns.addEventListener('open',()=>{try{ns.send", "ns.addEventListener('open',()=>{if(done||reconnecting!==r)return;try{ns.send"),
("if(done)return;let msg;try{msg=parseFrame", "if(done||reconnecting!==r)return;let msg;try{msg=parseFrame"),
("reconnecting=null;ws=ns;closed=false;", "clearTimeout(r.deadlineTimer);clearTimeout(r.attemptTimer);reconnecting=null;ws=ns;closed=false;"),
("ns.addEventListener('close',retry);ns.addEventListener('error',()=>{});", "ns.addEventListener('close',retry);ns.addEventListener('error',retry);"),
("reconnecting={roomId,deadline:Date.now()+REJOIN_WINDOW_MS,timer:null,sock:null};\n      emit('reconnecting'", "const r={roomId,deadline:Date.now()+REJOIN_WINDOW_MS,timer:null,sock:null,deadlineTimer:null,attemptTimer:null};reconnecting=r;\n      r.deadlineTimer=setTimeout(()=>{if(reconnecting===r)giveUp(4000,'reconnect window over');},REJOIN_WINDOW_MS);\n      emit('reconnecting'"),
("reconnecting.timer=setTimeout(attemptRejoin,400);", "if(reconnecting===r)r.timer=setTimeout(attemptRejoin,400);")]
def main():
 b=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(b).hexdigest()==PIN
 o=b
 for a,z in EDITS:
  a,z=a.encode(),z.encode();assert o.count(a)==1,(a,o.count(a));o=o.replace(a,z,1)
 back=o
 for a,z in reversed(EDITS):
  a,z=a.encode(),z.encode();assert back.count(z)==1;back=back.replace(z,a,1)
 assert back==b
 p=rb'<script\b([^>]*)>(.*?)</script\s*>';x,y=re.findall(p,b,re.S|re.I),re.findall(p,o,re.S|re.I);assert len(x)==len(y)==116
 changed=[i for i,(a,z) in enumerate(zip(x,y)) if a!=z];assert changed==[93];subprocess.run(['node','--check'],input=y[93][1],check=True)
 with Path(sys.argv[2]).open('xb') as f:f.write(o)
 print(json.dumps({'base':PIN,'candidate':hashlib.sha256(o).hexdigest(),'bytes':len(o),'changed_scripts':changed,'rollback_exact':True,'syntax':'PASS'}))
if __name__=='__main__':main()
