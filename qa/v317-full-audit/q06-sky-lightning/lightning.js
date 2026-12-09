// Sky Storm Dragon only. Read-only snapshot of a visible target that really lost HP.
const af317LightningMarks=new WeakMap();
let af317LightningUntil=-Infinity;
function af317LightningOn(b){return gameMode==='sky'&&b?._afpBossArtKey==='boss.storm_dragon';}
function af317LightningMark(b,u,dealt){
 if(!(dealt>0)||!af317LightningOn(b)||af264Hidden(u)||af264Buried(u)||afp179IsBuried(u)||u._afp177CaptiveBy)return;
 let s=af317LightningMarks.get(b);
 if(!s||s.t!==elapsed){s={t:elapsed,marks:[]};af317LightningMarks.set(b,s);}
 if(s.marks.length<4)s.marks.push([u.x,u.lane,af320BodyPx(af320Resolve(u),u.lane)]);
 af317LightningUntil=elapsed+.36;
}
function af317LightningDraw(){
 if(gameMode!=='sky'||!playing||elapsed>af317LightningUntil)return;
 const frames=[2,3,4,5,6,9,10,11];
 for(const b of units){
  const s=af317LightningMarks.get(b);if(!s)continue;
  const t=(elapsed-s.t)/.36;if(t<0||t>=1)continue;
  const f=frames[Math.min(frames.length-1,Math.floor(t*frames.length))],alpha=.85*Math.min(1,(1-t)*4);
  for(const [wx,lane,px] of s.marks){
   const x=laneX(wx),y=laneY(lane,x);
   af285FxFrame('fx_storm_bind',f,x,y,Math.min(H*.17,Math.max(H*.09,px*1.36)),alpha,false);
  }
 }
}
