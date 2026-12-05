const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  for (const f of ['manuscript', 'online_appendix']) {
    const page = await browser.newPage();
    await page.goto('file://' + path.resolve(__dirname, 'out', f + '.html'), { waitUntil: 'networkidle' });
    await page.waitForFunction(() => window.MathJax && MathJax.startup && MathJax.startup.promise, null, { timeout: 60000 });
    await page.evaluate(() => MathJax.startup.promise);
    await page.pdf({ path: path.resolve(__dirname, 'out', f + '.pdf'), format: 'Letter',
      margin: { top: '1in', bottom: '1in', left: '1in', right: '1in' }, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: '<div style="font-size:10pt;width:100%;text-align:center;font-family:serif"><span class="pageNumber"></span></div>' });
    await page.close();
  }
  await browser.close();
})();
