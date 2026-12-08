from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='9531d65b54d5ca547d8591506ea6f182a2ef22792c41a5dfcf6fe60c0370c86a'
s=src.decode()
def put(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
css=Path(__file__).with_name('chest.css').read_text()
put('<style id="afp-deck-rank-pass-css">','<style id="afp-chest-opening-css">'+css+'</style>\n<style id="afp-deck-rank-pass-css">')
put('function showRewardReveal(title, heroTypes, rewardText){','function showRewardReveal(title, heroTypes, rewardText, paidChestType){')
put('  backdrop.appendChild(panel);document.body.appendChild(backdrop);\n  // Each card starts', '''  if(paidChestType&&window.AFQChestArt){
    const sealed=window.AFQChestArt(paidChestType,false),opened=window.AFQChestArt(paidChestType,true);
    const icon=panel.querySelector('.chestRevealIcon'),baseImage=icon.querySelector('img');
    if(sealed&&opened&&sealed!==opened&&baseImage){
      panel.classList.add('afp-chest-paid');icon.classList.add('afp-chest-sequence');
      const layers=document.createElement('span');layers.className='afp-chest-layers';
      const glow=document.createElement('i');glow.className='afp-chest-glow';glow.setAttribute('aria-hidden','true');
      const closed=document.createElement('img');closed.src=sealed;closed.alt='';closed.className='afp-chest-sealed';
      const lid=document.createElement('img');lid.src=opened;lid.alt=baseImage.alt;lid.className='afp-chest-open';
      const ray=document.createElement('i');ray.className='afp-chest-shaft';ray.setAttribute('aria-hidden','true');
      layers.append(glow,closed,lid,ray);baseImage.replaceWith(layers);
    }
  }
  backdrop.appendChild(panel);document.body.appendChild(backdrop);
  // Each card starts''')
put("  const stageBox=stage.getBoundingClientRect();", "  const stageBox=(panel.querySelector('.afp-chest-sequence')||stage).getBoundingClientRect();")
put("  showRewardReveal(cfg.name+' AÇILDI',rewardCards,'+'+cfg.credits+' kalıcı kredi · '+received.join(' · '));","  showRewardReveal(cfg.name+' AÇILDI',rewardCards,'+'+cfg.credits+' kalıcı kredi · '+received.join(' · '),chest.type);")
put("  showRewardReveal(cfg.name+' AÇILDI',rewardCards,'+'+cfg.credits+' kalıcı kredi · '+received.join(' · '),chest.type);", "  const priorChestToast=$('hubToast');if(priorChestToast)priorChestToast.hidden=true;\n  showRewardReveal(cfg.name+' AÇILDI',rewardCards,'+'+cfg.credits+' kalıcı kredi · '+received.join(' · '),chest.type);")
o=s.encode()
Path(sys.argv[2]).write_bytes(o)
print(hashlib.sha256(o).hexdigest())
