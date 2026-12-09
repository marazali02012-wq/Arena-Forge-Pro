"""Build the isolated four-seat spell fixture from committed card controls."""
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parent
def edit(s,a,b):
 assert s.count(a)==1,(a,s.count(a))
 return s.replace(a,b)
def derive(from_file,to_file,*changes):
 s=(root/from_file).read_text()
 for a,b in changes:s=edit(s,a,b)
 (here/to_file).write_text(s)
derive('kolosus-match-state/card-intake.cjs','intake.cjs',
 ("const fields=new Set(['type','seq','cardId','lane','x']);","const fields=new Set(['type','seq','cardId','lane','x']);\nconst spellFields=new Set(['type','seq','lane']);"),
 ('Object.keys(raw).some(k=>!fields.has(k))',"Object.keys(raw).some(k=>!(raw.type==='castSpell'?spellFields:fields).has(k))"),
 ("""    if(type!=='playCard'||!Number.isSafeInteger(seq)||seq<1||
       !Number.isSafeInteger(cardId)||cardId<1||cardId>12||![0,1,2].includes(lane)||
       (x!==null&&(!Number.isFinite(x)||x<.035||x>.52)))return no('invalid_card_action');""",
 """    if(!Number.isSafeInteger(seq)||seq<1||![0,1,2].includes(lane)||
       (type!=='castSpell'&&(type!=='playCard'||!Number.isSafeInteger(cardId)||cardId<1||cardId>12||
        (x!==null&&(!Number.isFinite(x)||x<.035||x>.52)))))return no('invalid_card_action');"""),
 ("if(prev.cardId!==cardId","if(prev.type!==type||prev.cardId!==cardId"),
 ("const action={order:++order,seat,team,seq,cardId,lane,x};",
 "const action={order:++order,seat,team,seq,type,cardId,lane,x};"))
derive('kolosus-integrated/relay.cjs','relay.cjs',
 ("require('../kolosus-match-state/card-intake.cjs')","require('./intake.cjs')"),
 ("privateLabels=null;","privateLabels=null,seatSpell=[];"),
 ("cardLabels:forSeat(privateLabels,v.player.seat),","cardLabels:forSeat(privateLabels,v.player.seat),spellCd:seatSpell[v.player.seat-1]??null,"),
 ("write(active.get(id),{kind:'settled',order:pending.order,ok:f.ok,code:f.code});",
 """const spellCd=pending.type==='castSpell'&&Number.isFinite(f.spellCd)&&f.spellCd>=0&&f.spellCd<=60?f.spellCd:null;
    write(active.get(id),{kind:'settled',order:pending.order,ok:f.ok,code:f.code,spellCd});"""),
 ("coords=next;bossInfo=b;privateLabels=labels;","""const cds=f.spellCooldowns;
   if(!Array.isArray(cds)||cds.length!==4||cds.some(n=>typeof n!=='number'||!Number.isFinite(n)||n<0||n>60))throw Error('invalid spell cooldown');
   coords=next;bossInfo=b;privateLabels=labels;seatSpell=cds.slice();"""))
derive('kolosus-integrated/viewer.html','viewer.html',
 (' <div id="cards"></div>',' <div id="cards"></div><button id="spell" type="button" disabled>Yeşil Şifa</button>'))
