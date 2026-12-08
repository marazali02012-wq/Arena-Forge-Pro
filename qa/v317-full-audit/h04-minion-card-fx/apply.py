from pathlib import Path
import sys,hashlib
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='f3b6d7a7895b027bf06eda7926d87082d0c6be9da69fadd15e4b2e7bb6bf2a00'
a=b"""  const target=targets.find(el=>el.isConnected&&el.getClientRects().length);"""
z=b"""  if(kind==='minion'&&shell){
   const card=Array.from(shell.querySelectorAll('.afp134-card[aria-pressed="true"]')).find(el=>el.dataset.act==='hero:'+id);
   const up=shell.querySelector('.afp134-miUp');
   if(card&&up)targets.push(up);
  }
"""+a
assert s.count(a)==1
o=s.replace(a,z)
Path(sys.argv[2]).write_bytes(o)
print(hashlib.sha256(o).hexdigest())
