const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const rules=[...require('./sheet30-edit.json').changes,...require('./m46-edit.json').changes];
const raw=fs.readFileSync(0),base='a865dcc751e25a2bd225c55efa2f5c33de96c5ff139676360d1b3e5c9f9c31c2',candidate='af55c35500020bde51a38e9bae5d718d4b695f978a066132bdf9e56d6eabf8d8';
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
