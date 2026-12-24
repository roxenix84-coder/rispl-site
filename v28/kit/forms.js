/* Chhaap forms: kind messages next to the field, nothing sent from a preview, and the contact form one question at a time.
   Without this script the contact form shows all five fields at once and works as a plain form. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const words = JSON.parse(document.getElementById('words')?.textContent || '{}');
  const say = (en) => words[en] || en;
  const fill = (en, vars) => say(en).replace(/\{(\w+)\}/g, (_, k) => vars[k]);
  const isPreview = location.protocol === 'file:' || Boolean($('meta[name=robots][content*=noindex]'));

  /* a field may already be described by a line under it (the newsletter's status line): an error is added to that, never put in its place */
  const describe = (field, id, on) => {
    const kept = (field.getAttribute('aria-describedby') || '').split(/\s+/).filter((x) => x && x !== id);
    const ids = on ? [...kept, id] : kept;
    if (ids.length) {
      field.setAttribute('aria-describedby', ids.join(' '));
    } else {
      field.removeAttribute('aria-describedby');
    }
  };
  const note = (field, text) => {
    const id = `${field.id}-err`;
    let el = document.getElementById(id);
    if (!text) { if (el) el.remove(); describe(field, id, false); field.setAttribute('aria-invalid', 'false'); return; }
    if (!el) { el = document.createElement('p'); el.className = 'err'; el.id = id; field.after(el); }
    el.textContent = text;
    field.setAttribute('aria-invalid', 'true');
    describe(field, id, true);
  };
  const emailOk = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
  const check = (field) => {
    const empty = !field.value.trim();
    if (field.type === 'email') {
      const bad = empty || !emailOk(field.value.trim());
      note(field, bad ? say('Please check your email address. It should look like name@example.com.') : '');
      return !bad;
    }
    if (field.required && empty) { note(field, field.dataset.miss || say('Please fill this in.')); return false; }
    note(field, '');
    return true;
  };

  /* One question at a time: Back keeps what was typed, Next checks the question in view */
  const stepper = (form) => {
    const C = document.body.classList.contains('chhaap') ? 'c-' : '';
    const q = (n) => `.${C}${n}`;
    const flds = $$(`${q('qs')} > ${q('fld')}`, form);
    const act = $(q('act'), form);
    const count = flds.length;
    const head = $(q('fh'), form);
    const label = document.createElement('p');
    label.className = `${C}stepn`;
    label.setAttribute('aria-live', 'polite');
    head.after(label);
    const nav = document.createElement('div');
    nav.className = `${C}nav-st`;
    nav.innerHTML = `<button type="button" class="btn btn-ghost ${C}back">${say('Back')}</button><button type="button" class="btn ${C}next">${say('Next')}</button>`;
    act.before(nav);
    const home = document.createComment('send');
    act.before(home);
    const back = $(q('back'), nav), next = $(q('next'), nav);
    let at = 0;
    const show = (n, focus) => {
      at = Math.max(0, Math.min(count - 1, n));
      flds.forEach((f, i) => { f.hidden = i !== at; });
      label.textContent = fill('Step {n} of {total}', { n: at + 1, total: count });
      back.hidden = at === 0;
      next.hidden = at === count - 1;
      /* Send exists only on the last question, so Enter and Next can never send early */
      if (at === count - 1) home.after(act); else act.remove();
      if (focus) $('input,select', flds[at]).focus();
    };
    const advance = () => {
      const f = $('input,select', flds[at]);
      if (!check(f)) { f.focus(); return false; }
      show(at + 1, true);
      return true;
    };
    next.addEventListener('click', advance);
    back.addEventListener('click', () => show(at - 1, true));
    /* Enter moves on; there is no Send button until the last question */
    form.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' && e.target.tagName === 'INPUT' && at < count - 1) { e.preventDefault(); advance(); }
    });
    show(0, false);
    return { reveal: (field) => show(flds.findIndex((f) => f.contains(field)), false) };
  };

  const wire = (form) => {
    const fields = $$('input[required],select[required]', form);
    const msg = $('.msg', form);
    const steps = form.hasAttribute('data-steps') ? stepper(form) : null;
    fields.forEach((f) => {
      f.addEventListener(f.tagName === 'SELECT' ? 'change' : 'input', () => { if (f.getAttribute('aria-invalid') === 'true') check(f); });
      f.addEventListener('blur', () => { if (f.value) check(f); });
    });
    form.addEventListener('submit', (e) => {
      const bad = fields.filter((f) => !check(f));
      if (bad.length) {
        e.preventDefault();
        if (msg) msg.textContent = '';
        if (steps) steps.reveal(bad[0]);
        bad[0].focus();
        return;
      }
      if (!isPreview) return;
      e.preventDefault();
      const btn = $('button[type=submit]', form);
      if (btn.getAttribute('aria-disabled') === 'true') return;   /* a second press while the message shows does nothing */
      btn.setAttribute('aria-disabled', 'true');                    /* not `disabled`: that would throw the keyboard back to the top of the page */
      if (msg) msg.textContent = say('This is a preview, so nothing was sent.');
      setTimeout(() => { btn.removeAttribute('aria-disabled'); }, 1600);
    });
  };
  /* Inner pages also load the site script, which handles their plain forms; this file then only runs the one-question-at-a-time forms. */
  $$(window.__siteCore ? 'form[data-steps]' : 'form[data-enq],form[data-news]').forEach(wire);
})();
