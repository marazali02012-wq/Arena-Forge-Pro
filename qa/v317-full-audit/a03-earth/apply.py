"""Apply A03's visual state transitions to the exact shared Phase 27 HTML."""
import argparse
from hashlib import sha256
from pathlib import Path

BASE = '30124655affe6ff9f81e7338875607e980b59d7849b8352999ae0c5dbb6bd9f3'


def apply(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected shared Phase 27')
    ground = Path(__file__).with_name('ground.js').read_bytes()
    dust = Path(__file__).with_name('dust.js').read_bytes()
    start = source.index(b'AF285_VFX.tunnel_dirt=function(f,p){')
    end = source.index(b'AF285_DEFS.afn_toprak_yarici={', start)
    pairs = [
        (source[start:end], ground + b'\n'),
        (b"    af285Emit('tunnel_dirt',u,{x1:travel.to,life:this.cast});",
         b"""    const ground = af285Emit('tunnel_dirt',u,{x1:travel.to,life:this.cast});
    afA03Tunnels.set(ground,{unit:u,cast:c});"""),
        (b"    af285AreaHit(u,u.x,.094,.97,true,3,5);",
         b"    afA03Arrivals.add(c);\n    af285AreaHit(u,u.x,.094,.97,true,3,5);"),
        (b"""function af310EarthTravelCue(u,P){
  if(u.team!=='ally'||u._afBattleGhost||P.s!==AF285_CAST||(u._af285TunnelUntil||0)<=elapsed)return;""",
         b'function afA03Ground(lane,x,p,dir,entry=false){'),
        (b"""  const p=Math.max(0,Math.min(1,P.p)),frame=Math.min(7,Math.floor(p*8));
  const at=af285At(u.lane,u.x),dir=u.facingDir===-1?-1:1;""",
         b"""  const frame=Math.min(7,Math.floor(p*8));
  const at=af285At(lane,x);"""),
        (b'  const w=at.px*1.12,h=at.px*.85;',
         b'  const w=at.px*(entry?.80:1.12),h=at.px*.44;'),
        (b'   const [top, feet, front, muzzleY] = meta[state][frame];',
         b'''   const [top, foot, front, muzzleY] = meta[state][frame];
   // Correct the existing sheet's one-pixel sole metadata without resampling art.
   const feet=type==='afn_toprak_yarici'&&
     ((state==='walk'&&frame===5)||(state==='hurt'&&frame===2))?63:foot;'''),
        (b'    ctx.translate(at.x-dir*at.px*.14,at.y+2);',
         b'    ctx.translate(at.x,at.y+2);'),
        (b'    ctx.drawImage(image,(frame%4)*128,Math.floor(frame/4)*128,128,128,-w/2,-h*112/128,w,h);',
         dust),
        (b'    if(P&&u.heroType===AF310_EARTH)af310EarthTravelCue(u,P);\n',
         b'''    if(P?.s===AF285_WIND&&u.heroType===AF310_EARTH&&!u._afBattleGhost&&P.p>.48)
      afA03Ground(u.lane,u.x,(P.p-.48)*.75,af285Dir(u),true);
'''),
        (b'  if(af264Buried(u)){\n    const x=laneX(u.x)',
         b"""  if(af264Buried(u)){
    if(u.heroType==='afn_toprak_yarici'&&u._af285TunnelUntil>elapsed)return;
    const x=laneX(u.x)"""),
        (b'"normal":[9,15],"phases":[[24,6],null,null]',
         b'"normal":[9,15],"phases":[[24,6],null,[30,10]]'),
        (b'   if(d.m===7&&u._af285TunnelUntil>now)return null;',
         b'''   if(d.m===7&&(u._af285TunnelUntil>now||
      (phase===3&&!window.__AFPA03Arrived?.(u))))return null;'''),
        (b' return {img,frame,cell:d.cell,anchor:geom.base,referenceHeight:geom.height,box};',
         b''' const sink=d.m===7 && phase===1
   ? Math.max(0, Math.min(1, ((now-u._af285A)/(u._af285B-u._af285A)-.53)/.47))
   : 0;
 return {img,frame,cell:d.cell,anchor:geom.base,referenceHeight:geom.height,box,sink};'''),
        (b'     ctx.drawImage(img,(frame%8)*cell,Math.floor(frame/8)*cell,cell,cell,-cs*.5,feet*scale-anchor*candidateScale,cs,cs);',
         b'''     const dig=candidateAtlas.sink;
     const sy=feet*scale-anchor*candidateScale+dig*(anchor-candidateAtlas.box[1])*candidateScale;
     const visible=dig>0?Math.max(0,Math.min(cell,(feet*scale-sy)/candidateScale)):cell;
     if(visible>0)ctx.drawImage(img,(frame%8)*cell,Math.floor(frame/8)*cell,
       cell,visible,-cs*.5,sy,cs,visible*candidateScale);'''),
        (b"""   const hurtRecent = !u._afBattleGhost && now - st.hurtAt < (gentleHurt ? (type==='afn_gece_yirticisi' ? .16 : .047) : .15);""",
         b"""   const extendedHurt = type==='afn_gece_yirticisi'||type==='afn_toprak_yarici';
   const hurtRecent = !u._afBattleGhost && now - st.hurtAt < (gentleHurt ? (extendedHurt ? .16 : .047) : .15);"""),
        (b"frame = type==='afn_gece_yirticisi' && gentleHurt ?",
         b'frame = extendedHurt && gentleHurt ?'),
        (b"   let frame = Math.floor(Math.max(0, now + (u.phase || 0) * .21) * 6) % frames;",
         b"""   const idleTime = Math.max(0, now + (u.phase || 0) * .21);
   let frame = Math.floor(idleTime * 6) % frames;
   if(type==='afn_toprak_yarici'){
     const pose=Math.floor(idleTime*8)%14;
     frame=pose<8?pose:14-pose;
   }"""),
    ]
    for old, new in pairs:
        if source.count(old) != 1:
            raise ValueError(f'A03 anchor changed: {old[:78]!r}')
        source = source.replace(old, new, 1)
    muted = b'"jaw_hold", "tunnel_dirt", "hook_throw"'
    if source.count(muted) != 2:
        raise ValueError('A03 legacy effect mute list changed')
    return source.replace(muted, b'"jaw_hold", "hook_throw"')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    data = apply(args.base.read_bytes())
    with args.output.open('xb') as sink:
        sink.write(data)
    print(sha256(data).hexdigest())


if __name__ == '__main__':
    main()
