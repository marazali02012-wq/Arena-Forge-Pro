from pathlib import Path
import hashlib,sys
p=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(p).hexdigest()=='c03acdf63f1ae2675e433aa59f57e84701a6236f214450d86796632cb791d668'
s=p.decode()
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a)
 s=s.replace(a,b,1)
e("const featured=af282OffersHtml()+'<div class=", "const featured='<div class=")
e("const tabs=[['featured','ÖNE ÇIKAN','star'],['cosmetics'", "const tabs=[['featured','ÖNE ÇIKAN','star'],['daily','GÜNLÜK TEKLİFLER','cards'],['cosmetics'")
e("const title={featured:'ÖNE ÇIKANLAR',cosmetics:", "const title={featured:'ÖNE ÇIKANLAR',daily:'GÜNLÜK TEKLİFLER',cosmetics:")
e("const body=active==='featured'?featured:active==='cosmetics'", "const body=active==='featured'?featured:active==='daily'?af282OffersHtml():active==='cosmetics'")
e("(active==='eventshop'||active==='play')?'':'<div class=\"af171-galleryNav\"", "(active==='daily'||active==='eventshop'||active==='play')?'':'<div class=\"af171-galleryNav\"")
e('style="min-height:36px!important;height:36px!important;padding:5px 6px!important" data-act="shopTab:', 'style="min-height:34px!important;height:34px!important;padding:4px 5px!important" data-act="shopTab:')
e('class="af4-shopTabs af171-categories" role="tablist"', 'class="af4-shopTabs af171-categories" style="display:grid!important;grid-template-rows:repeat(6,34px)!important;align-content:start!important;gap:2px!important;padding:4px 5px!important;box-sizing:border-box!important" role="tablist"')
e('height:34px!important;padding:4px 5px!important" data-act="shopTab:', 'height:34px!important;margin:0!important;padding:4px 5px!important" data-act="shopTab:')
a='</body>'
e(a,'''<style id="af317-daily-shelf">
html #af171Shop.af171-market .af171-categories{display:grid!important;grid-template-rows:repeat(6,34px)!important;align-content:start!important;gap:2px!important;padding:4px 5px!important}
html #af171Shop.af171-market .af171-categories>button{margin:0!important}
html #af171Shop .af171-category>span{min-width:0;white-space:normal;line-height:1.08}
html #af171Shop #af171Tab-daily>span{font-size:9px!important;letter-spacing:.025em!important}
html #af171Shop[data-category="daily"] .af282-daily{margin:0!important}
html #af171Shop[data-category="featured"] .af173-showcase{margin-top:0!important}
</style>'''+a)
p=s.encode();Path(sys.argv[2]).write_bytes(p);print(hashlib.sha256(p).hexdigest())
