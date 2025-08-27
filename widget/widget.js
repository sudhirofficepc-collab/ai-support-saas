(function () {
  var PK = (document.currentScript && document.currentScript.getAttribute('data-tenant')) || 'dev';
  var iframe = document.createElement('iframe');
  iframe.src = 'http://localhost/widget/frame?pk=' + encodeURIComponent(PK);
  iframe.style.position = 'fixed';
  iframe.style.bottom = '20px';
  iframe.style.right = '20px';
  iframe.style.width = '360px';
  iframe.style.height = '520px';
  iframe.style.border = '0';
  iframe.style.zIndex = '999999';
  iframe.allow = 'clipboard-write;';
  function ready() { document.body.appendChild(iframe); }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', ready);
  } else ready();
})();
