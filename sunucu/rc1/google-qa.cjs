'use strict';
// Run locally with Node 22+. No credentials, auth codes or user identifiers in logs.
const {createHash,randomBytes}=require('node:crypto'),http=require('node:http');
const api='https://skosusebczjuzowgslnn.supabase.co/auth/v1';
const callback='http://localhost:3000/';
const nonce=()=>randomBytes(32).toString('base64url');
async function check(key,request=fetch){
 if(!/^sb_publishable_[\w-]{24,128}$/.test(key))throw Error('QA publishable key required');
 const headers={apikey:key};
 const settings=await request(api+'/settings',{headers});
 if(!settings.ok||!(await settings.json()).external?.google)throw Error('Google provider disabled');
 const verifier=nonce(),challenge=createHash('sha256').update(verifier).digest('base64url');
 const url=api+'/authorize?'+new URLSearchParams({provider:'google',redirect_to:callback,code_challenge:challenge,code_challenge_method:'s256'});
 async function finish(code,verify){
  const res=await request(api+'/token?grant_type=pkce',{method:'POST',headers:{...headers,'Content-Type':'application/json'},body:JSON.stringify({auth_code:code,code_verifier:verifier})});
  if(!res.ok)throw Error('PKCE failed');
  const session=await res.json();
  if(!session.access_token)throw Error('session missing');
  const auth={...headers,Authorization:'Bearer '+session.access_token};
  try{
   const response=await request(api+'/user',{headers:auth});
   const user=await response.json();
   if(!response.ok||!user.id||user.id!==session.user?.id||user.is_anonymous||user.app_metadata?.provider!=='google'||
     !user.identities?.some(i=>i.provider==='google'))throw Error('Google identity not verified');
   if(verify)await verify(user.id,auth);
  }finally{
   const logout=await request(api+'/logout?scope=local',{method:'POST',headers:auth});
   if(!logout.ok)throw Error('local logout failed');
  }
 }
 return {url,finish};
}
module.exports=check;
if(require.main===module)check(process.env.AFP_STAGE_PUBLISHABLE).then(({url,finish})=>{
 let started=false,used=false;
 const server=http.createServer(async(req,res)=>{
  res.setHeader('Cache-Control','no-store');res.setHeader('Referrer-Policy','no-referrer');
  if(req.headers.host!=='localhost:3000'||req.method!=='GET'){res.writeHead(403);return res.end()}
  const u=new URL(req.url,callback);
  if(u.pathname!=='/'||used){res.writeHead(404);return res.end()}
  if(!started&&!u.search){started=true;res.writeHead(302,{Location:url});return res.end()}
  if(!started||!u.searchParams.get('code')){res.writeHead(400);return res.end('Google callback missing')}
  used=true;
  try{await finish(u.searchParams.get('code'));res.end('Google QA passed');console.log('Google QA passed')}
  catch{res.writeHead(400);res.end('Google QA failed');process.exitCode=1}
  finally{server.close()}
 });
 server.listen(3000,'127.0.0.1',()=>console.log('Open '+callback));
 setTimeout(()=>{if(!used){process.exitCode=1;server.close()}},300000).unref();
}).catch(e=>{console.error(e.message);process.exitCode=1});
