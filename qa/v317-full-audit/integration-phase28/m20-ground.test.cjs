'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),{test}=require('node:test'),H=require('node:crypto');
const before=fs.readFileSync(process.env.BASE_HTML,'utf8'),after=fs.readFileSync(process.env.EXACT_HTML,'utf8');
a.equal(H.createHash('sha256').update(after).digest('hex'),'c2501acd0986effa1361b92f18cb297bb179039022084a6024661a5fef26391d');
function run(html,card,name,team,lane,unit){
 const calls=[],units=unit?[unit]:[];
 const c={AF285_VFX:{},AF285_LIBKEYS:[name],units,af285At:(l,x)=>({x:x*1000,y:l*100,px:40}),af285Pos:v=>({x:v.x*1000,y:v.lane*100-8,px:45}),afA02VineVictims:new WeakMap(),elapsed:1,af285FxFrame:(...args)=>calls.push(args)};
 const start=html.indexOf('AF285_VFX.lib=function(f,p){'),end=html.indexOf('\n};',start);a(start>=0&&end>start);vm.createContext(c);vm.runInContext(html.slice(start,end+3),c);
 c.AF285_VFX.lib({card,team,lane,x0:.5,a:.25,b:305},.2);return calls[0];
}
for(const team of ['ally','enemy'])for(const lane of [0,1,2])test('M20 '+team+'/'+lane+': RED drifting origin, fixed origin, other effects unchanged',()=>{
 const u={x:.509,lane,hp:20};const card='af37_alev_muhafizi',name='fx_fire_shield';const old=run(before,card,name,team,lane,u),now=run(after,card,name,team,lane,u);
 a.equal(old[2],509);a.equal(now[2],500);a.equal(now[3],lane*100+2);a.deepEqual(now,run(after,card,name,team,lane,null));a.deepEqual(run(before,card,name,team,lane,null),now);a.equal(now[6],team==='enemy');
 for(const [k,n] of [['afn_sicrayan_kocbasi','fx_302_ram'],['other','fx_fire_shield'],[card,'other']])a.deepEqual(run(before,k,n,team,lane,u),run(after,k,n,team,lane,u));
});
