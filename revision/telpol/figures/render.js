const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [f, w, h] of [['Figure_1', 1600, 1000], ['Graphical_abstract', 1600, 820]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    await p.goto('file://' + process.cwd() + '/' + f + '.svg');
    await p.screenshot({ path: f + '.png' });
    await p.pdf({ path: f + '.pdf', width: w + 'px', height: h + 'px', printBackground: true, pageRanges: '1' });
    await p.close();
  }
  await b.close();
})();
