(() => {
  const v = Object.create(null);
  const inc = key => { v[key] = (v[key] || 0) + 1; };
  const contexts = new WeakSet();
  const wrap = (proto, key, call) => {
    if (!proto || typeof proto[key] !== 'function') return;
    const fn = proto[key];
    proto[key] = function(...args) { return call.call(this, fn, args); };
  };
  wrap(HTMLCanvasElement.prototype, 'getContext', function(fn, args) {
    const result = Reflect.apply(fn, this, args);
    if (result && !contexts.has(result)) {
      contexts.add(result); inc('context.' + args[0]);
      inc('context.' + args[0] + (this.isConnected ? '.attached' : '.detached'));
    }
    return result;
  });
  for (const type of [window.WebGLRenderingContext, window.WebGL2RenderingContext]) {
    if (!type) continue;
    for (const method of ['createTexture','deleteTexture','texImage2D','createBuffer','deleteBuffer']) {
      if (!Object.hasOwn(type.prototype, method)) continue;
      wrap(type.prototype, method, function(fn, args) {
        const result = Reflect.apply(fn, this, args);
        if (result || !method.startsWith('create')) inc('webgl.'+method);
        return result;
      });
    }
  }
  if (window.ImageBitmap) wrap(ImageBitmap.prototype, 'close', function(fn,args) {
    if (this.width>0 && this.height>0) inc('bitmap.close');
    return Reflect.apply(fn,this,args);
  });
  wrap(window, 'createImageBitmap', function(fn,args) {
    return Reflect.apply(fn,this,args).then(x => { inc('bitmap.created'); return x; });
  });
  const intervals = new Set();
  wrap(window,'setInterval',function(fn,args) {
    const id = Reflect.apply(fn,this,args); intervals.add(id); inc('interval.created'); return id;
  });
  for (const key of ['clearInterval','clearTimeout']) wrap(window,key,function(fn,args) {
    const id = args[0];
    if (intervals.delete(id)) inc('interval.cleared');
    return Reflect.apply(fn,this,args);
  });
  Object.defineProperty(window,'__arenaAllocationCounters',{value:()=>({...v,activeIntervals:intervals.size})});
})();
