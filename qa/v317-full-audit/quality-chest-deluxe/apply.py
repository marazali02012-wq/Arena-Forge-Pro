from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:])
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='fb47492c3bad359778e9de50976cb815dc803db180542a0ce6c2c44e45183182'
def replace(old,new):
    global raw
    assert raw.count(old)==1
    raw=raw.replace(old,new)
replace(b'html body #chestRevealBackdrop#chestRevealBackdrop#chestRevealBackdrop#chestRevealBackdrop .afp-chest-paid .chestRevealCards{left:65%!important}\n', b'')
anchor=b"      panel.classList.add('afp-chest-paid');icon.classList.add('afp-chest-sequence');\n"
replace(anchor,anchor+b"""      // Keep payout cards clear of the chest. Legacy reward rules force full-width centering.
      const rewardColumn=panel.querySelector('.chestRevealCards');
      if(rewardColumn&&window.matchMedia('(min-width: 650px)').matches){
        Object.entries({left:'35%',right:'3%',width:'auto','max-width':'none',transform:'none'})
          .forEach(([key,value])=>rewardColumn.style.setProperty(key,value,'important'));
      }
""")
dst.write_bytes(raw)
print(hashlib.sha256(raw).hexdigest())
