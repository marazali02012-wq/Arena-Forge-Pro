const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const rules=[...require('./m53-edit.json').changes,...require('./m44-m45-edit.json').changes];
const raw=fs.readFileSync(0),base='9ece550909d808eb384f1a69159a5e9f3a4762a40163720a0f38e4257f88bab8',candidate='a865dcc751e25a2bd225c55efa2f5c33de96c5ff139676360d1b3e5c9f9c31c2';
function apply(input,invert){
  const edits=rules.map(r=> {
    const [src,out]=(invert?[r.new,r.old]:[r.old,r.new]).map(s=>Buffer.from(s,'utf8'));
    const start=input.indexOf(src);
    a(start>=0&&start===input.lastIndexOf(src),'unique edit anchor required');
    return {start,end:start+src.length,out};
  }).sort((l,r)=>l.start-r.start);
  let end=0;
  const pieces=[];
  for(const e of edits){a(e.start>=end,'overlapping edit');pieces.push(input.subarray(end,e.start),e.out);end=e.end;}
  pieces.push(input.subarray(end));
  return Buffer.concat(pieces);
}
const rev=process.argv.includes('--reverse');
a.equal(hash(raw),rev?candidate:base);
const out=apply(raw,rev),sha=hash(out);
a.equal(sha,rev?base:candidate);
a(apply(out,!rev).equals(raw),'inverse must recover exact original bytes');
if(process.argv.includes('--emit')){process.stdout.write(out);}
else console.log(JSON.stringify({source:hash(raw),output:sha,bytes:out.length}));
