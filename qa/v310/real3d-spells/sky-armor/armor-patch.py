import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('src',type=Path);p.add_argument('dst',type=Path);p.add_argument('--reverse',action='store_true')
a=p.parse_args()
src=a.src.read_bytes()
before='a4985db33092debbde92a8157953b247d39ec4fc2c93da6d1225f92f899e203b'
after='6b38874dc72977878fbeb80d6cafcadb951d527f15785fe953a23c14f187bd5c'
digest=lambda x:hashlib.sha256(x).hexdigest()
assert digest(src)==(after if a.reverse else before),digest(src)
s=src.decode()
def edit(x,y):
 global s
 if a.reverse:x,y=y,x
 assert s.count(x)==1,(x[:140],s.count(x))
 s=s.replace(x,y,1)
marker='// Only Canvas primitives actually hidden'
edit(marker,Path(__file__).with_name('armor3d.js').read_text()+'\n'+marker)
edit('function af327Shield(u,a,dur){if(!u||u.hp<=0)return;u.absorb=Math.max(u.absorb&&u.absorbUntil>elapsed?u.absorb:0,a);u.absorbUntil=Math.max(u.absorbUntil||0,elapsed+dur);}',
     'function af327Shield(u,a,dur,gokArmor=false){if(!u||u.hp<=0)return;const until=u.absorbUntil||0,before=u.absorb&&until>elapsed?u.absorb:0;u.absorb=Math.max(before,a);u.absorbUntil=Math.max(until,elapsed+dur);if(gokArmor||afV310ArmorReceipts.has(u))afV310ArmorReceipt(u,a,dur,gokArmor,before,until);}')
edit("af327Shield(f,o.a*sm,o.dur);","af327Shield(f,o.a*sm,o.dur,sp.id==='va_wind');")
edit('function afV310RealSpellsBegin(){afV310ChainFrame++','function afV310RealSpellsBegin(){afV310ArmorDraws=0;afV310ChainFrame++')
x="if((u.absorb||0)>0&&(u.absorbUntil||0)>now)af327Ring(cx,mid,v.px*.42,v.top*.62,'#8fe3ff',.55+.2*Math.sin(now*5+u.x*9),2);"
edit(x,"""if((u.absorb||0)>0&&(u.absorbUntil||0)>now){
   const ring=()=>af327Ring(cx,mid,v.px*.42,v.top*.62,'#8fe3ff',.55+.2*Math.sin(now*5+u.x*9),2);
   if(afV310ArmorDraw(u,v,now))afV310RealHold(ring);else ring();
  }else if(afV310ArmorReceipts.has(u)){afV310ArmorLive(u,now);}""")
edit('if(vKind<0.0){\n   float metal=', 'if(vKind<0.0&&vKind>-6.0){\n   float metal=')
x='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
edit(x,"""  if(vKind<-6.0){
   float edge=smoothstep(7.47,7.74,-vKind),gold=smoothstep(8.04,8.29,-vKind);
   vec3 azure=mix(vec3(.05,.41,.85),vec3(.64,.96,1.),.25+.50*key+.18*rim+.07*spec);
   vec3 pearl=mix(vec3(.27,.74,1.),vec3(.94,1.,1.),.37+.44*key+.19*spec);
   vec3 brass=mix(vec3(.62,.34,.091),vec3(1.,.90,.48),.54+.34*key+.12*spec);
   base=mix(mix(azure,pearl,edge),brass,gold*(1.-smoothstep(8.49,8.66,-vKind)));
   a=mix(.51+.23*key,.85+.15*spec,edge);
  }
"""+x)
out=s.encode()
if a.reverse or after!='AFTER_HASH':assert digest(out)==(before if a.reverse else after),digest(out)
a.dst.write_bytes(out);print(digest(out))
