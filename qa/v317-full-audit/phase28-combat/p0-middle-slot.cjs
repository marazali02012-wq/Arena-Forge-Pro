/** Arena P0: middle-lane combat slot, exact integration parent 6337026eb12f6d9a9464bce14c4f6d1e4b1bbc28.
 * Node source fixture: node p0-middle-slot.cjs /private/verified-nine.html
 * Patch stream only: ONLY_PATCH=1 node p0-middle-slot.cjs /private/verified-nine.html > /private/new-candidate.html
 * Do not point stdout at the input. Reverse-application checked byte-for-byte.
 * 740/800 Chromium Canvas: 112 isolated actual-engine cases, 2688 real fixed 40ms ticks.
 * Mirrored M01 stock phase hits [1,0], candidate [1,1], same target and 23 actual damage.
 * All four natural GUI-driven crowd captures have peak 5 nearby allied units and no runtime errors.
 * Raw private QA summary SHA-256 64e38f8868b3cdb6edaff40bec6e54f0d8d3fec7d460fc2951648bde55fa6487.
 * No shared HTML, production, live multiplayer, hardware GPU, or physical Android claims.
 */
(function(){
const F=require('fs'),V=require('vm'),A=require('assert/strict'),H=require('crypto'),S=F.readFileSync(process.env.P0_EXACT_HTML||process.argv[2],'utf8'), sha=x=>H.createHash('sha256').update(x).digest('hex');
A.equal(sha(S),'79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73');
const cut=(a,b)=>{let i=S.indexOf(a),j=S.indexOf(b,i+a.length);A(i>=0&&j>i,a);return S.slice(i,j)};
const source=cut('    const crowdPassReady=','    const rangedSupport='),gate=cut('    let blockedMeleePass=','    const af378d=');
const helpers=[cut('const AF214_SQUADS=','function af214SquadLabel'),cut('const AF290_ROLES=','function af290BasicReady'),cut('function af378D(u,t){',' /* rakibin kare'),cut('function unitAttackRange(u){','\nfunction '),cut('function afHeroicSpecialClearance','function moveUnitWithSpacing'),cut('function requiredUnitGap(a,b,lane){','\nfunction '),cut('const AF34033_CLOSE_ARCHETYPES','// v3.40.53: collision spacing')].join('\n');
const changes=[
 ['    if(meleeSlotWanted){\n      const sameSideBlocker=', '    if(meleeSlotWanted){\n      // Slot choices affect collision/attack access; never use cosmetic phase here.\n      const middleFrontSide=u.lane===1&&friendlyBlocker?._afMeleeSlotActive===1?friendlyBlocker._afMeleeFlankSide:null;\n      const sameSideBlocker='],
 ['if(!currentValid||(crowdPassReady&&sameSideBlocker)){','if(!currentValid||(crowdPassReady&&(sameSideBlocker||(middleFrontSide!==null&&middleFrontSide===u._afMeleeFlankSide)))){'],
 ['const preferred=u.lane===0?1:(u.lane===2?-1:(((Math.floor(Math.abs(u.phase||0)*10)%2)===0)?-1:1));','const preferred=u.lane===2?-1:1;\n        const guarded=u.lane===1&&friendlyBlocker?new Set(units.filter(v=>v!==u&&v!==target&&v.hp>0&&v.team===u.team&&v.lane===u.lane&&!v.isBarrier&&v._afMeleeSlotActive===1&&(u.team===\'ally\'?(v.x>u.x&&v.x<target.x):(v.x<u.x&&v.x>target.x))).map(v=>v._afMeleeFlankSide)):null;'],
 ['if(!flankers.length)chosen=0;', 'if(!flankers.length&&!guarded?.has(0))chosen=0;'],
 ['chosen=priority.find(side=>!occupied.has(side));','chosen=priority.find(side=>!occupied.has(side)&&!guarded?.has(side))??priority.find(side=>!occupied.has(side)&&side!==middleFrontSide)??priority.find(side=>!occupied.has(side));'],
 ['chosen===friendlyBlocker._afMeleeFlankSide','chosen===friendlyBlocker?._afMeleeFlankSide'],
 ['const alternative=priority.find(side=>side!==u._afMeleeFlankSide&&!occupied.has(side));','const alternative=priority.find(side=>side!==u._afMeleeFlankSide&&!occupied.has(side)&&!guarded?.has(side))??priority.find(side=>side!==u._afMeleeFlankSide&&!occupied.has(side));'],
];
let merged=source;for(const [a,b] of changes){A.equal(merged.split(a).length,2);merged=merged.replace(a,b);}
const result=S.replace(source,merged);let rev=merged;for(const [a,b] of changes.slice().reverse())rev=rev.replace(b,a);A.equal(result.replace(merged,rev),S);
if(process.env.ONLY_PATCH){process.stdout.write(result);return;}
const scripts=[source,merged].map(x=>new V.Script(helpers+'\nconst card=af290Unit(u),strikeRange=card.range;\n'+x+gate+';out=[u._afMeleeFlankSide??null,af378D(u,target)<=strikeRange+1e-6&&!blockedMeleePass,blockedMeleePass,card.range,meleeSlotGap];'));
function sim(i,{kind='af37_kilicli_asker',team='ally',phase=.01,lane=1,slot=1,dt=.04,wait=0,old=false,extras=[],behind=[],saturated=false,center=true,range=true,prevRange=false}={}){
 const d={af37_kilicli_asker:.066,af37_agir_zirhli:.075,af37_ork_savasci:.076,af37_arbaletci:.245}[kind];
 const P=x=>team==='ally'?x:1-x,dist=range?Math.min(d*.987,.071):d+.009;
 const target={x:P(.4+dist),hp:300,lane,team:team==='ally'?'enemy':'ally',heroType:kind};
 const u={x:P(.4),team,lane,hp:100,phase,heroType:kind,_afCrowdWait:wait};
 if(prevRange){target._af378Live=1;target._af309PrevX=P(.4+d+.03);}
 const face=(side,j)=>({...u,heroType:j%2?'af37_agir_zirhli':'af37_ork_savasci',x:P(.42+j*.003),_afMeleeSlotActive:1,_afMeleeFlankSide:side,_afMeleeFlankTarget:{}});
 const b=face(slot,extras.length+1),other=extras.map(face);
 const mate=(side,j)=>({...u,x:P(.16-j*.002),_afMeleeSlotActive:1,_afMeleeFlankSide:side,_afMeleeFlankTarget:target});
 const mates=(center?[0]:[]).concat(behind,saturated?[-4,-3,-2,-1,1,2,3,4]:[]).map(mate);
 if(old)Object.assign(u,{_afMeleeSlotActive:1,_afMeleeFlankTarget:target,_afMeleeFlankSide:slot});
 let X={u,target,friendlyBlocker:b,dist,blockerNearTarget:true,dt,units:[...other,...mates,u,b,target],window:{},af378F:1,gameMode:'arena',afpGuildRun:()=>false};
 scripts[i].runInNewContext(X);return [...X.out];
}
let red=0,green=0,center=0,ties=0,queue=0,outer=0,range=0,old=0,reset=0,ranged=0,safe=0;
for(const kind of ['af37_kilicli_asker','af37_agir_zirhli','af37_ork_savasci'])for(const team of ['ally','enemy'])for(const slot of [-1,1])for(const dt of [.02,.04,.10]){
 const t=(v,q={})=>sim(v,{kind,team,slot,dt,...q});
 if(t(0)[1]===t(0,{phase:.11})[1]) throw new Error(JSON.stringify({kind,team,slot,dt,v:t(0),v2:t(0,{phase:.11}),fix:t(1)}));red++;
 for(const phase of [.01,.11]){const y=t(1,{phase});A.deepEqual(y.slice(0,3),[-slot,true,false]);green++;
  for(const lane of [0,2]){A.deepEqual(t(0,{phase,lane}),t(1,{phase,lane}));outer++;}
  A.equal(t(1,{phase,range:false})[1],false); A.equal(t(1,{phase,prevRange:true})[1],false); range+=2;
 }
 A.equal(t(0,{slot:0,center:false})[1],false);A.equal(t(1,{slot:0,center:false})[1],true);center++;
 for(const extras of [[-slot],[-slot,-2*slot],[0,-slot,-2*slot,2*slot]]){const y=t(1,{extras});A(y[1]&&!extras.includes(y[0])&&y[0]!==slot);ties++;}
 A.equal(t(1,{saturated:true,range:false,extras:[-slot,2,-2,3,-3,4,-4]})[1],false);queue++;
 A.equal(t(1,{old:true,wait:.20})[1],false);A.equal(t(1,{old:true,wait:.24})[1],true);old++;
 A.equal(t(1,{slot:0,center:false,old:true,wait:.24})[1],true);reset++;
 A.deepEqual(t(1,{kind:'af37_arbaletci'}),t(0,{kind:'af37_arbaletci'}));ranged++;
 for(const x of [{extras:[-1,1,-2,2],behind:[-3],center:false},{extras:[],behind:[],center:false}]){const y=t(1,x);if(x.behind.length)A(!x.extras.concat(x.behind).includes(y[0]));else A.equal(y[0],0);A.equal(y[1],true);safe++;}
}
console.log(JSON.stringify({stock:sha(S),candidate:sha(result),byteDelta:Buffer.byteLength(result)-Buffer.byteLength(S),sourceRED:red,green,realCardTypes:3,center,ties,queue,outer,range,old,reset,ranged,safe,scope:'Exact extracted functions and actual cards/geometry/frozen prior-frame distance; constructed positions and target. No full tick or actual damage'},null,2));
})();
