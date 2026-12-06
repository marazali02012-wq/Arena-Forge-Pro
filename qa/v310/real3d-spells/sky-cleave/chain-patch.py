from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:3])
data=src.read_bytes()
js=Path(__file__).with_name('chain3d.js').read_text().strip()
mark='// Only Canvas primitives actually hidden by a successful mesh get a rollback callback.'
v='  float kind=aKind;'
f='  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));'
hammer='  if(o.back)side.events.push({sub:()=>pass(o.back),t1:ev.t1+.6,done:0});return true;}'
atlas="lift:px*.48,flip:ev.side.team==='ally'});"
pre='   const drewTravel=!hammer&&AFX.travel(f,tp);\n   f._afxTravelDrawn=hammer||drewTravel||realMeteor;'
queue="    if(hammer)afV310RealHold(()=>{"
originalBox="else if(k==='wave'||k==='quake'||k==='push'||k==='shock'||k==='smoke'){const me=!ev.side||ev.side.team==='ally',x0=k==='push'?(me?0:1):ev.sx,x1=k==='push'?(me?.25:.75):(me?.9:.1),[lx,ly]=af327Pt(ev.lane,x0+tp*(x1-x0));const original=()=>{ctx.save();ctx.globalAlpha=.55;const g=ctx.createLinearGradient(me?lx-px:lx+px,0,me?lx+px*.4:lx-px*.4,0);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,col);ctx.fillStyle=g;ctx.fillRect(lx-px,ly-px*.9,px*1.4,px*1.0);ctx.restore();};if(surge)afV310RealHold(original);else original();}"
box=originalBox[originalBox.index('const me='):originalBox.index('if(surge)')]
changes=[
(' uniform vec2 uSoul;',' uniform vec2 uSoul;\n uniform vec2 uChain;'),
(v,'''  if(aKind<0.0){
   mat2 xz=mat2(uChain.x,uChain.y,-uChain.y,uChain.x);
   vec2 plane=xz*vec2(p.x*uDir,p.z);
   p.x=plane.x*uDir;p.z=plane.y;
   vec2 face=xz*vec2(vNormal.x*uDir,vNormal.z);
   vNormal=normalize(vec3(face.x*uDir,vNormal.y,face.y));
  }
'''+v),
(' uniform float uOpacity;',' uniform float uOpacity;\n uniform float uChainHue;'),
(f,'''  if(vKind<0.0){
   float metal=clamp(-vKind,1.0,3.9);
   vec3 silver=mix(vec3(.21,.28,.43),vec3(.96,.985,1.0),key*.65+rim*.17+spec*.18);
   vec3 copper=mix(vec3(.22,.11,.18),vec3(.99,.66,.31),key*.67+spec*.33);
   vec3 crystal=mix(vec3(.14,.56,1.),vec3(.91,.99,1.),key*.38+.42+rim*.17);
   crystal=mix(crystal,mix(vec3(.65,.25,.98),vec3(.995,.87,1.),key*.35+.37+rim*.23),uChainHue*.81);
   base=mix(silver,copper,smoothstep(1.61,2.42,metal));
   base=mix(base,crystal,smoothstep(2.82,3.29,metal));a=.98;
   if(vKind<-4.0){
    float core=smoothstep(4.19,5.03,-vKind);
    vec3 cyan=mix(vec3(.20,.63,1.),vec3(.96,.99,1.),.19+core*.72+rim*.09);
    vec3 violet=mix(vec3(.68,.27,1.),vec3(.99,.89,1.),.20+core*.71+.09*rim);
    base=mix(cyan,violet,uChainHue);
    a=(.55+core*.43)*(1.-smoothstep(1.02,2.53,-vLocal.x));
   }
  }
'''+f),
("'Dir','Opacity','Soul'","'Dir','Opacity','Soul','Chain','ChainHue'"),
(mark,js+"\n\n"+mark),
('function afV310RealSpellsBegin(){','function afV310RealSpellsBegin(){afV310ChainFrame++;afV310ChainCount=0;afV310ChainCommitted=false;'),
(' afV310SoulCommitted=committed;',' afV310SoulCommitted=committed;afV310ChainCommitted=committed;'),
(hammer,"  if(o.back){const end=ev.t1+.6;side.events.push({sub:()=>pass(o.back),t1:end,done:0});if(ev.sp?.id==='va_chain')afV310ChainRecord(ev,elapsed,end);}return true;}"),
(atlas,"lift:px*.48,flip:ev.side.team==='ally',chainOwner:ev});"),
('     if(age>=1)return false;\n     const first=e.first', '     if(age>=1)return false;\n     if(e.chainOwner&&afV310ChainVisible(e.chainOwner,true))return true;\n     const first=e.first'),
(pre,'   const chain=afV310ChainOutbound(f,now);\n   const drewTravel=!hammer&&!chain&&AFX.travel(f,tp);\n   f._afxTravelDrawn=hammer||chain||drewTravel||realMeteor;'),
(queue,"    if(chain)afV310RealHold(()=>{if(!AFX.travel(f,tp)){"+box+"original();}});\n"+queue),
('afV310SoulLayers();af327DrawFx();','afV310SoulLayers();afV310ChainLayer();af327DrawFx();'),
]
# Suppression is added only after inspecting the exact current AFX travel/rollback path.
if '--reverse' in sys.argv[3:]:changes=[(y,x) for x,y in reversed(changes)]
for x,y in changes:
 x,y=x.encode(),y.encode()
 if data.count(x)!=1:raise ValueError((x[:180],data.count(x)))
 data=data.replace(x,y)
out.write_bytes(data)
