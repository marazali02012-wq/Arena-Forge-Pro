(() => {
 const counts={same:0,changed:0};
 const p=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');
 Object.defineProperty(HTMLImageElement.prototype,'src',{...p,set(v){
  if(this.id==='homeAvatar' && String(new Error().stack).includes('af327StartBattle'))counts[this.getAttribute('src')===String(v)?'same':'changed']++;
  return p.set.call(this,v);
 }});
 window.__qaAvatarWrites=()=>({...counts});
})();
