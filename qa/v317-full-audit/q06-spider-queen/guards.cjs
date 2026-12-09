const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
function compile(path){
 const s=fs.readFileSync(path,'utf8');
 const helper=s.match(/function af317QuietMinion\(u\)\{[^\n]+\}/)[0];
 const bridge=s.match(/  showText\(x,y,text,color(?:,target)?\)\{[^\n]+\},/)[0].trim();
 const i=s.indexOf("    host.wrap('attack',base=>function(attacker,target){"),j=s.indexOf("    host.wrap('dealDamage'",i);
 assert(i>=0&&j>i);
 return helper+'\nObject.assign(host,{'+bridge+'});\n'+s.slice(i,j);
}
function run(js,type,targetKind,damage){
 const notices=[],fx=[];
 const attacker={team:'enemy',lane:1,x:.4,hp:100,atk:18,enemyType:type,isBoss:type==='queen'};
 const target={team:'ally',lane:1,x:.36,hp:80,...targetKind};
 const host={wrap:(which,f)=>host.attack=f((u,v)=>{v.hp-=damage;return damage;}),laneX:x=>x*600,laneY:l=>90+l*44,burst:(...p)=>fx.push(p)};
 const box=vm.createContext({host,isBoss:()=>true,isColossusRun:()=>false,units:()=>[attacker,target],battle:()=>({elapsed:11}),addCombatText:(x,y,s)=>notices.push(s)});
 vm.runInContext(js,box); const ret=host.attack(attacker,target);
 return {attacker,target,ret,notices,fx};
}
const [a,b]=process.argv.slice(2).map(compile);
for(const kind of ['queen','brute','grunt'])for(const tc of [{isRoster:true},{isCommander:true},{isBoss:true}])for(const dmg of [0,12,90]){
 const x=run(a,kind,tc,dmg),y=run(b,kind,tc,dmg);
 assert.deepEqual(y,{...x,notices:tc.isRoster?[]:x.notices});
 if(dmg===12){assert.equal(x.notices.length,1);assert(tc.isRoster?!y.notices.length:y.notices.length===1);}
}
console.log('27 checks: roster text only; poison/web, damage, particles, commander and boss texts unchanged.');
