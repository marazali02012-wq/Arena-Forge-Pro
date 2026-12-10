// Read-only controlled regression. No WebSocket, credentials, production writes or desktop browser.
'use strict';
const {readFileSync}=require('node:fs');
const {createHash}=require('node:crypto');
const {runInNewContext}=require('node:vm');
const {deepStrictEqual,equal,ok}=require('node:assert/strict');
const path=process.argv[2];
const bytes=readFileSync(path);
const sha=createHash('sha256').update(bytes).digest('hex');
equal(sha,'d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b');
const h='function af36FillAllyHand(){';
const k='function af36FillHands(){';
const s='// Keep the follower\'s own deck cycling on accepted host time; do not advance opponent AI or spend energy here.';
const a=bytes.indexOf(h),b=bytes.indexOf(k),c=bytes.indexOf(s);
ok(a>=0 && b>a && c>=0);
for(const [needle, at] of [[h,a],[k,b],[s,c]])equal(bytes.indexOf(needle,at+1),-1);
const snippets={
  draw:bytes.subarray(a,bytes.indexOf('{const prevTick=tick;',b)).toString(),
  follower:bytes.subarray(c,bytes.indexOf('  finishAuthoritativeResult:',c)).toString(),
};
ok(snippets.follower.includes('try{af36FillAllyHand();}catch(_){}'));
ok(!snippets.follower.includes('af36FillHands()'));
function fixture(due=[3],oppDue=[2]){
  let hand=['a','b','c','d'],drawn=[],opp=0,paint=0;
  const deck=['e','f','g'];
  const ctx={elapsed:0,af264AllyDraws:due.slice(),af329:{drawAt:oppDue.slice()},drawBattleCard:()=>{const next=deck.shift();drawn.push(next);hand.push(next);},af329Draw:()=>{opp++;},renderBattleRoster:()=>{paint++;}};
  runInNewContext(snippets.draw,ctx);
  const read=()=>({hand:hand.slice(),drawn:drawn.slice(),opp,paint,due:ctx.af264AllyDraws.slice(),oppDue:ctx.af329.drawAt.slice()});
  return {ctx,read};
}
const cases=[];
const no=fixture();
no.ctx.elapsed=2.99;no.ctx.af36FillAllyHand();
deepStrictEqual(no.read(),{hand:['a','b','c','d'],drawn:[],opp:0,paint:0,due:[3],oppDue:[2]});
cases.push('Before accepted due time: 4 cards and pending draw unchanged');
const peer=fixture();
peer.ctx.elapsed=3;peer.ctx.af36FillAllyHand();peer.ctx.af36FillAllyHand();
deepStrictEqual(peer.read(),{hand:['a','b','c','d','e'],drawn:['e'],opp:0,paint:1,due:[],oppDue:[2]});
cases.push('Accepted follower time: 4 to 5, subsequent refresh does not draw again or process opponent');
const jump=fixture([3,6,9],[]);
jump.ctx.elapsed=6;jump.ctx.af36FillAllyHand();
deepStrictEqual(jump.read(),{hand:['a','b','c','d','e','f'],drawn:['e','f'],opp:0,paint:1,due:[9],oppDue:[]});
cases.push('Accepted time advances past two deadlines: processes only the two due entries with one roster refresh');
const host=fixture([3],[2,3.5]);
host.ctx.elapsed=3;host.ctx.af36FillHands();
deepStrictEqual(host.read(),{hand:['a','b','c','d','e'],drawn:['e'],opp:1,paint:1,due:[],oppDue:[3.5]});
cases.push('Authority path retains player and eligible opponent refresh');
console.log(JSON.stringify({sha256:sha,cases,passed:cases.length,scope:'exact source extraction, controlled inputs; not actual gameplay'},null,2));
