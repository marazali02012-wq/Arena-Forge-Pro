"""Run the already committed source checks on the exact isolated union.
Usage: run-checks.py REPO_ROOT PRIVATE_53 COMMON_54 REFEREE UNION
"""
import hashlib,subprocess,sys,tempfile
from pathlib import Path
repo,old,base,ref,new=map(lambda p:Path(p).resolve(),sys.argv[1:])
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
pin='a4d3fb835237d311c18c8217315b94c4d9094bcd0feb4baf375b230c0972ee1c'
assert sha(new)==pin
qa=repo/'qa/v328-visual-performance'
with tempfile.TemporaryDirectory(prefix='afp-private-qa-') as temp:
 t=Path(temp)
 def run(name,path,changes,args):
  s=(qa/path).read_text()
  for a,b in changes:
   assert s.count(a)==1,a;s=s.replace(a,b,1)
  p=t/name;p.write_text(s)
  subprocess.run(['node',str(p),*map(str,args)],check=True)
 run('seat.cjs','m06-seat-20261214/seat-check.cjs', [('69df2649c6056eab1e7aadd7f5a8b43ad370a57b5bfaaf516c90761c0b1da6b3',pin)],[base,new,ref])
 run('travel.cjs','m40-travel-20261214/check.cjs',[('1d383aa043e67847a1fb366419a26c5243f9bdefad69fe8d6219140776062a84',pin)],[base,new])
 # Existing M08 source fixture must extract the new real M40 live predicate, not stub it.
 run('m08.cjs','m08-peer-hit-20261214/check.cjs',[('4ca74fced840c49d96077627ee0d41ec8e40224af8396222debe464548305337',pin),(" return [line('function afp179IsBuried(')"," const m40=s.includes('const afM40BoltOwners=new WeakMap();')?cut('const afM40BoltOwners=new WeakMap();','function afM40BoltDraw('):'';\n return [m40,line('function afp179IsBuried(')")],[old,new])
