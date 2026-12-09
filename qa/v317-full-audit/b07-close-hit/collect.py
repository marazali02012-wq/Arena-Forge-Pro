from pathlib import Path
import json
d=json.loads(Path('final/result.json').read_text())
assert d['sha256']=='5b3ae6869b031b1f0b64160ebf2d97fa6185887d4b25575463679cae5258d14f'
assert [(r['width'],r['injected_ms']) for r in d['rows']]==[(740,0),(740,160),(800,0),(800,160)]
out=[]
for r in d['rows']:
 a,b=r['first'],r['hit']; assert r['start']['pool']['bytes']==0 and a['rig'] and not a['baked'] and a['weight']>0
 assert r['last']['mode']=='2d' and r['last']['vis'] and not r['last']['err'] and not r['errors']
 assert any(e['baked'] for e in r['last']['events'])
 out.append({'width':r['width'],'team':r['team'],'artificial_decode_delay_wall_ms':r['injected_ms'],'rig_windup_sim_ms':round((a['time']-10)*1000,1),'first_hit_sim_ms':round((b['hitAt']-10)*1000,1),'first_hit_damage':r['start']['hp']-b['hp'],'baked_ready_for_first_draw':a['baked'],'baked_used_later':True})
assert {(r['rig_windup_sim_ms'],r['first_hit_sim_ms'],r['first_hit_damage']) for r in out}=={(16.7,316.7,58)},out
Path('SONUC.json').write_text(json.dumps({'sha256':d['sha256'],'matches':out},indent=2)+'\n')
print(json.dumps(out))
