const fs=require('fs'),a=require('assert/strict'),vm=require('vm'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const b=fs.readFileSync(0),base=sha(b);a.equal(base,'b3194a830b75adcec63711c798ef180892caf83aa3f2db382384efd8ed0b0245');
const {old,new:next}=require('./edit.cjs');const p=b.indexOf(old);a(p>=0&&p===b.lastIndexOf(old));
const o=Buffer.from(old),n=Buffer.from(next),c=Buffer.concat([b.subarray(0,p),n,b.subarray(p+o.length)]);
const rev=Buffer.concat([c.subarray(0,p),o,c.subarray(p+n.length)]);a(rev.equals(b));
for(const x of [b,c]){const l=x.lastIndexOf('\n<script',p),r=x.indexOf('\n</script>',p);a(r>p&&l>0&&x.lastIndexOf('\n</script>',p)<l);new vm.Script(x.subarray(x.indexOf('>',l)+1,r).toString());}
if(process.argv.includes('--emit'))process.stdout.write(c);else console.log(JSON.stringify({base,candidate:sha(c),delta:c.length-b.length,rollback:sha(rev),parsed:true},null,2));