derive('kolosus-integrated/client.cjs','client.cjs',
 (" const state={revision:0},cards="," const spell=document.querySelector('#spell');\n const state={revision:0},cards="),
 ("if(!picked||picked.cost>state.player.energy)selected=null;",
 """const ready=state.spellCd===0;
  if(selected==='heal'? !ready : (!picked||picked.cost>state.player.energy))selected=null;
  spell.textContent='Yeşil Şifa'+(state.spellCd>0?' · '+Math.ceil(state.spellCd)+' sn':'');
  spell.disabled=!!state.result||pending||!ready||socket?.readyState!==WebSocket.OPEN;
  spell.setAttribute('aria-pressed',selected==='heal');"""),
 (" lanes.addEventListener('click'"," spell.onclick=()=>{if(!spell.disabled){selected='heal';controls();}};\n lanes.addEventListener('click'"),
 ("socket.send(JSON.stringify({type:'playCard',seq:state.nextSeq,cardId:selected,lane:+b.dataset.lane,x:.39}));",
 """const lane=+b.dataset.lane;
  socket.send(JSON.stringify(selected==='heal'?{type:'castSpell',seq:state.nextSeq,lane}:{type:'playCard',seq:state.nextSeq,cardId:selected,lane,x:.39}));"""),
 ("pending=false;queuedOrder=null;selected=null;",
 "pending=false;queuedOrder=null;selected=null;if(next.spellCd!==null&&next.spellCd!==undefined)state.spellCd=next.spellCd;"),
 ("intent.textContent=next.ok?'Kart oynandı':'Motor kartı reddetti';","intent.textContent=next.ok?(next.code==='spell'?'Büyü kullanıldı':'Kart oynandı'):'Motor hamleyi reddetti';"))
s=(root/'kolosus-auto-cast/browser.py').read_text()
def swap(a,b):
 global s
 s=edit(s,a,b)
swap("let qaSupport=null,qaAutoActive",'''let qaSpellSeats=[],qaSpellTargets=[];
const qaSpellTotals=new WeakMap();
const qaNativeSideTotals=af332SideTotals;
af332SideTotals=side=>qaSpellTotals.get(side)||qaNativeSideTotals(side);
function qaSpellSetup(){
 if(qaSpellSeats.length)return;
 const stats=af332Totals('terrin',{noGear:true,lv:1});
 qaSpellSeats=Array.from({length:4},(_,i)=>{
  const side=af332MakeSide(i%2===0?'ally':'enemy','terrin',1,null,['te_circle'],{te_circle:1});
  qaSpellTotals.set(side,stats);side.fx=af327S.fx;return side;
 });
}
function qaSpellTick(dt){for(const side of qaSpellSeats)af327TickSide(side,dt);}
let qaSupport=null,qaAutoActive''')
swap("window.__h10Probe={\n autoSetup:",'''window.__h10Probe={
 spellSetup:()=>{
  qaSpellSetup();
  for(let i=0;i<4;i++){
   const old=new Set(units),lane=i<2?0:2,left=i%2===0;
   if(!spawnSelectedHero('af37_kilicli_asker',lane,.35))throw Error('spawn');
   const u=units.find(u=>!old.has(u)&&u.heroType==='af37_kilicli_asker');
   if(!u)throw Error('fixture unit missing');
   u.team=left?'ally':'enemy';u.x=left?.31:.69;u.speed=0;u.cd=999;u.hp=u.maxHp*.25;
   qaOwner.set(u,{seat:i+1,team:left?'A':'B'});qaSpellTargets[i]=u;
  }
  af327DealDamage(qaNeutralBoss,35,{team:'ally',kind:'spell'});
  qaNeutralBoss.cd=999;qaNeutralBoss._afpBossNextAbilityAt=elapsed+999;
  return window.__h10Probe.spellRead();
 },
 spellRead:()=>({at:elapsed,hp:qaSpellTargets.map(u=>u.hp),cd:qaSpellSeats.map(s=>s.abil[0].cd),casts:qaSpellSeats.map(s=>s.casts),boss:qaNeutralBoss.hp,botCasts:qaCasts.filter(x=>x.source==='legacy-ai')}),
 spellApply:r=>{
  const side=qaSpellSeats[r.seat-1];
  if(!playing||!side||side.team!==(r.team==='A'?'ally':'enemy')||![0,1,2].includes(r.lane))return {ok:false,code:'invalid_spell'};
  if(side.abil[0].cd>0)return {ok:false,code:'cooldown'};
  return af327Cast(0,r.lane,.5,side)?{ok:true,code:'spell'}:{ok:false,code:'native_spell'};
 },
 autoSetup:''')
