from pathlib import Path
import sys,hashlib
src,out=map(Path,sys.argv[1:])
a=src.read_bytes()
assert hashlib.sha256(a).hexdigest()=='d93bc45a35d05f3785d9d2450fa7a459cb93ae616edce052f7460b402f1e37c3'
code="""// Only tuck the redundant ranked-Ar​ena caption when its bounds cover an upper-lane giant.
let af317ModeCoverAt=0,af317ModeCoverStrip=null;
function af317ModeCaptionCover(order){
  const online=window.__AFPOnlineContext;
  if(!playing||gameMode!=='duel'||online?.modeId!=='arena'||!online.active)return;
  const now=performance.now();
  if(now<af317ModeCoverAt)return;
  af317ModeCoverAt=now+80;
  const strip=$('battleProStrip'),pill=$('battleProMode');
  if(!strip||!pill)return;
  af317ModeCoverStrip=strip;
  const activeText=pill.textContent==='⚔ KUPA SAVAŞI · ÇEVRİM İÇİ';
  let covered=false;
  if(activeText&&!strip.classList.contains('notice-active')){
    const giants=order.filter(u=>u.lane===0&&af316DepthOrdinary(u)&&u._vis?.px>=H*.18);
    if(giants.length){
      const cr=canvas.getBoundingClientRect(),r=pill.getBoundingClientRect();
      if(cr.width>0&&cr.height>0&&r.width>0&&r.height>0){
        const l=(r.left-cr.left)*W/cr.width,rr=(r.right-cr.left)*W/cr.width;
        const t=(r.top-cr.top)*H/cr.height,b=(r.bottom-cr.top)*H/cr.height;
        covered=giants.some(({_vis:v})=>{const top=Math.min(v.top,v.y-v.px*.9);return v.x+v.px*.25>l&&v.x-v.px*.25<rr&&top<b&&top+v.px*.48>t;});
      }
    }
  }
  if(strip.classList.contains('af317-mode-covered')!==covered)strip.classList.toggle('af317-mode-covered',covered);
}
""".replace('\u200b','')
edit=[
("function af320PrepareHudOffsets(order){",code+"function af320PrepareHudOffsets(order){\n  af317ModeCaptionCover(order);"),
("  if(playing)return; // v3.60.216 motor repair: one active battle only.","  if(playing)return; // v3.60.216 motor repair: one active battle only.\n  af317ModeCoverAt=0;if(af317ModeCoverStrip)af317ModeCoverStrip.classList.remove('af317-mode-covered');"),
("/* --- event/notice strip under the timer --- */","/* --- event/notice strip under the timer --- */\n#hud.battle-live #battleProStrip.af317-mode-covered:not(.notice-active)>#battleProMode{opacity:0}")
]
b=a
for old,new in edit:
 old,new=old.encode(),new.encode()
 assert b.count(old)==1,old
 b=b.replace(old,new,1)
r=b
for old,new in reversed(edit):
 assert r.count(new.encode())==1
 r=r.replace(new.encode(),old.encode(),1)
assert r==a
out.write_bytes(b)
print(hashlib.sha256(b).hexdigest())
