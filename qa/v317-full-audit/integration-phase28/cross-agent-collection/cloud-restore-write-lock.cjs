'use strict';
// Apply after Astra reset-cloud-guard. Keep the old in-memory profile from
// replacing an accepted cloud restore before the new document boots.
const edits=[
 ["    requireSameUid(loginUid);\n    const priorOwner=localOwner();\n    if(priorOwner!==loginUid)keepSourceSnapshot(priorOwner);\n    const local=localStorage.getItem(PROFILE_KEY);",`    requireSameUid(loginUid);
    if(!afpCanManualProfileWrite())throw new Error('Hesap kaydı korumada; önce yenile.');
    const priorOwner=localOwner();
    const local=localStorage.getItem(PROFILE_KEY);
    af3259ProfileWriteLocked=true;
    try{
    if(priorOwner!==loginUid)keepSourceSnapshot(priorOwner);`],
 ["    setTimeout(()=>location.reload(),500);\n  }\n  async function logout(){",`    setTimeout(()=>location.reload(),500);
    }catch(e){
      // Only unlock if the active profile was not replaced. If storage failed
      // after the replacement, fail closed until the new document boots.
      try{if(localStorage.getItem(PROFILE_KEY)===local)af3259ProfileWriteLocked=false;}catch(_){}
      throw e;
    }
  }
  async function logout(){`],
 ["function sameAccount(uid){const s=getSession();return !!(","function sameAccount(uid){const s=getSession();return !!(!af3259ProfileWriteLocked&&"],
 ["async function sync(){if(localStorage.getItem('afpCloudAutoSyncV1')!=='1')return;","async function sync(){if(af3259ProfileWriteLocked||localStorage.getItem('afpCloudAutoSyncV1')!=='1')return;"],
 ["    requireSameUid(loginUid);\n    /* Make an independent copy before claiming a guest save", "    requireSameUid(loginUid);\n    if(!afpCanManualProfileWrite())throw new Error('Hesap kaydı korumada; önce yenile.');\n    /* Make an independent copy before claiming a guest save"]
];
module.exports={edits};
