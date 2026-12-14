const old="  if(u.heroType==='afn_ayaz_kalkanlisi'&&(u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed))return;";
module.exports={old,new:old+"\n  const ward52=afM52Walls.get(u);\n  if(ward52&&ward52.until===u.absorbUntil&&(u.absorb||0)<=ward52.amount&&(u._afp177CaptiveBy||u._afp177CaptiveUntil>elapsed))return;"};
