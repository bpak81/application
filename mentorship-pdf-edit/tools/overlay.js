// Usage: node overlay.js <overlay.html> <out.pdf>
// Renders a single letter-size page with transparent background.
const { chromium } = require('playwright');
(async () => {
  const [, , html, out] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + require('path').resolve(html));
  await p.evaluate(() => document.fonts.ready);
  if (process.argv[4] === 'measure') {
    console.log(await p.evaluate(() => window.measure && window.measure()));
  }
  await p.pdf({ path: out, width: '8.5in', height: '11in', printBackground: true, omitBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await b.close();
})();
