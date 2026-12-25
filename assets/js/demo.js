/* Orvyan live demo. Voice or typing. Brain: /.netlify/functions/agent, with a built-in scripted fallback. */
(function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); }, $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  if (!$('#dm-go')) return;
  var logEl = $('#dm-log'), bars = $('#dm-bars'), stt = $('#dm-stt'), tm = $('#dm-tm'), go = $('#dm-go');
  bars.innerHTML = '<s></s>'.repeat(22);
  $$('#dm-bars s').forEach(function (e, i) { e.style.animationDelay = (i % 7) * 0.11 + 's'; });

  function add(who, text) {
    var d = document.createElement('div'); d.className = 'vm ' + (who === 'u' ? 'vu' : 'va'); d.textContent = text;
    logEl.appendChild(d); while (logEl.children.length > 40) logEl.removeChild(logEl.firstChild); logEl.scrollTop = logEl.scrollHeight;
  }
  var setS = function (s, on) { stt.textContent = s; bars.classList.toggle('on', !!on); };

  var SC = {
    home: { greet: 'Thanks for calling, this is Eric. Are you calling about a repair, a quote, or an appointment?',
      tries: ['My kitchen sink is leaking', 'Can someone come out this week?', 'How much for a callout?', 'Can I speak to a person?'] },
    salon: { greet: 'Thanks for calling, this is Eric. Would you like to book, move or check an appointment?',
      tries: ['I would like to book a colour', 'Do you have anything Saturday?', 'How much is a cut and blow dry?', 'Can I speak to a person?'] },
    clinic: { greet: 'Thanks for calling the front desk, this is Eric. How can I help you today?',
      tries: ['I would like to book an appointment', 'I am in a lot of pain today', 'Do you take my insurance?', 'Can I speak to a person?'] }
  };
  var FL = {
    home: { book: { s: ['I can get someone out. What is your name and the address?', 'Thanks. Is it an emergency or can it wait for a slot this week?'], d: 'Booked. The engineer will confirm a time window by text, and I have noted the leak. Anything else?' },
            urgent: { s: ['Sorry about that. Is water flowing right now, and where is the shut-off valve?'], d: 'Thanks. I have flagged this as urgent and the on-call engineer will call you within the hour. If water is near electrics, switch off the power at the board and call your emergency number.' } },
    salon: { book: { s: ['Happy to book that. What is your name?', 'Thanks. Which day suits you, and do you have a preferred stylist?'], d: 'Booked, and a confirmation text is on its way. Anything else I can help with?' },
             urgent: { s: ['Let me get you in today if I can. What is your name and the best number?'], d: 'I have put you down as a priority and the team will call you back shortly to confirm the time.' } },
    clinic: { book: { s: ['Happy to set that up. What is your name?', 'Thanks. Which day works best, and morning or afternoon?'], d: 'Perfect, you are booked and a text confirmation is on its way. Anything else I can help with?' },
              urgent: { s: ['I am sorry you are in pain. I will mark this urgent. What is your name and best number?'], d: 'Thank you. The team will call you back as soon as possible. If it gets worse, or you struggle to breathe or swallow, please call your local emergency number.' } }
  };
  var INFO = {
    home: [[/price|cost|much|quote|charge/, 'Callouts are quoted by the job, so I would rather book a visit than guess. I can hold a slot and the team will confirm the price.'], [/hour|open|close|weekend|saturday/, 'We cover weekdays and Saturdays, with an on-call line for emergencies. I can book a window for you.'], [/area|cover|where|postcode/, 'Coverage depends on your address. Give me the postcode and I will confirm before booking.']],
    salon: [[/price|cost|much/, 'Prices depend on hair length and the stylist. I can book a consultation or a slot and the team will confirm.'], [/hour|open|close|saturday|sunday/, 'We are open late on weekdays and Saturdays. I can check a specific day for you.'], [/park|parking/, 'There is parking nearby. I can text you the details with your confirmation.']],
    clinic: [[/insur/, 'We work with most major plans. Share your provider and the team will confirm your coverage when you book.'], [/hour|open|close/, 'The front desk is open on weekdays, with some Saturday slots. I can check a specific day for you.'], [/price|cost|much/, 'The team quotes after the consultation so it is accurate. I can book you in and note your insurance.']]
  };
  var sc = 'home', st = null, hist = [], remote = true, on = false, busy = false, rec = null, timer = null, left = 120;
  var SR = window.SpeechRecognition || window.webkitSpeechRecognition;

  function local(t) {
    t = t.toLowerCase();
    if (st) { var f0 = FL[sc][st.k]; st.i++; if (st.i < f0.s.length) return f0.s[st.i]; var d = f0.d; st = null; return d; }
    var f = FL[sc];
    if (/human|person|someone|manager|agent/.test(t)) return 'Of course. I will pass you to the team with a summary so you do not have to repeat yourself.';
    if (/leak|broken|toothache|tooth ache|pain|hurt|swollen|bleed|emergenc|sore|maintenance|repair/.test(t)) { st = { k: 'urgent', i: 0 }; return f.urgent.s[0]; }
    if (/book|appoint|clean|check|schedule|tour|visit|see /.test(t)) { st = { k: 'book', i: 0 }; return f.book.s[0]; }
    for (var i = 0; i < INFO[sc].length; i++) if (INFO[sc][i][0].test(t)) return INFO[sc][i][1];
    if (/thank|bye|that is all|no thanks/.test(t)) return 'My pleasure. Have a great day!';
    var fallback = { home: 'I can book a visit, flag an emergency, or answer questions on coverage and pricing. What do you need?',
                     salon: 'I can book or move an appointment, or answer questions on prices and opening hours. What do you need?',
                     clinic: 'I can book appointments, flag urgent cases, or answer questions on hours and insurance. What do you need?' };
    return fallback[sc];
  }
  var ENDPOINTS = ['/.netlify/functions/agent', 'https://orvyan-tech.netlify.app/.netlify/functions/agent'];  // same site first, the Netlify URL only as a backup
  function callAgent(url, payload) {
    var ctl = window.AbortController ? new AbortController() : null;
    var to = ctl ? setTimeout(function () { ctl.abort(); }, 9000) : null;   // never leave the caller waiting in silence
    return fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload), signal: ctl ? ctl.signal : undefined })
      .then(function (r) { if (!r.ok) return null; return r.json().then(function (j) { return j && j.reply ? j.reply : null; }); })
      .catch(function () { return null; })
      .then(function (v) { if (to) clearTimeout(to); return v; });
  }
  function brain(t) {
    hist.push({ role: 'user', content: t });
    var payload = { scenario: sc, messages: hist.slice(-10) };
    var p = Promise.resolve(null);
    if (remote) {
      p = callAgent(ENDPOINTS[0], payload).then(function (a) {
        if (a) return a;
        return callAgent(ENDPOINTS[1], payload).then(function (b) { if (!b) remote = false; return b; });
      });
    }
    return p.then(function (a) { a = a || local(t); hist.push({ role: 'assistant', content: a }); return a; });
  }
  function say(t, cb) {
    if (!('speechSynthesis' in window)) { cb && cb(); return; }
    speechSynthesis.cancel();
    var u = new SpeechSynthesisUtterance(t); u.lang = 'en-US'; u.rate = 1.03;
    var vs = speechSynthesis.getVoices();
    var v = vs.filter(function (x) { return /en[-_]US/.test(x.lang) && /Google|Samantha|Aria|Jenny|Natural|Zira/i.test(x.name); })[0] || vs.filter(function (x) { return /^en/.test(x.lang); })[0];
    if (v) u.voice = v;
    var done = false, finish = function () { if (done) return; done = true; clearTimeout(guard); cb && cb(); };
    var guard = setTimeout(finish, Math.max(4000, t.length * 90));      // some mobile browsers never fire onend
    u.onend = u.onerror = finish;
    setS('Eric is speaking', 1); speechSynthesis.speak(u);
  }
  function listen() {
    if (!on || busy) return;
    if (!SR) { setS('Type your message below'); return; }
    try {
      rec = new SR(); rec.lang = 'en-US'; rec.interimResults = false;
      rec.onresult = function (e) { var t = e.results[0][0].transcript.trim(); if (t) send(t); };
      rec.onerror = function (e) { if (e.error === 'not-allowed' || e.error === 'service-not-allowed') { setS('Microphone blocked. You can type instead.'); } else if (e.error === 'no-speech') setS('Did not catch that. Speak again or type below'); };
      rec.onend = function () { if (on && !busy) setTimeout(listen, 250); };
      rec.start(); setS('Listening. Speak now', 1);
    } catch (e) {}
  }
  function send(t) {
    if (!on) start(true);
    if (busy) return;
    busy = true; try { rec && rec.abort(); } catch (e) {}
    add('u', t); setS('Eric is thinking');
    brain(t).then(function (a) { add('a', a); say(a, function () { busy = false; listen(); }); })
      .catch(function () { var a = local(t); add('a', a); busy = false; listen(); });
  }
  function start(quiet) {
    if (on) return; on = true; busy = true; hist = []; st = null; left = 120; if (!quiet) logEl.innerHTML = '';
    go.textContent = 'End call'; go.classList.add('end');
    if (window.orvyanTrack) window.orvyanTrack('demo_start', { scenario: sc });
    timer = setInterval(function () {
      left--; tm.textContent = Math.floor(left / 60) + ':' + ('0' + (left % 60)).slice(-2);
      if (left <= 0) { add('a', 'That is the end of the two-minute demo. To get an agent like this for your business, book a free consultation.'); end(); }
    }, 1000);
    if (quiet) { busy = false; return; }
    add('a', SC[sc].greet); hist.push({ role: 'assistant', content: SC[sc].greet });
    say(SC[sc].greet, function () { busy = false; listen(); });
  }
  function end() {
    clearInterval(timer); on = false; busy = false; try { rec && rec.abort(); } catch (e) {}
    if ('speechSynthesis' in window) speechSynthesis.cancel();
    go.textContent = 'Start call'; go.classList.remove('end'); tm.textContent = '2:00'; setS('Ready');
  }
  function setSc(k) {
    sc = k; end(); logEl.innerHTML = '';
    $$('.seg button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.sc === k ? 'true' : 'false'); });
    $('#dm-try').innerHTML = SC[k].tries.map(function (t) { return '<li><button type="button">' + t + '</button></li>'; }).join('');
    $$('#dm-try button').forEach(function (b) { b.onclick = function () { if (!on) start(true); send(b.textContent); }; });
    add('a', SC[k].greet);
  }
  $$('.seg button').forEach(function (b) { b.onclick = function () { setSc(b.dataset.sc); }; });
  go.onclick = function () { on ? end() : start(); };
  $('#dm-form').onsubmit = function (e) { e.preventDefault(); var i = $('#dm-in'), v = i.value.trim(); if (v) { i.value = ''; send(v); } };
  if (window.speechSynthesis) speechSynthesis.getVoices();
  setSc('home');
})();
