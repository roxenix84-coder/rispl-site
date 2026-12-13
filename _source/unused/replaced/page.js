/* Seed to harvest: the log grows as you scroll. Runs only while the section is on screen. */
(() => {
  const root = document.documentElement;
  if (!root.classList.contains('grows')) return;
  const sec = document.querySelector('[data-grow]');
  const items = [...sec.querySelectorAll('li')];
  const discs = [...sec.querySelectorAll('.disc')];
  const rings = [...sec.querySelectorAll('.ring')].map((el) => ({ el, r: +el.dataset.r }));
  const bark = sec.querySelector('[data-bark]');
  const heart = sec.querySelector('[data-heart]');
  const STEPS = items.length;
  const LOG = [355, 380, 415, 455, 500]; // log radius at each step, in drawing units
  const PHOTO = [0.72, 0.79, 0.86, 0.93, 1]; // photo size at each step
  const RING_BAND = 45; // how far ahead of the edge a ring starts drawing
  const clamp = (v) => Math.min(1, Math.max(0, v));
  const ease = (v) => v * v * (3 - 2 * v);
  // Each step rests for a moment, then moves to the next.
  const rest = (t) => { const k = Math.floor(t); return k + ease(clamp((t - k - 0.3) / 0.6)); };
  const at = (list, t) => { const k = Math.min(STEPS - 2, Math.floor(t)); return list[k] + (list[k + 1] - list[k]) * (t - k); };
  const last = new Map();
  const changed = (key, v) => last.get(key) !== v && last.set(key, v); // only touch what moved
  const draw = (el, q) => { if (!changed(el, q)) return; el.style.strokeDashoffset = 1 - q; el.style.fillOpacity = clamp((q - 0.6) / 0.4); el.style.opacity = q > 0 ? 1 : 0; };
  let queued = false;
  const paint = () => {
    queued = false;
    const box = sec.getBoundingClientRect();
    const room = box.height - innerHeight;
    const t = rest(clamp(-box.top / room / 0.96) * (STEPS - 1));
    const edge = at(LOG, t);
    rings.forEach(({ el, r }) => draw(el, clamp((edge - r) / RING_BAND + 0.4)));
    draw(bark, clamp((t - 3.3) / 0.6));
    const core = Math.max(0.001, ease(clamp((t - 2.2) / 0.7)));
    if (changed(heart, core)) heart.setAttribute('transform', `translate(500 500) scale(${core}) translate(-500 -500)`);
    const size = at(PHOTO, t).toFixed(3);
    const open = discs.map((_, k) => (k ? ease(clamp((t - k + 0.75) / 0.6)) : 1));
    discs.forEach((d, k) => {
      // A photo that is still closed, or fully covered by the next one, is not drawn.
      const shown = open[k] > 0 && !(open[k + 1] >= 1);
      if (changed(d, shown ? `${size} ${open[k]}` : '')) {
        d.style.opacity = shown ? 1 : 0;
        if (shown) { d.style.transform = `scale(${size})`; d.style.clipPath = `circle(${(open[k] * 50).toFixed(2)}%)`; }
      }
    });
    const now = Math.round(t);
    items.forEach((li, k) => li.classList.toggle('on', k === now));
  };
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };
  new IntersectionObserver(([e]) => {
    if (e.isIntersecting) addEventListener('scroll', ask, { passive: true });
    else removeEventListener('scroll', ask);
    ask();
  }, { rootMargin: '20%' }).observe(sec);
  addEventListener('resize', ask);
  paint();
})();

/* Photo rows that scroll sideways on phones can also be reached by keyboard. */
(() => {
  const rows = [...document.querySelectorAll('.phs')];
  const set = () => rows.forEach((el) => { if (el.scrollWidth > el.clientWidth + 1) el.tabIndex = 0; else el.removeAttribute('tabindex'); });
  set();
  addEventListener('resize', set);
})();

/* The pause button on the moving strip, and the enquiry form. */
(() => {
  const strip = document.querySelector('[data-strip]');
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const b = strip.querySelector('button');
    b.hidden = false;
    b.addEventListener('click', () => { b.textContent = strip.classList.toggle('is-off') ? 'Play' : 'Pause'; });
  }

  const form = document.querySelector('[data-enq]');
  const msg = form.querySelector('.msg');
  const send = form.querySelector('[type=submit]');
  const fields = [...form.querySelectorAll('[required]')];
  const mark = (el) => {
    const ok = el.value.trim() !== '' && (el.name !== 'phone' || el.value.replace(/\D/g, '').length >= 10);
    let err = document.getElementById(`${el.id}-err`);
    if (!ok && !err) {
      err = Object.assign(document.createElement('p'), { className: 'err', id: `${el.id}-err`, textContent: el.dataset.miss });
      el.after(err);
      el.setAttribute('aria-describedby', err.id);
    } else if (ok && err) { err.remove(); el.removeAttribute('aria-describedby'); }
    el.setAttribute('aria-invalid', String(!ok));
    return ok;
  };
  fields.forEach((el) => el.addEventListener('input', () => { if (el.getAttribute('aria-invalid') === 'true') mark(el); }));
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const bad = fields.filter((el) => !mark(el));
    if (bad.length) { bad[0].focus(); return; }
    const say = (t) => { msg.hidden = false; msg.textContent = t; };
    if (location.protocol === 'file:') { say('This is a preview, so nothing was sent.'); return; }
    send.disabled = true;
    try {
      const r = await fetch(form.action, { method: 'POST', body: new FormData(form) });
      if (!r.ok) throw new Error(r.status);
      location.assign(form.action);
    } catch { say('That didn’t send. Your answers are still here. Please try again, or message us on WhatsApp.'); }
    send.disabled = false;
  });
})();
