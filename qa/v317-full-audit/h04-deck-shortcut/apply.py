from pathlib import Path
import sys,hashlib
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='78922601344bcd00e73a2225bfc5c1e6ed921baeed1664757dff5616f201b8f7'
a=b"""  if(kind==='minion')targets=Array.from(document.querySelectorAll('#af284Forge[open] .af284-forecast,#hmdHeroDetailOverlay.open .afp93-detail-screen'));"""
z=b"""  if(kind==='minion'){
   targets=Array.from(document.querySelectorAll('#af284Forge[open] .af284-forecast'));
   const deckDetail=document.querySelector('#hmdHeroDetailOverlay.open');
   const upgrade=deckDetail&&deckDetail.dataset.heroType===id&&deckDetail.querySelector('.afp93-upgrade');
   if(upgrade)targets.push(upgrade);
  }"""
assert s.count(a)==1
o=s.replace(a,z)
Path(sys.argv[2]).write_bytes(o)
print(hashlib.sha256(o).hexdigest())
