const vm=require('node:vm'), assert=require('node:assert/strict');
const input=JSON.parse(require('node:fs').readFileSync(0,'utf8'));
const modes=['hp','shield','partial','lane','range','removed','dead','immune-late','immune-early'];
const all=[];
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const mode of modes){
 const dir=team==='ally'?1:-1, u={team,lane,x:.5,atk:40,heroType:'mage',hp:100}, t={team:team==='ally'?'enemy':'ally',lane,x:.5+dir*.1,hp:100,absorb:0,absorbUntil:0,uid:2};
 const pending=[],em=[],draw=[],txt=[],combat=[],units=[u,t];
 const ctx=new Proxy({}, {get(_,k){return (...v)=>draw.push([k,...v]);}}), EV={};
 const s={u,t,elapsed:1,units,AF285_VFX:EV,AF285_COLORS:['white'],AF285_DEFS:{},ctx,af285Hittable:v=>v.hp>0,
 af327Timed:(v,k,until,value,duration)=>{v[k]=value;v[until]=s.elapsed+duration},
 af285At:(l,x)=>({x:x*700,y:180+l*55,px:42}),af327Glow:(...a)=>draw.push(['glow',...a]),af285Later:(dt,fn)=>pending.push([dt,fn]),
 af285Emit:(k,self,p)=>{const f={id:em.length+1,k,card:self.heroType,lane:self.lane,t0:s.elapsed,...p,callback:EV[k]};em.push(f);return f},
 af285Stat:()=>{},af291Effect:()=>{},af291EffectSource:false,afp179IsBuried:()=>false,af264Buried:()=>false,af327Text:(...a)=>txt.push(a.slice(1)),
 af327Pas:()=>null,af287Answer:()=>false,af267Run:(_k,_t,_a,d)=>d,af290Unit:()=>null,af327AuraFrom:()=>0,
 af264Pierce:()=>0,af264Armor:()=>0,af285CounterDamage:(_u,_t,d)=>d,af285CoverDamage:(_u,_t,d)=>d,
 af285FrostDamage:(_u,_t,d)=>d,af264IceHit:(_u,_t,d)=>d,af263MarkDefense:()=>{},af264CombatEvent:(...a)=>combat.push(a),af263MarkCombatReaction:()=>{},
 matchStats:{damage:0,unitDamage:{}}};
 vm.createContext(s);
 vm.runInContext(Object.values(input.blocks).slice(0,-1).join('\n')+String.raw`function af285Effect(u,key,x,life,color,scale=1){return af285Emit(key,u,{x0:x,life,a:color,b:scale});} const n=()=>{};`+input.blocks.cleanup,s);
 if(mode==='immune-early') t.immuneUntil=3;
 s.AF285_DEFS.mage.impact(u,{t});
 if(mode==='shield'||mode==='partial'){t.absorb=mode==='shield'?99:10;t.absorbUntil=5;}
 if(mode==='lane')t.lane=(lane+1)%3;
 if(mode==='range')t.x=.5+dir*.35;
 if(mode==='removed')units.pop();
 if(mode==='dead')t.hp=0;
 if(mode==='immune-late')t.immuneUntil=3;
 const before={hp:t.hp,shield:t.absorb};for(const [delta,fn] of pending){assert.equal(delta,.13);s.elapsed=1+delta;fn();}
 const hp=before.hp-t.hp,shield=before.shield-t.absorb,burst=em.filter(e=>e.k==='ability_burst');
 for(const fx of em)fx.callback?.(fx,.3);
 assert.equal(draw.length,0);
 assert.equal(em.filter(e=>e.k==='arcane_seal').length,mode==='immune-early'?0:1);
 assert.equal(burst.length,['hp','shield','partial','immune-late'].includes(mode)?1:0);
 if(mode==='hp')assert(hp>0&&shield===0);
 if(mode==='shield')assert(hp===0&&shield>0);
 if(mode==='partial')assert(hp>0&&shield===10);
 if(!['hp','shield','partial'].includes(mode))assert(hp===0&&shield===0);
 all.push({team,lane,mode,hp,shield,burst:burst.length,legacyPaint:draw.length,combat:combat.length});
}
console.log(JSON.stringify({input:input.input,cases:all.length,positiveContact:all.filter(c=>c.hp||c.shield).length,burstWithoutContact:all.filter(c=>!c.hp&&!c.shield&&c.burst).length,legacyPrimitiveCalls:all.reduce((n,c)=>n+c.legacyPaint,0),scope:'exact-source control with mocked surrounding systems, no browser or integrated painter claims',casesByMode:Object.fromEntries(modes.map(m=>[m,all.filter(c=>c.mode===m)[0]]))},null,2));
