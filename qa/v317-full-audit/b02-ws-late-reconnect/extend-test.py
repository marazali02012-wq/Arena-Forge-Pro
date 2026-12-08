"""Test-only extension of the existing local flag-result fixture; no production endpoint."""
from pathlib import Path
import sys
source,out=map(Path,sys.argv[1:3])
s=source.read_text()
def once(old,new):
 global s
 assert s.count(old)==1
 s=s.replace(old,new)
once("const CASE = process.env.E2E_CASE || 'concede';","const CASE = 'flags';")
once("  require('../server.js');","  const serverFile=process.env.AFP_QA_VARIANT==='candidate'?'../candidate-server.js':'../server.js';\n  const listen=require('node:http').Server.prototype.listen;\n  require('node:http').Server.prototype.listen=function(port,host,...args){return listen.call(this,port,'127.0.0.1',...args);};\n  require(serverFile);")
once("    const P1 = mA.seat === 1 ? A : B, P2 = mA.seat === 1 ? B : A;","    const P1 = mA.seat === 1 ? A : B; let P2 = mA.seat === 1 ? B : A;")
once("    P1.send(report(1));P2.send(report(2));","""    const seat2Token = mB.seat===2?'B'.repeat(30):'A'.repeat(30);
    P2.ws.terminate();
    const grace=await P1.wait('peer_reconnecting');
    assert.ok(grace.graceMs>9000,'needs the actual reconnect window');
    P1.send(report(1));
    await new Promise(r=>setTimeout(r,8400));
    assert.equal(P1.inbox.filter(m=>m.type==='battle_result').length,0,'normal result must wait for reconnect inside grace');
    P2=await mk(seat2Token);t.after(()=>P2.ws.terminate());
    P2.send({type:'rejoin',roomId:mA.roomId,protocolVersion:1,buildId:'v3.60.26',accessToken:seat2Token,clientVersionCode:309});
    assert.equal((await P2.wait('rejoin_ok')).seat,2);
    await P1.wait('peer_rejoined');
    P2.send(report(2));""")
out.write_text(s)
