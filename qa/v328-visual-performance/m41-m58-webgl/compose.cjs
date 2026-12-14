'use strict';
const a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),crypto=require('node:crypto'),defs=require('./edits.json');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const source=fs.readFileSync(0),base=sha(source);
const parts=Object.entries(defs).map(([id,d])=>{a.equal(d.base,base);const local=(d.changes??[d]).map(({old, new: next})=>{const orig=Buffer.from(old),neo=Buffer.from(next),pos=source.indexOf(orig);a(pos>=0&&pos===source.lastIndexOf(orig));return {id,pos,old:orig,neo};}).sort((x,y)=>x.pos-y.pos);a.equal(sha(apply(source,local)),d.candidate);return local;});
const patches=parts.flat().sort((x,y)=>x.pos-y.pos);
function apply(src,edits){const blocks=[];let at=0;for(const e of edits){a(e.pos>=at&&src.subarray(e.pos,e.pos+e.old.length).equals(e.old));blocks.push(src.subarray(at,e.pos),e.neo);at=e.pos+e.old.length;}return Buffer.concat([...blocks,src.subarray(at)]);}
let delta=0;const reverse=patches.map(e=>{const z={id:e.id,pos:e.pos+delta,old:e.neo,neo:e.old};delta+=e.neo.length-e.old.length;return z;});
const merged=apply(source,patches);a(apply(merged,reverse).equals(source));
function parse(raw,list){const seen=new Set();for(const e of list){const from=raw.lastIndexOf('\n<script',e.pos),last=raw.indexOf('\n</script>',e.pos);a(from>0&&raw.lastIndexOf('\n</script>',e.pos)<from&&last>e.pos+e.old.length);if(seen.has(from))continue;seen.add(from);const begin=raw.indexOf('>',from)+1;new vm.Script(raw.subarray(begin,last).toString());}return seen.size;}
const out={base,candidate:sha(merged),bytes:merged.length,delta,rollback:sha(apply(merged,reverse)),syntax:{before:parse(source,patches),after:parse(merged,reverse)},edits:patches.map(({id,pos,old,neo})=>[id,pos,old.length,neo.length])};
if(process.argv.includes('--emit'))process.stdout.write(merged);else console.log(JSON.stringify(out,null,2));
