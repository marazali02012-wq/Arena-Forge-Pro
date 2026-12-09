from pathlib import Path
import hashlib,sys
p=Path(__file__).parent;s0=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s0).hexdigest()=='30fca53e5116e1d2bc4aa911f847cad3ccbbb41f37d1b0cb2729fbff2cfe8c2d'
s=s0.decode()
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:140])
 s=s.replace(a,b,1)
e("</body>",'<style id="af317-road-shop">(</style></body>'.replace('(', (p/'style.css').read_text(),1))
e(" function rdClaim(key){",(p/'receipt.js').read_text()+" function rdClaim(key){")
a="function rdCloseInfo(){if(rdInfo&&!rdInfo.hidden){"
e(a,a+"rdInfo.querySelector('.af317-road-receipt')?.remove();")
a="let saved=true;if(!n.char){try{const raw=LS('arenaForgeProProfileV19');const sp=raw?JSON.parse(raw):null;saved=n.cmd?"
e(a,"let saved=false;{try{const raw=LS('arenaForgeProProfileV19');const sp=raw?JSON.parse(raw):null;saved=n.char?!!sp?.af36Col?.owned?.[n.char]:n.cmd?")
a="   const extra=fresh.length>1?' · birlikte işlenen ödül: '+fresh.length:'';"
e(a,a+"\n   if(saved&&fresh.some(x=>x.key===key))rd317Receipt(n,dcr,fresh.length);")
# The current road dialog owns the confirmation; leave legacy toasts elsewhere.
e(' function runAct(act){',' function runAct(act,inline=false){')
e('t.hidden=true;t.dataset.act=act;shell.appendChild(t);','t.hidden=true;t.dataset.act=act;if(inline)t.dataset.af317Inline="1";shell.appendChild(t);')
e("else runAct(n.char?'af36RoadClaim:'+n.char:'roadClaim');","else runAct(n.char?'af36RoadClaim:'+n.char:'roadClaim',true);")
e("  roadClaim:()=>{","  roadClaim:(arg,b)=>{")
e("updateProfileUI();hubToast(g.length?'Kupa ödülü: '+g.join(' · '):'Yeni kupa ödülü kaydedilmedi.');","updateProfileUI();if(!b?.dataset.af317Inline)hubToast(g.length?'Kupa ödülü: '+g.join(' · '):'Yeni kupa ödülü kaydedilmedi.');")
e("  af36RoadClaim:id=>{","  af36RoadClaim:(id,b)=>{")
e("hubToast('🏆 '+((list.find(x=>x.id===id)||{}).name||'Karakter')+' Kupa Yolu ödülü olarak açıldı!');","if(!b?.dataset.af317Inline)hubToast('🏆 '+((list.find(x=>x.id===id)||{}).name||'Karakter')+' Kupa Yolu ödülü olarak açıldı!');")
e("""(m?'<p class="afx-rdMsg'+(/^✓/.test(m)?' is-ok':' is-bad')+'" role="status">'+esc(m)+'</p>':'')""","""(m?'<p class="afx-rdMsg'+(/^✓/.test(m)?' is-ok':' is-bad')+(w.querySelector('.af317-road-receipt')?' af317-reader':'')+'" role="status">'+esc(m)+'</p>':'')""")
z=s.encode();Path(sys.argv[2]).write_bytes(z);print(hashlib.sha256(z).hexdigest())
