from pathlib import Path
import hashlib,sys
p=Path(__file__).parent
s0=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s0).hexdigest()=='86f3f2555d83e9714d3f3cb2b1d65293e8040dbe1d8b12b09b9adfe5ea8c3490'
s=s0.decode()
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:140])
 s=s.replace(a,b,1)
e("receipt.className='af317-road-receipt';","receipt.className='af317-road-receipt af317-reveal';\n  w.classList.add('af317-active-reveal');")
e("""  const detail=n.title+(credit>0?' · +'+fmt(credit)+' kredi':'')+(extra>1?' · '+fmt(extra)+' ödül alındı':'');
  receipt.innerHTML='<span class="af317-road-seal">'+icon('check')+'</span><span><strong>'+esc(title)+'</strong><small>'+esc(detail)+'</small></span>';""","""  const detail=[credit>0?'+'+fmt(credit)+' kredi':'',extra>1?fmt(extra)+' ödül alındı':''].filter(Boolean).join(' · ');
  receipt.innerHTML='<div class="af317-claim-stage">'+rdArt(n,true)+'<i class="af317-claim-sparks"></i></div><div class="af317-claim-copy"><small class="af317-claim-need">'+fmt(n.cups)+' KUPA ÖDÜLÜ</small><strong>'+esc(n.title)+'</strong><span class="af317-claim-state">'+icon('check')+esc(title)+'</span>'+(detail?'<small class="af317-claim-detail">'+esc(detail)+'</small>':'')+'</div>';""")
e("rdInfo.querySelector('.af317-road-receipt')?.remove();rdInfo.hidden=true;","rdInfo.querySelector('.af317-road-receipt')?.remove();rdInfo.classList.remove('af317-active-reveal');rdInfo.hidden=true;")
e("function rdOpenInfo(key){if(key.startsWith('g')){rdGatePreview(key);return;}const w=rdWin();w.dataset.key=key;","function rdOpenInfo(key){if(key.startsWith('g')){rdGatePreview(key);return;}const w=rdWin();w.querySelector('.af317-road-receipt')?.remove();w.classList.remove('af317-active-reveal');w.dataset.key=key;")
e("</body>",'<style id="af317-claim-scene">\n'+(p/'scene.css').read_text()+'\n</style></body>')
z=s.encode();Path(sys.argv[2]).write_bytes(z);print(hashlib.sha256(z).hexdigest())
