// The overview video on an app's page: its thumbnail is a button, and pressing it opens the same kind of player
// as the Solutions demos on the top page (a dialog with the YouTube video, playing at once). YouTube loads only
// then, never with the page.
(function () {
  const card = document.querySelector('[data-video]');
  if (!card) return;
  let dialog, frame;

  // The silent preview in the thumbnail: loaded when the card comes near, playing only while it is on screen and
  // the player is closed, never when the visitor prefers reduced motion (the thumbnail stays).
  const preview = card.querySelector('.video-preview');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (preview && 'IntersectionObserver' in window) {
    preview.muted = true;
    preview.addEventListener('playing', () => preview.classList.add('is-playing'));
    new IntersectionObserver(entries => {
      entries.forEach(({ isIntersecting }) => {
        if (isIntersecting && !still.matches && !(dialog && dialog.open)) {
          if (!preview.src) preview.src = preview.getAttribute('data-src');
          preview.play().catch(() => {});
        } else {
          preview.pause();
        }
      });
    }, { threshold: 0.5 }).observe(preview);
  }

  function el(tag, cls, attrs) {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    Object.entries(attrs || {}).forEach(([k, v]) => node.setAttribute(k, v));
    return node;
  }

  function build() {
    dialog = el('dialog', 'video-dialog', { 'aria-labelledby': 'video-dialog-title' });
    const head = el('div', 'video-dialog-head');
    const title = el('h2', 'video-dialog-title', { id: 'video-dialog-title' });
    title.textContent = card.getAttribute('data-video-title');
    head.appendChild(title);
    frame = el('div', 'video-dialog-frame');
    const close = el('button', 'video-dialog-close', { type: 'button', 'aria-label': card.getAttribute('data-video-close') });
    close.appendChild(el('i', 'ri-close-line', { 'aria-hidden': 'true' }));
    close.addEventListener('click', () => dialog.close());
    dialog.append(head, frame, close);
    // A click outside the panel lands on the backdrop, which belongs to the <dialog> itself.
    dialog.addEventListener('click', e => {
      if (e.target !== dialog) return;
      const r = dialog.getBoundingClientRect();
      if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) dialog.close();
    });
    // Closing removes the player, which stops the video, and gives the focus back to the thumbnail.
    dialog.addEventListener('close', () => {
      document.documentElement.classList.remove('video-open');
      frame.replaceChildren();
      card.focus({ preventScroll: true });
      if (preview && preview.src && !still.matches) preview.play().catch(() => {});
    });
    document.body.appendChild(dialog);
  }

  card.addEventListener('click', () => {
    if (!dialog) build();
    const player = el('iframe', '', {
      title: card.getAttribute('data-video-title'),
      allow: 'autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share; fullscreen',
      allowfullscreen: '',
      referrerpolicy: 'strict-origin-when-cross-origin'
    });
    player.src = `https://www.youtube-nocookie.com/embed/${card.getAttribute('data-video')}?autoplay=1&rel=0&playsinline=1`;
    frame.replaceChildren(player);
    if (preview) preview.pause();
    dialog.showModal();
    document.documentElement.classList.add('video-open');
    dialog.querySelector('.video-dialog-close').focus();
  });
})();
