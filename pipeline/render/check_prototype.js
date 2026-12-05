// Opens prototype/index.html in Chromium and runs every scenario inside the page.
// The page must agree with run_checks.py (all scenarios pass) and log no errors.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage(); const errs = [];
  pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => m.type() === 'error' && errs.push(m.text()));
  await pg.goto('file://' + path.resolve(__dirname, '../../prototype/index.html'));
  const fails = await pg.evaluate(() => D.scenarios.map(s => [s.id, checkScenario(s)]).filter(([, e]) => e.length));
  const n = await pg.evaluate(() => D.scenarios.length);
  await b.close();
  fails.forEach(([id, e]) => console.log(`FAIL ${id}\n  ${e.join('\n  ')}`));
  errs.forEach(e => console.log('PAGE ERROR ' + e));
  console.log(`prototype: ${n - fails.length}/${n} scenarios pass in the browser, ${errs.length} page errors`);
  process.exit(fails.length || errs.length ? 1 : 0);
})();
