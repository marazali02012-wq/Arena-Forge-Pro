"""Private V328 shop preview: no money, no profile writes, no native purchase."""
from pathlib import Path
import hashlib,re,sys,subprocess,os,json
BASE='00fa35d5c659b1e5d00eb78a041be1784a3e24c085b6351daa4985ff9ce27c9f'
sha=lambda b:hashlib.sha256(b).hexdigest()
# Proposed commercial terms, not a live catalogue. Currency names follow existing economy.
PACKS=[
 dict(id='afp_growth_small_v1',label='Küçük gelişim paketi',tryKurus=2999,credits=500,runes=[15,10,5,2,1],shards=3),
 dict(id='afp_growth_medium_v1',label='Orta gelişim paketi',tryKurus=7999,credits=1300,runes=[40,26,14,6,4],shards=8),
 dict(id='afp_growth_large_v1',label='Büyük gelişim paketi',tryKurus=14999,credits=2600,runes=[80,52,28,12,8],shards=16),
 dict(id='afp_growth_legend_v1',label='Efsanevi gelişim paketi',tryKurus=24999,credits=4500,runes=[140,90,48,22,14],shards=28),
 dict(id='afp_premium_season_v1',label='Premium sezon bileti',tryKurus=9999,seasonPass=True)]
JS=r''' // Separate preview catalogue: never add consumables to the legacy entitlement IDS.
 const GROWTH=Object.freeze(__PACKS__.map(p=>Object.freeze({...p,...(p.runes?{runes:Object.freeze(p.runes)}:{})})));
 function growthTargets(){
  try{return PREP_HERO_TYPES.filter(t=>HERO_INFO[t]&&AF59_ACTIVE_SET.has(t)&&isUnlocked(t)&&!afp182PassOnly(t)&&heroLevel(t)<30).map(t=>({id:t,label:String(HERO_INFO[t].name||t)}));}catch(_){return [];}
 }
 function renderGrowthPreview(){
  const targets=growthTargets(),runeNames=['Sıradan','Nadir','Epik','Efsanevi','Platin'];
  const choices=targets.map(t=>'<option value="'+esc(t.id)+'">'+esc(t.label)+'</option>').join('');
  const selector='<label class="afp175-note">Parça hedefi (önizleme) <select aria-label="Açık minyon seç"'+(!targets.length?' disabled':'')+'><option value="">'+(targets.length?'Açık minyon seç':'Uygun açık minyon yok')+'</option>'+choices+'</select></label>';
  const cards=GROWTH.map(p=>{const desc=p.seasonPass?'Mevcut sezonun premium ödül yolu. 5.000 krediyle açma seçeneği korunur.':esc(p.credits)+' kredi · '+esc(p.shards)+' seçili açık minyon parçası<br>'+p.runes.map((n,i)=>esc(n)+' '+runeNames[i]+' rünü').join(' · ');
   return '<article class="afp175-product"><b>'+esc(p.label)+'</b><small>'+desc+'</small><span>Önerilen fiyat: '+(p.tryKurus/100).toFixed(2).replace('.',',')+' TL</span><button type="button" disabled aria-disabled="true" data-afp-growth-preview="'+esc(p.id)+'">SATIŞ KAPALI</button></article>';
  }).join('');
  return '<p class="afp175-note">Gelişim paketleri · Test önizlemesi. Gerçek ödeme ve ödül teslimi kapalıdır. Kupa yolu ve mevcut ücretsiz kazanımlar değişmedi.</p>'+selector+'<div class="afp175-products">'+cards+'</div><p class="afp175-note" role="status">Kilitli minyon satın alınamaz. Google Play fiyatları ve güvenli sunucu teslimi doğrulanmadan satış açılmaz.</p>';
 }
'''
def patch(raw):
 assert sha(raw)==BASE
 s=raw.decode('utf-8');old=' function renderShelf(){\n  if(ready()&&Date.now()-lastQuery>12000)'
 new=JS.replace('__PACKS__',json.dumps(PACKS,ensure_ascii=False,separators=(',',':')))+' function renderShelf(){\n  if(ready()&&Date.now()-lastQuery>12000)'
 # Retain old native handlers, but do not query or allow purchase from new preview.
 a=s.index(' function renderShelf(){\n  if(ready()&&Date.now()-lastQuery>12000)');b=s.index('\n document.addEventListener',a)
 before=s[a:b];after=JS.replace('__PACKS__',json.dumps(PACKS,ensure_ascii=False,separators=(',',':')))+''' function renderShelf(){
  return '<div id="afp175PlayShelf">'+renderGrowthPreview()+'</div>';
 }'''
 edits=[(before,after),('if(el)el.innerHTML=renderInner();','if(el)el.innerHTML=renderGrowthPreview();'),("['play','PLAY','gift']","['play','GELİŞİM','gift']"),("play:'GOOGLE PLAY HAZIRLIĞI'","play:'GELİŞİM PAKETLERİ'"),("{catalog:CATALOG,get enabled()","{catalog:CATALOG,growthCatalog:GROWTH,get enabled()")]
 for x,y in edits:
  assert s.count(x)==1,x;s=s.replace(x,y,1)
 out=s.encode();reverse=s
 for x,y in edits[::-1]:
  assert reverse.count(y)==1,y;reverse=reverse.replace(y,x,1)
 assert reverse.encode()==raw
 return out
if __name__=='__main__':
 raw=Path(sys.argv[1]).read_bytes();out=patch(raw)
 pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,v,re.I|re.S)) for v in (raw,out)];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert len(changed)==2,changed
 for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
 print(json.dumps({'sha':sha(out),'bytes':len(out),'changedScripts':changed,'reverse':True}))
