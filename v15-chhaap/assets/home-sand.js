/* home-sand.js: the Sandaura photo diptych on the home page.
   Two plates (tall photos, wide photos), each a quiet cross-dissolve, taking turns every ~4 s. No visible controls.
   Pauses (WCAG 2.2.2): while hovered, while anything in it has focus, after a tap (tap again to play), when off screen, when the
   tab is hidden, and with a Pause/Play button that stays invisible until it takes keyboard focus. Under reduced motion nothing moves
   (the css shows a still arrangement). Without script the css shows the same still arrangement. */
(() => {
  'use strict';
  const gal = document.querySelector('[data-gal]');
  if (!gal) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const words = JSON.parse(document.getElementById('words')?.textContent || '{}');
  const say = (en) => words[en] || en;
  const TURN = 3800;      /* one plate changes every TURN ms, the plates alternate */
  const FADE = 2000;      /* a little longer than the css dissolve (1.8 s) */
  const stages = [...gal.querySelectorAll('.gal-st')].map((el) => ({ el, slides: [...el.querySelectorAll('li')], at: 0 }))
    .filter((s) => s.slides.length > 1);
  if (!stages.length) return;
  const btn = gal.querySelector('.gal-pp');
  /* Like any slideshow, only the photo in view is exposed to assistive technology; with script off or still, all are. */
  const expose = (s) => s.slides.forEach((li) => li.setAttribute('aria-hidden', String(!li.classList.contains('on'))));
  stages.forEach(expose);
  let turn = 0, timer = 0, hover = false, focus = false, tapped = false, userPaused = false, away = document.hidden, offscreen = true;
  const held = () => hover || focus || tapped || userPaused;
  const running = () => !held() && !away && !offscreen;
  const advance = () => {
    const s = stages[turn % stages.length];
    const from = s.slides[s.at];
    s.at = (s.at + 1) % s.slides.length;
    const to = s.slides[s.at];
    s.slides.forEach((li) => li.classList.remove('pv'));
    from.classList.remove('on'); from.classList.add('pv');
    to.classList.add('on');
    expose(s);
    setTimeout(() => from.classList.remove('pv'), FADE);
    turn += 1;
  };
  const arm = () => {
    clearTimeout(timer);
    gal.classList.toggle('is-held', held());
    if (running()) timer = setTimeout(() => { advance(); arm(); }, TURN);
  };
  const label = () => { if (btn) btn.textContent = say(userPaused ? 'Play' : 'Pause'); };
  if (btn) {
    btn.hidden = false;
    label();
    btn.addEventListener('click', () => { userPaused = !userPaused; label(); arm(); });
  }
  gal.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') { hover = true; arm(); } });
  gal.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') { hover = false; arm(); } });
  gal.addEventListener('focusin', () => { focus = true; arm(); });
  gal.addEventListener('focusout', (e) => { if (!gal.contains(e.relatedTarget)) { focus = false; arm(); } });
  /* A finger tap holds the photos still; the next tap lets them go again. */
  gal.addEventListener('click', (e) => {
    if ((e.pointerType === 'touch' || e.pointerType === 'pen') && !e.target.closest('button,a')) { tapped = !tapped; arm(); }
  });
  document.addEventListener('visibilitychange', () => { away = document.hidden; arm(); });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver((en) => { offscreen = !en[0].isIntersecting; arm(); }, { threshold: 0.2 }).observe(gal);
  } else { offscreen = false; arm(); }
})();
