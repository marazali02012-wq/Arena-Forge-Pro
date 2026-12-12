// Isolated QA only. Never update an existing save or store tokens on disk.
const check=require('./google-qa.cjs'),assert=require('node:assert/strict');
const http=require('node:http'),crypto=require('node:crypto');
const base='https://skosusebczjuzowgslnn.supabase.co/rest/v1/';
let first,attempt,busy=false,done=false;
async function verify(id,headers,first,send=fetch){
 if(first)assert.equal(id,first.id);
 async function request(path,body){
  const res=await send(base+path,{headers:{...headers,'Content-Type':'application/json'},redirect:'error',
   ...(body?{method:'POST',body:JSON.stringify(body)}:{})});
  if(!res.ok)throw Error('QA HTTP '+res.status);
  return res.json();
 }
 const read=()=>request('player_profiles?user_id=eq.'+encodeURIComponent(id)+'&select=user_id,save_revision,level,coins,save_data');
 let rows=await read();
 const created=!first&&rows.length===0;
 if(created){
  const tag=crypto.randomUUID();
  const p_row={user_id:id,level:1,coins:0,nickname:'QA',save_data:{level:1,credits:0,settings:{qaMarker:tag}}};
  assert.equal(await request('rpc/afp_save_profile',{p_row,p_expected:0}),1);
  rows=await read();
  assert.equal(rows[0]?.save_data?.settings?.qaMarker,tag);
 }
 assert.equal(rows.length,1);assert.equal(rows[0].user_id,id);
 assert.ok(Number.isSafeInteger(rows[0].save_revision)&&rows[0].save_revision>0);
 if(first)assert.deepEqual(rows[0],first.row);
 return {id,row:rows[0],created};
}
module.exports=verify;
if(require.main===module){
const server=http.createServer(async(req,res)=>{
 res.setHeader('Cache-Control','no-store');res.setHeader('Referrer-Policy','no-referrer');
 res.setHeader('Content-Type','text/html; charset=utf-8');
 if(req.headers.host!=='localhost:3000'||req.method!=='GET'||busy){res.writeHead(403);return res.end()}
 const u=new URL(req.url,'http://localhost:3000');
 if(u.pathname!=='/'){res.writeHead(404);return res.end()}
 busy=true;
 try{
  if(done)return res.end('QA tamamlandı.');
  if(!u.search){
   attempt=await check(process.env.AFP_STAGE_PUBLISHABLE);
   res.writeHead(302,{Location:attempt.url});return res.end();
  }
  const a=attempt;attempt=null;
  if(!a||!u.searchParams.has('code'))throw Error('callback');
  let snapshot;
  await a.finish(u.searchParams.get('code'),async(id,headers)=>{
   snapshot=await verify(id,headers,first);
  });
  if(first)done=true;
  else first=snapshot;
  console.log(done?'same account and revision restored':snapshot.created?'new isolated save verified':'existing QA save read only');
  console.log('QA session signed out');
  if(done){server.close();return res.end('<h2>QA oturumu kapandı. Aynı hesap ve bulut kaydı doğrulandı.</h2>')}
  res.end('<h2>İlk QA girişi doğrulandı ve oturum kapandı.</h2><a href="/">Aynı Google hesabıyla yeniden giriş yap</a>');
 }catch(e){
  console.error('QA failed',e.name);
  res.end('<h2>QA doğrulanamadı.</h2><a href="/">Yeniden dene</a>');
 }finally{busy=false}
});
server.listen(3000,'127.0.0.1',()=>console.log('Ready'));
}
