'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const hash=s=>crypto.createHash('sha256').update(s).digest('hex');
const BASE='0090a3e45aaf67ff8740588dd06d74ec5caa0d0c61b6928c672c563c89fe66ef';
const edits=[
 [" function apply(x){for(const k of KEYS)put(k,x[k]==null?null:x[k]);}", " function apply(x){for(const k of KEYS)put(k,x[k]==null?null:x[k]);for(const k of KEYS)if(localStorage.getItem(k)!==(x[k]==null?null:x[k]))throw new Error('Profil alanı doğrulanamadı.');}"],
 [" const SLOT='afpV165LocalSlot:';", " const SLOT='afpV165LocalSlot:', TX='afpV165LocalSwitchPendingV1';"],
 [" function active(){return account(localStorage.getItem(ACTIVE));}", ` function beginLocalSwitch(){
   if(localStorage.getItem(TX)!==null)throw new Error('Önceki hesap işlemi tamamlanmadı; yedekleri kontrol et.');
   localStorage.setItem(TX,'1');
   if(localStorage.getItem(TX)!=='1')throw new Error('Hesap işlem kaydı doğrulanamadı.');
 }
 function finishLocalSwitch(){localStorage.removeItem(TX);if(localStorage.getItem(TX)!==null)throw new Error('Hesap işlem kaydı temizlenemedi.');}
 function rollbackLocal(before,marker,slots){
   // Release newly created destination slots and metadata first; retain the
   // source recovery point until the active profile has been restored.
   function restore(k,v){if(localStorage.getItem(k)!==v)put(k,v);if(localStorage.getItem(k)!==v)throw new Error('rollback verify');}
   try{
     for(const [k,v,isSource] of slots)if(v===null&&!isSource)restore(k,null);
     for(const k of KEYS)if(before[k]===null)restore(k,null);
     for(const k of KEYS)if(before[k]!==null)restore(k,before[k]);
     restore(ACTIVE,marker);
     for(const [k,v] of slots)restore(k,v);
     finishLocalSwitch();
   }catch(_){
     error='Hesap kaydı geri alınamadı; kayıt korumaya alındı. Yedekleri kontrol et.';
     window.AFPV165ProfileError=error;window.AFPV165Switching=true;
     throw new Error(error);
   }
 }
 function active(){return account(localStorage.getItem(ACTIVE));}`],
 ["  const before=collect(),oldSlot=localStorage.getItem(slotId(old)),oldMarker=localStorage.getItem(ACTIVE);", "  const before=collect(),oldSlot=localStorage.getItem(slotId(old)),oldMarker=localStorage.getItem(ACTIVE),targetSlot=localStorage.getItem(slotId(target));"],
 ["   try{apply(before);put(ACTIVE,oldMarker);if(oldSlot==null)localStorage.removeItem(slotId(old));else localStorage.setItem(slotId(old),oldSlot);}catch(_){ }", "   rollbackLocal(before,oldMarker,[[slotId(old),oldSlot,true],[slotId(target),targetSlot,false]]);"],
 ["     try{apply(before);put(ACTIVE,oldMarker);if(oldSlot===null)localStorage.removeItem(targetKey);else localStorage.setItem(targetKey,oldSlot);}catch(_){ }", "     rollbackLocal(before,oldMarker,[[targetKey,oldSlot,true]]);"],
 [" let error='';try{boot();}", " try{boot();}"],
 [" function rollbackLocal(before,marker,slots){", " let error='';\n function rollbackLocal(before,marker,slots){"],
 ["  try{\n   // Save source before touching the active V19 key. Quota errors abort the switch.", "  beginLocalSwitch();\n  try{\n   // Save source before touching the active V19 key. Quota errors abort the switch."],
 ["   // Boot-time switch is before the engine loads; it must not lock future saves.", "   finishLocalSwitch();\n   // Boot-time switch is before the engine loads; it must not lock future saves."],
 ["   try{\n     persist(target,dest);", "   beginLocalSwitch();\n   try{\n     persist(target,dest);"],
 ["     if(localStorage.getItem(KEY)!==dest[KEY]||active()!==target)throw new Error('Eksik kayıt kurtarma doğrulanamadı.');", "     if(localStorage.getItem(KEY)!==dest[KEY]||active()!==target)throw new Error('Eksik kayıt kurtarma doğrulanamadı.');\n     finishLocalSwitch();"],
 [" function boot(){\n   let a=", " function boot(){\n   if(localStorage.getItem(TX)!==null)throw new Error('Önceki hesap işlemi tamamlanmadı; kayıt korumaya alındı. Yedekleri kontrol et.');\n   let a="],
 ["isCurrentContext:()=>!error&&contextUid===active()", "isCurrentContext:()=>!error&&localStorage.getItem(TX)===null&&contextUid===active()"],
 ["   active,saveCurrent,", "   active,saveCurrent:()=>{if(error||localStorage.getItem(TX)!==null||window.AFPV165ProfileError||window.AFPV165Switching||contextUid!==active()||contextUid!==uidFromSession())throw new Error('Aktif hesap kaydı korumada; yenile.');return saveCurrent();},"]
];
function transform(src){assert.equal(hash(src),BASE);let out=src;for(const [a,b] of edits){assert.equal(out.split(a).length,2,'nonunique anchor');out=out.replace(a,()=>b)}let back=out;for(const [a,b] of [...edits].reverse()){assert.equal(back.split(b).length,2);back=back.replace(b,()=>a)}assert.equal(back,src);return out;}
module.exports={transform,edits};
if(require.main===module){const [src,dst]=process.argv.slice(2);assert.ok(src&&dst);const out=transform(fs.readFileSync(src,'utf8'));fs.writeFileSync(dst,out,{flag:'wx',mode:0o600});console.log(hash(out));}
