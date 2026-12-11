'use strict';
// Real subprocess and trusted QA control pipe, not a production authentication test.
const {test}=require('node:test'),a=require('node:assert/strict');
const {spawnSync}=require('node:child_process'),{join}=require('node:path');
const deck=Array.from({length:12},(_,i)=>'card'+i);
const connect=(n)=>({op:'connect',socket:'s'+n,id:'fixture-'+n,afterSequence:0});
const send=(socket,message)=>({op:'receive',socket,message});
const play=(socket,sequence)=>send(socket,{type:'command',sequence,data:{type:'play',lane:1,card:deck[0]}});
const start=[1,2,3,4].map(connect).concat([1,2,3,4].map(n=>send('s'+n,{type:'ready'})),[1,2,3,4].map(n=>send('s'+n,{type:'setup',data:{deck}})));
const resume=(socket,afterSequence)=>({op:'resume',socket,id:'fixture-4',afterSequence});
const disconnect=socket=>({op:'disconnect',socket});
function run(commands){
 const p=spawnSync(process.execPath,[join(__dirname,'transport-worker.cjs')],{input:commands.map(x=>JSON.stringify(x)).join('\n')+'\n',encoding:'utf8',timeout:5000});
 a.ifError(p.error);a.equal(p.status,0,p.stderr);a.equal(p.stderr,'');
 const out=p.stdout.trim().split('\n').map(JSON.parse);a.equal(out.length,commands.length);
 for(const r of out.slice(0,start.length))a.ok(r.events,r.error);
 return out.slice(start.length);
}
const frames=(r,type,socket)=>r.events.filter(x=>x.frame.type===type&&(!socket||x.socket===socket)).map(x=>x.frame);
test('overlapping resume through subprocess fences stale close, restores missing commands and preserves terminal',()=>{
 const result={winner:'A',reason:'control_target'};
 const out=run([...start,play('s4',1),play('s1',1),resume('new4',0),play('s4',2),disconnect('s4'),play('new4',1),play('new4',2),{op:'finish',result},{op:'finish',result},resume('after4',3),play('after4',3)]);
 a.equal(frames(out[2],'connection_replaced','s4').length,1);
 a.deepEqual(frames(out[2],'replay','new4').flatMap(x=>x.events.map(e=>e.serverSequence)),[1,2]);
 a.equal(frames(out[2],'rejoined','new4')[0].player.seat,4);
 a.equal(frames(out[2],'rejoined','new4')[0].player.lastSeq,1);
 a.equal(out[3].error,'not_connected');a.deepEqual(out[4].events,[]);
 a.equal(out[5].error,'invalid_sequence');a.equal(frames(out[6],'command').length,4);
 a.equal(frames(out[6],'command')[0].event.serverSequence,3);
 a.ok(!out[6].events.some(x=>x.socket==='s4'));
 a.equal(frames(out[7],'battle_end').length,4);
 a.ok(frames(out[7],'battle_end').every(x=>JSON.stringify(x.result)===JSON.stringify(result)));
 a.deepEqual(out[8].events,[]);
 a.deepEqual(frames(out[9],'battle_end','after4')[0].result,result);
 a.equal(out[10].error,'not_connected');
});
test('invalid resume does not evict and duplicate ordinary connect still rejected',()=>{
 const out=run([...start,play('s4',1),resume('new4',2),{...connect(4),socket:'duplicate'},play('s4',2),resume('new4',2),play('new4',3)]);
 a.equal(out[1].error,'invalid_replay_cursor');a.equal(out[2].error,'already_connected');
 a.equal(frames(out[3],'command')[0].event.serverSequence,2);
 a.equal(frames(out[4],'replay_end','new4')[0].through,2);
 a.equal(frames(out[5],'command')[0].event.serverSequence,3);
});
