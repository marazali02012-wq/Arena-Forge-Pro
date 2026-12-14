'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const a=fs.readFileSync(process.argv[2]),b=fs.readFileSync(process.argv[3]);assert.equal(sha(a),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const mark='function af310UpperDamageSlot(';
function extract(src) {
  const p=src.indexOf(mark),q=src.indexOf('\n}',p)+2;
  assert(p>=0&&q>p&&src.indexOf(mark,p+1)<0);
  return src.slice(p,q);
}
function run(src,W,count,font,side,density) {
  const c={W,H:360,checks:0,af310UpperSlots:new WeakMap(),ctx:{measureText:text=>({width:Math.ceil(text.length*font*.56)})}};
  const original=src;
  const probe='const fits=(x,y)=>';
  const i=original.indexOf(probe),j=original.indexOf(';',i);
  assert(i>=0&&j>i);
  const timed=original.slice(0,i)+probe+'(checks++, '+original.slice(i+probe.length,j)+')'+original.slice(j);
  const pick=vm.runInNewContext('('+timed+')',c);
  const mirror=x=>side===1?x:W-x, labels=[];
  for(let i=0;i<count;i++)labels.push({id:i,text:String(1+(i*41)%250)});
  const out=[];
  let shown=0,hidden=0;
  for(let frame=0;frame<6;frame++){
    const used=[],obstacles=[];
    if(density==='sealed')obstacles.push({l:0,r:W,t:0,b:360});
    else if(density==='crowd')for(let i=0;i<24;i++){
      const x=mirror(W*.81+(i%6-3)*19+(i%2)*frame), y=77+(i%5)*19;
      obstacles.push({l:x-12,r:x+12,t:y-11,b:y+9});
    }
    else if(density==='mixed')obstacles.push({l:W*.7,r:W*.87,t:65,b:92},{l:W*.28,r:W*.31,t:99,b:140});
    for(const t of (frame===3?[...labels].reverse():labels)){
      const position={x:mirror(density==='spread'?20+(t.id*137+2*frame)%(W-30):W*.81+((t.id*17)%37)-17+(frame%3)*2),y:73+(t.id%7)*22-frame*3};
      const p=pick(t,position,used,font,obstacles);
      if(p)shown++;else hidden++;
      out.push([t.id,p?.x??null,p?.y??null]);
    }
    out.push(JSON.stringify(used));
  }
  return {out,shown,hidden,checks:c.checks};
}
const stockSource=extract(a.toString()),candidateSource=extract(b.toString());
const stats={passed:0,stock:0,candidate:0,shown:0,hidden:0,by:{}};
for(const w of [740,800])for(const n of [10,20,30,50])for(const font of [11,14])for(const side of [-1,1])for(const d of ['spread','crowd','mixed','sealed']){
  const x=run(stockSource,w,n,font,side,d),y=run(candidateSource,w,n,font,side,d);
  assert.deepEqual(x.out,y.out,JSON.stringify([w,n,font,side,d]));
  assert(y.checks<=x.checks);
  stats.passed++;stats.stock+=x.checks;stats.candidate+=y.checks;
  stats.shown+=x.shown;stats.hidden+=x.hidden;
  const q=stats.by[d]??={stock:0,candidate:0};q.stock+=x.checks;q.candidate+=y.checks;
}
console.log(JSON.stringify({candidateSHA:sha(b),...stats,scope:'exact stock slot / candidate, synthetic positions and glyph metrics; no FPS or browser'}));
assert(stats.candidate<stats.stock,'equivalent layout must reduce collision tests');
