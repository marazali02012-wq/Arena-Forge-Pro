'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const raw=fs.readFileSync(0),m10=require('../m10-recovery-cache/edit.json'),m59=require('./m59-edit.cjs'),m34=require('./m34-recipe.json');
const base=sha(raw);a.equal(base,'af55c35500020bde51a38e9bae5d718d4b695f978a066132bdf9e56d6eabf8d8');a.equal(m10.base,base);
const edits=[...m10.changes.map(e=>({...e,name:'M10'})),{...m59,name:'M59'},{...m34,name:'M34'}].map(({old,new:dest,name})=>{
 const o=Buffer.from(old),n=Buffer.from(dest),p=raw.indexOf(o);a(p>=0&&p===raw.lastIndexOf(o),name+' base anchor must be unique');return{p,o,n,name};
}).sort((x,y)=>x.p-y.p);
function compose(source,steps){const parts=[];let end=0;for(const {p,o,n} of steps){a(p>=end);a(source.subarray(p,p+o.length).equals(o));parts.push(source.subarray(end,p),n);end=p+o.length;}parts.push(source.subarray(end));return Buffer.concat(parts);}
const candidate=compose(raw,edits),rollback=[];let delta=0;
for(const e of edits){rollback.push({p:e.p+delta,o:e.n,n:e.o});delta+=e.n.length-e.o.length;}
a.equal(candidate.length,raw.length+delta);a.equal(sha(compose(candidate,rollback)),base);
const individuals={};for(const name of ['M10','M59','M34'])individuals[name]=sha(compose(raw,edits.filter(e=>e.name===name)));
a.equal(individuals.M59,'79cbb00515f43d302cfb1f35013f5356f9d2ac335eeb2d59fce3338087d423d6');
a.equal(individuals.M34,m34.sha);
const m10hash=require('../m10-recovery-cache/hash.json');a.equal(individuals.M10,m10hash.patched);
function parseAffected(buffer,steps){const seen=new Set(),sizes=[];for(const {p,o} of steps){
 let s=buffer.lastIndexOf('<script',p);while(s>=0&&(!/^(?:<script>|<script\s+[a-zA-Z-]+\s*=)/.test(buffer.subarray(s,s+96).toString())||!/[\n\r>]$/.test(buffer.subarray(s-1,s).toString())))s=buffer.lastIndexOf('<script',s-1);const start=buffer.indexOf('>',s)+1,end=buffer.indexOf('</script>',p);a(s>=0&&start>0&&start<p&&p+o.length<=end);
 a(buffer.lastIndexOf('</script>',p)<s);if(seen.has(s))continue;seen.add(s);
 new vm.Script(buffer.subarray(start,end).toString('utf8'),{filename:'inline-'+s+'.js'});sizes.push(end-start);
}return sizes;}
const syntax={base:parseAffected(raw,edits),candidate:parseAffected(candidate,rollback)};
if(process.argv.includes('--emit'))process.stdout.write(candidate);
else console.log(JSON.stringify({base,baseBytes:raw.length,candidate:sha(candidate),candidateBytes:candidate.length,rollback:base,delta,individuals,syntax,edits:edits.map(({p,o,n,name})=>({name,p,old:o.length,new:n.length}))},null,2));
