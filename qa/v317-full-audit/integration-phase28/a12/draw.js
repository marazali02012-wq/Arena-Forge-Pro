const afA12Atlas=__ATLAS__,afA12Boxes=__BOXES__;
let afA12Image;
function afA12Preload(){if(!afA12Image){afA12Image=new Image();afA12Image.decoding='async';afA12Image.src=afA12Atlas;}}
function afA12Draw(u,ctx,st,now,x,y,px,facing,alpha,moving,wind,recovery){
 afA12Preload();if(!ready(afA12Image)||u.hp<=0||u._afBattleGhost||u.isBoss||u._af205Boss)return null;
 const p=window.__AF285Pose?.(u),phase=p?u._af285S:0,progress=phase?Math.max(0,Math.min(1,(now-u._af285A)/Math.max(.01,u._af285B-u._af285A))):0;
 const launch=now-(u._afA12ContactAt??-Infinity),hurt=now-st.hurtAt;
 let key='idle',frame=Math.floor(Math.max(0,now+(u.phase||0)*.21)*6)%4;
 const receipt=!!(u._af285C&&u._afA12Cast===u._af285C);
 if(phase){key='special';frame=phase===1?(progress<.5?12:13):phase===2?(receipt?14:13):(receipt&&progress<.55?14:15);}
 else if(launch>=0&&launch<recovery){key='normal';frame=launch<recovery*.45?10:11;}
 else if(wind&&(u.stunUntil||0)<=now){key='normal';frame=(now-u._af290WindAt)/Math.max(.01,u._af290WindEnd-u._af290WindAt)<.35?8:9;}
 else if(hurt>=0&&hurt<.24){key='hurt';frame=16+Math.min(3,Math.floor(hurt/.06));}
 else if(moving){key='walk';frame=4+Math.max(0,Math.min(3,Math.floor(st.walk*4)));}
 const box=afA12Boxes[frame],g=geometry[u.heroType],lift=0;
 const scale=px*(g.idle[0][1]-g.idle[0][0])/g.height/(340-afA12Boxes[0][1]);
 ctx.save();ctx.globalAlpha*=alpha;ctx.translate(x,y-lift);ctx.scale(-facing,1);
 ctx.drawImage(afA12Image,frame%4*384,Math.floor(frame/4)*384,384,384,-190*scale,-340*scale,384*scale,384*scale);ctx.restore();
 const muzzleX=x+facing*g.idle[0][2]*px/g.height,muzzleY=y-lift+(g.idle[0][3]-g.idle[0][1])*px/g.height;
 window.__A12Audit?.set(u,{key,frame,phase,receipt,progress,facing,lift,muzzleX,muzzleY,x,y,px});
 return {state:key,frame,top:lift+(340-box[1])*scale,muzzleX,muzzleY};
}
