/* Treetops: down through the trees. The page is complete without this file.
   Fall:  as you scroll, you drop from above the treetops, through a gap in the leaves, to the trunks.
   Grow:  tall letters, photos and portraits grow up from the ground.
   Drift: photos move a little as you pass them. */
(() => {
  /* ---------- the film: plays unless the visitor asked for less motion or data, and can always be paused ---------- */
  window.fallReady = true;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const box = document.querySelector('[data-film]');
  const reel = box.querySelector('video');
  const toggle = box.querySelector('.film-btn');
  const label = () => { if (!box.querySelector('.is-still')) toggle.textContent = reel.paused ? 'Play film' : 'Pause film'; };
  const play = () => {
    if (!reel.src) reel.src = reel.dataset.src;
    reel.play().catch(() => {}); // refused by the browser: the still picture stays
  };
  toggle.hidden = false;
  toggle.addEventListener('click', () => { if (reel.paused) play(); else reel.pause(); });
  ['play', 'pause'].forEach((type) => reel.addEventListener(type, label));
  label();
  if (!calm && !navigator.connection?.saveData) play();
  if (calm) return;
  const $ = (s) => document.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const clamp = (n, a = 0, b = 1) => Math.max(a, Math.min(b, n));
  const part = (p, a, b) => clamp((p - a) / (b - a));
  const soft = (t) => t * t * (3 - 2 * t);
  const root = document.documentElement;

  /* ---------- fall ---------- */
  const fall = $('.fall');
  const hero = $('.hero');
  const film = $('.hero .film');
  const words = $('.hero-in');
  const button = $('.film-btn');
  const [ca, cb] = $$('.crown');
  const floor = $('.floor-img');
  const nums = $$('.floor dd');
  const tally = $('.floor .wrap');
  const falls = root.classList.contains('falls'); // set in the page's head, before the first paint

  // Zooming a playing film is slow, so the fall zooms the frame it stopped on
  const video = $('.hero video');
  const still = document.createElement('canvas');
  still.className = 'still';
  still.setAttribute('aria-hidden', 'true');
  film.append(still);
  let frozen = false;
  let rested = false;
  const rest = (away) => {
    if (away === frozen) return;
    if (away) {
      if (video.readyState < 2) return; // nothing to draw yet: the poster does the job
      still.width = video.videoWidth;
      still.height = video.videoHeight;
      still.getContext('2d').drawImage(video, 0, 0);
      rested = !video.paused;
      video.pause();
    } else if (rested) video.play().catch(() => {});
    frozen = away;
    film.classList.toggle('is-still', away);
  };
  [ca, cb, floor].forEach((i) => i.decode().catch(() => {}));

  const drop = () => {
    const r = fall.getBoundingClientRect();
    if (r.bottom < -50) return;
    const p = clamp(-r.top / (r.height - innerHeight));
    words.style.transform = `translateY(${(-part(p, 0, 0.24) * innerHeight * 0.4).toFixed(1)}px)`;
    words.style.opacity = button.style.opacity = (1 - part(p, 0.06, 0.2)).toFixed(3);
    // one continuous zoom: the film first, then the still leaves that replace it
    const zoom = Math.exp(p * 4.4);
    film.style.transform = `scale(${Math.min(zoom, 4).toFixed(4)})`;
    film.style.opacity = (1 - soft(part(p, 0.14, 0.27))).toFixed(3);
    rest(p > 0.004);
    hero.style.visibility = p > 0.3 ? 'hidden' : '';
    hero.classList.toggle('is-past', p > 0.18);
    const za = zoom * 0.85 + 0.15;
    ca.style.transform = `scale(${za.toFixed(4)})`;
    ca.style.opacity = (1 - part(p, 0.62, 0.74)).toFixed(3);
    ca.style.visibility = p < 0.75 ? '' : 'hidden';
    cb.style.transform = `scale(${(0.55 + Math.exp(Math.max(0, p - 0.2) * 3.5) * 0.5).toFixed(4)})`;
    cb.style.opacity = (1 - part(p, 0.74, 0.88)).toFixed(3);
    cb.style.visibility = p < 0.89 ? '' : 'hidden';
    floor.style.visibility = p < 0.13 ? 'hidden' : '';
    floor.style.transform = `scale(${(1.35 - 0.35 * soft(part(p, 0.2, 1))).toFixed(4)})`;
    tally.style.opacity = part(p, 0.6, 0.7).toFixed(3);
    nums.forEach((n, i) => n.style.setProperty('--tall-n', soft(part(p, 0.64 + i * 0.045, 0.82 + i * 0.045)).toFixed(3)));
  };
  // The keyboard can still reach the buttons above
  hero.addEventListener('focusin', () => { if (falls && hero.classList.contains('is-past')) fall.scrollIntoView(); });

  /* ---------- drift ---------- */
  const drifting = ['.why-pic', '.work li', '.rev', '.end'].flatMap((s) => $$(s));
  const drift = () => drifting.forEach((e) => {
    const r = e.getBoundingClientRect();
    if (r.top > innerHeight || r.bottom < 0) return;
    e.style.setProperty('--go', clamp((innerHeight - r.top) / (innerHeight + r.height)).toFixed(3));
  });

  const draw = () => { if (falls) drop(); drift(); };
  let queued = false;
  addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; draw(); }); } }, { passive: true });
  addEventListener('resize', draw);
  draw();

  /* ---------- grow ---------- */
  root.classList.add('grows');
  const quote = $('.rev blockquote p');
  const line = quote.textContent;
  quote.textContent = '';
  line.split(' ').forEach((w, i) => {
    const s = document.createElement('span');
    s.className = 'w';
    s.style.setProperty('--w', i);
    s.textContent = w;
    quote.append(s, ' ');
  });
  const io = new IntersectionObserver((l) => l.forEach((e) => {
    if (!e.isIntersecting && e.boundingClientRect.top > 0) return;
    e.target.classList.remove('wait');
    e.target.classList.add('is-grown');
    io.unobserve(e.target);
  }), { rootMargin: '0px 0px -14% 0px' });
  ['main h2', '.who li', '.ppl-grid li', '.rev li:first-child'].forEach((s) => $$(s).forEach((e, i) => {
    if (e.getBoundingClientRect().top < innerHeight) return;
    e.style.setProperty('--n', innerWidth > 1000 ? i : i % 2);
    e.classList.add('wait');
    io.observe(e);
  }));
})();
