# Actual PostgreSQL queue pointer and terminal-view tests; isolated schema only.
import json,subprocess,concurrent.futures
P=['psql','-X','-qAt','-v','ON_ERROR_STOP=1']
def sql(q,role='service_role',ok=True):
 p=subprocess.run(P+['-c',('SET ROLE '+role+'; ' if role else '')+q],text=True,capture_output=True,timeout=20)
 if ok and p.returncode: raise RuntimeError(p.stderr)
 return p
def uid(i): return '00000000-0000-0000-0000-'+str(i).zfill(12)
def literal(s): return "'"+json.dumps(s,separators=(',',':')).replace("'","''")+"'::jsonb"
def create(i):return dict(id=uid(i),version=1,revision=0,phase='queue',players=[],matches=[],champion=None,rewardIntent=None)
def queue(i):return sql('SELECT public.afp_kt_candidate_queue('+literal(create(i))+')').stdout.strip()
def load(i):return json.loads(sql("SELECT public.afp_kt_candidate_load('"+i+"')").stdout)
def cas(s,n):return sql(f"SELECT public.afp_kt_candidate_cas('{s['id']}',{s['revision']},{literal(n)})").stdout.strip()
def last(i):
 x=sql(f"SELECT public.afp_kt_candidate_last('{i}')").stdout.strip()
 return json.loads(x) if x else None
with concurrent.futures.ThreadPoolExecutor(8) as p:
 ids=list(p.map(queue,range(100,108)))
assert len(set(ids))==1
s=load(ids[0]);assert s['players']==[]
print('PASS 8 concurrent queue requests use one durable pointer')
n=dict(s,revision=1,phase='semifinal',players=[uid(i) for i in range(200,204)])
assert cas(s,n)=='t'
with concurrent.futures.ThreadPoolExecutor(8) as p:
 ids2=list(p.map(queue,range(110,118)))
assert len(set(ids2))==1 and ids2[0]!=ids[0]
print('PASS next queue after full tournament')
f=dict(n,revision=2,phase='final');assert cas(n,f)=='t'
d=dict(f,revision=3,phase='complete',champion=uid(200))
assert cas(f,d)=='t' and last(uid(200))==d and last(uid(999)) is None
assert sql(f"SELECT public.afp_kt_candidate_find('{uid(200)}')").stdout.strip()==''
print('PASS terminal lookup after membership release')
for role in ['anon','authenticated']:
 for q in ["SELECT public.afp_kt_candidate_queue('{}'::jsonb)",f"SELECT public.afp_kt_candidate_last('{uid(200)}')","SELECT * FROM public.afp_kt_candidate_queue_pointer"]:
  p=sql(q,role,False);assert p.returncode and 'permission denied' in p.stderr
print('PASS unauthorized queue and terminal lookup rejected')
