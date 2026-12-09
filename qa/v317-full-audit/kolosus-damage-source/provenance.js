// Isolated QA observer: do not set combat source or change damage, proc chance, or timers.
function createStatusOwners(){
 const map=new WeakMap();
 return {
  remember(previous,next,owner){
   if(next&&next!==previous&&owner)map.set(next,owner);
  },
  read(status){return map.get(status);}
 };
}
if(typeof module!=='undefined')module.exports={createStatusOwners};
