// Admin tab: the "Books we have read" editor changes the History bookcase.
// Edits one book's dates, moves a book, adds one, saves, then reads the History
// tab back. Prints one JSON line for test_read_books.py. Local test servers only.
const { chromium } = require('playwright');
const [url, password, width] = process.argv.slice(2);
if (!/^http:\/\/(127\.0\.0\.1|localhost)[:/]/.test(url)) { console.error('admin_read.js saves data: local URLs only'); process.exit(2); }
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: parseInt(width || '1366', 10), height: 900 } });
  const p = await ctx.newPage();
  const errors = []; p.on('pageerror', e => errors.push(e.message));
  p.on('dialog', d => d.accept());
  await p.goto(url, { waitUntil: 'networkidle' });
  const r = { errors };
  await p.click('.tab-btn[data-tab="admin"]');
  await p.fill('#adminPw', password);
  await p.click('#adminUnlockBtn');
  await p.waitForSelector('#adminReadList .admin-read-row', { timeout: 5000 }).catch(() => {});
  const rows = '#adminReadList .admin-read-row';
  r.rowsBefore = await p.$$eval(rows, e => e.length);
  r.firstWhen = await p.$eval(rows + ' .rd-when', e => e.value).catch(() => null);
  // Every field of the first row is on screen and wide enough to read.
  r.fieldWidths = await p.$$eval(rows + ':first-child input', e => e.map(i => Math.round(i.getBoundingClientRect().width)));
  r.rowFitsScreen = await p.$eval(rows + ':first-child', e => e.getBoundingClientRect().right <= window.innerWidth + 1);
  // Change the last book's dates, move it to the top, add a new book.
  const last = (await p.$$(rows)).pop();
  await (await last.$('.rd-when')).fill('November - December 2026');
  for (let i = 0; i < r.rowsBefore - 1; i++) {
    await p.click(`${rows}:nth-child(${r.rowsBefore - i}) [data-act="up"]`);
  }
  r.topAfterMove = await p.$eval(rows + ' .rd-title', e => e.value);
  await p.click('#readAddBtn');
  const added = (await p.$$(rows)).pop();
  await (await added.$('.rd-title')).fill('A Newly Added Book');
  await (await added.$('.rd-when')).fill('January 2027');
  await p.click('#readSaveBtn');
  await p.waitForFunction(() => document.getElementById('readStatus').textContent === 'Saved', null, { timeout: 5000 }).catch(() => {});
  r.status = await p.$eval('#readStatus', e => e.textContent);
  r.rowsAfter = await p.$$eval(rows, e => e.length);
  await p.click('.tab-btn[data-tab="history"]');
  await p.waitForTimeout(500);
  r.shelfTitles = await p.$$eval('#shRead .sh-bk .sh-t', e => e.map(t => t.textContent));
  r.shelfWhen = await p.$$eval('#shRead .sh-bk .sh-when', e => e.map(t => t.innerText.replace(/\s+/g, ' ').trim()));
  await ctx.close();
  await browser.close();
  console.log(JSON.stringify(r));
})().catch(e => { console.error(e); process.exit(1); });
