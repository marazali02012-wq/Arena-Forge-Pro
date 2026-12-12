'use strict';
// Preserve newer PKCE attempts across delayed browser and Android callbacks.
module.exports=function patchGoogle(src){
 const start=src.indexOf('/* Web-only Google OAuth with PKCE.');
 const end=src.indexOf('</script>',start);
 if(start<0||end<0)throw Error('Google module missing');
 let body=src.slice(start,end);
 for(const [storage,key,get,stop] of [['sessionStorage','PENDING','getPending','return;'],['localStorage','NATIVE_PENDING','getNativePending','return true;']]){
   const guard='if('+get+'()?.tx!==tx)'+stop;
   const marker='const session=api.completeExternal(r.data,attempt);';
   const offset=key==='PENDING'?body.indexOf('async function complete()'):body.indexOf('async function completeFromApp(');
   const i=body.indexOf(marker,offset);
   const removal=storage+'.removeItem('+key+')';
   const last=body.indexOf('finally{',i);
   const j=body.indexOf(removal,last);
   if(offset<0||i<0||last<0||j<0||body.includes(guard))throw Error('Unexpected OAuth source');
   body=body.slice(0,j)+'if(tx&&'+get+'()?.tx===tx)'+body.slice(j);
   body=body.slice(0,i)+guard+'\n      '+body.slice(i);
 }
 return src.slice(0,start)+body+src.slice(end);
};
