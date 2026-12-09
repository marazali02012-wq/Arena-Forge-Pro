'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),{test}=require('node:test');
const base=fs.readFileSync(process.env.AFP_BASE,'utf8'),src=fs.readFileSync(process.env.AFP_HTML,'utf8');
const take=(s,a,b)=>{const i=s.indexOf(a),j=s.indexOf(b,i+1);assert(i>=0&&j>i,[a,b]);return s.slice(i,j);};
const copy=x=>JSON.parse(JSON.stringify(x));
const types=Array.from({length:24},(_,i)=>'card_'+i),cost=t=>Number(t.slice(5))%6+1;
const rng=seed=>()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const parts=[base,src].map(s=>({helper:s.includes('function afpPrepareOpeningHand(')?take(s,'function afpPrepareOpeningHand(','function buildBattleDeck(){'):'',build:take(s,'function buildBattleDeck(){','// v2.75:'),engine:take(s,'window.AFPServerBattleEngine=(function(){','/* v3.34.35: narrow bridge').split('})();')[0]+'})();'}));
function context(p,seed,deck){
 const c={HERO_INFO:Object.fromEntries(types.map(t=>[t,{}])),PREP_HERO_TYPES:types,energyCost:cost,af330Rand:rng(seed),af329Rng:rng,afDeckMaxCopies:t=>t==='card_23'?1:2,afDeckCopiesValid(d){const m={};return d.every(t=>Object.hasOwn(c.HERO_INFO,t)&&(m[t]=(m[t]||0)+1)<=c.afDeckMaxCopies(t));},isUnlocked:()=>true,af59PlayableReplacement:t=>t,preparedDeckTypes:deck,formation:[],af264AllyDraws:[],battleCardMap:{},battleDeckQueue:[],battleHandSlots:[],battleDiscardPile:[],nextBattleCardId:1,battleDrawCount:0,energyLockTimer:0,AF333_TIMING:{energy:{start:2,capStart:2}},window:{}};
 vm.createContext(c);vm.runInContext(p.helper+p.build+p.engine,c);
 return c;
}
const roster=()=>[1,2,3,4].map(seat=>({seat,team:seat%2?'A':'B',commander:{userId:'user-'+seat,deck:types.slice(seat,seat+12)}}));
const config=()=>({modeId:'colossus',matchId:'test',seed:317,roster:roster()});
function prepare(conf=config()){const c=context(parts[1],317,types.slice(0,12));return c.window.AFPServerBattleEngine.prepareColossusSeats(conf);}
test('old and new actual deck builders preserve card identities, RNG and opening order across 1000 seeds',()=>{
 for(let seed=1;seed<=1000;seed++){const d=types.slice(seed%12,seed%12+12),a=context(parts[0],seed,d),b=context(parts[1],seed,d);a.buildBattleDeck();b.buildBattleDeck();for(const k of ['battleHandSlots','battleDeckQueue','battleCardMap','nextBattleCardId','energyLockTimer'])assert.deepEqual(copy(a[k]),copy(b[k]));assert.equal(a.af330Rand(),b.af330Rand());}
});
test('four independent seat hands, queues and energy start at existing 2/2, no shared references',()=>{
 const x=prepare();assert.deepEqual(copy(x.map(p=>p.seat)),[1,2,3,4]);assert.deepEqual(copy(x.map(p=>p.team)),['A','B','A','B']);for(const p of x){assert.equal(p.hand.length,5);assert.equal(p.queue.length,7);assert.equal(p.energy,2);assert.equal(p.energyCap,2);assert.equal(new Set([...p.hand,...p.queue]).size,12);assert(p.hand.filter(id=>cost(p.cards[id].type)<=2).length>=2);}
 const before=copy(x.slice(1));x[0].energy=0;x[0].hand.pop();x[0].cards[x[0].queue[0]].type='changed';assert.deepEqual(copy(x.slice(1)),before);
});
test('same match seed and roster deterministically produce independent decks regardless of arrival order',()=>{const a=config(),b=config();b.roster.reverse();assert.deepEqual(copy(prepare(a)),copy(prepare(b)));});
test('invalid account, seat, team, unknown cards and excessive duplicate copies fail before preparation',()=>{
 for(const mutate of [c=>c.roster[0]=null,c=>c.roster[1].seat=1,c=>c.roster[1].team='A',c=>c.roster[1].commander.userId=c.roster[0].commander.userId,c=>c.roster[0].commander.deck.pop(),c=>c.roster[0].commander.deck[0]='unknown',c=>c.roster[0].commander.deck.fill('card_23'),c=>c.seed=0]){const a=config();mutate(a);assert.throws(()=>prepare(a),/invalid_colossus_/);}
});
