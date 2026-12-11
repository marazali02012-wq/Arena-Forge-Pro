import os,sys,subprocess,json,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PSQL=['psql','-X','-qAt','-v','ON_ERROR_STOP=1']
A,B,C,D=['00000000-0000-0000-0000-00000000000'+x for x in 'abcd']
def sql(q,ok=True,env=None):
    p=subprocess.run(PSQL+['-c',q],text=True,capture_output=True,timeout=20,env=env)
    if ok and p.returncode: raise RuntimeError(p.stderr)
    return p
def call(mid,a=A,b=B,draw=False):
    return f"SELECT public.afp_trophy_settle('{mid}','{a}','{b}',{str(draw).lower()},now()-interval '60 seconds',now());"
def decode(p): return json.loads(p.stdout.strip())
def invoke(*args): return decode(sql('SET ROLE service_role; '+call(*args)))
def reset():
    sql("TRUNCATE public.afp_trophy_ledger,public.afp_player_trophies RESTART IDENTITY; INSERT INTO public.afp_player_trophies(user_id,trophies) VALUES "+','.join(f"('{u}',100)" for u in (A,B,C,D)))
def state():
    return decode(sql("SELECT json_build_object('ledger',(SELECT count(*) FROM public.afp_trophy_ledger),'players',(SELECT json_agg(json_build_array(user_id,trophies,wins,losses,draws) ORDER BY user_id) FROM public.afp_player_trophies));"))
def race(a,b):
    reset()
    p=subprocess.Popen(PSQL,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1)
    q=None
    try:
        p.stdin.write("BEGIN;\nSET ROLE service_role;\n"+call('race-match')+"\nSELECT 'READY';\n")
        p.stdin.flush()
        first=json.loads(p.stdout.readline())
        assert p.stdout.readline().strip()=='READY' and first['applied'] is True
        env=dict(os.environ,PGAPPNAME='b02_second_claim')
        q=subprocess.Popen(PSQL+['-c','SET ROLE service_role; '+call('race-match',a,b)],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=env)
        # Ensure the second query completed or is waiting on a DB lock, before committing the first.
        deadline=time.monotonic()+8
        while q.poll() is None:
            activity=sql("SELECT coalesce(wait_event_type,'') FROM pg_stat_activity WHERE application_name='b02_second_claim' AND state='active';").stdout.strip()
            if activity=='Lock': break
            if time.monotonic()>deadline: raise RuntimeError('second claim did not reach database lock')
            time.sleep(.05)
        p.stdin.write("COMMIT;\n\\q\n");p.stdin.flush()
        p.wait(timeout=10);assert p.returncode==0,p.stderr.read()
        stdout,stderr=q.communicate(timeout=10)
        second=json.loads(stdout.strip()) if q.returncode==0 else {'error':stderr.strip()}
        return {'first':first,'second':second,'state':state()}
    finally:
        if p.poll() is None: p.kill();p.wait()
        if q is not None and q.poll() is None: q.kill();q.wait()
def run(label):
    results={}
    def check(name,passed,detail): results[name]={'pass':bool(passed),'detail':detail}
    reset(); x=invoke('one-match'); y=invoke('one-match'); z=state()
    check('sequential_duplicate',x.get('applied') is True and y.get('duplicate') is True and y.get('applied') is False and z['ledger']==2,[x,y,z])
    y=invoke('one-match',A,B,True)
    check('win_replayed_as_draw',y.get('ok') is False,y)
    y=invoke('one-match',B,A)
    check('opposite_winner_rejected',y.get('ok') is False,y)
    y=invoke('one-match',C,D)
    check('foreign_pair_rejected',y.get('ok') is False,y)
    reset(); x=invoke('draw-match',A,B,True);y=invoke('draw-match',A,B,True);z=state()
    check('draw_duplicate',x.get('applied') is True and y.get('duplicate') is True and z['ledger']==2,[x,y,z])
    y=invoke('draw-match')
    check('draw_replayed_as_win',y.get('ok') is False,y)
    x=race(A,B)
    check('concurrent_same_pair',x['second'].get('duplicate') is True and x['second'].get('applied') is False and x['state']['ledger']==2,x)
    x=race(C,D)
    check('concurrent_disjoint_pairs',x['second'].get('ok') is False and x['state']['ledger']==2,x)
    reset()
    for role in ('anon','authenticated'):
        x=sql('SET ROLE '+role+'; '+call('forbidden-match'),ok=False)
        check(role+'_rpc_denied',x.returncode!=0 and 'permission denied' in x.stderr and state()['ledger']==0,x.stderr.strip())
        x=sql("SET ROLE "+role+"; UPDATE public.afp_player_trophies SET trophies=9999;",ok=False)
        check(role+'_write_denied',x.returncode!=0 and 'permission denied' in x.stderr and all(p[1]==100 for p in state()['players']),x.stderr.strip())
    x=invoke('valid-match');z=state()
    check('normal_economy_preserved',x.get('applied') is True and x['winner']['delta']==25 and x['loser']['delta']==-20 and z['ledger']==2 and z['players'][0][1:]==[125,1,0,0] and z['players'][1][1:]==[80,0,1,0],[x,z])
    Path(label+'.json').write_text(json.dumps(results,indent=2,ensure_ascii=False))
    print(label, sum(v['pass'] for v in results.values()), '/',len(results),flush=True)
    return results
if __name__=='__main__':
    if len(sys.argv) == 1:
        integrated = run('after')
        assert all(case['pass'] for case in integrated.values()), [k for k,v in integrated.items() if not v['pass']]
        sys.exit(0)
    before=run('before')
    patch=Path(sys.argv[1]).resolve()
    subprocess.run(PSQL+['-f',str(patch)],check=True,timeout=30)
    after=run('after')
    assert all(x['pass'] for x in after.values()),[k for k,v in after.items() if not v['pass']]
    assert not before['concurrent_disjoint_pairs']['pass'],'original race was not reproduced'
    assert not before['win_replayed_as_draw']['pass'],'original conflicting outcome was not reproduced'
