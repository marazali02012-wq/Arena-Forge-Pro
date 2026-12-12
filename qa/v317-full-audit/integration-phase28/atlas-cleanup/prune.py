"""Exact A12 QA-only removal of superseded movement sheets; preserve idle/death fallbacks and all card art."""
from pathlib import Path
import hashlib,json,sys
BASE='cb4dcd8010ebca2795aa4ef6e18a79b9c5a8a3981a20fc1d2d1feed7914781b8'
TYPES=('afn_kehribar_sovalye','afn_sicrayan_kocbasi','afn_zincir_kiran','afn_kirik_kuklaci','afn_kirik_saat_efendisi','afn_donuk_mizrakci','afn_kapi_ustasi')
def sha(b):return hashlib.sha256(b).hexdigest()
def build(raw):
 if sha(raw)!=BASE:raise ValueError('unexpected exact source')
 region=raw.index(b'<script data-bundled="af_new_minions.js">')
 end=raw.index(b'</script>',region)
 old=raw[region:end];new=old; removed=[];patches=[]
 for marker,keys in [(b'const embedded=', [f'{t}/{s}' for t in TYPES for s in ('walk','attack','hurt')]),(b'const afBulkAtlases=', ['afn_sicrayan_kocbasi'])]:
  start=new.index(marker)+len(marker)
  v,n=json.JSONDecoder().raw_decode(new[start:].decode('utf-8'))
  before=new[start:start+n];assert json.dumps(v,separators=(',',':'),ensure_ascii=False).encode()==before
  for k in keys:
   val=v.pop(k);src=val if isinstance(val,str) else val['src'];removed.append({'key':k,'bytes':len(src),'sha256':sha(src.encode())})
  after=json.dumps(v,separators=(',',':'),ensure_ascii=False).encode()
  new=new[:start]+after+new[start+n:];patches.append((before,after))
 # Avoid requesting obsolete motion files; no change to battle rules or current renderers.
 a=b"   if (battle) for (const state of ['walk', 'attack', 'hurt', 'death']) get(type, state);"
 b=b"   if (battle) for (const state of ("+json.dumps(list(TYPES),separators=(',',':')).encode()+b".includes(type) ? ['death'] : ['walk', 'attack', 'hurt', 'death'])) get(type, state);"
 assert new.count(a)==1;new=new.replace(a,b,1);patches.append((a,b))
 rev=new
 for a,b in reversed(patches):assert rev.count(b)==1;rev=rev.replace(b,a,1)
 assert rev==old
 out=raw[:region]+new+raw[end:];assert sha(raw[:region]+rev+raw[end:])==BASE
 return out,{'base_sha256':BASE,'candidate_sha256':sha(out),'before_bytes':len(raw),'after_bytes':len(out),'saved_bytes':len(raw)-len(out),'removed':removed,'rollback_exact':True,'preserved':['card art','idle fallback','death atlas','grave','A01-A03','A06-A07 legacy fallback','all other units','all gameplay scripts outside af_new_minions.js']}
if __name__=='__main__':
 src,dst,report=map(Path,sys.argv[1:]);out,qa=build(src.read_bytes());
 with dst.open('xb') as f:f.write(out)
 report.write_text(json.dumps(qa,indent=2));print(json.dumps({k:v for k,v in qa.items() if k!='removed'},indent=2))