swap("const snapshot=()=>({boss:", "const snapshot=()=>({spellCooldowns:qaSpellSeats.length?qaSpellSeats.map(s=>s.abil[0].cd):[60,60,60,60],boss:")
swap("key=next(k for k in patches if k.startswith",'''patches[b"af327TickSide(af327S,dt);af327TickSide(af327E,dt);\\n if(gameMode!=='echo')"]=b"af327TickSide(af327S,dt);af327TickSide(af327E,dt);qaSpellTick(dt);\\n if(gameMode!=='echo')"
key=next(k for k in patches if k.startswith''')
swap("str(here/'../kolosus-integrated/relay.cjs')","str(here/'relay.cjs')")
swap("   if os.getenv('QA_CONTROL_AUTO')=='1':",'''   if os.getenv('QA_SEAT_SPELL')=='1':
    start=p.evaluate('window.__h10Probe.spellSetup()')
    assert all(x>0 for x in start['cd'])
    rev=1;broadcast(p.evaluate('window.__h10Probe.batch([]).before'),rev)
    assert all(v.locator('#spell').is_disabled() for v in viewers)
    p.wait_for_function('window.__h10Probe.spellRead().cd.every(c=>c===0)',timeout=16000)
    rev+=1;broadcast(p.evaluate('window.__h10Probe.batch([]).before'),rev)
    evidence=[]
    for i,v in enumerate(viewers):
     lane=0 if i<2 else 2
     v.locator('#spell').click()
     v.locator(f'button[data-lane="{lane}"]').click()
     v.wait_for_function("document.querySelector('#intent').textContent==='Hamle sırada'")
     row=call('peek')
     assert row['type']=='castSpell' and row['seat']==i+1 and row['lane']==lane
     before=p.evaluate('window.__h10Probe.spellRead()')
     result=p.evaluate('r=>window.__h10Probe.spellApply(r)',row)
     assert result=={'ok':True,'code':'spell'},result
     spell_cd=p.evaluate('i=>window.__h10Probe.spellRead().cd[i]',i)
     assert call(json.dumps(dict(op='settle',order=row['order'],ok=True,code='spell',spellCd=spell_cd)))
     v.get_by_text('Büyü kullanıldı').wait_for()
     assert v.locator('#spell').is_disabled()
     after=p.evaluate('window.__h10Probe.spellRead()')
     assert after['casts'][i]==1 and after['cd'][i]>0 and all(after['cd'][j]==0 for j in range(i+1,4))
     assert p.evaluate('r=>window.__h10Probe.spellApply(r)',row)=={'ok':False,'code':'cooldown'}
     p.wait_for_function('o=>window.__h10Probe.spellRead().hp[o.i]>o.hp',arg=dict(i=i,hp=before['hp'][i]))
     healed=p.evaluate('window.__h10Probe.spellRead()')
     assert all(healed['hp'][j]==before['hp'][j] for j in range(4) if i!=j),dict(before=before,healed=healed)
     evidence.append(dict(seat=i+1,before=before,after=healed))
     rev+=1;broadcast(p.evaluate('window.__h10Probe.batch([]).before'),rev)
     assert v.locator('#spell').is_disabled()
     v.screenshot(path=str(out/f'seat-{i+1}.png'))
    final=p.evaluate('window.__h10Probe.spellRead()')
    assert final['casts']==[1,1,1,1] and final['boss']==start['boss'] and not final['botCasts'] and not errors
    viewers[1].reload()
    viewers[1].locator(f'body[data-revision="{rev}"]').wait_for()
    assert viewers[1].locator('#spell').is_disabled()
    (out/'SPELL.json').write_text(json.dumps(dict(width=width,start=start,end=final,evidence=evidence,pageErrors=errors),indent=2)+'\\n')
    p.screenshot(path=str(out/'engine.png'))
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   if os.getenv('QA_CONTROL_AUTO')=='1':''')
(here/'browser.py').write_text(s)

