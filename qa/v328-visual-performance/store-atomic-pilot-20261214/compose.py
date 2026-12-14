from pathlib import Path
import hashlib,re,subprocess,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='5e9a2524b430d49ef16a6f3de671847fa087ba798ebc500b8fc3e6baeff92c8a'
EDITS=[
(' function gApply(res,uid){\n', ''' // Local paid-delivery stamp travels atomically with the V19 balance, not in a separate key.
 function gLocalStamp(p,uid){const x=p&&p.afpV328PaidRevision;return x&&x.uid===uid&&Number.isSafeInteger(x.revision)&&x.revision>0?x.revision:0;}
 function gDiskProfile(){try{const p=JSON.parse(localStorage.getItem('arenaForgeProProfileV19')||'null');return p&&typeof p==='object'&&!Array.isArray(p)?p:null;}catch(_){return null;}}
 function gApply(res,uid){
'''),
("  if(!g||!GIDS.has(g.productId)||!Number.isSafeInteger(res.revision))return 'invalid';\n  const seen=gSeen(uid);", """  if(!g||!GIDS.has(g.productId)||!Number.isSafeInteger(res.revision)||res.revision<1)return 'invalid';
  if(account()?.id!==uid||typeof afpCanManualProfileWrite!=='function'||!afpCanManualProfileWrite())return 'cloud';
  if(typeof profile!=='object'||!profile)return 'cloud';
  const disk=gDiskProfile();if(!disk)return 'cloud';
  const seen=gSeen(uid);
  // If the main save succeeded but the last-seen write did not, never apply the delta again.
  if(Math.max(gLocalStamp(profile,uid),gLocalStamp(disk,uid))>=res.revision)return seen&&seen.revision>=res.revision?'already':'cloud';"""),
("  try{if(typeof saveProfile!=='function'||!saveProfile()){put();return 'cloud';}}catch(_){put();return 'cloud';}\n  try{localStorage.setItem('afpCloudLastSeenV1',JSON.stringify({...seen,revision:res.revision,coins:(Number(seen.coins)||0)+(g.seasonPass?0:Math.floor(+g.credits||0)),at:Date.now()}));}catch(_){}", """  profile.afpV328PaidRevision={uid,revision:res.revision};
  let saved=false;try{saved=typeof saveProfile==='function'&&saveProfile()===true;}catch(_){}
  const persisted=gDiskProfile();
  if(!persisted)return 'cloud'; // Unknown durable outcome: keep memory stamp, require restore.
  if(gLocalStamp(persisted,uid)!==res.revision){put();return 'cloud';}
  if(!saved)return 'cloud'; // Main write may have succeeded even when a later backup failed.
  try{const marker=JSON.stringify({...seen,revision:res.revision,coins:(Number(seen.coins)||0)+(g.seasonPass?0:Math.floor(+g.credits||0)),at:Date.now()});localStorage.setItem('afpCloudLastSeenV1',marker);if(localStorage.getItem('afpCloudLastSeenV1')!==marker)return 'cloud';}catch(_){return 'cloud';}"""),
("     drop=true;\n     const how=gApply(r,a.id);", "     drop=r.status==='DELIVERED'; // Retry Google finalization without another local grant.\n     const how=gApply(r,a.id);"),
("localStorage.setItem(PROFILE_KEY,JSON.stringify(remote));try{window.AFPSealProfile&&window.AFPSealProfile(JSON.stringify(remote));}catch(_){}", "const stampedRemote=JSON.stringify({...remote,afpV328PaidRevision:{uid:loginUid,revision:row.save_revision}});localStorage.setItem(PROFILE_KEY,stampedRemote);try{window.AFPSealProfile&&window.AFPSealProfile(stampedRemote);}catch(_){}"),
("save_data:p,created_at:session.user.created_at||new Date().toISOString()};", "save_data:{...p},created_at:session.user.created_at||new Date().toISOString()};delete row.save_data.afpV328PaidRevision;"),
("save_data:p,created_at:sess.user.created_at||new Date().toISOString()};", "save_data:{...p},created_at:sess.user.created_at||new Date().toISOString()};delete row.save_data.afpV328PaidRevision;")]
def apply(raw,edits):
 for a,b in edits:
  a,b=a.encode(),b.encode();assert raw.count(a)==1 ,a[:100];raw=raw.replace(a,b,1)
 return raw
if __name__=='__main__':
 raw=Path(sys.argv[1]).read_bytes();assert sha(raw)==BASE
 out=apply(raw,EDITS);assert apply(out,[(b,a) for a,b in reversed(EDITS)])==raw
 a,b=[list(re.finditer(rb'<script\b[^>]*>(.*?)</script\s*>',x,re.I|re.S)) for x in (raw,out)];assert len(a)==len(b)==116
 changes=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert 33 not in changes and 19 in changes
 for i in changes:subprocess.run(['node','--check'],input=b[i][1],check=True)
 assert b'const GROWTH_SALES=false;' in out
 with open(sys.argv[2],'xb') as f:f.write(out)
 print(sha(out),len(out),changes,'exact reverse')
