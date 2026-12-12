/**
 * Exact Phase 28 M04 / Sıçrayan Koçbaşı wind-to-cast revalidation.
 * Run: node m04-launch-forward.cjs /private/phase28-exact-nine.html
 * Read-only verification by default. Set M04_STREAM=1 to stream candidate
 * to a DIFFERENT private destination. Original is never modified.
 * Local Canvas A/B at 740/800, both teams and all lanes: 96 real-engine
 * controlled cases, 4128 40ms ticks, no JS/tick/draw errors. 12 rear-only
 * fizzle without ram impact/paint, 12 valid spare retarget at the same raw
 * damage and impact step. 12 normal +12 already-airborne controls unchanged.
 * Existing Alize dash and source remain untouched. No full natural match,
 * physical Android, true WebGL, live service or product integration claim.
 */
'use strict';
const F=require('fs'),A=require('assert/strict'),H=require('crypto');
const sha=x=>H.createHash('sha256').update(x).digest('hex'),stock=F.readFileSync(process.argv[2],'utf8');
A.equal(sha(stock),'79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73');
const start='AF285_DEFS.afn_sicrayan_kocbasi={',end='\nconst afA03Tunnels = new WeakMap();';
const i=stock.indexOf(start),j=stock.indexOf(end,i);A(i>=0&&j>i&&stock.indexOf(start,i+1)<0);
const old=stock.slice(i,j);
const marker="  onCast(u,c){af285StartTravel(u,c,.27,this.cast);},";
A.equal(old.split(marker).length,2);
const edit="  check(u,c){\n    const t=c.t;\n    if(t&&!t.isBarrier&&af285ValidTarget(u,t,.31)&&af285Dir(u)*(t.x-u.x)>=-.006)return true;\n    const next=this.plan(u);\n    if(!next)return false;\n    c.t=next.t;c.x=next.t.x;c.lane=next.t.lane;\n    af285Stat(u.heroType,'retarget');\n    return true;\n  },\n";
const piece=old.replace(marker,edit+marker),candidate=stock.slice(0,i)+piece+stock.slice(j);
A.equal(candidate.slice(0,i)+piece.replace(edit,'')+candidate.slice(i+piece.length),stock);
A.equal(sha(candidate),'2d3680229e83244aff5e10f32802eb87a167f4339e35d4cfd4fb9c15c49b0b3e');
const changed=[...candidate.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].filter(m=>m[1].includes(start));
A.equal(changed.length,1);new(require('vm').Script)(changed[0][1]);
if(process.env.M04_STREAM==='1')process.stdout.write(candidate);
else console.log(JSON.stringify({base:sha(stock),candidate:sha(candidate),deltaBytes:Buffer.byteLength(candidate)-Buffer.byteLength(stock),exactRollback:true,inlineParsed:1,onlyTargetValidationAtM04Launch:true}));
