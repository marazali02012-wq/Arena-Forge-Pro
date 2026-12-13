const src=require('fs').readFileSync(process.argv[2],'utf8');
const center=src.slice(src.indexOf('function af327EvCenter('),src.indexOf('function af327Glow('));
const clamp=src.match(/if\(Number.isFinite\(requestedX\)\)x=([^;]+);/)[1];
const place=Function('me','requestedX','return '+clamp);
const aim=Function('af327Pt',center+';return af327EvCenter')((l,x)=>[l,x]);
let errors=0;
for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const x of [.035,.07,.14,.38,.49,.51,.7,.86,.965]){
 if((team==='ally')!==(x<.5))continue;
 for(const id of ['al_clone','ru_lava']){
 const ev={x,lane,side:{team},sp:{id,aim:'point'}};
 const [l,y]=aim({ev});
 if(l!==lane||y!==(id==='al_clone'?place(team==='ally',x):x)||ev.x!==x)errors++;
 }
}
console.log({errors});process.exitCode=errors?1:0;
