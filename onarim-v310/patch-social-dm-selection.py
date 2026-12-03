"""V310 stage 06 candidate: reconcile private message drafts with their peer."""
import argparse
import hashlib
from pathlib import Path
SOURCE_SHA256="a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf"
PATCHES=(
    ("async function loadState(){state=await rpc('afp_social_state',{});return state;}", """async function loadState(){
 state=await rpc('afp_social_state',{});
 if(dmWith){
  const updated=state.friends.find(f=>f.user_id===dmWith.user_id);
  if(updated)dmWith=updated;else clearDmSelection();
 }
 return state;
}"""),
    ("async function openDm(uid){\n const f=state&&state.friends.find(x=>x.user_id===uid);if(!f)return;\n", """function clearDmSelection(){
 dmWith=null;dmRows=[];dmLast=0;dmGeneration++;
 if(root)$('#dmForm input').value='';
}
async function openDm(uid){
 const f=state&&state.friends.find(x=>x.user_id===uid);if(!f)return;
 if(dmWith?.user_id!==uid)clearDmSelection();
"""),
    ("if(dmWith&&dmWith.user_id===uid)dmWith=null;await refreshState();","if(dmWith&&dmWith.user_id===uid)clearDmSelection();await refreshState();"),
    ("if(dmWith&&dmWith.user_id===uid)dmWith=null;\n   worldRows=","if(dmWith&&dmWith.user_id===uid)clearDmSelection();\n   worldRows="),
    ("baseline=null;dmWith=null;dmGeneration++;worldGeneration++;","baseline=null;clearDmSelection();worldGeneration++;"),
)
def apply(payload):
    if hashlib.sha256(payload).hexdigest()!=SOURCE_SHA256:
        raise ValueError("Patch only applies to the verified 06 baseline")
    revised=payload
    for old,new in PATCHES:
        a,b=old.encode(),new.encode()
        if revised.count(a)!=1:raise ValueError("Source anchor does not match exactly once")
        revised=revised.replace(a,b,1)
    restored=revised
    for old,new in reversed(PATCHES):
        a,b=old.encode(),new.encode()
        if restored.count(b)!=1:raise ValueError("Reverse anchor mismatch")
        restored=restored.replace(b,a,1)
    if restored!=payload:raise ValueError("Reverse integrity check failed")
    return revised
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args()
    if a.output.exists():p.error("Write to a fresh candidate path")
    out=apply(a.source.read_bytes())
    a.output.write_bytes(out)
    print(hashlib.sha256(out).hexdigest())
