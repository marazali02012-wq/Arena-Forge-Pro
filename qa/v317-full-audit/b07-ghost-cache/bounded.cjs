/* Exercise the real drag preview cache with controllable image loads. */
const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
const text=fs.readFileSync(process.argv[2],'utf8'),i=text.indexOf('const afBattleGhostImageCache='),j=text.indexOf('function afBattleDrawGhostDirectArt()',i);
assert(i>0&&j>i);
const created=[];class Image{
 constructor(){this.naturalWidth=0;this.naturalHeight=0;this.complete=false;this.removed=0;created.push(this);}
 set src(v){this._src=v;if(/immediate/.test(v)){this.naturalWidth=512;this.naturalHeight=512;this.complete=true;}}
 get src(){return this._src;}
 removeAttribute(k){assert.equal(k,'src');this.removed++;this._src='';}
}
const g={window:{AFArt:{get:(s)=>s.includes('.full.')?s:'',isPlaceholder:()=>false}},Image,af320Measure:(p)=>({width:p.naturalWidth,height:p.naturalHeight})};
g.AFArt=g.window.AFArt;
vm.runInNewContext(text.slice(i,j)+'\nglobalThis.previewCache=afBattleGhostImageCache;',g);
const get=(s)=>g.afBattleGhostImage(s),cache=g.previewCache;
const pending=get('slow'); const old=pending.image.onload;
for(let i=0;i<18;i++)assert(get('immediate-'+i).ready);
assert(cache.size<=12,'many previews must not remain referenced');
const bytes=()=>Array.from(cache.values()).filter(x=>x.ready).reduce((n,x)=>n+x.image.naturalWidth*x.image.naturalHeight*4,0);
assert(bytes()<=8*1024*1024,'decoded previews need a byte budget, not just a count cap');
assert.equal(pending.image.removed,1,'eviction releases the source on the owning Image');
old();assert(!cache.has('slow')&&!pending.ready,'stale image callback must not resurrect evicted preview');
const keep=get('immediate-17');assert.equal(get('immediate-17'),keep);assert.equal(keep.meta.width,512);
assert(get('immediate-0').ready,'reopening an evicted card uses the same full image');
for(let i=0;i<40;i++)assert(get('later-'+i));
assert(cache.size<=12,'pending decode entries must be count bounded');
const hit=get('immediate-new');const done=hit.image.onload;done();
assert(hit.ready&&cache.has('immediate-new')&&bytes()<=8*1024*1024);
console.log('PASS: byte/count bounds, full source, warm cache, late callback and reentry');
