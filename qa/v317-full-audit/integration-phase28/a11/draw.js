const afA11Atlas=__ATLAS__,afA11Boxes=__BOXES__;
let afA11Image;
function afA11Preload(){if(!afA11Image){afA11Image=new Image();afA11Image.decoding='async';afA11Image.src=afA11Atlas;}}
function afA11Draw(u,ctx,st,now,x,y,px,facing,alpha,moving,wind,recovery){
 afA11Preload();if(!ready(afA11Image)||u.hp<=0||u._afBattleGhost||u.isBoss||u._af205Boss)return null;
 const p=window.__AF285Pose?.(u),phase=p?u._af285S:0,progress=phase?Math.max(0,Math.min(1,(now-u._af285A)/Math.max(.01,u._af285B-u._af285A))):0;
 const launch=Math.min(now-(u._afA11LaunchAt??-Infinity),now-(u._afA11ContactAt??-Infinity)),hurt=now-st.hurtAt;
 let key='idle',frame=Math.floor(Math.max(0,now+(u.phase||0)*.21)*6)%4;
 const receipt=!!(u._af285C&&u._afA11Cast===u._af285C);
 if(phase){key='special';frame=phase===1?(progress<.5?12:13):phase===2?(receipt?14:13):15;}
 else if(launch>=0&&launch<recovery){key='normal';frame=launch<recovery*.45?10:11;}
 else if(wind&&(u.stunUntil||0)<=now){key='normal';frame=(now-u._af290WindAt)/Math.max(.01,u._af290WindEnd-u._af290WindAt)<.35?8:9;}
 else if(hurt>=0&&hurt<.24){key='hurt';frame=16+Math.min(3,Math.floor(hurt/.06));}
 else if(moving){key='walk';frame=4+Math.max(0,Math.min(3,Math.floor(st.walk*4)));}
 const box=afA11Boxes[frame],g=geometry[u.heroType],lift=0;
 const scale=px*(g.idle[0][1]-g.idle[0][0])/g.height/(350-afA11Boxes[0][1]);
 ctx.save();ctx.globalAlpha*=alpha;ctx.translate(x,y-lift);ctx.scale(-facing,1);
 ctx.drawImage(afA11Image,frame%4*400,Math.floor(frame/4)*400,400,400,-235*scale,-350*scale,400*scale,400*scale);ctx.restore();
 const muzzleX=x+facing*g.idle[0][2]*px/g.height,muzzleY=y-lift+(g.idle[0][3]-g.idle[0][1])*px/g.height;
 window.__A11Audit?.set(u,{key,frame,phase,receipt,progress,facing,lift,muzzleX,muzzleY,x,y,px});
 return {state:key,frame,top:lift+(350-box[1])*scale,muzzleX,muzzleY};
}
