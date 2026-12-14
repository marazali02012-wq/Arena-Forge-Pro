const fs=require('fs'),a=require('assert/strict'),vm=require('vm'),H=require('crypto').createHash,{old,new:neo}=require('./edit.cjs');
const b=fs.readFileSync(0),x=Buffer.from(old),y=Buffer.from(neo),digest=(pieces)=>{const h=H('sha256');for(const p of pieces)h.update(p);return h.digest('hex');};
const base=digest([b]);a.equal(base,'cd46d4cf4f6ab0e7cf5c38a965514d3812b55aab6c1f3fa91d6d45d12e6798f7');
const p=b.indexOf(x);a(p>=0&&p===b.lastIndexOf(x));const lo=b.subarray(0,p),hi=b.subarray(p+x.length);
const candidate=digest([lo,y,hi]);a.equal(digest([lo,x,hi]),base);
const start=b.lastIndexOf('\n<script',p),end=b.indexOf('\n</script>',p),from=b.indexOf('>',start)+1;a(start>0&&from<p&&end>p+x.length);
new vm.Script(Buffer.concat([b.subarray(from,p),y,b.subarray(p+x.length,end)]).toString());
console.log(JSON.stringify({base,candidate,bytes:b.length+y.length-x.length,delta:y.length-x.length,offset:p,rollback:base,syntax:true},null,2));
