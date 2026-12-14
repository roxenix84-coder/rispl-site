/* home-sand.js: the Sandaura slideshow on the home page.
   One frame. The photos slide across on their own, one every few seconds, and loop. No visible buttons; the small bars under
   the frame only show which photo is up.
   It stops (WCAG 2.2.2): while anything in it has keyboard focus, after a finger tap (tap again to play), when it is off screen,
   when the tab is hidden, and with a Pause/Play button that stays invisible until it takes keyboard focus.
   Under reduced motion the photos still change, but with a plain short fade and no sliding (css).
   Without script the css shows the five photos as a still arrangement. */
(() => {
  'use strict';
  const gal = document.querySelector('[data-gal]');
  if (!gal) return;
  const stage = gal.querySelector('.gal-st');
  const slides = stage ? [...stage.querySelectorAll('li')] : [];
  if (slides.length < 2) return;
  const words = JSON.parse(document.getElementById('words')?.textContent || '{}');
  const say = (en) => words[en] || en;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const TURN = calm ? 5000 : 3600;   /* a new photo every TURN ms */
  const MOVE = 1000;                 /* a little longer than the css slide (0.95 s) */
  const btn = gal.querySelector('.gal-pp');
  const dots = document.createElement('p');
  dots.className = 'gal-dots';
  dots.setAttribute('aria-hidden', 'true');
  slides.forEach(() => dots.appendChild(document.createElement('i')));
  gal.appendChild(dots);
  let at = Math.max(0, slides.findIndex((li) => li.classList.contains('on')));
  /* Like any slideshow, only the photo in view is exposed to assistive technology; with script off, all are. */
  const show = () => {
    slides.forEach((li, i) => li.setAttribute('aria-hidden', String(i !== at)));
    [...dots.children].forEach((dot, i) => dot.classList.toggle('on', i === at));
  };
  show();
  let timer = 0, focus = false, tapped = false, userPaused = false, away = document.hidden, offscreen = true;
  const held = () => focus || tapped || userPaused;
  const running = () => !held() && !away && !offscreen;
  const advance = () => {
    const from = slides[at];
    at = (at + 1) % slides.length;
    slides.forEach((li) => li.classList.remove('pv'));
    from.classList.remove('on');
    from.classList.add('pv');
    slides[at].classList.add('on');
    show();
    setTimeout(() => from.classList.remove('pv'), MOVE);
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
  gal.addEventListener('focusin', () => { focus = true; arm(); });
  gal.addEventListener('focusout', (e) => { if (!gal.contains(e.relatedTarget)) { focus = false; arm(); } });
  /* A finger tap holds the photo still; the next tap lets the slideshow go again. */
  gal.addEventListener('click', (e) => {
    if ((e.pointerType === 'touch' || e.pointerType === 'pen') && !e.target.closest('button,a')) { tapped = !tapped; arm(); }
  });
  document.addEventListener('visibilitychange', () => { away = document.hidden; arm(); });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver((en) => { offscreen = !en[0].isIntersecting; arm(); }, { threshold: 0.2 }).observe(gal);
  } else { offscreen = false; arm(); }
})();
