'use strict';
// Build a separate QA client. Never use production URLs as fallback.
const fs=require('node:fs'),{createHash}=require('node:crypto'),{patch}=require('./client.cjs');
function assertPackage(html){
 if(createHash('sha256').update(html).digest('hex')!=='50bd17e865f7e82f5f4db4e9ad7aded102eb0970fe8a0856c2598ee1a222da96')throw Error('wrong RC1 input');
}
function build(html,{AFP_STAGE_REF:ref,AFP_STAGE_RENDER:host,AFP_STAGE_PUBLISHABLE:key}){
 if(!/^[a-z0-9]{20}$/.test(ref)||ref==='lvjivtnnclaotayncavj'||
    !/^[a-z][a-z0-9-]{2,62}\.onrender\.com$/.test(host)||host==='arena-forge-online-server.onrender.com'||
    !/^sb_publishable_[\w-]{24,128}$/.test(key))throw Error('isolated test configuration required');
 assertPackage(html);
 const keys=new Set(html.match(/sb_publishable_[\w-]+/g));
 if(keys.size!==1||keys.has(key))throw Error('stage key must be distinct');
 return patch(html).replaceAll('lvjivtnnclaotayncavj',ref)
   .replaceAll('arena-forge-online-server.onrender.com',host).replaceAll([...keys][0],key);
}
module.exports=build;
module.exports.assertPackage=assertPackage;
if(require.main===module)fs.writeFileSync(process.argv[3],build(fs.readFileSync(process.argv[2],'utf8'),process.env),{flag:'wx',mode:0o600});
