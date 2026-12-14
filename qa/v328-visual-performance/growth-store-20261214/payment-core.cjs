'use strict';
// QA-only server contract; never mount as a live HTTP route. uid must be authenticated server-side.
const {createHash,randomBytes}=require('node:crypto');
const hash=s=>createHash('sha256').update(s).digest('hex');
const accountIdFor=uid=>hash('afp-play:'+uid);
const GROUPS=Object.freeze(['common','rare','epic','legend','platinum']);
const PACKS=Object.freeze(Object.fromEntries([
 ['afp_growth_small_v1',500,[15,10,5,2,1],3],
 ['afp_growth_medium_v1',1300,[40,26,14,6,4],8],
 ['afp_growth_large_v1',2600,[80,52,28,12,8],16],
 ['afp_growth_legend_v1',4500,[140,90,48,22,14],28],
 ['afp_premium_season_v1',0,[],0]
].map(([id,credits,runes,shards])=>[id,Object.freeze({credits,runes:Object.freeze(runes),shards,pass:id==='afp_premium_season_v1'})])));
const fail=code=>{throw new Error(code)};
function sku(id){if(typeof id!=='string'||!Object.hasOwn(PACKS,id))fail('unknown_product');return PACKS[id];}
function createVerifier({store,play,enabled=false,allowTest=false}){
 function guard(uid){if(!enabled)fail('sales_disabled');if(typeof uid!=='string'||!uid.length||uid.length>128)fail('authentication_required');}
 async function prepare(uid,id,target){guard(uid);const p=sku(id);if(p.pass?target!=null:typeof target!=='string'||!target.match(/^[a-z][a-z0-9_]{0,79}$/))fail('invalid_target');
  const intent=randomBytes(32).toString('hex');await store.prepare({intent,uid,id,target:target??null,pack:p});return {intent,accountId:accountIdFor(uid)};
 }
 async function verify(uid,id,token){guard(uid);const pack=sku(id);if(typeof token!=='string'||!(/^[A-Za-z0-9._\-:=+\/]{12,4096}$/).test(token))fail('invalid_token');
  const digest=hash(token);const p=await play.getProduct(id,token); // Adapter MUST query pinned app package and SKU.
  if(!p||p.obfuscatedExternalAccountId!==accountIdFor(uid))fail('account_mismatch');
  if(p.productId!==undefined&&p.productId!==id)fail('product_mismatch');
  if(p.purchaseToken!==undefined&&p.purchaseToken!==token)fail('token_mismatch');
  if(!allowTest&&p.purchaseType===0)fail('test_purchase');
  if(p.quantity!==undefined&&p.quantity!==1)fail('quantity_unsupported');
  const intent=p.obfuscatedExternalProfileId;
  if(typeof intent!=='string'||!(/^[0-9a-f]{64}$/).test(intent))fail('intent_missing');
  const bound=await store.readIntent(intent);if(!bound||bound.uid!==uid||bound.id!==id)fail('intent_mismatch');
  if(p.purchaseState===2)return {status:'PENDING'};
  if(p.purchaseState!==0)fail('purchase_not_completed');
  if(p.consumptionState!==0&&p.consumptionState!==1)fail('unknown_consumption_state');
  // A previously consumed token without a local receipt is not safe to re-grant.
  const receipt=await store.commitVerified({digest,intent,uid,id,pack,consumed:p.consumptionState===1});
  if(receipt.finalized)return {status:'DELIVERED',duplicate:true,revision:receipt.revision};
  // Commit must precede consume; failed consume does not undo or repeat the grant.
  let ok=p.consumptionState===1;
  if(!ok){try{ok=(await play.consume(id,token))===true;}catch(_){ok=false;}}
  if(ok)await store.finalize({digest,uid,id});
  return {status:ok?'DELIVERED':'DELIVERED_FINALIZE_PENDING',duplicate:receipt.duplicate,revision:receipt.revision};
 }
 return {prepare,verify};
}
module.exports={PACKS,GROUPS,accountIdFor,hash,createVerifier};
