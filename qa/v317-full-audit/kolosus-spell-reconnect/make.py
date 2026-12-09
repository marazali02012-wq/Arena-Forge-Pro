"""Recover the same queued or applied spell after WebSocket replacement."""
from pathlib import Path
h=Path(__file__).resolve().parent
root=h.parent/'kolosus-mixed-spells'
def edit(s,a,b):
 assert s.count(a)==1,(a,s.count(a))
 return s.replace(a,b)
for f in ('intake.cjs','viewer.html','loadout.json'):
 (h/f).write_bytes((root/f).read_bytes())
client=(root/'client.cjs').read_text()
(h/'client-old.cjs').write_text(client)
def change(a,b):
 global client
 client=edit(client,a,b)
change('let selected=null,pending=false,queuedOrder=null;','let selected=null,pending=false,queuedOrder=null,awaitingSnapshot=true;')
# Gate all clickable surfaces until the first authoritative frame on a new connection.
for text in ('||!ready||socket','||cost>state.player.energy||socket','||selected===null||socket'):
 change(text,text.replace('||socket','||awaitingSnapshot||socket'))
change(' function connect(){',''' function applySettlement(next){
   pending=false;queuedOrder=null;selected=null;
   if(next.spellCd!==null&&next.spellCd!==undefined)state.spellCd=next.spellCd;
   if(Number.isSafeInteger(next.nextSeq))state.nextSeq=Math.max(state.nextSeq??1,next.nextSeq);
   intent.textContent=next.ok?(next.code==='spell'?'Büyü kullanıldı':'Kart oynandı'):'Motor hamleyi reddetti';
 }
 function connect(){
  awaitingSnapshot=true;
  controls();''')
change("""    pending=false;queuedOrder=null;selected=null;if(next.spellCd!==null&&next.spellCd!==undefined)state.spellCd=next.spellCd;
    intent.textContent=next.ok?(next.code==='spell'?'Büyü kullanıldı':'Kart oynandı'):'Motor hamleyi reddetti';controls();return;""",
       """    applySettlement(next);controls();return;""")
change("""   if(next.pendingOrder!==null&&next.pendingOrder!==undefined){pending=true;queuedOrder=next.pendingOrder;}
   Object.assign(state,next);render();""",
       """   if(awaitingSnapshot){
    const wasAwaiting=pending,oldOrder=queuedOrder;
    pending=next.pendingOrder!==null&&next.pendingOrder!==undefined;
    queuedOrder=pending?next.pendingOrder:null;selected=null;awaitingSnapshot=false;
    if(pending)intent.textContent='Hamle sırada';
    else if(wasAwaiting&&next.lastSettled&&(next.lastSettled.order===oldOrder||oldOrder===null))applySettlement(next.lastSettled);
    else if(wasAwaiting)intent.textContent='Hamle tekrar seçilebilir';
   }else if(next.pendingOrder!==null&&next.pendingOrder!==undefined){pending=true;queuedOrder=next.pendingOrder;}
   Object.assign(state,next);render();""")
change('let selected=null,pending=false,queuedOrder=null,awaitingSnapshot=true;',
       'let selected=null,pending=false,queuedOrder=null,awaitingSnapshot=true,pendingSeq=null;')
change("pending=true;queuedOrder=null;intent.textContent='Hamle gönderildi';controls();",
       "pending=true;queuedOrder=null;pendingSeq=state.nextSeq;intent.textContent='Hamle gönderildi';controls();")
change("else{pending=false;intent.textContent='Hamle alınmadı';controls();}","else{pending=false;pendingSeq=null;intent.textContent='Hamle alınmadı';controls();}")
change('pending=false;queuedOrder=null;selected=null;','pending=false;queuedOrder=null;selected=null;pendingSeq=null;')
change('const wasAwaiting=pending,oldOrder=queuedOrder;', 'const wasAwaiting=pending,oldOrder=queuedOrder,oldSeq=pendingSeq;')
change("if(pending)intent.textContent='Hamle sırada';","pendingSeq=pending?next.nextSeq-1:null;\n    if(pending)intent.textContent='Hamle sırada';")
change('(next.lastSettled.order===oldOrder||oldOrder===null)', '(oldOrder!==null?next.lastSettled.order===oldOrder:next.lastSettled.seq===oldSeq)')
change("  socket=new WebSocket('ws://'+location.host+'/ws'+location.pathname);","  const current=new WebSocket('ws://'+location.host+'/ws'+location.pathname);socket=current;")
change("socket.onopen=()=>{link", "current.onopen=()=>{if(socket!==current)return;link")
change("socket.onclose=()=>{link", "current.onclose=()=>{if(socket!==current)return;link")
change('socket.onmessage=e=>{','current.onmessage=e=>{\n   if(socket!==current)return;')
(h/'client.cjs').write_text(client)
s=(root/'relay.cjs').read_text()
s=edit(s,"const idOK=id=>",'''const legacy=process.env.QA_RECONNECT_LEGACY==='1',lastSettled=new Map();
const idOK=id=>''')
s=edit(s,"path.join(__dirname,'client.cjs')","path.join(__dirname,legacy?'client-old.cjs':'client.cjs')")
s=edit(s,"spellCd:seatSpell[v.player.seat-1]??null,nextSeq:","spellCd:seatSpell[v.player.seat-1]??null,lastSettled:legacy?null:(lastSettled.get(v.player.seat)??null),nextSeq:")
s=edit(s,"    write(active.get(id),{kind:'settled',order:pending.order,ok:f.ok,code:f.code,spellCd});",
'''    const verdict={kind:'settled',order:pending.order,seq:pending.seq,ok:f.ok,code:f.code,spellCd,nextSeq:(seqs.get(pending.seat)??0)+1};
    if(!legacy){
     if(spellCd!==null)seatSpell[pending.seat-1]=spellCd;
     lastSettled.set(pending.seat,verdict);
    }
    write(active.get(id),verdict);''')
