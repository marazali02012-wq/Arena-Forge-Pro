'use strict';
// Offline QA recipe. Integrate only after the final rank settlement contract is agreed.
const fs=require('node:fs'),{createHash}=require('node:crypto');
const pins={sql:'fc70ac5b5e5664f83deb9573853dbbe673b060a4',client:'d358756fecc4feb25afb758ffbfe9eccc47c5fc6'};
const blob=s=>{const b=Buffer.from(s);return createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')};
function replace(s,a,b){if(s.split(a).length!==2)throw Error('anchor mismatch');return s.replace(a,()=>b)}
function patch(kind,src){
 if(!pins[kind]||blob(src)!==pins[kind])throw Error('upstream changed: re-audit');
 if(kind==='sql'){
  src=replace(src,"'record',a.save_data->'afpModeRewards'->r.mode)","'record',a.save_data->'afpModeRewards'->r.mode,\n   'rank',CASE WHEN t.id IS NOT NULL THEN jsonb_build_object('outcome',t.outcome,'delta',t.delta,'after',t.trophies_after) ELSE NULL END)");
  return replace(src,' FROM public.afp_mode_receipts r JOIN public.player_profiles a ON a.user_id=r.account\n WHERE',' FROM public.afp_mode_receipts r JOIN public.player_profiles a ON a.user_id=r.account\n LEFT JOIN public.afp_trophy_ledger t ON r.mode=\'arena\' AND t.match_id=r.room AND t.user_id=r.account\n WHERE');
 }
 return replace(src,'     if(!store(r.record))return false;',`     // The optional rank is a match-specific server receipt, never a local balance write.
     const rank=r.rank;
     if(rank!=null&&(mode!=='arena'||!['win','loss','draw'].includes(rank.outcome)||
       !Number.isSafeInteger(rank.delta)||!Number.isSafeInteger(rank.after)||rank.after<0||rank.after>20000||
       (rank.outcome==='win'&&rank.delta<0)||(rank.outcome==='loss'&&rank.delta>0)||
       (rank.outcome==='draw'&&rank.delta!==0)||rank.after-rank.delta<0||rank.after-rank.delta>20000))return false;
     if(!store(r.record,rank??null))return false;`);
}
module.exports={patch,blob};
if(require.main===module){if(process.argv.length!==5)throw Error('usage: receipt-patch.cjs sql|client exact-source new-output');fs.writeFileSync(process.argv[4],patch(process.argv[2],fs.readFileSync(process.argv[3],'utf8')),{flag:'wx',mode:0o600})}
