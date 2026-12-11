// node shot.js arquivo.html saida.png [largura] [escala]
const { chromium } = require('playwright');
(async () => {
  const [, , file, out, w = '1280', s = '1'] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: 900 }, deviceScaleFactor: +s });
  const errs = []; p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + require('path').resolve(file)); await p.waitForTimeout(400);
  await p.screenshot({ path: out, fullPage: true });
  const ov = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
  console.log('erros:', errs.length ? errs : 'nenhum', '| overflow horizontal:', ov);
  await b.close();
})();
