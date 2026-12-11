const { chromium } = require('playwright');
(async () => {
  const items = JSON.parse(process.argv[2]);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.setContent(`<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,200..900&family=Cormorant+Garamond:ital,wght@0,300;1,300&display=block">` +
    items.map((it,i)=>`<div><span id=s${i} style="white-space:nowrap;font-size:75pt;font-variation-settings:'opsz' 12;${it[1]}">${it[0]}</span></div>`).join(''), {waitUntil:'networkidle'});
  await p.evaluate(() => document.fonts.ready);
  const w = await p.evaluate(n => [...Array(n).keys()].map(i => document.getElementById('s'+i).getBoundingClientRect().width*0.75), items.length);
  items.forEach((it,i)=>console.log((it[2]/w[i]*75).toFixed(2)+'pt', it[0]));
  await b.close();
})();
