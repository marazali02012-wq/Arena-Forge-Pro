#!/usr/bin/env python3
"""Guard social profile publication and legacy trophy seed against account switches."""
import argparse, hashlib
from pathlib import Path
BASE='a0ebe7da927b7ad358116b6f4578a3f4b0cf4da50bdd8539b38d85d53eca352d'
OLD=b''' const s=readSession();if(!s)throw fail('AUTH');
 if(!force&&me&&meUid===String(s.user.id))return me;
 const r=await rpc('afp_social_me',localProfile());
 me=r;meUid=String(s.user.id);await trophySeed(meUid);return me;'''
NEW=b''' const s=readSession();if(!s)throw fail('AUTH');
 const uid=s.user.id,epoch=stateSessionEpoch;
 if(!force&&me&&meUid===String(uid))return me;
 const r=await rpc('afp_social_me',localProfile(),false,uid);
 if(epoch!==stateSessionEpoch||readSession()?.user.id!==uid)throw fail('STALE');
 me=r;meUid=String(uid);await trophySeed(uid,epoch);
 if(epoch!==stateSessionEpoch||readSession()?.user.id!==uid)throw fail('STALE');
 return me;'''
OLD_SEED=b'''async function trophySeed(uid){
 try{const k='afpTrophySeed:'+uid;if(localStorage.getItem(k))return;
  const p=window.profile;const t=p&&Number.isFinite(+p.trophies)?Math.max(0,Math.floor(+p.trophies)):0;
  const row=await rpc('afp_trophy_seed_me',{p_claimed:t});localStorage.setItem(k,'1');
  if(meUid===uid&&Number.isInteger(row?.trophies))me.trophies=row.trophies;
 }catch(_){}
}'''
NEW_SEED=b'''async function trophySeed(uid,epoch){
 try{if(epoch!==stateSessionEpoch||readSession()?.user.id!==uid)return;
  const k='afpTrophySeed:'+uid;if(localStorage.getItem(k))return;
  const p=window.profile;const t=p&&Number.isFinite(+p.trophies)?Math.max(0,Math.floor(+p.trophies)):0;
  const row=await rpc('afp_trophy_seed_me',{p_claimed:t},false,uid);
  if(epoch!==stateSessionEpoch||readSession()?.user.id!==uid)return;
  localStorage.setItem(k,'1');
  if(me&&meUid===String(uid)&&Number.isInteger(row?.trophies))me.trophies=row.trophies;
 }catch(_){}
}'''
EDITS=((OLD,NEW),(OLD_SEED,NEW_SEED))
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,why):
    if not ok:raise ValueError(why)
def swap(b,edits):
    for a,z in edits:
        need(b.count(a)==1 and z not in b,'anchor mismatch');b=b.replace(a,z,1)
    return b
def build(b):
    need(sha(b)==BASE,'wrong base');z=swap(b,EDITS)
    need(swap(z,[(x,a) for a,x in reversed(EDITS)])==b,'rollback failed');return z
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args();z=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(z)
    print(sha(z))
