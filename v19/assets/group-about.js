/* about group: the seven pictures of the emblem arrive once each (gentle fade, no loop). Without script, or with reduced motion, all stay visible. */
(function () {
  var items = document.querySelectorAll('.ab-m');
  if (!items.length) return;
  var calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  if (calm || !('IntersectionObserver' in window)) {
    items.forEach(function (el) { el.classList.add('is-in'); });
    return;
  }
  var io = new IntersectionObserver(function (list) {
    list.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
    });
  }, { threshold: 0.25 });
  items.forEach(function (el) { io.observe(el); });
})();
