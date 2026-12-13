const vm=require('node:vm'),assert=require('node:assert/strict'),test=require('node:test');
const source=require('fs').readFileSync(process.env.AFP_HTML,'utf8');
const html=process.env.AFP_PACKAGED==='1'?source:require('./patch-google.cjs')(source);
const a=html.indexOf('/* Web-only Google OAuth with PKCE.');
const script=new vm.Script(html.slice(a,html.indexOf('</script>',a)));
for(const native of [false,true])test('late PKCE response preserves new attempt '+(native?'Android':'Web'),async()=>{
 let tx='old',signed=0;
 const location=new URL(native?'https://appassets.androidplatform.net/':'https://example.test/');
 const origin=native?'test://auth-callback':location.origin;
 const storage={getItem:()=>JSON.stringify({tx,origin,created:Date.now(),verifier:'test'}),removeItem:()=>{tx=null}};
 const ctx={location,sessionStorage:storage,localStorage:storage,URL,URLSearchParams,AbortController,setTimeout,clearTimeout,
   AFPAndroidAuth:{redirectUri:()=>origin,openExternal(){}},
   AFPCloudAuth:{beginExternal:()=>1,completeExternal:()=>{signed++;return {}}},
   fetch:async()=>{tx='new';return {ok:true,status:200,text:async()=>'{}',json:async()=>({})}}};
 ctx.window=ctx;script.runInNewContext(ctx);
 const query='?afp_google=1&afp_tx=old&code=test';
 if(native)await ctx.AFPGoogleOAuth.completeFromApp(origin+query);
 else{location.search=query;await ctx.AFPGoogleOAuth.complete()}
 assert.equal(tx,'new');assert.equal(signed,0);
});
