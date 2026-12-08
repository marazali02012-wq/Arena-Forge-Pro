import json,subprocess
from pathlib import Path
P=['psql','-X','-qAt','-v','ON_ERROR_STOP=1']
ids={k:'00000000-0000-0000-0000-00000000000'+k for k in 'abcdef'}
def sql(q,ok=True):
 p=subprocess.run(P+['-c',q],text=True,capture_output=True,timeout=20)
 if ok and p.returncode:raise RuntimeError(p.stderr)
 return p
def val(q):return json.loads(sql(q).stdout)
def rank(k,limit=50):
 return val("SET ROLE authenticated; SET request.jwt.claim.sub='"+ids[k]+"'; SELECT public.afp_trophy_leaderboard("+str(limit)+");")
def reset():
 sql("TRUNCATE public.afp_trophy_ledger,public.afp_player_trophies,public.afp_players;")
 data=[('a',100,5,False),('b',100,8,False),('c',100,8,False),('d',500,10,True),('e',90,3,False)]
 sql("INSERT INTO public.afp_players(user_id,nickname,level,hero,banned) VALUES "+','.join(f"('{ids[k]}','Player {k}',{lv},'hero',{str(ban).lower()})" for k,t,lv,ban in data))
 sql("INSERT INTO public.afp_player_trophies(user_id,trophies,seeded) VALUES "+','.join(f"('{ids[k]}',{t},true)" for k,t,lv,ban in data)+f",('{ids['f']}',300,true)")
def check():
 reset()
 a=rank('a');b=rank('b');c=rank('c');d=rank('d');e=rank('e',1);f=rank('f')
 checks={
 'eligible_count':a['me']['total']==4,
 'level_tiebreak':a['me']['rank']==3,
 'shared_rank':b['me']['rank']==c['me']['rank']==1,
 'own_row_consistency':any(x['me'] and x['rank']==a['me']['rank'] for x in a['rows']),
 'banned_excluded':d['me'] is None and all(x.get('user_id')!=ids['d'] for x in a['rows']),
 'missing_profile_excluded':f['me'] is None and len(a['rows'])==4,
 'own_rank_outside_limit':len(e['rows'])==1 and e['me']['rank']==4 and e['me']['trophies']==90,
 'stable_order':[x.get('nickname') for x in a['rows']]==['Player b','Player c','Player a','Player e'],
 'authoritative':a['authoritative'] is True,
 }
 # Simulated service role writes use the actual already tested SQL settlement candidate.
 settlement=val(f"SET ROLE service_role; SELECT public.afp_trophy_settle('rank-match-01','{ids['a']}','{ids['b']}',false,now()-interval '60 seconds',now());")
 a2=rank('a');b2=rank('b')
 checks['settlement_rank_refresh']=settlement.get('applied') is True and a2['me']['trophies']==125 and b2['me']['trophies']==80 and a2['me']['rank']==1 and b2['me']['rank']==4
 checks['new_connection_persistence']=rank('a')==a2
 checks['anon_denied']=sql('SET ROLE anon; SELECT public.afp_trophy_leaderboard(50);',False).returncode!=0
 checks['no_session_denied']=sql('SET ROLE authenticated; SELECT public.afp_trophy_leaderboard(50);',False).returncode!=0
 return {'checks':checks,'a':a,'b':b,'c':c,'d':d,'e':e,'f':f,'after_a':a2,'after_b':b2,'settlement':settlement}
if __name__=='__main__':
 before=check()
 subprocess.run(P+['-f','sunucu/supabase/v309_trophy_leaderboard.sql'],check=True,timeout=30)
 after=check()
 for label,result in [('before',before),('after',after)]:
  Path(label+'-rank.json').write_text(json.dumps(result,indent=2))
  print(label, sum(result['checks'].values()),'/',len(result['checks']),flush=True)
 assert all(after['checks'].values()),[k for k,v in after['checks'].items() if not v]
