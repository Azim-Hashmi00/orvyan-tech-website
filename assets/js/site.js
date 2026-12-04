/* Orvyan Tech v4. Behaviour: header, menu, reveal, year, form tracking. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.remove('no-js');

  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  var head = document.querySelector('.site-head');
  if (head) {
    var onScroll = function () { head.classList.toggle('scrolled', window.scrollY > 6); };
    onScroll(); window.addEventListener('scroll', onScroll, { passive: true });
  }

  var btn = document.getElementById('menuBtn'), nav = document.getElementById('nav');
  if (btn && nav) {
    var close = function () { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); };
    btn.addEventListener('click', function () {
      var o = nav.classList.toggle('open'); btn.setAttribute('aria-expanded', o ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  }

  var els = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    els.forEach(function (e) { e.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    els.forEach(function (e) { io.observe(e); });
  }

  /* analytics events (GA4 is loaded in <head>); safe if blocked */
  function track(name, params) { try { if (window.gtag) window.gtag('event', name, params || {}); } catch (e) {} }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    if (h.indexOf('wa.me') > -1) track('whatsapp_click', { link_url: h });
    else if (h.indexOf('mailto:') === 0) track('email_click');
    else if (h.indexOf('tel:') === 0) track('phone_click');
    else if (a.classList.contains('cta') && h.indexOf('contact') > -1) track('consultation_click', { page: location.pathname });
  });
  var f = document.getElementById('contactForm');
  if (f) f.addEventListener('submit', function () { track('generate_lead', { form: 'contact' }); });
  window.orvyanTrack = track;
})();

/* ---- theme toggle: remembers the choice, follows the phone until then ---- */
(function(){
  var root = document.documentElement;
  var saved = null;
  try { saved = localStorage.getItem('orvyan-theme'); } catch(e){}
  if (saved) root.setAttribute('data-theme', saved);
  var btn = document.getElementById('themeBtn');
  if (!btn) return;
  btn.addEventListener('click', function(){
    var cur = root.getAttribute('data-theme');
    if (!cur) cur = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    var next = cur === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('orvyan-theme', next); } catch(e){}
  });
})();

/* ---- nav dropdowns: click on mobile, hover on desktop ---- */
(function(){
  var items = document.querySelectorAll('.nav-item.has-menu');
  items.forEach(function(item){
    var link = item.querySelector(':scope > a');
    link.addEventListener('click', function(ev){
      if (window.innerWidth > 960) return;      // desktop follows the link
      ev.preventDefault();
      var open = item.classList.contains('open');
      items.forEach(function(i){ i.classList.remove('open'); });
      if (!open) item.classList.add('open');
    });
  });
  document.addEventListener('click', function(ev){
    if (!ev.target.closest('.nav-item.has-menu')) items.forEach(function(i){ i.classList.remove('open'); });
  });
})();

/* ---- services and industries tabs ---- */
(function(){
  function wire(tabSel, panelSel, attr){
    var tabs = document.querySelectorAll(tabSel), panels = document.querySelectorAll(panelSel);
    if (!tabs.length) return;
    tabs.forEach(function(tab){
      tab.addEventListener('click', function(){
        var id = tab.getAttribute(attr);
        tabs.forEach(function(t){ t.classList.toggle('on', t === tab); t.setAttribute('aria-selected', t === tab ? 'true' : 'false'); });
        panels.forEach(function(p){ p.classList.toggle('on', p.getAttribute('data-panel') === id); });
      });
    });
  }
  wire('.svc-tab', '.svc-panel', 'data-tab');
  wire('.ind-tab', '.ind-panel', 'data-tab');
})();