# Spell and card must consume the same ordered engine stream, not just the same relay queue.
swap(" send:(c,member)=>{"," send:(c,member)=>{\n  if(c.type==='castSpell')return window.__h10Probe.spellApply({...c,...member});")
swap("legacy=b'function af36CapSchedule",'''for a,b in [
 (b"const {seq,order:o,cardId,lane,x}=row",b"const {type='playCard',seq,order:o,cardId,lane,x}=row"),
 (b"!Number.isSafeInteger(cardId)||cardId<1||cardId>12||",b"(type!=='castSpell'&&(type!=='playCard'||!Number.isSafeInteger(cardId)||cardId<1||cardId>12))||"),
 (b"o!==prev.order||cardId",b"o!==prev.order||prev.type!==type||cardId"),
 (b"{type:'playCard',side:'ally',cardId,lane,x},{seat,team}",b"{type,side:'ally',cardId,lane,x},{seat,team}"),
 (b"last.set(seat,{seq,order:o,cardId",b"last.set(seat,{type,seq,order:o,cardId"),
]:
 assert orig.count(a)==1,a
 orig=orig.replace(a,b)
legacy=b'function af36CapSchedule''')
swap("     result=p.evaluate('r=>window.__h10Probe.spellApply(r)',row)",
     "     step=p.evaluate('r=>window.__h10Probe.batch([r]).steps[0]',row)\n     result=step['result']['result']\n     assert step['before'] if 'before' in step else True" if False else
     "     result=p.evaluate('r=>window.__h10Probe.batch([r]).steps[0].result.result',row)")
swap("     assert result=={'ok':True,'code':'spell'},result",
     "     assert result['ok'] and result['code']=='spell',result\n     duplicate=p.evaluate('r=>window.__h10Probe.batch([r]).steps[0].result',row)\n     assert duplicate['duplicate'] and duplicate['result']==result,duplicate")
swap("    evidence=[]\n    for i,v in enumerate(viewers):",'''    def click_card(v,seat):
     button=v.locator('#cards button:enabled').first
     card=int(button.get_attribute('data-card'));button.click()
     v.locator('button[data-lane="1"]').click()
     v.wait_for_function("document.querySelector('#intent').textContent==='Hamle sırada'")
     row=call('peek');assert row['seat']==seat and row['type']=='playCard' and row['cardId']==card
     report=p.evaluate('r=>window.__h10Probe.batch([r])',row)
     result=report['steps'][0]['result']['result']
     assert result['ok'],result
     assert report['steps'][0]['after']['seats'][seat-1]['energy']<report['before']['seats'][seat-1]['energy']
     assert call(json.dumps(dict(op='settle',order=row['order'],ok=True,code=result['code'])))
     v.get_by_text('Kart oynandı').wait_for()
     return dict(seat=seat,order=row['order'],seq=row['seq'],card=card)
    cards=[click_card(viewers[0],1)]
    rev+=1;broadcast(p.evaluate('window.__h10Probe.batch([]).before'),rev)
    evidence=[]
    for i,v in enumerate(viewers):''')
swap("     evidence.append(dict(seat=i+1,before=before,after=healed))","     evidence.append(dict(seat=i+1,order=row['order'],seq=row['seq'],before=before,after=healed))")
swap("    final=p.evaluate('window.__h10Probe.spellRead()')","    cards.append(click_card(viewers[1],2))\n    rev+=1;broadcast(p.evaluate('window.__h10Probe.batch([]).before'),rev)\n    final=p.evaluate('window.__h10Probe.spellRead()')")
swap("dict(width=width,start=start,end=final,evidence=evidence,pageErrors=errors)","dict(width=width,start=start,end=final,evidence=evidence,cards=cards,pageErrors=errors)")
(here/'browser.py').write_text(s)
