// A smooth scroll whose length we choose: the browser's own smooth scroll (scroll-behavior: smooth) takes over a
// second across a long page. Near targets take about a quarter of a second and far ones at most 0.6 s, fast at
// first and easing in at the end, so it is clear where the page went without waiting for it (motion guides put large
// moves at 0.4-0.6 s). A wheel, touch or key press hands the page back to the visitor at once. With reduced motion
// it jumps. Used by the Quests top page (section-links.js) and the app pages (app-menu.js).
(function () {
  'use strict';
  var frame = 0;
  function stop() { cancelAnimationFrame(frame); frame = 0; }
  ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function (type) {
    window.addEventListener(type, stop, { passive: true });
  });
  window.quickScrollTo = function (top) {
    stop();
    var from = window.scrollY;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var to = Math.max(0, Math.min(max, top));
    var distance = to - from;
    if (Math.abs(distance) < 1 || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      window.scrollTo({ top: to, behavior: 'instant' });
      return;
    }
    var duration = Math.min(600, Math.max(250, 150 + Math.abs(distance) * 0.075));
    var start = performance.now();
    function step(now) {
      var t = Math.min(1, (now - start) / duration);
      var eased = 1 - Math.pow(1 - t, 3);
      window.scrollTo({ top: from + distance * eased, behavior: 'instant' });
      frame = t < 1 ? requestAnimationFrame(step) : 0;
    }
    frame = requestAnimationFrame(step);
  };
})();
