// The visual receipt belongs to the native cast already present in the effect queue.
const afV310BoltReceipts=new WeakMap();
const afV310BoltAtlas=new Image();
afV310BoltAtlas.src=__BOLT_ATLAS__;
function afV310BoltRecord(ev,e,single){
 let r=afV310BoltReceipts.get(ev);
 if(!r){r={at:elapsed,points:[]};afV310BoltReceipts.set(ev,r);}
 if(r.points.length<8)r.points.push([e.lane,e.x,e.x>=single.x?1:-1]);
}
function afV310BoltDraw(ev,now){
 if(!afV310BoltAtlas.complete||afV310BoltAtlas.naturalWidth!==768||afV310BoltAtlas.naturalHeight!==80)return;
 const r=afV310BoltReceipts.get(ev);if(!r)return;
 const age=now-r.at;
 if(age<0||age>=.48)return;
 const frame=Math.min(7,Math.floor(age*8/.48));
 ctx.save();try{
  ctx.globalAlpha=.96*Math.min(1,(.48-age)/.20);
  for(const [lane,wx,dir] of r.points){
   const [x,y]=af327Pt(lane,wx);
   const w=Math.max(28,Math.min(49,(af320PxFor('hero',lane,1)||39)*.89)),h=w*80/96;
   ctx.drawImage(afV310BoltAtlas,frame*96,0,96,80,x-w*.5+dir*w*.06,y-h*.57,w,h);
  }
 }finally{ctx.restore();}
}
