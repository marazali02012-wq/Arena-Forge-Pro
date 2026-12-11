'use strict';
const {createHeadlessReplay,createVerifiedMatchWorker}=require('./verified-match-worker.cjs');

function createVerificationStep({verifierDb,starterSha256,opponentSha256,replay}){
 if(!/^[a-f0-9]{64}$/.test(starterSha256||''))throw Error('approved_starter_required');
 if(opponentSha256!==undefined&&!/^[a-f0-9]{64}$/.test(opponentSha256))throw Error('approved_opponent_required');
 const pair=opponentSha256!==undefined;
 const claim=pair?'afp_kt_candidate_claim_verification_pair':'afp_kt_candidate_claim_verification';
 const params=pair?{p_ally_sha256:starterSha256,p_enemy_sha256:opponentSha256}:{p_starter_sha256:starterSha256};
 const verify=createVerifiedMatchWorker({verifierDb,replay});
 return async ()=>{
   const {data,error}=await verifierDb.rpc(claim,params);
   if(error||data===undefined)throw Error('verification_claim_failed');
   return data===null?null:verify(data);
 };
}

const statements={
 afp_kt_candidate_claim_verification:'SELECT public.afp_kt_candidate_claim_verification($1) AS value',
 afp_kt_candidate_claim_verification_pair:'SELECT public.afp_kt_candidate_claim_verification_pair($1,$2) AS value',
 afp_kt_candidate_verifier_inputs:'SELECT public.afp_kt_candidate_verifier_inputs($1) AS value',
 afp_kt_candidate_verified_put:'SELECT public.afp_kt_candidate_verified_put($1) AS value'
};

async function run(){
 const {setTimeout:delay}=require('node:timers/promises');
 const {Pool}=require('pg');
 const {
   AFP_KT_VERIFIER_DATABASE_URL:connectionString,AFP_KT_ASSET:htmlPath,
   AFP_KT_APPROVED_STARTER_SHA256:starterSha256,
   AFP_KT_APPROVED_OPPONENT_SHA256:opponentSha256,CHROMIUM:chromium
 }=process.env;
 if(!connectionString)throw Error('verifier_database_required');
 const replay=createHeadlessReplay({htmlPath,starterSha256,opponentSha256,chromium});
 const pool=new Pool({connectionString,max:1,connectionTimeoutMillis:5000,statement_timeout:5000});
 const verifierDb={rpc:async(name,args)=>{
   const statement=statements[name];
   if(!Object.hasOwn(statements,name))throw Error('unsupported_verifier_rpc');
   const response=await pool.query(statement,Object.values(args));
   return {data:response.rows[0].value,error:null};
 }};
 const step=createVerificationStep({verifierDb,starterSha256,opponentSha256,replay});
 let stopped=false;
 const stop=()=>{stopped=true;};
 process.once('SIGINT',stop);
 process.once('SIGTERM',stop);
 try{
   while(!stopped){
     let result;
     try{result=await step();}
     catch{process.stderr.write('Kolosus verification failed; continuing with the queue\n');}
     if(!result&&!stopped)await delay(2000);
   }
 }finally{
   await pool.end();
 }
}

module.exports={createVerificationStep};
if(require.main===module)run().catch(()=>{process.stderr.write('Kolosus verifier configuration failed\n');process.exitCode=1;});
