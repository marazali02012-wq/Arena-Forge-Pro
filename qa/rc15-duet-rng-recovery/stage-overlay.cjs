'use strict';
// Offline overlay only: source checkout is never modified; use a fresh destination.
const fs=require('node:fs'),path=require('node:path'),{createHash}=require('node:crypto');
const {patch}=require('./patch.cjs'),{transportPatch}=require('./transport-patch.cjs');
const sha=b=>createHash('sha256').update(b).digest('hex');
const blob=b=>createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
const entries=[['sunucu/duel/host.cjs',transportPatch,'fd045ff38587e7bea9f24324791f01711fc67370'],['sunucu/kolosus/pg327.cjs',s=>patch('pg327.cjs',s),'164936526647be0ba8c943d2fd616356627475c0'],['sunucu/kolosus/pg327.sql',s=>patch('pg327.sql',s),'d891d8821334e1c8c2b176305cfa62faed722574']];
function stage(root,dest){
 root=fs.realpathSync(root);dest=path.resolve(dest);
 const parent=fs.realpathSync(path.dirname(dest));dest=path.join(parent,path.basename(dest));
 if(dest===root||dest.startsWith(root+path.sep))throw Error('destination must be outside source checkout');
 // Validate all sources and outputs before creating any directory.
 const prepared=entries.map(([name,fn,pin])=>{
  const file=path.join(root,name),raw=fs.readFileSync(file),out=Buffer.from(fn(raw.toString('utf8')));
  if(blob(out)!==pin)throw Error('unexpected overlay output: '+name);
  return {name,raw,out};
 });
 const manifest={status:'QA overlay only; real PG and final integration pending',base:'Duet d18fca62 exact source blobs',files:prepared.map(({name,raw,out})=>({path:name,before_blob:blob(raw),after_blob:blob(out),after_sha256:sha(out)}))};
 fs.mkdirSync(dest,{mode:0o700});
 try{
  for(const {name,out} of prepared){const file=path.join(dest,name);fs.mkdirSync(path.dirname(file),{recursive:true,mode:0o700});fs.writeFileSync(file,out,{flag:'wx',mode:0o600})}
  fs.writeFileSync(path.join(dest,'manifest.json'),JSON.stringify(manifest,null,2)+'\n',{flag:'wx',mode:0o600});
 }catch(e){fs.rmSync(dest,{recursive:true,force:true});throw e}
 return manifest;
}
module.exports={stage};
if(require.main===module){if(process.argv.length!==4)throw Error('usage: stage-overlay.cjs SOURCE_CHECKOUT NEW_OUTPUT_DIR');console.log(JSON.stringify(stage(process.argv[2],process.argv[3]),null,2))}
