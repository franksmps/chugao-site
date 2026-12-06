import { chromium } from 'c:/Users/Admin/.workbuddy/binaries/node/workspace/node_modules/playwright/index.mjs';
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1440, height: 1200 } });
await p.goto('http://127.0.0.1:8899/index.html', { waitUntil: 'networkidle' });
const info = await p.evaluate(() => {
  const sec = document.getElementById('cgs-feature');
  const cards = [...sec.querySelectorAll('.bc')];
  const bg = sec.querySelector('.bg');
  const bi = cards[0].querySelector('.bi');
  const img = bi.querySelector('img');
  const cs = getComputedStyle(bi);
  const is = getComputedStyle(img);
  return {
    containerW: bg.getBoundingClientRect().width,
    cardCount: cards.length,
    cardRects: cards.map(c => { const r = c.getBoundingClientRect(); return { w: Math.round(r.width), h: Math.round(r.height), top: Math.round(r.top) }; }),
    biRect: { w: Math.round(bi.getBoundingClientRect().width), h: Math.round(bi.getBoundingClientRect().height) },
    biAspect: cs.aspectRatio, biHeight: cs.height, biDisplay: cs.display,
    imgObjectFit: is.objectFit, imgW: is.width, imgH: is.height,
    imgRect: { w: Math.round(img.getBoundingClientRect().width), h: Math.round(img.getBoundingClientRect().height) },
    imgNatural: { w: img.naturalWidth, h: img.naturalHeight }
  };
});
console.log(JSON.stringify(info, null, 2));
await p.screenshot({ path: '_probe_cgs.png', clip: { x: 0, y: await p.evaluate(() => document.getElementById('cgs-feature').getBoundingClientRect().top + window.scrollY - 20), width: 1440, height: 900 } });
await b.close();
