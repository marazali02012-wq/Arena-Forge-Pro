'use strict';
function need(x,m){if(!x)throw Error(m);}
function cut(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i+1);need(i>=0&&j>i,'extract '+a);return s.slice(i,j);}
async function audit(original,wire,wireJournal,wireDurableJournal,wireRear){
 const base=wireDurableJournal(original,wire,wireJournal),full=wireRear(original,wire,wireJournal,wireDurableJournal);
 need(full.edits.length===54,'edits');new Function(full.source);
 let back=full.source;for(const [a,b] of [...full.edits].reverse()){need(back.split(b).length===2,'reverse');back=back.replace(b,a);}need(back===original,'reverse original');
 function cleaner(src){return new Function(cut(src,'const UNIT_STAT_LIMITS =','function cleanNet(')+'\nreturn cleanAction;')();}
 const old=cleaner(base.source),next=cleaner(full.source),checks=[];
 const p=(heroType,deployMode,x)=>({heroType,deployMode,x,lane:'1',level:1,energyAfter:3,energyCapAfter:5,cost:2,unitStats:{hp:100}});
 for(const card of ['af37_golge_suikastci','afn_toprak_yarici'])for(const x of [.13,.4,.52,.72,.87]){
  const input=p(card,'behind-enemy',String(x)),n=next('playCard',input,true);need(n.deployMode==='behind-enemy'&&n.x===x,'lost intent');
  let o;try{o=old('playCard',input,true);}catch(e){o=null;}
  need(x>.52?!o:o&&!('deployMode' in o),'RED lost rear');
  checks.push(card+'_'+x);
 }
 for(const [name,payload] of [['wrong_card',p('archer','behind-enemy',.4)],['low',p('af37_golge_suikastci','behind-enemy',.129)],['high',p('af37_golge_suikastci','behind-enemy',.871)],['normal_outside',p('archer','normal',.7)],['missing',p('archer',undefined,.3)],['wrong_mode',p('archer','anywhere',.3)]]){
  let rejected=false;try{next('playCard',payload,true);}catch(e){rejected=true;}need(rejected,name);checks.push('reject_'+name);
 }
 for(const [type,payload] of [['playCard',p('archer','normal',.3)],['moveCommander',{lane:'2'}],['castAbility',{lane:1,slot:0,x:.8}],['concede',{}]]){
  need(JSON.stringify(old(type,payload,false))===JSON.stringify(next(type,payload,false)),'ordinary behavior '+type);checks.push('ordinary_'+type);
 }
 need(next('playCard',p('archer','normal',.3),true).deployMode==='normal','normal journal');checks.push('explicit_normal');
 // Real handler's cleaner-to-journal-to-relay path with mocked sockets and append.
 const relayed=[],captured=[],sent=[],ws1={userId:'u1',roomId:'m'},ws2={userId:'u2',roomId:'m'};
 const room={id:'m',tournamentId:'t',modeId:'colossus',status:'started',clients:new Map([['u1',{seat:1,socket:ws1}],['u2',{seat:2,socket:ws2}]]),sockets:[ws1,ws2],lastActionAt:new Map(),actionSeq:0};
 const deps={activeRooms:new Map([['m',room]]),Date:{now:()=>10000},ACTIONS_PER_SECOND:12,send:(ws,type,payload)=>sent.push({type,payload}),ktJournal:{append:(r,frame)=>{captured.push(JSON.parse(JSON.stringify(frame)));return {ok:true};}},relayAction:(r,p,frame)=>relayed.push(frame),finishRoom:()=>{throw Error('unexpected finish');}};
 const handler=new Function(...Object.keys(deps),cut(full.source,'const UNIT_STAT_LIMITS =','function finalDigest(')+'\n'+cut(full.source,'async function handleMessage(',"wss.on('connection'")+'\nreturn handleMessage;')(...Object.values(deps));
 await handler(ws1,{type:'action',actionType:'playCard',payload:{...p('af37_golge_suikastci','behind-enemy',.75),_net:{seq:1}}});
 need(room.actionSeq===1&&captured.length===1&&relayed.length===1&&JSON.stringify(captured[0])===JSON.stringify(relayed[0])&&captured[0].payload.x===.75&&captured[0].payload.deployMode==='behind-enemy'&&sent.length===0,'relay capture');checks.push('actual_handler_journal_relay');
 return {checks,edits:full.edits.length,scope:'actual relay cleaner and action handler, mocked transport; no combat/visual acceptance'};
}
module.exports={audit};
if(require.main===module){const fs=require('node:fs'),crypto=require('node:crypto'),bytes=fs.readFileSync(process.argv[2]);need(crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')==='324d891a17a559e8013bcda0c88279010cd46fa1','wrong source');audit(bytes.toString('utf8'),require('./wire-server.cjs').wire,require('./journal-wire.cjs').wireJournal,require('./journal-storage-wire.cjs').wireDurableJournal,require('./rear-intent-wire.cjs').wireRear).then(r=>console.log(JSON.stringify(r,null,2))).catch(e=>{console.error(e);process.exitCode=1;});}
