// Admin tab: the votes list shows every ballot, and the ✕ beside one removes it.
// Also opens the Suggest tab, which shared the same lost script. Prints one JSON
// line for test_admin_votes.py. It deletes a ballot, so local test servers only.
const { chromium } = require('playwright');
const [url, password, victim] = process.argv.slice(2);
if (!/^http:\/\/(127\.0\.0\.1|localhost)[:/]/.test(url)) { console.error('admin_votes.js deletes ballots: local URLs only'); process.exit(2); }
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1366, height: 900 } });
  const p = await ctx.newPage();
  const errors = []; p.on('pageerror', e => errors.push(e.message));
  const dialogs = []; p.on('dialog', d => { dialogs.push(d.message()); d.accept(); });
  await p.goto(url, { waitUntil: 'networkidle' });
  const r = { errors, dialogs };
  await p.click('.tab-btn[data-tab="admin"]');
  await p.fill('#adminPw', password);
  await p.click('#adminUnlockBtn');
  await p.waitForSelector('#adminBallotBody tr', { timeout: 5000 }).catch(() => {});
  const voters = () => p.$$eval('#adminBallotBody tr td:first-child', e => e.map(t => t.textContent));
  r.before = await voters();
  r.deleteButtons = await p.$$eval('#adminBallotBody .ballot-delete-btn', e => e.length);
  const btn = await p.$(`#adminBallotBody .ballot-delete-btn[data-voter="${victim}"]`);
  if (btn) { await btn.click(); await p.waitForTimeout(600); }
  r.after = await voters();
  await p.click('.tab-btn[data-tab="suggest"]');
  await p.waitForTimeout(500);
  r.suggestionsListed = await p.$$eval('#suggestionList li', e => e.length);
  await ctx.close();
  await browser.close();
  console.log(JSON.stringify(r));
})().catch(e => { console.error(e); process.exit(1); });
