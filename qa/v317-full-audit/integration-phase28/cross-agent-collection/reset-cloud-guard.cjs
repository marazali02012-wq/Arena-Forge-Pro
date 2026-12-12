'use strict';
// After manual-profile-write-guard and local-reset-snapshot-guard. The account
// slot already persists the auto-sync preference. Restore or approved backup
// switches it back to '1'. Keep the last observed revision for conflict checks.
const edits=[
 ["af3259ProfileWriteLocked=true;try{const keys=[];",`af3259ProfileWriteLocked=true;try{const keys=[];
 localStorage.setItem('afpCloudAutoSyncV1','reset');
 if(localStorage.getItem('afpCloudAutoSyncV1')!=='reset')throw new Error('Bulut eşitleme durdurulamadı.');`],
 ["function sameAccount(uid){const s=getSession();return !!(s&&s.access_token", "function sameAccount(uid){const s=getSession();return !!(localStorage.getItem('afpCloudAutoSyncV1')==='1'&&s&&s.access_token"],
 ["if(reply.res.status===401){sess=await refreshSession(sess);reply=", "if(reply.res.status===401){sess=await refreshSession(sess);if(!sameAccount(row.user_id))return;reply="],
 ["if(head&&(Number(head.level)>row.level||", "if(head&&(localStorage.getItem('afpCloudAutoSyncV1')==='reset'||Number(head.level)>row.level||"],
 ["if(owner===loginUid&&!(Number(head.level)>localLevel))return;", "if(owner===loginUid&&localStorage.getItem('afpCloudAutoSyncV1')!=='reset'&&!(Number(head.level)>localLevel))return;"],
 ["Bu hesabın bulutta daha ileri bir kaydı var (Seviye ", "Bu hesabın bulutta bir kaydı var (Seviye "]
];
module.exports={edits};
