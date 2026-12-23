// The overview video on an app's page: its thumbnail is a button, and pressing it opens the same kind of player
// as the Solutions demos on the top page (a dialog with the YouTube video, playing at once). YouTube loads only
// then, never with the page.
(function () {
  const card = document.querySelector('[data-video]');
  if (!card) return;
  let dialog, frame;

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
    dialog.showModal();
    document.documentElement.classList.add('video-open');
    dialog.querySelector('.video-dialog-close').focus();
  });
})();
