const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.setContent(`<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,200..900&family=Cormorant+Garamond:ital,wght@0,300;1,300&display=block">
  <span id=a style="font-family:'Cormorant Garamond';font-weight:300;font-size:100px;white-space:nowrap">"This community exists to develop coaches who are capable,</span><br>
  <span id=b style="font-family:'Cormorant Garamond';font-weight:300;font-size:100px;white-space:nowrap">Information is free.</span><br>
  <span id=c style="font-family:'Nunito Sans';font-weight:800;font-size:100px;letter-spacing:.16em;white-space:nowrap;font-variation-settings:'opsz' 12">THE MUSCLE INTELLIGENCE STANDARD</span><br>
  <span id=d style="font-family:'Nunito Sans';font-weight:400;font-size:100px;white-space:nowrap;font-variation-settings:'opsz' 12">Anyone can know more. Very few</span>`, {waitUntil:'networkidle'});
  await p.evaluate(() => document.fonts.ready);
  console.log(await p.evaluate(() => ['a','b','c','d'].map(i => document.getElementById(i).getBoundingClientRect().width)));
  await b.close();
})();
