function af317RearAtlasLight(u,x,y,px){
  if(!playing||u.lane>=2||!af316DepthOrdinary(u)||(u._af285AirUntil||0)>elapsed||units.length<2)return false;
  for(const f of units){
    if(f.lane!==u.lane+1||!af316DepthOrdinary(f)||(f._af285AirUntil||0)>elapsed)continue;
    const fx=laneX(f.x);
    if(Math.abs(fx-x)>px*.55)continue;
    const fp=af320BodyPx(af320Resolve(f),f.lane);
    if(fp<H*.19||fp<px*1.24)continue;
    const fy=laneY(f.lane,fx);
    if(fy>y&&fy-y<fp*.7&&Math.abs(fx-x)<(fp+px)*.20)return true;
  }
  return false;
}
