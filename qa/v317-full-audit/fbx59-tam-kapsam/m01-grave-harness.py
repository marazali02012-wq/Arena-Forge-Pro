from pathlib import Path
import subprocess,sys
root,out=map(Path,sys.argv[1:])
out.mkdir(exist_ok=True)
temp=out/'death.js'
subprocess.run([sys.executable,str(root/'death-fixture.py'),str(root/'fixture.js'),str(temp)],check=True)
s,v=temp.read_text(),(root/'verify.py').read_text()
def edit(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
s=edit(s,"const id='afn_gece_yirticisi';","const id='af37_kilicli_asker';")
s=edit(s,"v.speed=w.speed=0;v.mass=w.mass=.65;u.hp=u.maxHp=55;","u.speed=v.speed=w.speed=0;v.mass=w.mass=.65;u.hp=u.maxHp=55;")
s=edit(s,"painted:graveDraws,e:","painted:graveDraws,fh:!!u._af321?.afM01OwnHurtFBX&&units.includes(u),head:u._af321?.P?.hd??null,ch:u._af321?.P?.ch??null,e:")
v=edit(v,"assert case['rows'][0]['unit'][0]!=case['rows'][-1]['unit'][0], (width,team,lane,'no movement')","assert case['deadTick'], (width,team,lane,'not killed by the simulation')")
v=edit(v,"assert case['firstHit'], (width,team,lane,'no real attack')","assert case['firstHurt'], (width,team,lane,'no real nonlethal hit')")
(out/'fixture.js').write_text(s);(out/'verify.py').write_text(v)