(h/'relay.cjs').write_text(s)
s=(root/'browser.py').read_text()
def swap(a,b):
 global s
 s=edit(s,a,b)
swap("('QA_SEAT_STRIKE','QA_SEAT_SPELL','QA_MIXED_SPELLS')","('QA_SEAT_STRIKE','QA_SEAT_SPELL','QA_MIXED_SPELLS','QA_RESUME_SPELL')")
swap("   if os.getenv('QA_MIXED_SPELLS')=='1':",'''   if os.getenv('QA_RESUME_SPELL')=='1':
    start=p.evaluate('window.__h10Probe.spellSetup()')
    def state():
     return p.evaluate('window.__h10Probe.batch([]).before')
    broadcast(state(),1)
    p.wait_for_function('window.__h10Probe.spellRead().cd.every(c=>c===0)',timeout=17000)
    broadcast(state(),2)
    proof=[]
    for idx,offline in [(0,False),(1,True)]:
     v=viewers[idx]
     v.evaluate("window.__samePageProof='preserved'")
     hp0=p.evaluate('window.__h10Probe.spellRead()')['hp'][idx]
     v.locator('#spell').click();v.locator('button[data-lane="0"]').click()
     v.get_by_text('Hamle sırada').wait_for()
     row=call('peek')
     assert row['type']=='castSpell' and row['seat']==idx+1
     v.evaluate('window.qaDisconnect()')
     v.get_by_text('Bağlantı kesildi').wait_for()
     v.screenshot(path=str(out/f'offline-{idx+1}.png'))
     for j in range(20):
      if f'qa{idx+1}' not in call('check'):break
      v.wait_for_timeout(40)
     else:raise AssertionError('relay still sees seat as connected')
     def samepage():
      v.evaluate('window.qaConnect()')
      v.wait_for_function("document.querySelector('#link').textContent==='Bağlı'")
      assert v.evaluate('window.__samePageProof')=='preserved'
     if not offline:
      samepage()
      assert v.locator('#spell').is_disabled()
      assert v.locator('#intent').inner_text()=='Hamle sırada'
      assert call('peek')['order']==row['order']
     native=p.evaluate('r=>window.__h10Probe.batch([r]).steps[0].result',row)
     assert native['result']['ok']
     assert p.evaluate('r=>window.__h10Probe.batch([r]).steps[0].result.duplicate',row)
     cd=p.evaluate('i=>window.__h10Probe.spellRead().cd[i]',idx)
     assert cd>0 and call(json.dumps(dict(op='settle',order=row['order'],ok=True,code='spell',spellCd=cd)))
     assert call('peek') is None
     p.wait_for_function('o=>window.__h10Probe.spellRead().hp[o.i]>o.hp',arg=dict(i=idx,hp=hp0))
     if offline:samepage()
     v.wait_for_timeout(220)
     record=dict(seat=idx+1,order=row['order'],offlineAtApply=offline,status=v.locator('#intent').inner_text(),
       spell=v.locator('#spell').inner_text(),availableCards=v.locator('#cards button:enabled').count(),
       samePage=v.evaluate('window.__samePageProof')=='preserved',engine=p.evaluate('window.__h10Probe.spellRead()'))
     proof.append(record)
     v.screenshot(path=str(out/f'returned-{idx+1}.png'))
     (out/'RESUME.json').write_text(json.dumps(dict(width=width,proof=proof,pageErrors=errors),indent=2)+'\\n')
     assert record['status']=='Büyü kullanıldı' and record['availableCards']>0 and ' sn' in record['spell'],record
     assert record['engine']['casts'][idx]==1 and record['engine']['boss']==start['boss']
     assert not errors
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   if os.getenv('QA_MIXED_SPELLS')=='1':''')
(h/'browser.py').write_text(s)
