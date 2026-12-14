const old=` const changed=!e||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane;
 const due=changed||age>48||(walking&&simAge>=30&&phase!==e.phase);`;
const next=` const bowKey=K.name==='af37_orman_okcu';
 const bowLive=bowKey&&(st?.P?.m03Grip||e?.bowActive);
 const bow=bowKey?muzzlePoint(K,M,[V[0],0,0,V[3],0,0]):null;
 const bowMismatch=!!(bowLive&&e&&(!e.bow||Math.hypot(bow[0]-e.bow[0],bow[1]-e.bow[1])>2));
 const changed=!e||bowMismatch||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane;
 const due=changed||age>48||(walking&&simAge>=30&&phase!==e.phase);`;
const recordOld='     e.phase=phase;e.side=side;e.planted=!!walking;';
const recordNext=recordOld+'\n     if(bowKey){e.bow=bow;e.bowActive=!!st?.P?.m03Grip;}';
const guardOld=' if(!e)return false;\n // Only compensate short holds';
const guardNext=' if(!e||(bowMismatch&&e.bow!==bow))return false;\n // Only compensate short holds';
function apply(s,reverse=false){
 for(const [a,b] of [[old,next],[recordOld,recordNext],[guardOld,guardNext]]) {
  const [x,y]=reverse?[b,a]:[a,b];
  if(s.indexOf(x)<0 || s.indexOf(x)!==s.lastIndexOf(x))throw Error('source anchor');
  s=s.replace(x,y);
 }
 return s;
}
module.exports={apply};
if(require.main===module){
 const fs=require('node:fs'),crypto=require('node:crypto'),assert=require('node:assert/strict');
 const [input,output]=process.argv.slice(2),s=fs.readFileSync(input,'utf8'),rev=process.argv.includes('--reverse');
 const hash=s=>crypto.createHash('sha256').update(s).digest('hex'),r=apply(s,rev);
 assert.equal(hash(rev?r:s),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
 assert.equal(apply(r,!rev),s); fs.writeFileSync(output,r,{flag:'wx'});console.log(hash(r));
}
