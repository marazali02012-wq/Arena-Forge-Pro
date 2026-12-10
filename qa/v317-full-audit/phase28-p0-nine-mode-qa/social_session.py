#!/usr/bin/env python3
"""Isolated social RPC account-affinity fix, based on exact merged Phase 28."""
import argparse, hashlib, json, re, subprocess, tempfile
from pathlib import Path
BASE='dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b'
START=b'async function rpc(name,args,retried){\n const s=await freshSession(false);'
END=b"if(!retried){await freshSession(true);return rpc(name,args,true);}"
NEW_START=b'async function rpc(name,args,retried,expectedUid){\n const uid=expectedUid??readSession()?.user.id;\n const s=await freshSession(false);\n if(uid!=null&&s.user.id!==uid)throw fail(\'STALE\');'
NEW_END=b"if(!retried){const refreshed=await freshSession(true);if(refreshed.user.id!==s.user.id)throw fail('STALE');return rpc(name,args,true,s.user.id);}"

def sha(b): return hashlib.sha256(b).hexdigest()
def require(ok,why):
    if not ok: raise ValueError(why)
def replace(b,a,z):
    require(b.count(a)==1 and z not in b,'anchor mismatch');return b.replace(a,z,1)
def build(b):
    require(sha(b)==BASE,'wrong base')
    out=replace(replace(b,START,NEW_START),END,NEW_END)
    require(replace(replace(out,NEW_END,END),NEW_START,START)==b,'rollback mismatch')
    return out

def extract(b):
    a=b.index(b'async function rpc(name,args,retried');z=b.index(b'/* ---------- oyundan okunan',a)
    return b[a:z].decode('utf-8')

TEST=r'''
const A=require('node:assert/strict');
const source=process.argv[1];
const candidate=process.argv[2]==='candidate';
function create(opts){
 let uid='A',token='A-old',refresh=0,requests=[],responses=[...opts.responses];
 const SB_URL='https://example.invalid',SB_KEY='fixture';
 const readSession=()=>({user:{id:uid},access_token:token});
 const fail=code=>Object.assign(new Error(code),{code});
 const freshSession=async force=>{refresh++;if(opts.switchAt===refresh){uid='B';token='B-token';}else if(force)token=uid+'-new';return readSession();};
 const fetch=async(url,req)=>{requests.push({token:req.headers.Authorization,body:JSON.parse(req.body)});const status=responses.shift();if(!status)throw Error('unexpected request');if(opts.switchAfterFetch===requests.length){uid='B';token='B-token';}return {status,ok:status===200,json:async()=>status===200?{ok:true}:{code:'PGRST301',message:'JWT expired'}}};
 const rpc=eval('('+source.trim()+')');
 return {call:()=>rpc('afp_dm_send',{p_to:'synthetic',p_body:'fixture'}),requests};
}
(async()=>{
 const rows=[];
 for(const [label,opts,want,expected] of [
 ['normal',{responses:[200]},'OK',['Bearer A-old']],
 ['same account refresh',{responses:[401,200]},'OK',['Bearer A-old','Bearer A-new']],
 ['account changes during forced refresh',{responses:[401,200],switchAt:2},'STALE',['Bearer A-old']],
 ['account changes before retry send',{responses:[401,200],switchAt:3},'STALE',['Bearer A-old']],
 ['account changes during initial refresh',{responses:[200],switchAt:1},'STALE',[]],
 ['account changes while response pending',{responses:[200],switchAfterFetch:1},'STALE',['Bearer A-old']],
 ['second 401 no further retry',{responses:[401,401]},'AUTH',['Bearer A-old','Bearer A-new']]
 ]){
   const f=create(opts);let status;try{await f.call();status='OK'}catch(e){status=e.code||e.message}
   const tokens=f.requests.map(x=>x.token);const pass=status===want&&JSON.stringify(tokens)===JSON.stringify(expected);
   rows.push({label,status,tokens,pass});
 }
 console.log(JSON.stringify(rows));
 if(candidate)A.ok(rows.every(x=>x.pass));else A.deepEqual(rows.filter(x=>!x.pass).map(x=>x.label),['account changes during forced refresh','account changes before retry send','account changes during initial refresh']);
})().catch(e=>{console.error(e);process.exitCode=1});
'''

def test(base,out):
    # Actual source function under controlled, local synthetic session and transport.
    results={}
    for label,data in [('base',base),('candidate',out)]:
        r=subprocess.run(['node','-e',TEST,extract(data),label],capture_output=True,text=True,check=True)
        results[label]=json.loads(r.stdout)
    # Full changed script syntax; unrelated script blocks stay identical.
    pat=rb'<script\b([^>]*)>(.*?)</script\s*>'
    a,b=re.findall(pat,base,re.I|re.S),re.findall(pat,out,re.I|re.S)
    require(len(a)==len(b),'script count changed')
    changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
    require(len(changed)==1,'unexpected script change')
    i=changed[0];require(a[i][0]==b[i][0] and replace(replace(a[i][1],START,NEW_START),END,NEW_END)==b[i][1],'unexpected script scope')
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'social.js';p.write_bytes(b[i][1]);subprocess.run(['node','--check',str(p)],check=True,capture_output=True)
    return {'base_sha256':sha(base),'candidate_sha256':sha(out),'bytes':len(out),'script_count':len(a),'changed_script':i,'syntax':'PASS','rollback':'BYTE_IDENTICAL','tests':results,'scope':'controlled source test; no live account or natural UI test','release_approved':False}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);args=p.parse_args()
    base=args.source.read_bytes();out=build(base);report=test(base,out)
    with args.output.open('xb') as f:f.write(out)
    print(json.dumps(report,indent=2))
