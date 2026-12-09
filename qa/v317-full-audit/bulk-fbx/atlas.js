// Original V310 offline atlases. These are normal and selected confirmed visual phases only.
const afBulkAtlases=__ATLAS_DATA__,afBulkAtlasImages=new Map();
function afBulkAtlasGet(id){
 const d=afBulkAtlases[id];if(!d)return null;
 if(!afBulkAtlasImages.has(id)){
   const im=new Image();im.decoding='async';im.src=d.src;afBulkAtlasImages.set(id,im);
 }
 return afBulkAtlasImages.get(id);
}
function afBulkDrawAtlas(u,now,age,recover,wind){
 const d=afBulkAtlases[u.heroType];
 if(!d||u._afBattleGhost||!(u.hp>0)||u.stunUntil>now||u._af264Stealth>now||u.isBoss||u._af205Boss)return null;
 const phase=u._af285S|0,step=(n,t)=>Math.max(0,Math.min(n-1,Math.floor(n*t)));
 let frame=-1;
 if(phase>=1&&phase<=3){
   const range=d.phases[phase-1],a=u._af285A,b=u._af285B;
   if(!range||!Number.isFinite(a)||!(b>a)||now>b+.03)return null;
   if(d.m===5&&phase===3&&!(u._af290RearUntil>now))return null;
   if(d.m===7&&u._af285TunnelUntil>now)return null;
   if(d.m===8&&u._af285AirUntil>now)return null;
   frame=range[0]+step(range[1],(now-a)/(b-a));
 }else if(wind)frame=step(d.normal[0],(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt));
 else if(age>=0&&age<recover)frame=d.normal[0]+step(d.normal[1],age/recover);
 if(frame<0)return null;
 const img=afBulkAtlasGet(u.heroType);
 if(!ready(img)||img.naturalWidth!==d.cell*8||img.naturalHeight<(Math.floor(frame/8)+1)*d.cell)return null;
 return {img,frame,cell:d.cell,anchor:d.anchor};
}
