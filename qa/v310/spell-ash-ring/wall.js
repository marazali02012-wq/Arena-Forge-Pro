/* Kül Çemberi: visual-only retained zone identity. Other spell zones stay on their existing renderer. */
const afV310WallZones=new WeakSet(), afV310WallAtlas=new Image();
afV310WallAtlas.src='data:image/webp;base64,@WALL_ATLAS@';
function afV310WallDraw(z,X,Y,rr,left){
 if(left<=0||!afV310WallZones.has(z)||afV310WallAtlas.naturalWidth!==1680||afV310WallAtlas.naturalHeight!==103)return false;
 const w=rr*2.18,h=w*103/210,age=Math.max(0,elapsed-z.t0);
 const f=LOW_POWER_DEVICE?2*(Math.floor(age*7)%4):Math.floor(age*14)%8;
 ctx.save();
 ctx.globalAlpha=Math.min(1,.88+left*.34);
 ctx.drawImage(afV310WallAtlas,f*210,0,210,103,X-w/2,Y-h*.605,w,h);
 ctx.restore();
 return true;
}
