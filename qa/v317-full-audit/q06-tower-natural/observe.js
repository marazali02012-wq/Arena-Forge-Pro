window.q06StartFloor=()=>{ profile.towerFloor=5; };
window.q06Tower=(()=>{
 const bosses=new Set(), start=new WeakMap(); let walk=false,pairs=0,shift=0,normalBoss=0,normalAlly=0,specialBoss=0,t=-1,lane=null,trace=[];
 const hit=af323ApplyHit,damage=af327DealDamage,orig=draw;
 af323ApplyHit=function(u,v,...args){const hp=v.hp,z=hit.call(this,u,v,...args);
  if(hp>v.hp){if(u.isBoss&&v.team==='ally')normalBoss++; if(v.isBoss&&u.team==='ally')normalAlly++;}return z;};
 af327DealDamage=function(v,...args){const hp=v.hp,z=damage.call(this,v,...args);
  if(hp>v.hp&&v.team==='ally'&&/^boss_/.test(args[1]?.kind||''))specialBoss++;return z;};
 draw=function(...args){const z=orig.apply(this,args);
  if(!playing||gameMode!=='tower'||elapsed===t)return z;t=elapsed;
  for(const b of units){if(!b.isBoss||b.hp<=0)continue;lane=b.lane;
   if(!bosses.has(b)){bosses.add(b);start.set(b,b.x);}
   if(Math.abs(b.x-start.get(b))>.025&&b._vis)walk=true;
   for(const u of units){if(u.team!=='ally'||!u._vis||u.hp<=0||u.lane!==b.lane||Math.abs(u.x-b.x)>=.09||!(u._afTgt===b||b._afTgt===u))continue;
    const d=typeof af317BossContact==='function'?(af317BossContactCache.get(u)?.t===elapsed?af317BossContactCache.get(u).dx:0):0;
    pairs++;shift=Math.max(shift,Math.abs(d));
    if(trace.length<1200)trace.push([+t.toFixed(3),u.heroType,+u.x.toFixed(4),+b.x.toFixed(4),+d.toFixed(2),u.hp,b.hp]);
   }
  }return z;
 };
 return {trace,state:()=>({spawn:bosses.size,walk,pairs,shift,normalBoss,normalAlly,specialBoss,lane})};
})();
