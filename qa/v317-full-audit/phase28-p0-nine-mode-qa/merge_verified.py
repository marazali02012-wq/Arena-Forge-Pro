#!/usr/bin/env python3
"""Isolated Phase 28 Campaign + Echo candidate. Source-level compatibility only."""
import argparse, hashlib, json, re, subprocess, tempfile
from pathlib import Path
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
CAMPAIGN='c46a15b7dc1571164b363bd5fbb7a45de2f96ced59ca45d32f0965dac6d1d92b'
ECHO='a23149d8e822ea215cb417c1a367172c2a1a9997b4a986532c854b800307ad6c'
A=b"function bindHud(){const hud=$('hud');if(!hud||hud.__afqvObs)return !!hud;live=hud.classList.contains('battle-live');\n hud.__afqvObs=new MutationObserver(()=>{const l=hud.classList.contains('battle-live');if(l&&!live){takeStart();wasPlaying=true;}live=l;});"
B=b"function bindHud(){const hud=$('hud');if(!hud||hud.__afqvObs)return !!hud;const active=()=>hud.classList.contains('battle-live')&&!hud.classList.contains('battle-ended');live=active();\n hud.__afqvObs=new MutationObserver(()=>{const l=active();if(l&&!live){takeStart();wasPlaying=true;}live=l;});"
C=b'#af203Choice{position:fixed;inset:0;z-index:2147483605;background:#05091ce8;display:flex;align-items:center;justify-content:center;padding:12px;color:#f9e8ff}'
D=C.replace(b'position:fixed;',b'position:fixed;top:0;right:0;bottom:0;left:0;',1)
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,msg):
    if not ok:raise ValueError(msg)
def swap(data,old,new):
    need(data.count(old)==1 and new not in data,'ambiguous patch anchor')
    return data.replace(old,new,1)
def build(base):
    need(sha(base)==BASE,'wrong base')
    s,e=swap(base,A,B),swap(base,C,D)
    need(sha(s)==CAMPAIGN and sha(e)==ECHO,'agent candidate identity mismatch')
    out=swap(s,C,D)
    need(out==swap(e,A,B),'patch order dependency')
    need(swap(swap(out,D,C),B,A)==base,'rollback mismatch')
    pat=rb'<script\b([^>]*)>(.*?)</script\s*>'
    a,b=re.findall(pat,base,re.I|re.S),re.findall(pat,out,re.I|re.S)
    need(len(a)==len(b),'script count changed')
    delta=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
    need(len(delta)==1,'unexpected script change')
    i=delta[0]
    need(a[i][0]==b[i][0] and swap(a[i][1],A,B)==b[i][1],'unexpected JS change')
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)/'changed.js';p.write_bytes(b[i][1]);subprocess.run(['node','--check',str(p)],check=True,capture_output=True)
    return out,{'base':BASE,'campaign':CAMPAIGN,'echo':ECHO,'combined':sha(out),'bytes':len(out),'script_count':len(a),'changed_scripts':delta,'syntax':'PASS','order_independent':True,'rollback':'BYTE_IDENTICAL','combined_natural_match':False,'physical_android':False,'release_approved':False}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('base',type=Path);p.add_argument('output',type=Path);args=p.parse_args()
    data,report=build(args.base.read_bytes())
    with args.output.open('xb') as f:f.write(data)
    print(json.dumps(report,indent=2))
