// The app pages' menu on phones (built by scripts/app_pages/build.py), as on the Quests site: the button opens the
// sections, the support page and Download; Esc, a tap outside or choosing a link closes it.
(function () {
  var button = document.getElementById('appMenuBtn');
  var menu = document.getElementById('appMenu');
  if (!button || !menu) return;
  var header = button.closest('header');
  function setOpen(open) {
    menu.hidden = !open;
    button.setAttribute('aria-expanded', String(open));
    button.setAttribute('aria-label', button.getAttribute(open ? 'data-close-label' : 'data-open-label'));
    button.querySelector('i').className = open ? 'ri-close-line' : 'ri-menu-line';
  }
  button.addEventListener('click', function () { setOpen(menu.hidden); });
  menu.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setOpen(false); }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) { setOpen(false); button.focus(); } });
  document.addEventListener('click', function (e) { if (!menu.hidden && !header.contains(e.target)) setOpen(false); });
  // Wide again (the full menu shows in the bar): close it.
  window.matchMedia('(min-width: 1024px)').addEventListener('change', function (e) { if (e.matches) setOpen(false); });
})();

// On the app's own page the bar lies over the dark hero, clear until the page moves, then frosted (as on the
// Quests site).
(function () {
  var bar = document.querySelector('.app-header.over-hero');
  if (!bar) return;
  function update() { bar.classList.toggle('is-scrolled', window.scrollY > 24); }
  update();
  window.addEventListener('scroll', update, { passive: true });
})();

// On a computer the header's Download and the App Store badges on the page show a QR code to scan with the phone
// (the QR dialog in build.py; it opens /apps/<app>/get/, which sends each phone to its store). The badges inside
// the dialog still open the stores, and Google Play's badge always does: Google Play can install on the visitor's
// Android phone from a computer. On phones and tablets Download goes on to the download section and the badges to
// the stores.
(function () {
  var dialog = document.getElementById('qrDialog');
  if (!dialog || typeof dialog.showModal !== 'function') return;
  var computer = window.matchMedia('(hover: hover) and (pointer: fine)');
  document.addEventListener('click', function (e) {
    var link = e.target.closest('.header-download, a.store[href*="apps.apple.com"]');
    if (!link || dialog.contains(link) || !computer.matches) return;
    if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    dialog.showModal();
  });
  dialog.querySelector('[data-qr-close]').addEventListener('click', function () { dialog.close(); });
  // A click on the dimmed page around it closes it too.
  dialog.addEventListener('click', function (e) { if (e.target === dialog) dialog.close(); });
})();

// Links to a section of this page scroll there in at most 0.6 s (quick-scroll.js), not the browser's own smooth
// scroll, which takes over a second from the top to How it works. The offset under the bar is the page's
// scroll-padding-top. The address still shows the section, and Back returns to where the visitor was.
(function () {
  if (!window.quickScrollTo) return;
  document.addEventListener('click', function (e) {
    var link = e.target.closest('a[href^="#"]');
    if (!link || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var hash = link.getAttribute('href');
    var target = hash.length > 1 && document.getElementById(decodeURIComponent(hash.slice(1)));
    if (!target) return;
    e.preventDefault();
    var pad = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0;
    if (location.hash !== hash) history.pushState(null, '', hash);
    window.quickScrollTo(target.getBoundingClientRect().top + window.scrollY - pad);
  });
})();
