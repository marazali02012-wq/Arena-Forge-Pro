from pathlib import Path
import hashlib,sys
i,o=map(Path,sys.argv[1:3]);s=i.read_bytes()
assert hashlib.sha256(s).hexdigest()=='13720822fc119bd40852baaa18f3b3152de312d83dbc67b34c89539cfd38e3a3'
def fn(a):return "function af317QuietMinion(u){return !!(u&&!u.isCommander&&!u.isBoss&&!u._af205Boss&&u.enemyType!=='boss');}\n"+a
k="function af327Text(u,txt,color){"
a="  if(isHeroUnit&&(!af382HudDense||u.isCommander||u.isBoss)&&(u.showLabelUntil||0)>elapsed){"
b="    if(!alwaysHud&&Number.isFinite(badgeCost)&&badgeCost>0){"
d="AF285_VFX.label=function(f,p){\n  const def=AF285_DEFS[f.card];if(!def)return;"
e="ctx.globalAlpha=a;af285Text(pos.x,pos.y-pos.px*1.05-p*6,'KESİLDİ','#d7dbe6',size);"
changes=[
(k,fn(k)+"\n  if(af317QuietMinion(u))return;"),
(a,a.replace('if(isHeroUnit','if(!af317QuietMinion(u)&&isHeroUnit')),
(b,b.replace('if(!alwaysHud','if(!af317QuietMinion(u)&&!alwaysHud')),
(d,d.replace('if(!def)return;','if(!def||!af291BossCard(f.card))return;')),
(e,e.replace("af285Text(","if(af291BossCard(f.card))af285Text(")),
("if(dealt>0)addCombatText(x,y-20,'-'+dealt,ally?'#ffe08b':'#ffaaa0');","if(dealt>0&&!af317QuietMinion(target))addCombatText(x,y-20,'-'+dealt,ally?'#ffe08b':'#ffaaa0');"),
("addCombatText(x,y-34,matchup>1?'AVANTAJ!':'DİRENÇ',matchup>1?'#ffe39a':'#b7c9d8');","if(!af317QuietMinion(target))addCombatText(x,y-34,matchup>1?'AVANTAJ!':'DİRENÇ',matchup>1?'#ffe39a':'#b7c9d8');"),
("ctx.fillText('+',v.x,v.y-v.top-post*24);","if(!af317QuietMinion(fr))ctx.fillText('+',v.x,v.y-v.top-post*24);")]
x=s
for a,b in changes:
 assert x.count(a.encode())==1,a
 x=x.replace(a.encode(),b.encode(),1)
z=x
for a,b in reversed(changes):
 assert z.count(b.encode())==1,b
 z=z.replace(b.encode(),a.encode(),1)
assert z==s
o.write_bytes(x)
print(hashlib.sha256(x).hexdigest())
