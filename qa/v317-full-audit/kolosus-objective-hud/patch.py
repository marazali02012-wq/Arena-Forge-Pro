import hashlib,sys
from pathlib import Path
BASE='394c5a148f8d7cd86789ad94051a8341f3fdd47c1e47212079c1a1ff51de7f6e'
PATCHES=[
('''<span>RAKİP PORTALI · CAN <b id="wave">100%</b></span>''','''<span><span id="afpObjectiveCaption">RAKİP PORTALI · CAN </span><b id="wave">100%</b></span>'''),
("$('wave').textContent=Math.max(0,Math.min(100,Math.round(enemySharedHP/Math.max(1,TOWER_MAX_HP)*100)))+'%';", """{const c=window.__AFPOnlineContext,s=window.__AFPColossusState,cap=$('afpObjectiveCaption'),col=!!(playing&&gameMode==='duel'&&c&&c.active&&c.modeId==='colossus'&&s);if(cap){const label=col?'KOLOSUS · KONTROL ':'RAKİP PORTALI · CAN ';if(cap.textContent!==label)cap.textContent=label;}$('wave').textContent=col?Math.round(s.score.ally)+' : '+Math.round(s.score.enemy)+' / 100':Math.max(0,Math.min(100,Math.round(enemySharedHP/Math.max(1,TOWER_MAX_HP)*100)))+'%';}"""),
("ctx.beginPath();ctx.arc(x,y,Math.max(16,H*.038),0,Math.PI*2);ctx.fill();ctx.stroke();/* B04: reuse the existing Kolosus atlas without creating a combat unit. */", "ctx.beginPath();ctx.ellipse(x,y,Math.max(16,H*.038),Math.max(4,H*.013),0,0,Math.PI*2);ctx.fill();ctx.stroke();/* B04: reuse the existing Kolosus atlas without creating a combat unit. */")]
def apply(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 out=raw
 for a,b in PATCHES:
  a,b=a.encode(),b.encode();assert out.count(a)==1;out=out.replace(a,b,1)
 rev=out
 for a,b in reversed(PATCHES):
  a,b=a.encode(),b.encode();assert rev.count(b)==1;rev=rev.replace(b,a,1)
 assert rev==raw
 return out
if __name__=='__main__':
 src,dst=map(Path,sys.argv[1:]);assert not dst.exists();out=apply(src.read_bytes());dst.write_bytes(out);print(hashlib.sha256(out).hexdigest())
