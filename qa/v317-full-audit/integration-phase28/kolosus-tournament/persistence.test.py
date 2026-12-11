import json, subprocess, os, concurrent.futures
P=['psql','-X','-qAt','-v','ON_ERROR_STOP=1']
def sql(q,role='service_role',ok=True):
 p=subprocess.run(P+['-c',('SET ROLE '+role+'; ' if role else '')+q],text=True,capture_output=True,timeout=20)
 if ok and p.returncode: raise RuntimeError(p.stderr)
 return p
def lit(s): return "'"+json.dumps(s,separators=(',',':')).replace("'","''")+"'::jsonb"
def uid(i): return '00000000-0000-0000-0000-'+str(i).zfill(12)
def create(i):
 s=dict(id=uid(i),version=1,revision=0,phase='queue',players=[],matches=[],champion=None,rewardIntent=None)
 assert sql('SELECT public.afp_kt_candidate_create('+lit(s)+')').stdout.strip()=='t'
 return s
def load(s): return json.loads(sql(f"SELECT public.afp_kt_candidate_load('{s['id']}')").stdout)
def find(account):
 raw=sql(f"SELECT public.afp_kt_candidate_find('{account}')").stdout.strip()
 return json.loads(raw) if raw else None
def nextstate(s,**kw): return dict(s,revision=s['revision']+1,**kw)
def cas(s,n,ok=True): return sql(f"SELECT public.afp_kt_candidate_cas('{s['id']}',{s['revision']},{lit(n)})",ok=ok)
def check(name,fn):
 fn(); print('PASS',name,flush=True)
def persist():
 s=create(1); n=nextstate(s,players=[uid(10)])
 assert cas(s,n).stdout.strip()=='t' and load(s)==n and find(uid(10))==n
 assert cas(s,n).stdout.strip()=='f'
def exclusive():
 a,b=create(2),create(3); x=uid(11)
 assert cas(a,nextstate(a,players=[x])).stdout.strip()=='t'
 p=cas(b,nextstate(b,players=[x]),False)
 assert p.returncode and 'account_in_other_tournament' in p.stderr and load(b)==b
 a=load(a);assert cas(a,nextstate(a,players=[])).stdout.strip()=='t'
 assert find(x) is None
 assert cas(b,nextstate(b,players=[x])).stdout.strip()=='t' and find(x)['id']==b['id']
def race():
 a,b=create(4),create(5); x=uid(12)
 with concurrent.futures.ThreadPoolExecutor(2) as pool:
  rs=list(pool.map(lambda s:cas(s,nextstate(s,players=[x]),False),[a,b]))
 assert sum(p.returncode==0 and p.stdout.strip()=='t' for p in rs)==1
 assert sum(bool(p.returncode and 'account_in_other_tournament' in p.stderr) for p in rs)==1
 assert sum(x in load(s)['players'] for s in [a,b])==1
def same_revision():
 s=create(6)
 with concurrent.futures.ThreadPoolExecutor(2) as pool:
  rs=list(pool.map(lambda i:cas(s,nextstate(s,players=[uid(i)])),[13,14]))
 assert sorted(p.stdout.strip() for p in rs)==['f','t'] and load(s)['revision']==1
def invalid():
 s=create(7)
 for n in [nextstate(s,players=[uid(15),uid(15)]),nextstate(s,players=[uid(i) for i in range(15,20)]),nextstate(s,phase='final',players=[]),dict(s,revision=9)]:
  assert cas(s,n,False).returncode and load(s)==s
def terminal():
 s=create(8); n=nextstate(s,phase='semifinal',players=[uid(i) for i in range(21,25)])
 assert cas(s,n).stdout.strip()=='t'
 assert cas(n,nextstate(n,players=[uid(i) for i in range(22,26)]),False).returncode
 # CAS is a trusted storage interface, not an authoritative match verifier.
 f=nextstate(n,phase='final'); assert cas(n,f).stdout.strip()=='t'
 done=nextstate(f,phase='complete',champion=uid(21))
 assert cas(f,done).stdout.strip()=='t' and find(uid(21)) is None
 assert cas(done,nextstate(done,phase='queue'),False).returncode
 s2=create(9);assert cas(s2,nextstate(s2,players=[uid(21)])).stdout.strip()=='t'
def denied():
 for role in ['anon','authenticated']:
  for q in [f"SELECT public.afp_kt_candidate_find('{uid(10)}')",f"SELECT public.afp_kt_candidate_load('{uid(1)}')",f"SELECT public.afp_kt_candidate_create('{{}}'::jsonb)",f"SELECT public.afp_kt_candidate_cas('{uid(1)}',1,'{{}}'::jsonb)","SELECT * FROM public.afp_kt_candidate_state","SELECT * FROM public.afp_kt_candidate_members"]:
   p=sql(q,role,False);assert p.returncode and 'permission denied' in p.stderr
 for t in ['state','members']:
  p=sql('SELECT * FROM public.afp_kt_candidate_'+t,'service_role',False);assert p.returncode and 'permission denied' in p.stderr
for fn in [persist,exclusive,race,same_revision,invalid,terminal,denied]:check(fn.__name__,fn)
print('7/7 PostgreSQL persistence groups passed')
