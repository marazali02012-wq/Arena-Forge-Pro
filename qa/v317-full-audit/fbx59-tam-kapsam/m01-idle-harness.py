from pathlib import Path
import sys
root,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
s=(root/'fixture.js').read_text();v=(root/'verify.py').read_text()
def rep(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
s=rep(s,"const id='afn_gece_yirticisi';","const id='af37_kilicli_asker';")
s=rep(s,"const u=spawn(id,team,lane,.5-dir*.10,701)","const u=spawn(id,team,lane,.5-dir*.12,701)")
s=rep(s,"units=[u,v,w];const rows=[],frames=[];","u.speed=0;units=[u];const rows=[],frames=[];")
s=rep(s,"for(let i=1;i<=240;i++){","for(let i=1;i<=110;i++){")
s=rep(s,"p:[allySharedHP,enemySharedHP],e:window.__afLastDrawError||null","p:[allySharedHP,enemySharedHP],m01:u._af321?.K?.name??null,feet:u._af321?.P?.ft?.map(a=>a.slice())??null,idle:!!u._af321?.afM01IdleFBX,ch:u._af321?.P?.ch??null,hd:u._af321?.P?.hd??null,fbx:!!u._af321?.afM01WalkFBX,e:window.__afLastDrawError||null")
v=rep(v,"assert case['firstHit'], (width,team,lane,'no real attack')","assert not case['firstHit'] and not case['firstHurt'], (width,team,lane,'unexpected battle action')")
v=rep(v,"assert case['rows'][0]['unit'][0]!=case['rows'][-1]['unit'][0]", "assert case['rows'][0]['unit'][0]==case['rows'][-1]['unit'][0]")
(out/'fixture.js').write_text(s);(out/'verify.py').write_text(v)
