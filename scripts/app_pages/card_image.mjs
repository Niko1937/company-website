// The image of an app's card in Solutions (images/apps/<app>/card-<lang>.webp): the app page's hero (court and
// shots, phone and its three number cards) without its words, cut to 16:9 and taken at 1920 x 1080.
//   Needs the site served locally (python3 -m http.server 8080) and Playwright (npm i playwright, outside the repo).
//   node scripts/app_pages/card_image.mjs <ja|en> <out.png> [app]
// Then shrink it to 1560 x 878 webp (see README "アプリのカード").
import { chromium } from 'playwright';

const [lang, out, app = 'pickle-up'] = process.argv.slice(2);
if (!['ja', 'en'].includes(lang) || !out) throw new Error('usage: node card_image.mjs <ja|en> <out.png> [app]');

// The hero on a wide screen (the court with its shots, the phone and its three number cards), its words
// hidden, cut to 16:9 around the phone: the picture is laid out for the wide hero, so it stays where it
// belongs. The cut is centred on the phone, which puts the court in the middle of the frame too.
const VIEW = { width: 1536, height: 864 };
const CLIP_HEIGHT = 612;
const CLIP_WIDTH = CLIP_HEIGHT * 16 / 9;
// How much bigger the three number cards are drawn in the card's picture.
const CARD_SCALE = 1.4;
// Where the clip starts above the phone, and where the net card's top goes (a share of the clip's height):
// just below the landing marker in the kitchen, so it neither covers the marker nor leaves a sliver of the net
// showing above it.
const CLIP_ABOVE_PHONE = 42;
const NET_TOP = 0.455;

const browser = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
try {
  const page = await browser.newPage({ viewport: VIEW, deviceScaleFactor: 1920 / CLIP_WIDTH });
  await page.goto(`http://localhost:8080/${lang}/apps/${app}/`, { waitUntil: 'networkidle' });
  await page.addStyleTag({ content: `
    *{animation:none!important;transition:none!important}
    .hero-copy{visibility:hidden!important}
    .app-header,.site-header,header{visibility:hidden!important}
    /* The card shows the picture at about a third of its size: the number cards are made bigger so their
       words stay readable there (only in the card's picture, not on the page). Each grows away from the
       phone, so it does not cover it. */
    .hero-stat{transform:scale(var(--card-scale));}
    .hero-stat-1{transform-origin:right center}
    .hero-stat-3{transform-origin:right bottom}
    .hero-stat-2{transform-origin:left center}
    /* The net card's first phrase ("Height over the net") on one line; only "(median)" may wrap. */
    .hero-stat-2{width:max-content;max-width:none}
    .hero-stat-2 .phrase{white-space:nowrap}
  ` });
  await page.evaluate((scale) => document.documentElement.style.setProperty('--card-scale', String(scale)), CARD_SCALE);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  // Use the picture's empty space: the in-rate card moves up level with the phone's top, and the net card to
  // NET_TOP of the clip.
  await page.evaluate(({ scale, netTop }) => {
    const phone = document.querySelector('.hero-media .phone').getBoundingClientRect();
    const move = (el, top) => {
      el.style.transform = `translateY(${top - el.getBoundingClientRect().top}px) scale(${scale})`;
    };
    move(document.querySelector('.hero-stat-1'), phone.top);
    move(document.querySelector('.hero-stat-2'), phone.top + netTop);
  }, { scale: CARD_SCALE, netTop: NET_TOP * CLIP_HEIGHT - CLIP_ABOVE_PHONE });
  await page.waitForTimeout(200);
  const hero = await page.locator('.hero').boundingBox();
  const phone = await page.locator('.hero-media .phone').boundingBox();
  const middle = phone.x + phone.width / 2;
  const x = Math.min(Math.max(middle - CLIP_WIDTH / 2, hero.x), hero.x + hero.width - CLIP_WIDTH);
  await page.screenshot({ path: out, clip: { x, y: phone.y - CLIP_ABOVE_PHONE, width: CLIP_WIDTH, height: CLIP_HEIGHT } });
} finally {
  await browser.close();
}
