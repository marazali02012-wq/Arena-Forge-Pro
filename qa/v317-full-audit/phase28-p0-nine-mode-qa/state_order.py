#!/usr/bin/env python3
"""Keep late social-state responses from overwriting a newer accepted response."""
import argparse, hashlib, json, re, subprocess, tempfile
from pathlib import Path
BASE='49cb102bdf54401edf74e495e39fdfa1fc11974a0c4c46a76e7f7106e3cd05d8'
OLD=b"""async function loadState(){
 state=await rpc('afp_social_state',{});"""
NEW=b"""let stateRequestSeq=0,stateAppliedSeq=0;
async function loadState(){
 const seq=++stateRequestSeq,next=await rpc('afp_social_state',{});
 if(seq<stateAppliedSeq)return state;
 stateAppliedSeq=seq;state=next;"""
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,why):
    if not ok:raise ValueError(why)
def build(b):
    need(sha(b)==BASE,'wrong base')
    need(b.count(OLD)==1 and NEW not in b,'anchor mismatch')
    z=b.replace(OLD,NEW,1)
    need(z.replace(NEW,OLD,1)==b,'rollback mismatch')
    return z

def extract(b):
    a=b.index(NEW if NEW in b else OLD);z=b.index(b'/* ---------- aray\xc3\xbcz ---------- */',a)
    return b[a:z].decode()

TEST=r'''
const A=require('node:assert/strict');
const source=process.argv[1];
function fixture(){
 let state={friends:[{user_id:'old',nickname:'Old',unread:1}],unread:1},dmWith=state.friends[0],clears=0;
 const pending=[];
 const rpc=()=>new Promise((resolve,reject)=>pending.push({resolve,reject}));
 const clearDmSelection=()=>{dmWith=null;clears++;};
 const run=new Function('rpc','clearExternal',`let state={friends:[{user_id:'old',nickname:'Old',unread:1}],unread:1},dmWith=state.friends[0];const clearDmSelection=()=>{dmWith=null;clearExternal();};${source};return {loadState,read:()=>({state,dmWith})};`)(rpc,()=>{clears++});
 return {...run,pending,clears:()=>clears};
}
const row=(name,unread)=>({friends:[{user_id:'old',nickname:name,unread}],unread});
(async()=>{
 const results=[];
 async function check(label,fn){try{await fn();results.push({label,pass:true})}catch(e){results.push({label,pass:false,error:e.message})}}
 await check('removed friend must not return from older response',async()=>{const f=fixture();const a=f.loadState(),b=f.loadState();f.pending[1].resolve({friends:[],unread:0});await b;f.pending[0].resolve(row('Old',1));await a;A.equal(f.read().state.friends.length,0);A.equal(f.read().dmWith,null);A.equal(f.clears(),1)});
 await check('unread and nickname remain newest',async()=>{const f=fixture();const a=f.loadState(),b=f.loadState();f.pending[1].resolve(row('New',0));await b;f.pending[0].resolve(row('Old',8));await a;A.equal(f.read().state.unread,0);A.equal(f.read().dmWith.nickname,'New')});
 await check('in-order responses remain valid',async()=>{const f=fixture();const a=f.loadState(),b=f.loadState();f.pending[0].resolve(row('First',1));await a;A.equal(f.read().dmWith.nickname,'First');f.pending[1].resolve(row('Second',2));await b;A.equal(f.read().dmWith.nickname,'Second')});
 await check('failed newer request does not discard older success',async()=>{const f=fixture();const a=f.loadState(),b=f.loadState();f.pending[1].reject(Error('NET'));await A.rejects(b,/NET/);f.pending[0].resolve(row('Available',3));await a;A.equal(f.read().state.unread,3)});
 await check('three requests preserve most recent successful snapshot',async()=>{const f=fixture();const a=f.loadState(),b=f.loadState(),c=f.loadState();f.pending[1].resolve(row('Middle',2));await b;f.pending[2].resolve(row('Latest',3));await c;f.pending[0].resolve(row('First',1));await a;A.equal(f.read().state.unread,3)});
 console.log(JSON.stringify(results));
})().catch(e=>{console.error(e);process.exitCode=1});
'''
def test(base,out):
    results={}
    for label,data in [('before',base),('after',out)]:
        r=subprocess.run(['node','-e',TEST,extract(data)],capture_output=True,text=True,check=True)
        results[label]=json.loads(r.stdout)
    need([x['pass'] for x in results['before']]==[False,False,True,True,False],'unexpected baseline')
    need(all(x['pass'] for x in results['after']),'candidate regression')
    pat=rb'<script\b([^>]*)>(.*?)</script\s*>'
    a,b=re.findall(pat,base,re.I|re.S),re.findall(pat,out,re.I|re.S)
    need(len(a)==len(b),'script count changed')
    delta=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y];need(len(delta)==1,'unexpected delta')
    i=delta[0];need(a[i][0]==b[i][0] and a[i][1].replace(OLD,NEW,1)==b[i][1],'script scope changed')
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)/'social.js';p.write_bytes(b[i][1]);subprocess.run(['node','--check',str(p)],check=True,capture_output=True)
    return {'base_sha256':sha(base),'candidate_sha256':sha(out),'script_count':len(a),'changed_script':i,'rollback':'BYTE_IDENTICAL','syntax':'PASS','tests':results,'scope':'controlled source and synthetic asynchronous responses; not live or GUI','release_approved':False}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args();b=a.source.read_bytes();z=build(b);report=test(b,z)
    with a.output.open('xb') as f:f.write(z)
    print(json.dumps(report,indent=2))
