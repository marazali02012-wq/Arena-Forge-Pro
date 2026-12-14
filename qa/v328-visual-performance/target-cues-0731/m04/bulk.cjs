const fs=require('node:fs'),a=require('node:assert/strict'),id='afn_sicrayan_kocbasi';
const s=fs.readFileSync(process.argv[2],'utf8');
function item(k){const i=s.indexOf(k),p=s.indexOf('"'+id+'":{',i)+id.length+3;return JSON.parse(s.slice(p).match(/^\{[^}]*\}/)[0]);}
const cfg=item('const afBulkAtlases='),g=item('const afV318AtlasBounds=');
const f=new Function('afBulkAtlases','afV318AtlasBounds','afBulkAtlasGet','ready','window',s.slice(s.indexOf('function afBulkDrawAtlas('),s.indexOf(' function preload(',s.indexOf('function afBulkDrawAtlas(')))+'return afBulkDrawAtlas;')({[id]:cfg},{[id]:g},()=>({naturalWidth:cfg.cell*8,naturalHeight:1e4}),()=>true,{});
let n=0,failed=0;
for(const team of ['ally','enemy'])for(const phase of [1,2,3])for(const [kind,v] of [['missing-local',{}],['has-travel',{travel:{from:.50,to:.50}}],['mirrored',null]]){
 const u={heroType:id,hp:100,team,_af285S:phase,_af285A:10,_af285B:10.5,_af285C:v===null?undefined:{data:v}};
 const x=f(u,10.3,-1,.33,false);
 const expect=kind!=='missing-local'||phase===1;
 if(!!x!==expect)failed++;
 n++;
}
console.log(n,'assertions, failed:',failed);
a.equal(failed,0);
