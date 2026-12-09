"""Browser QA for the local viewer, simulated transport only."""
import json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).resolve().parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'client.cjs'
MOCK='''window.sockets=[];window.WebSocket=class {static CONNECTING=0;static OPEN=1;static CLOSING=2;static CLOSED=3;constructor(){this.readyState=0;this.sent=[];sockets.push(this)}open(){this.readyState=1;this.onopen?.()}close(){this.readyState=3;this.onclose?.()}send(s){this.sent.push(JSON.parse(s))}receive(data){this.onmessage?.({data:JSON.stringify(data)})}};'''
def frame(rev=1,seq=1,pending=None,result=None):
 return dict(revision=rev,field=dict(deployed=0,units=[]),player=dict(seat=1,team='A',energy=10,hand=[1,2]),boss=dict(hp=0 if result else 100,maxHp=100),cardLabels=[dict(id=1,name='A',cost=2),dict(id=2,name='B',cost=3)],nextSeq=seq,pendingOrder=pending,result=result)
def receive(p,data):p.evaluate('(data)=>sockets.at(-1).receive(data)',data)
def setup(p):
 p.set_content((HERE/'viewer.html').read_text().replace('<script src="/client.js"></script>',''))
 p.add_script_tag(content=MOCK);p.add_script_tag(content=source.read_text());p.evaluate('sockets[0].open()');receive(p,frame())
def play(p,card=1):
 p.locator(f'[data-card="{card}"]').click(timeout=800);p.locator('[data-lane="1"]').click(timeout=800)
def reconnect(p):p.evaluate('qaDisconnect();qaConnect();sockets.at(-1).open()')
def seq(p):
 play(p);receive(p,dict(kind='queued',ok=True,order=1));receive(p,dict(kind='settled',ok=True,order=1));play(p,2);assert p.evaluate('sockets[0].sent.map(x=>x.seq)')==[1,2]
def lost_ack(p):
 play(p);receive(p,dict(kind='queued',ok=True,order=1));reconnect(p);receive(p,frame(2,2));assert p.locator('[data-card="2"]').is_enabled();play(p,2);assert p.evaluate('sockets.at(-1).sent[0].seq')==2

def pending(p):
 play(p);receive(p,dict(kind='queued',ok=True,order=1));reconnect(p);receive(p,frame(2,2,1));assert p.locator('[data-card="2"]').is_disabled();receive(p,dict(kind='settled',ok=True,order=1));assert p.locator('[data-card="2"]').is_enabled()
def fresh(p):
 reconnect(p);assert p.locator('[data-card="2"]').is_disabled();receive(p,frame(2,1));assert p.locator('[data-card="2"]').is_enabled()
def duplicate(p):
 p.evaluate('qaConnect()');assert p.evaluate('sockets.length')==1

def terminal(p):
 play(p);receive(p,dict(kind='queued',ok=True,order=1));r=dict(eventId='boss_defeated:2');receive(p,frame(2,2,None,r));assert p.locator('[data-card="2"]').is_disabled();assert p.locator('#result').get_attribute('data-reads')=='1';receive(p,frame(3,2,None,r));assert p.locator('#result').get_attribute('data-reads')=='1'
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for width in (740,800):
  for test in (seq,lost_ack,pending,fresh,duplicate,terminal):
   p=b.new_page(viewport=dict(width=width,height=360));errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   try:setup(p);test(p);assert not errors,errors;results.append([width,test.__name__,True])
   except Exception as e:results.append([width,test.__name__,False,str(e)[:150]])
   finally:p.close()
 b.close()
print(json.dumps(results,ensure_ascii=False));sys.exit(0 if all(x[2] for x in results) else 1)
