import hashlib,sys
from pathlib import Path
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
old=b"const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);"
new=b"""const ground=(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram')||(f.card==='af37_alev_muhafizi'&&name==='fx_fire_shield');
  const pos=ground?c:(t?af285Pos(t):c);"""
assert s.count(old)==1
c=s.replace(old,new);assert c.replace(new,old)==s
assert hashlib.sha256(c).hexdigest()=='329acc7d9a16d6ae092bc137f042072ac7272ad810b26758e4dcd08897fc9771'
sys.stdout.buffer.write(c)
