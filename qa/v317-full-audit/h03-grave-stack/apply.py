from pathlib import Path
import hashlib,sys
i,o=map(Path,sys.argv[1:3]);s=i.read_bytes()
assert hashlib.sha256(s).hexdigest()=='b845810537334d401ab67e9981568d1b166d04d38ba5b4b92c0d5e20c45b6e8a'
a="""function af316DrawGraves(){
  for(const f of fallenUnits){
    if(!f.grave||f.life<=0)continue;
    const x=laneX(f.x+(f._af310VisualDX||0)), y=laneY(f.lane,x)+1;
    af311DrawGrave(f,x,y,Math.min(1,f.life/f.max));
  }
}"""
b="""// Keep every stone at its own world position. A tiny count identifies overlapping stones.
function af317GraveClusters(rows){
  const stacks=[];
  for(const p of rows){
    const g=stacks.find(q=>q.team===p.team&&q.lane===p.lane&&Math.abs(q.x-p.x)<=15&&Math.abs(q.y-p.y)<=13);
    if(!g){stacks.push({...p,n:1,sumX:p.x,base:p.y});continue;}
    g.n++;g.sumX+=p.x;g.base=Math.max(g.base,p.y);g.alpha=Math.max(g.alpha,p.alpha);
  }
  return stacks.filter(x=>x.n>1);
}
function af317DrawGraveBadge(s){
  const x=Math.max(12,Math.min(W-12,s.sumX/s.n)),y=s.base+7;
  ctx.save();ctx.globalAlpha=s.alpha;
  ctx.font='bold 9px system-ui';ctx.textAlign='center';ctx.textBaseline='middle';
  ctx.fillStyle='#172330';ctx.strokeStyle=s.team==='ally'?'#a4dfda':'#ecae8d';ctx.lineWidth=1;
  ctx.beginPath();ctx.ellipse(x,y,10,6,0,0,2*Math.PI);ctx.fill();ctx.stroke();
  ctx.fillStyle='#fff2df';ctx.fillText('×'+s.n,x,y+.15);ctx.restore();
}
function af316DrawGraves(){
  const rows=[];
  for(const f of fallenUnits){
    if(!f.grave||f.life<=0)continue;
    const x=laneX(f.x+(f._af310VisualDX||0)), y=laneY(f.lane,x)+1;
    const alpha=Math.min(1,f.life/f.max);
    af311DrawGrave(f,x,y,alpha);
    rows.push({team:f.team,lane:f.lane,x,y:y+(f.graveYOffset||0),alpha:Math.min(1,alpha*4.8)});
  }
  if(rows.length>1)for(const s of af317GraveClusters(rows))af317DrawGraveBadge(s);
}"""
assert s.count(a.encode())==1
r=s.replace(a.encode(),b.encode(),1)
assert r.replace(b.encode(),a.encode(),1)==s
o.write_bytes(r)
print(hashlib.sha256(r).hexdigest())
