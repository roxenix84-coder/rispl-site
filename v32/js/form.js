/* RISPL v32, the contact form. It asks little, checks kindly, keeps what was typed, and tells the truth about sending:
   the thank-you page opens only after the server has answered that it took the details.
   The address it posts to is data-endpoint on the form, written by the builder from config.json. Empty means sending is off. */
(() => {
  'use strict';
  const R = window.RISPL;
  const form = document.querySelector('[data-form]');
  if (!R || !form) return;
  const { $, $$, store } = R;
  const TRAP = 'website';                             // a box people never see; only a program fills it
  const DRAFT = 'rispl-form';
  const SENT = 'rispl-sent';
  const WAIT_FOR_ANSWER = 20000;
  const opened = Date.now();
  form.noValidate = true;                             // the checks below speak more kindly than the browser's

  /* ---------- checks ---------- */
  const val = (n) => { const el = form.elements[n]; return el ? String(el.value || '').trim() : ''; };
  const MSG = {
    need: 'Please choose what you need.', name: 'Please write your name.', state: 'Please choose your State.',
    phone: 'Please write a phone or WhatsApp number, so we can call you.',
    digits: 'This number does not look complete. An Indian mobile number has 10 digits. Outside India, start with + and your country code.',
  };
  const checkPhone = () => {
    const v = val('phone'); if (!v) return MSG.phone;
    if (!/^\+?[\d\s().-]+$/.test(v)) return MSG.digits;
    const d = v.replace(/\D/g, '');
    if (v.startsWith('+') && !d.startsWith('91')) return d.length >= 8 && d.length <= 15 ? '' : MSG.digits;
    return /^(?:91|0)?[6-9]\d{9}$/.test(d) ? '' : MSG.digits;
  };
  const RULES = { need: () => (val('need') ? '' : MSG.need), name: () => (val('name') ? '' : MSG.name), phone: checkPhone, state: () => (val('state') ? '' : MSG.state) };
  const ends = (n) => { const el = form.elements[n]; return el instanceof RadioNodeList ? [...el] : [el]; };
  const mark = (n) => { const m = RULES[n](); $(`#${n}-e`, form).textContent = m; ends(n).forEach((i) => (m ? i.setAttribute('aria-invalid', 'true') : i.removeAttribute('aria-invalid'))); return !m; };

  /* ---------- only the questions that fit the need ---------- */
  const show = () => {
    const need = val('need');
    $$('.cond', form).forEach((c) => { const on = c.dataset.for === need; c.classList.toggle('on', on); $$('input,select', c).forEach((i) => { i.disabled = !on; }); });
    $$('.tell', form).forEach((t) => { const set = t.previousElementSibling; t.classList.toggle('on', !!set && $$('input:checked', set).some((i) => i.value === t.dataset.tell)); });
    R.remeasure();
  };

  /* ---------- nothing typed is lost: a reload, a failed send or the Back button finds the form as it was ---------- */
  const boxes = () => $$('input[name],select[name]', form).filter((i) => i.name !== TRAP);
  const keep = () => {
    const d = {};
    boxes().forEach((i) => { if (i.type === 'radio') { if (i.checked) d[i.name] = i.value; } else if (i.value) d[i.name] = i.value; });
    store.set(DRAFT, JSON.stringify(d));
  };
  const bringBack = () => {
    let d = {};
    try { d = JSON.parse(store.get(DRAFT) || '{}') || {}; } catch { d = {}; }
    boxes().forEach((i) => {
      if (!(i.name in d)) return;
      if (i.type === 'radio') i.checked = i.value === d[i.name]; else i.value = d[i.name];
    });
  };
  bringBack();
  const asked = new URLSearchParams(location.search).get('need');
  const pre = asked && $$('input[name=need]', form).find((i) => i.value === asked);
  if (pre) pre.checked = true;
  show();
  let tried = false;
  form.addEventListener('change', (ev) => { show(); keep(); if (tried && RULES[ev.target.name]) mark(ev.target.name); });
  form.addEventListener('input', keep);
  $$('#name,#phone,#state', form).forEach((i) => i.addEventListener('blur', () => { if (tried || (i.id === 'phone' && i.value)) mark(i.id); }));

  /* ---------- what happened, said in the form itself ---------- */
  const say = $('#form-say', form);
  const TEXT = {
    off: ['Your details were not sent.', 'Sending from this form is not switched on yet. To reach us now, call or WhatsApp us.'],
    fail: ['We could not send your details.', 'Nothing you typed is lost. Please try again, or call or WhatsApp us.'],
    offline: ['You are not connected to the internet.', 'Nothing you typed is lost. Please try again when you are connected.'],
    quick: ['That was quick.', 'Please check your details, then press the button once more.'],
  };
  /* the answers as one short message, so a person can send them on WhatsApp with one tap instead of typing again */
  const summary = () => {
    const rows = [];
    $$('fieldset.f, div.f', form).forEach((f) => {
      if (f.closest('.cond:not(.on)')) return;
      const asks = ($('legend, label', f).textContent || '').replace(/\s*\(optional\)\s*$/, '').replace(/\?$/, '');
      const picked = $('input:checked', f); const box = $('input:not([type=radio]), select', f);
      const answer = picked ? $('.pill', picked.parentElement).textContent : box ? box.value.trim() : '';
      if (answer) rows.push(`${asks}: ${answer}`);
    });
    return `Hello RISPL. I filled in the form on your website.\n${rows.join('\n')}`;
  };
  const link = (href, text) => {
    const a = document.createElement('a'); const s = document.createElement('span');
    a.className = 'btn dark'; a.href = href; s.textContent = text; a.append(s);
    if (href.startsWith('http')) { a.target = '_blank'; a.rel = 'noopener'; }
    return a;
  };
  const tell = (kind) => {
    const [head, more] = TEXT[kind];
    const p = document.createElement('p'); const b = document.createElement('b');
    b.textContent = head; p.append(b, ` ${more}`);
    say.replaceChildren(p);
    if (kind !== 'quick') {
      const row = document.createElement('p'); row.className = 'btns';
      row.append(link(`${form.dataset.wa}?text=${encodeURIComponent(summary())}`, 'Send these details on WhatsApp'), link(form.dataset.tel, `Call ${form.dataset.telText}`));
      say.append(row);
    }
    say.dataset.kind = kind; say.hidden = false;
    say.focus({ preventScroll: true });
    say.scrollIntoView({ block: 'nearest' });
    R.remeasure();
  };

  /* ---------- sending ---------- */
  const send = $('button[type=submit]', form); const sendText = $('span', send).textContent;
  const busy = (on) => { send.disabled = on; on ? send.setAttribute('aria-busy', 'true') : send.removeAttribute('aria-busy'); $('span', send).textContent = on ? 'Sending your details' : sendText; };
  addEventListener('pageshow', (ev) => { if (ev.persisted) busy(false); });
  const post = async () => {
    const endpoint = form.dataset.endpoint;
    if (!endpoint) return 'off';
    if (val(TRAP)) return 'fail';                     // a program filled the hidden box: nothing is sent, and nobody is thanked
    if ((Date.now() - opened) / 1000 < Number(form.dataset.wait || 0)) return 'quick';
    if (navigator.onLine === false) return 'offline';
    const body = new FormData(form);                  // questions that are not shown are switched off, so they are not in here
    body.set('page', location.pathname);
    body.set('seconds', String(Math.round((Date.now() - opened) / 1000)));
    const stop = new AbortController(); const timer = setTimeout(() => stop.abort(), WAIT_FOR_ANSWER);
    try {
      const res = await fetch(endpoint, { method: 'POST', body, headers: { Accept: 'application/json' }, credentials: 'omit', signal: stop.signal });
      return res.ok ? 'sent' : 'fail';
    } catch {
      return navigator.onLine === false ? 'offline' : 'fail';
    } finally { clearTimeout(timer); }
  };
  form.addEventListener('submit', async (ev) => {
    ev.preventDefault(); tried = true;
    if (send.disabled) return;
    say.hidden = true;
    const bad = Object.keys(RULES).filter((n) => !mark(n));
    if (bad.length) { const el = ends(bad[0])[0]; el.focus({ preventScroll: true }); R.goTo(el.closest('.f').getBoundingClientRect().top + scrollY - 140); return; }
    busy(true);
    const need = val('need');
    const result = await post();
    if (result !== 'sent') { busy(false); tell(result); return; }
    store.set(SENT, need); store.drop(DRAFT);
    location.href = form.dataset.thanks.replace('NEED', need);
  });
})();
