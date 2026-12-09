"""Keep onboarding guide behind the battle result without delaying FTUE progress."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3]); d=src.read_bytes()
assert hashlib.sha256(d).hexdigest()=='c2e79fe3118f46d536a1376d5a6e9b08cd21422f1076ce49e9a7baadbd0e9f37'
i=d.index(b'<script id="AFP_GUIDE">');j=d.index(b'</script>',i)
part=d[i:j]
def edit(a,b):
 global part
 assert part.count(a)==1,a
 part=part.replace(a,b)
q=b'    if(document.hidden){hideUi();return;}\n    if(Date.now()<noteUntil&&!host().playing())'
edit(q,b"""    if(document.hidden){hideUi();return;}
    const endPanel=document.getElementById('end');
    const showingResult=!!(endPanel&&!endPanel.hidden&&!endPanel.classList.contains('hide'));
    if(!showingResult&&Date.now()<noteUntil&&!host().playing())""")
edit(b"    if(overlayOpen()||document.querySelector('.afp-story')){hideUi();return;}",
     b"    if(showingResult||overlayOpen()||document.querySelector('.afp-story')){hideUi();return;}")
buf=d[:i]+part+d[j:];dst.write_bytes(buf);print(hashlib.sha256(buf).hexdigest())
