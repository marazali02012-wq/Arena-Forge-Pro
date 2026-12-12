'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
const BASE='f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5';
const edits=[
 ["let af3259ProfileWriteLocked=false; // v3.25.9: set by reset/import right before reload; blocks stale in-memory profile writes", `let af3259ProfileWriteLocked=false; // v3.25.9: set by reset/import right before reload; blocks stale in-memory profile writes
function afpCanManualProfileWrite(){
  try{return !af3259ProfileWriteLocked&&!window.AFPV165Switching&&!window.AFPV165ProfileError&&(!window.AFPLocalProfileV165||window.AFPLocalProfileV165.isCurrentContext());}catch(_){return false;}
}`],
 ["$('af274ResetYes').addEventListener('click',()=>{af3259ProfileWriteLocked=true;try{const keys=[];", "$('af274ResetYes').addEventListener('click',()=>{if(!afpCanManualProfileWrite()){af274Toast('Hesap kaydı korumada; önce yenile.');return;}af3259ProfileWriteLocked=true;try{const keys=[];"],
 [" const file=e.target.files&&e.target.files[0];if(!file)return;\n try{\n  if(file.size>2*1024*1024)", " const file=e.target.files&&e.target.files[0];if(!file)return;\n let importOwnsLock=false;\n try{\n  if(!afpCanManualProfileWrite()){af274Toast('Hesap kaydı korumada; önce yenile.');return;}\n  const importUid=window.AFPLocalProfileV165?window.AFPLocalProfileV165.active():null;\n  if(file.size>2*1024*1024)"],
 ["  // Keep a recoverable copy before replacing the active profile. Do not touch the active key on validation failure.\n  const previous=localStorage.getItem('arenaForgeProProfileV19');", "  // Keep a recoverable copy before replacing the active profile. Do not touch the active key on validation failure.\n  if(!afpCanManualProfileWrite()||importUid!==(window.AFPLocalProfileV165?window.AFPLocalProfileV165.active():null)){af274Toast('Dosya okunurken hesap değişti veya kayıt kilitlendi; içe aktarma durduruldu.');return;}\n  const previous=localStorage.getItem('arenaForgeProProfileV19');"],
 [" }catch(err){af3259ProfileWriteLocked=false;console.error('Kayıt içe aktarılamadı',err);", " }catch(err){if(importOwnsLock)af3259ProfileWriteLocked=false;console.error('Kayıt içe aktarılamadı',err);"],
 ["  af3259ProfileWriteLocked=true; // v3.25.9: no stale save may overwrite the imported profile before reload", "  importOwnsLock=true;af3259ProfileWriteLocked=true; // v3.25.9: no stale save may overwrite the imported profile before reload"],
 ["function af363RestoreSnapshot(i){let a=[];", "function af363RestoreSnapshot(i){if(!afpCanManualProfileWrite())return 'Hesap kaydı korumada; önce yenile.';let a=[];"]
];
function transform(src){assert.equal(sha(src),BASE);let out=src;for(const [a,b] of edits){assert.equal(out.split(a).length,2,'nonunique anchor');out=out.replace(a,()=>b);}let back=out;for(const [a,b] of [...edits].reverse()){assert.equal(back.split(b).length,2,'nonunique inverse');back=back.replace(b,()=>a);}assert.equal(back,src);return out;}
module.exports={transform,edits};
if(require.main===module){const [src,dst]=process.argv.slice(2);assert.ok(src&&dst);const out=transform(fs.readFileSync(src,'utf8'));fs.writeFileSync(dst,out,{flag:'wx',mode:0o600});console.log(sha(out));}
