from pathlib import Path
import base64,hashlib,sys
src,dst=map(Path,sys.argv[1:]);old=src.read_bytes()
assert hashlib.sha256(old).hexdigest()=='8382ea9a4ff875cf8780bf50c8a7d802dc47c2a76989b1dc23666db64c105a70'
s=old.decode();f=Path(__file__).with_name('shield-impact.webp'); asset=f.read_bytes()
assert asset.startswith(b'RIFF') and asset[8:12]==b'WEBP' and len(asset)<20000
a='''AF285_VFX.sheetfx = function (f, p) {
  const L = AFP298_MAP[f.card]; const e = L && L[f.b | 0]; if (!e) return;
  const im = afp298Img(e.s); if (!im) return;'''
b='''// M02: silhouette-safe low contact image. The shared sheet, emitted event and its lifetime stay intact.
const afM02ImpactPlate=new Image();
afM02ImpactPlate.src='data:image/webp;base64,'''+base64.b64encode(asset).decode()+"""';
AF285_VFX.sheetfx = function (f, p) {
  const L = AFP298_MAP[f.card]; const e = L && L[f.b | 0]; if (!e) return;
  if(f.card==='af37_agir_zirhli'&&e.s===1&&(f.b|0)===0&&afM02ImpactPlate.complete&&afM02ImpactPlate.naturalWidth){
    const age=p*f.life,life=.42;if(age>=life)return;
    const at=af285At(f.lane,f.x0),dir=f.team==='ally'?1:-1,q=Math.max(0,age/life);
    const spread=1-Math.pow(1-q,2),w=at.px*(.65+.53*spread);
    const h=Math.min(at.px*.29,w*afM02ImpactPlate.naturalHeight/afM02ImpactPlate.naturalWidth);
    ctx.save();
    try{
      ctx.translate(at.x+dir*at.px*(.04+spread*.06),at.y+at.px*.025);
      ctx.scale(dir,1);
      ctx.globalAlpha=Math.min(1,.58+age*18)*Math.pow(1-q,1.12);
      ctx.drawImage(afM02ImpactPlate,-w*.48,-h,w,h);
    }finally{ctx.restore();}
    return;
  }
  const im = afp298Img(e.s); if (!im) return;"""
assert s.count(a)==1;s=s.replace(a,b,1);assert s.replace(b,a,1).encode()==old
dst.write_bytes(s.encode());print(hashlib.sha256(dst.read_bytes()).hexdigest(),len(asset))
