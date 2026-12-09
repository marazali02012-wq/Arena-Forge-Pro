const afBulkBodyExtras=__EXTRA_TABLE__;
function afBulkExtraSample(a,q,j){
 const p=Math.min(a.length-1,Math.max(0,q)),i=Math.floor(p),b=Math.min(a.length-1,i+1),t=p-i;
 const x=j==null?a[i]:a[i][j],y=j==null?a[b]:a[b][j];
 return x+(y-x)*t;
}
// Source playback only; do not synthesize a hit, block, counter or projectile.
function afBulkExtraPose(u,now,age,rec,wind,state,hurt){
 const d=afBulkBodyExtras[u.heroType];
 if(!d||u.hp<=0||u._afBattleGhost||u.isBoss||u._af205Boss||u.stunUntil>now||state!=='attack'||hurt)return null;
 const a=u._af285A,b=u._af285B,s=u._af285S|0,ability=s>=1&&s<=3&&Number.isFinite(a)&&b>a&&now>=a&&now<=b&&window.__AF285Pose?.(u);
 const k=d.k,n=d.id,p=ability?Math.min(1,Math.max(0,(now-a)/(b-a))):0;
 let q=null,keys=k;
 if(ability){
  if(n===22)q=s===1?13*p:s===2?13+7*p:20+17*p;
  else if(n===23){keys=k.Dodge_Forward;q=s===1?13*p:s===2?13+8*p:21+11*p;}
  else if(n===24){keys=k.slam;q=s===1?13*p:s===2?13+3*p:24+8*p;}
  else if(n===25){keys=k.forge;q=s===1?21*p:s===2?21+4*p:29+75*p;}
  else if(n===29){keys=k.root;q=s===1?34*p:s===2?34+23*p:65+25*p;}
  else if(n===37){if(s!==2)return null;q=21*p;}
  else if(n===38)q=s===1?17*p:s===2?17+14*p:31+10*p;
 }else{
  const spans=n===24?[k.normal,15,15,17]:n===25?[k.jab,13,15,22]:n===29?[k.strike,11,12,28]:null;
  if(!spans)return null;
  keys=spans[0];
  if(wind)q=spans[1]*Math.min(1,Math.max(0,(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt)));
  else if(age>=0&&age<rec&&rec>0)q=spans[2]+spans[3]*age/rec;
 }
 if(!Number.isFinite(q))return null;
 if(n>=37)return {x:Math.max(-.35,Math.min(.35,afBulkExtraSample(keys,q,null))),y:0,split:n===37?.57:.59};
 const x=afBulkExtraSample(keys,q,0)+(n===23?afBulkExtraSample(keys,q,2)*.17:0),y=afBulkExtraSample(keys,q,1);
 return {x:Math.max(-.34,Math.min(.34,(n===22?-1:1)*x)),y:Math.max(-.15,Math.min(.24,y)),split:0};
}
