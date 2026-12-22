# Auto-extracted from Life's backend/main.py (book-vote body).
_BOOK_VOTE_BODY = """
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Libre+Baskerville:wght@400;700&family=Jost:wght@500;600;700&family=Oswald:wght@500;600&display=swap" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='85'%3E%F0%9F%93%9A%3C/text%3E%3C/svg%3E">
<link rel="apple-touch-icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='85'%3E%F0%9F%93%9A%3C/text%3E%3C/svg%3E">
<header class="tc">
  <div class="tc-flowers"></div>
  <h1 class="tc-caps"><span>Tiny Type <span class="nw">Big Book Club</span></span></h1>
<div class="tabs">
  <button class="tab-btn active" data-tab="vote">Vote</button>
  <button class="tab-btn" id="suggestTabBtn" data-tab="suggest">Suggest</button>
  <button class="tab-btn" data-tab="results">Results</button>
  <button class="tab-btn" data-tab="history">History</button>
  <button class="tab-btn tab-admin-btn" data-tab="admin">Admin</button>
</div>
</header>

<style>
  /* Book club warm theme — override dark template vars */
  :root {
    color-scheme: light !important;
    --bg: #f5efe6 !important;
    --panel: #fffbf5 !important;
    --muted: #8b7355 !important;
    --text: #2c1810 !important;
    --accent: #7c3a2e !important;
    --accent-soft: rgba(124, 58, 46, 0.08) !important;
    --border: rgba(139, 100, 60, 0.15) !important;
    --acc: #6e1f19;
  }
  :root {
  /* wood grain, horizontal (shelves, mouldings) and vertical (back panels, stiles) */
  --gh:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='900' height='240'%3E%3Cfilter id='a'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.0028 0.16' numOctaves='4' seed='5'/%3E%3CfeColorMatrix values='0 0 0 0 .07 0 0 0 0 .035 0 0 0 0 .015 2.4 0 0 0 -1.05'/%3E%3C/filter%3E%3Cfilter id='b'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.004 0.07' numOctaves='3' seed='12'/%3E%3CfeColorMatrix values='0 0 0 0 .62 0 0 0 0 .42 0 0 0 0 .26 2 0 0 0 -1.15'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23a)'/%3E%3Crect width='100%25' height='100%25' filter='url(%23b)' opacity='.55'/%3E%3C/svg%3E");
  --gv:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='900'%3E%3Cfilter id='a'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.16 0.0028' numOctaves='4' seed='8'/%3E%3CfeColorMatrix values='0 0 0 0 .07 0 0 0 0 .035 0 0 0 0 .015 2.4 0 0 0 -1.05'/%3E%3C/filter%3E%3Cfilter id='b'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.07 0.004' numOctaves='3' seed='2'/%3E%3CfeColorMatrix values='0 0 0 0 .62 0 0 0 0 .42 0 0 0 0 .26 2 0 0 0 -1.15'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23a)'/%3E%3Crect width='100%25' height='100%25' filter='url(%23b)' opacity='.5'/%3E%3C/svg%3E");
  --noise:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='3'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
  --mottle:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='260'%3E%3Cfilter id='m'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.045' numOctaves='4' seed='21'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23m)'/%3E%3C/svg%3E");
  --paper:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='p'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.6' numOctaves='3' seed='4'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .38 0 0 0 0 .28 0 0 0 -.9 .32'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23p)'/%3E%3C/svg%3E");
  --brass:linear-gradient(90deg,#3b2c14,#7d6235 18%,#b8995c 38%,#e0c992 48%,#a2854d 62%,#6e5528 84%,#3f2f15);
}
  /* Marbled endpaper round the page. A fixed layer rather than a fixed background, which phones ignore. */
  body {
    background: #6b5a44 !important;
    color: var(--text) !important;
  }
  .card {
    background: rgba(255, 251, 245, 0.97) !important;
    border: 1px solid rgba(139, 100, 60, 0.12) !important;
    box-shadow: 0 4px 24px rgba(44, 24, 16, 0.06), 0 1px 3px rgba(44, 24, 16, 0.04) !important;
  }
  .shell { max-width: 920px; }
  body::before { content: ""; position: fixed; inset: 0; z-index: -1; background: #6b5a44 url(/vote/art/marbled.jpg) center top / 560px auto repeat; }
  .shell > .card { margin: 36px auto !important; background: #f1eadb var(--paper) !important; border-radius: 0 !important; box-shadow: 0 0 0 1px rgba(0,0,0,.35), 0 0 0 7px #f1eadb, 0 0 0 8px rgba(120,90,40,.6), 0 18px 40px rgba(0,0,0,.4) !important; }
  @media (max-width: 640px) { .shell > .card { margin: 10px 0 !important; } }

  /* ── Trade-card masthead: engraved oval, printer's flowers, plain tabs ── */
  .card { overflow: hidden !important; padding: 0 !important; background: transparent !important; border: 0 !important; box-shadow: none !important; }
  /* The engravings multiply onto the paper. The page background sits on the root, outside any blend
     group, so the header and shelf carry their own paper for the ink to blend with. */
  .tc, .sh-wrap { background: #f1eadb var(--paper); isolation: isolate; }
  .tc { position: relative; text-align: center; padding: 14px 18px 0; color: #221a14; }
  .tc-flowers { height: 20px; background: url(/vote/art/flowers.png) center/auto 100%; background-repeat: space no-repeat; mix-blend-mode: multiply; }
  .tc-caps { display: flex; align-items: center; justify-content: center; gap: 10px; margin: 8px 0 6px;
    font: 600 15px 'EB Garamond', Georgia, serif; letter-spacing: .32em; text-transform: uppercase; color: var(--acc); -webkit-text-fill-color: currentColor; background: none; }
  .tc-caps .nw { white-space: nowrap; }
  .tc-caps::before, .tc-caps::after { content: ""; width: 34px; height: 5px; border-top: 1px solid currentColor; border-bottom: 1px solid currentColor; opacity: .7; }
  .tc .tabs { justify-content: center; gap: 0; border: 0; margin: 6px 0 0; flex-wrap: nowrap; }
  .tc .tab-btn { flex: none; margin: 0 !important; color: #6f604f; background: none; border: 0; font: 500 17px 'EB Garamond', Georgia, serif;
    font-variant-caps: all-small-caps; letter-spacing: .09em; padding: 10px 10px 8px; }
  .tc .tab-btn:focus { outline: none; }
  .tc .tab-btn:focus-visible { outline: 1px solid var(--acc); outline-offset: -3px; }
  @media (max-width: 380px) { .tc .tab-btn { font-size: 16px; padding: 10px 6px 8px; } }
  .tc .tab-btn.active { color: var(--acc); box-shadow: none; background: none; text-decoration: underline 1px; text-underline-offset: 7px; }
  .tc .tabs { justify-content: safe center; }
  @media (max-width: 640px) { .tc .tab-btn { font-size: 16px; letter-spacing: .05em; padding: 10px 7px 8px; } }
  .tc .tabs > .tab-btn::after { display: none; }

  /* Content area below hero gets its own padding */
  .vote-content-area { padding: 0 20px 32px; }
  @media (min-width: 601px) {
    .vote-content-area { padding: 0 28px 40px; }
    .vm-top { padding: 30px 28px 14px; }
  }

  .chip { background: rgba(139, 100, 60, 0.08) !important; color: var(--muted) !important; border-color: var(--border) !important; }
  .nav a { background: var(--accent-soft) !important; border-color: rgba(124, 58, 46, 0.2) !important; color: var(--text) !important; }

  /* Tabs */
  .tabs { display: flex; gap: 0; margin-top: 0; border-bottom: 1px solid rgba(139, 100, 60, 0.15); }
  .tab-btn {
    padding: 12px 24px; border: none; background: none; color: var(--muted);
    font-size: 14px; font-weight: 600; cursor: pointer; border-bottom: 2px solid transparent;
    margin-bottom: -1px; transition: color .2s, border-color .2s;
    font-family: 'EB Garamond', Georgia, serif;
    letter-spacing: 0.04em;
  }
  .tab-btn:hover { color: #5c4033; }
  .tab-btn.active { color: var(--accent); border-bottom-color: var(--accent); }
  .tab-panel { display: none; }
  .tab-panel.active { display: block; }

  /* Countdown timer */
  .countdown-block {
    display: flex; align-items: center; justify-content: center; gap: 8px;
    margin-top: 24px; margin-bottom: -4px; padding: 12px 18px; border-radius: 10px;
    background: rgba(184,134,11,.07); border: 1px solid rgba(184,134,11,.18);
  }
  .countdown-icon { font-size: 18px; }
  .countdown-text {
    font-size: 14px; color: #7a5c0a; font-weight: 600;
    font-family: 'EB Garamond', Georgia, serif;
  }
  .countdown-block.expired { background: rgba(192,57,43,.06); border-color: rgba(192,57,43,.18); }
  .countdown-block.expired .countdown-text { color: #922b21; }
  .countdown-block.complete { background: rgba(46,125,50,.06); border-color: rgba(46,125,50,.18); }
  .countdown-block.complete .countdown-icon { color: #2e7d32; }
  .countdown-block.complete .countdown-text { color: #2e7d32; }

  /* Name fields */
  .name-block {
    margin-top: 28px; padding: 22px 24px; border-radius: 14px;
    background: var(--panel); border: 1px solid var(--border);
    box-shadow: 0 1px 4px rgba(44, 24, 16, 0.03);
  }
  .name-field label {
    display: block; font-size: 12px; color: var(--muted); margin-bottom: 7px;
    font-family: 'EB Garamond', Georgia, serif;
    text-transform: uppercase; letter-spacing: 0.06em;
  }
  .required-star { color: #c0392b; margin-left: 2px; }
  .name-field input {
    width: 100%; padding: 11px 14px; border-radius: 8px;
    border: 1px solid rgba(139, 100, 60, 0.18); background: #faf8f4;
    color: var(--text); font-size: 15px; outline: none; box-sizing: border-box;
    transition: border-color .2s, box-shadow .2s;
  }
  .name-field input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px rgba(124, 58, 46, 0.06); }
  .name-error {
    display: none; color: #c0392b; font-size: 13px; margin-top: 10px;
    text-align: center; font-family: 'EB Garamond', Georgia, serif; font-style: italic;
  }

  /* Book list */
  .book-list { list-style: none; padding: 0; margin: 20px 0 0; display: flex; flex-direction: column; gap: 10px; }
  .book-item {
    display: flex; align-items: center; gap: 14px; flex-wrap: wrap;
    background: var(--panel); border: 1px solid var(--border);
    border-radius: 14px; padding: 16px 18px 16px 22px;
    transition: border-color .2s, background .2s, box-shadow .2s, transform .15s;
    cursor: default; position: relative; overflow: hidden;
  }
  /* Colored spine — book identity, like a shelf. Set inline per book. */
  .book-spine { position: absolute; left: 0; top: 0; bottom: 0; width: 6px; }
  .book-item:hover { box-shadow: 0 3px 14px rgba(44, 24, 16, 0.06); transform: translateY(-1px); }
  .book-item.rank-1 { border-color: #b8860b; background: rgba(184,134,11,.06); box-shadow: 0 3px 16px rgba(184,134,11,.1); }
  .book-item.rank-2 { border-color: #8b8682; background: rgba(139,134,130,.05); }
  .book-item.rank-3 { border-color: #a0522d; background: rgba(160,82,45,.05); }
  .book-item.rank-4 { border-color: #5b6abf; background: rgba(91,106,191,.05); }
  .book-item.vetoed  { border-color: #c0392b; background: rgba(192,57,43,.04); opacity: .5; }

  /* Book number badge */
  .book-badge {
    min-width: 40px; height: 40px; border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-weight: 300; font-size: 19px;
    background: linear-gradient(145deg, rgba(139, 100, 60, 0.08), rgba(139, 100, 60, 0.03));
    color: #9a7a5a; flex-shrink: 0;
    font-family: 'EB Garamond', Georgia, serif;
    font-style: normal;
    border: 1px solid rgba(139, 100, 60, 0.10);
    transition: all .2s;
  }
  .book-badge.ranked-badge {
    font-style: normal; font-size: 12px; font-weight: 700;
    font-family: 'EB Garamond', Georgia, serif;
    letter-spacing: 0.02em;
    border-color: transparent;
  }
  .book-item.rank-1 .book-badge { background: linear-gradient(145deg, rgba(184,134,11,.18), rgba(184,134,11,.08)); color: #7a5c00; border-color: rgba(184,134,11,.2); }
  .book-item.rank-2 .book-badge { background: linear-gradient(145deg, rgba(139,134,130,.15), rgba(139,134,130,.06)); color: #5c5855; border-color: rgba(139,134,130,.18); }
  .book-item.rank-3 .book-badge { background: linear-gradient(145deg, rgba(160,82,45,.15), rgba(160,82,45,.06)); color: #8b4513; border-color: rgba(160,82,45,.18); }
  .book-item.rank-4 .book-badge { background: linear-gradient(145deg, rgba(91,106,191,.14), rgba(91,106,191,.05)); color: #4a5499; border-color: rgba(91,106,191,.18); }
  .book-item.vetoed .book-badge  { background: linear-gradient(145deg, rgba(192,57,43,.14), rgba(192,57,43,.05)); color: #a32e22; border-color: rgba(192,57,43,.18); font-style: normal; }

  .book-info { flex: 1; min-width: 0; }
  .book-title { font-weight: 600; font-size: 15px; color: var(--text); font-family: 'EB Garamond', Georgia, serif; line-height: 1.35; }
  .book-author { font-size: 13px; color: var(--muted); margin-top: 3px; font-style: italic; }
  .book-desc {
    font-size: 12.5px; color: #6b5744; margin-top: 6px; line-height: 1.55;
    max-height: 0; overflow: hidden; transition: max-height .3s ease;
  }
  .book-desc.open { max-height: 1200px; }
  .book-link {
    display: inline-block; margin-top: 5px; font-size: 11px; color: var(--accent);
    text-decoration: none; font-weight: 600;
  }
  .book-link:hover { text-decoration: underline; }
  .book-pages {
    display: inline-block; margin-top: 5px; font-size: 11px; color: var(--muted);
    font-style: italic; margin-right: 6px;
  }
  .book-info-btn {
    background: none; border: 1px solid rgba(139, 100, 60, 0.15); border-radius: 50%;
    width: 26px; height: 26px; color: var(--muted); font-size: 12px; font-weight: 700;
    cursor: pointer; flex-shrink: 0; display: flex; align-items: center; justify-content: center;
    transition: all .2s; line-height: 1;
    font-family: 'EB Garamond', Georgia, serif;
  }
  .book-info-btn:hover { border-color: var(--accent); color: var(--accent); background: rgba(124, 58, 46, 0.04); }
  .book-actions { display: flex; gap: 6px; flex-shrink: 0; }
  .book-actions button {
    padding: 6px 11px; border-radius: 8px; border: 1px solid var(--border);
    background: transparent; color: var(--muted); font-size: 11px; font-weight: 600;
    cursor: pointer; transition: all .2s;
  }
  .book-actions button:hover { border-color: var(--accent); color: var(--accent); background: rgba(124, 58, 46, 0.04); }
  .book-actions button.active-rank { border-color: var(--accent); color: #fff; background: var(--accent); box-shadow: 0 2px 8px rgba(124, 58, 46, 0.2); }
  .book-actions button.active-veto { border-color: #c0392b; color: #fff; background: #c0392b; box-shadow: 0 2px 8px rgba(192, 57, 43, 0.2); }

  /* Mobile layout */
  @media (max-width: 600px) {
    .vm-top { padding: 24px 16px 10px; }
    .vote-mast .tab-btn { padding: 10px 12px 11px; font-size: 15px; }
    /* Let the tab row scroll horizontally so Admin stays reachable */
    .tabs { overflow-x: auto; -webkit-overflow-scrolling: touch; scrollbar-width: none; }
    .tabs::-webkit-scrollbar { display: none; }
    .tab-btn { padding: 12px 16px; flex-shrink: 0; white-space: nowrap; }
    .tab-admin-btn { margin-left: 0; }
    .name-block { padding: 18px 16px; }
    .book-item { padding: 12px 12px; gap: 8px; flex-wrap: wrap; align-items: flex-start; }
    .book-badge { min-width: 34px; height: 34px; font-size: 16px; }
    .book-badge.ranked-badge { font-size: 11px; }
    .book-info { min-width: 0; flex: 1 1 170px; }
    .book-info-btn { margin-top: 2px; }
    .book-actions { flex: 1 0 100%; gap: 4px; flex-wrap: nowrap; margin-top: 2px; }
    .book-actions button { padding: 5px 7px; font-size: 10px; border-radius: 6px; }
    .top-two { grid-template-columns: 1fr; }
    .top-card .top-book { font-size: 16px; }
    .ballot-table { font-size: 11px; }
    .ballot-table th, .ballot-table td { padding: 4px 4px; }
    .round-row { font-size: 12px; }
    .round-row .round-votes { gap: 6px; }
    .round-vote-segment.third, .round-vote-segment.fourth { display: none; }
    .dl-row { flex-direction: column; }
    .dl-row button { width: 100%; }
    .card-carousel-wrap { min-height: 140px; margin-top: 14px; }
    .carousel-card { padding: 20px 16px; }
    .carousel-card .card-text { font-size: 14px; line-height: 1.55; margin-bottom: 10px; }
    .carousel-card .card-author { font-size: 10px; }
    .carousel-nav button { width: 30px; height: 30px; font-size: 14px; }
    .add-card-wrap { margin-top: 12px; }
    .add-card-form textarea { font-size: 13px; min-height: 56px; padding: 10px 12px; }
    .add-card-prompt { font-size: 12px; }
    .add-card-actions button { padding: 7px 14px; font-size: 12px; }
    .rabbit-gif { width: 44px; height: 40px; }
  }

  /* Ballot summary */
  .vote-summary {
    margin-top: 32px; padding: 24px; border-radius: 14px;
    background: var(--panel); border: 1px solid var(--border);
    box-shadow: 0 1px 4px rgba(44, 24, 16, 0.03);
  }
  .vote-summary h3 {
    margin: 0 0 16px; font-size: 16px; color: var(--accent);
    font-family: 'EB Garamond', Georgia, serif;
    letter-spacing: 0.02em;
  }
  .vote-summary .slot { display: flex; gap: 10px; align-items: center; margin: 8px 0; font-size: 14px; }
  .vote-summary .slot-label {
    color: var(--muted); min-width: 85px;
    font-family: 'EB Garamond', Georgia, serif; font-size: 13px;
  }
  .vote-summary .slot-value { color: var(--text); font-weight: 500; }
  .vote-submit {
    margin-top: 22px; width: 100%; padding: 14px; border-radius: 10px;
    background: var(--accent); color: #faf7f2; font-weight: 700; font-size: 15px;
    border: none; cursor: pointer; transition: all .25s;
    font-family: 'EB Garamond', Georgia, serif; letter-spacing: 0.03em;
    box-shadow: 0 2px 8px rgba(124, 58, 46, 0.15);
  }
  .vote-submit.not-ready { opacity: .35; cursor: default; box-shadow: none; }
  .vote-submit:not(:disabled):hover { opacity: .9; box-shadow: 0 4px 18px rgba(124, 58, 46, 0.25); transform: translateY(-1px); }
  .vote-toast {
    margin-top: 14px; padding: 12px 16px; border-radius: 10px;
    background: rgba(124, 58, 46, 0.06); color: var(--accent);
    font-size: 13px; display: none; text-align: center;
    border: 1px solid rgba(124, 58, 46, 0.1);
  }

  /* Results tab */
  .results-list { list-style: none; padding: 0; margin: 24px 0 0; display: flex; flex-direction: column; gap: 8px; }
  .result-item {
    display: flex; align-items: center; gap: 14px;
    background: var(--panel); border: 1px solid var(--border);
    border-radius: 14px; padding: 16px 20px;
  }
  .result-rank {
    min-width: 30px; height: 30px; border-radius: 50%; display: flex;
    align-items: center; justify-content: center; font-weight: 700; font-size: 13px;
    background: var(--accent-soft); color: var(--accent); flex-shrink: 0;
    font-family: 'EB Garamond', Georgia, serif;
  }
  .result-rank.r1 { background: linear-gradient(145deg, rgba(184,134,11,.18), rgba(184,134,11,.08)); color: #7a5c00; }
  .result-rank.r2 { background: linear-gradient(145deg, rgba(139,134,130,.15), rgba(139,134,130,.06)); color: #5c5855; }
  .result-rank.r3 { background: linear-gradient(145deg, rgba(160,82,45,.15), rgba(160,82,45,.06)); color: #8b4513; }
  .result-book { flex: 1; font-weight: 600; font-size: 15px; font-family: 'EB Garamond', Georgia, serif; }
  .result-score { font-size: 13px; color: var(--muted); }
  .result-bar-wrap { width: 100px; height: 6px; background: var(--border); border-radius: 3px; overflow: hidden; }
  .result-bar { height: 100%; background: var(--accent); border-radius: 3px; transition: width .4s; }
  .results-empty {
    color: var(--muted); font-size: 15px; margin-top: 24px; text-align: center; padding: 40px;
    font-family: 'EB Garamond', Georgia, serif; font-style: italic;
  }
  .results-refresh {
    margin-top: 16px; padding: 8px 18px; border-radius: 8px;
    border: 1px solid var(--border); background: transparent; color: var(--muted);
    font-size: 13px; font-weight: 600; cursor: pointer; transition: all .2s;
  }
  .results-refresh:hover { border-color: var(--accent); color: var(--accent); }
  .results-header { display: flex; align-items: center; justify-content: space-between; margin-top: 28px; gap: 14px; }
  .results-header span { font-size: 13px; color: var(--muted); font-style: italic; min-width: 0; }
  .results-refresh { flex-shrink: 0; }
  .results-section-title {
    font-size: 12px; color: var(--muted); margin: 28px 0 10px;
    text-transform: uppercase; letter-spacing: .08em;
    font-family: 'EB Garamond', Georgia, serif;
  }
  .result-item.winner { border-color: #b8860b; background: rgba(184,134,11,.05); }
  .result-item.winner .result-rank { background: linear-gradient(145deg, rgba(184,134,11,.22), rgba(184,134,11,.1)); color: #7a5c00; }
  .result-item.eliminated { opacity: .5; }
  .result-item.vetoed-item { opacity: .4; border-color: #c0392b; }
  .result-item.vetoed-item .result-rank { background: rgba(192,57,43,.1); color: #c0392b; }
  .round-block {
    margin-top: 14px; padding: 16px 18px; border-radius: 12px;
    background: var(--panel); border: 1px solid var(--border);
  }
  .round-title {
    font-size: 13px; color: var(--accent); font-weight: 600; margin-bottom: 10px;
    font-family: 'EB Garamond', Georgia, serif;
  }
  .round-row { display: flex; align-items: center; gap: 10px; padding: 5px 0; font-size: 13px; }
  .round-row .round-name { flex: 1; color: var(--text); }
  .round-row .round-votes {
    color: var(--muted); min-width: 50px; text-align: right;
    display: flex; justify-content: flex-end; gap: 8px; flex-wrap: wrap;
  }
  .round-vote-segment { white-space: nowrap; }
  .round-vote-segment.first { font-weight: 700; color: var(--text); }
  .round-vote-segment + .round-vote-segment::before { content: " | "; }
  .round-row.elim { color: #c0392b; opacity: .65; text-decoration: line-through; }
  .round-row.win { color: #7a5c00; font-weight: 600; }
  .round-reason { font-size: 12px; color: var(--muted); margin-top: 5px; font-style: italic; line-height: 1.5; }

  /* Top 2 hero */
  .top-two { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 28px; }
  .top-card {
    padding: 24px 20px; border-radius: 14px; text-align: center;
    border: 1px solid var(--border); background: var(--panel);
    transition: transform .2s;
  }
  .top-card:hover { transform: translateY(-2px); }
  .top-card.gold   { border-color: #b8860b; background: rgba(184,134,11,.05); box-shadow: 0 4px 18px rgba(184,134,11,.08); }
  .top-card.silver { border-color: #8b8682; background: rgba(139,134,130,.04); }
  .top-card.bronze { border-color: #a0522d; background: rgba(160,82,45,.04); }
  .top-card .top-label {
    font-size: 10px; text-transform: uppercase; letter-spacing: .12em; margin-bottom: 8px;
    font-family: 'EB Garamond', Georgia, serif;
  }
  .top-card.gold .top-label   { color: #8b6914; }
  .top-card.silver .top-label { color: #6b6560; }
  .top-card.bronze .top-label { color: #7a3e1e; }
  .top-card .top-book { font-size: 20px; font-weight: 600; color: var(--text); font-family: 'EB Garamond', Georgia, serif; line-height: 1.3; }
  .top-card .top-votes { font-size: 13px; color: var(--muted); margin-top: 6px; font-style: italic; }

  /* Download data */
  /* Voting in progress banner */
  .voting-progress-banner {
    display: flex; align-items: center; gap: 10px;
    padding: 12px 18px; border-radius: 10px; margin-bottom: 16px;
    background: rgba(184,134,11,.07); border: 1px solid rgba(184,134,11,.22);
  }
  .voting-progress-dot {
    width: 8px; height: 8px; border-radius: 50%; background: #b8860b; flex-shrink: 0;
    animation: pulse-dot 1.6s ease-in-out infinite;
  }
  @keyframes pulse-dot {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: .4; transform: scale(.75); }
  }
  .voting-progress-text {
    font-size: 13px; color: #7a5c0a;
    font-family: 'EB Garamond', Georgia, serif;
  }
  /* Awaiting votes section */
  .awaiting-block {
    margin-top: 16px; padding: 16px 20px; border-radius: 12px;
    background: rgba(139, 100, 60, 0.04); border: 1px solid rgba(139, 100, 60, 0.12);
  }
  .awaiting-label {
    font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em;
    color: var(--muted); font-family: 'EB Garamond', Georgia, serif;
    margin-bottom: 8px;
  }
  .awaiting-names {
    font-size: 14px; color: #6b5344;
    font-family: 'EB Garamond', Georgia, serif;
    font-style: italic; line-height: 1.7;
  }

  .dl-block {
    margin-top: 32px; padding: 22px 24px; border-radius: 14px;
    background: var(--panel); border: 1px solid var(--border);
  }
  .dl-block h3 {
    margin: 0 0 12px; font-size: 14px; color: var(--accent);
    font-family: 'EB Garamond', Georgia, serif;
  }
  .dl-row { display: flex; gap: 8px; align-items: center; }
  .dl-row input {
    flex: 1; padding: 10px 14px; border-radius: 8px;
    border: 1px solid var(--border); background: #faf8f4;
    color: var(--text); font-size: 14px; outline: none;
    transition: border-color .2s, box-shadow .2s;
  }
  .dl-row input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px rgba(124, 58, 46, 0.06); }
  .dl-row button {
    padding: 10px 18px; border-radius: 8px; border: 1px solid var(--accent);
    background: var(--accent-soft); color: var(--accent);
    font-size: 13px; font-weight: 600; cursor: pointer; white-space: nowrap;
    transition: all .2s;
  }
  .dl-row button:hover { background: var(--accent); color: #fff; }
  .dl-error { font-size: 12px; color: #c0392b; margin-top: 8px; display: none; }
  .ballot-table { width: 100%; border-collapse: collapse; margin-top: 16px; font-size: 13px; display: none; }
  .ballot-table th {
    text-align: left; color: var(--muted); border-bottom: 1px solid rgba(139,100,60,.15);
    padding: 8px 8px; font-weight: 600; font-size: 11px; text-transform: uppercase; letter-spacing: .04em;
  }
  .ballot-table td { padding: 8px 8px; color: var(--text); border-bottom: 1px solid rgba(139,100,60,.06); }
  .ballot-table td.veto-cell { color: #c0392b; }
  .ballot-delete-btn {
    background: none; border: none; cursor: pointer; color: rgba(192,57,43,0.4);
    font-size: 15px; line-height: 1; padding: 2px 4px; border-radius: 4px;
    transition: color .15s, background .15s;
  }
  .ballot-delete-btn:hover { color: #c0392b; background: rgba(192,57,43,0.08); }

  /* Waiting-room card carousel */
  .card-carousel-wrap {
    margin-top: 20px; position: relative; min-height: 180px;
    display: flex; flex-direction: column; align-items: center;
  }
  .card-carousel-cta {
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 13px; color: var(--muted); text-align: center;
    cursor: pointer; padding: 10px 22px; border-radius: 10px;
    border: 1px dashed rgba(139,100,60,.25); background: rgba(139,100,60,.03);
    transition: border-color .2s, background .2s;
  }
  .card-carousel-cta:hover { border-color: var(--accent); background: rgba(124,58,46,.05); }
  .card-stage {
    width: 100%; max-width: 440px; perspective: 800px;
    display: flex; justify-content: center; align-items: flex-start;
    position: relative; margin: 0 auto;
  }
  .carousel-card {
    width: 100%; padding: 28px 24px; border-radius: 14px; text-align: center;
    border: 1px solid var(--border); background: var(--panel);
    box-shadow: 0 4px 20px rgba(80,50,30,.06);
    font-family: 'EB Garamond', Georgia, serif;
    animation: cardFadeIn .45s ease;
    position: relative;
  }
  .card-delete-btn {
    position: absolute; top: 8px; right: 8px;
    background: none; border: none; cursor: pointer;
    font-size: 18px; color: var(--muted); line-height: 1;
    padding: 2px 6px; border-radius: 4px; opacity: 0.4;
    transition: opacity .15s, color .15s;
  }
  .card-delete-btn:hover { opacity: 1; color: #c0392b; }
  .carousel-card .card-text {
    font-size: 16px; line-height: 1.65; color: var(--text);
    font-style: italic; margin-bottom: 12px;
  }
  .carousel-card .card-author {
    font-size: 12px; color: var(--muted); text-transform: uppercase;
    letter-spacing: .08em;
  }
  @keyframes cardFadeIn { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: translateY(0); } }
  .carousel-nav {
    display: flex; gap: 12px; margin-top: 14px; align-items: center; justify-content: center;
    width: 100%;
  }
  .carousel-nav button {
    background: none; border: 1px solid var(--border); border-radius: 50%;
    width: 34px; height: 34px; cursor: pointer; font-size: 16px; color: var(--muted);
    display: flex; align-items: center; justify-content: center;
    transition: border-color .2s, color .2s;
  }
  .carousel-nav button:hover { border-color: var(--accent); color: var(--accent); }
  .carousel-dots {
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 12px; color: var(--muted); letter-spacing: .04em;
    min-width: 40px; text-align: center;
  }
  .rabbit-gif {
    width: 56px; height: 52px; margin: 4px auto 0; display: block;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 72'%3E%3Cellipse cx='22' cy='14' rx='3.5' ry='14' fill='%237c3a2e' transform='rotate(-10,22,14)'/%3E%3Cellipse cx='22' cy='14' rx='1.8' ry='10' fill='%23a0584a' transform='rotate(-10,22,14)'/%3E%3Cellipse cx='36' cy='12' rx='3.2' ry='14.5' fill='%237c3a2e' transform='rotate(6,36,12)'/%3E%3Cellipse cx='36' cy='12' rx='1.6' ry='10.5' fill='%23a0584a' transform='rotate(6,36,12)'/%3E%3Cellipse cx='30' cy='32' rx='13' ry='11.5' fill='%237c3a2e'/%3E%3Ccircle cx='35' cy='30' r='2.2' fill='%23f5ede0'/%3E%3Ccircle cx='35.5' cy='29.8' r='.8' fill='%232c1810'/%3E%3Cellipse cx='40' cy='33' rx='1.5' ry='1' fill='%23a04a3a'/%3E%3Cellipse cx='26' cy='52' rx='17' ry='14' fill='%237c3a2e'/%3E%3Ccircle cx='9' cy='47' r='5' fill='%23f5ede0' opacity='.85'/%3E%3Cellipse cx='36' cy='65' rx='5.5' ry='3.5' fill='%237c3a2e'/%3E%3Cellipse cx='14' cy='65' rx='9' ry='3.5' fill='%237c3a2e' transform='rotate(-10,14,65)'/%3E%3C/svg%3E");
    background-size: contain; background-repeat: no-repeat; background-position: center;
    opacity: 0;
  }
  .rabbit-gif.hopping { animation: rabbitHop 1.2s cubic-bezier(.22,.61,.36,1) forwards; }
  @keyframes rabbitHop {
    0%   { opacity: 0; transform: translateX(-20px) translateY(0) rotate(0deg); }
    8%   { opacity: 1; transform: translateX(-12px) translateY(0) rotate(0deg); }
    18%  { transform: translateX(-2px) translateY(-13px) rotate(-3deg); }
    28%  { transform: translateX(8px) translateY(-1px) rotate(1deg); }
    40%  { transform: translateX(18px) translateY(-14px) rotate(-3deg); }
    52%  { transform: translateX(30px) translateY(-1px) rotate(1deg); }
    64%  { transform: translateX(40px) translateY(-12px) rotate(-2deg); }
    76%  { opacity: 1; transform: translateX(48px) translateY(0) rotate(0deg); }
    90%  { opacity: .3; transform: translateX(55px) translateY(0) rotate(0deg); }
    100% { opacity: 0; transform: translateX(60px) translateY(0) rotate(0deg); }
  }

  /* Add-card form */
  .add-card-wrap {
    margin-top: 18px; width: 100%; max-width: 440px;
    text-align: center;
  }
  .add-card-btn {
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 12px; color: var(--accent); cursor: pointer;
    background: none; border: none; text-decoration: underline;
    text-underline-offset: 3px;
  }
  .add-card-form {
    display: none; margin-top: 12px; text-align: left;
  }
  .add-card-form.open { display: block; }
  .add-card-prompt {
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 13px; color: var(--muted); font-style: italic;
    margin-bottom: 10px; line-height: 1.6;
  }
  .add-card-form textarea {
    width: 100%; min-height: 68px; padding: 12px 14px; border-radius: 10px; box-sizing: border-box;
    border: 1px solid var(--border); background: #faf8f4; color: var(--text);
    font-size: 14px; font-family: 'EB Garamond', Georgia, serif;
    resize: vertical; outline: none; transition: border-color .2s;
  }
  .add-card-form textarea:focus { border-color: var(--accent); }
  .add-card-form .char-count {
    font-size: 11px; color: var(--muted); text-align: right; margin-top: 4px;
  }
  .add-card-actions { display: flex; gap: 8px; margin-top: 10px; justify-content: flex-end; }
  .add-card-actions button {
    padding: 8px 18px; border-radius: 8px; font-size: 13px; cursor: pointer;
    font-family: 'EB Garamond', Georgia, serif; border: 1px solid var(--border);
    transition: all .2s;
  }
  .add-card-cancel { background: transparent; color: var(--muted); }
  .add-card-submit { background: var(--accent-soft); color: var(--accent); border-color: var(--accent) !important; font-weight: 600; }
  .add-card-submit:hover { background: var(--accent); color: #fff; }

  /* Admin tab */
  .tab-admin-btn { margin-left: auto; }
  .admin-book-btn { border-color: rgba(124,58,46,.35) !important; }
  .admin-book-btn.admin-del { color: #c0392b !important; border-color: rgba(192,57,43,.35) !important; }
  .admin-book-btn.admin-approve { color: #2e7d32 !important; border-color: rgba(46,125,50,.4) !important; }
  .admin-book-btn.admin-copy { color: #1565c0 !important; border-color: rgba(21,101,192,.4) !important; }
  .admin-book-btn[disabled] { opacity: .5; cursor: default; }
  .admin-bar {
    display: flex; align-items: center; justify-content: space-between;
    margin-top: 24px; padding: 12px 16px; border-radius: 10px;
    background: rgba(124,58,46,.06); border: 1px solid rgba(124,58,46,.15);
  }
  .admin-bar-label {
    font-family: 'EB Garamond', Georgia, serif; font-size: 13px;
    font-weight: 700; color: var(--accent); letter-spacing: .04em;
  }
  .admin-section {
    margin-top: 22px; padding: 20px; border-radius: 14px;
    background: var(--panel); border: 1px solid var(--border);
  }
  .admin-h3 {
    margin: 0 0 14px; font-size: 15px; color: var(--accent);
    font-family: 'EB Garamond', Georgia, serif; letter-spacing: .02em;
  }
  .admin-toggle-row {
    display: flex; align-items: center; justify-content: space-between;
    padding: 10px 0; border-bottom: 1px solid rgba(139,100,60,.08);
  }
  .admin-toggle-row:last-child { border-bottom: none; }
  .admin-toggle-name { font-weight: 600; font-size: 14px; color: var(--text); }
  .admin-toggle-sub { font-size: 12.5px; margin-top: 2px; font-style: italic; }
  .admin-toggle-sub.open { color: #2e7d32; }
  .admin-toggle-sub.closed { color: #c0392b; }
  .pill-toggle {
    padding: 8px 16px; border-radius: 999px; border: 1px solid var(--accent);
    background: var(--accent-soft); color: var(--accent); font-size: 13px;
    font-weight: 600; cursor: pointer; transition: all .2s; white-space: nowrap;
  }
  .pill-toggle:hover { background: var(--accent); color: #fff; }
  .admin-danger { border-color: rgba(192,57,43,.25); }
  .admin-danger-btns { display: flex; gap: 10px; flex-wrap: wrap; }
  .admin-hist-row {
    display: flex; align-items: center; gap: 10px; padding: 10px 0;
    border-bottom: 1px solid rgba(139,100,60,.08); flex-wrap: wrap;
  }
  .admin-hist-row:last-child { border-bottom: none; }
  .admin-hist-name { flex: 1; min-width: 0; font-size: 14px; color: var(--text); }
  .admin-hist-name span { color: var(--muted); font-size: 12.5px; font-style: italic; }
  .admin-hint { margin: 0 0 10px; font-size: 13px; color: var(--muted); line-height: 1.5; }
  .admin-read-row {
    display: grid; grid-template-columns: 2fr 1.4fr 1.7fr 72px 72px auto; gap: 6px;
    align-items: center; padding: 8px 0; border-bottom: 1px solid rgba(139,100,60,.08);
  }
  .admin-read-row input {
    min-width: 0; padding: 8px 10px; border-radius: 8px; border: 1px solid rgba(139,100,60,.18);
    background: #faf8f4; color: var(--text); font-size: 14px; font-family: inherit; outline: none;
  }
  .admin-read-row input:focus { border-color: var(--accent); }
  .admin-read-btns { display: flex; gap: 4px; }
  .admin-read-btns .admin-book-btn { padding: 6px 9px; }
  .admin-read-actions { display: flex; gap: 10px; flex-wrap: wrap; margin-top: 12px; }
  @media (max-width: 700px) {
    .admin-read-row { grid-template-columns: 1fr 1fr; }
    .admin-read-row .rd-title, .admin-read-row .rd-author, .admin-read-row .rd-when { grid-column: 1 / -1; }
    .admin-read-btns { grid-column: 1 / -1; justify-content: flex-end; }
  }
  .book-form {
    margin-top: 12px; padding: 18px; border-radius: 14px; text-align: left;
    background: var(--panel); border: 1px solid var(--border);
    display: flex; flex-direction: column; gap: 10px;
  }
  .book-form input {
    padding: 10px 14px; border-radius: 8px; border: 1px solid rgba(139,100,60,.18);
    background: #faf8f4; color: var(--text); font-size: 14px; outline: none;
  }
  .book-form input:focus, .sg-textarea:focus, .book-form textarea:focus { border-color: var(--accent); }
  .sg-textarea, .book-form textarea {
    width: 100%; min-height: 64px; padding: 11px 14px; border-radius: 8px; box-sizing: border-box;
    border: 1px solid rgba(139,100,60,.18); background: #faf8f4; color: var(--text);
    font-size: 14px; font-family: inherit; resize: vertical; outline: none;
  }
  .bf-gen-row { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  .bf-gen-btn {
    padding: 7px 14px; border-radius: 8px; border: 1px solid var(--border);
    background: transparent; color: var(--muted); font-size: 12.5px;
    font-weight: 600; cursor: pointer; transition: all .2s;
  }
  .bf-gen-btn:hover:not(:disabled) { border-color: var(--accent); color: var(--accent); }
  .bf-gen-btn:disabled { opacity: .55; cursor: default; }
  .bf-gen-status { font-size: 12.5px; color: var(--muted); font-style: italic; }
  .bf-gen-hint { margin: -2px 0 0; font-size: 12px; color: var(--muted); line-height: 1.5; }
  .reset-note { font-size: 13px; color: var(--muted); line-height: 1.6; margin: 0 0 12px; }
  .reset-btn {
    padding: 10px 18px; border-radius: 8px; border: 1px solid #c0392b;
    background: rgba(192,57,43,.06); color: #c0392b; font-weight: 600;
    font-size: 13px; cursor: pointer; transition: all .2s;
  }
  .reset-btn:hover { background: #c0392b; color: #fff; }

  /* Curation notice (ballot too small / round not open yet) */
  .curation-notice {
    margin-top: 28px; padding: 36px 24px; border-radius: 14px; text-align: center;
    background: var(--panel); border: 1px dashed rgba(139,100,60,.3);
  }
  .curation-title {
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 26px; color: var(--accent); margin-bottom: 8px;
  }
  .curation-notice p { font-size: 14px; color: var(--muted); font-style: italic; margin: 0 0 16px; }

  /* Suggest tab */
  .name-field + .name-field { margin-top: 14px; }
  .suggest-intro {
    font-family: 'EB Garamond', Georgia, serif; font-style: italic;
    font-size: 13px; color: var(--muted); line-height: 1.7; margin: 24px 4px 0;
    text-align: center;
  }

  /* History tab */
  .history-winner {
    font-size: 14px; color: var(--text); margin: 6px 0 10px;
    font-family: 'EB Garamond', Georgia, serif;
  }
  .history-detail { margin-top: 12px; }

  /* Status chips (admin) */
  .chip {
    display: inline-block; font-size: 11px; font-weight: 700; font-style: normal;
    padding: 3px 12px; border-radius: 999px; letter-spacing: .02em;
  }
  .chip.open { color: #3f7a4b; background: rgba(63,122,75,.10); border: 1px solid rgba(63,122,75,.28); }
  .chip.closed { color: #b23a34; background: rgba(178,58,52,.09); border: 1px solid rgba(178,58,52,.28); }

  /* ── Vote tab: books flat, spines out, in their real cover colours ── */
  .sh-wrap { max-width: 640px; margin: 0 auto; padding: 4px 0 8px; }
  .sh-note { margin: 6px 0 0; text-align: center; font: italic 400 15px 'EB Garamond', Georgia, serif; color: #6f604f; }
  .sh-ledge { position: relative; margin: 14px 0 0; }
  .sh-stack { position: relative; display: flex; flex-direction: column; }
  .sh-bk { position: relative; display: flex; align-items: center; gap: 10px; width: auto; height: var(--h); margin: 0; padding: 5px 20px 5px 22px;
    border: 0; text-align: left; cursor: pointer; font: inherit; color: var(--ink); background-color: var(--c); border-radius: 2px 1px 1px 2px;
    box-shadow: 0 0 0 1px rgba(38,20,8,.85), 0 2px 0 rgba(38,20,8,.25); -webkit-tap-highlight-color: transparent; transition: transform .15s; }
  .sh-bk + .sh-bk { margin-top: 1px; }
  /* A spine's size comes from its page count and the bay, never from its lettering:
     pinned height, no intrinsic width, plain box in every browser (Safari included). */
  .sh-bk { -webkit-appearance: none; appearance: none; box-sizing: border-box; min-width: 0; max-width: 100%;
    min-height: var(--h); max-height: var(--h); overflow: hidden; }
  .sh-stack, .sh-niche { min-width: 0; }
  .sh-t, .sh-a { min-width: 0; }
  html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
  @media (max-width: 360px) { .sh-bk { padding: 4px 10px 4px 13px; gap: 5px; } .sh-niche { padding-left: 2px; padding-right: 2px; } .sh-bk .sh-score { min-width: 36px; height: 28px; font-size: 18px; padding: 0 4px; } }
  .sh-bk { margin-left: calc(var(--ol, 0) * .5px); margin-right: calc(var(--or, 0) * .5px); }
  @media (min-width: 640px) { .sh-bk { margin-left: calc(var(--ol, 0) * 1px); margin-right: calc(var(--or, 0) * 1px); } }
  /* drawn like the case: an ink outline, a faint cloth weave, two fine rules at each end, a hatched shadow along the bottom */
  .sh-bk::before { content: ""; position: absolute; inset: 0; pointer-events: none;
    background: repeating-linear-gradient(90deg, rgba(0,0,0,.05) 0 1px, transparent 1px 3px), repeating-linear-gradient(0deg, rgba(255,255,255,.04) 0 1px, transparent 1px 3px); }
  .sh-bk::after { content: ""; position: absolute; inset: 0; pointer-events: none; opacity: .9;
    background: linear-gradient(90deg, transparent 7px, var(--ink2, var(--ink)) 7px 8px, transparent 8px 10px, var(--ink2, var(--ink)) 10px 11px, transparent 11px calc(100% - 11px),
        var(--ink2, var(--ink)) calc(100% - 11px) calc(100% - 10px), transparent calc(100% - 10px) calc(100% - 8px), var(--ink2, var(--ink)) calc(100% - 8px) calc(100% - 7px), transparent calc(100% - 7px)),
      repeating-linear-gradient(0deg, rgba(30,15,5,.28) 0 1px, transparent 1px 3px) bottom / 100% 7px no-repeat; }
  .sh-bk:active { transform: translateX(3px); }
  @keyframes shNudge { 0%, 100% { transform: none; } 45%, 60% { transform: translateX(16px); } }
  .sh-bk.sh-nudge { animation: shNudge 1.1s ease-in-out; z-index: 3; }
  @media (hover: hover) {
    .sh-bk { transition: transform .18s ease, box-shadow .18s ease, filter .18s ease; }
    .sh-bk:hover { z-index: 3; transform: translateX(12px); filter: brightness(1.05);
      box-shadow: 0 1px 0 rgba(0,0,0,.35), -10px 10px 16px -6px rgba(0,0,0,.6); }
  }
  .sh-bk:focus-visible { outline: 2px solid var(--acc); outline-offset: 2px; }
  .sh-tx { position: relative; z-index: 1; flex: 1; min-width: 0; max-height: 100%; overflow: hidden; display: flex; align-items: baseline; justify-content: space-between; gap: 4px 10px; flex-wrap: wrap; }
  .sh-t { min-width: 0; max-width: 100%; color: var(--ink); line-height: 1.04; white-space: nowrap; overflow: hidden; }
  .sh-a { color: var(--ink2, var(--ink)); white-space: nowrap; }
  .sp-serif .sh-t { font: 500 16px 'Libre Baskerville', Georgia, serif; letter-spacing: .06em; text-transform: uppercase; }
  .sp-serif .sh-a { font: 400 10.5px 'Libre Baskerville', Georgia, serif; letter-spacing: .14em; text-transform: uppercase; }
  .sp-spaced .sh-t { font: 600 18px 'Jost', sans-serif; letter-spacing: .16em; text-transform: uppercase; }
  .sp-spaced .sh-a { font: 500 10.5px 'Jost', sans-serif; letter-spacing: .24em; text-transform: uppercase; }
  .sp-condensed .sh-t { font: 600 27px 'Oswald', sans-serif; letter-spacing: .04em; text-transform: uppercase; }
  .sp-condensed .sh-a { font: 500 12px 'Oswald', sans-serif; letter-spacing: .12em; text-transform: uppercase; }
  .sp-bold .sh-t { font: 700 20px 'Jost', sans-serif; letter-spacing: .02em; text-transform: uppercase; }
  .sp-bold .sh-a { font: 700 11px 'Jost', sans-serif; letter-spacing: .06em; text-transform: uppercase; }
  /* Your score: a leather label stamped in gold, only once you have scored the book */
  .sh-score { position: relative; z-index: 2; flex: none; display: flex; align-items: center; justify-content: center; min-width: 46px; height: 32px; padding: 0 6px;
    background: #17130f; border-radius: 2px; font: 700 20px 'EB Garamond', Georgia, serif; font-variant-numeric: lining-nums;
    box-shadow: inset 0 0 0 1px #d9b96a, inset 0 0 0 3px #17130f, inset 0 0 0 4px rgba(217,185,106,.5), 0 1px 2px rgba(0,0,0,.6); }
  .sh-score span { color: #dcbd73; }
  /* The bookcase: an engraved Regency oak case, drawn round the stack as a nine-slice border.
     Its border widths follow the case's own width (cqw), so the drawing keeps its proportions. */
  .sh-ledge { container-type: inline-size; }
  .sh-case { position: relative; border-style: solid; border-color: transparent;
    border-image: url(/vote/art/bookcase.webp?v=7) 515 203 240 316 fill stretch;
    border-width: 25.75cqw 10.15cqw 12cqw 15.8cqw; mix-blend-mode: multiply; }
  /* The case stands on drawn floorboards (hand-coloured like the case), with a soft shadow under it.
     The ledge is its own layer, multiplied onto the paper, so the case's white blends into the boards. */
  .sh-ledge { isolation: isolate; mix-blend-mode: multiply; }
  .sh-case { margin-bottom: 8cqw; }
  .sh-ledge::before { content: ""; position: absolute; z-index: -1; left: -4%; right: -4%; bottom: 0; height: 9.6cqw;
    background: url(/vote/art/floor.webp?v=1) center / 100% 100% no-repeat; pointer-events: none; }
  .sh-ledge::after { content: ""; position: absolute; z-index: -1; left: 3%; right: 3%; bottom: calc(8cqw - .9cqw); height: 2cqw;
    background: radial-gradient(closest-side, rgba(40,20,6,.45), transparent); pointer-events: none; }
  /* The shop sign: a wrought-iron bracket on the left wall, an oval board lettered in gilt; the hint beside it */
  .sh-signrow { container-type: inline-size; display: flex; align-items: center; gap: 4cqw; margin: 8px 0 0; }
  .sh-sign { position: relative; flex: none; width: 64cqw; aspect-ratio: 1600 / 878; pointer-events: none; }
  .sh-sign img { position: absolute; inset: 0; width: 100%; height: 100%; }
  .sh-sign-face { position: absolute; left: 38.5%; top: 47%; width: 43%; height: 38%; display: flex; flex-direction: column;
    align-items: center; justify-content: center; gap: .2em; }
  .sh-sign-face span { font: 600 3.3cqw/1.05 'EB Garamond', Georgia, serif; letter-spacing: .16em; padding-left: .16em; text-transform: uppercase;
    white-space: nowrap; color: #ecd08a; background: linear-gradient(180deg, #fbe9b4 0%, #e2bd62 45%, #b98a35 55%, #f1d68f 100%);
    -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent; filter: drop-shadow(0 1px 0 rgba(30,10,5,.55)); }
  .sh-signrow .sh-note { flex: 1; min-width: 0; margin: 12cqw 0 0; text-align: left; font-size: 15px; line-height: 1.3; }
  .sh-niche { position: relative; padding: 14px 4px 0; }
  .sh-niche .sh-stack { z-index: 1; }
  .sh-foot { margin: 22px 0 0; }
  /* The panel: a bookseller's ticket, framed in the masthead's red double rule, the masthead's ornament top and bottom */
  .sh-foot { position: relative; padding: 46px 22px; text-align: center; border: 1px solid var(--acc); outline: 1px solid var(--acc); outline-offset: -5px;
    background: rgba(255,250,240,.4); }
  .sh-foot::before, .sh-foot::after { content: ""; position: absolute; left: 14px; right: 14px; height: 18px;
    background: url(/vote/art/flowers.png) center/auto 100%; background-repeat: space no-repeat; mix-blend-mode: multiply; opacity: .9; }
  .sh-foot::before { top: 14px; } .sh-foot::after { bottom: 14px; }
  .sh-count { font: 500 13px 'EB Garamond', Georgia, serif; letter-spacing: .2em; text-transform: uppercase; color: var(--acc); }
  .sh-go { display: block; width: 100%; margin: 10px auto 0; padding: 13px; border: 0; border-radius: 0; background: #5e1c17; color: #f0d690;
    font: 500 18px 'EB Garamond', Georgia, serif; letter-spacing: .06em; cursor: pointer; box-shadow: inset 0 0 0 3px #5e1c17, inset 0 0 0 4px rgba(240,214,144,.7); }
  .sh-go[disabled] { background: transparent; color: #8b7c68; box-shadow: inset 0 0 0 1px #cdbf9f; cursor: default; }
  .sh-link { display: inline-block; margin-top: 12px; padding: 6px 4px; border: 0; background: none; color: var(--acc); cursor: pointer;
    font: italic 400 16.5px 'EB Garamond', Georgia, serif; }
  .sh-foot .sh-link { font-style: normal; text-decoration: underline; text-decoration-color: rgba(110,30,25,.45); text-underline-offset: 4px; text-decoration-thickness: 1px; }
  .sh-foot .sh-link::after { content: " \\2192"; }
  .sh-how { margin: 18px 0 0; text-align: left; }
  .sh-how-h { display: flex; align-items: center; gap: 10px; margin-bottom: 8px; font: 500 13px 'EB Garamond', Georgia, serif; letter-spacing: .22em; text-transform: uppercase; color: var(--acc); }
  .sh-how-h::before, .sh-how-h::after { content: ""; flex: 1; height: 2px; border-top: 1px solid var(--acc); border-bottom: 1px solid var(--acc); opacity: .6; }
  .sh-key { list-style: none; margin: 0; padding: 0; font: 400 16.5px/1.75 'EB Garamond', Georgia, serif; color: #33281f; }
  .sh-key li { display: flex; align-items: baseline; }
  .sh-key li i { flex: 1; margin: 0 6px; border-bottom: 1.5px dotted #b8a27a; transform: translateY(-4px); }
  .sh-key li b { min-width: 26px; text-align: right; font-weight: 500; color: var(--acc); }
  .sh-tie { margin: 8px 0 0; text-align: center; font: italic 400 15px/1.4 'EB Garamond', Georgia, serif; color: #6f604f; }

  /* Sheets: one book, the comparison, and your scores before they go */
  .sh-veil { position: fixed; inset: 0; z-index: 40; background: rgba(30,20,12,.45); opacity: 0; pointer-events: none; transition: opacity .2s; }
  .sh-sheet { position: fixed; left: 0; right: 0; bottom: 0; z-index: 41; max-height: 92vh; max-height: 92dvh; overflow: auto; overscroll-behavior: contain; -webkit-overflow-scrolling: touch;
    background: #f4eee2; border-top: 3px double #b9a27a; padding: 16px 20px 24px; color: #221a14;
    transform: translateY(105%); visibility: hidden; transition: transform .25s ease, visibility .25s; box-shadow: 0 -10px 30px rgba(40,25,10,.3); }
  body.sh-open .sh-veil { opacity: 1; pointer-events: auto; }
  .sh-sheet.on { transform: none; visibility: visible; }
  body.sh-open { overflow: hidden; }
  .sh-grab { width: 40px; height: 4px; border-radius: 2px; background: #cdbf9f; margin: -4px auto 12px; }
  .sh-x { position: absolute; top: 8px; right: 10px; width: 40px; height: 40px; border: 0; background: none; font: 400 26px/1 'EB Garamond', serif; color: #6f604f; cursor: pointer; }
  .sh-top { display: grid; grid-template-columns: 118px 1fr; gap: 16px; align-items: start; }
  .sh-cover { width: 118px; min-height: 172px; background: var(--c, #6e1f19); box-shadow: 0 2px 6px rgba(0,0,0,.35); display: flex; align-items: center; justify-content: center; overflow: hidden; }
  .sh-cover img { display: block; width: 100%; height: auto; }
  .sh-jk { padding: 12px; text-align: center; font: 600 17px/1.15 'EB Garamond', Georgia, serif; }
  .sh-about { grid-column: 1 / -1; }
  .sh-h3 { margin: 0; padding-right: 30px; font: 600 25px/1.05 'EB Garamond', Georgia, serif; }
  .sh-sub { font: italic 400 15px/1.3 'EB Garamond', Georgia, serif; color: #5f5244; margin-top: 3px; }
  .sh-facts { font: 400 16px 'EB Garamond', Georgia, serif; color: #6f604f; margin-top: 8px; line-height: 1.5; }
  .sh-len { height: 3px; background: #e2d7c0; margin-top: 6px; max-width: 160px; } .sh-len i { display: block; height: 100%; background: var(--acc); }
  .sh-p { font: 400 16px/1.45 'EB Garamond', Georgia, serif; color: #33281f; margin: 14px 0 0; }
  .sh-p.clamp { display: -webkit-box; -webkit-line-clamp: 7; -webkit-box-orient: vertical; overflow: hidden; }
  .sh-more { margin: 4px 0 0; padding: 4px 0; border: 0; background: none; color: var(--acc); cursor: pointer; font: italic 400 16px 'EB Garamond', Georgia, serif; }
  .sh-k { margin: 18px 0 6px; font: 600 16.5px 'EB Garamond', Georgia, serif; color: var(--acc); }
  .sh-none { font: italic 400 15px 'EB Garamond', Georgia, serif; color: #7b6c58; }
  .sh-why .sh-p { margin: 0; }
  @media (min-width: 900px) { .sh-why { display: grid; grid-template-columns: 1fr 1fr; gap: 0 32px; } }
  .nt { margin: 28px 0 8px; padding-top: 16px; border-top: 1px solid #d8ccb4; text-align: left; }
  .nt-h { margin: 0; font: 600 22px 'EB Garamond', Georgia, serif; color: var(--acc); }
  .nt-sub { margin: 2px 0 0; font: italic 400 16px 'EB Garamond', serif; color: #6f604f; }
  .nt-list { list-style: none; margin: 10px 0 0; padding: 0; }
  .nt-i { padding: 10px 0; border-bottom: 1px solid #e2d7c0; }
  .nt-i p { margin: 0; font: 400 17px/1.4 'EB Garamond', Georgia, serif; color: #221a14; white-space: pre-wrap; }
  .nt-by { margin-top: 2px; font: italic 400 14.5px 'EB Garamond', serif; color: #6f604f; }
  .nt-rm { margin-left: 6px; padding: 2px 4px; border: 0; background: none; color: var(--acc); cursor: pointer; font: italic 400 14.5px 'EB Garamond', serif; text-decoration: underline; }
  .nt-none { padding: 8px 0; font: italic 400 16px 'EB Garamond', serif; color: #8b7c68; }
  .nt-form { margin-top: 14px; display: grid; gap: 8px; }
  .nt-form input, .nt-form textarea { width: 100%; box-sizing: border-box; padding: 9px 10px; border: 1px solid #cdbf9f; border-radius: 0; background: #fbf7ee; font: 400 17px 'EB Garamond', Georgia, serif; color: #221a14; }
  .nt-form textarea { min-height: 80px; resize: vertical; }
  .nt-row { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
  .nt-err { font: 400 15px 'EB Garamond', serif; color: #a0402f; }
  .sh-go.nt-go { width: auto; margin: 0; padding: 10px 22px; }
  .sh-hist { margin-bottom: 24px; }
  /* History spines: --hp is the thickness in a full-size case (640px). A narrower case (a phone) shrinks
     every book by the same share, so a long book never swells to fill half the case; 44px stays the floor
     so the lettering still fits. 0.15625cqw is 1/640 of the case's width. */
  #shRead .sh-bk { --h: max(44px, min(calc(var(--hp, 60) * 1px), calc(var(--hp, 60) * .15625cqw))); }
  /* On a phone the History books are half as thick again (Alexander, 2026-12-22: they lie on their sides,
     so "narrower" means shorter top to bottom). Each keeps its length across the case; a thin book stays
     at 30px, with its lettering and date label set tighter so all of it still shows. */
  @media (max-width: 639px) {
    #shRead .sh-bk { --h: max(30px, min(calc(var(--hp, 60) * 1px), calc(var(--hp, 60) * .078125cqw))); padding-top: 3px; padding-bottom: 3px; }
    #shRead .sh-tx { row-gap: 1px; }
    #shRead .sh-a { line-height: 1.1; }
    #shRead .sh-when { font-size: 8.5px; line-height: 1.1; padding: 1px 3px; }
  }
  /* when we read it: a small paper library label at the end of the spine */
  .sh-when { position: relative; z-index: 2; flex: none; min-width: 66px; padding: 3px 7px; background: #f4ecd9; color: #2a1c10;
    font: 500 11.5px/1.15 'EB Garamond', Georgia, serif; text-align: center; white-space: nowrap;
    box-shadow: 0 0 0 1px rgba(40,22,8,.6), 0 1px 1px rgba(0,0,0,.25); }
  @media (max-width: 420px) { .sh-when { min-width: 0; padding: 2px 4px; font-size: 10px; }
    #shRead .sh-a { letter-spacing: .05em; } }
  .sh-hist .sh-note { margin-bottom: 4px; }
  @media (min-width: 1000px) { .sh-wrap.sh-hist:not([hidden]) { display: block; max-width: 760px; } .sh-wrap.sh-hist .sh-ledge { margin-top: 12px; } }
  .sh-wrap.sh-hist[hidden] { display: none; }
  .sh-sc { margin-top: 18px; padding-top: 12px; border-top: 1px solid #d8ccb4; }
  .sh-val { display: block; text-align: center; height: 36px; font: 600 32px/36px 'EB Garamond', Georgia, serif; color: var(--acc); }
  .sh-vw { display: block; text-align: center; font: italic 400 17px/22px 'EB Garamond', Georgia, serif; color: #5f5244; min-height: 22px; }
  .sh-sc.unset .sh-vw { color: #8b7c68; }
  .sh-sc input[type=range] { -webkit-appearance: none; appearance: none; width: 100%; height: 34px; margin: 0; background: transparent; }
  .sh-sc input[type=range]::-webkit-slider-runnable-track { height: 1px; background: var(--acc); }
  .sh-sc input[type=range]::-moz-range-track { height: 1px; background: var(--acc); }
  .sh-sc input[type=range]::-webkit-slider-thumb { -webkit-appearance: none; width: 24px; height: 24px; margin-top: -11.5px; border-radius: 50%; background: var(--acc); box-shadow: 0 0 0 3px #f4eee2, 0 0 0 4px var(--acc); }
  .sh-sc input[type=range]::-moz-range-thumb { width: 24px; height: 24px; border: 0; border-radius: 50%; background: var(--acc); box-shadow: 0 0 0 3px #f4eee2, 0 0 0 4px var(--acc); }
  .sh-sc.unset input[type=range]::-webkit-slider-thumb { background: #f4eee2; }
  .sh-sc.unset input[type=range]::-moz-range-thumb { background: #f4eee2; }
  .sh-ticks { display: flex; justify-content: space-between; font: 400 15.5px 'EB Garamond', Georgia, serif; color: #8b7c68; font-variant-numeric: tabular-nums; }
  .sh-ticks span { width: 30px; padding: 4px 0; text-align: center; cursor: pointer; }
  .sh-ends { display: flex; justify-content: space-between; font: italic 400 13.5px 'EB Garamond', Georgia, serif; color: #6f604f; margin-top: 2px; }
  .sh-sheet .sh-go { max-width: none; margin-top: 16px; }
  .sh-nav { display: flex; justify-content: space-between; margin-top: 10px; }
  .sh-nav button { border: 0; background: none; padding: 8px 2px; color: #6f604f; font: 400 16.5px 'EB Garamond', Georgia, serif; cursor: pointer; }
  .sh-rows { margin-top: 6px; }
  .sh-row { display: flex; align-items: center; gap: 12px; width: 100%; padding: 11px 0; border: 0; border-top: 1px solid #d8ccb4; background: none; text-align: left; cursor: pointer; color: inherit; }
  .sh-row .tt { flex: 1; min-width: 0; font: 500 17px/1.2 'EB Garamond', Georgia, serif; }
  .sh-row .sh-score { min-width: 44px; height: 30px; font-size: 18px; }
  .sh-row .todo { font: italic 400 14px 'EB Garamond', serif; color: #a0402f; }
  .sh-name { display: block; margin-top: 16px; font: 600 16.5px 'EB Garamond', Georgia, serif; color: #33281f; }
  .sh-name input { display: block; width: 100%; margin-top: 6px; min-height: 46px; padding: 0 2px; border: 0; border-bottom: 1px solid #7a5a3a; border-radius: 0; background: transparent;
    font: 400 22px 'EB Garamond', Georgia, serif; color: #221a14; outline: none; }
  .sh-err { margin-top: 10px; font: 400 14px 'EB Garamond', serif; color: #a0402f; min-height: 0; }
  .sh-ok { margin-top: 10px; font: 400 15px 'EB Garamond', serif; color: #3f5a32; }
  /* Compare all books: one table of every book on a wide screen, one fact at a time on a phone */
  .sh-cmp { display: none; width: 100%; border-collapse: collapse; table-layout: fixed; font: 400 15.5px/1.4 'EB Garamond', Georgia, serif; }
  .sh-cmp th { text-align: left; vertical-align: bottom; padding: 0 12px 10px 0; font: 600 18px/1.1 'EB Garamond', serif; color: #221a14; }
  .sh-cmp th img { display: block; width: 64px; height: 96px; object-fit: cover; margin-bottom: 8px; box-shadow: 0 2px 6px rgba(40,25,10,.3); }
  .sh-cmp th small { display: block; margin-top: 3px; font: italic 400 15px 'EB Garamond', serif; color: #6f604f; }
  .sh-cmp th.lab, .sh-cmp td.lab { width: 118px; }
  .sh-cmp td { padding: 10px 12px 10px 0; border-top: 1px solid #d8ccb4; vertical-align: top; color: #2a2018; }
  .sh-cmp td.lab { font: 600 15.5px 'EB Garamond', serif; color: var(--acc); }
  .sh-cmpl .r { display: grid; grid-template-columns: 34% 1fr; gap: 10px; padding: 8px 0; border-top: 1px solid #d8ccb4; font: 400 16px/1.4 'EB Garamond', Georgia, serif; color: #2a2018; }
  .sh-cmpl .r b { font: 600 16.5px/1.2 'EB Garamond', serif; color: #221a14; }
  .sh-cmpl .r.wide { grid-template-columns: 1fr; gap: 2px; }
  .sh-cmpl h4 { margin: 20px 0 4px; font: 600 17px 'EB Garamond', serif; color: var(--acc); }
  .sh-cmpd { margin-top: 20px; }
  .sh-cmpd summary { cursor: pointer; padding: 6px 0; font: 600 17px 'EB Garamond', serif; color: var(--acc); }
  .sh-bar { display: block; height: 3px; margin-top: 5px; background: #e2d7c0; } .sh-bar i { display: block; height: 100%; background: var(--acc); }
  .sh-none { font-style: italic; color: #8b7c68; }
  @media (min-width: 900px) {
    .sp-condensed .sh-t { font-size: 30px; }
    .sh-sheet { left: 50%; right: auto; bottom: auto; top: 50%; width: 780px; max-width: calc(100vw - 32px); max-height: calc(100vh - 32px); max-height: calc(100dvh - 32px); padding: 26px 34px 28px; border: 3px double #b9a27a;
      transform: translate(-50%, -46%); opacity: 0; transition: opacity .2s, transform .2s, visibility .2s; }
    .sh-sheet.on { transform: translate(-50%, -50%); opacity: 1; }
    .sh-grab { display: none; }
    #shCompare { width: min(1180px, 94vw); }
    .sh-cmp { display: table; }
    .sh-cmpl { display: none; }
    #shBook .sh-top { grid-template-columns: 220px 1fr; grid-template-rows: auto 1fr; gap: 14px 28px; }
    #shBook .sh-cover { grid-row: 1 / span 2; }
    #shBook .sh-cover { width: 220px; min-height: 320px; }
    #shBook .sh-h3 { font-size: 34px; }
    #shBook .sh-sub { font-size: 18px; }
    #shBook .sh-facts { font-size: 14px; }
    #shBook .sh-p { font-size: 19.5px; line-height: 1.5; }
    #shBook .sh-about { grid-column: 2; margin-top: -4px; }
  }
  /* A wide screen: the scene beside the title, the bookcase beside the controls */
  @media (min-width: 1000px) {
    .shell { max-width: 1240px; }
    .shell > .card { margin: 20px auto !important; }
    .tc { padding: 24px 28px 0; }
    /* Title page: caps over a rule, a large title, the tabs under a hairline, all set left */
    .tc-caps { justify-content: flex-start; font-size: 15px; margin-top: 14px; }
    .tc-caps::before { display: none; }
    .tc-caps::after { flex: 1; width: auto; }
    .tc .tabs { justify-content: flex-start; margin-left: -10px; }
    .tc .tab-btn { font-size: 18px; padding: 8px 10px 6px; }
    .sh-wrap { max-width: none; display: grid; grid-template-columns: minmax(0, 1fr) 330px; column-gap: 56px; padding: 0 0 8px; }
    .sh-signrow { grid-column: 1; grid-row: 1; }
    .sh-sign { width: 46cqw; } .sh-sign-face span { font-size: 2.4cqw; }
    .sh-signrow .sh-note { margin-top: 8cqw; font-size: 16.5px; }
    .sh-ledge { grid-column: 1; grid-row: 2; margin: 12px 0 0; }
    .sp-condensed .sh-t { font-size: 32px; }
    /* The side column starts at the case's top moulding (11.25% of the drawing's width below its top)
       and ends at the case's foot, so both columns share a top and a bottom line. */
    .sh-wrap { container-type: inline-size; }
    .sh-foot { grid-column: 2; grid-row: 2; margin: calc(12px + (100cqw - 386px) * .1125) 0 calc((100cqw - 386px) * .08);
      align-self: stretch; display: flex; flex-direction: column; justify-content: center; }
    .sh-foot .sh-link { align-self: center; }
    .sh-go { max-width: none; }
  }
  @media (prefers-reduced-motion: reduce) { .sh-sheet, .sh-veil, .sh-bk { transition: none !important; } }

  /* Score results */
  .sc-table { width: 100%; border-collapse: collapse; margin-top: 6px; font: 400 15px 'EB Garamond', Georgia, serif; }
  .sc-table th { text-align: left; font: 500 14.5px 'EB Garamond', Georgia, serif; color: #6f604f; padding: 6px 4px; }
  .sc-table td { padding: 9px 4px; border-top: 1px solid #d8ccb4; vertical-align: middle; }
  .sc-table .n { width: 26px; font-style: italic; color: var(--acc); }
  .sc-table .tot { width: 48px; text-align: right; font: 600 18px 'EB Garamond', serif; }
  .sc-table tr.win td { font-weight: 600; }
  .sc-spread { display: grid; grid-template-columns: repeat(6, minmax(22px, 1fr)); gap: 2px; margin-top: 5px; max-width: 260px; }
  .sc-spread span { text-align: center; font: 400 14.5px/18px 'EB Garamond', Georgia, serif; color: #221a14; background: #ece4d2; }
  .sc-spread span.z { color: #b3a68f; }
  .sc-spread span b { display: block; font: 400 13px/12px 'EB Garamond', Georgia, serif; color: #6f604f; background: #f4eee2; }
  .sc-why { margin: 8px 0 0; font: italic 400 15px 'EB Garamond', serif; color: #5f5244; }

  .bf-section-title { margin: 14px 0 2px; font-family: 'EB Garamond', Georgia, serif; font-size: 13px; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); }
  .bf-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .bf-pair input { min-width: 0; }
  .bf-label { font-size: 12px; color: var(--muted); margin-top: 4px; }
  .bf-lines { min-height: 84px; font-size: 13px !important; }
  .bf-checks { margin: 4px 0 0; padding-left: 18px; font-size: 13px; line-height: 1.5; color: var(--text); }
  .bf-checks li.miss { color: #a32e22; }
</style>

<div class="vote-content-area">

<!-- Vote tab -->
<div class="tab-panel active" id="tab-vote">
  <div class="curation-notice" id="curationNotice" style="display:none">
    <div class="curation-title">The next round is being curated</div>
    <p>Not enough books on the ballot yet &mdash; voting opens once there are at least five.</p>
    <button class="results-refresh" id="curationSuggestBtn">Suggest a book &#8594;</button>
  </div>
  <div class="curation-notice" id="votingClosedNotice" style="display:none">
    <div class="curation-title">Voting is closed</div>
    <p>The admin has closed voting for now. Check the Results tab to see how it turned out.</p>
  </div>

  <div class="sh-wrap" id="bsShop" style="display:none">
    <div class="sh-signrow">
      <div class="sh-sign" id="shSign"><img src="/vote/art/shop-sign.webp?v=2" alt="" width="1600" height="878"><div class="sh-sign-face"><span>TTBB Club</span><span>Book Shop</span></div></div>
      <p class="sh-note" id="shHint">Tap a book to read about it and score it.</p>
    </div>
    <div class="sh-ledge">
      <div class="sh-case"><div class="sh-niche"><div class="sh-stack" id="shStack"></div></div></div>
    </div>
    <div class="sh-foot">
      <div class="sh-count" id="shCount"></div>
      <button class="sh-go" id="shReview">Review scores</button>
      <button class="sh-link" id="shCompareBtn">Compare all books</button>
      <div class="sh-how">
        <div class="sh-how-h">How the vote works</div>
        <ul class="sh-key"><li>Would love to read<i></i><b>+2</b></li><li>Would like to read<i></i><b>+1</b></li><li>Indifferent<i></i><b>0</b></li><li>Would rather not<i></i><b>&minus;1</b></li></ul>
        <p class="sh-tie">Highest total wins. Ties go to fewer &minus;1s, then&nbsp;more&nbsp;+2s.</p>
      </div>
    </div>
  </div>
  <div class="sh-veil" id="shVeil"></div>
  <div class="sh-sheet" id="shBook" role="dialog" aria-modal="true" aria-label="Book" tabindex="-1"></div>
  <div class="sh-sheet" id="shReadSheet" role="dialog" aria-modal="true" aria-label="A book we read" tabindex="-1"></div>
  <div class="sh-sheet" id="shCompare" role="dialog" aria-modal="true" aria-label="Compare all books" tabindex="-1">
    <button class="sh-x" data-close="1" aria-label="Close">&times;</button><div class="sh-grab"></div>
    <h3 class="sh-h3">Compare all books</h3>
    <table class="sh-cmp" id="bsCmpTable"></table>
    <div class="sh-cmpl" id="bsCmpList"></div>
  </div>
  <div class="sh-sheet" id="shReviewSheet" role="dialog" aria-modal="true" aria-label="Your scores" tabindex="-1">
    <button class="sh-x" data-close="1" aria-label="Close">&times;</button><div class="sh-grab"></div>
    <h3 class="sh-h3">Your scores</h3>
    <div class="sh-rows" id="shRows"></div>
    <label class="sh-name">Your name<input type="text" id="displayName" autocomplete="name"></label>
    <button class="sh-go" id="submitBtn">Submit scores</button>
    <div class="sh-err" id="nameError"></div>
    <div class="sh-ok" id="toast"></div>
  </div>
</div>

<!-- Results tab -->
<div class="tab-panel" id="tab-results">
  <div class="results-header">
    <span id="resultsSubtitle">Loading...</span>
    <button class="results-refresh" id="refreshBtn">Refresh</button>
  </div>
  <div id="topTwo"></div>
  <div id="cardCarousel"></div>
  <ul class="results-list" id="resultsList"></ul>
</div>

<!-- Suggest tab -->
<div class="tab-panel" id="tab-suggest">
  <p class="suggest-intro">Have a book the club should read? Suggest it here &mdash; suggestions appear below and join the ballot once approved.</p>
  <div class="curation-notice" id="suggestClosedNotice" style="display:none">
    <div class="curation-title">Suggestions are closed</div>
    <p>The admin isn&rsquo;t taking new book suggestions right now.</p>
  </div>
  <div class="name-block" id="suggestFormBlock">
    <div class="name-field">
      <label for="sgTitle">Book Title <span class="required-star">*</span></label>
      <input type="text" id="sgTitle" placeholder="e.g. The Overstory">
    </div>
    <div class="name-field">
      <label for="sgAuthor">Author <span class="required-star">*</span></label>
      <input type="text" id="sgAuthor" placeholder="e.g. Richard Powers">
    </div>
    <div class="name-field">
      <label for="sgUrl">Link (optional)</label>
      <input type="text" id="sgUrl" placeholder="Goodreads, publisher...">
    </div>
    <div class="name-field">
      <label for="sgNote">Why this book? (optional)</label>
      <textarea class="sg-textarea" id="sgNote" placeholder="Make your case..."></textarea>
    </div>
    <div class="name-field">
      <label for="sgName">Your name</label>
      <input type="text" id="sgName" autocomplete="name">
    </div>
    <button class="vote-submit" id="sgSubmit" style="margin-top:18px">Suggest Book</button>
    <div class="vote-toast" id="sgToast"></div>
  </div>
  <div class="results-section-title">Awaiting approval</div>
  <ul class="book-list" id="suggestionList"></ul>
  <div class="results-empty" id="suggestionEmpty" style="display:none">No suggestions yet. Be the first!</div>
</div>

<!-- History tab -->
<div class="tab-panel" id="tab-history">
  <div class="sh-wrap sh-hist" id="histShelf" hidden>
    <div class="sh-ledge"><div class="sh-case"><div class="sh-niche"><div class="sh-stack" id="shRead"></div></div></div></div>
  </div>
  <div id="historyList"></div>
  <div class="results-empty" id="historyEmpty" style="display:none">No past votes yet &mdash; history appears once a round is closed.</div>
</div>

<!-- Admin tab -->
<div class="tab-panel" id="tab-admin">
  <!-- Locked: password gate -->
  <div class="name-block" id="adminGate">
    <div class="name-field">
      <label for="adminPw">Admin password</label>
      <input type="password" id="adminPw" placeholder="Enter to unlock controls" autocomplete="current-password">
    </div>
    <button class="vote-submit" id="adminUnlockBtn" style="margin-top:16px">Unlock</button>
    <div class="name-error" id="adminGateError"></div>
  </div>

  <!-- Unlocked: dashboard -->
  <div id="adminDashboard" style="display:none">
    <div class="admin-bar">
      <span class="admin-bar-label">Admin mode</span>
      <button class="results-refresh" id="adminLockBtn">Lock</button>
    </div>

    <div class="admin-section">
      <h3 class="admin-h3">Status</h3>
      <div class="admin-toggle-row">
        <div><div class="admin-toggle-name">Voting</div><div class="admin-toggle-sub" id="votingStateLabel">&mdash;</div></div>
        <button class="pill-toggle" id="votingToggle">Toggle</button>
      </div>
      <div class="admin-toggle-row">
        <div><div class="admin-toggle-name">Suggestions</div><div class="admin-toggle-sub" id="suggestStateLabel">&mdash;</div></div>
        <button class="pill-toggle" id="suggestToggle">Toggle</button>
      </div>
    </div>

    <div class="admin-section">
      <h3 class="admin-h3">Books on the ballot</h3>
      <ul class="book-list" id="adminBookList"></ul>
      <button class="results-refresh" id="addBookBtn" style="margin-top:12px">+ Add book</button>
      <div class="book-form" id="bookForm" style="display:none">
        <input id="bfTitle" placeholder="Title *">
        <input id="bfAuthor" placeholder="Author *">
        <input id="bfPages" type="number" placeholder="Pages">
        <input id="bfUrl" placeholder="Link (Goodreads etc.)">
        <textarea id="bfDesc" placeholder="Short description"></textarea>
        <div class="bf-gen-row">
          <button class="bf-gen-btn" id="bfGenerate">Write it for me</button>
          <span class="bf-gen-status" id="bfGenStatus"></span>
        </div>
        <p class="bf-gen-hint">Fills the description from the title and author, in the same style as the books already on the ballot. Read it before saving &mdash; it can get a detail wrong.</p>
        <div class="bf-section-title">Book details for voters</div>
        <div class="bf-pair">
          <input id="bfYear" type="number" placeholder="Year published">
          <input id="bfKind" placeholder="Kind (Novel, Memoir...)">
        </div>
        <input id="bfCover" placeholder="Cover image link (optional; found automatically)">
        <input id="bfSpine" placeholder="Spine look from the cover: background, title, author colours, type (#2f3a2e #c98d4b #e8dcc0 serif)">
        <label class="bf-label" for="bfPraise">Critics for &mdash; one per line: quote | critic, publication | link</label>
        <textarea id="bfPraise" class="bf-lines" placeholder="Hugely ambitious, unmistakably brilliant. | Janet Maslin, The New York Times | https://..."></textarea>
        <label class="bf-label" for="bfCrit">Critics against &mdash; same format. Start a line with ~ for a summary instead of a quote.</label>
        <textarea id="bfCrit" class="bf-lines" placeholder="The book suffers from hyperactive narrative. | Phyllis Rose, The Chronicle of Higher Education"></textarea>
        <label class="bf-label" for="bfNote">Our take (the club&rsquo;s own note)</label>
        <textarea id="bfNote" placeholder="What reading it is like, and who will enjoy it."></textarea>
        <div class="bf-pair">
          <input id="bfGood" placeholder="Why this book">
          <input id="bfSkip" placeholder="Why not">
        </div>
        <div class="bf-gen-row">
          <button class="bf-gen-btn" id="bfFindReviews">Find reviews for me</button>
          <span class="bf-gen-status" id="bfReviewStatus"></span>
        </div>
        <p class="bf-gen-hint">Searches the web for reviews and fills the empty book detail fields. Each quote is then looked for on its own page, and any that were not found are listed here. Check those before saving.</p>
        <ul class="bf-checks" id="bfChecks" style="display:none"></ul>
        <div class="add-card-actions">
          <button class="add-card-cancel" id="bfCancel">Cancel</button>
          <button class="add-card-submit" id="bfSave">Save Book</button>
        </div>
        <div class="dl-error" id="bfError"></div>
      </div>
    </div>

    <div class="admin-section">
      <h3 class="admin-h3">Pending suggestions</h3>
      <ul class="book-list" id="adminSuggestionList"></ul>
      <div class="results-empty" id="adminSuggestionEmpty" style="display:none">No pending suggestions.</div>
    </div>

    <div class="admin-section">
      <h3 class="admin-h3">Votes cast</h3>
      <table class="ballot-table" id="adminBallotTable" style="display:none">
        <thead><tr><th>Voter</th><th>Ballot</th><th></th></tr></thead>
        <tbody id="adminBallotBody"></tbody>
      </table>
      <div class="results-empty" id="adminBallotEmpty" style="display:none">No votes yet.</div>
    </div>

    <div class="admin-section">
      <h3 class="admin-h3">Books we have read</h3>
      <p class="admin-hint">The bookcase on the History tab, oldest first. Write when the club read each book like &ldquo;June &ndash; August 2026&rdquo; or &ldquo;May 2026&rdquo;. Nothing changes until you press Save.</p>
      <div id="adminReadList"></div>
      <div class="admin-read-actions">
        <button class="results-refresh" id="readAddBtn">+ Add book</button>
        <button class="results-refresh" id="readSaveBtn">Save list</button>
        <span class="bf-gen-status" id="readStatus"></span>
      </div>
      <div class="dl-error" id="readError"></div>
    </div>

    <div class="admin-section">
      <h3 class="admin-h3">History</h3>
      <p class="admin-hint">Copy to ballot puts a past round's books back on the current ballot so you can run the same vote again. The book that won is left off, and anything already on the ballot is skipped.</p>
      <div id="adminHistoryList"></div>
      <div class="results-empty" id="adminHistoryEmpty" style="display:none">No archived rounds.</div>
    </div>

    <div class="admin-section admin-danger">
      <h3 class="admin-h3">End this round</h3>
      <p class="reset-note">Clears all ballots and cards and empties the book list. Pending suggestions are kept. Choose whether to save a snapshot to History first.</p>
      <div class="admin-danger-btns">
        <button class="reset-btn" id="resetArchiveBtn">Archive &amp; Reset</button>
        <button class="reset-btn" id="resetPlainBtn">Reset without archiving</button>
      </div>
      <div class="dl-error" id="resetError"></div>
    </div>
  </div>
</div>

<script>
  // The sign's iron post is bolted to the page's frame line, the "wall" of the shop.
  function _hangSign() {
    var sign = document.getElementById("shSign"), card = document.querySelector(".card");
    if (!sign || !card || !sign.offsetParent) return;
    sign.style.marginLeft = "0px";
    var d = card.getBoundingClientRect().left - sign.getBoundingClientRect().left;
    sign.style.marginLeft = Math.min(0, Math.round(d)) + "px";
  }
  window.addEventListener("resize", _hangSign);
(function(){
  // Books come from the DB (see /vote/books); admins manage them in the Admin tab.
  var BOOKS = [];
  var MIN_BOOKS = 5;  // voting opens once the ballot has five books

  // Muted vintage-cloth spine colors, assigned by book id so a title keeps its
  // color across reloads and the per-visitor shuffle. {spine, badge bg, badge fg}
  var SPINES = [
    { s:"#b5533f", bg:"rgba(181,83,63,.13)",  fg:"#8f3a2a" },
    { s:"#bf8a2e", bg:"rgba(191,138,46,.15)", fg:"#7a5810" },
    { s:"#6f7a4f", bg:"rgba(111,122,79,.16)", fg:"#4c5636" },
    { s:"#2f6f6a", bg:"rgba(47,111,106,.15)", fg:"#215049" },
    { s:"#4a5f8a", bg:"rgba(74,95,138,.15)",  fg:"#3a4a70" },
    { s:"#7a4258", bg:"rgba(122,66,88,.15)",  fg:"#5c2f42" },
  ];
  function spineFor(book) {
    var id = (book && typeof book.id === "number") ? book.id : 0;
    return SPINES[((id % SPINES.length) + SPINES.length) % SPINES.length];
  }

  // Site state (voting/suggestions open) — public, reflected across tabs.
  var SETTINGS = { voting_open: "1", suggestions_open: "1" };

  // Admin — unlocked with the ballot password, remembered per browser.
  var adminUnlocked = false;
  var _adminPw = "";
  try { _adminPw = localStorage.getItem("bc_admin_pw") || ""; } catch(e) {}

  function votingOpen() { return SETTINGS.voting_open === "1"; }
  function suggestionsOpen() { return SETTINGS.suggestions_open === "1"; }

  async function loadSettings() {
    try {
      const resp = await fetch("/vote/settings");
      const data = await resp.json();
      if (data && data.voting_open !== undefined) SETTINGS = data;
    } catch(e) {}
    applyGating();
  }

  // Reflect open/closed state across tabs.
  function applyGating() {
    const sgClosed = !suggestionsOpen();
    // When suggestions are closed the whole Suggest tab disappears.
    const sgBtn = document.getElementById("suggestTabBtn");
    sgBtn.style.display = sgClosed ? "none" : "";
    if (sgClosed && document.getElementById("tab-suggest").classList.contains("active")) {
      document.querySelector('.tab-btn[data-tab="vote"]').click();
    }
    document.getElementById("suggestFormBlock").style.display = sgClosed ? "none" : "";
    // The "suggest a book" shortcut in the curation notice only makes sense when open.
    const curBtn = document.getElementById("curationSuggestBtn");
    if (curBtn) curBtn.style.display = sgClosed ? "none" : "";
    render();  // render() manages the Vote tab's voting-closed / curation notices
  }

  async function loadBooks() {
    try {
      const resp = await fetch("/vote/books");
      const data = await resp.json();
      BOOKS = data.books || [];
      // Each visitor gets their own order, and keeps it on every visit.
      let seed = parseInt(localStorage.getItem("bc_order") || "0", 10);
      if (!seed) { seed = 1 + Math.floor(Math.random() * 2147483646); try { localStorage.setItem("bc_order", String(seed)); } catch(e) {} }
      BOOKS.sort(function(a, b) { return (a.title || "") < (b.title || "") ? -1 : 1; });
      const rnd = function() { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
      for (let i = BOOKS.length - 1; i > 0; i--) {
        const j = Math.floor(rnd() * (i + 1));
        [BOOKS[i], BOOKS[j]] = [BOOKS[j], BOOKS[i]];
      }
    } catch(e) { BOOKS = []; }
    render();
    if (adminUnlocked) renderAdminBooks();
  }


  // --- Tabs ---
  document.querySelectorAll(".tab-btn").forEach(btn => {
    btn.addEventListener("click", function() {
      document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
      document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
      this.classList.add("active");
      document.getElementById("tab-" + this.dataset.tab).classList.add("active");
      if (this.dataset.tab === "results") loadResults();
      if (this.dataset.tab === "suggest") loadSuggestions();
      if (this.dataset.tab === "history") loadHistory();
      if (this.dataset.tab === "admin") openAdminTab();
    });
  });

  // --- Vote tab ---
  // Score voting: tap a book, read about it, give it a whole score from -1 to +2.
  // A book shows your score (a gilt leather label) only once you have scored it.
  // Scores stay in this browser until you send them.
  var SCORE_MIN = -1, SCORE_MAX = 2;
  var SCORE_WORDS = { "-1": "Would rather not", "0": "Indifferent", "1": "Would like to read", "2": "Would love to read" };
  // Fallback cloth for a book whose real-cover spine colours are not set.
  var CLOTH = [
    { bg: "#2f4a3a", ink: "#e9dfc4" }, { bg: "#6e1f22", ink: "#f1e2c8" },
    { bg: "#1f3550", ink: "#e6e0cf" }, { bg: "#b07f33", ink: "#2a1c0f" },
    { bg: "#4a2f4f", ink: "#efe3d0" }, { bg: "#2f5f5a", ink: "#eee4cf" },
    { bg: "#5b3a24", ink: "#f0e2c6" }, { bg: "#7a6a2c", ink: "#1f1a0c" },
  ];
  var SPINE_TYPES = { serif: 1, spaced: 1, condensed: 1, bold: 1 };
  var OFFSETS = [[6, 12], [13, 4], [3, 14], [10, 7], [7, 10], [12, 3]];
  var scores = {};
  try { scores = JSON.parse(localStorage.getItem("bc_scores") || "{}") || {}; } catch(e) { scores = {}; }
  // scores saved under the first -2 to +3 scale no longer fit; those books are scored again
  Object.keys(scores).forEach(function(k) { if (!(scores[k] >= SCORE_MIN && scores[k] <= SCORE_MAX)) delete scores[k]; });
  function saveLocal() { try { localStorage.setItem("bc_scores", JSON.stringify(scores)); } catch(e) {} }
  var cur = { book: 0, fromReview: false };

  function clothFor(book) {
    var id = (book && typeof book.id === "number") ? book.id : 0;
    return CLOTH[((id % CLOTH.length) + CLOTH.length) % CLOTH.length];
  }
  function spineOf(b) {
    var s = b.spine || {};
    if (s.bg && s.ink) return { bg: s.bg, ink: s.ink, ink2: s.ink2 || s.ink, type: SPINE_TYPES[s.type] ? s.type : "serif", short: s.short || "" };
    var c = clothFor(b);
    return { bg: c.bg, ink: c.ink, ink2: c.ink, type: "serif" };
  }
  function getName() { return document.getElementById("displayName").value.trim(); }
  function fmt(n) { return n > 0 ? "+" + n : String(n); }
  function hasScore(b) { return Object.prototype.hasOwnProperty.call(scores, b.title); }
  function scoredCount() { return BOOKS.filter(hasScore).length; }

  // "Hot Seat — Hot City: The Austin Mayor's Story (2026)" -> main, sub, year
  function splitTitle(raw) {
    var t = (raw || "").trim();
    var year = null;
    var m = t.match(/[(](1[5-9][0-9][0-9]|20[0-9][0-9])[)]$/);
    if (m) { year = parseInt(m[1], 10); t = t.slice(0, m.index).trim(); }
    var i = t.indexOf(":");
    var main = i > 0 ? t.slice(0, i).trim() : t;
    var sub = i > 0 ? t.slice(i + 1).trim() : "";
    return { main: main, sub: sub, year: year };
  }
  function info(b) {
    var st = splitTitle(b.title);
    var notices = Array.isArray(b.notices) ? b.notices : [];
    return {
      main: st.main, sub: st.sub, year: b.year || st.year,
      kind: b.kind || "", pages: b.pages || null,
      hours: b.pages ? Math.max(1, Math.round(b.pages / 40)) : null,
      praise: notices.filter(function(n){ return n.side === "for"; }),
      crit: notices.filter(function(n){ return n.side === "against"; }),
      note: b.note || "", goodIf: b.good_if || "", skipIf: b.skip_if || "",
    };
  }
  function coverSrc(b) {
    if (b.cover_url) return b.cover_url;
    return "/vote/cover/img?title=" + encodeURIComponent(spineOf(b).short || b.title || "") + "&author=" + encodeURIComponent(b.author || "") + "&v=2";
  }
  function maxPages() {
    var m = 0;
    BOOKS.forEach(function(b){ if (b.pages && b.pages > m) m = b.pages; });
    return m;
  }

  // Shelf. A book's thickness follows its length.
  function bookHeight(b) { var p = b.pages || 300; return Math.max(44, Math.min(72, Math.round(24 + p * 0.09))); }
  // History bookcase: thickness is proportional to length, with no cap, so a
  // 1,336-page book stands about six times as thick as a 200-page one.
  // This is the thickness in a full-size case (640px and wider); on a narrower screen the CSS
  // (#shRead .sh-bk) shrinks it with the case, so the books keep the proportions they have on a computer.
  // Only a book under 220 pages is held at 44px (the ballot's thinnest), so its lettering still fits.
  var READ_PX_PER_PAGE = 0.2;
  function readBookHeight(b) { var p = parseInt(b.pages, 10) || 300; return Math.max(44, Math.round(p * READ_PX_PER_PAGE)); }
  function scoreLabel(v) { return '<span class="sh-score" aria-hidden="true"><span>' + fmt(v) + '</span></span>'; }
  function drawShelf() {
    var html = BOOKS.map(function(b, i) {
      var sp = spineOf(b), inf = info(b), o = OFFSETS[i % OFFSETS.length], has = hasScore(b);
      var label = inf.main + " by " + (b.author || "") + (b.pages ? ", " + b.pages + " pages" : "")
        + (has ? ", your score " + fmt(scores[b.title]) : ", not scored yet");
      return '<button class="sh-bk sp-' + sp.type + '" data-book="' + i + '" aria-label="' + _escHtml(label) + '"'
        + ' style="--h:' + bookHeight(b) + 'px;--ol:' + o[0] + ';--or:' + o[1] + ';--c:' + sp.bg + ';--ink:' + sp.ink + ';--ink2:' + sp.ink2 + '">'
        + '<span class="sh-tx"><span class="sh-t">' + _escHtml(sp.short || inf.main) + '</span><span class="sh-a">' + _escHtml(b.author || "") + '</span></span>'
        + (has ? scoreLabel(scores[b.title]) : '') + '</button>';
    }).join("");
    document.getElementById("shStack").innerHTML = html;
    fitSpines();
    var n = scoredCount();
    document.getElementById("shHint").hidden = n > 0;
    document.getElementById("shCount").textContent = n + " of " + BOOKS.length + " scored";
    // one clear first step: start, carry on, then review once every book has a score
    document.getElementById("shReview").textContent = n === 0 ? "Start voting" : n < BOOKS.length ? "Continue voting" : "Review scores";
    document.getElementById("shCompareBtn").style.display = BOOKS.length >= 2 ? "" : "none";
  }
  // Titles wrap between words; a word too long for its spine gets smaller type,
  // never a break in the middle and never cut off.
  // A spine's thickness comes from the page count, never from its lettering:
  // the title stays on one line and the type shrinks until it fits the spine.
  // Fit is judged by where the letters actually sit (their text boxes) against the spine's inner edges,
  // never by an element's scrollWidth, which iOS Safari reports differently.
  function _textBox(el) { var r = document.createRange(); r.selectNodeContents(el); return r.getBoundingClientRect(); }
  function fitSpines(sel) {
    document.querySelectorAll(sel || "#shStack .sh-bk").forEach(function(bk) {
      if (!bk.getClientRects().length) return;  // hidden now: fitted when it is shown (ResizeObserver below)
      var t = bk.querySelector(".sh-t"), a = bk.querySelector(".sh-a"), sc = bk.querySelector(".sh-score");
      t.style.fontSize = a.style.fontSize = ""; t.style.whiteSpace = a.style.whiteSpace = "";
      bk.style.height = bk.style.minHeight = bk.style.maxHeight = ""; delete bk.dataset.grown;
      var ft = parseFloat(getComputedStyle(t).fontSize), fa = parseFloat(getComputedStyle(a).fontSize);
      function set() { t.style.fontSize = ft + "px"; a.style.fontSize = fa + "px"; }
      function fits() {
        var b = bk.getBoundingClientRect(), cs = getComputedStyle(bk);
        var L = b.left + Math.max(14, parseFloat(cs.paddingLeft)) - 1, R = (sc ? sc.getBoundingClientRect().left : b.right - Math.max(15, parseFloat(cs.paddingRight))) + 1;
        // .sh-tx is what clips the lettering (the spine less its padding), so judge top and bottom by it
        var x = bk.querySelector(".sh-tx").getBoundingClientRect(), T = Math.max(b.top + 2, x.top) - 0.5, B = Math.min(b.bottom - 2, x.bottom) + 0.5;
        // and left and right too: the date label on a History spine takes room the lettering cannot use
        L = Math.max(L, x.left - 0.5); R = Math.min(R, x.right + 0.5);
        return [t, a].every(function(el) { var r = _textBox(el); return r.width === 0 || (el.scrollWidth <= el.clientWidth + 1 && r.left >= L && r.right <= R && r.top >= T && r.bottom <= B); });
      }
      var f0 = ft, a0 = fa;
      // the largest title that fits, shrinking the author first at each size;
      // one line if the title reads at 13px or more, otherwise two lines
      function tryDown(minT, minA) {
        for (ft = f0; ft >= minT; ft -= 1) {
          for (fa = a0; fa >= Math.min(minA, a0); fa -= 0.5) { set(); if (fits()) return true; }
        }
        return false;
      }
      // Last resort, when even 9px type will not fit: the spine grows just enough to show all its lettering.
      // Lettering is never cut off (Alexander, 2026-12-22).
      function grow() {
        var tx = bk.querySelector(".sh-tx"), cs = getComputedStyle(bk);
        tx.style.maxHeight = "none";
        var need = Math.ceil(Math.max(tx.scrollHeight, tx.getBoundingClientRect().height) + parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom) + 6);
        tx.style.maxHeight = "";
        if (need > bk.getBoundingClientRect().height) { bk.style.height = bk.style.minHeight = bk.style.maxHeight = need + "px"; bk.dataset.grown = "1"; }
      }
      // a long author name may take a second line too, rather than run under the date label
      if (!tryDown(13, 9.5)) { t.style.whiteSpace = "normal"; if (!tryDown(9, 9)) { a.style.whiteSpace = "normal"; if (!tryDown(9, 9)) { ft = 9; fa = 9; set(); grow(); } } }
    });
  }
  function _refit() { if (BOOKS.length) fitSpines(); if (typeof READ !== "undefined" && READ.length) fitSpines("#shRead .sh-bk"); }
  if (document.fonts && document.fonts.addEventListener) document.fonts.addEventListener("loadingdone", _refit);
  window.addEventListener("load", _refit);
  if (window.ResizeObserver) {
    var _ro = new ResizeObserver(function() { _refit(); });
    ["shStack", "shRead"].forEach(function(id) { var el = document.getElementById(id); if (el) _ro.observe(el); });
  }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(_refit);
  // A spine's type is fitted by measuring it, so fit again once every spine face has loaded.
  // Browsers fetch a face only when it is first shown (History is hidden at first), and the
  // stand-in font is a different size, so a fit made before then can cut the author off.
  if (document.fonts && document.fonts.load) {
    Promise.all(["500 16px 'Libre Baskerville'", "400 10px 'Libre Baskerville'", "600 18px Jost", "500 10px Jost", "700 20px Jost",
      "600 27px Oswald", "500 12px Oswald", "500 11px 'EB Garamond'"].map(function(f) { return document.fonts.load(f).catch(function() {}); }))
      .then(_refit);
  }
  if (window.matchMedia && matchMedia("(hover: hover)").matches) document.getElementById("shHint").textContent = "Click a book to read about it and score it.";
  // On a first visit the top book slides out a little and back, once, to show the books move.
  setTimeout(function() {
    var first = document.querySelector("#shStack .sh-bk");
    var seen = false; try { seen = localStorage.getItem("bc_nudged") === "1"; } catch(e) {}
    if (!first || seen || scoredCount() > 0) return;
    if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    first.classList.add("sh-nudge");
    first.addEventListener("animationend", function() { first.classList.remove("sh-nudge"); }, { once: true });
    try { localStorage.setItem("bc_nudged", "1"); } catch(e) {}
  }, 1100);
  window.addEventListener("resize", function() { if (BOOKS.length) fitSpines(); if (READ.length) fitSpines("#shRead .sh-bk"); });
  document.getElementById("shStack").addEventListener("click", function(e) {
    var btn = e.target.closest(".sh-bk");
    if (!btn) return;
    cur.fromReview = false;
    openBook(parseInt(btn.dataset.book, 10));
  });

  // Sheets live on the page body, so a fixed sheet is placed against the screen
  // and never against a card further down the page (which cut its top off).
  ["shVeil", "shBook", "shCompare", "shReviewSheet", "shReadSheet"].forEach(function(id) {
    var el = document.getElementById(id);
    if (el) document.body.appendChild(el);
  });
  var openSheetEl = null, lastFocus = null;
  function openSheet(id) {
    var el = document.getElementById(id);
    if (openSheetEl && openSheetEl !== el) openSheetEl.classList.remove("on");
    else lastFocus = document.activeElement;
    el.classList.add("on");
    document.body.classList.add("sh-open");
    openSheetEl = el;
    el.scrollTop = 0;
    try { el.focus({ preventScroll: true }); } catch(e) {}
  }
  function closeSheet() {
    if (!openSheetEl) return;
    openSheetEl.classList.remove("on");
    document.body.classList.remove("sh-open");
    openSheetEl = null;
    if (lastFocus && lastFocus.focus) { try { lastFocus.focus({ preventScroll: true }); } catch(e) {} }
  }
  document.getElementById("shVeil").addEventListener("click", closeSheet);
  document.addEventListener("keydown", function(e) { if (e.key === "Escape") closeSheet(); });
  document.addEventListener("click", function(e) { if (e.target.closest("[data-close]")) closeSheet(); });

  // One book
  function openBook(i) {
    if (!BOOKS[i]) return;
    cur.book = i;
    drawBookSheet();
    openSheet("shBook");
  }
  function sentence(t) { t = String(t || "").trim(); return t && !/[.!?]$/.test(t) ? t + "." : t; }

  // The next book still to score after book i, or -1 when every book has a score.
  function nextUnscored(i) {
    for (var k = 1; k < BOOKS.length; k++) {
      var j = (i + k) % BOOKS.length;
      if (!hasScore(BOOKS[j])) return j;
    }
    return -1;
  }
  function nextLabel(b) {
    if (cur.fromReview) return "Back to your scores";
    var n = nextUnscored(cur.book);
    return n < 0 ? "Review scores" : "Next book \u203a";
  }
  function drawBookSheet() {
    var b = BOOKS[cur.book], inf = info(b), sp = spineOf(b), max = maxPages();
    var has = hasScore(b), v = has ? scores[b.title] : 0;
    var facts = [inf.kind, inf.year, inf.pages ? inf.pages + " pages, about " + inf.hours + " hours" : ""].filter(Boolean).join(" · ");
    var ticks = [];
    for (var t = SCORE_MIN; t <= SCORE_MAX; t++) ticks.push('<span data-v="' + t + '">' + fmt(t) + '</span>');
    var html = '<button class="sh-x" data-close="1" aria-label="Close">&times;</button><div class="sh-grab"></div>'
      + '<div class="sh-top"><div class="sh-cover" style="--c:' + sp.bg + '"><img alt="Cover of ' + _escHtml(inf.main) + '" src="' + _escHtml(coverSrc(b)) + '"></div>'
      + '<div><h3 class="sh-h3">' + _escHtml(inf.main) + '</h3>'
      + (inf.sub ? '<div class="sh-sub">' + _escHtml(inf.sub) + '</div>' : '')
      + '<div class="sh-sub">' + _escHtml(b.author || "") + '</div>'
      + (facts ? '<div class="sh-facts">' + _escHtml(facts) + '</div>' : '')
      + (inf.pages && max ? '<div class="sh-len" title="Length next to the longest book on the ballot"><i style="width:' + Math.round(100 * inf.pages / max) + '%"></i></div>' : '')
      + '</div>'
      + '<div class="sh-about"><p class="sh-p clamp" id="shAbout">' + _escHtml(b.desc || "No description yet.") + '</p>'
      + '<button class="sh-more" id="shAboutMore" hidden>Read more</button></div></div>'
      + '<div class="sh-sc' + (has ? '' : ' unset') + '" id="shSc">'
      + '<span class="sh-val" id="shVal">' + (has ? fmt(v) : '') + '</span>'
      + '<span class="sh-vw" id="shVw">' + (has ? SCORE_WORDS[v] : 'Slide or tap a number') + '</span>'
      + '<input type="range" id="shRange" min="' + SCORE_MIN + '" max="' + SCORE_MAX + '" step="1" value="' + v + '" aria-label="Your score for ' + _escHtml(inf.main) + '">'
      + '<div class="sh-ticks">' + ticks.join("") + '</div>'
      + '<div class="sh-ends"><span>' + SCORE_WORDS[SCORE_MIN] + '</span><span>' + SCORE_WORDS[SCORE_MAX] + '</span></div>'
      + '<button class="sh-go" id="shNext">' + nextLabel(b) + '</button></div>'
      + ((inf.goodIf || inf.skipIf)
        ? '<div class="sh-why">'
          + (inf.goodIf ? '<div><div class="sh-k">Why this book</div><p class="sh-p">' + _escHtml(sentence(inf.goodIf)) + '</p></div>' : '')
          + (inf.skipIf ? '<div><div class="sh-k">Why not</div><p class="sh-p">' + _escHtml(sentence(inf.skipIf)) + '</p></div>' : '')
          + '</div>'
        : '')
      + (inf.note ? '<p class="sh-p">' + _escHtml(inf.note) + '</p>' : '')
      + (b.url ? '<a class="sh-link" href="' + _escHtml(b.url) + '" target="_blank" rel="noreferrer">More about it &rsaquo;</a>' : '')
      + (BOOKS.length > 1 ? '<div class="sh-nav"><button id="shPrev">&lsaquo; Previous book</button></div>' : '');
    var sheet = document.getElementById("shBook");
    sheet.innerHTML = html;
    var img = sheet.querySelector(".sh-cover img");
    function noCover() { var box = img.parentNode; if (!box) return; img.remove();
      box.innerHTML = '<span class="sh-jk" style="color:' + sp.ink + '">' + _escHtml(sp.short || inf.main) + '</span>'; }
    img.addEventListener("load", function() { if (img.naturalWidth <= 20) noCover(); });
    img.addEventListener("error", noCover);
    var about = document.getElementById("shAbout"), more = document.getElementById("shAboutMore");
    if (about.scrollHeight > about.clientHeight + 2) more.hidden = false;
    more.addEventListener("click", function() { about.classList.remove("clamp"); more.hidden = true; });
    var range = document.getElementById("shRange");
    // Setting the slider is the vote: it is kept the moment you let go.
    function keep() {
      scores[b.title] = parseInt(range.value, 10);
      saveLocal();
      document.getElementById("shVal").textContent = fmt(scores[b.title]);
      document.getElementById("shVw").textContent = SCORE_WORDS[scores[b.title]];
      document.getElementById("shSc").classList.remove("unset");
      document.getElementById("shNext").textContent = nextLabel(b);
      drawShelf();
    }
    range.addEventListener("input", function() {
      document.getElementById("shVal").textContent = fmt(parseInt(range.value, 10));
      document.getElementById("shVw").textContent = SCORE_WORDS[parseInt(range.value, 10)];
      document.getElementById("shSc").classList.remove("unset");
    });
    range.addEventListener("change", keep);
    range.addEventListener("pointerup", keep);
    range.addEventListener("keyup", keep);
    sheet.querySelectorAll(".sh-ticks span").forEach(function(sp) {
      sp.addEventListener("click", function() { range.value = sp.dataset.v; keep(); });
    });
    document.getElementById("shNext").addEventListener("click", function() {
      if (cur.fromReview) { drawReview(); openSheet("shReviewSheet"); return; }
      var n = nextUnscored(cur.book);
      if (n < 0) { drawReview(); openSheet("shReviewSheet"); return; }
      cur.book = n; drawBookSheet(); sheet.scrollTop = 0;
    });
    var prev = document.getElementById("shPrev");
    if (prev) prev.addEventListener("click", function() { cur.book = (cur.book - 1 + BOOKS.length) % BOOKS.length; drawBookSheet(); sheet.scrollTop = 0; });
  }

  // Compare all books
  function drawCompare() {
    function none(t) { return '<span class="sh-none">' + t + '</span>'; }
    var all = BOOKS.map(function(b) { return { b: b, i: info(b) }; });
    var max = maxPages();
    var rows = [
      ["Length", function(x) { return x.i.pages ? x.i.pages + " pages, about " + x.i.hours + " hours"
        + (max ? '<span class="sh-bar"><i style="width:' + Math.round(100 * x.i.pages / max) + '%"></i></span>' : '') : none("Not known"); }],
      ["Genre", function(x) { return x.i.kind ? _escHtml(x.i.kind) : none("Not known"); }],
      ["Published", function(x) { return x.i.year ? String(x.i.year) : none("Not known"); }],
      ["Awards", function(x) { return x.b.prizes ? _escHtml(x.b.prizes).split("; ").join("<br>") : none("None"); }],
      ["Why this book", function(x) { return x.i.goodIf ? _escHtml(sentence(x.i.goodIf)) : none("Not written yet"); }, true],
      ["Why not", function(x) { return x.i.skipIf ? _escHtml(sentence(x.i.skipIf)) : none("Not written yet"); }, true],
      ["Your score", function(x) { return hasScore(x.b) ? fmt(scores[x.b.title]) + ' <span class="sh-none">' + SCORE_WORDS[scores[x.b.title]] + '</span>' : none("Not scored yet"); }],
      ["What it is about", function(x) { return x.b.desc ? _escHtml(x.b.desc) : none("No description yet"); }, true],
    ];
    function name(x) { return _escHtml(spineOf(x.b).short || x.i.main); }
    document.getElementById("bsCmpTable").innerHTML =
      '<thead><tr><th class="lab"></th>' + all.map(function(x) {
        return '<th><img src="' + _escHtml(coverSrc(x.b)) + '" alt="" loading="lazy" onerror="this.remove()">' + name(x)
          + '<small>' + _escHtml(x.b.author || "") + '</small></th>';
      }).join("") + '</tr></thead><tbody>'
      + rows.map(function(r) {
        return '<tr><td class="lab">' + r[0] + '</td>' + all.map(function(x) { return '<td>' + r[1](x) + '</td>'; }).join("") + '</tr>';
      }).join("") + '</tbody>';
    // On a phone: grouped by what is being compared, every book in each group;
    // the long descriptions fold away at the end
    function group(r) {
      return all.map(function(x) {
        return '<div class="r' + (r[2] ? ' wide' : '') + '"><b>' + name(x) + '</b><div>' + r[1](x) + '</div></div>';
      }).join("");
    }
    document.getElementById("bsCmpList").innerHTML = rows.map(function(r) {
      if (r[0] === "What it is about") return '<details class="sh-cmpd"><summary>' + r[0] + '</summary>' + group(r) + '</details>';
      return '<h4>' + r[0] + '</h4>' + group(r);
    }).join("");
  }
  document.getElementById("shCompareBtn").addEventListener("click", function() { drawCompare(); openSheet("shCompare"); });

  // Review your scores, then send them
  function drawReview() {
    document.getElementById("shRows").innerHTML = BOOKS.map(function(b, i) {
      return '<button class="sh-row" data-book="' + i + '"><span class="tt">' + _escHtml(info(b).main) + '</span>'
        + (hasScore(b) ? scoreLabel(scores[b.title]) : '<span class="todo">Not scored yet</span>') + '</button>';
    }).join("");
    var nameEl = document.getElementById("displayName");
    if (!nameEl.value) { try { nameEl.value = localStorage.getItem("bc_name") || ""; } catch(e) {} }
    document.getElementById("nameError").textContent = "";
  }
  document.getElementById("shRows").addEventListener("click", function(e) {
    var row = e.target.closest(".sh-row");
    if (!row) return;
    cur.fromReview = true;
    cur.book = parseInt(row.dataset.book, 10);
    drawBookSheet();
    openSheet("shBook");
  });
  document.getElementById("shReview").addEventListener("click", function() {
    var first = -1;
    for (var k = 0; k < BOOKS.length; k++) { if (!hasScore(BOOKS[k])) { first = k; break; } }
    if (first >= 0) { cur.fromReview = false; openBook(first); return; }
    drawReview(); openSheet("shReviewSheet");
  });

  function getMissingMessage() {
    var missing = BOOKS.filter(function(b) { return !hasScore(b); }).map(function(b) { return info(b).main; });
    if (missing.length) return "Score every book first. Still to score: " + missing.join(", ") + ".";
    if (!getName()) return "Add your name before you send your scores.";
    return "";
  }

  function render() {
    const tooFew = BOOKS.length < MIN_BOOKS;
    const closed = !votingOpen();
    const shop = !tooFew && !closed;
    document.getElementById("votingClosedNotice").style.display = closed ? "" : "none";
    document.getElementById("curationNotice").style.display = (tooFew && !closed) ? "" : "none";
    document.getElementById("bsShop").style.display = shop ? "" : "none";
    _hangSign();
    if (!shop) { closeSheet(); return; }
    drawShelf();
    preloadCovers();
  }
  // Fetch every cover once the shelf is up, so a book opens with its cover ready.
  var coversLoaded = false;
  function preloadCovers() {
    if (coversLoaded) return;
    coversLoaded = true;
    BOOKS.forEach(function(b) { var im = new Image(); im.src = coverSrc(b); });
  }

  document.getElementById("submitBtn").addEventListener("click", async function() {
    const name = getName();
    const errEl = document.getElementById("nameError");
    const toast = document.getElementById("toast");
    const msg = getMissingMessage();
    toast.textContent = "";
    if (msg) { errEl.textContent = msg; return; }
    errEl.textContent = "";
    const btn = this;
    btn.disabled = true;
    btn.textContent = "Sending...";
    const payload = {};
    BOOKS.forEach(function(b) { payload[b.title] = scores[b.title]; });
    try {
      const resp = await fetch("/vote/submit", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ display_name: name, scores: payload }),
      });
      const data = await resp.json();
      if (resp.ok && data.success) {
        try { localStorage.setItem("bc_name", name); } catch(e) {}
        toast.textContent = data.updated
          ? "Your scores are updated, " + name + "."
          : "Scores sent. Thanks, " + name + ". The Results tab shows how it is going.";
        btn.textContent = "Send again";
      } else {
        errEl.textContent = data.detail || "Something went wrong. Please try again.";
        btn.textContent = "Submit scores";
      }
    } catch(e) {
      errEl.textContent = "No connection. Please try again.";
      btn.textContent = "Submit scores";
    }
    btn.disabled = false;
  });

  // --- Score results (score voting, from December 2026) ---
  function scoreTableHtml(books, showSpread) {
    // the spread shows the scale the round was cast on
    var keys = (books[0] && books[0].spread) ? Object.keys(books[0].spread).sort(function(a, b) { return a - b; }) : ["-1", "0", "1", "2"];
    return '<table class="sc-table"><thead><tr><th></th><th>Book</th><th style="text-align:right">Total</th></tr></thead><tbody>'
      + books.map(function(r, i) {
        var spread = showSpread
          ? '<div class="sc-spread" aria-label="How many people gave each score">' + keys.map(function(k) {
              var n = (r.spread && r.spread[k]) || 0;
              return '<span class="' + (n ? '' : 'z') + '"><b>' + fmt(parseInt(k, 10)) + '</b>' + n + '</span>';
            }).join("") + '</div>'
          : '';
        return '<tr class="' + (i === 0 ? 'win' : '') + '"><td class="n">' + (i + 1) + '</td><td>' + _escHtml(r.title) + spread
          + '</td><td class="tot">' + fmt(r.total) + '</td></tr>';
      }).join("") + '</tbody></table>';
  }
  function tiebreakNote(res) {
    var books = res.books || [];
    if (res.tied_winners && res.tied_winners.length) {
      return res.tied_winners.map(_escHtml).join(" and ") + " are level on total, on -1s and on +2s. The club decides between them.";
    }
    if (!books.length) return "";
    if (res.tiebreak === "fewest_lows") return "Tied on total. " + _escHtml(books[0].title) + " goes first with fewer -1s.";
    if (res.tiebreak === "most_highs") return "Tied on total and on -1s. " + _escHtml(books[0].title) + " goes first with more +2s.";
    return "";
  }
  async function renderScoreResults(data) {
    const list = document.getElementById("resultsList");
    const subtitle = document.getElementById("resultsSubtitle");
    const topTwo = document.getElementById("topTwo");
    const books = data.books || [];
    if (!data.total_ballots) {
      const ev = data.expected_voters || [];
      subtitle.textContent = "";
      topTwo.innerHTML = '<div class="sealed"><div class="sealed-n">No votes yet</div>'
        + (ev.length ? '<div class="awaiting-block"><div class="awaiting-label">Awaiting votes from</div><div class="awaiting-names">' + ev.map(_escHtml).join(", ") + '</div></div>' : '')
        + '</div>';
      list.innerHTML = "";
      await initCarousel(true);
      return;
    }
    subtitle.textContent = "";
    if (data.sealed) {
      const ev = data.expected_voters || [], aw = data.awaiting || [];
      topTwo.innerHTML = '<div class="sealed"><div class="sealed-n">' + (ev.length ? (ev.length - aw.length) + ' of ' + ev.length : data.total_ballots) + ' have voted</div>'
        + '<p>Scores show once everyone has voted or voting closes.</p>'
        + (aw.length ? '<div class="awaiting-block"><div class="awaiting-label">Still to vote</div><div class="awaiting-names">' + aw.map(_escHtml).join(", ") + '</div></div>' : '')
        + '</div>';
      list.innerHTML = "";
      await initCarousel(true);
      return;
    }
    const expectedVoters = data.expected_voters || [];
    const awaiting = data.awaiting || [];
    const allIn = awaiting.length === 0;
    const closed = !votingOpen();
    const reveal = allIn || closed;
    let top = "";
    if (!reveal) {
      const voted = expectedVoters.length - awaiting.length;
      top += '<div class="voting-progress-banner"><div class="voting-progress-dot"></div>'
        + '<div class="voting-progress-text">Voting in progress &mdash; ' + voted + ' of ' + expectedVoters.length
        + ' votes cast. Results may change.</div></div>';
    }
    if (books.length >= 2) {
      const tied = (data.tied_winners || []).length > 0;
      const card = function(cls, label, r) {
        return '<div class="top-card ' + cls + '"><div class="top-label">' + label + '</div>'
          + '<div class="top-book">' + _escHtml(r.title) + '</div>'
          + '<div class="top-votes">' + fmt(r.total) + ' points' + (reveal ? '' : ' so far') + '</div></div>';
      };
      const l1 = tied ? "Tied" : (reveal ? "Winner" : "Leading");
      const l2 = tied ? "Tied" : (reveal ? "Runner-up" : "Second");
      top += '<div class="top-two">' + card("gold", l1, books[0]) + card("silver", l2, books[1]) + '</div>';
    }
    if (awaiting.length && !closed) {
      top += '<div class="awaiting-block"><div class="awaiting-label">Awaiting votes from</div>'
        + '<div class="awaiting-names">' + awaiting.map(_escHtml).join(", ") + '</div></div>';
    }
    topTwo.innerHTML = top;
    let html = "";
    if (reveal) {
      const why = tiebreakNote(data);
      html += '<div class="results-section-title">Scores</div><li style="list-style:none">'
        + scoreTableHtml(books, true)
        + (why ? '<p class="sc-why">' + why + '</p>' : '')
        + '<p class="sc-why">Highest total wins. A tie goes to fewer -1s, then more +2s.</p></li>';
    }
    list.innerHTML = html;
    await initCarousel(!allIn && !closed);
  }
  function ballotText(b) {
    if (b.scores) {
      return Object.keys(b.scores).map(function(t) { return _escHtml(t) + " " + fmt(b.scores[t]); }).join(" &middot; ");
    }
    return [b.rank1, b.rank2, b.rank3, b.rank4].map(function(t, i) { return t ? (i + 1) + ". " + _escHtml(t) : ""; })
      .filter(Boolean).join(" &middot; ") + (b.veto ? " &middot; veto: " + _escHtml(b.veto) : "");
  }

  // --- Results tab ---
  function voteLabel(n) { return n + " vote" + (n === 1 ? "" : "s"); }

  // Shared by the live Results tab and frozen History snapshots.
  function buildRoundsHtml(rounds) {
    let html = "";
    rounds.forEach((round, ri) => {
      const sorted = Object.entries(round.counts).sort((a,b) => b[1] - a[1]);
      const total = round.active_ballots || 0;
      let rhtml = '<div class="round-block"><div class="round-title">Round ' + (ri+1) + '</div>';

      const elimList = Array.isArray(round.eliminated) ? round.eliminated : (round.eliminated ? [round.eliminated] : []);
      const counts2nd = round.counts_2nd || {};
      const counts3rd = round.counts_3rd || {};
      const counts4th = round.counts_4th || {};
      const ORDINAL_MAP = {2: "2nd", 3: "3rd", 4: "4th"};
      const tbUsed = round.tiebreak_used;
      sorted.forEach(([book, count]) => {
        let cls = "round-row";
        if (elimList.includes(book)) cls += " elim";
        if (book === round.winner) cls += " win";
        const sec = counts2nd[book];
        const third = counts3rd[book];
        const fourth = counts4th[book];
        const voteParts = [
          '<span class="round-vote-segment first">' + count + ' 1st</span>',
          '<span class="round-vote-segment second">' + (sec !== undefined ? sec : 0) + ' 2nd</span>',
          '<span class="round-vote-segment third">' + (third !== undefined ? third : 0) + ' 3rd</span>',
          '<span class="round-vote-segment fourth">' + (fourth !== undefined ? fourth : 0) + ' 4th</span>',
        ];
        rhtml += '<div class="' + cls + '">'
          + '<span class="round-name">' + _escHtml(book) + '</span>'
          + '<span class="round-votes">' + voteParts.join("") + '</span>'
          + '</div>';
      });

      if (round.tied_winners) {
        const tiedNames = Array.isArray(round.tied_winners) ? round.tied_winners : [round.tied_winners];
        rhtml += '<div class="round-reason">\\u003d\\u003d Unresolvable tie — ' + tiedNames.map(_escHtml).join(" and ")
          + ' are exactly tied. No winner can be determined by RCV alone.</div>';
      } else if (round.winner) {
        const winCount = round.counts[round.winner] || 0;
        let winNote = ".";
        if (tbUsed === "backup") winNote = " after a tie was broken by total backup votes (2nd+3rd+4th place).";
        else if (tbUsed) winNote = " after a tie was broken by " + ORDINAL_MAP[tbUsed] + "-place votes.";
        else if (winCount > total / 2) winNote = " — majority reached.";
        else if (sorted.length <= 2) winNote = " — wins the final head-to-head.";
        rhtml += '<div class="round-reason">\\u2714 ' + _escHtml(round.winner)
          + ' wins with ' + voteLabel(winCount) + winNote + '</div>';
      } else if (elimList.length > 0) {
        let tbNote = "";
        if (tbUsed === "backup") tbNote = " Tie broken by total backup votes (2nd+3rd+4th place).";
        else if (tbUsed) tbNote = " Tie broken by " + ORDINAL_MAP[tbUsed] + "-place votes.";
        if (elimList.length === 1) {
          const elimCount = round.counts[elimList[0]] || 0;
          rhtml += '<div class="round-reason">\\u2716 ' + _escHtml(elimList[0])
            + ' eliminated (fewest first-choice votes: ' + voteLabel(elimCount)
            + ').' + tbNote + ' Ballots transfer to next choice.</div>';
        } else {
          rhtml += '<div class="round-reason">\\u2716 ' + elimList.map(_escHtml).join(", ")
            + ' eliminated (tied for fewest votes).' + tbNote + ' Ballots transfer to next choices.</div>';
        }
      }

      rhtml += "</div>";
      html += rhtml;
    });
    return html;
  }

  function buildRankingHtml(ranking) {
    const ordered = (ranking || []).slice().reverse();
    const rankClass = ["r1","r2","r3"];
    return ordered.map((book, i) => {
      const rc = i < 3 ? rankClass[i] : "";
      const extra = i === 0 ? " winner" : "";
      return '<li class="result-item' + extra + '">'
        + '<div class="result-rank ' + rc + '">' + (i+1) + '</div>'
        + '<div class="result-book">' + _escHtml(book) + '</div>'
        + '</li>';
    }).join("");
  }

  async function loadResults() {
    const list = document.getElementById("resultsList");
    const subtitle = document.getElementById("resultsSubtitle");
    const topTwo = document.getElementById("topTwo");
    list.innerHTML = "";
    topTwo.innerHTML = "";
    subtitle.textContent = "Loading...";
    try {
      const resp = await fetch("/vote/results/data");
      const data = await resp.json();
      if (data.method === "score") { await renderScoreResults(data); return; }
      const ranking = data.ranking || [];
      const rounds = data.rounds || [];
      const vetoed = data.vetoed || [];
      const totalBallots = data.total_ballots || 0;

      if (!totalBallots) {
        list.innerHTML = "<li class=\\"results-empty\\">No votes yet.</li>";
        subtitle.textContent = "0 votes cast";
        return;
      }

      subtitle.textContent = "";

      // Who still hasn't voted. The server works this out so that a nickname
      // ("Matthew" for Matt) counts as that person's vote.
      const expectedVoters = data.expected_voters || [];
      const awaiting = data.awaiting || [];
      const allIn = awaiting.length === 0;

      // Voting in progress banner
      if (!allIn) {
        const voted = expectedVoters.length - awaiting.length;
        topTwo.innerHTML = "<div class=\\"voting-progress-banner\\">"
          + "<div class=\\"voting-progress-dot\\"></div>"
          + "<div class=\\"voting-progress-text\\">Voting in progress &mdash; "
          + voted + " of " + expectedVoters.length + " votes cast. Results may change.</div>"
          + "</div>";
      } else {
        topTwo.innerHTML = "";
      }

      // Top 2 (or 3) hero cards
      const finalRound = rounds.length ? rounds[rounds.length - 1] : null;
      const ordered = ranking.slice().reverse();
      const isTiedFinale = finalRound && Array.isArray(finalRound.tied_winners);
      const tiedCount = isTiedFinale ? finalRound.tied_winners.length : 0;
      if (ordered.length >= 2 && finalRound) {
        const c = finalRound.counts || {};
        let suffix;
        if (isTiedFinale) {
          suffix = "— it's a tie!";
        } else {
          suffix = allIn ? "in final round" : "so far";
        }
        const makeCard = (cls, label, book) =>
          "<div class=\\"top-card " + cls + "\\">"
          + "<div class=\\"top-label\\">" + label + "</div>"
          + "<div class=\\"top-book\\">" + book + "</div>"
          + "<div class=\\"top-votes\\">" + voteLabel(c[book] || 0) + " " + suffix + "</div>"
          + "</div>";
        let cards;
        if (isTiedFinale && tiedCount >= 3 && ordered.length >= 3) {
          cards = makeCard("gold", "Tied", ordered[0])
                + makeCard("silver", "Tied", ordered[1])
                + makeCard("bronze", "Tied", ordered[2]);
        } else {
          const label1 = isTiedFinale ? "Tied" : (allIn ? "Winner" : "Currently Leading");
          const label2 = isTiedFinale ? "Tied" : (allIn ? "Runner-up" : "In Second Place");
          cards = makeCard("gold", label1, ordered[0]) + makeCard("silver", label2, ordered[1]);
        }
        topTwo.innerHTML += "<div class=\\"top-two\\">" + cards + "</div>";
      }

      // Awaiting section
      if (awaiting.length > 0) {
        topTwo.innerHTML += "<div class=\\"awaiting-block\\">"
          + "<div class=\\"awaiting-label\\">Awaiting votes from</div>"
          + "<div class=\\"awaiting-names\\">" + awaiting.join(", ") + "</div>"
          + "</div>";
      }

      let html = "";

      // Vetoed books — only shown once all votes are in
      if (allIn && vetoed.length) {
        html += "<div class=\\"results-section-title\\">Vetoed (removed before counting)</div>";
        vetoed.forEach(book => {
          html += "<li class=\\"result-item vetoed-item\\">"
            + "<div class=\\"result-rank\\">\\u2718</div>"
            + "<div class=\\"result-book\\">" + book + "</div>"
            + "</li>";
        });
      }

      // Rounds detail — only reveal once every vote is in
      if (allIn && rounds.length) {
        html += "<div class=\\\"results-section-title\\\">How it played out</div>";
        html += buildRoundsHtml(rounds);
      }

      // Full ranking — only shown once all votes are in
      if (allIn) {
        html += "<div class=\\"results-section-title\\">Final Ranking</div>";
        html += buildRankingHtml(ranking);
      }

      list.innerHTML = html;
      await initCarousel(!allIn);
    } catch(e) {
      subtitle.textContent = "Failed to load";
    }
  }

  function _escHtml(s) {
    return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
  }

  // Notes: anyone can leave one while the votes come in; only its writer
  // (this browser holds its key) or the admin can remove it.
  function _noteKeys() { try { return JSON.parse(localStorage.getItem("bc_note_keys") || "{}") || {}; } catch(e) { return {}; } }
  function _saveNoteKeys(k) { try { localStorage.setItem("bc_note_keys", JSON.stringify(k)); } catch(e) {} }
  async function initCarousel(isWaiting) {
    var wrap = document.getElementById("cardCarousel");
    if (!wrap) return;
    var notes = [];
    try { notes = ((await (await fetch("/vote/cards")).json()).cards || []); } catch(e) {}
    var keys = _noteKeys(), name = "";
    try { name = localStorage.getItem("bc_name") || ""; } catch(e) {}
    function when(iso) { try { return new Date(iso + "Z").toLocaleDateString(undefined, { month: "short", day: "numeric" }); } catch(e) { return ""; } }
    wrap.innerHTML = '<section class="nt">'
      + '<h3 class="nt-h">Notes</h3>'
      + (isWaiting ? '<p class="nt-sub">Leave a note for the club while the votes come in.</p>' : '')
      + '<ul class="nt-list" id="ntList">' + (notes.length ? notes.map(function(n) {
          return '<li class="nt-i"><p>' + _escHtml(n.text) + '</p><div class="nt-by">' + _escHtml(n.author) + ' &middot; ' + when(n.created_at)
            + (keys[n.id] ? ' <button class="nt-rm" data-id="' + n.id + '">Remove</button>' : '') + '</div></li>';
        }).join("") : '<li class="nt-none">No notes yet.</li>') + '</ul>'
      + '<div class="nt-form"><input type="text" id="ntName" placeholder="Your name" autocomplete="name" value="' + _escHtml(name) + '">'
      + '<textarea id="ntText" maxlength="280" placeholder="Your note"></textarea>'
      + '<div class="nt-row"><span class="nt-err" id="ntErr"></span><button class="sh-go nt-go" id="ntAdd">Add note</button></div></div>'
      + '</section>';
    document.getElementById("ntAdd").addEventListener("click", async function() {
      var text = document.getElementById("ntText").value.trim(), author = document.getElementById("ntName").value.trim();
      var err = document.getElementById("ntErr");
      if (!author) { err.textContent = "Add your name first."; return; }
      if (!text) { err.textContent = "Write a note first."; return; }
      this.disabled = true;
      try {
        var r = await fetch("/vote/cards", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ author: author, text: text }) });
        if (!r.ok) throw new Error("fail");
        var c = (await r.json()).card, k = _noteKeys();
        k[c.id] = c.owner_key; _saveNoteKeys(k);
        try { localStorage.setItem("bc_name", author); } catch(e) {}
        await initCarousel(isWaiting);
      } catch(e) { err.textContent = "Could not save the note. Please try again."; this.disabled = false; }
    });
    document.getElementById("ntList").addEventListener("click", async function(e) {
      var b = e.target.closest(".nt-rm"); if (!b) return;
      if (!confirm("Remove your note?")) return;
      var k = _noteKeys();
      var r = await fetch("/vote/cards/" + b.dataset.id + "?key=" + encodeURIComponent(k[b.dataset.id] || ""), { method: "DELETE" });
      if (r.ok || r.status === 404) { delete k[b.dataset.id]; _saveNoteKeys(k); await initCarousel(isWaiting); }
    });
  }

  // --- Admin: votes viewer (uses the stored admin password) ---
  async function loadAdminBallots() {
    const table = document.getElementById("adminBallotTable");
    const body = document.getElementById("adminBallotBody");
    const empty = document.getElementById("adminBallotEmpty");
    empty.style.display = "none";
    table.style.display = "none";
    try {
      const resp = await fetch("/vote/ballots?password=" + encodeURIComponent(_adminPw), {method: "POST"});
      if (!resp.ok) { empty.style.display = "block"; empty.textContent = "Could not load votes."; return; }
      const data = await resp.json();
      const ballots = data.ballots || [];
      if (!ballots.length) { empty.style.display = "block"; empty.textContent = "No votes yet."; return; }
      body.innerHTML = ballots.map(b => {
        const safeVoter = _escHtml(b.voter);
        return "<tr>"
          + "<td>" + _escHtml(b.voter) + "</td>"
          + "<td>" + ballotText(b) + "</td>"
          + "<td><button class=\\"ballot-delete-btn\\" data-voter=\\"" + safeVoter + "\\" title=\\"Delete vote\\">\\u2715</button></td>"
          + "</tr>";
      }).join("");
      table.style.display = "table";
    } catch(e) {
      empty.style.display = "block"; empty.textContent = "Network error.";
    }
  }

  document.getElementById("adminBallotBody").addEventListener("click", async function(e) {
    const btn = e.target.closest(".ballot-delete-btn");
    if (!btn) return;
    const voter = btn.dataset.voter;
    if (!confirm("Delete the vote submitted by \\u201c" + voter + "\\u201d?\\n\\nThis cannot be undone.")) return;
    try {
      const resp = await fetch("/vote/ballot/" + encodeURIComponent(voter) + "?password=" + encodeURIComponent(_adminPw), {method: "DELETE"});
      if (!resp.ok) { alert("Failed to delete vote."); return; }
      await loadAdminBallots();
    } catch(e) {
      alert("Network error.");
    }
  });

  document.getElementById("refreshBtn").addEventListener("click", loadResults);

  // --- Suggest tab (public, read-only list) ---
  async function loadSuggestions() {
    const list = document.getElementById("suggestionList");
    const empty = document.getElementById("suggestionEmpty");
    try {
      const resp = await fetch("/vote/suggestions");
      const data = await resp.json();
      const items = data.suggestions || [];
      empty.style.display = items.length ? "none" : "block";
      list.innerHTML = items.map(function(s) {
        return '<li class="book-item">'
          + '<div class="book-badge">&#10047;</div>'
          + '<div class="book-info">'
          +   '<div class="book-title">' + _escHtml(s.title) + '</div>'
          +   '<div class="book-author">' + _escHtml(s.author)
          +     (s.suggested_by ? ' &mdash; suggested by ' + _escHtml(s.suggested_by) : '') + '</div>'
          +   (s.desc ? '<div class="book-desc open">' + _escHtml(s.desc) + '</div>' : '')
          +   (s.url ? '<a class="book-link" href="' + _escHtml(s.url) + '" target="_blank" rel="noreferrer">Link</a>' : '')
          + '</div>'
          + '</li>';
      }).join("");
    } catch(e) {
      list.innerHTML = "";
      empty.style.display = "block";
    }
  }

  document.getElementById("sgSubmit").addEventListener("click", async function() {
    const toast = document.getElementById("sgToast");
    const title = document.getElementById("sgTitle").value.trim();
    const author = document.getElementById("sgAuthor").value.trim();
    toast.style.display = "none";
    if (!title || !author) {
      toast.style.display = "block";
      toast.style.color = "#c0392b";
      toast.textContent = "Title and author are required.";
      return;
    }
    this.disabled = true;
    this.textContent = "Suggesting...";
    try {
      const resp = await fetch("/vote/suggest", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
          title: title,
          author: author,
          url: document.getElementById("sgUrl").value.trim() || null,
          note: document.getElementById("sgNote").value.trim() || null,
          suggested_by: document.getElementById("sgName").value.trim() || null,
        }),
      });
      const data = await resp.json();
      toast.style.display = "block";
      if (resp.ok) {
        toast.style.color = "var(--accent)";
        toast.textContent = "Suggestion added! It joins the ballot once approved.";
        document.getElementById("sgTitle").value = "";
        document.getElementById("sgAuthor").value = "";
        document.getElementById("sgUrl").value = "";
        document.getElementById("sgNote").value = "";
        loadSuggestions();
      } else {
        toast.style.color = "#c0392b";
        toast.textContent = data.detail || "Could not save suggestion.";
      }
    } catch(e) {
      toast.style.display = "block";
      toast.style.color = "#c0392b";
      toast.textContent = "Network error. Please try again.";
    }
    this.disabled = false;
    this.textContent = "Suggest Book";
  });

  // History: the books we have read, in the same bookcase, newest on top.
  var READ = [], HIST_ROUNDS = {};
  // A round is dated by its last vote; rounds closed before that was kept use the closing day.
  function roundDate(r) {
    if (!r.last_vote_at && r.month) {
      var ym = r.month.split("-");
      return new Date(+ym[0], +ym[1] - 1, 1).toLocaleDateString(undefined, {year: "numeric", month: "long"});
    }
    var t = r.last_vote_at || r.created_at;
    return t ? new Date(t.replace(/Z$/, "") + "Z").toLocaleDateString(undefined, {year: "numeric", month: "long", day: "numeric"}) : "";
  }
  function drawReadShelf(read) {
    READ = read.slice().reverse();
    var box = document.getElementById("histShelf");
    box.hidden = !READ.length;
    document.getElementById("shRead").innerHTML = READ.map(function(b, i) {
      var sp = spineOf(b), o = OFFSETS[(i + 2) % OFFSETS.length];
      return '<button class="sh-bk sp-' + sp.type + '" data-read="' + i + '" aria-label="' + _escHtml(b.title + (b.author ? " by " + b.author : "")) + '"'
        + ' style="--hp:' + readBookHeight(b) + ';--ol:' + o[0] + ';--or:' + o[1] + ';--c:' + sp.bg + ';--ink:' + sp.ink + ';--ink2:' + sp.ink2 + '">'
        + '<span class="sh-tx"><span class="sh-t">' + _escHtml(sp.short || b.title) + '</span><span class="sh-a">' + _escHtml(b.author || "") + '</span></span>'
        + (b.reading && b.reading.length ? '<span class="sh-when" aria-label="Read ' + _escHtml(b.reading.join(" ")) + '">' + b.reading.map(_escHtml).join("<br>") + '</span>' : '')
        + '</button>';
    }).join("");
    fitSpines("#shRead .sh-bk");
  }
  document.getElementById("shRead").addEventListener("click", function(e) {
    var btn = e.target.closest(".sh-bk"); if (!btn) return;
    var b = READ[parseInt(btn.dataset.read, 10)], sp = spineOf(b), r = b.round_id ? HIST_ROUNDS[b.round_id] : null;
    var sheet = document.getElementById("shReadSheet");
    sheet.innerHTML = '<button class="sh-x" data-close="1" aria-label="Close">&times;</button><div class="sh-grab"></div>'
      + '<div class="sh-top"><div class="sh-cover" style="--c:' + sp.bg + '"><img alt="Cover of ' + _escHtml(b.title) + '" src="/vote/cover/img?title=' + encodeURIComponent(b.title) + '&author=' + encodeURIComponent(b.author || "") + '"></div>'
      + '<div><h3 class="sh-h3">' + _escHtml(b.title) + '</h3><div class="sh-sub">' + _escHtml(b.author || "") + '</div>'
      + (b.year ? '<div class="sh-facts">Published ' + b.year + '</div>' : '')
      + (b.reading && b.reading.length ? '<p class="sh-p">Read ' + _escHtml(b.reading.join(" ").replace(/\\s+/g, " ")) + '</p>'
           : (r ? '<p class="sh-p">Read starting ' + roundDate(r) + '</p>' : ''))
      + (r ? '<button class="sh-link" id="shReadRound" data-id="' + r.id + '">See that vote &rsaquo;</button>' : '')
      + '</div></div>';
    var img = sheet.querySelector(".sh-cover img");
    img.addEventListener("error", function() { var p = img.parentNode; img.remove(); p.innerHTML = '<span class="sh-jk" style="color:' + sp.ink + '">' + _escHtml(b.title) + '</span>'; });
    var see = document.getElementById("shReadRound");
    if (see) see.addEventListener("click", function() {
      closeSheet();
      var db = document.querySelector('.history-detail-btn[data-id="' + see.dataset.id + '"]');
      if (db) { if (document.getElementById("hist-detail-" + see.dataset.id).style.display === "none") db.click(); db.scrollIntoView({ behavior: "smooth", block: "start" }); }
    });
    openSheet("shReadSheet");
  });

  async function loadHistory() {
    const wrap = document.getElementById("historyList");
    const empty = document.getElementById("historyEmpty");
    wrap.innerHTML = "";
    try {
      const resp = await fetch("/vote/history");
      const data = await resp.json();
      const rounds = data.rounds || [];
      HIST_ROUNDS = {}; rounds.forEach(function(r) { HIST_ROUNDS[r.id] = r; });
      drawReadShelf(data.read || []);
      empty.style.display = rounds.length ? "none" : "block";
      wrap.innerHTML = rounds.map(function(r) {
        const date = roundDate(r);
        return '<div class="round-block">'
          + '<div class="round-title">' + (r.label ? _escHtml(r.label) : "Round #" + r.id) + (date ? ' &mdash; ' + date : '') + '</div>'
          + '<div class="history-winner">Winner: <strong>' + _escHtml(r.winner || "\\u2014") + '</strong> &middot; ' + r.total_ballots + ' ballots</div>'
          + '<button class="results-refresh history-detail-btn" data-id="' + r.id + '">Show details</button>'
          + '<div class="history-detail" id="hist-detail-' + r.id + '" style="display:none"></div>'
          + '</div>';
      }).join("");
    } catch(e) {
      wrap.innerHTML = '<div class="results-empty">Failed to load history.</div>';
    }
  }

  function buildHistoryDetail(snap) {
    const res = snap.results || {};
    let html = "";
    if (res.method === "score") {
      const why = tiebreakNote(res);
      html += '<div class="results-section-title">Scores</div><ul class="results-list"><li style="list-style:none">'
        + scoreTableHtml(res.books || [], true) + (why ? '<p class="sc-why">' + why + '</p>' : '') + '</li></ul>';
      const sb = snap.ballots || [];
      if (sb.length) {
        html += '<div class="results-section-title">Ballots</div><table class="ballot-table" style="display:table">'
          + '<thead><tr><th>Voter</th><th>Scores</th></tr></thead><tbody>'
          + sb.map(function(b) { return '<tr><td>' + _escHtml(b.voter) + '</td><td>' + ballotText(b) + '</td></tr>'; }).join("")
          + '</tbody></table>';
      }
      (snap.cards || []).forEach(function(c) {
        html += '<div class="carousel-card" style="margin-bottom:10px"><div class="card-text">“' + _escHtml(c.text) + '”</div>'
          + '<div class="card-author">— ' + _escHtml(c.author) + '</div></div>';
      });
      return html;
    }
    const vetoed = res.vetoed || [];
    if (vetoed.length) {
      html += '<div class="results-section-title">Vetoed (removed before counting)</div><ul class="results-list">';
      vetoed.forEach(function(book) {
        html += '<li class="result-item vetoed-item"><div class="result-rank">\\u2718</div>'
          + '<div class="result-book">' + _escHtml(book) + '</div></li>';
      });
      html += '</ul>';
    }
    if ((res.rounds || []).length) {
      html += '<div class="results-section-title">How it played out</div>' + buildRoundsHtml(res.rounds);
    }
    html += '<div class="results-section-title">Final Ranking</div>'
      + '<ul class="results-list">' + buildRankingHtml(res.ranking || []) + '</ul>';
    const ballots = snap.ballots || [];
    if (ballots.length) {
      html += '<div class="results-section-title">Ballots</div>'
        + '<table class="ballot-table" style="display:table">'
        + '<thead><tr><th>Voter</th><th>1st</th><th>2nd</th><th>3rd</th><th>4th</th><th>Veto</th></tr></thead><tbody>'
        + ballots.map(function(b) {
            return '<tr><td>' + _escHtml(b.voter) + '</td>'
              + '<td>' + _escHtml(b.rank1 || "") + '</td>'
              + '<td>' + _escHtml(b.rank2 || "") + '</td>'
              + '<td>' + _escHtml(b.rank3 || "") + '</td>'
              + '<td>' + _escHtml(b.rank4 || "") + '</td>'
              + '<td class="veto-cell">' + _escHtml(b.veto || "\\u2014") + '</td></tr>';
          }).join("")
        + '</tbody></table>';
    }
    const cards = snap.cards || [];
    if (cards.length) {
      html += '<div class="results-section-title">Cards from the waiting room</div>';
      cards.forEach(function(c) {
        html += '<div class="carousel-card" style="margin-bottom:10px">'
          + '<div class="card-text">\\u201c' + _escHtml(c.text) + '\\u201d</div>'
          + '<div class="card-author">\\u2014 ' + _escHtml(c.author) + '</div>'
          + '</div>';
      });
    }
    return html;
  }

  document.getElementById("historyList").addEventListener("click", async function(e) {
    const btn = e.target.closest(".history-detail-btn");
    if (!btn) return;
    const box = document.getElementById("hist-detail-" + btn.dataset.id);
    if (!box) return;
    if (box.style.display !== "none") {
      box.style.display = "none";
      btn.textContent = "Show details";
      return;
    }
    if (!box.dataset.loaded) {
      btn.textContent = "Loading...";
      try {
        const resp = await fetch("/vote/history/" + btn.dataset.id);
        if (!resp.ok) throw new Error("fail");
        box.innerHTML = buildHistoryDetail(await resp.json());
        box.dataset.loaded = "1";
      } catch(err) {
        box.innerHTML = '<div class="results-empty">Failed to load details.</div>';
      }
    }
    box.style.display = "";
    btn.textContent = "Hide details";
  });

  // --- Admin tab ---
  async function _verifyAdmin(pw) {
    try {
      const resp = await fetch("/vote/admin/check?password=" + encodeURIComponent(pw), {method: "POST"});
      return resp.ok;
    } catch(e) { return false; }
  }

  function showAdminDashboard(on) {
    document.getElementById("adminGate").style.display = on ? "none" : "";
    document.getElementById("adminDashboard").style.display = on ? "" : "none";
  }

  function refreshAdmin() {
    renderAdminStatus();
    renderAdminBooks();
    renderAdminSuggestions();
    loadAdminBallots();
    renderAdminHistory();
    loadAdminRead();
  }

  // Called when the Admin tab is opened.
  function openAdminTab() {
    showAdminDashboard(adminUnlocked);
    if (adminUnlocked) refreshAdmin();
    else document.getElementById("adminPw").focus();
  }

  async function unlockAdmin(pw) {
    if (!(await _verifyAdmin(pw))) return false;
    _adminPw = pw;
    adminUnlocked = true;
    try { localStorage.setItem("bc_admin_pw", pw); } catch(e) {}
    showAdminDashboard(true);
    refreshAdmin();
    return true;
  }

  function lockAdmin() {
    adminUnlocked = false;
    _adminPw = "";
    try { localStorage.removeItem("bc_admin_pw"); } catch(e) {}
    closeBookForm();
    showAdminDashboard(false);
  }

  document.getElementById("adminUnlockBtn").addEventListener("click", async function() {
    const err = document.getElementById("adminGateError");
    err.style.display = "none";
    const pw = document.getElementById("adminPw").value;
    if (!pw) return;
    this.disabled = true; this.textContent = "Unlocking...";
    const ok = await unlockAdmin(pw);
    if (!ok) { err.style.display = "block"; err.textContent = "Wrong password."; }
    document.getElementById("adminPw").value = "";
    this.disabled = false; this.textContent = "Unlock";
  });
  document.getElementById("adminPw").addEventListener("keydown", function(e) {
    if (e.key === "Enter") document.getElementById("adminUnlockBtn").click();
  });
  document.getElementById("adminLockBtn").addEventListener("click", lockAdmin);

  async function initAdmin() {
    if (_adminPw && await _verifyAdmin(_adminPw)) {
      adminUnlocked = true;
      if (document.getElementById("tab-admin").classList.contains("active")) openAdminTab();
    } else {
      adminUnlocked = false;
      _adminPw = "";
    }
  }

  // --- Admin: status toggles ---
  function renderAdminStatus() {
    const vOpen = votingOpen(), sOpen = suggestionsOpen();
    const chip = (open, openText, closedText) => open
      ? '<span class="chip open">Open</span> ' + openText
      : '<span class="chip closed">Closed</span> ' + closedText;
    const vl = document.getElementById("votingStateLabel");
    vl.className = "admin-toggle-sub";
    vl.innerHTML = chip(vOpen, "people can vote", "voting is paused");
    document.getElementById("votingToggle").textContent = vOpen ? "Close voting" : "Open voting";
    const sl = document.getElementById("suggestStateLabel");
    sl.className = "admin-toggle-sub";
    sl.innerHTML = chip(sOpen, "people can suggest", "Suggest tab hidden");
    document.getElementById("suggestToggle").textContent = sOpen ? "Close suggestions" : "Open suggestions";
  }

  async function setSetting(key, value) {
    try {
      const resp = await fetch("/vote/settings?password=" + encodeURIComponent(_adminPw), {
        method: "POST", headers: {"Content-Type": "application/json"},
        body: JSON.stringify({key: key, value: value})
      });
      if (!resp.ok) { alert("Could not change setting."); return; }
      SETTINGS[key] = value;
      renderAdminStatus();
      applyGating();
    } catch(e) { alert("Network error."); }
  }

  document.getElementById("votingToggle").addEventListener("click", function() {
    setSetting("voting_open", votingOpen() ? "0" : "1");
  });
  document.getElementById("suggestToggle").addEventListener("click", function() {
    setSetting("suggestions_open", suggestionsOpen() ? "0" : "1");
  });

  // --- Admin: books (active ballot) ---
  function bookById(id) {
    id = parseInt(id);
    for (var i = 0; i < BOOKS.length; i++) { if (BOOKS[i].id === id) return BOOKS[i]; }
    return null;
  }

  function renderAdminBooks() {
    const list = document.getElementById("adminBookList");
    if (!BOOKS.length) {
      list.innerHTML = '<li class="results-empty" style="display:block;padding:16px">No books on the ballot yet.</li>';
      return;
    }
    list.innerHTML = BOOKS.map(function(b, i) {
      const sp = spineFor(b);
      return '<li class="book-item">'
        + '<div class="book-spine" style="background:' + sp.s + '"></div>'
        + '<div class="book-badge" style="background:' + sp.bg + ';color:' + sp.fg + '">' + (i + 1) + '</div>'
        + '<div class="book-info">'
        +   '<div class="book-title">' + _escHtml(b.title) + '</div>'
        +   '<div class="book-author">' + _escHtml(b.author) + (b.pages ? ' &middot; ' + b.pages + ' pages' : '') + '</div>'
        + '</div>'
        + '<div class="book-actions">'
        +   '<button class="admin-book-btn" data-id="' + b.id + '" data-act="edit">Edit</button>'
        +   '<button class="admin-book-btn admin-del" data-id="' + b.id + '" data-act="del">Remove</button>'
        + '</div>'
        + '</li>';
    }).join("");
  }

  document.getElementById("adminBookList").addEventListener("click", function(e) {
    const btn = e.target.closest("button"); if (!btn) return;
    const book = bookById(btn.dataset.id); if (!book) return;
    if (btn.dataset.act === "edit") openBookForm(book);
    else if (btn.dataset.act === "del") deleteBookAdmin(book);
  });

  let _editingBookId = null;

  function openBookForm(book) {
    _editingBookId = book ? book.id : null;
    document.getElementById("bfTitle").value = book ? book.title : "";
    document.getElementById("bfAuthor").value = book ? book.author : "";
    document.getElementById("bfPages").value = book && book.pages ? book.pages : "";
    document.getElementById("bfUrl").value = book ? (book.url || "") : "";
    document.getElementById("bfDesc").value = book ? (book.desc || "") : "";
    document.getElementById("bfError").style.display = "none";
    document.getElementById("bfGenStatus").textContent = "";
    fillBookDetails(book);
    document.getElementById("bookForm").style.display = "";
    document.getElementById("addBookBtn").style.display = "none";
    document.getElementById("bfTitle").focus();
  }

  function closeBookForm() {
    _editingBookId = null;
    const form = document.getElementById("bookForm");
    if (form) form.style.display = "none";
    const btn = document.getElementById("addBookBtn");
    if (btn) btn.style.display = "";
  }

  document.getElementById("addBookBtn").addEventListener("click", function() { openBookForm(null); });
  document.getElementById("bfCancel").addEventListener("click", closeBookForm);

  document.getElementById("bfGenerate").addEventListener("click", async function() {
    const btn = this;
    const errEl = document.getElementById("bfError");
    const statusEl = document.getElementById("bfGenStatus");
    const descEl = document.getElementById("bfDesc");
    errEl.style.display = "none";
    statusEl.textContent = "";

    const title = document.getElementById("bfTitle").value.trim();
    const author = document.getElementById("bfAuthor").value.trim();
    if (!title || !author) {
      errEl.style.display = "block";
      errEl.textContent = "Enter the title and author first.";
      return;
    }
    if (descEl.value.trim() && !confirm("Replace the description that is already there?")) return;

    btn.disabled = true;
    statusEl.textContent = "Writing\u2026";
    try {
      const resp = await fetch("/vote/books/describe?password=" + encodeURIComponent(_adminPw), {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({title: title, author: author}),
      });
      const data = await resp.json();
      if (!resp.ok) {
        statusEl.textContent = "";
        errEl.style.display = "block";
        errEl.textContent = data.detail || "Could not write a description.";
        return;
      }
      descEl.value = data.description;
      statusEl.textContent = "Draft ready \u2014 edit it if you like.";
    } catch(e) {
      statusEl.textContent = "";
      errEl.style.display = "block";
      errEl.textContent = "Network error.";
    } finally {
      btn.disabled = false;
    }
  });

  // Notices <-> the two textareas. One per line: quote | who | url.
  // A line starting with ~ is a summary rather than a quote.
  function noticesToLines(list, side) {
    return (list || []).filter(function(n) { return n.side === side; }).map(function(n) {
      return (n.para ? "~ " : "") + n.q + " | " + n.who + (n.url ? " | " + n.url : "");
    }).join("\\n");
  }
  function linesToNotices(text, side) {
    var out = [];
    (text || "").split("\\n").forEach(function(line) {
      line = line.trim();
      if (!line) return;
      var para = line.charAt(0) === "~";
      if (para) line = line.slice(1).trim();
      var parts = line.split("|").map(function(p) { return p.trim(); });
      var url = "";
      if (parts.length > 2 && /^https?:/.test(parts[parts.length - 1])) url = parts.pop();
      var who = parts.length > 1 ? parts.pop() : "";
      var q = parts.join(" | ").replace(/^["“]+|["”]+$/g, "").trim();
      if (q && who) out.push({ side: side, q: q, who: who, url: url, para: para });
    });
    return out;
  }
  function fillBookDetails(book) {
    var d = book || {};
    document.getElementById("bfYear").value = d.year || "";
    document.getElementById("bfKind").value = d.kind || "";
    document.getElementById("bfCover").value = d.cover_url || "";
    document.getElementById("bfPraise").value = noticesToLines(d.notices, "for");
    document.getElementById("bfCrit").value = noticesToLines(d.notices, "against");
    document.getElementById("bfNote").value = d.note || "";
    document.getElementById("bfGood").value = d.good_if || "";
    document.getElementById("bfSkip").value = d.skip_if || "";
    var sp = d.spine || {};
    document.getElementById("bfSpine").value = sp.bg ? [sp.bg, sp.ink, sp.ink2, sp.type].filter(Boolean).join(" ") : "";
    document.getElementById("bfReviewStatus").textContent = "";
    document.getElementById("bfChecks").style.display = "none";
  }
  function bookDetailsPayload() {
    var year = parseInt(document.getElementById("bfYear").value, 10);
    return {
      year: isNaN(year) ? null : year,
      clear_year: isNaN(year),
      kind: document.getElementById("bfKind").value.trim(),
      cover_url: document.getElementById("bfCover").value.trim(),
      notices: linesToNotices(document.getElementById("bfPraise").value, "for")
        .concat(linesToNotices(document.getElementById("bfCrit").value, "against")),
      note: document.getElementById("bfNote").value.trim(),
      good_if: document.getElementById("bfGood").value.trim().replace(/[.]$/, ""),
      skip_if: document.getElementById("bfSkip").value.trim().replace(/[.]$/, ""),
      spine: spineFromText(document.getElementById("bfSpine").value),
    };
  }
  // "#2f3a2e #c98d4b #e8dcc0 serif" -> {bg, ink, ink2, type}. Types: serif, spaced, condensed, bold.
  function spineFromText(text) {
    var out = {}, hexes = [];
    (text || "").split(/[ ,]+/).forEach(function(w) {
      if (/^#[0-9a-fA-F]{6}$/.test(w)) hexes.push(w.toLowerCase());
      else if (SPINE_TYPES[w.toLowerCase()]) out.type = w.toLowerCase();
    });
    if (hexes.length < 2) return {};
    out.bg = hexes[0]; out.ink = hexes[1]; if (hexes[2]) out.ink2 = hexes[2];
    return out;
  }

  document.getElementById("bfFindReviews").addEventListener("click", async function() {
    const btn = this;
    const errEl = document.getElementById("bfError");
    const statusEl = document.getElementById("bfReviewStatus");
    const checksEl = document.getElementById("bfChecks");
    errEl.style.display = "none";
    const title = document.getElementById("bfTitle").value.trim();
    const author = document.getElementById("bfAuthor").value.trim();
    if (!title || !author) {
      errEl.style.display = "block";
      errEl.textContent = "Enter the title and author first.";
      return;
    }
    btn.disabled = true;
    statusEl.textContent = "Searching for reviews. This takes up to a minute.";
    checksEl.style.display = "none";
    try {
      const resp = await fetch("/vote/books/details?password=" + encodeURIComponent(_adminPw), {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({title: title, author: author}),
      });
      const data = await resp.json();
      if (!resp.ok) {
        statusEl.textContent = "";
        errEl.style.display = "block";
        errEl.textContent = data.detail || "Could not find reviews.";
        return;
      }
      const d = data.details || {};
      function fillEmpty(id, value) {
        const el = document.getElementById(id);
        if (!el.value.trim() && value) el.value = value;
      }
      fillEmpty("bfYear", d.year);
      fillEmpty("bfKind", d.kind);
      fillEmpty("bfPages", d.pages);
      fillEmpty("bfPraise", noticesToLines(d.notices, "for"));
      fillEmpty("bfCrit", noticesToLines(d.notices, "against"));
      fillEmpty("bfNote", d.note);
      fillEmpty("bfGood", d.good_if);
      fillEmpty("bfSkip", d.skip_if);
      const checks = data.checks || [];
      const missing = checks.filter(function(c) { return c.found !== true; });
      statusEl.textContent = checks.length
        ? (checks.length - missing.length) + " of " + checks.length + " quotes found on their pages."
        : "No reviews found. Fill the fields by hand.";
      if (missing.length) {
        checksEl.innerHTML = missing.map(function(c) {
          return '<li class="miss">Not found on its page, check it: “' + _escHtml(c.q) + '” (' + _escHtml(c.who) + ')</li>';
        }).join("");
        checksEl.style.display = "";
      }
    } catch(e) {
      statusEl.textContent = "";
      errEl.style.display = "block";
      errEl.textContent = "Network error.";
    } finally {
      btn.disabled = false;
    }
  });

  document.getElementById("bfSave").addEventListener("click", async function() {
    const errEl = document.getElementById("bfError");
    errEl.style.display = "none";
    const title = document.getElementById("bfTitle").value.trim();
    const author = document.getElementById("bfAuthor").value.trim();
    if (!title || !author) {
      errEl.style.display = "block";
      errEl.textContent = "Title and author are required.";
      return;
    }
    const pages = parseInt(document.getElementById("bfPages").value, 10);
    const payload = {
      title: title,
      author: author,
      pages: isNaN(pages) ? null : pages,
      desc: document.getElementById("bfDesc").value.trim() || null,
      url: document.getElementById("bfUrl").value.trim() || null,
    };
    Object.assign(payload, bookDetailsPayload());
    const isEdit = _editingBookId !== null;
    const url = isEdit
      ? "/vote/books/" + _editingBookId + "?password=" + encodeURIComponent(_adminPw)
      : "/vote/books?password=" + encodeURIComponent(_adminPw);
    try {
      const resp = await fetch(url, {
        method: isEdit ? "PUT" : "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(payload),
      });
      if (!resp.ok) {
        const data = await resp.json();
        errEl.style.display = "block";
        errEl.textContent = data.detail || "Could not save book.";
        return;
      }
      closeBookForm();
      await loadBooks();
    } catch(e) {
      errEl.style.display = "block";
      errEl.textContent = "Network error.";
    }
  });

  async function deleteBookAdmin(book) {
    if (!confirm('Remove \\u201c' + book.title + '\\u201d from the ballot?')) return;
    try {
      const resp = await fetch("/vote/books/" + book.id + "?password=" + encodeURIComponent(_adminPw), {method: "DELETE"});
      if (!resp.ok) {
        const data = await resp.json();
        alert(data.detail || "Could not remove book.");
        return;
      }
      await loadBooks();
    } catch(e) {
      alert("Network error.");
    }
  }

  // --- Admin: pending suggestions ---
  async function renderAdminSuggestions() {
    const list = document.getElementById("adminSuggestionList");
    const empty = document.getElementById("adminSuggestionEmpty");
    try {
      const items = (await (await fetch("/vote/suggestions")).json()).suggestions || [];
      empty.style.display = items.length ? "none" : "block";
      list.innerHTML = items.map(function(s) {
        return '<li class="book-item">'
          + '<div class="book-badge">&#10047;</div>'
          + '<div class="book-info">'
          +   '<div class="book-title">' + _escHtml(s.title) + '</div>'
          +   '<div class="book-author">' + _escHtml(s.author) + (s.suggested_by ? ' &mdash; ' + _escHtml(s.suggested_by) : '') + '</div>'
          +   (s.desc ? '<div class="book-desc open">' + _escHtml(s.desc) + '</div>' : '')
          + '</div>'
          + '<div class="book-actions">'
          +   '<button class="admin-book-btn admin-approve" data-id="' + s.id + '" data-act="approve">Approve</button>'
          +   '<button class="admin-book-btn admin-del" data-id="' + s.id + '" data-act="reject">Reject</button>'
          + '</div>'
          + '</li>';
      }).join("");
    } catch(e) { list.innerHTML = ""; empty.style.display = "block"; }
  }

  document.getElementById("adminSuggestionList").addEventListener("click", async function(e) {
    const btn = e.target.closest("button"); if (!btn) return;
    const id = btn.dataset.id;
    if (btn.dataset.act === "approve") {
      const resp = await fetch("/vote/books/" + id + "/approve?password=" + encodeURIComponent(_adminPw), {method: "POST"});
      if (!resp.ok) { alert("Approve failed."); return; }
      await loadBooks();
      renderAdminSuggestions();
    } else if (btn.dataset.act === "reject") {
      if (!confirm("Reject this suggestion? It will be deleted.")) return;
      const resp = await fetch("/vote/books/" + id + "?password=" + encodeURIComponent(_adminPw), {method: "DELETE"});
      if (!resp.ok) { alert("Reject failed."); return; }
      renderAdminSuggestions();
    }
  });

  // --- Admin: history management ---
  function _copySummary(data) {
    const copied = data.copied || [];
    const skipped = data.skipped || [];
    let msg = copied.length
      ? "Added " + copied.length + " book" + (copied.length === 1 ? "" : "s") + " to the ballot."
      : "Nothing was added \\u2014 every book from that round is already on the ballot.";
    const winner = skipped.filter(function(s) { return s.reason === "winner"; });
    const dupes = skipped.filter(function(s) { return s.reason === "duplicate"; });
    if (winner.length) msg += "\\n\\nLeft off (it won): " + winner.map(function(s) { return s.title; }).join(", ");
    if (dupes.length) msg += "\\n\\nAlready on the ballot: " + dupes.map(function(s) { return s.title; }).join(", ");
    return msg;
  }

  async function copyRoundToBallot(btn, id) {
    const name = btn.dataset.name || ("Round #" + id);
    if (!confirm("Copy the books from " + name + " onto the current ballot?\\n\\n"
        + "The book that won is left off, and any book already on the ballot is skipped. "
        + "Votes already cast are not touched.")) return;
    btn.disabled = true;
    const label = btn.textContent;
    btn.textContent = "Copying\\u2026";
    try {
      const resp = await fetch("/vote/history/" + id + "/copy?password=" + encodeURIComponent(_adminPw), {method: "POST"});
      if (!resp.ok) {
        let detail = "Could not copy that round.";
        try { detail = (await resp.json()).detail || detail; } catch(e) {}
        alert(detail);
        return;
      }
      alert(_copySummary(await resp.json()));
      await loadBooks();
    } catch(e) {
      alert("Network error \\u2014 nothing was copied.");
    } finally {
      btn.disabled = false;
      btn.textContent = label;
    }
  }

  async function renderAdminHistory() {
    const wrap = document.getElementById("adminHistoryList");
    const empty = document.getElementById("adminHistoryEmpty");
    wrap.innerHTML = "";
    try {
      const rounds = (await (await fetch("/vote/history")).json()).rounds || [];
      empty.style.display = rounds.length ? "none" : "block";
      wrap.innerHTML = rounds.map(function(r) {
        const date = r.created_at
          ? new Date(r.created_at + "Z").toLocaleDateString(undefined, {year: "numeric", month: "short", day: "numeric"})
          : "";
        return '<div class="admin-hist-row">'
          + '<div class="admin-hist-name">' + (r.label ? _escHtml(r.label) : "Round #" + r.id)
          +   ' <span>' + (r.winner ? _escHtml(r.winner) : "no winner") + (date ? ' &middot; ' + date : '') + '</span></div>'
          + '<button class="admin-book-btn admin-copy" data-id="' + r.id + '" data-act="copy" data-name="' + _escHtml(r.label || ("Round #" + r.id)) + '">Copy to ballot</button>'
          + '<button class="admin-book-btn" data-id="' + r.id + '" data-act="rename">Rename</button>'
          + '<button class="admin-book-btn admin-del" data-id="' + r.id + '" data-act="delete">Delete</button>'
          + '</div>';
      }).join("");
    } catch(e) { wrap.innerHTML = '<div class="results-empty">Failed to load history.</div>'; }
  }

  document.getElementById("adminHistoryList").addEventListener("click", async function(e) {
    const btn = e.target.closest("button"); if (!btn) return;
    const id = btn.dataset.id;
    if (btn.dataset.act === "copy") {
      await copyRoundToBallot(btn, id);
    } else if (btn.dataset.act === "rename") {
      const label = prompt("New name for this round (blank to clear):");
      if (label === null) return;
      const resp = await fetch("/vote/history/" + id + "?password=" + encodeURIComponent(_adminPw), {
        method: "PUT", headers: {"Content-Type": "application/json"}, body: JSON.stringify({label: label})
      });
      if (!resp.ok) { alert("Rename failed."); return; }
      renderAdminHistory();
    } else if (btn.dataset.act === "delete") {
      if (!confirm("Delete this archived round permanently?")) return;
      const resp = await fetch("/vote/history/" + id + "?password=" + encodeURIComponent(_adminPw), {method: "DELETE"});
      if (!resp.ok) { alert("Delete failed."); return; }
      renderAdminHistory();
    }
  });

  // --- Admin: books we have read (the History bookcase) ---
  var ADMIN_READ = [];
  function _readWhen(b) { var w = b.reading || []; return (typeof w === "string" ? w : w.join(" ")).replace(/\\s+/g, " ").trim(); }
  function drawAdminRead() {
    var wrap = document.getElementById("adminReadList");
    wrap.innerHTML = ADMIN_READ.map(function(b, i) {
      return '<div class="admin-read-row" data-i="' + i + '">'
        + '<input class="rd-title" aria-label="Title" placeholder="Title *" value="' + _escHtml(b.title || "") + '">'
        + '<input class="rd-author" aria-label="Author" placeholder="Author" value="' + _escHtml(b.author || "") + '">'
        + '<input class="rd-when" aria-label="When read" placeholder="When read (June \u2013 August 2026)" value="' + _escHtml(_readWhen(b)) + '">'
        + '<input class="rd-year" aria-label="Year published" type="number" placeholder="Year" value="' + (b.year || "") + '">'
        + '<input class="rd-pages" aria-label="Pages" type="number" placeholder="Pages" value="' + (b.pages || "") + '">'
        + '<div class="admin-read-btns">'
        +   '<button class="admin-book-btn" data-act="up" aria-label="Move up"' + (i === 0 ? ' disabled' : '') + '>&uarr;</button>'
        +   '<button class="admin-book-btn" data-act="down" aria-label="Move down"' + (i === ADMIN_READ.length - 1 ? ' disabled' : '') + '>&darr;</button>'
        +   '<button class="admin-book-btn admin-del" data-act="remove" aria-label="Remove">&times;</button>'
        + '</div></div>';
    }).join("");
  }
  // Copy what is typed back into ADMIN_READ before the rows are redrawn or saved.
  function collectAdminRead() {
    document.querySelectorAll("#adminReadList .admin-read-row").forEach(function(row) {
      var b = ADMIN_READ[parseInt(row.dataset.i, 10)];
      b.title = row.querySelector(".rd-title").value.trim();
      b.author = row.querySelector(".rd-author").value.trim();
      b.reading = row.querySelector(".rd-when").value.trim();
      b.year = row.querySelector(".rd-year").value.trim();
      b.pages = row.querySelector(".rd-pages").value.trim();
    });
  }
  async function loadAdminRead() {
    document.getElementById("readStatus").textContent = "";
    try {
      var read = (await (await fetch("/vote/history")).json()).read || [];
      ADMIN_READ = read.map(function(b) {
        return {title: b.title, author: b.author || "", reading: b.reading || [], year: b.year || "", pages: b.pages || "", spine: b.spine || {}};
      });
      drawAdminRead();
    } catch(e) { document.getElementById("adminReadList").innerHTML = '<div class="results-empty">Failed to load the book list.</div>'; }
  }
  document.getElementById("adminReadList").addEventListener("click", function(e) {
    var btn = e.target.closest("button"); if (!btn) return;
    collectAdminRead();
    var i = parseInt(btn.closest(".admin-read-row").dataset.i, 10), act = btn.dataset.act;
    if (act === "up" && i > 0) ADMIN_READ.splice(i - 1, 0, ADMIN_READ.splice(i, 1)[0]);
    else if (act === "down" && i < ADMIN_READ.length - 1) ADMIN_READ.splice(i + 1, 0, ADMIN_READ.splice(i, 1)[0]);
    else if (act === "remove") {
      if (!confirm("Take " + (ADMIN_READ[i].title || "this book") + " off the list? It is gone once you press Save.")) return;
      ADMIN_READ.splice(i, 1);
    }
    document.getElementById("readStatus").textContent = "Not saved yet";
    drawAdminRead();
  });
  document.getElementById("adminReadList").addEventListener("input", function() {
    document.getElementById("readStatus").textContent = "Not saved yet";
  });
  document.getElementById("readAddBtn").addEventListener("click", function() {
    collectAdminRead();
    ADMIN_READ.push({title: "", author: "", reading: "", year: "", pages: "", spine: {}});
    drawAdminRead();
    var rows = document.querySelectorAll("#adminReadList .admin-read-row");
    rows[rows.length - 1].querySelector(".rd-title").focus();
  });
  document.getElementById("readSaveBtn").addEventListener("click", async function() {
    collectAdminRead();
    var err = document.getElementById("readError"), status = document.getElementById("readStatus");
    err.style.display = "none";
    var missing = ADMIN_READ.filter(function(b) { return !b.title && (b.author || b.reading); });
    if (missing.length) { err.style.display = "block"; err.textContent = "Every book needs a title. Fill it in or remove the row."; return; }
    this.disabled = true; status.textContent = "Saving\u2026";
    try {
      var resp = await fetch("/vote/read-books?password=" + encodeURIComponent(_adminPw), {
        method: "PUT", headers: {"Content-Type": "application/json"},
        body: JSON.stringify({books: ADMIN_READ.filter(function(b) { return b.title; })})
      });
      if (!resp.ok) throw new Error("fail");
      status.textContent = "Saved";
      await loadAdminRead();
      status.textContent = "Saved";
      loadHistory();
    } catch(e) {
      status.textContent = "";
      err.style.display = "block"; err.textContent = "Could not save the list. Check your connection and try again.";
    }
    this.disabled = false;
  });

  // --- Admin: end the round ---
  async function doReset(archive) {
    const q1 = archive
      ? "Archive this round to History, then clear the ballot?"
      : "Clear the ballot WITHOUT saving to History? This cannot be undone.";
    if (!confirm(q1)) return;
    if (!confirm("Are you sure? The next round starts with an empty book list.")) return;
    const err = document.getElementById("resetError");
    err.style.display = "none";
    try {
      const resp = await fetch("/vote/reset?password=" + encodeURIComponent(_adminPw) + "&archive=" + (archive ? "true" : "false"), {method: "POST"});
      if (!resp.ok) throw new Error("fail");
      const data = await resp.json();
      alert(data.archived_round
        ? "Round archived. Winner: " + (data.winner || "\\u2014")
        : "Round cleared.");
      window.location.reload();
    } catch(e) {
      err.style.display = "block";
      err.textContent = "Reset failed.";
    }
  }
  document.getElementById("resetArchiveBtn").addEventListener("click", function() { doReset(true); });
  document.getElementById("resetPlainBtn").addEventListener("click", function() { doReset(false); });

  document.getElementById("curationSuggestBtn").addEventListener("click", function() {
    document.querySelector('.tab-btn[data-tab="suggest"]').click();
  });

  loadSettings();
  loadBooks();
  initAdmin();
})();
</script>
</div><!-- /vote-content-area -->
"""
