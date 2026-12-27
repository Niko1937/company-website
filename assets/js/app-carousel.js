// The app pages' screens to page through (built by scripts/app_pages/build.py): a sideways scroll that stops at each
// screen. The named buttons under it move it and follow it; a swipe or the arrow keys work too. Without this script
// the screens still scroll sideways.
(function () {
  document.querySelectorAll('[data-carousel]').forEach(function (carousel) {
    var track = carousel.querySelector('.carousel-track');
    var slides = track.children;
    var tabs = carousel.querySelectorAll('.carousel-tab');
    var current = 0;

    function go(i) {
      i = Math.max(0, Math.min(slides.length - 1, i));
      show(i);
      track.scrollTo({ left: i * track.clientWidth });
    }
    function show(i) {
      current = i;
      tabs.forEach(function (tab, n) {
        if (n === i) tab.setAttribute('aria-current', 'true');
        else tab.removeAttribute('aria-current');
      });
    }

    tabs.forEach(function (tab, n) { tab.addEventListener('click', function () { go(n); }); });
    track.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowRight') { ev.preventDefault(); go(current + 1); }
      if (ev.key === 'ArrowLeft') { ev.preventDefault(); go(current - 1); }
    });
    // A swipe moves it too: the screen nearest the middle is the current one.
    var pending = false;
    track.addEventListener('scroll', function () {
      if (pending) return;
      pending = true;
      requestAnimationFrame(function () {
        pending = false;
        show(Math.round(track.scrollLeft / track.clientWidth));
      });
    });
  });
})();
