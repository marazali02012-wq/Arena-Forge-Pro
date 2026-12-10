#!/usr/bin/env python3
"""Reject old social snapshots after an account/session change at the RPC caller boundary."""
import argparse, hashlib, json, re, subprocess, tempfile
from pathlib import Path
BASE='8cc8070c4065e198e492dcf17657def738ba401f03b364e5927b1a51eb02ed2d'
OLD=b"""let stateRequestSeq=0,stateAppliedSeq=0;
async function loadState(){
 const seq=++stateRequestSeq,next=await rpc('afp_social_state',{});"""
NEW=b"""let stateRequestSeq=0,stateAppliedSeq=0,stateSessionEpoch=0;
async function loadState(){
 const uid=readSession()?.user.id,epoch=stateSessionEpoch;
 if(uid==null)throw fail('AUTH');
 const seq=++stateRequestSeq,next=await rpc('afp_social_state',{});
 if(epoch!==stateSessionEpoch||readSession()?.user.id!==uid)throw fail('STALE');"""
EVENT=b"window.addEventListener('afpSupabaseSessionChanged',()=>{bgAuthDead=false;const s=readSession();if(!s||String(s.user.id)!==meUid){me=null;meUid='';state=null;baseline=null;"
EVENT_NEW=EVENT.replace(b'{me=null;',b'{stateSessionEpoch++;me=null;',1)

def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,why):
    if not ok:raise ValueError(why)
def swap(data,a,b):
    need(data.count(a)==1 and b not in data,'anchor mismatch');return data.replace(a,b,1)
def build(base):
    need(sha(base)==BASE,'wrong base')
    candidate=swap(swap(base,OLD,NEW),EVENT,EVENT_NEW)
    need(swap(swap(candidate,EVENT_NEW,EVENT),NEW,OLD)==base,'rollback mismatch')
    return candidate

def extract(data):
    a=data.index(b'async function rpc(name,args,retried');z=data.index(b'/* ---------- oyundan okunan',a)
    c=data.index(b'let stateRequestSeq=');d=data.index(b'/* ---------- aray\xc3\xbcz ---------- */',c)
    e=data.index(b"window.addEventListener('afpSupabaseSessionChanged',()=>{bgAuthDead=false;");f=data.index(b'\n',e)
    return (data[a:z]+data[c:d]+data[e:f]).decode()

TEST=r'''
const A=require('node:assert/strict');
const source=process.argv[1];
const row=n=>({friends:[{user_id:n,nickname:n}],unread:1});
function fixture(){
 let uid='A',listener,requests=[],waiters=[];
 const readSession=()=>uid?{user:{id:uid},access_token:uid+'-token'}:null;
 const fail=code=>Object.assign(Error(code),{code});
 const freshSession=async()=>{const s=readSession();if(!s)throw fail('AUTH');return s};
 const fetch=async()=>({ok:true,status:200,json:()=>new Promise(resolve=>{requests.push(resolve);waiters.shift()?.();})});
 const window={addEventListener:(name,fn)=>{A.equal(name,'afpSupabaseSessionChanged');listener=fn;}};
 const code=`let state=null,dmWith=null,me={nickname:'A'},meUid='A',baseline=null,bgAuthDead=false,worldGeneration=0,worldRows=[],worldLast=0,worldLoaded=false,rankSeq=0,rankCache={},rankAt={},openFlag=false;
 const SB_URL='https://example.invalid',SB_KEY='fixture',clearDmSelection=()=>{dmWith=null},updateBadge=()=>{},start=()=>{},bgTick=()=>{},setTimeout=()=>null;
 ${source};return {loadState,read:()=>state};`;
 const api=new Function('readSession','fail','freshSession','fetch','window',code)(readSession,fail,freshSession,fetch,window);
 const change=n=>{uid=n;listener()};
 async function begin(){const index=requests.length;const p=api.loadState();await new Promise(resolve=>{if(requests.length>index)resolve();else waiters.push(resolve)});return {p,resolve:requests[index]};}
 const complete=async(q,value,changeFn)=>{q.resolve(value);if(changeFn)queueMicrotask(changeFn);try{await q.p;return 'OK'}catch(e){return e.code||e.message}};
 return {...api,change,begin,complete};
}
(async()=>{
 const results=[];
 async function check(label,fn){try{await fn();results.push({label,pass:true})}catch(e){results.push({label,pass:false,error:e.message})}}
 await check('ordinary response',async()=>{const f=fixture(),q=await f.begin();A.equal(await f.complete(q,row('A-friend')),'OK');A.equal(f.read().friends[0].user_id,'A-friend')});
 await check('account switch after RPC response check',async()=>{const f=fixture(),q=await f.begin();A.equal(await f.complete(q,row('A-friend'),()=>f.change('B')),'STALE');A.equal(f.read(),null)});
 await check('logout after RPC response check',async()=>{const f=fixture(),q=await f.begin();A.equal(await f.complete(q,row('A-friend'),()=>f.change(null)),'STALE');A.equal(f.read(),null)});
 await check('A-B-A session reset invalidates pending old request',async()=>{const f=fixture(),q=await f.begin();A.equal(await f.complete(q,row('old'),()=>{f.change('B');f.change('A')}),'STALE');A.equal(f.read(),null)});
 await check('same account refresh retains valid response',async()=>{const f=fixture(),q=await f.begin();A.equal(await f.complete(q,row('A-friend'),()=>f.change('A')),'OK');A.equal(f.read().friends[0].user_id,'A-friend')});
 await check('new account can load after rejected old response',async()=>{const f=fixture(),q=await f.begin();A.equal(await f.complete(q,row('A-friend'),()=>f.change('B')),'STALE');const r=await f.begin();A.equal(await f.complete(r,row('B-friend')),'OK');A.equal(f.read().friends[0].user_id,'B-friend')});
 await check('earlier RPC account check still protects pending response',async()=>{const f=fixture(),q=await f.begin();f.change('B');A.equal(await f.complete(q,row('A-friend')),'STALE');A.equal(f.read(),null)});
 console.log(JSON.stringify(results));
})().catch(e=>{console.error(e);process.exitCode=1});
'''

def test(base,candidate):
    results={}
    for name,data in [('before',base),('after',candidate)]:
        p=subprocess.run(['node','-e',TEST,extract(data)],capture_output=True,text=True,check=True,timeout=20)
        results[name]=json.loads(p.stdout)
    need([r['pass'] for r in results['before']]==[True,False,False,False,True,False,True],'unexpected baseline')
    need(all(r['pass'] for r in results['after']),'candidate regression')
    pat=rb'<script\b([^>]*)>(.*?)</script\s*>'
    a,b=re.findall(pat,base,re.I|re.S),re.findall(pat,candidate,re.I|re.S)
    need(len(a)==len(b),'script count changed')
    delta=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y];need(len(delta)==1,'unexpected script delta')
    i=delta[0];need(a[i][0]==b[i][0] and swap(swap(a[i][1],OLD,NEW),EVENT,EVENT_NEW)==b[i][1],'unexpected scope')
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)/'social.js';p.write_bytes(b[i][1]);subprocess.run(['node','--check',str(p)],check=True,capture_output=True)
    return {'base_sha256':sha(base),'candidate_sha256':sha(candidate),'script_count':len(a),'changed_script':i,'rollback':'BYTE_IDENTICAL','syntax':'PASS','results':results,'scope':'real source functions, synthetic transport and session events; not live/UI','release_approved':False}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args();b=a.source.read_bytes();z=build(b);report=test(b,z)
    with a.output.open('xb') as f:f.write(z)
    print(json.dumps(report,indent=2))
