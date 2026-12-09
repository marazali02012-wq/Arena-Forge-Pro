#!/usr/bin/env python3
"""Loopback browser + real fixture relay card queue; no V317 engine fixture in this check."""
import json, subprocess, tempfile, os
from pathlib import Path
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp, subprocess.Popen(['node',str(here/'relay.cjs'),str(Path(tmp)/'result.db'),'qa-rejoin-next'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as relay, sync_playwright() as pw:
 def call(msg):
  relay.stdin.write((json.dumps(msg) if isinstance(msg,dict) else msg)+'\n')
  relay.stdin.flush()
  return json.loads(relay.stdout.readline())
 port=json.loads(relay.stdout.readline())['port']
 browser=pw.chromium.launch(executable_path=os.environ['CHROME'],args=['--no-sandbox','--disable-dev-shm-usage'])
 viewers=[browser.new_page(viewport={'width':800,'height':360}) for _ in range(4)]
 try:
  for i,v in enumerate(viewers,1):
   v.goto(f'http://127.0.0.1:{port}/qa{i}')
   v.wait_for_function("document.querySelector('#link').textContent==='Bağlı'")
  colors=[{'id':1,'name':'Denetim Kartı A','cost':1},{'id':2,'name':'Denetim Kartı B','cost':1}]
  base=[{'energy':3,'hand':[1,2]} for _ in viewers]
  def frame(rev,states):
   return dict(revision=rev,units=[],deployed=rev-1,boss={'hp':100,'maxHp':100},seats=states,labels=[[c for c in colors if c['id'] in s['hand']] for s in states])
  assert call(frame(1,base))=={'ok':True,'revision':1}
  v=viewers[2]
  v.locator('body[data-revision="1"]').wait_for()
  v.locator('button[data-card="1"]').click()
  v.locator('button[data-lane="1"]').click()
  v.wait_for_function("document.querySelector('#intent').textContent==='Hamle sırada'")
  assert call('peek')=={'order':1,'seat':3,'team':'A','seq':1,'cardId':1,'lane':1,'x':.39}
  v.evaluate('window.qaDisconnect()')
  for _ in range(30):
   if 'qa3' not in call('check'):break
   v.wait_for_timeout(25)
  else:raise AssertionError('fixture seat did not disconnect')
  after=list(base);after[2]={'energy':2,'hand':[2]}
  assert call(frame(2,after))=={'ok':True,'revision':2}
  assert call(dict(op='settle',order=1,ok=True,code='ok'))
  v.evaluate('window.qaConnect()')
  v.locator('body[data-revision="2"]').wait_for()
  assert v.locator('strong').inner_text()=='Koltuk 3 · Takım A'
  assert v.locator('button[data-card="1"]').count()==0
  assert v.locator('button[data-card="2"]').is_enabled()
  v.locator('button[data-card="2"]').click()
  v.locator('button[data-lane="1"]').click()
  v.wait_for_function("document.querySelector('#intent').textContent==='Hamle sırada'")
  assert call('peek')=={'order':2,'seat':3,'team':'A','seq':2,'cardId':2,'lane':1,'x':.39}
  print('PASS seat 3: late acknowledgement reconciled, next legal card seq2 only',flush=True)
 finally:
  browser.close()
  relay.stdin.write('end\n');relay.stdin.flush()
  assert relay.wait(timeout=10)==0
