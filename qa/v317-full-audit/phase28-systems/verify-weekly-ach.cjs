const fs=require('node:fs'),A=require('node:assert/strict'),vm=require('node:vm');
const source=fs.readFileSync(process.argv[2],'utf8');
function slice(start,end){const i=source.lastIndexOf(start);const j=source.indexOf(end,i);
 A.ok(i>=0&&j>i);return source.slice(i,j);}
const fn=slice('function af328Claim(kind,id){','\n/* ---------------- gelen kutusu');
const cfg=slice('var AF328_WEEKLY=','\n');
function create(credits=250){
 const p={weekly:{progress:{battles:15,wins:8},claimed:[]},ach:{claimed:[]}};
 const context={profile:{credits},af328P:()=>p,AF328_ACH:[{id:'a',goal:1,r:100}],af328AchVal:()=>1};
 let allowed=false,attempts=0;
 let disk={p:JSON.parse(JSON.stringify(p)),credits};
 context.saveProfile=()=>{attempts++;if(!allowed)return false;disk=JSON.parse(JSON.stringify({p,credits:context.profile.credits}));return true;};
 vm.createContext(context);vm.runInContext(cfg+'\n'+fn,context);
 return {context,p,save:()=>disk,allow:()=>{allowed=true},deny:()=>{allowed=false},attempts:()=>attempts,claim:(id,k='week')=>context.af328Claim(k,id)};
}
for(const [kind,id,claimed,award] of [['week','w_b','weekly',150],['ach','a','ach',100]]){
 const g=create();A.ok(g.claim(id,kind));A.deepEqual([g.context.profile.credits,[...g.p[claimed].claimed],g.save().credits,g.save().p[claimed].claimed],[250,[],250,[]],kind+' rollback must restore live credit and receipt');
 g.allow();A.equal(g.claim(id,kind),'');A.ok(g.claim(id,kind));A.equal(g.attempts(),2);
 A.deepEqual([g.context.profile.credits,[...g.p[claimed].claimed],g.save().credits,g.save().p[claimed].claimed],[250+award,[id],250+award,[id]],kind+' once');
}
const cap=create(999999);A.ok(cap.claim('w_b'));A.equal(cap.context.profile.credits,999999);A.equal(cap.p.weekly.claimed.length,0);
cap.allow();A.equal(cap.claim('w_b'),'');A.equal(cap.context.profile.credits,999999);A.equal(cap.p.weekly.claimed.length,1);
const locked=create();locked.p.weekly.progress.battles=14;A.ok(locked.claim('w_b'));A.ok(locked.claim('bogus'));A.equal(locked.attempts(),0);
console.log('4 cases pass: weekly rollback/retry, achievement rollback/retry, capped balance, locked/unknown.');
for(const [first,fid,fbranch,faward,second,sid,sbranch,saward] of [
 ['week','w_b','weekly',150,'ach','a','ach',100],
 ['ach','a','ach',100,'week','w_b','weekly',150]
]){
 const g=create();g.allow();A.equal(g.claim(fid,first),'');
 g.deny();A.ok(g.claim(sid,second));
 A.equal(g.context.profile.credits,250+faward);
 A.deepEqual([...g.p[fbranch].claimed],[fid]);
 A.deepEqual([...g.p[sbranch].claimed],[]);
 A.equal(g.save().credits,250+faward);
 A.deepEqual(g.save().p[fbranch].claimed,[fid]);
 A.deepEqual(g.save().p[sbranch].claimed,[]);
 g.allow();A.equal(g.claim(sid,second),'');A.ok(g.claim(fid,first));A.ok(g.claim(sid,second));
 A.equal(g.attempts(),3);
 A.equal(g.save().credits,250+faward+saward);
 A.deepEqual(g.save().p[fbranch].claimed,[fid]);
 A.deepEqual(g.save().p[sbranch].claimed,[sid]);
}
console.log('Both cross-ledger sequences preserve the previously accepted reward across a save refusal and pay the retried reward once.');
