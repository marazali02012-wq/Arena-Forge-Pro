const assert=require('node:assert/strict'),vm=require('node:vm');
const html=require('./patch-cloud.cjs')(require('fs').readFileSync(process.env.AFP_HTML||'app/src/main/assets/www/index.html','utf8'));
const start=html.indexOf("async function sync(){if(localStorage.getItem('afpCloudAutoSyncV1')");
const sync=html.slice(start,html.indexOf('function schedule()',start));
require('node:test')('automatic upload stops on stale revision even with identical coins and level',async()=>{
 for(const revision of [null,4,5]){
  const data={afpCloudAutoSyncV1:'1',profile:'{"credits":10,"level":2}',afpCloudLastSeenV1:JSON.stringify({uid:'a',revision,level:2,coins:10})};
  const writes=[];
  const context={inFlight:false,dirty:false,window:{},lastSync:0,PROFILE:'profile',SB_URL:'',SB_KEY:'',
    localStorage:{getItem:k=>data[k],setItem:(k,v)=>data[k]=v},setStatus:s=>context.status=s,
    getSession:()=>({access_token:'test',user:{id:'a'}}),ownerUid:()=>'a',sameAccount:()=>true,
    cloudFetch:async(url,init)=>{
      if(init.method==='POST'){writes.push([url,JSON.parse(init.body).p_expected]);return {res:{ok:true},data:6}}
      return {res:{ok:true},data:[{level:2,coins:10,save_revision:5}]};
    }};
  await vm.runInNewContext(sync+';sync()',context);
  assert.deepEqual(writes,revision===5?[['/rest/v1/rpc/afp_save_profile',5]]:[],context.status);
  assert.equal(JSON.parse(data.afpCloudLastSeenV1).revision,revision===5?6:revision);
 }
});
