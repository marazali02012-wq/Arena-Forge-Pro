from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='2e93da5c86919cf8441739061735c9685d1a4336811e6cd21ae54ae3dabc1e61'
s=src.decode()
def put(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
css=Path(__file__).with_name('portrait.css').read_text()
put('<style id="afp-growth-feedback-css">','<style id="afp-deck-rank-pass-css">'+css+'</style>\n<style id="afp-growth-feedback-css">')
put('function afpGrowthFeedback(kind,id){','''function afpGrowthFeedback(kind,id,fromLevel,toLevel){''')
put("   if(upgrade)targets.push(upgrade);",'''   if(upgrade&&Number.isInteger(fromLevel)&&toLevel===fromLevel+1){
    const art=deckDetail.querySelector('.afp93-artbox');
    if(art){
     art.querySelector('.afp93-rank-fx')?.remove();
     const layer=document.createElement('span');layer.className='afp93-rank-fx';layer.setAttribute('aria-hidden','true');
     layer.innerHTML='<i class="afp93-rank-bloom"></i><i class="afp93-rank-sweep"></i><span class="afp93-rank-mark"><small>SV '+fromLevel+'</small><span>›</span><b>SV '+toLevel+'</b></span>';
     art.appendChild(layer);
     setTimeout(()=>layer.remove(),1260);
     return;
    }
   }
   if(upgrade)targets.push(upgrade);''')
put("  afpGrowthFeedback('minion',type);\n  return {ok:true,level:heroLevel(type)};", "  afpGrowthFeedback('minion',type,lv,heroLevel(type));\n  return {ok:true,level:heroLevel(type)};")
put("    const set=(sel,txt)=>{const el=heroDetailOverlay.querySelector(sel);", "    heroDetailOverlay.querySelector('.afp93-rank-fx')?.remove();\n    const set=(sel,txt)=>{const el=heroDetailOverlay.querySelector(sel);")
out=s.encode()
Path(sys.argv[2]).write_bytes(out)
print(hashlib.sha256(out).hexdigest())
