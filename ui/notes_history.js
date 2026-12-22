// Before anyone votes: Results names who is awaited and takes notes; History
// stands the books read in the bookcase. Prints one JSON line for test_vote_ui.py.
// It writes notes, so it only ever runs against a local test server.
const { chromium } = require('playwright');
const [url, shots] = process.argv.slice(2);
if (!/^http:\/\/(127\.0\.0\.1|localhost)[:/]/.test(url)) { console.error('notes_history.js writes notes: local URLs only'); process.exit(2); }
(async () => {
  const browser = await chromium.launch();
  const report = {};
  for (const [name, vp] of [['phone', { width: 390, height: 844 }], ['desktop', { width: 1366, height: 900 }]]) {
    const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: shots ? 2 : 1 });
    const p = await ctx.newPage();
    const errors = []; p.on('pageerror', e => errors.push(e.message));
    await p.goto(url, { waitUntil: 'networkidle' });
    const r = { errors };
    await p.click('.tab-btn[data-tab="results"]');
    await p.waitForSelector('#ntAdd', { timeout: 5000 });
    r.awaiting = await p.$eval('#topTwo', e => e.innerText);
    await p.fill('#ntName', 'Tester ' + name);
    await p.fill('#ntText', 'A note from ' + name);
    await p.click('#ntAdd');
    await p.waitForTimeout(500);
    r.noteShown = await p.$eval('#ntList', e => e.innerText.includes('A note from'));
    r.removeButtons = await p.$$eval('.nt-rm', e => e.length);
    if (shots) await p.screenshot({ path: `${shots}/${name}-notes.png`, fullPage: true });
    p.on('dialog', d => d.accept());
    await p.click('.nt-rm');
    await p.waitForTimeout(500);
    r.noteGone = await p.$eval('#ntList', e => !e.innerText.includes('A note from ' + name));
    await p.click('.tab-btn[data-tab="history"]');
    await p.waitForTimeout(800);
    r.titleShown = await p.evaluate(() => document.body.innerText.includes('Vote for our next read'));
    r.readBooks = await p.$$eval('#shRead .sh-bk', e => e.length);
    r.readTop = await p.$eval('#shRead .sh-bk .sh-t', e => e.textContent);
    r.readClipped = await p.$$eval('#shRead .sh-bk', els => els.flatMap(b => [...b.querySelectorAll('.sh-t,.sh-a')]
      .filter(t => { const g = document.createRange(); g.selectNodeContents(t); const r = g.getBoundingClientRect(), x = t.closest('.sh-tx').getBoundingClientRect();
        return t.scrollWidth > t.clientWidth + 1 || r.top < x.top - 1 || r.bottom > x.bottom + 1 || r.left < x.left - 1 || r.right > x.right + 1; }).map(t => t.textContent)));
    // rendered thickness of each read spine, with its title and page count
    r.readSpines = await p.$$eval('#shRead .sh-bk', els => els.map(b => ({ title: b.querySelector('.sh-t').textContent,
      h: b.getBoundingClientRect().height, w: b.getBoundingClientRect().width, grown: b.dataset.grown === '1' })));
    // the case's width (spines scale with it below 640px) and whether the page scrolls sideways
    r.caseWidth = await p.$eval('#histShelf .sh-ledge', e => e.getBoundingClientRect().width);
    r.nicheWidth = await p.$eval('#shRead', e => e.getBoundingClientRect().width);
    r.scrollWidth = await p.evaluate(() => document.documentElement.scrollWidth);
    r.viewport = vp.width;
    if (shots) await p.screenshot({ path: `${shots}/${name}-history.png`, fullPage: true });
    await p.click('#shRead .sh-bk:last-child');
    await p.waitForTimeout(450);
    r.readSheet = await p.$eval('#shReadSheet', e => { const b = e.getBoundingClientRect(); return { on: e.classList.contains('on'), text: e.innerText, top: b.top, bottom: b.bottom, vh: innerHeight }; });
    report[name] = r;
    await ctx.close();
  }
  await browser.close();
  console.log(JSON.stringify(report));
})().catch(e => { console.error(e); process.exit(1); });
