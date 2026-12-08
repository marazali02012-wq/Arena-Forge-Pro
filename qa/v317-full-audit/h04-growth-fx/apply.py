from pathlib import Path
import hashlib,sys
base='0259ded829c445a6dac8b8dd838816d65c3800968c4a56a2ad2be9295ac44a6d'
src=Path(sys.argv[1]).read_bytes()
if hashlib.sha256(src).hexdigest()!=base: raise SystemExit('V317 ana üs tabanı eşleşmiyor.')
s=src.decode()
def put(a,b):
 global s
 if s.count(a)!=1:raise ValueError(a[:100])
 s=s.replace(a,b)
put('<script data-bundled="afp_motor.js">','''<style id="afp-growth-feedback-css">
[data-afp-growth-feedback]{outline:2px solid var(--afp-growth-tone,#ffca65);outline-offset:-3px;animation:afp-growth-feedback .82s ease-out both}
[data-afp-growth-feedback="hero"]{--afp-growth-tone:#ffd376}
[data-afp-growth-feedback="minion"]{--afp-growth-tone:#7ee7eb}
[data-afp-growth-feedback="fort"]{--afp-growth-tone:#efb578}
@keyframes afp-growth-feedback{0%{box-shadow:inset 0 0 0 rgba(239,183,100,0)}26%{box-shadow:inset 0 0 22px var(--afp-growth-tone)}100%{box-shadow:inset 0 0 0 rgba(239,183,100,0)}}
@media(prefers-reduced-motion:reduce){[data-afp-growth-feedback]{animation:none}}
</style>
<script data-bundled="afp_motor.js">''')
put('function af326Upgrade(kind)', '''// Presentation only. Call from a successful, saved mutation, never from a tap or rerender.
function afpGrowthFeedback(kind,id){
 if(document.hidden)return;
 requestAnimationFrame(()=>{
  if(document.hidden)return;
  const shell=document.getElementById('af324Shell');
  let targets=[];
  if(kind==='fort'&&shell)targets=Array.from(shell.querySelectorAll('[data-fort]')).filter(el=>el.dataset.fort===id);
  if(kind==='hero'&&shell)targets=Array.from(shell.querySelectorAll('[data-act]')).filter(el=>el.dataset.act==='h:level|'+id).map(el=>el.closest('.af332-progressCard')||el.closest('.af332-lvRow')||el);
  if(kind==='minion')targets=Array.from(document.querySelectorAll('#af284Forge[open] .af284-forecast,#hmdHeroDetailOverlay.open .afp93-detail-screen'));
  const target=targets.find(el=>el.isConnected&&el.getClientRects().length);
  if(!target||target.hasAttribute('data-afp-growth-feedback'))return;
  target.setAttribute('data-afp-growth-feedback',kind);
  setTimeout(()=>target.removeAttribute('data-afp-growth-feedback'),850);
 });
}
function af326Upgrade(kind)''')
put("const saved=saveProfile();try{updateProfileUI();}catch(e){}hubToast(saved?(kind", "const saved=saveProfile();if(saved)afpGrowthFeedback('fort',kind);try{updateProfileUI();}catch(e){}hubToast(saved?(kind")
put(" return {ok:true,pu:leveled?0:s.pu[t],cost:c,group:g.k,leveled,level:heroLevel(t)};", " afpGrowthFeedback('minion',t);\n return {ok:true,pu:leveled?0:s.pu[t],cost:c,group:g.k,leveled,level:heroLevel(t)};")
put("  return {ok:true,level:heroLevel(type)};", "  afpGrowthFeedback('minion',type);\n  return {ok:true,level:heroLevel(type)};")
put(" const ok=saveProfile();return ok===false?'Seviye atladı ama kayıt doğrulanamadı.':'';}", " const ok=saveProfile();if(ok!==false)afpGrowthFeedback('hero',id);return ok===false?'Seviye atladı ama kayıt doğrulanamadı.':'';}")
out=s.encode()
Path(sys.argv[2]).write_bytes(out)
print(hashlib.sha256(out).hexdigest(),len(out)-len(src))
