/* Gestión de consentimiento de cookies (Grupo Goyeneche).
   - Ninguna cookie no necesaria se instala antes de que el usuario acepte.
   - "Rechazar" está al mismo nivel que "Aceptar" (Guía de cookies AEPD, 2023).
   - El consentimiento se guarda 12 meses en localStorage y puede cambiarse desde el pie. */
(function () {
  var CFG = window.GONE_CONFIG || {};
  var KEY = 'gone_consent';
  var VERSION = 1;
  var MAX_AGE_MS = 365 * 24 * 3600 * 1000;
  var es = (CFG.lang || document.documentElement.lang) !== 'en';
  var L = es ? {
    title: 'Tu privacidad',
    text: 'Usamos cookies técnicas necesarias para que la web funcione. Con tu permiso, usaríamos también cookies de analítica para medir de forma agregada cómo se usa la web y mejorarla. Puedes aceptarlas, rechazarlas o elegir. Más información en la ',
    policy: 'política de cookies',
    accept: 'Aceptar todas', reject: 'Rechazar todas', config: 'Configurar',
    panel: 'Configurar cookies', save: 'Guardar mi elección',
    necTitle: 'Necesarias (siempre activas)',
    necText: 'Guardan tu elección sobre cookies y permiten el funcionamiento básico y la seguridad de la web. No requieren consentimiento.',
    anaTitle: 'Analítica',
    anaText: 'Nos ayudan a saber cuántas personas visitan la web y qué páginas leen, de forma agregada. Solo se activan si las aceptas.',
    on: 'Activadas', off: 'Desactivadas', close: 'Cerrar'
  } : {
    title: 'Your privacy',
    text: 'We use technical cookies that are necessary for the website to work. With your permission, we would also use analytics cookies to measure, in aggregate, how the site is used and improve it. You can accept, reject or choose. More information in our ',
    policy: 'cookie policy',
    accept: 'Accept all', reject: 'Reject all', config: 'Settings',
    panel: 'Cookie settings', save: 'Save my choice',
    necTitle: 'Necessary (always on)',
    necText: 'They store your cookie choice and enable the basic operation and security of the site. They do not require consent.',
    anaTitle: 'Analytics',
    anaText: 'They help us know, in aggregate, how many people visit the site and which pages they read. Only enabled if you accept them.',
    on: 'On', off: 'Off', close: 'Close'
  };

  function read() {
    try {
      var c = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (!c || c.v !== VERSION || (Date.now() - c.t) > MAX_AGE_MS) return null;
      return c;
    } catch (e) { return null; }
  }
  function save(analytics) {
    var c = { v: VERSION, t: Date.now(), analytics: !!analytics };
    try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {}
    apply(c);
    hideBanner();
    closePanel();
  }
  function deleteAnalyticsCookies() {
    document.cookie.split(';').forEach(function (p) {
      var name = p.split('=')[0].trim();
      if (/^_ga|^_gid|^_gat/.test(name)) {
        var host = location.hostname;
        document.cookie = name + '=; Max-Age=0; path=/';
        document.cookie = name + '=; Max-Age=0; path=/; domain=' + host;
        document.cookie = name + '=; Max-Age=0; path=/; domain=.' + host.replace(/^www\./, '');
      }
    });
  }
  var gaLoaded = false;
  function apply(c) {
    if (c && c.analytics && CFG.ga4 && !gaLoaded) {
      gaLoaded = true;
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { dataLayer.push(arguments); };
      gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'granted' });
      gtag('js', new Date());
      gtag('config', CFG.ga4, { anonymize_ip: true });
      var s = document.createElement('script');
      s.async = true;
      s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(CFG.ga4);
      document.head.appendChild(s);
    }
    if (c && !c.analytics) {
      if (window.gtag) gtag('consent', 'update', { analytics_storage: 'denied' });
      deleteAnalyticsCookies();
    }
  }

  var banner, modal;
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (html != null) e.innerHTML = html;
    return e;
  }
  function buildBanner() {
    banner = el('section', { 'class': 'ck-banner', role: 'region', 'aria-label': L.title });
    banner.innerHTML =
      '<h2>' + L.title + '</h2>' +
      '<p>' + L.text + '<a href="' + CFG.cookies + '">' + L.policy + '</a>.</p>' +
      '<div class="ck-actions">' +
      '<button type="button" class="btn btn-green" data-ck="accept">' + L.accept + '</button>' +
      '<button type="button" class="btn btn-green" data-ck="reject">' + L.reject + '</button>' +
      '<button type="button" class="btn btn-plain" data-ck="config">' + L.config + '</button>' +
      '</div>';
    document.body.appendChild(banner);
    banner.addEventListener('click', function (e) {
      var a = e.target.getAttribute('data-ck');
      if (a === 'accept') save(true);
      if (a === 'reject') save(false);
      if (a === 'config') openPanel();
    });
  }
  function hideBanner() { if (banner) banner.hidden = true; }
  function openPanel() {
    var c = read();
    var checked = c && c.analytics ? 'checked' : '';
    if (!modal) {
      modal = el('div', { 'class': 'ck-modal', role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'ck-title' });
      document.body.appendChild(modal);
      modal.addEventListener('click', function (e) {
        var a = e.target.getAttribute('data-ck');
        if (e.target === modal || a === 'close') closePanel();
        if (a === 'save') save(document.getElementById('ck-analytics').checked);
        if (a === 'accept') save(true);
        if (a === 'reject') save(false);
      });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && modal && !modal.hidden) closePanel(); });
    }
    modal.innerHTML =
      '<div class="ck-panel">' +
      '<h2 id="ck-title">' + L.panel + '</h2>' +
      '<div class="ck-cat"><div class="ck-cat-head"><strong>' + L.necTitle + '</strong></div><p>' + L.necText + '</p></div>' +
      '<div class="ck-cat"><div class="ck-cat-head"><label for="ck-analytics"><strong>' + L.anaTitle + '</strong></label>' +
      '<input type="checkbox" id="ck-analytics" ' + checked + ' style="width:22px;height:22px"></div><p>' + L.anaText + '</p></div>' +
      '<div class="ck-actions">' +
      '<button type="button" class="btn btn-green" data-ck="save">' + L.save + '</button>' +
      '<button type="button" class="btn btn-green" data-ck="accept">' + L.accept + '</button>' +
      '<button type="button" class="btn btn-green" data-ck="reject">' + L.reject + '</button>' +
      '<button type="button" class="btn btn-plain" data-ck="close">' + L.close + '</button>' +
      '</div></div>';
    modal.hidden = false;
    var first = modal.querySelector('input,button');
    if (first) first.focus();
  }
  function closePanel() { if (modal) modal.hidden = true; }

  function init() {
    var c = read();
    if (c) apply(c); else buildBanner();
    document.querySelectorAll('[data-cookie-settings]').forEach(function (b) {
      b.addEventListener('click', openPanel);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
