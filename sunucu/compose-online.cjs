const fs=require('node:fs'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const hash=s=>crypto.createHash('sha256').update(s).digest('hex');
function compose(s){
 assert.equal(hash(s),'345b71040e8859850ba5beacf18626a6066fb2fdb05974b0d9683eb3571b9393');
 const edit=(a,b)=>{assert.equal(s.split(a).length,2,a);s=s.replace(a,()=>b)};
 edit("const commander=api.commanderSnapshot();","const commander=api.commanderSnapshot();if(!referee&&commander)delete commander.userId; // template only, accounts are assigned by the authenticated server");
 const anchor='window.AFPModeNetworkV1=Object.freeze({';
 edit(anchor,fs.readFileSync(__dirname+'/kolosus/client.js','utf8')+'\n'+anchor);
 edit("if(partySize!==2)throw new Error('Bu sürümde", "if(partySize!==2&&!(partySize===4&&modeId==='colossus'))throw new Error('Bu sürümde");
 edit('socket=new WebSocket(url);\n     socket.onmessage=e=>','socket=typeof url==="string"?new WebSocket(url):url;\n     socket.onmessage=e=>');
 edit('return {connect,drop:()=>socket.close(),play(lane){',`return {connect,abort(){if(!finished){finished=true;endGame(null,'Bağlantı kesildi.',{suppressRewards:true,__onlineAuthoritative:true,__colossusFinal:true})}},drop:()=>socket.close(),play(lane){`);
 edit('data-act="colossus-start">','data-act="colossus-four">KOLOSUS 2v2 · ÖDÜLSÜZ</button><button class="afpce-action" data-act="colossus-start">');
 edit("if(act==='colossus-start'){","if(act==='colossus-four'){await window.afpJoinFour(status,close);return;}if(act==='colossus-start'){");
 edit("if(e.target.closest('.afpce-close')){close();return;}","if(e.target.closest('.afpce-close')){window.afpCancelFour?.();close();return;}");
 edit('let fourSocket=null;','let fourSocket=null;window.afpCancelFour=()=>{if(fourSocket){fourSocket.cancelled=true;fourSocket.close();fourSocket=null}};');
 return s;
}
module.exports=compose;
if(require.main===module){
 const s=compose(fs.readFileSync(process.argv[2],'utf8'));
 fs.writeFileSync(process.argv[3],s,{flag:'wx',mode:0o600});
 console.log(hash(s));
}
