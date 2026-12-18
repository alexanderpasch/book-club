// Drives /vote in Chromium at phone and desktop width and prints one JSON
// line of measurements for test_vote_ui.py. Usage: node ui/vote_page.js URL [shotdir]
const { chromium } = require('playwright');
const [url, shots] = process.argv.slice(2);
// It submits ballots, so it only ever runs against a local test server.
if (!/^http:\/\/(127\.0\.0\.1|localhost)[:/]/.test(url)) { console.error('vote_page.js submits ballots: local URLs only'); process.exit(2); }
(async () => {
  const browser = await chromium.launch();
  const report = {};
  for (const [name, vp] of [['phone', { width: 390, height: 844 }], ['small', { width: 320, height: 568 }], ['desktop', { width: 1366, height: 900 }]]) {
    const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: shots ? 2 : 1 });
    const p = await ctx.newPage();
    const errors = [];
    p.on('pageerror', e => errors.push(e.message));
    await p.goto(url, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    const r = { errors, viewport: vp.width };
    r.books = await p.$$eval('.sh-bk', els => els.length);
    r.clipped = await p.$$eval('.sh-bk', els => els.flatMap(b => [...b.querySelectorAll('.sh-t,.sh-a')]
      .filter(t => { const g = document.createRange(); g.selectNodeContents(t); const x = g.getBoundingClientRect(), bb = b.getBoundingClientRect();
        return t.scrollWidth > t.clientWidth + 1 || x.left < bb.left || x.right > bb.right + 1 || x.top < bb.top || x.bottom > bb.bottom + 1; })
      .map(t => t.textContent)));
    r.scrollWidth = await p.evaluate(() => document.documentElement.scrollWidth);
    r.clippedAfterScoring = null;
    const hs = await p.$$eval('.sh-bk', els => els.map(e => e.getBoundingClientRect().height));
    r.thickest = Math.max(...hs); r.thinnest = Math.min(...hs);
    r.bookLefts = await p.$$eval('.sh-bk', els => new Set(els.map(e => Math.round(e.getBoundingClientRect().left))).size);
    // books sit a little unevenly, as real ones do, but never far out of line
    r.bookSpread = await p.$$eval('.sh-bk', els => { const L = els.map(e => e.getBoundingClientRect().left), R = els.map(e => e.getBoundingClientRect().right);
      return Math.round(Math.max(Math.max(...L) - Math.min(...L), Math.max(...R) - Math.min(...R))); });
    r.startButton = await p.$eval('#shReview', e => e.textContent);
    r.howGap = await p.evaluate(() => Math.round(document.querySelector('.sh-how').getBoundingClientRect().top - document.getElementById('shCompareBtn').getBoundingClientRect().bottom));
    // a spine is as thick as its page count says, however long its title
    r.spinesGrew = await p.$$eval('.sh-bk', els => els.filter(e => Math.abs(e.getBoundingClientRect().height - parseFloat(e.style.getPropertyValue('--h'))) > 1
      || e.querySelector('.sh-tx').getBoundingClientRect().height > e.clientHeight).map(e => e.textContent));
    r.labelsBefore = await p.$$eval('.sh-score', e => e.length);
    if (shots) await p.screenshot({ path: `${shots}/${name}-shelf.png`, fullPage: true });
    r.shelfTop = await p.$eval('.sh-case', e => e.getBoundingClientRect().top + window.scrollY);
    r.howText = await p.$eval('.sh-how', e => e.innerText);
    // on a wide screen the side column shares the case's top moulding and its foot
    r.sideAlign = await p.evaluate(() => {
      const c = document.querySelector('.sh-case').getBoundingClientRect();
      const f = document.querySelector('.sh-foot').getBoundingClientRect(), h = document.querySelector('.sh-how').getBoundingClientRect();
      return { top: Math.round(f.top - (c.top + c.width * 0.1125)), bottom: Math.round(c.bottom - f.bottom) };
    });
    // the books stand inside the drawn case's open bay, and the page sits on the marbled endpaper
    r.inBay = await p.evaluate(() => {
      const c = document.querySelector('.sh-case'), st = getComputedStyle(c), cb = c.getBoundingClientRect();
      const sb = document.getElementById('shStack').getBoundingClientRect();
      return sb.left >= cb.left + parseFloat(st.borderLeftWidth) - 1 && sb.right <= cb.right - parseFloat(st.borderRightWidth) + 1
        && sb.bottom <= cb.bottom - parseFloat(st.borderBottomWidth) + 1 && sb.top >= cb.top + parseFloat(st.borderTopWidth) - 1
        && parseFloat(st.borderTopWidth) > 40;
    });
    r.caseArt = await p.$eval('.sh-case', e => getComputedStyle(e).borderImageSource);
    // the shop sign hangs over the case: loaded, below the hint, lettering inside the oval and unclipped
    r.sign = await p.evaluate(() => {
      const s = document.querySelector('#bsShop .sh-sign'), img = s.querySelector('img'), b = s.getBoundingClientRect();
      const c = document.querySelector('#bsShop .sh-case').getBoundingClientRect(), h = document.getElementById('shHint').getBoundingClientRect();
      const f = s.querySelector('.sh-sign-face').getBoundingClientRect();
      const spans = [...s.querySelectorAll('.sh-sign-face span')];
      return { loaded: img.complete && img.naturalWidth > 0, text: spans.map(e => e.textContent),
        aboveCase: b.bottom <= c.top + 1, hintBeside: h.left >= b.right - 1 && h.top < b.bottom && h.bottom > b.top,
        textInOval: spans.every(e => { const r = e.getBoundingClientRect(); return r.left >= f.left - 1 && r.right <= f.right + 1 && r.top >= f.top - 1 && r.bottom <= f.bottom + 1 && r.height > 6; }) };
    });
    r.marble = await p.evaluate(() => getComputedStyle(document.body, '::before').backgroundImage);
    r.narration = await p.evaluate(() => /Engravings|drawn for us/.test(document.body.innerText));
    // on a first visit the top book slides out once, to show the books move
    await p.waitForTimeout(2300);
    r.nudged = await p.evaluate(() => localStorage.getItem('bc_nudged') === '1');
    r.hint = await p.$eval('#shHint', e => e.hidden ? '' : e.textContent);
    r.slots = await p.$$eval('#shStack .sh-slot', e => e.length);
    if (name === 'desktop') {
      const bk = await p.$('.sh-bk');
      const before = await bk.evaluate(e => e.getBoundingClientRect().left);
      await bk.hover();
      await p.waitForTimeout(300);
      r.hoverShift = (await bk.evaluate(e => e.getBoundingClientRect().left)) - before;
      await p.mouse.move(5, 5);
      await p.waitForTimeout(250);
    }
    // a book sheet never runs off the top or bottom of a short screen, and scrolls inside
    const vp0 = p.viewportSize();
    await p.setViewportSize({ width: vp0.width, height: 540 });
    await p.click('.sh-bk');
    await p.waitForTimeout(450);
    r.sheetFits = await p.$eval('#shBook', e => { const b = e.getBoundingClientRect();
      return { top: Math.round(b.top), bottom: Math.round(b.bottom), vh: innerHeight, scrolls: e.scrollHeight > e.clientHeight }; });
    await p.keyboard.press('Escape');
    await p.waitForTimeout(350);
    await p.setViewportSize(vp0);
    await p.waitForTimeout(200);
    const target = await p.$('.sh-bk >> text=Headshot');
    await target.click();
    await p.waitForTimeout(350);
    r.sheetOpen = await p.$eval('#shBook', e => e.classList.contains('on') && getComputedStyle(e).visibility === 'visible');
    await p.$eval('#shRange', e => { e.value = '2'; e.dispatchEvent(new Event('input', { bubbles: true })); });
    if (shots) await p.screenshot({ path: `${shots}/${name}-book.png` });
    r.emptyCritics = await p.$eval('#shBook', e => /None gathered/i.test(e.innerText));
    r.coverWidth = await p.$eval('#shBook .sh-cover', e => e.getBoundingClientRect().width);
    r.aboutBesideCover = await p.$eval('#shBook', e => e.querySelector('.sh-about').getBoundingClientRect().left
      >= e.querySelector('.sh-cover').getBoundingClientRect().right);
    r.aboutFontPx = await p.$eval('#shAbout', e => parseFloat(getComputedStyle(e).fontSize));
    // letting go of the slider keeps the score; the button moves on to a book still to score
    await p.$eval('#shRange', e => e.dispatchEvent(new Event('change', { bubbles: true })));
    await p.waitForTimeout(200);
    r.nextButton = await p.$eval('#shNext', e => e.textContent);
    r.scoreWords = await p.$eval('#shVw', e => e.textContent);
    r.ticks = await p.$$eval('#shBook .sh-ticks span', e => e.map(x => x.textContent));
    const before = await p.$eval('#shBook .sh-h3', e => e.textContent);
    await p.click('#shNext');
    await p.waitForTimeout(300);
    r.movedOn = (await p.$eval('#shBook .sh-h3', e => e.textContent)) !== before;
    r.movedToUnscored = await p.$eval('#shSc', e => e.classList.contains('unset'));
    await p.keyboard.press('Escape');
    await p.waitForTimeout(350);
    r.labelsAfter = await p.$$eval('.sh-score', e => e.map(x => x.textContent));
    r.hintAfter = await p.$eval('#shHint', e => e.hidden);
    r.slotsAfter = await p.$$eval('#shStack .sh-slot', e => e.length);
    r.labelInsideBook = await p.$eval('.sh-score', l => {
      const a = l.getBoundingClientRect(), b = l.closest('.sh-bk').getBoundingClientRect();
      return a.left >= b.left && a.right <= b.right && a.top >= b.top && a.bottom <= b.bottom;
    });
    r.labelFontPx = await p.$eval('.sh-score', l => parseFloat(getComputedStyle(l).fontSize));
    r.clippedAfterScoring = await p.$$eval('.sh-bk', els => els.flatMap(b => [...b.querySelectorAll('.sh-t,.sh-a')]
      .filter(t => { const g = document.createRange(); g.selectNodeContents(t); const x = g.getBoundingClientRect(), bb = b.getBoundingClientRect();
        return t.scrollWidth > t.clientWidth + 1 || x.left < bb.left || x.right > bb.right + 1 || x.top < bb.top || x.bottom > bb.bottom + 1; })
      .map(t => t.textContent)));
    r.count = await p.$eval('#shCount', e => e.textContent);
    r.reviewButton = await p.$eval('#shReview', e => e.textContent);
    if (shots) await p.screenshot({ path: `${shots}/${name}-scored.png`, fullPage: true });
    // the main button carries on with a book still to score, then leads to the review
    await p.click('#shReview');
    await p.waitForTimeout(350);
    r.continueOpensUnscored = await p.$eval('#shBook', e => e.classList.contains('on') && e.querySelector('#shSc').classList.contains('unset'));
    for (let i = 0; i < 6; i++) {
      await p.$eval('#shRange', e => e.dispatchEvent(new Event('change', { bubbles: true })));
      await p.waitForTimeout(150);
      const last = (await p.$eval('#shNext', e => e.textContent)) === 'Review scores';
      await p.click('#shNext');
      await p.waitForTimeout(300);
      if (last) break;
    }
    r.reviewRows = await p.$$eval('#shRows .sh-row', e => e.length);
    await p.fill('#displayName', 'Tester ' + name);
    if (shots) await p.screenshot({ path: `${shots}/${name}-review.png` });
    r.clippedAllScored = await p.$$eval('.sh-bk', els => els.flatMap(b => [...b.querySelectorAll('.sh-t,.sh-a')]
      .filter(t => { const g = document.createRange(); g.selectNodeContents(t); const x = g.getBoundingClientRect(), bb = b.getBoundingClientRect();
        return t.scrollWidth > t.clientWidth + 1 || x.left < bb.left || x.right > bb.right + 1 || x.top < bb.top || x.bottom > bb.bottom + 1; })
      .map(t => t.textContent)));
    await p.click('#submitBtn');
    await p.waitForTimeout(600);
    r.sendText = await p.$eval('#toast', e => e.textContent) + ' | ' + await p.$eval('#nameError', e => e.textContent);
    r.sent = /Scores sent|updated/.test(r.sendText);
    await p.keyboard.press('Escape');
    await p.click('.tab-btn[data-tab="results"]');
    await p.waitForSelector('.sealed, .top-card', { timeout: 5000 }).catch(() => {});
    r.sealedText = await p.$$eval('.sealed-n', e => e.map(x => x.textContent));
    r.topCards = await p.$$eval('.top-card', e => e.length);
    // the same visitor sees the same order on the next visit
    const order1 = await p.$$eval('.sh-bk .sh-t', e => e.map(x => x.textContent));
    await p.reload({ waitUntil: 'networkidle' });
    await p.waitForTimeout(300);
    r.sameOrder = JSON.stringify(order1) === JSON.stringify(await p.$$eval('.sh-bk .sh-t', e => e.map(x => x.textContent)));
    if (shots) await p.screenshot({ path: `${shots}/${name}-results.png`, fullPage: true });
    // compare: every book side by side, nothing spilling sideways
    await p.click('.tab-btn[data-tab="vote"]');
    await p.waitForTimeout(200);
    await p.click('#shCompareBtn');
    await p.waitForTimeout(400);
    r.compare = await p.$eval('#shCompare', e => {
      const t = e.querySelector('#bsCmpTable'), l = e.querySelector('#bsCmpList');
      const tableOn = getComputedStyle(t).display !== 'none';
      return { button: document.getElementById('shCompareBtn').textContent, tableOn,
        listOn: getComputedStyle(l).display !== 'none',
        columns: tableOn ? t.querySelectorAll('thead th').length - 1 : l.querySelectorAll('h4:first-of-type ~ .r').length,
        groups: [...l.querySelectorAll('h4')].map(h => h.textContent),
        booksPerGroup: [...l.querySelectorAll('h4')].map(h => { let n = 0, e = h.nextElementSibling; while (e && e.classList.contains('r')) { n++; e = e.nextElementSibling; } return n; }),
        moreHidden: [...l.querySelectorAll('details')].every(d => !d.open),
        spills: e.scrollWidth > e.clientWidth + 1,
        text: e.innerText };
    });
    if (shots) await p.screenshot({ path: `${shots}/${name}-compare.png` });
    report[name] = r;
    await ctx.close();
  }
  await browser.close();
  console.log(JSON.stringify(report));
})().catch(e => { console.error(e); process.exit(1); });
