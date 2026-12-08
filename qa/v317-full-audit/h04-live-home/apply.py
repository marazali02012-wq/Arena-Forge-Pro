from pathlib import Path
import hashlib,sys
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='54e968e575d1647cd0b98317ce16b6212cb870774f34139d2204eb6e9f9c861b', 'Wrong V317 baseline'
s=src.decode()
def put(old,new):
 global s
 assert s.count(old)==1,old[:80]
 s=s.replace(old,new)
 assert s.count(new)==1
css=(here/'home-lights.css').read_text()
assert '</style>' not in css and '`' not in css and '${' not in css
put(" +'<header class=\"top\" aria-label=\"Oyuncu ve kaynaklar\">'+profile", """ +'<style>"""+css.replace('\n',' ')+"""</style><div class="afp-home-lights" aria-hidden="true"><i class="mist"></i><i class="crystal"></i><i class="gate"></i><i class="torch torch-a"></i><i class="torch torch-b"></i></div>'
 +'<header class="top" aria-label="Oyuncu ve kaynaklar">'+profile""")
put(" let opener=null,statusTimer=0;", """ let opener=null,statusTimer=0;
 let lastHomeLevel=null,levelGlowTimer=0;
 const homeFrame=$('.frame'),homeProfile=$('.profile'),homeChest=$('[data-home-action="packs"]');
 function clearHomeGlow(){clearTimeout(levelGlowTimer);homeProfile.removeAttribute('data-afp-level-up');}
 function resetHomeGlow(){lastHomeLevel=null;clearHomeGlow();}
 function pauseHomeGlow(){homeFrame.toggleAttribute('data-afp-pause',document.hidden||!$('.dialog').hidden);}
 document.addEventListener('visibilitychange',pauseHomeGlow);
 new MutationObserver(pauseHomeGlow).observe($('.dialog'),{attributes:true,attributeFilter:['hidden']});""")
put("  text('[data-value=\"level\"]',level);text", """  if(lastHomeLevel!==null&&level>lastHomeLevel&&!document.hidden&&$('.dialog').hidden){
   clearTimeout(levelGlowTimer);
   homeProfile.setAttribute('data-afp-level-up','');
   levelGlowTimer=setTimeout(()=>homeProfile.removeAttribute('data-afp-level-up'),1000);
  }
  lastHomeLevel=level;
  text('[data-value="level"]',level);text""")
put("  badge('packs',ready.length);text('.castle", """  homeChest.toggleAttribute('data-afp-chest-ready',ready.length>0);
  badge('packs',ready.length);text('.castle""")
put("  else{closeTop();if(top&&topSaved!==null)", "  else{clearHomeGlow();closeTop();if(top&&topSaved!==null)")
put("window.addEventListener('afpSupabaseSessionChanged',refresh);\n setInterval(()=>{if(!document.hidden&&!overlay.hidden)refresh();},2000);","window.addEventListener('afpSupabaseSessionChanged',()=>{resetHomeGlow();refresh();});\n setInterval(()=>{if(!document.hidden&&!overlay.hidden)refresh();},2000);")
out=s.encode()
Path(sys.argv[2]).write_bytes(out)
print(hashlib.sha256(out).hexdigest(),len(out)-len(src))
