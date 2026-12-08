from pathlib import Path
import hashlib,sys
i,o=map(Path,sys.argv[1:])
s=i.read_bytes()
assert hashlib.sha256(s).hexdigest()=='78a6de2eec1b5c4e489b9fd66efd2bb2116541e0fd9e8907afddb58aef7daf2c'
edits=[
(b'st.afpStoneSettle={from,first,at:env.t};',b'st.afpStoneSettle={from,first,at:env.t,visual:0};'),
(b'      if(k&&env.t-k.at>=.28)',b'      // A delayed render must not teleport a planted foot across its lift phase.\n      if(k&&env.t>k.at&&dt>0)k.visual=Math.min(.28,k.visual+Math.min(dt,.032));\n      if(k&&k.visual>=.28)'),
(b'(env.t-k.at-(i===k.first?0:.14))/.14',b'(k.visual-(i===k.first?0:.14))/.14')]
b=s
for a,c in edits:
 assert b.count(a)==1
 b=b.replace(a,c,1)
r=b
for a,c in reversed(edits):
 assert r.count(c)==1
 r=r.replace(c,a,1)
assert r==s
o.write_bytes(b)
print(hashlib.sha256(b).hexdigest())
