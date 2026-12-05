import sys,base64,hashlib
from pathlib import Path
p,q=map(Path,sys.argv[1:]);old=p.read_bytes();s=old.decode()
assert hashlib.sha256(old).hexdigest()=='424de49f08c926414ce093c711ff39ece242a0206fb310d007e9527860bb7b91'
a=Path(__file__).with_name('shield-ground.webp').read_bytes()
assert a[:4]==b'RIFF' and a[8:12]==b'WEBP' and len(a)<21500
anchor="""AF285_VFX.sheetfx = function (f, p) {
  const L = AFP298_MAP[f.card]; const e = L && L[f.b | 0]; if (!e) return;
  if(f.card==='af37_agir_zirhli'&&e.s===1&&(f.b|0)===0&&afM02ImpactPlate.complete&&afM02ImpactPlate.naturalWidth){"""
replace="""const afM02GroundSolid=new Image();
afM02GroundSolid.src='data:image/webp;base64,"""+base64.b64encode(a).decode()+"""';
AF285_VFX.sheetfx = function (f, p) {
  const L = AFP298_MAP[f.card]; const e = L && L[f.b | 0]; if (!e) return;
  if(f.card==='af37_agir_zirhli'&&e.s===1&&(f.b|0)===0&&afM02GroundSolid.complete
      &&afM02GroundSolid.naturalWidth===448&&afM02GroundSolid.naturalHeight===88){
    const age=p*f.life, span=.36;
    if(age<0||age>=span)return;
    const at=af285At(f.lane,f.x0),dir=f.team==='ally'?1:-1,q=age/span;
    const frame=Math.min(7,Math.floor(q*8)),w=at.px*(.88+.31*q),h=Math.min(at.px*.355,w*44/112);
    ctx.save();
    try{
      ctx.translate(at.x+dir*at.px*.03,at.y+at.px*.12);
      ctx.scale(dir,1);
      ctx.globalAlpha*=.95;
      ctx.drawImage(afM02GroundSolid,(frame%4)*112,(frame>>2)*44,112,44,-w*.39,-h*.80,w,h);
    }finally{ctx.restore();}
    return;
  }
  if(f.card==='af37_agir_zirhli'&&e.s===1&&(f.b|0)===0&&afM02ImpactPlate.complete&&afM02ImpactPlate.naturalWidth){"""
assert s.count(anchor)==1
s=s.replace(anchor,replace)
assert s.replace(replace,anchor,1).encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
