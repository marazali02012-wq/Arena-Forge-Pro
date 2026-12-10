(function () {
  'use strict';
  if (document.getElementById('afpQ08ResultGuideCss')) return;
  const end = document.getElementById('end');
  if (!end) return;
  const css = document.createElement('style');
  css.id = 'afpQ08ResultGuideCss';
  css.textContent = 'html.afpQ08-result-visible #afpGuide,html.afpQ08-result-visible #afpGuideRing,html.afpQ08-result-visible #afpGuideRing2{display:none!important}';
  document.head.appendChild(css);
  function sync() {
    const style = getComputedStyle(end);
    const shown = end.classList.contains('af39-res') && !end.hidden &&
      !end.classList.contains('hide') && style.display !== 'none' &&
      style.visibility !== 'hidden' && end.getClientRects().length > 0;
    document.documentElement.classList.toggle('afpQ08-result-visible', shown);
  }
  new MutationObserver(sync).observe(end, {attributes:true,attributeFilter:['class','style','hidden']});
  sync();
})();
