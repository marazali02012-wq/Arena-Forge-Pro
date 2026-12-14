const first=require('../refill-0704/m03-patch.cjs');
const edits=[
 [`function af318SkinDraw(ctx,K,M,V,alpha,flash,outline,key,cl){`,`function af318SkinDraw(ctx,K,M,V,alpha,flash,outline,key,cl,lowCanvas=false){`],
 [` if(!e||(bowMismatch&&e.bow!==bow))return false;
 // Only compensate short holds`,` if(!e)return false;
 if(bowMismatch&&e.bow!==bow&&st?.P?.m03Grip&&K.img.naturalWidth===512&&K.img.naturalHeight===256){
   // A stale bow layer beats the chest-only cold fallback. Peek only;
   // never build the separated parts or the arena tint on this path.
   const tint=window.__AFP_TROPHY_ARENA_VIBRANCE===true&&lowCanvas&&('filter' in ctx);
   const expected=tint?afArenaTintCache.get(K.img)?.sheet:K.img;
   const bowParts=af317BowParts.get(K);
   if(expected?.width!==0&&expected?.height!==0&&expected&&bowParts?.art===expected&&
       bowParts.parts.some(p=>p.count>18))return false;
 }
 // Only compensate short holds`],
 [`AF321.skin2D(ctx,K,M,V,afGhostAlpha,flash,outline,u,[st.P.cx,st.P.cy])){}`,`AF321.skin2D(ctx,K,M,V,afGhostAlpha,flash,outline,u,[st.P.cx,st.P.cy],LOW_POWER_DEVICE)){}`]
];
function apply(s,mode='full'){
 let r=mode==='dispatch'?s:first.apply(s);
 for(const [a,b] of (mode==='closure'?edits.slice(0,2):mode==='dispatch'?edits.slice(2):edits)){
  if(!r.includes(a)||r.indexOf(a)!==r.lastIndexOf(a))throw Error('guard anchor');
  r=r.replace(a,b);
 }
 return r;
}
function reverse(s){
 for(const [a,b] of edits.slice().reverse()){
  if(!s.includes(b)||s.indexOf(b)!==s.lastIndexOf(b))throw Error('guard anchor');
  s=s.replace(b,a);
 }
 return first.apply(s,true);
}
module.exports={apply,reverse};
if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto'),a=require('node:assert/strict');
 const [from,to]=process.argv.slice(2),s=fs.readFileSync(from,'utf8'),rev=process.argv.includes('--reverse');
 const out=rev?reverse(s):apply(s),sha=s=>crypto.createHash('sha256').update(s).digest('hex');
 a.equal(sha(rev?out:s),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
 a.equal(rev?apply(out):reverse(out),s);
 fs.writeFileSync(to,out,{flag:'wx'});console.log(sha(out));
}
