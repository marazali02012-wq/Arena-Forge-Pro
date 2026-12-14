import sys
import os,contextlib,mmap,re,hashlib,json,subprocess
from pathlib import Path
base=sys.argv[1]
master=sys.argv[2]
manifest=json.loads(Path(sys.argv[3]).read_text())
static_pairs={
 'stats':('const AF290_ROLES=','function af290BasicReady'),
 'spells':('var AF332_SPELLS={','var AF332_CLS_ICON='),
 'labels':('function af310DamageHudFloor','function af311UsesGrave'),
 'combat_authority':('function af267CanSim(){','function af267Friends'),
 'damage':('function af327DealDamage(tgt,amount,o){','function af264HealAmount'),
 'queue_and_pressure':('function af321Flush(){','let af320HudOffsets'),
 'dpr_resize':('function draw(dt=1/60){const af321T0','drawBackground();'),
 'recovery':('(function(){\n  const raw=draw;let streak=0,healN=0,nextProbe=0;','/* Kupa dengesi:')
}
sha=lambda x:hashlib.sha256(x).hexdigest()
with contextlib.ExitStack() as e:
 a,b=[e.enter_context(mmap.mmap(e.enter_context(open(f,'rb')).fileno(),0,access=mmap.ACCESS_READ)) for f in (base,master)]
 assert sha(b)==manifest['base']
 offsets=[]
 for g in manifest['groups']:
  for old,new in g['edits']:
   x=old.encode();y=new.encode();q=b.find(x)
   assert q>=0 and b.find(x,q+1)<0
   offsets.append((q,q+len(x),x,y))
 offsets.sort();assert all(p[1]<=q[0] for p,q in zip(offsets,offsets[1:]))
 f,r=hashlib.sha256(),hashlib.sha256();at=0
 for l,z,x,y in offsets:
  part=memoryview(b)[at:l];f.update(part);r.update(part);part.release()
  f.update(y);r.update(x);at=z
 view=memoryview(b)[at:];f.update(view);r.update(view);view.release()
 assert f.hexdigest()==manifest['combined'] and r.hexdigest()==manifest['base']
 def region(m,x,y):
  k=m.find(x.encode());l=m.find(y.encode(),k+len(x));assert k>=0 and l>k,(x,y)
  return k,l,m[k:l]
 hashes={}
 for key,(s,t) in static_pairs.items():
  x,y,v=region(a,s,t);p,q,w=region(b,s,t)
  assert v==w,key
  assert all(z<=p or l>=q for l,z,_,_ in offsets),key
  hashes[key]=sha(w)
 entries=re.findall(rb"^ \w+:\{hero:'(\w+)'",region(b,*static_pairs['spells'])[2],re.M)
 assert len(entries)==25 and len(set(entries))==5 and all(entries.count(v)==5 for v in set(entries))
 # Extract unchanged active functions, then actually exercise their source independently.
 perf=region(b,*static_pairs['queue_and_pressure'])[2].decode()
 head=region(b,*static_pairs['dpr_resize'])[2].decode()+'}'
 check=r'''
const a=require("node:assert/strict"),vm=require("node:vm"),r=[];
const src=process.env.CHECK;
for(const low of [false,true])for(const fault of ["ok","false","throw"]){
 const rows=[];let now=100,steps=0,pendingQueue=30;
 const c={ctx:{},canvas:{width:1600,height:720},H:360,DPR:2,af321Band:[110,200],LOW_POWER_DEVICE:low,af321Mode:"gl",
 window:{},performance:{now:()=>now},af321LastDraw:0,af321IvEma:0,af321PerfEma:0,af321PerfSlow:0,
 AF321:{queueLength:()=>pendingQueue,flush(ctx,w,h,d,band){rows.push(["gl",band.join(",")]);if(fault==="throw")throw Error("simulated context failure");if(fault==="ok")pendingQueue=0;return fault==="ok";},
 drawQueued2D(ctx,lo){rows.push(["software",lo,pendingQueue]);pendingQueue=0;},degradeDPR(){steps++;return true;},preferredDPR:()=>1.75},
 console:{warn(){},error(){},info(){}},resize(v){rows.push(["resize",v]);c.DPR=1.75;}};
 vm.createContext(c);vm.runInContext(src,c);
 c.af321Flush();a.equal(pendingQueue,0);a.deepEqual(rows[0],["gl","104,206"]);a.equal(rows[1]?.[0],fault==="ok"?undefined:"software");a.equal(c.af321Mode,fault==="ok"?"gl":"2d");
 const threshold=low?76:151;
 for(let i=1;i<threshold;i++){now+=50;c.af321PerfSample(40);}
 a.equal(steps,0);now+=50;c.af321PerfSample(40);a.equal(steps,1);a.equal(c.DPR,2);
 c.draw();a.equal(c.DPR,1.75);a.deepEqual(rows.at(-1),["resize",true]);
 c.draw();a.equal(rows.filter(x=>x[0]==="resize").length,1);
 r.push({low,fault,threshold,rows,depthMode:c.af321Mode,resizeNextDraw:true});
}
console.log(JSON.stringify(r));
'''
 env={**os.environ,'CHECK':perf+head}
 evidence=subprocess.check_output(['node','-e',check],env=env)
 print(json.dumps({'overlay':f.hexdigest(),'rollback':r.hexdigest(),'uniqueAnchors':len(offsets),'immutable3Way':hashes,'spellCount':len(entries),'overload':json.loads(evidence)},indent=2))
