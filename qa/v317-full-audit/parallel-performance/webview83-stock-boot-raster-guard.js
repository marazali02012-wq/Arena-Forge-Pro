/* QA only, ES2015 syntax for Android WebView 83. Install before expected response
   via Page.addScriptToEvaluateOnNewDocument; verify SHA of loaded game's HTML outside
   this observer. No own pixel reads, no callback scheduling; no pixel/HTML retention. */
(function () {
  'use strict';
  var original = CanvasRenderingContext2D.prototype.getImageData;
  var counts = {boot: {af321Build: 0, afp286BossNormalize: 0, other: 0}};
  var phase = 'boot';
  var active = true;
  function read() {
    return {phases: counts, active: active, ready: window.afp309BootReady === true};
  }
  CanvasRenderingContext2D.prototype.getImageData = function () {
    if (active) {
      var stack = String(new Error().stack || '');
      var row = counts[phase];
      // Pin to the exact stock V320 source map. Candidate source offsets must be
      // remapped and independently inspected; unmatched outcomes remain "other".
      if (/:11166:\d+/.test(stack) && /\bat build\b/.test(stack)) row.af321Build++;
      else if (/:16981:\d+/.test(stack)) row.afp286BossNormalize++;
      else row.other++;
    }
    return original.apply(this, arguments);
  };
  window.__qaWebViewRaster = {
    mark: function (next) {
      if (next !== 'signinIdle' && next !== 'guestEntry' && next !== 'hubIdle') throw new Error('unknown phase');
      if (!counts[next]) counts[next] = {af321Build: 0, afp286BossNormalize: 0, other: 0};
      phase = next;
    },
    read: read,
    stop: function () {
      active = false;
      CanvasRenderingContext2D.prototype.getImageData = original;
      return read();
    }
  };
})();
