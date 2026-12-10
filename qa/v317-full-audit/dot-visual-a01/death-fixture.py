"""Create a lethal controlled scenario, without altering production game code."""
from pathlib import Path
import sys
f,out=map(Path,sys.argv[1:])
s=f.read_text()
def change(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
change("const id='afn_gece_yirticisi';","""const id='afn_gece_yirticisi';
 let graveDraws=[];
 const originalGrave=af311DrawGrave;
 af311DrawGrave=function(f,x,y,a){
   if(f.graveId===id)graveDraws.push([f.team,f.lane,x,y,a]);
   return originalGrave.call(this,f,x,y,a);
 };""")
change("v.speed=w.speed=0;v.mass=w.mass=.65;","v.speed=w.speed=0;v.mass=w.mass=.65;u.hp=u.maxHp=55;")
change("let firstHit=false,firstHurt=false,special=false;","let firstHit=false,firstHurt=false,special=false,deadTick=0;")
change("enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();","graveDraws=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();")
change("p:[allySharedHP,enemySharedHP],e:window.__afLastDrawError||null","p:[allySharedHP,enemySharedHP],alive:units.includes(u),graves:fallenUnits.filter(f=>f.graveId===id).map(f=>[f.team,f.lane,f.x,f.life]),painted:graveDraws,e:window.__afLastDrawError||null")
change("if(!firstHurt&&u.hp<3000){firstHurt=true;snap('hurt',i);}","""if(!firstHurt&&u.hp<55&&u.hp>0){firstHurt=true;snap('hurt',i);}
     if(!deadTick&&u.hp<=0){deadTick=i;snap('fall',i);}
     if(deadTick&&i===deadTick+7)snap('grave',i);""")
change("return {rows,frames,firstHit,firstHurt,special};","return {rows,frames,firstHit,firstHurt,special,deadTick};")
out.write_text(s)
