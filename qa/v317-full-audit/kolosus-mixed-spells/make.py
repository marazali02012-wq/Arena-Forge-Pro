"""Build the mixed-commander local four-seat QA from the two spell probes."""
from pathlib import Path
h=Path(__file__).resolve().parent
root=h.parent/'kolosus-seat-strike'
def edit(s,a,b):
 assert s.count(a)==1,(a,s.count(a))
 return s.replace(a,b)
for f in ('intake.cjs','viewer.html','client.cjs'):
 (h/f).write_bytes((root/f).read_bytes())
s=(root/'relay.cjs').read_text()
s=edit(s,"spellName:process.env.QA_SEAT_STRIKE", "spellName:process.env.QA_MIXED_SPELLS==='1'?require('./loadout.json')[v.player.seat-1].name:process.env.QA_SEAT_STRIKE")
(h/'relay.cjs').write_text(s)
s=(root/'browser.py').read_text()
def swap(a,b):
 global s
 s=edit(s,a,b)
swap(""" const strike=window.__h10SeatStrike===true,hero=strike?'ruul':'terrin',spell=strike?'ru_lava':'te_circle';
 const stats=af332Totals(hero,{noGear:true,lv:1});
 qaSpellSeats=Array.from({length:4},(_,i)=>{""",""" const modeStrike=window.__h10SeatStrike===true;
 qaSpellSeats=Array.from({length:4},(_,i)=>{
  const chosen=window.__h10MixedLoadout?.[i],strike=chosen?chosen.spell==='ru_lava':modeStrike;
  const hero=chosen?.hero||(strike?'ruul':'terrin'),spell=chosen?.spell||(strike?'ru_lava':'te_circle');
  const stats=af332Totals(hero,{noGear:true,lv:1});""")
swap(" strikeSetup:()=>{",""" mixedSetup:rows=>{
  window.__h10MixedLoadout=rows;
  gameSpeed=2; // native 2x multiplier, never skip an engine cooldown
  const initial=window.__h10Probe.strikeSetup();
  for(let i=0;i<4;i++)qaSpellTargets[i].hp=qaSpellTargets[i].maxHp*.40;
  return {...window.__h10Probe.strikeRead(),engineSpeed:gameSpeed};
 },
 strikeSetup:()=>{""")
