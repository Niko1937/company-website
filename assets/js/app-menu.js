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

// The QR code beside the store badges (computers only): pressing it opens it large in a dialog, rising out of the
// page, so a phone's camera reads it easily. Esc, the close button or a click outside closes it.
(function () {
  const buttons = document.querySelectorAll('.get-qr');
  if (!buttons.length) return;
  let dialog;
  function build(btn) {
    dialog = document.createElement('dialog');
    dialog.className = 'qr-dialog';
    dialog.setAttribute('aria-labelledby', 'qr-dialog-title');
    const code = document.createElement('img');
    code.className = 'qr-dialog-code';
    code.src = btn.querySelector('img').getAttribute('src');
    code.alt = '';
    code.width = code.height = 224;
    // As TikTok's and Wise's: what it is for on top, how to use it under the code
    const title = document.createElement('h2');
    title.className = 'qr-dialog-title';
    title.id = 'qr-dialog-title';
    title.textContent = btn.getAttribute('data-qr-title');
    const hint = document.createElement('p');
    hint.className = 'qr-dialog-hint';
    hint.textContent = btn.getAttribute('data-qr-hint');
    const close = document.createElement('button');
    close.type = 'button';
    close.className = 'video-dialog-close';
    close.setAttribute('aria-label', btn.getAttribute('data-qr-close'));
    close.innerHTML = '<i class="ri-close-line" aria-hidden="true"></i>';
    close.addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
    dialog.append(close, title, code, hint);
    document.body.appendChild(dialog);
  }
  buttons.forEach(btn => btn.addEventListener('click', () => {
    if (!dialog) build(btn);
    if (typeof dialog.showModal === 'function') dialog.showModal(); else dialog.setAttribute('open', '');
  }));
})();
