/* theme-original.js: the behaviours of the Original theme, for the homepage and every inner page.
   Photo viewer ([data-open] + [data-lb-words]), client videos ([data-vid]), auto slider ([data-show], any number per page),
   one-question-at-a-time form ([data-contact]). Header, menus, the steps strip's Pause ([data-strip]) and the life layer
   are in site-original.js. Every label used here is already in the page's HTML; a preview page sends nothing. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const SWIPE_PX = 48;
  /* Other languages put their words in the page (<script id="words">); English needs none. {n} {m} {name} are filled in. */
  const words = JSON.parse(($('#words') || {}).textContent || '{}');
  const say = (en, vals) => (words[en] || en).replace(/\{(\w+)\}/g, (all, k) => (vals && k in vals ? vals[k] : all));

  /* Photo viewer for the work albums: Close, Previous photo, Next photo, arrows, Escape, swipe, focus trap, focus returns */
  const triggers = $$('[data-open]');
  const lbWords = $('[data-lb-words]');
  if (triggers.length && lbWords && typeof HTMLDialogElement === 'function') {
    const label = (k) => $(`[data-k="${k}"]`, lbWords)?.textContent || '';
    const btn = (cls, key, glyph) => {
      const b = Object.assign(document.createElement('button'), { type: 'button', className: cls, textContent: glyph });
      b.setAttribute('aria-label', label(key));
      return b;
    };
    const dlg = Object.assign(document.createElement('dialog'), { className: 'lb' });
    const fig = document.createElement('figure');
    const img = Object.assign(document.createElement('img'), { alt: '', src: 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7' });
    const cap = document.createElement('figcaption');
    const text = document.createElement('span');
    const count = document.createElement('b');
    cap.id = 'lb-cap';
    cap.append(text, count);
    fig.append(img, cap);
    const close = btn('lb-x', 'close', '×');
    const prev = btn('lb-p', 'prev', '‹');
    const next = btn('lb-n', 'next', '›');
    dlg.setAttribute('aria-labelledby', 'lb-cap');
    dlg.append(close, fig, prev, next);
    document.body.append(dlg);
    const ctl = [close, prev, next];
    let at = 0, opener = null;
    const show = (n) => {
      at = (n + triggers.length) % triggers.length;
      const t = triggers[at], im = $('img', t);
      img.src = t.getAttribute('href') || im.currentSrc || im.src;
      img.alt = im.alt;
      img.width = +im.getAttribute('width') || 0;
      img.height = +im.getAttribute('height') || 0;
      text.textContent = t.dataset.cap || '';
      count.textContent = say('{n} of {m}', { n: at + 1, m: triggers.length });
    };
    triggers.forEach((t, n) => {
      t.setAttribute('aria-haspopup', 'dialog');
      t.addEventListener('click', (e) => { e.preventDefault(); opener = t; show(n); dlg.showModal(); root.style.overflow = 'hidden'; close.focus(); });
    });
    close.addEventListener('click', () => dlg.close());
    prev.addEventListener('click', () => show(at - 1));
    next.addEventListener('click', () => show(at + 1));
    dlg.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') { e.preventDefault(); show(at - 1); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); show(at + 1); }
      else if (e.key === 'Tab') {
        e.preventDefault();
        const i = ctl.indexOf(document.activeElement);
        ctl[e.shiftKey ? (i <= 0 ? ctl.length - 1 : i - 1) : (i === ctl.length - 1 ? 0 : i + 1)].focus();
      }
    });
    let sx = 0, sy = 0, live = false;
    dlg.addEventListener('touchstart', (e) => { live = e.touches.length === 1; if (live) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; } }, { passive: true });
    dlg.addEventListener('touchend', (e) => {
      if (!live || !e.changedTouches.length) return;
      live = false;
      const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
      if (Math.abs(dx) > SWIPE_PX && Math.abs(dx) > Math.abs(dy) * 1.5) show(dx < 0 ? at + 1 : at - 1);
    }, { passive: true });
    fig.addEventListener('click', (e) => { if (e.target === fig) dlg.close(); });
    dlg.addEventListener('close', () => { root.style.overflow = ''; if (opener) opener.focus(); });
  }

  /* Client videos: at rest the poster and one Play button; the native bar shows once playing. Never autoplay, one at a time.
     Without script the video keeps its native controls. */
  const videos = $$('[data-vid] video');
  videos.forEach((v) => {
    const box = v.parentElement;
    const prefix = say('Video: ');
    const label = v.getAttribute('aria-label');
    const name = label.startsWith(prefix) ? label.slice(prefix.length) : label;
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'btn play';
    b.setAttribute('aria-label', say('Play video: {name}', { name }));
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>';
    b.append(say('Play'));
    box.append(b);
    v.controls = false;
    const rest = () => { box.classList.remove('is-playing'); v.controls = false; };
    b.addEventListener('click', () => {
      v.controls = true;
      box.classList.add('is-playing');
      v.play().then(() => v.focus()).catch(rest);
    });
    v.addEventListener('play', () => {
      v.controls = true;
      box.classList.add('is-playing');
      videos.forEach((o) => { if (o !== v && !o.paused) o.pause(); });
    });
    v.addEventListener('ended', () => { rest(); v.load(); });
  });

  /* Sandaura slideshow: one photo at a time with a cross-fade every 5 s. Rests on hover, focus, hidden tab and off screen;
     Pause / Play; no auto-advance under reduced motion; loops; swipe, arrow keys, Previous / Next. */
  $$('[data-show]').forEach((showEl) => {
    const row = $('.slides', showEl);
    if (!row) return;
    const slides = $$('.slide', row);
    const ctl = $('.show-ctl', showEl), prev = $('.pv', ctl), next = $('.nx', ctl), pos = $('.pos', ctl);
    const pp = $('[data-pp]', ctl), sayEl = $('[data-say]', ctl), total = slides.length;
    const EVERY = 5000;
    let at = 0, timer = 0, userPaused = false, held = false, away = document.hidden, offscreen = false, forced = false;
    showEl.classList.add('is-fade');
    ctl.hidden = false;
    const sideways = say('scroll sideways');
    const rowLabel = row.getAttribute('aria-label') || '';
    row.setAttribute('aria-label', rowLabel.endsWith(sideways) ? rowLabel.slice(0, -sideways.length) + say('use the arrow keys') : rowLabel);
    const paint = () => {
      slides.forEach((s, n) => { s.classList.toggle('on', n === at); s.setAttribute('aria-hidden', String(n !== at)); });
      pos.textContent = say('{n} of {m}', { n: at + 1, m: total });
    };
    const running = () => !calm && !userPaused && !away && !offscreen && (forced || !held);
    const arm = () => {
      clearTimeout(timer);
      if (running()) timer = setTimeout(() => { at = (at + 1) % total; paint(); arm(); }, EVERY);
    };
    const go = (n) => { at = ((n % total) + total) % total; paint(); sayEl.textContent = say('{n} of {m}', { n: at + 1, m: total }); arm(); };
    const relabel = () => { $('span', pp).textContent = userPaused ? say('Play') : say('Pause'); pp.classList.toggle('is-paused', userPaused); };
    if (calm) pp.hidden = true;
    prev.addEventListener('click', () => go(at - 1));
    next.addEventListener('click', () => go(at + 1));
    pp.addEventListener('click', () => { userPaused = !userPaused; forced = !userPaused; relabel(); arm(); });
    showEl.addEventListener('keydown', (e) => {
      if (e.target !== row) return;
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(at - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); go(at + 1); }
      if (e.key === 'Home') { e.preventDefault(); go(0); }
      if (e.key === 'End') { e.preventDefault(); go(total - 1); }
    });
    let sx = 0, sy = 0;
    row.addEventListener('touchstart', (e) => { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
    row.addEventListener('touchend', (e) => {
      const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.4) go(dx < 0 ? at + 1 : at - 1);
    }, { passive: true });
    showEl.addEventListener('mouseenter', () => { held = true; arm(); });
    showEl.addEventListener('mouseleave', () => { held = false; forced = false; arm(); });
    showEl.addEventListener('focusin', () => { held = true; arm(); });
    showEl.addEventListener('focusout', (e) => { if (!showEl.contains(e.relatedTarget)) { held = false; forced = false; arm(); } });
    document.addEventListener('visibilitychange', () => { away = document.hidden; arm(); });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver((en) => { offscreen = !en[0].isIntersecting; arm(); }, { threshold: 0.25 }).observe(showEl);
    }
    paint(); relabel(); arm();
  });
})();

