const { chromium } = require('c:/Users/Admin/.workbuddy/binaries/node/workspace/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 1200 } });
  await p.goto('http://127.0.0.1:8899/index.html', { waitUntil: 'networkidle' });
  const info = await p.evaluate(() => {
    const sec = document.getElementById('cgs-feature');
    const cards = [...sec.querySelectorAll('.bc')];
    const bg = sec.querySelector('.bg');
    const bi = cards[0].querySelector('.bi');
    const img = bi.querySelector('img');
    const cs = getComputedStyle(bi), is = getComputedStyle(img);
    return {
      containerW: Math.round(bg.getBoundingClientRect().width),
      cardCount: cards.length,
      cardRects: cards.map(c => { const r = c.getBoundingClientRect(); return { w: Math.round(r.width), h: Math.round(r.height), top: Math.round(r.top) }; }),
      biRect: { w: Math.round(bi.getBoundingClientRect().width), h: Math.round(bi.getBoundingClientRect().height) },
      biAspect: cs.aspectRatio, biHeight: cs.height,
      imgObjectFit: is.objectFit,
      imgRect: { w: Math.round(img.getBoundingClientRect().width), h: Math.round(img.getBoundingClientRect().height) },
      imgNatural: { w: img.naturalWidth, h: img.naturalHeight }
    };
  });
  console.log(JSON.stringify(info, null, 2));
  const top = await p.evaluate(() => document.getElementById('cgs-feature').getBoundingClientRect().top + window.scrollY - 20);
  await p.screenshot({ path: '_probe_cgs.png', clip: { x: 0, y: top, width: 1440, height: 900 } });
  await b.close();
})();
