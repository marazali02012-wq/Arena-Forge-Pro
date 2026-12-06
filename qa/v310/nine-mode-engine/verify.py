#!/usr/bin/env python3
import json,sys
from pathlib import Path
names={'arena':'Arena','flag':'Bayrak Savaşı','boss':'Kolosus (solo)','echo':'Yankı İstilası','tower':'Doruk Kulesi','campaign':'Hikâye Seferi','sky':'Gökyüzü Adaları','dark':'Karanlık Geçit','secret':'Gizli Bölge'}
dirs={'arena':'trial','flag':'wave','boss':'wave','echo':'wave','tower':'pve','campaign':'pve','sky':'pve','dark':'portals','secret':'portals'}
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
want='98790543609267e94e9042f894effc8a4407f9ad64eb30e660453581eed84b9b'
results={}
for mode,name in names.items():
 case={}
 for low in (False,True):
  d=('low-side' if mode in {'flag','boss','echo','secret'} else 'low-main') if low else dirs[mode]
  a=json.loads((p/d/(mode+'.json')).read_text())
  key=f'{mode}/{a["width"]}'
  assert a['sha']==want and a['low']==low and a['width']==(740 if low else 800),key
  ini=a['initial'];after=a['after'];before=a['startRec'];history=a['tally'];t=a['summary']
  assert not a.get('error') and not a['errors'] and not t['errors'] and ini['low']==low and ini['ready'],key
  assert not t['playing'] and len(history)==1 and history[0]['result'] in (True,False),key
  win=history[0]['result']
  if mode!='secret':assert win,key
  if not win:assert t['ally']==0 and t['enemy']>0 and history[0]['after']['chests']==before['chests'],key
  assert a['initial']['snap']['ally']==39819 and a['initial']['snap']['enemy']==(0 if mode=='echo' else 39819),key
  assert len([m for m in a['moves'] if m.get('type')])>0,key
  assert len([m for m in a['moves'] if m.get('spell')])>0,key
  assert after['profile']['credits']>before['profile']['credits'],key
  assert t['time']>0 and t['time']<210,key
  pc=after['profile']['trophies']-before['profile']['trophies']
  assert pc==(({'arena':25,'dark':32,'secret':32}.get(mode,0)) if win else -10),key
  note='Tek portal sonucu ve kayıt'
  if mode=='flag':
   s=history[0]['snap']['flag']['score']
   snaps=[x for x in a['trace'] if x['playing'] and x['enemy']==0 and x['flag']['score']['ally']<90]
   assert s['ally']>=90 and s['enemy']<90 and len(snaps)>0 and after['flag']['matches']==1 and after['flag']['wins']==1,key
   note='Portal sıfırda oyun sürdü; 90 puanda tek sonuç'
  elif mode=='boss':
   bosses=[u[1] for x in a['trace'] for u in x['bosses']]
   assert bosses and max(bosses)>min(bosses) and 'KOLOSUS' in history[0]['why'] and after['colossus']['level']==2 and after['colossus']['wins']==1,key
   note='Boss canı düştü; boss ve portal, kademe 1→2'
  elif mode=='echo':
   assert len(a['trans'])==3 and [x['after']['wave'] for x in a['trans']]==[2,3,4],key
   assert all(x['before']['hp']==x['after']['hp'] and x['before']['units']==x['after']['units'] for x in a['trans']),key
   rec=json.loads(next(v for k,v in after['echoKeys'] if k=='afpEchoV1'))
   assert rec['stage']==2 and rec['wins']==1 and rec['dust']==2,key
   note='Dört dalga, aktarılan portal canı ve birlikler, kademe 1→2'
  elif mode=='tower':
   assert before['profile']['towerFloor']==1 and after['profile']['towerFloor']==2,key
   note='Kat 1→2, kupa değişmedi'
  elif mode in {'campaign','sky'}:
   assert before[mode]['level'] in (0,1) and after[mode]['level']==2 and after[mode]['wins']==1,key
   note='İlk aşama 1→2, kupa değişmedi'
  elif mode in {'dark','secret'}:
   assert not ini['setupRec']['lock0']['unlocked'] and ini['setupRec']['d']['ok'],key
   if mode=='dark':assert after['secret']['darkWins']==1,key
   else:assert ini['setupRec']['s']['ok'] and after['secret']['stage']==int(win),key
   note=('Kilit ve 1 geçit zaferi' if mode=='dark' else ('Kilit ve Gölge Yolu 1→2' if win else 'Doğal yenilgi; kademe ilerlemedi, sandık yok'))
  row=dict(mode=mode,name=name,width=a['width'],low=low,win=win,time=t['time'],cards=len([m for m in a['moves'] if 'type' in m]),spells=len([m for m in a['moves'] if 'spell' in m]),credits=after['profile']['credits']-before['profile']['credits'],trophies=pc,note=note)
  case['low' if low else 'normal']=row
 results[mode]=case
print(json.dumps(results,ensure_ascii=False,indent=2))
