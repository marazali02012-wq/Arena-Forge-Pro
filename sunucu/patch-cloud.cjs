'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
function patch(src){
 function edit(before,after,count=1){
   assert.equal(src.split(before).length-1,count,before);
   src=src.replaceAll(before,()=>after);
 }
 edit('rememberCloud(level,coins){try','rememberCloud(level,coins,revision){try');
 edit('level:Number(level)||0,coins:Number(coins)||0,at:', 'revision,level:Number(level)||0,coins:Number(coins)||0,at:');
 edit('player_profiles?select=level,coins&','player_profiles?select=level,coins,save_revision&',2);
 edit('nickname,level,coins,save_data&','nickname,level,coins,save_data,save_revision&');
 edit('{const head=await cloudHead(loginUid),seen=lastSeenCloud();',`let expected;
    {const seen=lastSeenCloud(),head=await cloudHead(loginUid);
     expected=head?head.save_revision:0;
     if(head&&(!Number.isSafeInteger(expected)||!seen||seen.revision!==expected))
       throw new Error('Bulut kaydı değişmiş. Yerel kayıt korundu. Önce bulut yedeğini kontrol et.');`);
 edit("await request('/rest/v1/player_profiles?on_conflict=user_id',{method:'POST',headers:{'Prefer':'resolution=merge-duplicates,return=minimal'},body:JSON.stringify(row)},true);",
  "const savedRevision=await request('/rest/v1/rpc/afp_save_profile',{method:'POST',body:JSON.stringify({p_row:row,p_expected:expected})},true);if(savedRevision!==expected+1)throw Error('Kayıt sürümü doğrulanamadı.');");
 edit('    rememberCloud(row.level,row.coins);','    rememberCloud(row.level,row.coins,savedRevision);');
 edit(';rememberCloud(row.level,row.coins);',';rememberCloud(row.level,row.coins,row.save_revision);');
 edit('{let seen=null;try{seen=JSON.parse(localStorage.getItem(\'afpCloudLastSeenV1\')',
      'let expected;{let seen=null;try{seen=JSON.parse(localStorage.getItem(\'afpCloudLastSeenV1\')');
 edit('const foreign=c&&(backwards||','expected=c?c.save_revision:0;const foreign=c&&(!seen||!Number.isSafeInteger(expected)||seen.revision!==expected||backwards||');
 edit("'/rest/v1/player_profiles?on_conflict=user_id'","'/rest/v1/rpc/afp_save_profile'",2);
 edit(",Prefer:'resolution=merge-duplicates,return=minimal'},body:JSON.stringify(row)},false)).res",
      "},body:JSON.stringify({p_row:row,p_expected:expected})},true))",2);
 edit('let res=(await cloudFetch(SB_URL+\'/rest/v1/rpc/afp_save_profile','let reply=(await cloudFetch(SB_URL+\'/rest/v1/rpc/afp_save_profile');
 edit('if(res.status===401){sess=await refreshSession(sess);res=(await cloudFetch(SB_URL+\'/rest/v1/rpc/afp_save_profile',
      'if(reply.res.status===401){sess=await refreshSession(sess);reply=(await cloudFetch(SB_URL+\'/rest/v1/rpc/afp_save_profile');
 edit("if(!res.ok)throw new Error('HTTP '+res.status);\n if(!sameAccount(row.user_id))",
      "if(!reply.res.ok||reply.data!==expected+1)throw new Error('Bulut sürümü doğrulanamadı. HTTP '+reply.res.status);\n if(!sameAccount(row.user_id))");
 edit('level:row.level,coins:row.coins,at:', 'revision:reply.data,level:row.level,coins:row.coins,at:');
 const scripts=[...src.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].filter(m=>m[1].includes('/rpc/afp_save_profile'));
 assert.equal(scripts.length,2);
 scripts.forEach(m=>new vm.Script(m[1]));
 return src;
}
module.exports=patch;
if(require.main===module)fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx'});
