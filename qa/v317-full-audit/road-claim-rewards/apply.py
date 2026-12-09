from pathlib import Path
import hashlib,sys
p=Path(__file__).parent
s0=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s0).hexdigest()=='09e2b12264a20c604a6878ea41f7d4123930a37bcdd12a5992b2a2a924e7fd47'
s=s0.decode()
a=s.index(' function rd317Receipt(n,credit,extra){')
b=s.index(' function rdClaim(key){',a)
s=s[:a]+(p/'receipt.js').read_text()+s[b:]
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:160])
 s=s.replace(a,b,1)
a="  const p=P(),cr0=Math.max(0,+p.credits||0),before=new Set(d.nodes.filter(x=>x.st==='claimed').map(x=>x.key));"
e(a,a+"\n  const shards0={...(p.shards||{})};")
e("if(saved&&fresh.some(x=>x.key===key))rd317Receipt(n,dcr,fresh.length);","if(saved&&fresh.some(x=>x.key===key))rd317Receipt(n,dcr,fresh,shards0,p2);")
e("</body>",'<style id="af317-reward-counts">'+(p/'style.css').read_text()+'</style></body>')
z=s.encode();Path(sys.argv[2]).write_bytes(z);print(hashlib.sha256(z).hexdigest())
