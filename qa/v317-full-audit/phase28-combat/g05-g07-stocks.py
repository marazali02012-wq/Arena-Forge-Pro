"""Re-run the versioned G05–G07 source probes against exact integrated stock.
The patch-off control exists in Node memory only. No browser or real pixels.
"""
import hashlib,json,subprocess,sys,tempfile
from pathlib import Path
STOCK='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
OLD='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
assert len(sys.argv)==3,'usage: g05-g07-stocks.py private-stock.html prior-probe-directory'
source,probes=map(Path,sys.argv[1:])
assert hashlib.sha256(source.read_bytes()).hexdigest()==STOCK
files={
 'G05':'g05_sink_candidate.cjs',
 'G06':'g06_grip_candidate.cjs',
 'G07':'g07_hud_verify.cjs',
}
cases={}
with tempfile.TemporaryDirectory(prefix='p28-stock-gates-') as tmp:
 for case,fn in files.items():
  script=(probes/fn).read_text()
  assert script.count(OLD)==1
  script=script.replace(OLD,STOCK,1)
  tag="const s=raw.toString('utf8');"
  assert script.count(tag)==1
  script=script.replace(tag,tag.replace(' s=',' stock='),1)
  if case=='G06':
   begin='let c=s;for(const [a,b] of patches)'
   assert script.count(begin)==1
   script=script.replace(begin,"let s=stock;for(const [a,b] of patches.slice().reverse()){assert.equal(s.split(b).length,2,b);s=s.replace(b,a);}\n"+begin,1)
   script=script.replace('assert.equal(back,s);','assert.equal(back,s);assert.equal(c,stock);')
  else:
   guard='assert.equal(s.split(old).length,2);'
   assert script.count(guard)==1
   script=script.replace(guard,"assert.equal(stock.split(fix).length,2);const s=stock.replace(fix,old);"+guard,1)
   if case=='G07':
    script=script.replace('b2dc8dad33ad775d33ee13e49c63562cf14dc1cfccdc580df23497278fd1fde5',STOCK)
    script=script.replace('assert.equal(sha(c),CAND);','assert.equal(sha(c),CAND);assert.equal(c,stock);')
   else:
    script=script.replace('assert.equal(candidate.replace(fix,old),s);','assert.equal(candidate.replace(fix,old),s);assert.equal(candidate,stock);')
  values={'G05':('baseHash,candidateHash:hash(candidate)','mutantSha:hash(s),stockSha:hash(candidate)'), 'G06':('baseHash:BASE,candidateHash:hash(c)','mutantSha:hash(s),stockSha:hash(c)'), 'G07':('candidateSHA:CAND','mutantSha:sha(s),stockSha:CAND')}
  a,b=values[case]
  assert script.count(a)==1
  script=script.replace(a,b,1)
  dest=Path(tmp)/fn
  dest.write_text(script)
  res=subprocess.run(['node',str(dest),str(source)],check=True,capture_output=True,text=True,timeout=30)
  cases[case]=json.loads(res.stdout)
expected={
 'G05':{'unchanged':1344,'selected':606,'changed':282,'complete':6,'selectionParity':240,'fallback':240},
 'G06':{'cases':720,'changed':4,'same':716},
 'G07':{'sequences':288,'frames':9216,'fixed':4608,'equal':4608,'newRange':0},
}
assert all(all(cases[k].get(k2)==v for k2,v in d.items())for k,d in expected.items()),cases
print(json.dumps({'stock':STOCK,'cases':cases},indent=2))
