from pathlib import Path
import asyncio, json, sys, hashlib
from websockets.asyncio.server import serve

async def run(html, scenario):
    active={}; attempts=0; action_count=0; ready=set(); errors=[]
    async def handler(ws):
        nonlocal attempts,action_count
        uid=None
        try:
            async for raw in ws:
                msg=json.loads(raw); typ=msg['type']
                async def send(kind,**kw):
                    await ws.send(json.dumps(dict(type=kind,protocolVersion=1,modeId='arena',**kw)))
                if typ=='hello':
                    uid=msg['accessToken']; assert uid in ('fixture-one','fixture-two');active[uid]=ws
                    await send('match_found',roomId='qa-room',seat=1 if uid.endswith('one') else 2)
                elif typ=='ready':
                    ready.add(uid)
                    if len(ready)==2:
                        await active['fixture-one'].close(code=1011,reason='qa cut')
                elif typ=='rejoin':
                    assert msg['roomId']=='qa-room';assert msg['accessToken']=='fixture-one';uid=msg['accessToken'];attempts+=1
                    if attempts==1 and scenario!='normal':
                        await send('rejoin_ok',roomId='other-room' if scenario=='room' else 'qa-room',seat=2 if scenario=='seat' else 1)
                    else:
                        active[uid]=ws;await send('rejoin_ok',roomId='qa-room',seat=1)
                elif typ=='action':
                    assert uid=='fixture-one' and active[uid] is ws
                    action_count+=1
                    await active['fixture-two'].send(json.dumps(dict(type='battle_action',protocolVersion=1,modeId='arena',seq=action_count,actionType=msg['actionType'],payload=msg['payload'])))
                elif typ=='ping': pass
                else: raise AssertionError(typ)
        except Exception as e:
            if not str(e).startswith(('received 1000','sent 1011','received 1011')): errors.append(repr(e))
    async with serve(handler,'127.0.0.1',0) as server:
        port=server.sockets[0].getsockname()[1]
        proc=await asyncio.create_subprocess_exec('node',str(Path(__file__).with_name('wire-client.cjs')),str(html),f'ws://127.0.0.1:{port}',scenario,stdout=asyncio.subprocess.PIPE,stderr=asyncio.subprocess.PIPE)
        try: out,err=await asyncio.wait_for(proc.communicate(),timeout=15)
        except TimeoutError: proc.kill();await proc.wait(); return {'scenario':scenario,'pass':False,'error':'timeout'}
        ok=proc.returncode==0 and not errors and action_count==1 and attempts==(1 if scenario=='normal' else 2)
        return dict(scenario=scenario,passed=ok,attempts=attempts,actions=action_count,stdout=out.decode().strip(),stderr=err.decode().strip(),server_errors=errors)

async def main():
    p=Path(sys.argv[1]); digest=hashlib.sha256(p.read_bytes()).hexdigest(); results=[]
    for s in ['normal','room','seat']:
        r=await run(p,s);results.append(r);print(json.dumps(r),flush=True)
    print(json.dumps(dict(sha256=digest,passed=sum(r.get('passed',False) for r in results),total=len(results))),flush=True)
    return int(not all(r.get('passed',False) for r in results))
if __name__=='__main__':sys.exit(asyncio.run(main()))
