import sys,hashlib
from pathlib import Path
a=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(a).hexdigest()=='39812a75e3e29872d3347bebea28284954babbf9a4c046c988e06e6e165c5895'
old=b'''   if(body>px*1.55&&gap<span*.09){
    const direction=x===bx?(u.team==='ally'?-1:1):Math.sign(x-bx);
    const max=Math.min(px*.34,H*.024),blend=Math.max(0,Math.min(1,(span*.09-gap)/(span*.049)));'''
new=b'''   // Storm Dragon's front claws and muzzle extend far past its anchor.
   // Ease only the nearby fighter's existing paint offset; world position and range are untouched.
   const dragon=gameMode==='sky'&&b._afpBossArtKey==='boss.storm_dragon';
   const fadeStart=dragon?.123:.09;
   if(body>px*1.55&&gap<span*fadeStart){
    const direction=x===bx?(u.team==='ally'?-1:1):Math.sign(x-bx);
    const max=dragon?Math.min(px*.72,H*.079):Math.min(px*.34,H*.024);
    const blend=Math.max(0,Math.min(1,(span*fadeStart-gap)/(span*(dragon?.060:.049))));'''
assert a.count(old)==1 and new not in a
x=a.replace(old,new); assert x.replace(new,old)==a
Path(sys.argv[2]).write_bytes(x)
print(hashlib.sha256(x).hexdigest())