swap("os.getenv('QA_SEAT_STRIKE')=='1' or os.getenv('QA_SEAT_SPELL')=='1'","any(os.getenv(k)=='1' for k in ('QA_SEAT_STRIKE','QA_SEAT_SPELL','QA_MIXED_SPELLS'))")
swap("   if os.getenv('QA_SEAT_STRIKE')=='1':",'''   if os.getenv('QA_MIXED_SPELLS')=='1':
    load=json.loads((here/'loadout.json').read_text())
    start=p.evaluate('o=>window.__h10Probe.mixedSetup(o)',load)
    start_boss=p.evaluate('window.__h10Probe.boss()')
    assert start['boss']==336 and start['engineSpeed']==2
    rev=1
    def publish():
     global rev
     f=p.evaluate('window.__h10Probe.batch([]).before')
     broadcast(f,rev);rev+=1
    publish()
    assert all(v.locator('#spell').is_disabled() for v in viewers)
    for i,v in enumerate(viewers):
     assert v.locator('#spell').text_content().startswith(load[i]['name']+' · ')
    evidence=[]
    # One Terrin and one Ruul per team. The seventh meteor is a real 0-HP finish.
    for i in [2,3,0,1,2,3,2,3,2]:
     v=viewers[i];strike=load[i]['spell']=='ru_lava'
     p.wait_for_function('i=>window.__h10Probe.strikeRead().cd[i]===0',arg=i,timeout=20000)
     publish()
     before=p.evaluate('window.__h10Probe.strikeRead()')
     assert v.locator('#spell').text_content()==load[i]['name'] and v.locator('#spell').is_enabled()
     v.locator('#spell').click();v.locator('button[data-lane="1"]').click()
     v.wait_for_function("document.querySelector('#intent').textContent==='Hamle sırada'")
     row=call('peek')
     assert row['type']=='castSpell' and row['seat']==i+1 and row['lane']==1
     result=p.evaluate('r=>window.__h10Probe.batch([r]).steps[0].result',row)
     assert result['result']['ok'],result
     assert p.evaluate('r=>window.__h10Probe.batch([r]).steps[0].result.duplicate',row)
     assert not p.evaluate('r=>window.__h10Probe.spellApply(r).ok',row)
     cd=p.evaluate('i=>window.__h10Probe.strikeRead().cd[i]',i)
     assert call(json.dumps(dict(op='settle',order=row['order'],ok=True,code='spell',spellCd=cd)))
     v.get_by_text('Büyü kullanıldı').wait_for()
     assert v.locator('#spell').is_disabled()
     target=i%2 if not strike else 1-i%2
     if strike:p.wait_for_function('o=>window.__h10Probe.strikeRead().boss<o',arg=before['boss'])
     else:p.wait_for_function('o=>window.__h10Probe.strikeRead().hp[o.i]>o.hp',arg=dict(i=target,hp=before['hp'][target]))
     after=p.evaluate('window.__h10Probe.strikeRead()')
     assert all(after['hp'][j]==before['hp'][j] for j in range(6) if j!=target)
     assert after['portals']==start['portals'] and not after['heals'] and not after['botCasts']
     if strike:
      loss=min(48,before['boss']);assert after['boss']==before['boss']-loss
      assert after['tally']['bySeat'][i]-before['tally']['bySeat'][i]==loss,after
     else:assert after['boss']==before['boss'] and after['tally']==before['tally']
     evidence.append(dict(seat=i+1,order=row['order'],spell=load[i]['spell'],before=before,after=after))
     if len(evidence)<=4:
      p.screenshot(path=str(out/f'impact-{i+1}.png'))
      v.screenshot(path=str(out/f'control-{i+1}.png'))
     if after['boss']:
      publish()
    assert len(evidence)==9 and after['boss']==0 and after['casts']==[1,1,4,3] and not errors
    assert after['tally']['bySeat']==[0,0,192,144] and after['tally']['total']==336 and not after['tally']['unattributed'],after
    p.wait_for_function('!window.__h10Probe.endState().playing')
    waiting=p.evaluate('window.__h10Probe.endState()')
    assert not waiting['legacy'] and waiting['message'] is None and waiting['rewards']==start_end['rewards']
    assert call(json.dumps(dict(op='finish'))) is None
    terminal=p.evaluate('window.__h10Probe.batch([]).before')
    broadcast(terminal,rev,dict(views=4,sha256=sha,bossBefore=start_boss,heals=[],tally=after['tally']))
    receipt=call(json.dumps(dict(op='finish')))
    assert receipt and receipt==call(json.dumps(dict(op='finish')))
    for v in viewers:
     assert v.locator('#result').inner_text()=='Kolosus yenildi'
     assert v.locator('#result').get_attribute('data-event')==receipt['eventId'] and v.locator('#spell').is_disabled()
    with sqlite3.connect(Path(tmp)/'result.sqlite') as conn:
     assert conn.execute('SELECT count(*) FROM results').fetchone()==(1,)
    assert p.evaluate('r=>window.__h10Probe.presentReceipt(r)',receipt)
    p.screenshot(path=str(out/'result.png'))
    viewers[3].reload();viewers[3].get_by_text('Kolosus yenildi').wait_for()
    assert viewers[3].locator('#result').get_attribute('data-event')==receipt['eventId']
    (out/'MIXED.json').write_text(json.dumps(dict(width=width,start=start,end=after,loadout=load,steps=evidence,event=receipt['eventId'],pageErrors=errors),indent=2)+'\\n')
    relay.stdin.write('end\\n');relay.stdin.flush();assert relay.wait(timeout=10)==0
    b.close()
    sys.exit(0)
   if os.getenv('QA_SEAT_STRIKE')=='1':''')
(h/'browser.py').write_text(s)
