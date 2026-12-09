from pathlib import Path
import hashlib, sys
base = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(base).hexdigest() == '64ce273d2653e53dbb0015da0650b045837eb4b17229c6d79f9a0580c5d7a720'
def replace(old,new):
    global base
    old,new=old.encode(),new.encode()
    assert base.count(old)==1
    base=base.replace(old,new,1)
replace('<h3>ÖZELLİKLER</h3><div class="hmdHeroDetailStats">',
    '<h3>ÖZELLİKLER</h3><div class="afp93-next-label" data-afp-next-label hidden></div><div class="hmdHeroDetailStats">')
for stat in ('atk','hp'):
    old='<strong data-stat="'+stat+'"></strong>'
    replace(old,'<span class="afp93-stat-values">'+old+'<span class="afp93-next-delta" data-afp-next-stat="'+stat+'" hidden></span></span>')
old="""    set('[data-afp93="now"]','SV '+lv);"""
replace(old,"""    // Geliştirme mevcut 0-5 güç aşamasını sıfırlar (af132OnLevel).
    // Mevcut satırlar zaten oyunun ilgili kart değerleridir, grup adediyle tekrar çarpılmaz.
    const nextStats=max?null:heroStats(type,{level:lv+1,stage:0});
    const previewLabel=heroDetailOverlay.querySelector('[data-afp-next-label]');
    previewLabel.hidden=!nextStats;
    previewLabel.textContent=nextStats?'SV '+(lv+1)+' FARKI':'';
    for (const key of ['atk','hp']){
      const chip=heroDetailOverlay.querySelector('[data-afp-next-stat="'+key+'"]');
      chip.hidden=!nextStats;
      if(!nextStats){chip.textContent='';delete chip.dataset.value;delete chip.dataset.delta;continue;}
      const value=nextStats[key],delta=value-stats[key];
      chip.dataset.value=value;chip.dataset.delta=delta;
      chip.textContent=(delta>0?'+':'')+delta.toLocaleString('tr-TR');
      chip.setAttribute('aria-label','Seviye '+(lv+1)+': '+value.toLocaleString('tr-TR')+'; fark '+chip.textContent);
    }
"""+old)
old='#hmdHeroDetailOverlay.afp93-detail .hmdHeroDetailMeta,#hmdHeroDetailOverlay.afp93-detail .hmdHeroDetailAbility{'
replace(old,"""#hmdHeroDetailOverlay.afp93-detail .afp93-next-label{
 margin:-4px 0 6px;text-align:right;color:#aaddba;font-size:10px;font-weight:800;letter-spacing:.05em;}
#hmdHeroDetailOverlay.afp93-detail .afp93-stat-values{display:inline-flex;align-items:center;gap:6px;white-space:nowrap;}
#hmdHeroDetailOverlay.afp93-detail .afp93-next-delta{
 min-width:30px;text-align:center;padding:2px 5px;border-radius:4px;background:#1a3831;color:#c0f0ca;font-size:11px;font-weight:800;font-variant-numeric:tabular-nums;}
#hmdHeroDetailOverlay.afp93-detail .afp93-next-delta[data-delta="0"]{background:#273347;color:#cbd4e6;}
#hmdHeroDetailOverlay.afp93-detail .afp93-next-delta[hidden],#hmdHeroDetailOverlay.afp93-detail .afp93-next-label[hidden]{display:none!important;}
"""+old)
Path(sys.argv[2]).write_bytes(base)
print(hashlib.sha256(base).hexdigest())
