'''Local isolated socket fixture. Token map is ephemeral, never production auth. Requires websockets 16.0 and Node 22+.'''
import asyncio,json,secrets,sys,os
from pathlib import Path
from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosed

async def main(html, browser=None):
    script=Path(__file__).with_suffix('.cjs')
    env={**os.environ,'EXACT_HTML':str(Path(html).resolve())}
    worker=await asyncio.create_subprocess_exec('node',str(script),'worker',env=env,stdin=asyncio.subprocess.PIPE,stdout=asyncio.subprocess.PIPE)
    tokens=[secrets.token_hex(16) for _ in range(4)];users=['a1','a2','b1','b2'];sockets={};lock=asyncio.Lock();counter=0;commands=0;errors=[]
    async def rpc(**msg):
        worker.stdin.write((json.dumps(msg)+'\n').encode());await worker.stdin.drain()
        return json.loads(await worker.stdout.readline())
    async def deliver(result):
        if result['error']:raise RuntimeError(result['error'])
        for e in result['events']:
            ws=sockets.get(e['socket'])
            if ws and ws.state.name=='OPEN':
                try:await ws.send(json.dumps(e['frame']))
                except Exception as ex:
                    if ws.state.name=='OPEN':raise ex
    async def tick_to_result():
        while True:
            async with lock:
                r=await rpc(op='advance')
                await deliver(r)
            if r['phase']=='ended':
                return
            await asyncio.sleep(.06)
    battle=None
    async def handler(ws):
        nonlocal counter,commands,battle
        counter+=1;sid=str(counter);attached=False
        try:
            raw=await asyncio.wait_for(ws.recv(),5);msg=json.loads(raw)
            if msg.get('type')!='join' or msg.get('roomId')!='wire-pilot' or msg.get('token') not in tokens or msg.get('seat')!=tokens.index(msg['token'])+1:
                await ws.send('{"type":"join_rejected"}');return
            async with lock:
                sockets[sid]=ws
                r=await rpc(op='connect',socket=sid,user=users[tokens.index(msg['token'])],cursor=msg['cursor'],resume=msg.get('resume') is True)
                if r['error']:
                    await ws.send('{"type":"join_rejected"}');return
                attached=True;await deliver(r)
            async for raw in ws:
                m=json.loads(raw)
                async with lock:
                    r=await rpc(op='receive',socket=sid,message=m)
                    if r['error']:
                        await ws.send(json.dumps({'type':'command_rejected','code':r['error']}));continue
                    await deliver(r)
                    if m.get('type')=='command':
                        commands+=1
                        if commands==4:
                            if browser:
                                battle=asyncio.create_task(tick_to_result())
                            else:
                                end=await rpc(op='finish');await deliver(end)
        except ConnectionClosed as ex:
            if ex.rcvd is None or ex.rcvd.code not in (1000,1001,4000):
                errors.append(str(ex))
        except Exception as ex:errors.append(str(ex))
        finally:
            async with lock:
                sockets.pop(sid,None)
                if attached:await deliver(await rpc(op='disconnect',socket=sid))
    try:
        async with serve(handler,'127.0.0.1',0) as server:
            endpoint='ws://127.0.0.1:'+str(server.sockets[0].getsockname()[1])
            cmd=([sys.executable,str(Path(__file__).with_name('colossus-browser.audit.py')),browser,endpoint,json.dumps(tokens)]
                 if browser else ['node',str(script),endpoint,json.dumps(tokens)])
            proc=await asyncio.create_subprocess_exec(*cmd,env=env,stdout=asyncio.subprocess.PIPE,stderr=asyncio.subprocess.PIPE)
            try:out,err=await asyncio.wait_for(proc.communicate(),100 if browser else 40)
            except TimeoutError:proc.kill();await proc.wait();raise
            if battle:
                await battle
            print(out.decode(),end='');print(err.decode(),end='');print(json.dumps({'acceptedCommands':commands,'errors':errors,'exit':proc.returncode}))
            assert proc.returncode==0 and commands==4 and not errors
    finally:
        worker.terminate();await worker.wait()
if __name__=='__main__':asyncio.run(main(*sys.argv[1:]))