/* One question at a time. Without this script every field and Send show, and the form is a plain form. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const words = JSON.parse(($('#words') || {}).textContent || '{}');
  const say = (en, vals) => (words[en] || en).replace(/\{(\w+)\}/g, (all, k) => (vals && k in vals ? vals[k] : all));
  $$('[data-contact]').forEach((form) => {
  const isPreview = location.protocol === 'file:' || Boolean($('meta[name=robots][content*=noindex]'));
  const MIN_PHONE = 10, MAX_PHONE = 15;
  form.noValidate = true;

  const good = (f) => {
    if (f.name === 'phone') { const n = f.value.replace(/\D/g, '').length; return n >= MIN_PHONE && n <= MAX_PHONE; }
    return f.value.trim() !== '';
  };
  const note = (f, text) => {
    const id = `${f.id}-err`;
    let el = document.getElementById(id);
    if (!text) { if (el) el.remove(); f.removeAttribute('aria-describedby'); f.setAttribute('aria-invalid', 'false'); return; }
    if (!el) { el = Object.assign(document.createElement('p'), { className: 'err', id }); f.after(el); }
    el.textContent = text;
    f.setAttribute('aria-invalid', 'true');
    f.setAttribute('aria-describedby', id);
  };
  const check = (f) => {
    const ok = good(f);
    note(f, ok ? '' : (f.dataset.miss || say('Please fill this in.')));
    return ok;
  };

  const fields = $$('input[required],select[required]', form);
  const flds = $$('.qs > .fld', form);
  const act = $('.act', form);
  const msg = $('.msg', form);
  const count = flds.length;
  const label = Object.assign(document.createElement('p'), { className: 'stepn' });
  label.setAttribute('aria-live', 'polite');
  $('.fh', form).after(label);
  const nav = document.createElement('div');
  nav.className = 'nav-st';
  nav.innerHTML = '<button type="button" class="btn btn-ghost back"></button><button type="button" class="btn next"></button>';
  act.before(nav);
  const home = document.createComment('send');
  act.before(home);
  const back = $('.back', nav), next = $('.next', nav);
  back.textContent = say('Back');
  next.textContent = say('Next');
  let at = 0;
  const show = (n, focus) => {
    at = Math.max(0, Math.min(count - 1, n));
    flds.forEach((f, i) => { f.hidden = i !== at; });
    label.textContent = say('Step {n} of {m}', { n: at + 1, m: count });
    back.hidden = at === 0;
    next.hidden = at === count - 1;
    /* Send exists only on the last question, so Enter and Next can never send early */
    if (at === count - 1) home.after(act); else act.remove();
    if (focus) $('input,select', flds[at]).focus();
  };
  const advance = () => {
    const f = $('input,select', flds[at]);
    if (!check(f)) { f.focus(); return; }
    show(at + 1, true);
  };
  next.addEventListener('click', advance);
  back.addEventListener('click', () => show(at - 1, true));
  form.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && e.target.tagName === 'INPUT' && at < count - 1) { e.preventDefault(); advance(); }
  });
  fields.forEach((f) => {
    f.addEventListener(f.tagName === 'SELECT' ? 'change' : 'input', () => { if (f.getAttribute('aria-invalid') === 'true') check(f); });
  });
  form.addEventListener('submit', (e) => {
    const bad = fields.filter((f) => !check(f));
    if (bad.length) {
      e.preventDefault();
      msg.textContent = '';
      show(flds.findIndex((x) => x.contains(bad[0])), false);
      bad[0].focus();
      return;
    }
    if (!isPreview) return;
    e.preventDefault();
    const send = $('button[type=submit]', form);
    send.disabled = true;
    msg.textContent = say('This is a preview, so nothing was sent.');
    setTimeout(() => { send.disabled = false; }, 1600);
  });
  show(0, false);
  });
})();
