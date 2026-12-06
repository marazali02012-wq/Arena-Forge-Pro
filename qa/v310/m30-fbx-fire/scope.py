from pathlib import Path
import sys,re,hashlib
a,b=[Path(x).read_text() for x in sys.argv[1:]]
assets=lambda s:re.findall(r'data:(?:image|model|application)/[^,\s"\']+;base64,[A-Za-z0-9+/=]+',s)
assert assets(a)==assets(b)
def between(s,start,end):
 p=s.index(start);return s[p:s.index(end,p)]
for p,q in [
 ('function af285Impact(u,def,c)','function af285ResetBattleEffects()'),
 ('function af285NetFx()','function af285Begin(u,def,plan)'),
 ('AF285_DEFS.af37_ates_elementali={','  onCast(u'),
 ('  pose(s,p){\n    if(s===AF285_WIND)return {dy:.04*af285Ease(p)','AF285_CUE.core_flare='),
 ('AF285_CUE.core_flare=','/* ---------- 4. BUZ ELEMENTALİ'),
 ('af37_ates_elementali:{cost:5','af37_buz_elementali:{cost:5'),
 ('function afM28Ground()','let afM01ArcBudget=0;'),
]:
 old,new=between(a,p,q),between(b,p,q)
 if p=='function afM28Ground()': new=new.split("const afM30Kind=")[0]
 assert old==new,p
print('Verbatim encoded assets:',len(assets(a)),'; M30 gameplay, network FX serialization, passive death, stock fallback and M28 draw unchanged')
