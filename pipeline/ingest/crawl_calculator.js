#!/usr/bin/env node
/**
 * Stage 0 — INGEST, Source S1 (Kanton Zürich, Quellensteuer-Tarifrechner).
 *
 * Deterministic, exhaustive crawl of the live calculator. No AI involved:
 * the calculator is the ground truth, so we explore it mechanically instead of
 * letting a model guess its logic.
 *
 * How it works
 *   - The calculator is an Angular SPA; every question is a radio group.
 *   - State = the ordered list of answers given so far (a "path").
 *   - For each path we load a fresh page, replay the answers, then read the DOM:
 *     every radio group in document order, its section heading, its options,
 *     and the "Ergebnis" (result) box.
 *   - The first unanswered group is the next question. One child state per option.
 *   - A state with no unanswered group is a leaf; its result text is recorded.
 *
 * Output (sources/S1-zh-calculator/):
 *   crawl.json      full tree: every node, its visible questions, options, result
 *   snapshot.meta   crawl date, URL, bundle hash (to detect when the source changes)
 *
 * Usage: node pipeline/ingest/crawl_calculator.js [--workers 6] [--max-nodes 5000]
 */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const URL = 'https://www.zh.ch/de/steuern-finanzen/steuern/quellensteuer/quellensteuer-tarife/_jcr_content/main/singlepageapplicatio.zhweb-spa-snippet.zhweb-cache.html';
const OUT = path.join(__dirname, '../../sources/S1-zh-calculator');
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? Number(process.argv[i + 1]) : d; };
const WORKERS = arg('--workers', 6);
const MAX_NODES = arg('--max-nodes', 5000);

async function readState(page) {
  return page.evaluate(() => {
    const root = document.querySelector('app-questionnaire');
    const groups = [];
    const seen = new Set();
    // Walk radios in document order, group by name.
    for (const input of root.querySelectorAll('app-withholding-tax-rate-questionnaire input')) {
      if (input.type !== 'radio') { groups.push({ name: '__unsupported__' + input.type, unsupported: true }); continue; }
      if (seen.has(input.name)) continue;
      seen.add(input.name);
      const radios = [...root.querySelectorAll(`input[name="${CSS.escape(input.name)}"]`)];
      const q = input.closest('.spa-question') || input.closest('div');
      const title = (q.querySelector('h4, legend, .spa-question__title') || {}).innerText || '';
      // nearest preceding section heading (h3)
      let section = '';
      const all = [...root.querySelectorAll('h3, input')];
      for (const el of all) { if (el.tagName === 'H3') section = el.innerText.trim(); if (el === input) break; }
      // component type
      let comp = input.parentElement; while (comp && !comp.tagName.toLowerCase().startsWith('app-')) comp = comp.parentElement;
      groups.push({
        name: input.name,
        component: comp ? comp.tagName.toLowerCase() : null,
        section,
        title: title.trim(),
        options: radios.map(r => ({ value: r.value, id: r.id, label: (root.querySelector(`label[for="${CSS.escape(r.id)}"]`) || {}).innerText?.trim() })),
        answered: radios.find(r => r.checked)?.id || null,
      });
    }
    const otherControls = [...root.querySelectorAll('app-withholding-tax-rate-questionnaire select, app-withholding-tax-rate-questionnaire textarea, app-withholding-tax-rate-questionnaire button')]
      .map(e => e.tagName + ':' + (e.innerText || e.name || ''));
    const res = root.querySelector('#result')?.parentElement;
    const result = res ? res.innerText.replace('Neue Tarifbestimmung ermitteln', '').replace(/^Ergebnis\s*/, '').trim() : '';
    return { groups, otherControls, result };
  });
}

async function replay(page, steps) {
  await page.goto(URL);
  await page.waitForSelector('app-withholding-tax-rate-questionnaire input');
  for (const id of steps) {
    await page.locator(`label[for="${id}"]`).click();
    await page.waitForTimeout(60);
  }
  await page.waitForTimeout(120);
  return readState(page);
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const pages = await Promise.all(Array.from({ length: WORKERS }, () => browser.newPage()));
  const nodes = [];           // {id, path:[optionIds], pathLabels, state, next, children:[]}
  const queue = [{ path: [], parent: null }];
  let active = 0;

  async function work(page) {
    while (queue.length || active) {
      const job = queue.shift();
      if (!job) { await new Promise(r => setTimeout(r, 50)); continue; }
      if (nodes.length >= MAX_NODES) { console.error('MAX_NODES reached'); queue.length = 0; break; }
      active++;
      let state;
      for (let attempt = 0; attempt < 3; attempt++) {
        try { state = await replay(page, job.path); break; } catch (e) { if (attempt === 2) throw e; }
      }
      const node = { id: nodes.length, parent: job.parent, path: job.path, state };
      nodes.push(node);
      const next = state.groups.find(g => !g.unsupported && !g.answered);
      if (next) {
        node.next = next.name;
        for (const o of next.options) queue.push({ path: [...job.path, o.id], parent: node.id });
      } else {
        node.leaf = true;
      }
      if (nodes.length % 25 === 0) console.error(`nodes=${nodes.length} queue=${queue.length}`);
      active--;
    }
  }
  await Promise.all(pages.map(work));

  // bundle fingerprint: lets the pipeline detect that the source changed
  await pages[0].goto(URL);
  const html = await pages[0].content();
  const bundle = (html.match(/main\.[a-f0-9]+\.js/) || [''])[0];
  fs.writeFileSync(path.join(OUT, 'crawl.json'), JSON.stringify(nodes.sort((a, b) => a.id - b.id), null, 1));
  fs.writeFileSync(path.join(OUT, 'snapshot.meta'), JSON.stringify({ crawled_at: new Date().toISOString(), url: URL, bundle, nodes: nodes.length, leaves: nodes.filter(n => n.leaf).length }, null, 2) + '\n');
  console.error(`done: ${nodes.length} nodes, ${nodes.filter(n => n.leaf).length} leaves`);
  await browser.close();
})();
