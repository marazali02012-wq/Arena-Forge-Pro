"""Restore pre-Q04 opening visuals, no reward logic or current full-game rollback."""
import re,sys
from hashlib import sha256
from pathlib import Path
BASE='c5c6bc98499926379536bb054fef7d755637fdf150f8ad5eae96e6d9accafd49'
Q04='d525709f1b81bf022caed10437745b15259b2438'
Q04_DELUXE='331de27bfb35a91718d82c03404506246784f77c'
def digest(b):return sha256(b).hexdigest()
def require(v,msg):
 if not v:raise ValueError(msg)
def restore(raw):
 require(digest(raw)==BASE,'not exact current canonical')
 style=re.findall(rb'<style id="afp-chest-opening-css">[^<]*</style>\n',raw)
 require(len(style)==1 and b'@keyframes chestSeal' in style[0] and b'.afp-chest-paid' in style[0],'Q04 style not found')
 layer=re.findall(rb"  if\(paidChestType&&window\.AFQChestArt\)\{\n.*?(?=  backdrop\.appendChild\(panel\);document\.body\.appendChild\(backdrop\);)",raw,re.S)
 require(len(layer)==1 and len(layer[0])<2500 and b'baseImage.replaceWith(layers)' in layer[0] and b'rewardColumn' in layer[0],'Q04 visual block not found')
 edits=[
  (style[0]+b'<style id="afp-deck-rank-pass-css">',b'<style id="afp-deck-rank-pass-css">'),
  (b'function showRewardReveal(title, heroTypes, rewardText, paidChestType){',b'function showRewardReveal(title, heroTypes, rewardText){'),
  (layer[0]+b'  backdrop.appendChild(panel);document.body.appendChild(backdrop);',b'  backdrop.appendChild(panel);document.body.appendChild(backdrop);'),
  (b"  const stageBox=(panel.querySelector('.afp-chest-sequence')||stage).getBoundingClientRect();",b'  const stageBox=stage.getBoundingClientRect();'),
  (b"  showRewardReveal(cfg.name+' A\xc3\x87ILDI',rewardCards,'+'+cfg.credits+' kal\xc4\xb1c\xc4\xb1 kredi \xc2\xb7 '+received.join(' \xc2\xb7 '),chest.type);",b"  showRewardReveal(cfg.name+' A\xc3\x87ILDI',rewardCards,'+'+cfg.credits+' kal\xc4\xb1c\xc4\xb1 kredi \xc2\xb7 '+received.join(' \xc2\xb7 '));")
 ]
 def go(src,pairs):
  for a,b in pairs:
   require(src.count(a)==1,'anchor lost or ambiguous '+repr(a[:90]))
   src=src.replace(a,b,1)
  return src
 out=go(raw,edits)
 require(go(out,[(n,o) for o,n in reversed(edits)])==raw,'exact reverse failed')
 require(b'afp-chest-sequence' not in out and b'afp-chest-shaft' not in out and b'afq-opening' in out,'not exclusively restoring older reveal')
 def tx(s):
  x=s.index(b'function afOpenBattleChest(index){'); y=s.index(b'  showRewardReveal(cfg.name',x)
  return s[x:y]
 require(tx(raw)==tx(out),'transaction, save guards or old toast cleanup changed')
 a=out.index(b'function showRewardReveal('); b=out.index(b'function afOpenBattleChest(',a)
 require(digest(out[a:b])=='9e9476c97e14171c75815eae95ec84bc601323a479bd0e011ce525931e44e4cc','not the exact pre-Q04 historical reveal')
 require(digest(out)=='556fbd30d24e5ad427c405631aba9fd501e20313dc3f6789dc5d3d63104ed269','unexpected output')
 return out

def main():
 src,out=map(Path,sys.argv[1:])
 fixed=restore(src.read_bytes())
 with out.open('xb') as f:f.write(fixed)
 print(digest(fixed),len(fixed))
if __name__=='__main__':main()
