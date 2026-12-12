const afA08Atlas=__ATLAS__,afA08Boxes=__BOXES__,afA08Sockets=__SOCKETS__;
let afA08Image;
function afA08Preload(){if(!afA08Image){afA08Image=new Image();afA08Image.decoding='async';afA08Image.src=afA08Atlas;}}
function afA08Draw(u,ctx,st,now,x,y,px,facing,alpha,moving,wind,recovery){
 afA08Preload();if(!ready(afA08Image)||u.hp<=0||u._afBattleGhost||u.isBoss||u._af205Boss)return null;
 const p=window.__AF285Pose?.(u),phase=p?u._af285S:0,progress=phase?Math.max(0,Math.min(1,(now-u._af285A)/Math.max(.01,u._af285B-u._af285A))):0;
 const hit=now-(u._afA08ContactAt??-Infinity),hook=now-(u._afA08HookAt??-Infinity),hurt=now-st.hurtAt;
 let key='idle',frame=Math.floor(Math.max(0,now+(u.phase||0)*.21)*6)%4;
 if(hook>=0&&hook<.18){key='special';frame=hook<.09?10:11;}
 else if(phase){key='special';frame=phase===1?12:phase===2?(u._af285C?.done?14:13):(progress<.55?14:15);}
 else if(hit>=0&&hit<recovery){key='normal';frame=hit<recovery*.4?10:11;}
 else if(wind&&(u.stunUntil||0)<=now){key='normal';frame=(now-u._af290WindAt)/Math.max(.01,u._af290WindEnd-u._af290WindAt)<.35?8:9;}
 else if(hurt>=0&&hurt<.24){key='hurt';frame=16+Math.min(3,Math.floor(hurt/.06));}
 else if(moving){key='walk';frame=4+Math.max(0,Math.min(3,Math.floor(st.walk*4)));}
 const box=afA08Boxes[frame],socket=afA08Sockets[frame],g=geometry[u.heroType];
 const scale=px*(g.idle[0][1]-g.idle[0][0])/g.height/(310-afA08Boxes[0][1]);
 ctx.save();ctx.globalAlpha*=alpha;ctx.translate(x,y);ctx.scale(-facing,1);
 ctx.drawImage(afA08Image,frame%4*352,Math.floor(frame/4)*352,352,352,-176*scale,-310*scale,352*scale,352*scale);ctx.restore();
 const muzzleX=x+facing*(176-socket[0])*scale,muzzleY=y+(socket[1]-310)*scale;
 window.__A08Audit?.set(u,{key,frame,phase,progress,facing,muzzleX,muzzleY,x,y,px});
 return {state:key,frame,top:(310-box[1])*scale,muzzleX,muzzleY};
}
