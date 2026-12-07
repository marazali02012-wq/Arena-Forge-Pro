"""Reuse the real Spear Master artwork; animate its 2D weapon hand separately."""
import hashlib
import sys
from pathlib import Path
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='7dbc46e624f2679d2625007485e4a3facb095cb3710f0915562257cdf1c6dae0'
def rep(a,b):
    global s
    a,b=a.encode(),b.encode();assert s.count(a)==1,a
    s=s.replace(a,b)
rep("'af37_agir_zirhli','af37_kizil_duellocu','af37_buz_sovalyesi','af37_golge_avcisi'","'af37_agir_zirhli','af37_kizil_duellocu','af37_buz_sovalyesi','af37_golge_avcisi','af37_dovus_ustasi_ii'")
rep("function draw2D(ctx,K,M,V,alpha,flash,outline,stride=0){", """// Calibrated on Mızrak Ustası's original 256px body atlas, not shared robot parts.
function afMizrakLayers(K){
  if(K.name!=='af37_dovus_ustasi_ii'||K.items.length||K.img.naturalWidth!==512)return null;
  if(K._afMizrakLayers)return K._afMizrakLayers;
  const canvas=()=>{const c=document.createElement('canvas');c.width=c.height=256;return c;};
  const upper=[[117,120],[127,115],[134,124],[139,138],[144,146],[138,153],[131,151],[125,143],[121,137]];
  // The forearm, closed grip and whole spear are one rigid piece; the shaft cannot bend with the shins.
  const hand=[[134,140],[146,144],[162,146],[172,139],[174,126],[178,108],[177,98],[182,88],[182,75],[191,51],[197,46],[203,49],[204,76],[199,102],[191,117],[183,139],[180,160],[176,174],[169,199],[160,218],[152,234],[145,234],[144,226],[153,205],[159,186],[164,163],[150,162],[137,158],[133,151]];
  const path=(g,poly)=>{g.beginPath();g.moveTo(...poly[0]);for(let i=1;i<poly.length;i++)g.lineTo(...poly[i]);g.closePath();};
  const copy=g=>g.drawImage(K.img,0,0,256,256,0,0,256,256);
  const layer=(poly,exclude)=>{const c=canvas(),g=c.getContext('2d');
    g.save();path(g,poly);g.clip();copy(g);g.restore();
    if(exclude){g.globalCompositeOperation='destination-out';path(g,exclude);g.fill();}return c;};
  const body=canvas(),g=body.getContext('2d');copy(g);g.globalCompositeOperation='destination-out';
  for(const p of [upper,hand]){path(g,p);g.fill();}
  return K._afMizrakLayers={body,upper:layer(upper,hand),hand:layer(hand)};
}
function draw2D(ctx,K,M,V,alpha,flash,outline,stride=0){""")
rep("  const t=T(CHEST);const tr=ctx.getTransform();","  const t=T(CHEST);const tr=ctx.getTransform();\n  const spear2D=afMizrakLayers(K),body=spear2D?spear2D.body:K.img;")
rep("ctx.drawImage(K.img,0,0,256,cut,0,0,256,cut);","ctx.drawImage(body,0,0,256,cut,0,0,256,cut);")
rep("ctx.drawImage(K.img,l,cut-1,w,257-cut,l,cut-1,w,257-cut);","ctx.drawImage(body,l,cut-1,w,257-cut,l,cut-1,w,257-cut);")
rep("  for(const it of K.items){const bt=T(WP[it.side]);","""  if(spear2D){
    const rad=b=>Math.atan2(M[b*6+1],M[b*6]);
    const a=clamp(wrap(rad(UA[1])-rad(CHEST))*.73,-.68,.68);
    const b=clamp(wrap(rad(FA[1])-rad(UA[1]))*.68,-.70,.70);
    ctx.save();ctx.transform(...t);ctx.translate(126,124);ctx.rotate(a);ctx.translate(-126,-124);
    ctx.drawImage(spear2D.upper,0,0);
    ctx.translate(139,146);ctx.rotate(b);ctx.translate(-139,-146);
    ctx.drawImage(spear2D.hand,0,0);ctx.restore();
  }
  for(const it of K.items){const bt=T(WP[it.side]);""")
Path(sys.argv[2]).write_bytes(s)
