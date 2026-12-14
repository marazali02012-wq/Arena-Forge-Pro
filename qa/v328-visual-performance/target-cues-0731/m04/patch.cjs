const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const [input,output]=process.argv.slice(2);
const edits=[
 [` if(phase>=1&&phase<=3){
   const range=d.phases[phase-1],a=u._af285A,b=u._af285B;`,` if(phase>=1&&phase<=3){
   if(d.m===4&&phase>=2&&u._af285C&&!u._af285C.data?.travel)return null;
   const range=d.phases[phase-1],a=u._af285A,b=u._af285B;`],
 [`  const def=AF285_DEFS[u.heroType];if(!def)return null;
  const a=u._af285A||0,b=u._af285B||0;if(elapsed>b+.25)return null;`,`  const def=AF285_DEFS[u.heroType];if(!def)return null;
  // Only suppress a known local cast lacking a travel receipt; mirrored snapshots omit the cast record.
  if(u.heroType==='afn_sicrayan_kocbasi'&&s>=AF285_CAST&&u._af285C&&!u._af285C.data?.travel)return null;
  const a=u._af285A||0,b=u._af285B||0;if(elapsed>b+.25)return null;`],
];
function apply(s,reverse){
 for(const [p,q] of edits){const [o,n]=reverse?[q,p]:[p,q];a(s.indexOf(o)>=0&&s.indexOf(o)===s.lastIndexOf(o));s=s.replace(o,n);}
 return s;
}
const src=fs.readFileSync(input,'utf8'),reverse=process.argv.includes('--reverse'),out=apply(src,reverse);
const h=s=>crypto.createHash('sha256').update(s).digest('hex');
a.equal(h(reverse?out:src),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
a.equal(apply(out,!reverse),src);
fs.writeFileSync(output,out,{flag:'wx'});console.log(h(out));
