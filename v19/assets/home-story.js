/* Story section: each part below the fold settles in once as it arrives. No script, or reduced motion: everything is simply there. */
(function () {
  var els = document.querySelectorAll('[data-st]');
  if (!els.length || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  var io = new IntersectionObserver(function (list) {
    list.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('st-in'); io.unobserve(e.target); }
    });
  }, { threshold: 0.12 });
  els.forEach(function (el) {
    if (el.getBoundingClientRect().top > window.innerHeight) { el.classList.add('st-pre'); io.observe(el); }
  });
})();
