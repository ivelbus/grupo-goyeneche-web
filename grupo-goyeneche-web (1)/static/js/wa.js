/* Menú de WhatsApp: el cliente elige el motivo y se abre WhatsApp con el mensaje preparado. Sin datos ni cookies. */
(function () {
  function init() {
    var menu = document.getElementById('wa-menu');
    if (!menu) return;
    var opener = null;
    function open(e, el) {
      e.preventDefault();
      opener = el;
      menu.hidden = false;
      document.querySelectorAll('[data-wa-menu]').forEach(function (b) { b.setAttribute('aria-expanded', 'true'); });
      var first = menu.querySelector('.wa-menu-list a');
      if (first) first.focus();
    }
    function close() {
      menu.hidden = true;
      document.querySelectorAll('[data-wa-menu]').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
      if (opener) opener.focus();
    }
    document.querySelectorAll('[data-wa-menu]').forEach(function (b) {
      b.setAttribute('aria-expanded', 'false');
      b.addEventListener('click', function (e) { open(e, b); });
    });
    menu.querySelector('[data-wa-close]').addEventListener('click', close);
    menu.querySelectorAll('.wa-menu-list a').forEach(function (a) { a.addEventListener('click', function () { setTimeout(close, 300); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) close(); });
    document.addEventListener('click', function (e) {
      if (!menu.hidden && !menu.contains(e.target) && !e.target.closest('[data-wa-menu]')) close();
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* Mapa de Google bajo demanda: no se carga nada de Google hasta que el usuario lo pide. */
(function () {
  function init() {
    document.querySelectorAll('[data-map-load]').forEach(function (b) {
      b.addEventListener('click', function () {
        var box = b.closest('[data-map-src]');
        var f = document.createElement('iframe');
        f.src = box.getAttribute('data-map-src');
        f.title = box.getAttribute('data-map-title') || 'Google Maps';
        f.loading = 'lazy';
        f.referrerPolicy = 'no-referrer-when-downgrade';
        f.setAttribute('allowfullscreen', '');
        box.innerHTML = '';
        box.classList.add('is-loaded');
        box.appendChild(f);
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* Galería de la ficha del coche */
(function () {
  function init() {
    var main = document.querySelector('.car-main');
    if (!main) return;
    document.querySelectorAll('.car-thumb').forEach(function (b, i) {
      if (i === 0) b.classList.add('is-active');
      b.addEventListener('click', function () {
        main.removeAttribute('data-t');
        main.src = b.getAttribute('data-src');
        document.querySelectorAll('.car-thumb').forEach(function (x) { x.classList.remove('is-active'); });
        b.classList.add('is-active');
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
