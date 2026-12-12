'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict');
function bridge(){
 window.afpManagedMode=function(){
   const uid=currentUid();
   return Boolean(uid&&localOwner()===uid&&localStorage.getItem('afpManagedOwner')===uid);
 };
 window.afpReadMode=async function(room,mode,store){
   const uid=currentUid(),seen=lastSeenCloud();
   if(!window.afpManagedMode()||!seen||!room)return false;
   for(const ms of [0,500,1500,3000]){
     if(ms)await new Promise(resolve=>setTimeout(resolve,ms));
     requireSameUid(uid);
     const r=await request('/rest/v1/rpc/afp_my_mode_receipt',{method:'POST',body:JSON.stringify({p_room:room})},true);
     requireSameUid(uid);
     if(!window.afpManagedMode()||lastSeenCloud()?.revision!==seen.revision)return false;
     if(!r)continue;
     if(r.mode!==mode||!r.record||r.revision!==seen.revision+1)return false;
     if(!store(r.record))return false;
     rememberCloud(seen.level,seen.coins,r.revision);
     return true;
   }
   return false;
 };
}
function patch(src){
 function edit(a,b){assert.equal(src.split(a).length,2,a);src=src.replace(a,()=>b)}
 edit('  async function cloudHead(uid){','('+bridge.toString()+')();\n  async function cloudHead(uid){');
 edit('nickname,level,coins,save_data,save_revision&','nickname,level,coins,save_data,save_revision,server_managed&');
 edit('rememberCloud(row.level,row.coins,row.save_revision);',`rememberCloud(row.level,row.coins,row.save_revision);
    localStorage.setItem('afpManagedOwner',row.server_managed===true?loginUid:'');`);
 edit('      endGame(v,txt,opts);',`      const managed=window.afpManagedMode?.()&&ctx?.matchId;
      const room=ctx?.matchId;
      if(managed){opts.suppressRewards=true;opts.__rewardNote='Sunucu kaydı bekleniyor.';}
      endGame(v,txt,opts);
      if(managed&&st==='rewarded'){
        const ownerProfile=profile;
        window.afpReadMode(room,modeId,record=>{
          if(profile!==ownerProfile||playing)return false;
          const previous=profile.afpModeRewards;
          profile.afpModeRewards={...previous,[modeId]:record};
          try{if(saveProfile()===false)throw Error('storage')}
          catch{profile.afpModeRewards=previous;return false}
          return true;
        }).catch(()=>false).then(ok=>{
          if(profile!==ownerProfile||playing)return;
          const line=$('rewardLine');
          if(line)line.textContent=ok?'Mod ödülü sunucu kaydından alındı.':'Bulut kaydını kontrol et.';
          if(ok)window.__AFPModeRewardPanelRefreshV37858?.();
        });
      }`);
 return src;
}
module.exports={patch,bridge};
if(require.main===module)fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx',mode:0o600});
