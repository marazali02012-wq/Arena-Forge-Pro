'use strict';
// Private local inputs only. Exact source parity and isolated selector tests, not gameplay approval.
const fs=require('node:fs'),crypto=require('node:crypto'),assert=require('node:assert/strict'),vm=require('node:vm');
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
const pins=['c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743','a865dcc751e25a2bd225c55efa2f5c33de96c5ff139676360d1b3e5c9f9c31c2','af55c35500020bde51a38e9bae5d718d4b695f978a066132bdf9e56d6eabf8d8'];
const [r4,parent,latest]=process.argv.slice(2).map((p,i)=>{const b=fs.readFileSync(p);assert.equal(hash(b),pins[i]);return b.toString('utf8')});
function cut(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i+a.length);assert(i>=0&&j>i,a);return s.slice(i,j)}
const blocks=[['const AF290_ROLES=','function af290BasicReady'],['const AF59_SELECTED_IDS=','const AF273_RARITY='],['var AF332_SPELLS={','var AF332_CLS_ICON='],['const HERO_SPELLS={','function secondarySpell()'],['function af310DamageHudFloor','function af311UsesGrave'],['function af310DenseCaptionSlot','function af310DrawShadowCaptions'],['function af311UsesGrave','function af316DepthOrdinary'],['function af317GraveClusters','function af360DrawDeploymentBoundaries'],['function afp286FallenInfo','const AFPRaidSpiderWalkAtlasDataV36052='],['function attack(u,target){','function af323ApplyHit(u,target,damage,ambush=false){'],['function af323UpdateShots(){','function af334CanRetainRangeTarget'],['function af267CanSim(){','function af267Friends'],['function af327DealDamage(tgt,amount,o){','function af264HealAmount'],[' const HERO_PALETTES=[',' function heroReward(stage)']];
const stable=blocks.map(([a,b])=>{const orig=hash(cut(r4,a,b));assert.equal(hash(cut(latest,a,b)),orig,a);return a});
function selector(s){const functions=cut(s,'function af264Hidden(u)','function af264Rooted(u)')+'\n'+cut(s,'function afp179IsBuried(u)','function afp179Step(');const expr=cut(s,'const followFlask=','\n');return new vm.Script(functions+'\n'+expr+'\n!!followFlask;');}
const before=selector(parent),after=selector(latest);let cases=0,changed=0;
const faults=['normal','friendly','wrong-lane','dead','outside','removed','captive','captive-timer','buried179','buried264','tunnel-earth','airborne','stealth','expired-captivity','expired-tunnel','expired-stealth'];
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const playing of [true,false])for(const fault of faults){
 const foe=team==='ally'?'enemy':'ally',elapsed=10, f={team,lane,x0:.5}, victim={team:foe,lane,x:.505,hp:100,heroType:'ordinary'}, units=[victim];
 switch(fault){case 'friendly':victim.team=team;break;case 'wrong-lane':victim.lane=(lane+1)%3;break;case 'dead':victim.hp=0;break;case 'outside':victim.x=.6;break;case 'removed':units.length=0;break;case 'captive':victim._afp177CaptiveBy={};break;case 'captive-timer':victim._afp177CaptiveUntil=11;break;case 'buried179':victim._afp179Buried=true;break;case 'buried264':victim._af285TunnelUntil=11;break;case 'tunnel-earth':victim.heroType='earth';victim._af264TunnelEnd=11;break;case 'airborne':victim._af285AirUntil=11;break;case 'stealth':victim.heroType='assassin';victim._af264Stealth=11;break;case 'expired-captivity':victim._afp177CaptiveUntil=10;break;case 'expired-tunnel':victim._af285TunnelUntil=10;break;case 'expired-stealth':victim.heroType='assassin';victim._af264Stealth=10;break;}
 const env={f,victim,units,elapsed,playing,AF264:{assassin:'assassin',earth:'earth'},af264Type:u=>u.heroType};
 const o=before.runInNewContext({...env}),n=after.runInNewContext({...env});
 const basic=!['friendly','wrong-lane','dead','outside','removed'].includes(fault);const concealed=['captive','captive-timer','buried179','buried264','tunnel-earth'].includes(fault)||(['airborne','stealth'].includes(fault)&&playing&&foe==='enemy');
 assert.equal(o,basic,fault);assert.equal(n,basic&&!concealed,fault+' '+team+' '+playing);changed+=+(o!==n);cases++;
}
assert.equal(cases,192);assert.equal(changed,66);
console.log(JSON.stringify({pins,protectedBlocks:stable.length,m46SelectorCases:cases,changed,unchanged:cases-changed,scope:'exact source blocks and selector with isolated visibility state, no Canvas, match, network or device'},null,2));
