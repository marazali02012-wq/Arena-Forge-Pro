'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const src=fs.readFileSync(process.argv[2]||path.resolve(__dirname,'../app/src/main/assets/www/index.html'),'utf8');
const a=src.indexOf('/* AF310_FIREBALL_VISUAL */'),b=src.indexOf('/* AF310_FIREBALL_END */');
assert.ok(a>=0&&b>a);const draw=[],rings=[];
const ctx=vm.createContext({Image:class{constructor(){this.naturalWidth=768;this.naturalHeight=768;}},W:800,H:360,af327EvCenter:f=>[f.ev.x*800,220],af320PxFor:()=>40,ctx:{save(){},restore(){},drawImage(...args){draw.push(args.slice(1));}},af327Ring(...args){rings.push(args)}});
vm.runInContext(src.slice(a,b),ctx);
const f={kind:'meteor',t0:10,life:1.3,r:.12,color:'#ffab52',ev:{sp:{id:'ru_lava'},t1:10.6,done:false,x:.55,lane:1,side:{team:'ally'}}};
for(const team of ['ally','enemy']){f.ev.side.team=team;f.ev.done=false;for(let i=0;i<8;i++){assert.equal(ctx.verticalFireball(f,10+(i+.5)*.6/8),true);const d=draw.at(-1);assert.equal(d[0],(i%4)*192);assert.equal(d[1],Math.floor(i/4)*192);assert.ok(Math.abs(d[4]+d[6]/2-440)<1e-9);}assert.equal(ctx.verticalFireball(f,10.6),false);f.ev.done=true;for(let i=0;i<8;i++){assert.equal(ctx.verticalFireball(f,10.6+(i+.5)*.7/8),true);const d=draw.at(-1);assert.equal(d[0],(i%4)*192);assert.equal(d[1],Math.floor((i+8)/4)*192);assert.ok(Math.abs(d[4]+d[6]/2-440)<1e-9);}}
f.ev.fizzled=true;assert.equal(ctx.verticalFireball(f,10.9),false);f.ev.fizzled=false;f.ev.sp.id='other';assert.equal(ctx.verticalFireball(f,10.9),false);f.ev.sp.id='ru_lava';vm.runInContext('af310FireballImage.naturalWidth=0',ctx);assert.equal(ctx.verticalFireball(f,10.2),false);
assert.equal(draw.length,32);assert.equal(rings.length,16);console.log('PASS 32 frames, 2 sides, fixed x, real impact gate, spell isolation, load fallback');
