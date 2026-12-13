'use strict';
// Server only. Call after verifying the source pin. Keep data URLs distinct.
module.exports=function lean(html){
 let n=0;
 const result=html.toString().replace(/data:image\/(?:webp|png);base64,[A-Za-z0-9+/=]+/g,
  ()=> 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///ywAAAAAAQABAAACAUwAOw==#'+(++n));
 if(n!==1039)throw Error('unexpected RC327 image inventory');
 return result;
};
