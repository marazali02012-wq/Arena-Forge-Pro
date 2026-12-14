'use strict';
// Satış açık kip (GROWTH_SALES=true yalnızca test kopyasında) için VM testleri. Özel HTML bayt içermez; yol argümanla verilir.
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict');
const html=fs.readFileSync(process.argv[2],'utf8');
const original=html.match(/<script id="AFP_PLAY_BILLING_V360175">([\s\S]*?)<\/script>/)[1];
a.equal((original.match(/const GROWTH_SALES=false;/g)||[]).length,1,'ships with sales off');
const enabledScript=original.replace('const GROWTH_SALES=false;','const GROWTH_SALES=true;');
const ACC='a'.repeat(64),INT='b'.repeat(64);let count=0;const ok=(c,l)=>{a.ok(c,l);count++};
const flush=async()=>{for(let i=0;i<20;i++)await new Promise(r=>setImmediate(r));};
function world(o={}){
 const store=new Map(),log=[],el={innerHTML:''},listeners={};
 const sess=uid=>JSON.stringify({user:{id:uid},access_token:'jwt-'+uid,expires_at:Date.now()/1000+10000});
 store.set('afpSupabaseSessionV1',sess(o.uid||'u1'));
 if(o.seen!==null)store.set('afpCloudLastSeenV1',JSON.stringify({uid:o.uid||'u1',revision:o.seen??7,level:3,coins:250,at:1}));
 const profile=o.profile||{credits:250,shards:{trophy:2},afpMG:{runes:{common:1}},seasonPass:{season:8,premiumUnlocked:false}};
 const server={status:{ok:true,enabled:o.serverOn!==false},prepare:{ok:true,intent:INT,accountId:ACC,revision:o.prepRev??7},verify:[],...(o.server||{})};
 const native={isReady:()=>o.native!==false,getProducts(){log.push(['products'])},buy(...x){log.push(['buy',...x]);return o.buyOk!==false},restore(){log.push(['restore'])}};
 const window={AFPPlayNative:native};
 const fetch=async(url,init={})=>{const path=url.split('/growth')[1];log.push(['fetch',path,init.body?JSON.parse(init.body):null,init.headers&&init.headers.Authorization]);
  let body,status=200;
  if(path==='/status')body=server.status;else if(path==='/prepare')body=server.prepare;
  else if(path==='/verify'){const r=server.verify.shift();if(r instanceof Error)throw r;if(r&&r.status>=400){status=r.status;body={ok:false,error:r.error}}else body=r;}
  if(body&&body.http){status=body.http;}
  return {ok:status<300,status,json:async()=>body};};
 const cards=['trophy','starter','locked','premium','max'];
 let saveOk=o.saveOk!==false;
 const ctx={window,console,AbortController,setTimeout,clearTimeout,queueMicrotask,fetch,
  document:{visibilityState:'visible',getElementById:()=>el,addEventListener:(ev,cb)=>{(listeners[ev]=listeners[ev]||[]).push(cb)}},
  localStorage:{getItem:k=>store.has(k)?store.get(k):null,setItem:(k,v)=>store.set(k,String(v)),removeItem:k=>store.delete(k)},
  PREP_HERO_TYPES:cards,HERO_INFO:Object.fromEntries(cards.map(t=>[t,{name:t}])),AF59_ACTIVE_SET:new Set(cards),
  isUnlocked:t=>t!=='locked',afp182PassOnly:t=>t==='premium',heroLevel:t=>t==='max'?30:1,
  profile,saveProfile:()=>saveOk,updateProfileUI(){}};
 vm.runInNewContext(o.script||enabledScript,ctx);
 const S=window.AFPGrowthStoreV328;
 const fire=(ev,target)=>{for(const cb of listeners[ev]||[])cb({target,preventDefault(){},stopImmediatePropagation(){}})};
 return {S,ctx,el,log,store,server,profile,fire,native,setSession:uid=>store.set('afpSupabaseSessionV1',sess(uid)),setSave:v=>{saveOk=v}};
}
async function ready(w){w.S.onNativeEvent({type:'ready'});await flush();w.S.onNativeEvent(JSON.stringify({type:'products',products:[{productId:'afp_growth_small_v1',price:'₺29,99',priceMicros:29990000,currency:'TRY'},{productId:'afp_premium_season_v1',price:'<img src=x>',priceMicros:1,currency:'TRY'},{productId:'evil',price:'1'}]}));}
const queue=w=>JSON.parse(w.store.get('afpGrowthVerifyQueueV328')||'[]');
const grant=(rev,g={})=>({ok:true,status:'DELIVERED',duplicate:false,revision:rev,grant:{productId:'afp_growth_small_v1',target:'trophy',season:8,credits:500,runes:{common:15,rare:10,epic:5,legend:2,platinum:1},shards:3,seasonPass:false,...g}});
(async()=>{
 // 1. Gönderilen kopya: satış kapalı, hiçbir çağrı yok.
 {const w=world({script:original});w.S.render();ok(w.S.enabled===false,'shipped disabled');ok(w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-123456789012'})===false,'shipped rejects events');await w.S.buy('afp_growth_small_v1');w.S.restore();await flush();ok(w.log.length===0&&!w.store.has('afpGrowthVerifyQueueV328'),'shipped no calls');}
 // 2. Sunucu bayrağı kapalıysa açık kodda da satış yok.
 {const w=world({serverOn:false});await ready(w);ok(w.S.enabled===false,'server flag off');ok(!w.S.render().includes('data-afp-growth-buy'),'no buy buttons when server off');}
 // 3. Fiyatlar Play'den; kaçış; hedef seçimi; revizyon farkı; doğru satın alma.
 {const w=world({prepRev:9});await ready(w);ok(w.S.enabled===true,'enabled when client+server+native');ok(w.log.some(x=>x[0]==='products'),'queried Play prices');
  const h=w.S.render();ok(h.includes('₺29,99'),'Play price shown');ok(h.includes('&lt;img')&&!h.includes('<img src=x>'),'price escaped');ok(h.includes('Taslak fiyat: 79,99 TL'),'missing Play price stays draft');
  ok(/data-afp-growth-buy="afp_growth_small_v1" disabled/.test(h),'pack disabled until target chosen');ok(!h.includes('value="locked"')&&!h.includes('value="premium"')&&!h.includes('value="max"'),'only eligible targets');
  await w.S.buy('afp_growth_small_v1');ok(!w.log.some(x=>x[1]==='/prepare'),'no prepare without target');
  w.fire('change',{matches:()=>true,value:'locked'});await w.S.buy('afp_growth_small_v1');ok(!w.log.some(x=>x[1]==='/prepare'),'locked target refused locally');
  w.fire('change',{matches:()=>true,value:'trophy'});await w.S.buy('afp_growth_medium_v1');ok(!w.log.some(x=>x[1]==='/prepare'),'no buy without Play price');
  await w.S.buy('afp_growth_small_v1');const p=w.log.find(x=>x[1]==='/prepare');ok(p&&p[2].productId==='afp_growth_small_v1'&&p[2].target==='trophy'&&p[3]==='Bearer jwt-u1','prepare carries product/target/auth');
  ok(!w.log.some(x=>x[0]==='buy'),'revision mismatch blocks native buy');ok(w.el.innerHTML.includes('Önce eşitle'),'tells user to sync');}
 {const w=world();await ready(w);w.fire('change',{matches:()=>true,value:'trophy'});await w.S.buy('afp_growth_small_v1');const b=w.log.find(x=>x[0]==='buy');ok(b&&b[1]==='afp_growth_small_v1'&&b[2]===ACC&&b[3]===INT,'native buy with account+intent');
  await w.S.buy('afp_premium_season_v1');ok(w.log.filter(x=>x[0]==='buy').length===2&&w.log.filter(x=>x[1]==='/prepare')[1][2].target===null,'pass needs no target');}
 {const w=world({seen:null});await ready(w);w.fire('change',{matches:()=>true,value:'trophy'});await w.S.buy('afp_growth_small_v1');ok(!w.log.some(x=>x[1]==='/prepare'),'never-synced account blocked');}
 // 4. Teslim: tek adım ilerideki revizyonda yerel kayda fark eklenir; tekrar gelirse eklenmez.
 {const w=world();await ready(w);w.server.verify.push(grant(8));
  ok(w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-123456789012',intent:INT})===true,'purchase event queued');await flush();
  ok(w.profile.credits===750&&w.profile.shards.trophy===5&&w.profile.afpMG.runes.common===16&&w.profile.afpMG.runes.platinum===1,'delta applied once');
  ok(JSON.parse(w.store.get('afpCloudLastSeenV1')).revision===8&&JSON.parse(w.store.get('afpCloudLastSeenV1')).coins===750,'last-seen revision advanced');ok(queue(w).length===0,'queue cleared');
  const v=w.log.find(x=>x[1]==='/verify');ok(v[2].purchaseToken==='tok-123456789012'&&v[2].productId==='afp_growth_small_v1','verify payload');
  w.server.verify.push({...grant(8),duplicate:true});w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-123456789012'});await flush();ok(w.profile.credits===750,'duplicate not applied twice');
  w.server.verify.push(grant(9,{credits:500}));w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-2-123456789012'});await flush();ok(w.profile.credits===1250,'second real purchase applies');}
 // 5. Bulut bu cihazdan ileride: yerel kayda dokunulmaz, buluttan geri yükleme istenir.
 {const w=world();await ready(w);w.server.verify.push(grant(11));w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-123456789012'});await flush();ok(w.profile.credits===250&&queue(w).length===0,'gap: no local change, queue done');ok(w.el.innerHTML.includes('Buluttan geri yükle'),'gap: restore message');}
 // 6. Üst sınır: kesme yok.
 {const w=world({profile:{credits:999800,shards:{},afpMG:{runes:{}},seasonPass:{season:8}}});await ready(w);w.server.verify.push(grant(8));w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-123456789012'});await flush();ok(w.profile.credits===999800,'cap: no truncation');}
 // 7. Kayıt başarısızsa geri alınır.
 {const w=world({saveOk:false});await ready(w);w.server.verify.push(grant(8));w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-123456789012'});await flush();ok(w.profile.credits===250&&w.profile.shards.trophy===2&&w.profile.afpMG.runes.common===1&&JSON.parse(w.store.get('afpCloudLastSeenV1')).revision===7,'save failure rolled back');}
 // 8. Sezon bileti.
 {const w=world();await ready(w);w.server.verify.push(grant(8,{productId:'afp_premium_season_v1',target:null,credits:0,runes:{},shards:0,seasonPass:true}));w.S.onNativeEvent({type:'purchase',productId:'afp_premium_season_v1',purchaseToken:'tok-123456789012'});await flush();ok(w.profile.seasonPass.premiumUnlocked===true&&w.profile.credits===250,'pass unlocked');}
 // 9. Bekleyen, ağ hatası, kesin ret, iptal, hata.
 {const w=world();await ready(w);w.server.verify.push({ok:true,status:'PENDING'});w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-123456789012'});await flush();ok(queue(w).length===1&&w.profile.credits===250,'pending kept in queue');
  w.server.verify.push(new Error('offline'));w.S.onNativeEvent({type:'restore_complete',count:1});await flush();ok(queue(w).length===1,'network error keeps queue');
  w.server.verify.push({status:409,error:'purchase_revoked'});w.S.onNativeEvent({type:'restore_complete',count:1});await flush();ok(queue(w).length===0&&w.el.innerHTML.includes('iade'),'refunded purchase dropped with message');
  w.server.verify.push({status:503,error:'store_unavailable'});w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-9-123456789012'});await flush();ok(queue(w).length===1,'server outage keeps queue');
  ok(w.S.onNativeEvent({type:'pending'})&&w.el.innerHTML.includes('Ödeme bekleniyor'),'pending message');ok(w.S.onNativeEvent({type:'cancelled'})&&w.el.innerHTML.includes('Ücret alınmadı'),'cancel message');ok(w.S.onNativeEvent({type:'error',retryable:true})&&w.el.innerHTML.includes('tekrar dene'),'retryable error message');
  ok(w.S.onNativeEvent({type:'purchase',productId:'evil',purchaseToken:'tok-123456789012'})===false&&w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'x'})===false,'malformed purchase rejected');
  ok(w.S.onNativeEvent('{bad json')===false,'bad json rejected');}
 // 9b. Sezon değişti / minyon artık uygun değil: ödül yok, tüketim yok, kullanıcıya otomatik iade bilgisi.
 {const w=world();await ready(w);w.server.verify.push({status:409,error:'season_ineligible'});w.S.onNativeEvent({type:'purchase',productId:'afp_premium_season_v1',purchaseToken:'tok-s9-123456789012'});await flush();
  ok(queue(w).length===0&&w.profile.seasonPass.premiumUnlocked===false&&w.el.innerHTML.includes('otomatik iade'),'season change: no grant, refund note');
  w.server.verify.push({status:403,error:'account_mismatch'});w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-am-123456789012'});await flush();
  ok(w.profile.credits===250&&w.el.innerHTML.includes('o hesapla giriş')&&!w.el.innerHTML.includes('otomatik iade'),'other account purchase explained');
  ok(/<select data-afp-growth-target="1"[^>]*max-width:100%/.test(w.S.render()),'selector cannot overflow card width');}
 // 9c. Bilet bu sezon (ör. 5.000 krediyle) açıksa Play bileti satın alınamaz.
 {const w=world({profile:{credits:250,shards:{},afpMG:{runes:{}},seasonPass:{season:8,premiumUnlocked:true}}});await ready(w);const h=w.S.render();
  ok(h.includes('BU SEZON AÇIK')&&!h.includes('data-afp-growth-buy="afp_premium_season_v1"'),'owned pass not offered');await w.S.buy('afp_premium_season_v1');ok(!w.log.some(x=>x[1]==='/prepare'),'owned pass no prepare');}
 // 10. Hesap değişince eski hesabın kuyruğu yeni hesapla gönderilmez; geri dönünce gönderilir.
 {const w=world();await ready(w);w.server.verify.push(new Error('offline'));w.S.onNativeEvent({type:'purchase',productId:'afp_growth_small_v1',purchaseToken:'tok-123456789012'});await flush();
  w.setSession('u2');const before=w.log.filter(x=>x[1]==='/verify').length;w.S.onNativeEvent({type:'restore_complete',count:1});await flush();ok(w.log.filter(x=>x[1]==='/verify').length===before&&queue(w).length===1,'other account does not send queued token');
  w.setSession('u1');w.server.verify.push(grant(8));w.S.onNativeEvent({type:'restore_complete',count:1});await flush();ok(queue(w).length===0&&w.profile.credits===750,'original account recovers purchase');}
 // 11. Geri yükleme yerel köprüyü çağırır.
 {const w=world();await ready(w);w.S.restore();ok(w.log.some(x=>x[0]==='restore'),'restore calls Play');}
 console.log(JSON.stringify({checks:count,scope:'VM; sales forced on in a test copy; mocked Play bridge and server; no real payment'}));
})().catch(e=>{console.error(e);process.exit(1)});
