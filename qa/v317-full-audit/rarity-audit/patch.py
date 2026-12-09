from pathlib import Path
import hashlib,sys
BASE='3757dd8d602c097695e09a09219d169829a89a05665a2f6109e5ecd248ad1028'

def apply(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 s=raw.decode(); changes=[]
 def rep(a,b,n=1):
  nonlocal s
  assert s.count(a)==n,(a[:120],s.count(a),n)
  s=s.replace(a,b,n);changes.append((a,b,n))
 # Presentation mapping only. Keep the internal rarity, all card IDs, economy and saves.
 anchor="function af132Group(t){return AF132_RAR[String((HERO_INFO[t]||{}).rarity||'')]||'common';}"
 helper='''
function afpRarityVisual(t){
 const raw=String((HERO_INFO[t]||{}).rarity||''),key=AF132_RAR[raw];
 const g=key&&AF132_BY[key];
 if(!g)return null;
 const marks={common:'●',rare:'▲',epic:'■',legend:'◆',platinum:'✦'};
 const labels={common:'Sıradan',rare:'Nadir',epic:'Epik',legend:'Efsanevi',platinum:'Platin'};
 return {key,color:g.c,mark:marks[key],label:af132EN()?g.en:labels[key]};
}
function afpRarityLabel(t){const v=afpRarityVisual(t);return v?v.label:String((HERO_INFO[t]||{}).rarity||'Minyon');}
function afpRarityAttrs(t){const v=afpRarityVisual(t);return v?' data-afp-rarity="'+v.key+'" style="--afp-tier-color:'+v.color+';border-color:'+v.color+'!important"':'';}
function afpRarityMark(t){const v=afpRarityVisual(t);return v?'<span class="afp-rarity-mark" aria-hidden="true">'+v.mark+'</span>':'';}
function afpRarityStamp(node,t){const v=afpRarityVisual(t);if(!v)return;node.dataset.afpRarity=v.key;node.style.setProperty('--afp-tier-color',v.color);node.style.setProperty('border-color',v.color,'important');node.insertAdjacentHTML('beforeend',afpRarityMark(t));}
'''
 rep(anchor,anchor+helper)
 # Two existing deck card renderers, not a MutationObserver or name lookup.
 anchor="b.insertAdjacentHTML('beforeend',af291Trim(type));"
 rep(anchor,anchor+'afpRarityStamp(b,type);',2)
 rep('b.dataset.copyNumber=String(copyNo);b.dataset.copyLimit=String(copyLimit);','b.dataset.copyNumber=String(copyNo);b.dataset.copyLimit=String(copyLimit);b.dataset.deckType=type;')
 rep("+' · '+energyCost(type)+' enerji · seviye '+heroLevel(type)+(unlocked?'':' · kilitli')", "+' · '+energyCost(type)+' enerji · '+afpRarityLabel(type)+' · seviye '+heroLevel(type)+(unlocked?'':' · kilitli')")
 rep("+' · '+energyCost(type)+' enerji · seviye '+heroLevel(type));b.title=", "+' · '+energyCost(type)+' enerji · '+afpRarityLabel(type)+' · seviye '+heroLevel(type));b.title=")
 rep("set('[data-afp93=\"rarity\"]',info.rarity||'Minyon');", "set('[data-afp93=\"rarity\"]',afpRarityLabel(type));const tier=afpRarityVisual(type);if(tier)heroDetailOverlay.style.setProperty('--afp-tier-color',tier.color);else heroDetailOverlay.style.removeProperty('--afp-tier-color');")
 rep("platinum:'PLATİN · MİTİK'", "platinum:'PLATİN'")
 # Actual collection card and accessible label; Boss Cards remain separate, with their existing tier.
 rep("+'\" data-act=\"hero:'+t+'\" aria-pressed=\"'+(t===focus)+'\" aria-label=\"'+esc(info.name)+' · '+esc(info.rarity)+(u.un?", "+'\"'+afpRarityAttrs(t)+' data-act=\"hero:'+t+'\" aria-pressed=\"'+(t===focus)+'\" aria-label=\"'+esc(info.name)+' · '+esc(afpRarityLabel(t))+(u.un?")
 rep("'<span class=\"afp134-cost\">'+energyCost(t)+'</span>'+af291Trim(t)+", "'<span class=\"afp134-cost\">'+energyCost(t)+'</span>'+af291Trim(t)+afpRarityMark(t)+")
 rep("(heroName(type)+' '+(info.rarity||'')+' '+(HERO_ROLES[type]||''))", "(heroName(type)+' '+(info.rarity||'')+' '+afpRarityLabel(type)+' '+(HERO_ROLES[type]||''))")
 rep("(info.name+' '+info.rarity+' '+(HERO_ROLES[t]||''))", "(info.name+' '+info.rarity+' '+afpRarityLabel(t)+' '+(HERO_ROLES[t]||''))")
 # Legacy AF39 decoration used display titles, which no longer equal names. Use stable ID.
 rep("const deck=(B()&&B().deck())||[];const byName={};deck.forEach(d=>byName[d.name]=d);\n slots.forEach(el=>{const t=(el.getAttribute('title')||'').replace(/ kartı\\..*$/,'');const d=byName[t];", "const deck=(B()&&B().deck())||[];const byId={};deck.forEach(d=>byId[d.t]=d);\n slots.forEach(el=>{const d=byId[el.dataset.deckType];")
 rep("const RC=r=>/Platin/.test(r)?'p':", "const RC=r=>/Platin|Mitik|Mythic/i.test(r)?'p':")
 rep("p:'#dfe8f6'};\nconst MODE=", "p:'#62f2e2'};\nconst MODE=")
 rep(".af39-r-p{--rc:#dfe8f6}", ".af39-r-p{--rc:#62f2e2}")
 # Preserve rarity border on selection, with a separate neutral dashed focus/target outline.
 rep(".afp134-card.is-focus{border:2px solid #ffd27a!important;box-shadow:0 0 0 1px rgba(0,0,0,.6),0 0 14px rgba(255,190,90,.5),inset 0 0 0 1px rgba(255,236,190,.35)!important;}", ".afp134-card.is-focus{outline:2px dashed #f1f5f9!important;outline-offset:1px!important;box-shadow:0 0 0 1px rgba(0,0,0,.6)!important;}")
 rep("{box-shadow:0 0 0 2px #fff3c4,0 0 18px rgba(255,210,110,.75)!important;transform:translateY(-3px)}", "{outline:2px dashed #f1f5f9!important;outline-offset:1px!important;box-shadow:0 0 0 1px rgba(0,0,0,.6)!important;transform:translateY(-3px)}")
 css='''<style id="afp-v317-rarity-visual">
#battlePrepOverlay .afp-rarity-mark,#af4Screen .afp-rarity-mark,.af334136DragGhost .afp-rarity-mark{position:absolute!important;top:2px!important;left:50%!important;right:auto!important;bottom:auto!important;transform:translateX(-50%)!important;display:grid!important;place-items:center!important;width:12px!important;height:12px!important;min-width:0!important;min-height:0!important;box-sizing:border-box!important;padding:0!important;margin:0!important;background:#101827!important;border:1px solid var(--afp-tier-color,#c3cedd)!important;border-radius:3px!important;color:var(--afp-tier-color,#c3cedd)!important;font:700 9px/1 sans-serif!important;z-index:6!important;pointer-events:none!important;box-shadow:none!important;text-shadow:none!important;opacity:1!important;}
#battlePrepOverlay .hmdDeckSlot.af334136DropTarget{outline:2px dashed #f1f5f9!important;outline-offset:1px!important;}
#hmdHeroDetailOverlay.afp93-detail .afp93-rarity{color:var(--afp-tier-color,#92c7ff)!important;}
</style>
'''
 rep('</body>',css+'</body>')
 rev=s
 for a,b,n in reversed(changes):
  assert rev.count(b)==n,(b[:100],rev.count(b),n)
  rev=rev.replace(b,a,n)
 assert rev.encode()==raw
 return s.encode()
if __name__=='__main__':
 src,dst=map(Path,sys.argv[1:]);assert not dst.exists();out=apply(src.read_bytes());dst.write_bytes(out);print(hashlib.sha256(out).hexdigest())
