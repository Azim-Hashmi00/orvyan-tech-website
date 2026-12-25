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
    var closeDropdowns = function () {
      nav.querySelectorAll('.nav-item.has-menu').forEach(function (item) {
        item.classList.remove('open');
        var link = item.querySelector(':scope > a');
        if (link) link.setAttribute('aria-expanded', 'false');
      });
    };
    var close = function () {
      nav.classList.remove('open');
      btn.setAttribute('aria-expanded', 'false');
      btn.setAttribute('aria-label', 'Open menu');
      closeDropdowns();
    };
    document.addEventListener('click', function (e) { if (nav.classList.contains('open') && !nav.contains(e.target) && !btn.contains(e.target)) close(); });
    window.addEventListener('resize', function () { if (window.innerWidth > 960) close(); });
    btn.addEventListener('click', function () {
      var o = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', o ? 'true' : 'false');
      btn.setAttribute('aria-label', o ? 'Close menu' : 'Open menu');
      if (!o) closeDropdowns();
    });
    nav.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a');
      if (!a) return;
      if (window.innerWidth <= 960 && a.parentElement && a.parentElement.classList.contains('has-menu')) return;
      close();
    });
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
    setTimeout(function () { els.forEach(function (e) { e.classList.add('in'); }); }, 4000);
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
  if (f) {
    var statusEl = document.getElementById('formStatus');
    var submitBtn = f.querySelector('button[type=submit], .cta');
    var defaultBtnHtml = submitBtn ? submitBtn.innerHTML : '';
    var showStatus = function (kind, msg) {
      if (!statusEl) return;
      statusEl.className = 'form-status on ' + kind;
      statusEl.textContent = msg;
    };
    if (window.location.search.indexOf('sent=1') > -1) {
      showStatus('ok', 'Request sent. We reply within 24 hours. If you need an urgent answer, message us on WhatsApp.');
    }
    window.addEventListener('pageshow', function (ev) {
      if (ev.persisted && f.dataset.sent) {
        delete f.dataset.sent;
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.removeAttribute('aria-busy');
          submitBtn.innerHTML = defaultBtnHtml;
        }
      }
    });
    f.addEventListener('submit', function (e) {
      f.querySelectorAll('[aria-invalid="true"]').forEach(function (el) { el.removeAttribute('aria-invalid'); });
      var nameEl = f.querySelector('[name="name"]');
      var emailEl = f.querySelector('[name="email"]');
      var msgEl = f.querySelector('[name="message"]');
      var bad = null;
      if (nameEl && !nameEl.value.trim()) bad = nameEl;
      else if (emailEl && (!emailEl.value.trim() || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailEl.value.trim()))) bad = emailEl;
      else if (msgEl && msgEl.value.trim().length < 5) bad = msgEl;
      if (bad) {
        e.preventDefault();
        bad.setAttribute('aria-invalid', 'true');
        bad.focus();
        showStatus('err', 'Please enter your name, a valid email address, and a short note about what you would like to automate.');
        return;
      }
      if (f.dataset.sent) { e.preventDefault(); return; }
      f.dataset.sent = '1';
      showStatus('ok', 'Sending your request. If you are not redirected shortly, email orvyan.ai@gmail.com or message us on WhatsApp.');
      if (submitBtn) { submitBtn.disabled = true; submitBtn.setAttribute('aria-busy', 'true'); submitBtn.textContent = 'Sending...'; }
      track('generate_lead', { form: 'contact' });
    });
  }
  window.orvyanTrack = track;
})();

/* ---- nav dropdowns: click on mobile, hover on desktop ---- */
(function(){
  var items = document.querySelectorAll('.nav-item.has-menu');
  items.forEach(function(item){
    var link = item.querySelector(':scope > a');
    if (!link) return;
    link.setAttribute('aria-expanded', 'false');
    link.addEventListener('click', function(ev){
      if (window.innerWidth > 960) return;      // desktop follows the link
      ev.preventDefault();
      var open = item.classList.contains('open');
      items.forEach(function(i){
        i.classList.remove('open');
        var l = i.querySelector(':scope > a');
        if (l) l.setAttribute('aria-expanded','false');
      });
      if (!open) { item.classList.add('open'); link.setAttribute('aria-expanded','true'); }
    });
  });
  document.querySelectorAll('.nav-menu a').forEach(function(link){
    link.addEventListener('click', function(){
      items.forEach(function(i){
        i.classList.remove('open');
        var l = i.querySelector(':scope > a');
        if (l) l.setAttribute('aria-expanded','false');
      });
      var nav = document.getElementById('nav');
      if (nav) nav.classList.remove('open');
    });
  });
  document.addEventListener('click', function(ev){
    if (!ev.target.closest('.nav-item.has-menu')) {
      items.forEach(function(i){
        i.classList.remove('open');
        var l = i.querySelector(':scope > a');
        if (l) l.setAttribute('aria-expanded','false');
      });
    }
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
