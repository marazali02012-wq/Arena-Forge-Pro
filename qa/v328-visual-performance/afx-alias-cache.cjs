'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const BASE='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const old=`   const img=new Image();
   const s=sheets[key]={...d,img,ok:false,bad:false};
   img.decoding='async';
   img.onload=()=>{
     s.ok=img.naturalWidth===s.fw*s.n&&img.naturalHeight===s.fh;
     s.bad=!s.ok;
   };
   img.onerror=()=>{s.bad=true;};
   img.src=d.src;
   if(img.complete&&img.naturalWidth)img.onload();
   return s;`;
const replacement=`   // Same encoded atlas, independent animation metadata. Decode once per source.
   let shared=sourceImages.get(d.src);
   const fresh=!shared;
   if(fresh){shared={img:new Image(),status:0,wait:[]};sourceImages.set(d.src,shared);}
   const img=shared.img,s=sheets[key]={...d,img,ok:false,bad:false};
   const settle=()=>{
     if(shared.status===2){s.ok=false;s.bad=true;return;}
     s.ok=img.naturalWidth===s.fw*s.n&&img.naturalHeight===s.fh;
     s.bad=!s.ok;
   };
   if(shared.status)settle();else shared.wait.push(settle);
   if(fresh){
     const finish=status=>{if(shared.status)return;shared.status=status;const wait=shared.wait;shared.wait=[];for(const cb of wait)cb();};
     img.decoding='async';img.onload=()=>finish(1);img.onerror=()=>finish(2);
     img.src=d.src;
     if(img.complete&&img.naturalWidth)finish(1);
   }
   return s;`;
function patch(raw){assert.equal(hash(raw),BASE);let s=raw.toString('utf8');assert(Buffer.from(s).equals(raw));const edits=[[' const sheets=Object.create(null), lanePortalGate=new Array(6).fill(-Infinity);',' const sheets=Object.create(null), sourceImages=new Map(), lanePortalGate=new Array(6).fill(-Infinity);'],[old,replacement]];for(const [a,b] of edits){assert.equal(s.split(a).length,2);s=s.replace(a,()=>b);}let rev=s;for(const [a,b] of edits.reverse()){assert.equal(rev.split(b).length,2);rev=rev.replace(b,()=>a);}assert(Buffer.from(rev).equals(raw));return Buffer.from(s);}
if(require.main===module){const out=patch(fs.readFileSync(process.argv[2]));fs.writeFileSync(process.argv[3],out,{flag:'wx',mode:0o600});console.log(hash(out));}
module.exports={patch,BASE};
