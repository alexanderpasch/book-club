# Auto-extracted from Life's backend/main.py (book-vote body).
_BOOK_VOTE_BODY = """
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;0,700;1,300;1,400;1,600&family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=IM+Fell+English:ital@0;1&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Kalam:wght@400&display=swap" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='85'%3E%F0%9F%93%9A%3C/text%3E%3C/svg%3E">
<link rel="apple-touch-icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='85'%3E%F0%9F%93%9A%3C/text%3E%3C/svg%3E">
<header class="vote-mast">
  <div class="vm-top">
    <div class="vm-eyebrow"><span class="vm-rule"></span>ATX Book Club<span class="vm-rule"></span></div>
    <h1 class="vm-title">Vote for our next read</h1>
    <svg class="vm-orn" viewBox="0 0 220 14" aria-hidden="true"><g fill="none" stroke="#c99b4e" stroke-width="1"><path d="M4 7 H84"/><path d="M136 7 H216"/><path d="M84 7 c6 -6 12 -6 16 0 c-4 6 -10 6 -16 0"/><path d="M136 7 c-6 -6 -12 -6 -16 0 c4 6 10 6 16 0"/></g><path d="M110 1 l5 6 l-5 6 l-5 -6 z" fill="#e2c27f"/><circle cx="4" cy="7" r="1.6" fill="#e2c27f"/><circle cx="216" cy="7" r="1.6" fill="#e2c27f"/></svg>
    <p class="vm-sub">Rank your top four books. A veto is optional.</p>
  </div>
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
  }
  body {
    background: linear-gradient(180deg, #ede4d4 0%, #f5efe6 40%, #faf7f2 100%) !important;
    color: var(--text) !important;
  }
  .card {
    background: rgba(255, 251, 245, 0.97) !important;
    border: 1px solid rgba(139, 100, 60, 0.12) !important;
    box-shadow: 0 4px 24px rgba(44, 24, 16, 0.06), 0 1px 3px rgba(44, 24, 16, 0.04) !important;
  }
  .shell { max-width: 920px; }

  /* ── Masthead: compact, walnut like the ballot below it ── */
  .card { overflow: hidden !important; padding: 0 !important; }
  .vote-mast {
    position: relative; text-align: center; color: #f1e6cf;
    background-color: #1b110b;
    background-image: radial-gradient(90% 120% at 50% 0%, rgba(176,110,52,.30) 0%, transparent 65%),
                      repeating-linear-gradient(90deg, rgba(255,255,255,.018) 0 2px, transparent 2px 9px);
    border-bottom: 1px solid rgba(226,194,127,.35);
  }
  .vote-mast::before {
    content: ""; position: absolute; left: 14px; right: 14px; top: 10px; height: 5px;
    border-top: 1px solid rgba(226,194,127,.55); border-bottom: 1px solid rgba(226,194,127,.25);
  }
  .vm-top { padding: 26px 20px 12px; }
  .vm-eyebrow {
    display: flex; align-items: center; justify-content: center; gap: 12px;
    font-family: 'EB Garamond', Georgia, serif; font-size: 12px; letter-spacing: .28em; text-transform: uppercase;
    color: #d9b878;
  }
  .vm-rule { display: block; width: 28px; height: 1px; background: linear-gradient(90deg, transparent, #d9b878); }
  .vm-rule:last-child { background: linear-gradient(90deg, #d9b878, transparent); }
  .vote-mast h1.vm-title {
    margin: 6px 0 0; color: #f3dca6 !important;
    background: linear-gradient(180deg, #fbecc4 20%, #e2c27f 60%, #b98d45); -webkit-background-clip: text; background-clip: text;
    -webkit-text-fill-color: transparent; text-shadow: none; font-family: 'IM Fell English', 'Cormorant Garamond', Georgia, serif;
    font-weight: 400; font-size: clamp(1.75rem, 5.2vw, 2.4rem); line-height: 1.1; letter-spacing: .005em;
  }
  .vm-orn { display: block; width: 200px; height: 13px; margin: 4px auto 6px; }
  .vote-mast::after {
    content: ""; position: absolute; left: 14px; right: 14px; bottom: 6px; height: 4px; pointer-events: none;
    border-top: 1px solid rgba(226,194,127,.25); border-bottom: 1px solid rgba(226,194,127,.5);
  }
  .vm-sub { margin: 0; font-family: 'EB Garamond', Georgia, serif; font-size: 16px; color: #cdbb98; }
  .vote-mast .tabs { justify-content: center; border-bottom: 0; padding: 0 8px 12px; }
  .vote-mast .tab-btn { color: #bfa983; font-family: 'EB Garamond', Georgia, serif; font-size: 16px; letter-spacing: .02em; font-weight: 500; padding: 10px 16px 11px; }
  .vote-mast .tab-btn:hover { color: #f3dca6; }
  .vote-mast .tab-btn.active { color: #f3dca6; border-bottom-color: #e2c27f; }
  .vote-mast .tabs > :first-child { margin-left: auto; }
  .vote-mast .tabs > :last-child { margin-right: auto; }
  .vote-mast .tab-admin-btn { margin-left: 0; }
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
    font-family: 'Libre Baskerville', Georgia, serif;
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
    font-family: 'Libre Baskerville', Georgia, serif;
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
    font-family: 'Libre Baskerville', Georgia, serif;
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
    text-align: center; font-family: 'Libre Baskerville', Georgia, serif; font-style: italic;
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
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-style: normal;
    border: 1px solid rgba(139, 100, 60, 0.10);
    transition: all .2s;
  }
  .book-badge.ranked-badge {
    font-style: normal; font-size: 12px; font-weight: 700;
    font-family: 'Libre Baskerville', Georgia, serif;
    letter-spacing: 0.02em;
    border-color: transparent;
  }
  .book-item.rank-1 .book-badge { background: linear-gradient(145deg, rgba(184,134,11,.18), rgba(184,134,11,.08)); color: #7a5c00; border-color: rgba(184,134,11,.2); }
  .book-item.rank-2 .book-badge { background: linear-gradient(145deg, rgba(139,134,130,.15), rgba(139,134,130,.06)); color: #5c5855; border-color: rgba(139,134,130,.18); }
  .book-item.rank-3 .book-badge { background: linear-gradient(145deg, rgba(160,82,45,.15), rgba(160,82,45,.06)); color: #8b4513; border-color: rgba(160,82,45,.18); }
  .book-item.rank-4 .book-badge { background: linear-gradient(145deg, rgba(91,106,191,.14), rgba(91,106,191,.05)); color: #4a5499; border-color: rgba(91,106,191,.18); }
  .book-item.vetoed .book-badge  { background: linear-gradient(145deg, rgba(192,57,43,.14), rgba(192,57,43,.05)); color: #a32e22; border-color: rgba(192,57,43,.18); font-style: normal; }

  .book-info { flex: 1; min-width: 0; }
  .book-title { font-weight: 600; font-size: 15px; color: var(--text); font-family: 'Libre Baskerville', Georgia, serif; line-height: 1.35; }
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
    font-family: 'Libre Baskerville', Georgia, serif;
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
    font-family: 'Libre Baskerville', Georgia, serif;
    letter-spacing: 0.02em;
  }
  .vote-summary .slot { display: flex; gap: 10px; align-items: center; margin: 8px 0; font-size: 14px; }
  .vote-summary .slot-label {
    color: var(--muted); min-width: 85px;
    font-family: 'Libre Baskerville', Georgia, serif; font-size: 13px;
  }
  .vote-summary .slot-value { color: var(--text); font-weight: 500; }
  .vote-submit {
    margin-top: 22px; width: 100%; padding: 14px; border-radius: 10px;
    background: var(--accent); color: #faf7f2; font-weight: 700; font-size: 15px;
    border: none; cursor: pointer; transition: all .25s;
    font-family: 'Libre Baskerville', Georgia, serif; letter-spacing: 0.03em;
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
    font-family: 'Libre Baskerville', Georgia, serif;
  }
  .result-rank.r1 { background: linear-gradient(145deg, rgba(184,134,11,.18), rgba(184,134,11,.08)); color: #7a5c00; }
  .result-rank.r2 { background: linear-gradient(145deg, rgba(139,134,130,.15), rgba(139,134,130,.06)); color: #5c5855; }
  .result-rank.r3 { background: linear-gradient(145deg, rgba(160,82,45,.15), rgba(160,82,45,.06)); color: #8b4513; }
  .result-book { flex: 1; font-weight: 600; font-size: 15px; font-family: 'Libre Baskerville', Georgia, serif; }
  .result-score { font-size: 13px; color: var(--muted); }
  .result-bar-wrap { width: 100px; height: 6px; background: var(--border); border-radius: 3px; overflow: hidden; }
  .result-bar { height: 100%; background: var(--accent); border-radius: 3px; transition: width .4s; }
  .results-empty {
    color: var(--muted); font-size: 15px; margin-top: 24px; text-align: center; padding: 40px;
    font-family: 'Libre Baskerville', Georgia, serif; font-style: italic;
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
    font-family: 'Libre Baskerville', Georgia, serif;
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
    font-family: 'Libre Baskerville', Georgia, serif;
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
    font-family: 'Libre Baskerville', Georgia, serif;
  }
  .top-card.gold .top-label   { color: #8b6914; }
  .top-card.silver .top-label { color: #6b6560; }
  .top-card.bronze .top-label { color: #7a3e1e; }
  .top-card .top-book { font-size: 20px; font-weight: 600; color: var(--text); font-family: 'Cormorant Garamond', Georgia, serif; line-height: 1.3; }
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
    font-family: 'Libre Baskerville', Georgia, serif;
  }
  /* Awaiting votes section */
  .awaiting-block {
    margin-top: 16px; padding: 16px 20px; border-radius: 12px;
    background: rgba(139, 100, 60, 0.04); border: 1px solid rgba(139, 100, 60, 0.12);
  }
  .awaiting-label {
    font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em;
    color: var(--muted); font-family: 'Libre Baskerville', Georgia, serif;
    margin-bottom: 8px;
  }
  .awaiting-names {
    font-size: 14px; color: #6b5344;
    font-family: 'Libre Baskerville', Georgia, serif;
    font-style: italic; line-height: 1.7;
  }

  .dl-block {
    margin-top: 32px; padding: 22px 24px; border-radius: 14px;
    background: var(--panel); border: 1px solid var(--border);
  }
  .dl-block h3 {
    margin: 0 0 12px; font-size: 14px; color: var(--accent);
    font-family: 'Libre Baskerville', Georgia, serif;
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
    font-family: 'Libre Baskerville', Georgia, serif;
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
    font-family: 'Libre Baskerville', Georgia, serif;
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
    font-family: 'Libre Baskerville', Georgia, serif;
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
    font-family: 'Libre Baskerville', Georgia, serif;
    font-size: 12px; color: var(--accent); cursor: pointer;
    background: none; border: none; text-decoration: underline;
    text-underline-offset: 3px;
  }
  .add-card-form {
    display: none; margin-top: 12px; text-align: left;
  }
  .add-card-form.open { display: block; }
  .add-card-prompt {
    font-family: 'Libre Baskerville', Georgia, serif;
    font-size: 13px; color: var(--muted); font-style: italic;
    margin-bottom: 10px; line-height: 1.6;
  }
  .add-card-form textarea {
    width: 100%; min-height: 68px; padding: 12px 14px; border-radius: 10px; box-sizing: border-box;
    border: 1px solid var(--border); background: #faf8f4; color: var(--text);
    font-size: 14px; font-family: 'Libre Baskerville', Georgia, serif;
    resize: vertical; outline: none; transition: border-color .2s;
  }
  .add-card-form textarea:focus { border-color: var(--accent); }
  .add-card-form .char-count {
    font-size: 11px; color: var(--muted); text-align: right; margin-top: 4px;
  }
  .add-card-actions { display: flex; gap: 8px; margin-top: 10px; justify-content: flex-end; }
  .add-card-actions button {
    padding: 8px 18px; border-radius: 8px; font-size: 13px; cursor: pointer;
    font-family: 'Libre Baskerville', Georgia, serif; border: 1px solid var(--border);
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
    font-family: 'Libre Baskerville', Georgia, serif; font-size: 13px;
    font-weight: 700; color: var(--accent); letter-spacing: .04em;
  }
  .admin-section {
    margin-top: 22px; padding: 20px; border-radius: 14px;
    background: var(--panel); border: 1px solid var(--border);
  }
  .admin-h3 {
    margin: 0 0 14px; font-size: 15px; color: var(--accent);
    font-family: 'Libre Baskerville', Georgia, serif; letter-spacing: .02em;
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
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 26px; color: var(--accent); margin-bottom: 8px;
  }
  .curation-notice p { font-size: 14px; color: var(--muted); font-style: italic; margin: 0 0 16px; }

  /* Suggest tab */
  .name-field + .name-field { margin-top: 14px; }
  .suggest-intro {
    font-family: 'Libre Baskerville', Georgia, serif; font-style: italic;
    font-size: 13px; color: var(--muted); line-height: 1.7; margin: 24px 4px 0;
    text-align: center;
  }

  /* History tab */
  .history-winner {
    font-size: 14px; color: var(--text); margin: 6px 0 10px;
    font-family: 'Libre Baskerville', Georgia, serif;
  }
  .history-detail { margin-top: 12px; }

  /* Status chips (admin) */
  .chip {
    display: inline-block; font-size: 11px; font-weight: 700; font-style: normal;
    padding: 3px 12px; border-radius: 999px; letter-spacing: .02em;
  }
  .chip.open { color: #3f7a4b; background: rgba(63,122,75,.10); border: 1px solid rgba(63,122,75,.28); }
  .chip.closed { color: #b23a34; background: rgba(178,58,52,.09); border: 1px solid rgba(178,58,52,.28); }

  /* ── The bookshop (Vote tab) ─────────────────────────────
     Walnut case for the books, cream paper for a book's pages and the ballot.
     Cloth colours per book come from CLOTH in the script. */
  .bs-shop {
    --walnut: #1b110b; --walnut-2: #2a1a10; --brass: #e2c27f; --brass-2: #f3dca6;
    --brass-line: rgba(226,194,127,.45); --paper: #f6eedd; --paper-ink: #2b211a;
    --paper-muted: #6b5440; --paper-line: #d8c7a6; --green: #2f4a3a; --oxblood: #7a2418;
    position: relative; margin: 0 -28px 0; color: #f1e6cf;
    font-family: 'EB Garamond', 'Libre Baskerville', Georgia, serif;
    background-color: var(--walnut);
    background-image: repeating-linear-gradient(90deg, rgba(255,255,255,.018) 0 2px, transparent 2px 9px),
                      radial-gradient(120% 60% at 50% 0%, #3a2416 0%, var(--walnut) 70%);
    border-radius: 0 0 14px 14px; overflow: hidden;
  }
  .bs-shop button { font-family: inherit; cursor: pointer; -webkit-tap-highlight-color: transparent; }
  .bs-shop button:focus-visible, .bs-shop input:focus-visible, .bs-shop select:focus-visible { outline: 2px solid var(--brass); outline-offset: 2px; }
  .bs-screen { display: none; padding: 28px 20px 26px; }
  .bs-screen.on { display: block; }
  .bs-fell { font-family: 'IM Fell English', 'Cormorant Garamond', Georgia, serif; }
  .bs-h2 { font-family: 'IM Fell English', Georgia, serif; font-weight: 400; font-size: 34px; line-height: 1.05; color: var(--brass-2); margin: 0; }
  .bs-sub { font-size: 17px; line-height: 1.45; color: #cdbb98; margin: 6px 0 0; }
  .bs-btn {
    min-height: 48px; padding: 0 22px; border-radius: 24px; font-size: 17px;
    border: 1px solid var(--brass-line); background: transparent; color: var(--brass-2);
  }
  .bs-btn:hover { background: rgba(226,194,127,.10); }
  .bs-btn.solid { background: var(--brass); border-color: var(--brass); color: #24150c; font-weight: 600; }
  .bs-btn.solid:hover { background: var(--brass-2); }
  .bs-btn[disabled] { opacity: .45; cursor: default; }

  /* Bookcase: a carved library case. Crown with pediment and cartouche,
     gilt bands, fluted pilasters with capitals, tooled back panel, a picture
     light, shelves with carved aprons. Books lie flat so titles read across. */
  .bs-case { margin: 22px 0 0; position: relative; filter: drop-shadow(0 22px 26px rgba(0,0,0,.6)); }
  .bs-crown { position: relative; margin: 0 -10px; padding-top: 70px; }
  .bs-pediment { position: absolute; left: 50%; top: 0; transform: translateX(-50%); width: min(340px, 86%); height: auto; display: block; }
  .bs-bands {
    position: relative; height: 50px; border-radius: 2px;
    background:
      linear-gradient(180deg, #f3dca6 0 1px, #b8893f 1px 3px, transparent 3px) 0 0 / 100% 3px no-repeat,
      linear-gradient(180deg, #5a3820, #2c1a0d) 0 3px / 100% 7px no-repeat,
      radial-gradient(ellipse 4.5px 6px at 50% 55%, #e9cd8d 0 45%, #9c7436 55%, transparent 62%) 0 10px / 14px 14px repeat-x,
      linear-gradient(180deg, #24150b, #3a2313) 0 10px / 100% 14px no-repeat,
      linear-gradient(180deg, #d6b36d 0 1px, transparent 1px) 0 24px / 100% 1px no-repeat,
      repeating-linear-gradient(90deg, #7a4f2c 0 8px, #1d1108 8px 12px) 0 26px / 100% 9px no-repeat,
      linear-gradient(180deg, #6b4426 0 2px, #3a2313 2px 9px, #f3dca6 9px 10px, #b8893f 10px 12px, #2c1a0d 12px) 0 35px / 100% 15px no-repeat;
    box-shadow: 0 6px 10px rgba(0,0,0,.45);
  }
  .bs-case-body {
    position: relative; padding: 24px 34px 6px;
    background:
      radial-gradient(70% 38% at 50% 0%, rgba(255,214,140,.30), rgba(255,190,110,.08) 55%, transparent 75%),
      repeating-linear-gradient(45deg, transparent 0 21px, rgba(214,179,109,.07) 21px 22px),
      repeating-linear-gradient(-45deg, transparent 0 21px, rgba(214,179,109,.07) 21px 22px),
      linear-gradient(180deg, #2a1410, #1a0d09 60%, #140a07);
    box-shadow: inset 0 12px 22px rgba(0,0,0,.75), inset 0 -10px 18px rgba(0,0,0,.5);
  }
  .bs-lamp {
    position: absolute; left: 50%; top: 0; transform: translateX(-50%); width: 120px; height: 9px; border-radius: 0 0 6px 6px;
    background: linear-gradient(180deg, #f3dca6, #a37a37 60%, #6d5124);
    box-shadow: 0 6px 18px 6px rgba(255,205,130,.28);
  }
  .bs-pilaster { position: absolute; top: -2px; bottom: 0; width: 24px; display: flex; flex-direction: column; }
  .bs-pilaster.l { left: 0; } .bs-pilaster.r { right: 0; }
  .bs-pilaster .cap {
    height: 30px; flex-shrink: 0; margin: 0 -3px;
    background:
      radial-gradient(circle at 18% 70%, #f3dca6 0 2px, #9c7436 2.5px 4px, transparent 4.5px),
      radial-gradient(circle at 82% 70%, #f3dca6 0 2px, #9c7436 2.5px 4px, transparent 4.5px),
      linear-gradient(180deg, #f3dca6 0 1px, #b8893f 1px 3px, #4a2d18 3px 7px, #d6b36d 7px 8px, #3a2313 8px 22px, #b8893f 22px 24px, #5a3820 24px);
  }
  .bs-pilaster .shaft {
    flex: 1;
    background:
      linear-gradient(90deg, #2c1a0d 0 2px, transparent 2px calc(100% - 2px), #2c1a0d calc(100% - 2px)),
      repeating-linear-gradient(90deg, #6b4426 0 1px, #3a2313 1px 3px, #8a5a33 3px 4px, #4a2d18 4px 5px);
    box-shadow: inset 0 0 0 1px rgba(214,179,109,.35);
  }
  .bs-pilaster .base { height: 18px; flex-shrink: 0; margin: 0 -3px; background: linear-gradient(180deg, #b8893f 0 2px, #5a3820 2px 8px, #d6b36d 8px 9px, #2c1a0d 9px); }
  .bs-plinth {
    position: relative; height: 34px; margin: 0 -10px; border-radius: 0 0 3px 3px;
    background:
      linear-gradient(180deg, #f3dca6 0 1px, #b8893f 1px 3px, #3a2313 3px 6px, transparent 6px) 0 0 / 100% 6px no-repeat,
      radial-gradient(circle at 50% 50%, #f3dca6 0 2px, #b8893f 2.5px 4px, #3a2313 4.5px 5.5px, transparent 6px) 0 8px / 26px 16px repeat-x,
      linear-gradient(180deg, #2c1a0d 0 6px, #4a2d18 6px 24px, #8a5a33 24px 26px, #2c1a0d 26px 30px, #6b4426 30px);
  }
  .bs-shelves { margin: 0; display: flex; flex-direction: column; gap: 30px; }
  .bs-shelf-row { position: relative; display: flex; justify-content: center; align-items: flex-end; gap: 18px; padding: 0 2px 15px; }
  .bs-shelf-row::before {
    content: ""; position: absolute; left: -10px; right: -10px; bottom: 0; height: 15px;
    background: linear-gradient(180deg, #f3dca6 0 1px, #b8893f 1px 3px, #8a5a33 3px 5px, #5a3820 5px 11px, #2c1a0d 11px);
    box-shadow: 0 3px 0 rgba(0,0,0,.35);
  }
  .bs-shelf-row::after {
    content: ""; position: absolute; left: -4px; right: -4px; bottom: -11px; height: 11px;
    background: radial-gradient(circle at 50% 0, #4a2d18 0 9px, #b8893f 9px 10px, transparent 10.5px) 0 0 / 22px 11px repeat-x;
  }
  .bs-stack { flex: 1 1 0; max-width: 430px; display: flex; flex-direction: column; align-items: center; }
  .bs-spine {
    position: relative; border: 0; border-radius: 3px 2px 2px 3px; padding: 0 12px 0 10px;
    display: flex; flex-direction: row; align-items: center; gap: 10px; text-align: left;
    background-image:
      linear-gradient(180deg, rgba(255,255,255,.16), rgba(255,255,255,.03) 30%, rgba(0,0,0,0) 55%, rgba(0,0,0,.32)),
      linear-gradient(90deg, rgba(0,0,0,.25), transparent 6%, transparent 94%, rgba(0,0,0,.25));
    box-shadow: 0 1px 0 rgba(0,0,0,.65), inset 0 1px 0 rgba(255,255,255,.08);
    transition: transform .25s ease;
  }
  .bs-spine:hover, .bs-spine:focus-visible { transform: translateX(10px); }
  .bs-spine .band {
    align-self: stretch; margin: 5px 0; width: 8px; flex-shrink: 0; border-radius: 2px;
    border-left: 1px solid #d6b36d; border-right: 1px solid #d6b36d;
    background: linear-gradient(90deg, rgba(0,0,0,.3), rgba(255,255,255,.15), rgba(0,0,0,.3));
    box-shadow: 2px 0 0 -1px rgba(214,179,109,.5), -2px 0 0 -1px rgba(214,179,109,.5);
  }
  .bs-spine .t {
    flex: 1; min-width: 0; align-self: stretch; display: flex; align-items: center;
    font-family: 'IM Fell English', Georgia, serif; font-size: 16px; line-height: 1.1;
    white-space: nowrap; overflow: hidden; padding: 0 9px;
    border-left: 1px solid rgba(214,179,109,.55); border-right: 1px solid rgba(214,179,109,.55);
    background: rgba(0,0,0,.16); margin: 4px 0;
  }
  .bs-spine .a { font-size: 11px; letter-spacing: .1em; text-transform: uppercase; opacity: .9; white-space: nowrap; flex-shrink: 0; overflow: hidden; max-width: 34%; }
  .bs-tag {
    position: absolute; left: -12px; top: 50%; transform: translateY(-50%); width: 26px; height: 26px; border-radius: 50%;
    color: #fff; font-size: 12px; font-weight: 700; display: flex; align-items: center; justify-content: center;
    border: 2px solid #e2c27f; box-shadow: 0 2px 4px rgba(0,0,0,.6); z-index: 2;
  }
  .bs-floor-actions { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 26px; }

  /* Tray of bookmarks, kept at the bottom of the screen while browsing */
  .bs-tray {
    position: sticky; bottom: 0; z-index: 5; margin: 26px -20px -26px; padding: 12px 16px 16px;
    background: #f3ecdc; border-top: 1px solid #c9b98f; box-shadow: 0 -10px 24px rgba(0,0,0,.25); color: var(--paper-ink);
  }
  .bs-slots { display: flex; gap: 6px; }
  .bs-slot {
    flex: 1; min-width: 0; height: 44px; border-radius: 4px; border: 1px dashed #a99470; color: #6b5a40;
    display: flex; flex-direction: column; align-items: center; justify-content: center; font-size: 12px; line-height: 1.1;
    text-align: center; padding: 0 3px; overflow: hidden;
  }
  .bs-slot b { font-size: 13px; }
  .bs-slot span { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 100%; }
  .bs-slot.filled { border-style: solid; color: #fff; }
  .bs-tray .bs-btn { width: 100%; margin-top: 10px; border: 0; background: var(--green); color: #f3ecdc; font-weight: 600; }

  /* Book view */
  .bs-bar { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
  .bs-bar .bs-btn { min-height: 44px; padding: 0 14px; font-size: 16px; }
  .bs-nav { display: flex; align-items: center; gap: 6px; color: #cdbb98; font-size: 15px; }
  .bs-round { width: 44px; height: 44px; border-radius: 22px; border: 1px solid var(--brass-line); background: transparent; color: var(--brass-2); font-size: 20px; line-height: 1; }
  .bs-stage { max-width: 520px; margin: 16px auto 0; }
  .bs-leaf {
    position: relative; min-height: 470px; border-radius: 3px 8px 8px 3px; background: var(--paper); color: var(--paper-ink);
    box-shadow: -6px 0 0 #dcccae, -9px 2px 0 #c9b58f, 0 24px 40px rgba(0,0,0,.55);
    transform-origin: left center; display: flex; flex-direction: column; overflow: hidden; touch-action: pan-y;
  }
  .bs-leaf.fwd { animation: bsFwd .5s cubic-bezier(.2,.7,.2,1); }
  .bs-leaf.back { animation: bsBack .5s cubic-bezier(.2,.7,.2,1); }
  .bs-page { flex: 1; padding: 28px 24px 26px; display: flex; flex-direction: column; gap: 14px; }
  .bs-kicker { font-family: 'IM Fell English', Georgia, serif; font-style: italic; font-size: 16px; color: #7a5a3a; }
  .bs-page h3 { margin: 0; font-family: 'IM Fell English', Georgia, serif; font-weight: 400; font-size: 29px; line-height: 1.1; }
  .bs-page p { margin: 0; font-size: 19px; line-height: 1.5; }
  .bs-cover {
    flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px;
    padding: 30px 24px; text-align: center; box-shadow: inset 14px 0 18px -10px rgba(0,0,0,.45);
    background-image: repeating-linear-gradient(0deg, rgba(255,255,255,.03) 0 1px, transparent 1px 3px);
  }
  .bs-cover .rule { width: 120px; height: 5px; border-top: 1px solid currentColor; border-bottom: 1px solid currentColor; opacity: .7; }
  .bs-cover .ct { font-family: 'IM Fell English', Georgia, serif; font-size: 36px; line-height: 1.05; }
  .bs-cover .cs { font-size: 16px; font-style: italic; opacity: .9; }
  .bs-cover .ca { font-style: italic; font-size: 19px; }
  .bs-cover .ck { font-size: 15px; opacity: .85; }
  .bs-cover img { max-width: 72%; max-height: 300px; border-radius: 2px 4px 4px 2px; box-shadow: 0 14px 28px rgba(0,0,0,.45); display: none; }
  .bs-cover.has-img img { display: block; }
  .bs-cover.has-img .rule, .bs-cover.has-img .ct, .bs-cover.has-img .cs { display: none; }
  .bs-facts { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 8px; border-top: 1px solid var(--paper-line); padding-top: 14px; }
  .bs-facts .n { font-family: 'IM Fell English', Georgia, serif; font-size: 25px; line-height: 1.1; }
  .bs-facts .l { font-size: 14px; color: var(--paper-muted); }
  .bs-length { display: flex; flex-direction: column; gap: 6px; }
  .bs-length .l { font-size: 14px; color: var(--paper-muted); }
  .bs-length .track { height: 10px; background: #e6dcc6; border-radius: 5px; overflow: hidden; }
  .bs-length .fill { height: 10px; background: var(--green); border-radius: 5px; }
  .bs-more { font-size: 16px; color: var(--green); }
  .bs-tally { display: flex; gap: 6px; font-size: 14px; }
  .bs-tally span { padding: 3px 9px; border-radius: 3px; }
  .bs-tally .f { background: #dbe7d8; color: var(--green); }
  .bs-tally .x { background: #f2d9d3; color: var(--oxblood); }
  .bs-notice { margin: 0; display: flex; flex-direction: column; gap: 4px; }
  .bs-notice blockquote { margin: 0; font-style: italic; font-size: 18px; line-height: 1.42; }
  .bs-notice.against blockquote { color: #6d2216; }
  .bs-notice.para blockquote { font-style: normal; }
  .bs-notice figcaption { font-size: 14px; color: var(--paper-muted); }
  .bs-notice figcaption a { color: inherit; }
  .bs-divider { height: 1px; background: var(--paper-line); }
  .bs-empty { font-size: 17px; font-style: italic; color: var(--paper-muted); }
  .bs-hand { font-family: 'Kalam', 'Comic Sans MS', cursive; color: #2a3a8a; }
  .bs-note-by { font-size: 13px; color: var(--paper-muted); }
  .bs-ifs { display: flex; flex-direction: column; gap: 8px; font-size: 18px; line-height: 1.4; }
  .bs-ifs b.y { color: var(--green); }
  .bs-ifs b.n { color: var(--oxblood); }
  .bs-dots { display: flex; justify-content: center; gap: 8px; margin: 14px 0 0; }
  .bs-dots span { width: 8px; height: 8px; border-radius: 4px; background: rgba(226,194,127,.3); }
  .bs-dots span.on { background: var(--brass); }
  .bs-turns { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 12px; }
  .bs-marks { margin-top: 16px; padding: 12px 14px 14px; border-radius: 8px; background: #f3ecdc; color: var(--paper-ink); }
  .bs-marks .lbl { font-size: 15px; margin-bottom: 8px; color: #3b3022; }
  .bs-marks .row { display: grid; grid-template-columns: repeat(5, minmax(0,1fr)); gap: 8px; }
  .bs-rib { min-height: 50px; border-radius: 6px; border: 1px solid; background: #fffdf6; font-size: 15px; font-weight: 600; }

  /* Compare */
  .bs-paper { background: var(--paper); color: var(--paper-ink); border-radius: 4px; padding: 18px 16px; box-shadow: 0 20px 40px rgba(0,0,0,.5); }
  .bs-pick2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin: 18px 0 14px; }
  .bs-pick2 select {
    min-height: 46px; width: 100%; border-radius: 6px; border: 1px solid var(--brass-line); background: var(--walnut-2);
    color: var(--brass-2); font-family: inherit; font-size: 16px; padding: 0 8px;
  }
  .bs-cmp { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 16px; line-height: 1.35; }
  .bs-cmp th { text-align: left; font-family: 'IM Fell English', Georgia, serif; font-weight: 400; font-size: 20px; padding: 0 6px 10px; vertical-align: bottom; }
  .bs-cmp td { padding: 9px 6px; border-top: 1px solid var(--paper-line); vertical-align: top; }
  .bs-cmp td.k { grid-column: 1 / -1; }
  .bs-cmp tr.k td { padding: 12px 6px 2px; border-top: 0; font-size: 13px; letter-spacing: .06em; text-transform: uppercase; color: var(--paper-muted); }
  .bs-cmp tr.k + tr td { border-top: 0; }
  .bs-cmp em { font-style: italic; }
  .bs-cmp .src { display: block; font-size: 13px; color: var(--paper-muted); margin-top: 3px; }

  /* Counter */
  .bs-slip { margin-top: 18px; transform: rotate(-.5deg); display: flex; flex-direction: column; gap: 10px; }
  .bs-slip h3 { margin: 0; text-align: center; font-family: 'IM Fell English', Georgia, serif; font-weight: 400; font-size: 25px; }
  .bs-slip .how { margin: 0; text-align: center; font-size: 15px; line-height: 1.45; color: var(--paper-muted); }
  .bs-line { display: flex; align-items: center; gap: 8px; border-top: 1px dashed #c3ad88; padding-top: 10px; }
  .bs-line .rib { width: 24px; height: 38px; flex-shrink: 0; color: #fff; font-size: 12px; font-weight: 700; display: flex; justify-content: center; padding-top: 6px; box-sizing: border-box; clip-path: polygon(0 0, 100% 0, 100% 100%, 50% 80%, 0 100%); }
  .bs-line .tt { flex: 1; min-width: 0; font-size: 18px; line-height: 1.25; }
  .bs-line .tt.none { font-style: italic; color: var(--paper-muted); font-size: 16px; }
  .bs-line button { width: 42px; height: 42px; border-radius: 21px; border: 1px solid #c3ad88; background: transparent; color: var(--paper-ink); font-size: 17px; flex-shrink: 0; }
  .bs-sign-name { display: flex; flex-direction: column; gap: 6px; font-size: 15px; color: var(--paper-muted); border-top: 1px solid #c3ad88; padding-top: 12px; margin-top: 4px; }
  .bs-sign-name input {
    min-height: 48px; border: 0; border-bottom: 1px solid #7a5a3a; background: transparent; border-radius: 0;
    font-family: 'IM Fell English', Georgia, serif; font-size: 23px; color: var(--paper-ink); padding: 0 4px; outline: none;
  }
  .bs-cast { margin-top: 18px; display: flex; flex-direction: column; gap: 10px; }
  .bs-cast .vote-toast { margin-top: 0; }
  .bs-cast .name-error { color: #f0b6aa; }

  @keyframes bsGlow { from { opacity: .6; } to { opacity: 1; } }
  @keyframes bsFwd { from { transform: perspective(1400px) rotateY(-80deg); opacity: .35; } to { transform: none; opacity: 1; } }
  @keyframes bsBack { from { transform: perspective(1400px) rotateY(80deg); opacity: .35; } to { transform: none; opacity: 1; } }
  @media (prefers-reduced-motion: reduce) { .bs-shop * { animation: none !important; transition: none !important; } }
  @media (max-width: 600px) {
    .bs-shop { margin-left: -20px; margin-right: -20px; }
    .bs-screen { padding-left: 16px; padding-right: 16px; }
    .bs-tray { margin-left: -16px; margin-right: -16px; }
    .bs-h2 { font-size: 30px; }
  }

  .bf-section-title { margin: 14px 0 2px; font-family: 'Libre Baskerville', Georgia, serif; font-size: 13px; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); }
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

  <div class="bs-shop" id="bsShop" style="display:none">
    <!-- All books -->
    <section class="bs-screen" id="bsFloor" aria-label="All books">
      <h2 class="bs-h2">The books</h2>
      <p class="bs-sub">Tap a book for its details and reviews. Thicker books are longer reads.</p>
      <div class="bs-case">
        <div class="bs-crown">
          <svg class="bs-pediment" viewBox="0 0 340 92" aria-hidden="true">
            <defs>
              <linearGradient id="bsGilt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6e2ae"/><stop offset=".5" stop-color="#c99b4e"/><stop offset="1" stop-color="#8a6a32"/></linearGradient>
              <linearGradient id="bsWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b4426"/><stop offset="1" stop-color="#2c1a0d"/></linearGradient>
            </defs>
            <path d="M8 92 Q170 -4 332 92 L312 92 Q170 18 28 92 Z" fill="url(#bsWood)"/>
            <path d="M8 92 Q170 -4 332 92" fill="none" stroke="url(#bsGilt)" stroke-width="2"/>
            <path d="M28 92 Q170 18 312 92" fill="none" stroke="#b8893f" stroke-width="1"/>
            <g fill="none" stroke="url(#bsGilt)" stroke-width="2">
              <path d="M20 88 a8 8 0 1 1 8 -8 a5 5 0 1 1 -5 5 a2.5 2.5 0 1 1 2.5 -2.5"/>
              <path d="M320 88 a8 8 0 1 0 -8 -8 a5 5 0 1 0 5 5 a2.5 2.5 0 1 0 -2.5 -2.5"/>
            </g>
            <g fill="url(#bsGilt)">
              <ellipse cx="98" cy="64" rx="7" ry="3" transform="rotate(-28 98 64)"/><ellipse cx="88" cy="70" rx="7" ry="3" transform="rotate(-22 88 70)"/>
              <ellipse cx="78" cy="76" rx="7" ry="3" transform="rotate(-16 78 76)"/><ellipse cx="102" cy="74" rx="6" ry="2.6" transform="rotate(20 102 74)"/>
              <ellipse cx="92" cy="80" rx="6" ry="2.6" transform="rotate(14 92 80)"/>
              <ellipse cx="242" cy="64" rx="7" ry="3" transform="rotate(28 242 64)"/><ellipse cx="252" cy="70" rx="7" ry="3" transform="rotate(22 252 70)"/>
              <ellipse cx="262" cy="76" rx="7" ry="3" transform="rotate(16 262 76)"/><ellipse cx="238" cy="74" rx="6" ry="2.6" transform="rotate(-20 238 74)"/>
              <ellipse cx="248" cy="80" rx="6" ry="2.6" transform="rotate(-14 248 80)"/>
              <path d="M170 8 c5 7 7 12 0 20 c-7 -8 -5 -13 0 -20 z"/>
            </g>
            <ellipse cx="170" cy="60" rx="64" ry="27" fill="#2c1a0d" stroke="url(#bsGilt)" stroke-width="3"/>
            <ellipse cx="170" cy="60" rx="57" ry="21" fill="url(#bsGilt)"/>
            <ellipse cx="170" cy="60" rx="53" ry="18" fill="none" stroke="#7a5a26" stroke-width=".8"/>
            <text x="170" y="56" text-anchor="middle" font-family="'EB Garamond', Georgia, serif" font-size="9.5" letter-spacing="2.6" fill="#3a2313">THE BALLOT</text>
            <text x="170" y="71" text-anchor="middle" font-family="'IM Fell English', Georgia, serif" font-size="14" fill="#2a180c" id="bsCount"></text>
          </svg>
          <div class="bs-bands" aria-hidden="true"></div>
        </div>
        <div class="bs-case-body">
          <div class="bs-pilaster l" aria-hidden="true"><span class="cap"></span><span class="shaft"></span><span class="base"></span></div>
          <div class="bs-pilaster r" aria-hidden="true"><span class="cap"></span><span class="shaft"></span><span class="base"></span></div>
          <div class="bs-lamp" aria-hidden="true"></div>
          <div class="bs-shelves" id="bsShelves"></div>
        </div>
        <div class="bs-plinth" aria-hidden="true"></div>
      </div>
      <div class="bs-floor-actions">
        <button class="bs-btn" id="bsCompareBtn">Compare two books</button>
      </div>
      <div class="bs-tray">
        <div class="bs-slots" id="bsSlots"></div>
        <button class="bs-btn" id="bsToCounter">Review and submit</button>
      </div>
    </section>

    <!-- One book -->
    <section class="bs-screen" id="bsBook" aria-label="Book">
      <div class="bs-bar">
        <button class="bs-btn" id="bsBackToShelf">All books</button>
        <div class="bs-nav">
          <button class="bs-round" id="bsPrevBook" aria-label="Previous book">&lsaquo;</button>
          <span id="bsBookPos"></span>
          <button class="bs-round" id="bsNextBook" aria-label="Next book">&rsaquo;</button>
        </div>
      </div>
      <div class="bs-stage">
        <div class="bs-leaf" id="bsLeaf" aria-live="polite"></div>
        <div class="bs-dots" id="bsDots"></div>
        <div class="bs-turns">
          <button class="bs-btn" id="bsTurnBack">Previous page</button>
          <button class="bs-btn" id="bsTurnNext">Next page</button>
        </div>
        <div class="bs-marks">
          <div class="lbl" id="bsMarksLabel">Rank this book</div>
          <div class="row" id="bsMarks"></div>
        </div>
      </div>
    </section>

    <!-- Two books side by side -->
    <section class="bs-screen" id="bsCompare" aria-label="Compare two books">
      <div class="bs-bar">
        <h2 class="bs-h2">Compare</h2>
        <button class="bs-btn" id="bsCompareBack">All books</button>
      </div>
      <div class="bs-pick2">
        <select id="bsCmpA" aria-label="First book"></select>
        <select id="bsCmpB" aria-label="Second book"></select>
      </div>
      <div class="bs-paper"><table class="bs-cmp" id="bsCmpTable"></table></div>
    </section>

    <!-- Your ballot -->
    <section class="bs-screen" id="bsCounter" aria-label="Your ballot">
      <div class="bs-bar">
        <h2 class="bs-h2">Your ballot</h2>
        <button class="bs-btn" id="bsCounterBack">All books</button>
      </div>
      <div class="bs-paper bs-slip">
        <h3>Order of preference</h3>
        <p class="how">Your 1st choice counts most. If it&rsquo;s knocked out, your vote moves to your 2nd, and so on. A veto works against one book.</p>
        <div id="bsSlipLines"></div>
        <label class="bs-sign-name">Your name
          <input type="text" id="displayName" placeholder="Your name" autocomplete="name">
        </label>
      </div>
      <div class="bs-cast">
        <button class="bs-btn solid" id="submitBtn">Submit vote</button>
        <div class="name-error" id="nameError"></div>
        <div class="vote-toast" id="toast"></div>
      </div>
    </section>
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
        <label class="bf-label" for="bfPraise">Critics for &mdash; one per line: quote | critic, publication | link</label>
        <textarea id="bfPraise" class="bf-lines" placeholder="Hugely ambitious, unmistakably brilliant. | Janet Maslin, The New York Times | https://..."></textarea>
        <label class="bf-label" for="bfCrit">Critics against &mdash; same format. Start a line with ~ for a summary instead of a quote.</label>
        <textarea id="bfCrit" class="bf-lines" placeholder="The book suffers from hyperactive narrative. | Phyllis Rose, The Chronicle of Higher Education"></textarea>
        <label class="bf-label" for="bfNote">Our take (the club&rsquo;s own note)</label>
        <textarea id="bfNote" placeholder="What reading it is like, and who will enjoy it."></textarea>
        <div class="bf-pair">
          <input id="bfGood" placeholder="Pick it if... (you like big ideas)">
          <input id="bfSkip" placeholder="Pass if... (you want a short read)">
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
        <thead><tr><th>Voter</th><th>1st</th><th>2nd</th><th>3rd</th><th>4th</th><th>Veto</th><th></th></tr></thead>
        <tbody id="adminBallotBody"></tbody>
      </table>
      <div class="results-empty" id="adminBallotEmpty" style="display:none">No votes yet.</div>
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
(function(){
  // Books come from the DB (see /vote/books); admins manage them in the Admin tab.
  var BOOKS = [];
  var MIN_BOOKS = 5;  // 4 ranks + a veto need at least this many candidates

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
      // Shuffle books so order is different for each visitor
      for (let i = BOOKS.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [BOOKS[i], BOOKS[j]] = [BOOKS[j], BOOKS[i]];
      }
    } catch(e) { BOOKS = []; }
    // Indexes shift on reload, so any in-progress selections reset with them
    state.ranks = [null, null, null, null];
    state.veto = null;
    render();
    if (adminUnlocked) renderAdminBooks();
  }

  const NUM_RANKS = 4;
  const state = { ranks: [null, null, null, null], veto: null, hasSubmitted: false };
  const suffixes = ["st","nd","rd","th"];
  function suf(n) { return n + suffixes[Math.min(n-1,3)]; }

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
  // Screens: floor (all books) -> book / compare / counter (your ballot).
  // state.ranks and state.veto hold indexes into BOOKS, as before.
  var RIB = ["#8a2a1c", "#b5651d", "#2f5d8a", "#5b4a8a"];   // 1st..4th bookmark ribbons
  var VETO_COLOR = "#3b3022";
  // Book-cloth colours for spines and drawn covers, assigned by book id.
  var CLOTH = [
    { bg: "#2f4a3a", ink: "#e9dfc4" }, { bg: "#6e1f22", ink: "#f1e2c8" },
    { bg: "#1f3550", ink: "#e6e0cf" }, { bg: "#b07f33", ink: "#2a1c0f" },
    { bg: "#4a2f4f", ink: "#efe3d0" }, { bg: "#2f5f5a", ink: "#eee4cf" },
    { bg: "#5b3a24", ink: "#f0e2c6" }, { bg: "#7a6a2c", ink: "#1f1a0c" },
  ];
  var bs = { screen: "floor", book: 0, page: 0 };

  function clothFor(book) {
    var id = (book && typeof book.id === "number") ? book.id : 0;
    return CLOTH[((id % CLOTH.length) + CLOTH.length) % CLOTH.length];
  }
  function getName() { return document.getElementById("displayName").value.trim(); }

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
    return "/vote/cover?title=" + encodeURIComponent(b.title || "") + "&author=" + encodeURIComponent(b.author || "");
  }
  function maxPages() {
    var m = 0;
    BOOKS.forEach(function(b){ if (b.pages && b.pages > m) m = b.pages; });
    return m;
  }

  function showScreen(name, push) {
    bs.screen = name;
    ["floor", "book", "compare", "counter"].forEach(function(s) {
      var el = document.getElementById("bs" + s.charAt(0).toUpperCase() + s.slice(1));
      if (s === "floor") el = document.getElementById("bsFloor");
      el.classList.toggle("on", s === name);
    });
    if (push && window.history && history.pushState) {
      try { history.pushState({ bs: name, book: bs.book }, ""); } catch(e) {}
    }
    var shop = document.getElementById("bsShop");
    var top = shop.getBoundingClientRect().top;
    if (top < 0) window.scrollBy(0, top);
    drawScreen();
  }
  window.addEventListener("popstate", function(e) {
    if (document.getElementById("bsShop").style.display === "none") return;
    var st = e.state || {};
    if (st.bs === "book" && typeof st.book === "number" && BOOKS[st.book]) { bs.book = st.book; bs.page = 0; }
    showScreen(st.bs || "floor", false);
  });

  function drawScreen() {
    if (bs.screen === "floor") drawFloor();
    else if (bs.screen === "book") drawBook(null);
    else if (bs.screen === "compare") drawCompare();
    else if (bs.screen === "counter") drawCounter();
  }

  // Shelf
  function spineSize(b) {
    var p = b.pages || 300;
    return { w: Math.max(40, Math.min(66, Math.round(26 + p / 16))), h: Math.max(250, Math.min(320, Math.round(214 + p / 6))) };
  }
  function markFor(i) {
    var r = state.ranks.indexOf(i);
    if (r !== -1) return { text: String(r + 1), color: RIB[r] };
    if (state.veto === i) return { text: "X", color: VETO_COLOR };
    return null;
  }
  function drawFloor() {
    var box = document.getElementById("bsShelves");
    document.getElementById("bsCount").textContent = BOOKS.length + (BOOKS.length === 1 ? " book" : " books");
    var perRow = box.clientWidth >= 560 ? 2 : 1;
    var nStacks = Math.max(1, Math.ceil(BOOKS.length / 5));
    if (nStacks % perRow) nStacks += perRow - (nStacks % perRow);
    nStacks = Math.min(nStacks, BOOKS.length || 1);
    var stacks = [];
    for (var k = 0; k < nStacks; k++) stacks.push([]);
    BOOKS.forEach(function(b, i) { stacks[Math.floor(i * nStacks / BOOKS.length)].push(i); });
    var rows = [];
    for (var r = 0; r < stacks.length; r += perRow) rows.push(stacks.slice(r, r + perRow));
    box.innerHTML = rows.map(function(row) {
      return '<div class="bs-shelf-row">' + row.map(function(stack) {
        return '<div class="bs-stack">' + stack.map(function(i, j) {
          var b = BOOKS[i], c = clothFor(b), inf = info(b), mk = markFor(i);
          var surname = (b.author || "").split(" ").filter(Boolean).pop() || "";
          var p = b.pages || 300;
          var h = Math.max(42, Math.min(64, Math.round(32 + p / 22)));
          var seed = 0; for (var q = 0; q < inf.main.length; q++) seed = (seed * 31 + inf.main.charCodeAt(q)) % 997;
          var w = 88 + (seed % 13);
          var shift = (j % 2 ? 1 : -1) * (seed % 7);
          var label = inf.main + " by " + (b.author || "") + (b.pages ? ", " + b.pages + " pages" : "")
            + (mk ? (mk.text === "X" ? ", vetoed" : ", your choice number " + mk.text) : "");
          return '<button class="bs-spine" data-book="' + i + '" aria-label="' + _escHtml(label) + '"'
            + ' style="width:' + w + '%;height:' + h + 'px;margin-left:' + shift + 'px;background-color:' + c.bg + ';color:' + c.ink + '">'
            + (mk ? '<span class="bs-tag" style="background:' + mk.color + '">' + mk.text + '</span>' : '')
            + '<span class="band"></span><span class="t"><span class="tt">' + _escHtml(inf.main) + '</span></span>'
            + '<span class="a">' + _escHtml(surname) + '</span><span class="band"></span></button>';
        }).join("") + '</div>';
      }).join("") + '</div>';
    }).join("");
    fitSpines();
    drawSlots();
    document.getElementById("bsCompareBtn").style.display = BOOKS.length >= 2 ? "" : "none";
  }
  // Make every spine's title and author fit: shrink the type, then wrap
  // the title onto more lines, so nothing is cut off.
  function _over(el) { return el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1; }
  function _fit(el, max, min, wrap) {
    if (!el.clientHeight) return;
    el.style.whiteSpace = "nowrap"; el.style.textOverflow = "clip";
    var fs = max; el.style.fontSize = fs + "px";
    while (_over(el) && fs > min) { fs -= 0.5; el.style.fontSize = fs + "px"; }
    if (_over(el) && wrap) {
      el.style.whiteSpace = "normal"; fs = max; el.style.fontSize = fs + "px";
      while (_over(el) && fs > min - 1.5) { fs -= 0.5; el.style.fontSize = fs + "px"; }
    }
    if (_over(el)) el.style.textOverflow = "ellipsis";
  }
  function fitSpines() {
    document.querySelectorAll("#bsShelves .bs-spine").forEach(function(sp) {
      var a = sp.querySelector(".a"), t = sp.querySelector(".t");
      if (a) _fit(a, 11, 8.5, false);
      if (t) _fit(t, 16, 11.5, true);
    });
  }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function() { if (bs.screen === "floor") fitSpines(); });

  function drawSlots() {
    var html = "";
    for (var r = 0; r < NUM_RANKS; r++) {
      var bi = state.ranks[r];
      var t = bi !== null ? info(BOOKS[bi]).main : "empty";
      html += '<div class="bs-slot' + (bi !== null ? ' filled' : '') + '"'
        + (bi !== null ? ' style="background:' + RIB[r] + ';border-color:' + RIB[r] + '"' : '')
        + '><b>' + suf(r + 1) + '</b><span>' + _escHtml(t) + '</span></div>';
    }
    var v = state.veto;
    html += '<div class="bs-slot' + (v !== null ? ' filled' : '') + '"'
      + (v !== null ? ' style="background:' + VETO_COLOR + ';border-color:' + VETO_COLOR + '"' : '')
      + '><b>Veto</b><span>' + _escHtml(v !== null ? info(BOOKS[v]).main : "none") + '</span></div>';
    document.getElementById("bsSlots").innerHTML = html;
  }
  document.getElementById("bsShelves").addEventListener("click", function(e) {
    var btn = e.target.closest(".bs-spine");
    if (!btn) return;
    openBook(parseInt(btn.dataset.book, 10));
  });
  window.addEventListener("resize", function() { if (bs.screen === "floor") drawFloor(); });

  // Book view
  function openBook(i) {
    if (!BOOKS[i]) return;
    bs.book = i; bs.page = 0;
    showScreen("book", true);
  }
  function bookPages(b) {
    var inf = info(b), c = clothFor(b), pages = [];
    var meta = [inf.kind, inf.year].filter(Boolean).join(" · ");
    pages.push('<div class="bs-cover" id="bsCover" style="background-color:' + c.bg + ';color:' + c.ink + '">'
      + '<img alt="Cover of ' + _escHtml(inf.main) + '" src="' + _escHtml(coverSrc(b)) + '">'
      + '<div class="rule"></div><div class="ct">' + _escHtml(inf.main) + '</div>'
      + (inf.sub ? '<div class="cs">' + _escHtml(inf.sub) + '</div>' : '')
      + '<div class="ca">' + _escHtml(b.author || "") + '</div>'
      + '<div class="rule"></div>'
      + (meta ? '<div class="ck">' + _escHtml(meta) + '</div>' : '')
      + '</div>');

    var max = maxPages();
    var facts = '<div class="bs-facts">'
      + '<div><div class="n">' + (inf.pages || "?") + '</div><div class="l">pages</div></div>'
      + '<div><div class="n">' + (inf.hours ? "~" + inf.hours + " hrs" : "?") + '</div><div class="l">to read, roughly</div></div>'
      + '<div><div class="n">' + (inf.year || "?") + '</div><div class="l">published</div></div></div>';
    var length = (inf.pages && max)
      ? '<div class="bs-length"><div class="l">Length compared with the others</div>'
        + '<div class="track"><div class="fill" style="width:' + Math.round(100 * inf.pages / max) + '%"></div></div></div>'
      : '';
    pages.push('<div class="bs-page"><div class="bs-kicker">About the book</div>'
      + '<p>' + _escHtml(b.desc || "No description yet.") + '</p>'
      + facts + length
      + (b.url ? '<a class="bs-more" href="' + _escHtml(b.url) + '" target="_blank" rel="noreferrer">More about it &#8594;</a>' : '')
      + '</div>');

    function notice(n) {
      var q = n.para ? _escHtml(n.q) : "“" + _escHtml(n.q) + "”";
      var who = _escHtml(n.who) + (n.url ? ' · <a href="' + _escHtml(n.url) + '" target="_blank" rel="noreferrer">read it</a>' : '');
      return '<figure class="bs-notice ' + (n.side === "against" ? "against" : "for") + (n.para ? " para" : "") + '">'
        + '<blockquote>' + q + '</blockquote><figcaption>' + who + '</figcaption></figure>';
    }
    var crit = '<div class="bs-page"><h3>Reviews</h3>';
    if (!inf.praise.length && !inf.crit.length) {
      crit += '<div class="bs-empty">No reviews gathered for this one yet.</div>';
    } else {
      crit += '<div class="bs-tally"><span class="f">' + inf.praise.length + ' for</span><span class="x">' + inf.crit.length + ' against</span></div>'
        + inf.praise.map(notice).join("")
        + (inf.praise.length && inf.crit.length ? '<div class="bs-divider"></div>' : '')
        + inf.crit.map(notice).join("");
    }
    pages.push(crit + '</div>');

    if (inf.note || inf.goodIf || inf.skipIf) {
      pages.push('<div class="bs-page"><h3 class="bs-hand">Our take</h3>'
        + '<div class="bs-note-by">' + "The club's own take, not a critic's" + '</div>'
        + (inf.note ? '<p class="bs-hand">' + _escHtml(inf.note) + '</p>' : '')
        + '<div class="bs-ifs">'
        + (inf.goodIf ? '<div><b class="y">Pick it if </b>' + _escHtml(inf.goodIf) + '.</div>' : '')
        + (inf.skipIf ? '<div><b class="n">Pass if </b>' + _escHtml(inf.skipIf) + '.</div>' : '')
        + '</div></div>');
    }
    return pages;
  }
  function drawBook(dir) {
    var b = BOOKS[bs.book];
    if (!b) { showScreen("floor", false); return; }
    var pages = bookPages(b);
    if (bs.page >= pages.length) bs.page = pages.length - 1;
    var leaf = document.getElementById("bsLeaf");
    leaf.innerHTML = pages[bs.page];
    leaf.classList.remove("fwd", "back");
    if (dir) { void leaf.offsetWidth; leaf.classList.add(dir); }
    var img = leaf.querySelector("#bsCover img");
    if (img) {
      img.addEventListener("load", function() {
        // Open Library answers a tiny placeholder for some books; ignore those.
        if (img.naturalWidth > 20) document.getElementById("bsCover").classList.add("has-img");
      });
      img.addEventListener("error", function() { img.remove(); });
    }
    document.getElementById("bsBookPos").textContent = "Book " + (bs.book + 1) + " of " + BOOKS.length;
    document.getElementById("bsDots").innerHTML = pages.map(function(_, i) {
      return '<span class="' + (i === bs.page ? "on" : "") + '"></span>';
    }).join("");
    document.getElementById("bsTurnBack").disabled = bs.page === 0;
    document.getElementById("bsTurnNext").textContent = bs.page === pages.length - 1 ? "Next book" : "Turn the page";
    drawMarks();
  }
  function drawMarks() {
    var i = bs.book, html = "";
    for (var r = 0; r < NUM_RANKS; r++) {
      var on = state.ranks[r] === i;
      html += '<button class="bs-rib" data-rank="' + (r + 1) + '" aria-pressed="' + on + '"'
        + ' aria-label="Make this my ' + suf(r + 1) + ' choice"'
        + ' style="border-color:' + RIB[r] + ';background:' + (on ? RIB[r] : "#fffdf6") + ';color:' + (on ? "#fff" : RIB[r]) + '">'
        + suf(r + 1) + '</button>';
    }
    var von = state.veto === i;
    html += '<button class="bs-rib" data-action="veto" aria-pressed="' + von + '" aria-label="Veto this book"'
      + ' style="border-color:' + VETO_COLOR + ';background:' + (von ? VETO_COLOR : "#fffdf6") + ';color:' + (von ? "#fff" : VETO_COLOR) + '">Veto</button>';
    document.getElementById("bsMarks").innerHTML = html;
    var r0 = state.ranks.indexOf(i);
    document.getElementById("bsMarksLabel").textContent = r0 !== -1
      ? "Your " + suf(r0 + 1) + " choice. Tap again to remove it."
      : (von ? "Vetoed. Tap Veto again to undo." : "Rank this book");
  }
  function turn(step) {
    var n = bookPages(BOOKS[bs.book]).length;
    if (step > 0 && bs.page === n - 1) { // last page: on to the next book
      if (BOOKS.length > 1) { bs.book = (bs.book + 1) % BOOKS.length; bs.page = 0; drawBook("fwd"); }
      return;
    }
    var p = bs.page + step;
    if (p < 0 || p >= n) return;
    bs.page = p;
    drawBook(step > 0 ? "fwd" : "back");
  }
  document.getElementById("bsTurnNext").addEventListener("click", function() { turn(1); });
  document.getElementById("bsTurnBack").addEventListener("click", function() { turn(-1); });
  document.getElementById("bsPrevBook").addEventListener("click", function() {
    bs.book = (bs.book - 1 + BOOKS.length) % BOOKS.length; bs.page = 0; drawBook("back");
  });
  document.getElementById("bsNextBook").addEventListener("click", function() {
    bs.book = (bs.book + 1) % BOOKS.length; bs.page = 0; drawBook("fwd");
  });
  document.getElementById("bsBackToShelf").addEventListener("click", function() { showScreen("floor", true); });
  (function() {
    var leaf = document.getElementById("bsLeaf"), x0 = null, y0 = null;
    leaf.addEventListener("touchstart", function(e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    leaf.addEventListener("touchend", function(e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      x0 = null;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) turn(dx < 0 ? 1 : -1);
    });
  })();

  function setRank(bookIdx, rank) {
    if (state.veto === bookIdx) state.veto = null;
    if (state.ranks[rank] === bookIdx) { state.ranks[rank] = null; }
    else {
      var prev = state.ranks.indexOf(bookIdx);
      if (prev !== -1) state.ranks[prev] = null;
      state.ranks[rank] = bookIdx;
    }
  }
  function toggleVeto(bookIdx) {
    state.veto = (state.veto === bookIdx) ? null : bookIdx;
    if (state.veto !== null) {
      var ri = state.ranks.indexOf(bookIdx);
      if (ri !== -1) state.ranks[ri] = null;
    }
  }
  document.getElementById("bsMarks").addEventListener("click", function(e) {
    var btn = e.target.closest("button");
    if (!btn) return;
    if (btn.dataset.action === "veto") toggleVeto(bs.book);
    else setRank(bs.book, parseInt(btn.dataset.rank, 10) - 1);
    drawMarks();
    checkSubmit();
  });

  // Compare
  var cmp = { a: 0, b: 1 };
  function drawCompare() {
    var opts = BOOKS.map(function(b, i) { return '<option value="' + i + '">' + _escHtml(info(b).main) + '</option>'; }).join("");
    var sa = document.getElementById("bsCmpA"), sb = document.getElementById("bsCmpB");
    sa.innerHTML = opts; sb.innerHTML = opts;
    if (!BOOKS[cmp.a]) cmp.a = 0;
    if (!BOOKS[cmp.b] || cmp.b === cmp.a) cmp.b = cmp.a === 0 ? 1 : 0;
    sa.value = String(cmp.a); sb.value = String(cmp.b);
    var A = BOOKS[cmp.a], B = BOOKS[cmp.b], ia = info(A), ib = info(B);
    function q(n) {
      if (!n) return '<span class="src">None gathered</span>';
      return (n.para ? _escHtml(n.q) : '<em>“' + _escHtml(n.q) + '”</em>') + '<span class="src">' + _escHtml(n.who) + '</span>';
    }
    function len(x) { return x.pages ? x.pages + " pages, about " + x.hours + " hrs" : "Not listed"; }
    var rows = [
      ["Kind", _escHtml(ia.kind || "Not listed"), _escHtml(ib.kind || "Not listed")],
      ["Length", len(ia), len(ib)],
      ["Published", ia.year || "Not listed", ib.year || "Not listed"],
      ["Best notice", q(ia.praise[0]), q(ib.praise[0])],
      ["Sharpest knock", q(ia.crit[0]), q(ib.crit[0])],
      ["Pick it if", _escHtml(ia.goodIf || "No note yet"), _escHtml(ib.goodIf || "No note yet")],
      ["Pass if", _escHtml(ia.skipIf || "No note yet"), _escHtml(ib.skipIf || "No note yet")],
    ];
    document.getElementById("bsCmpTable").innerHTML =
      '<thead><tr><th>' + _escHtml(ia.main) + '</th><th>' + _escHtml(ib.main) + '</th></tr></thead><tbody>'
      + rows.map(function(r) {
        return '<tr class="k"><td colspan="2">' + r[0] + '</td></tr><tr><td>' + r[1] + '</td><td>' + r[2] + '</td></tr>';
      }).join("") + '</tbody>';
  }
  document.getElementById("bsCmpA").addEventListener("change", function() {
    cmp.a = parseInt(this.value, 10); if (cmp.a === cmp.b) cmp.b = (cmp.a + 1) % BOOKS.length; drawCompare();
  });
  document.getElementById("bsCmpB").addEventListener("change", function() {
    cmp.b = parseInt(this.value, 10); if (cmp.a === cmp.b) cmp.a = (cmp.b + 1) % BOOKS.length; drawCompare();
  });
  document.getElementById("bsCompareBtn").addEventListener("click", function() { showScreen("compare", true); });
  document.getElementById("bsCompareBack").addEventListener("click", function() { showScreen("floor", true); });

  // Counter
  function drawCounter() {
    var html = "";
    for (var r = 0; r < NUM_RANKS; r++) {
      var bi = state.ranks[r];
      html += '<div class="bs-line"><span class="rib" style="background:' + RIB[r] + '">' + (r + 1) + '</span>'
        + (bi !== null
          ? '<span class="tt">' + _escHtml(info(BOOKS[bi]).main) + '</span>'
            + (r > 0 ? '<button data-up="' + r + '" aria-label="Move up">&uarr;</button>' : '')
            + '<button data-remove="' + r + '" aria-label="Remove">&times;</button>'
          : '<span class="tt none">Empty. Pick a ' + suf(r + 1) + ' choice from the books.</span>')
        + '</div>';
    }
    var v = state.veto;
    html += '<div class="bs-line"><span class="rib" style="background:' + VETO_COLOR + '">X</span>'
      + (v !== null
        ? '<span class="tt">Veto: ' + _escHtml(info(BOOKS[v]).main) + '</span><button data-unveto="1" aria-label="Remove the veto">&times;</button>'
        : '<span class="tt none">No veto. That&rsquo;s optional.</span>')
      + '</div>';
    document.getElementById("bsSlipLines").innerHTML = html;
    var btn = document.getElementById("submitBtn");
    checkSubmit();
  }
  document.getElementById("bsSlipLines").addEventListener("click", function(e) {
    var btn = e.target.closest("button");
    if (!btn) return;
    if (btn.dataset.up) {
      var r = parseInt(btn.dataset.up, 10), t = state.ranks[r - 1];
      state.ranks[r - 1] = state.ranks[r]; state.ranks[r] = t;
    } else if (btn.dataset.remove) {
      state.ranks[parseInt(btn.dataset.remove, 10)] = null;
    } else if (btn.dataset.unveto) {
      state.veto = null;
    }
    drawCounter();
  });
  document.getElementById("bsToCounter").addEventListener("click", function() { showScreen("counter", true); });
  document.getElementById("bsCounterBack").addEventListener("click", function() { showScreen("floor", true); });

  const ORDINALS = ["1st","2nd","3rd","4th"];
  function getMissingMessage() {
    const missingName = !getName();
    const missingRanks = [];
    for (let r = 0; r < NUM_RANKS; r++) {
      if (state.ranks[r] === null) missingRanks.push(ORDINALS[r]);
    }
    if (!missingName && !missingRanks.length) return "";
    const parts = [];
    if (missingName) parts.push("your name");
    if (missingRanks.length) {
      let rankStr;
      if (missingRanks.length === 1) rankStr = missingRanks[0];
      else if (missingRanks.length === 2) rankStr = missingRanks[0] + " and " + missingRanks[1];
      else rankStr = missingRanks.slice(0, -1).join(", ") + ", and " + missingRanks[missingRanks.length - 1];
      parts.push("your " + rankStr + " choice");
    }
    let joined;
    if (parts.length === 1) joined = parts[0].charAt(0).toUpperCase() + parts[0].slice(1);
    else joined = parts[0].charAt(0).toUpperCase() + parts[0].slice(1) + " and " + parts[1];
    return "Add " + joined + " before you cast your vote.";
  }

  function checkSubmit() {
    const filled = state.ranks.filter(v => v !== null).length;
    const btn = document.getElementById("submitBtn");
    const ready = filled === NUM_RANKS && getName();
    btn.classList.toggle("not-ready", !ready);
    btn.style.opacity = ready ? "" : ".55";
    if (ready && btn.textContent === "Vote submitted") btn.textContent = "Submit again";
    if (ready) document.getElementById("nameError").style.display = "none";
  }

  function render() {
    const tooFew = BOOKS.length < MIN_BOOKS;
    const closed = !votingOpen();
    const canVote = !tooFew && !closed;
    const shop = canVote;

    // Vote tab: the shop, or why it is shut (closed by the admin > too few books).
    document.getElementById("votingClosedNotice").style.display = closed ? "" : "none";
    document.getElementById("curationNotice").style.display = (tooFew && !closed) ? "" : "none";
    document.getElementById("bsShop").style.display = shop ? "" : "none";
    if (!shop) return;
    if (!document.querySelector("#bsShop .bs-screen.on")) showScreen(bs.screen, false);
    else drawScreen();
  }

  document.getElementById("displayName").addEventListener("input", checkSubmit);

  document.getElementById("submitBtn").addEventListener("click", async function() {
    const name = getName();
    const errEl = document.getElementById("nameError");
    const msg = getMissingMessage();
    if (msg) {
      errEl.textContent = msg;
      errEl.style.display = "block";
      return;
    }
    errEl.style.display = "none";
    const toast = document.getElementById("toast");
    toast.style.display = "none";
    this.classList.add("not-ready");
    this.textContent = "Casting...";
    try {
      const resp = await fetch("/vote/submit", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
          display_name: name,
          rank1: BOOKS[state.ranks[0]].title,
          rank2: BOOKS[state.ranks[1]].title,
          rank3: BOOKS[state.ranks[2]].title,
          rank4: BOOKS[state.ranks[3]].title,
          veto:  state.veto !== null ? BOOKS[state.veto].title : null,
        }),
      });
      const data = await resp.json();
      toast.style.display = "block";
      if (data.success) {
        state.hasSubmitted = true;
        toast.style.background = "rgba(226,194,127,.14)";
        toast.style.color = "#f3dca6";
        toast.textContent = data.updated
          ? "Your vote is updated, " + name + "."
          : "Vote submitted. Thanks, " + name + ". The Results tab shows how it's going.";
        this.textContent = "Vote submitted";
      } else {
        toast.style.background = "rgba(192,57,43,.15)";
        toast.style.color = "#f0b6aa";
        toast.textContent = data.detail || "Something went wrong. Please try again.";
        this.classList.remove("not-ready");
        this.textContent = "Submit vote";
      }
    } catch(e) {
      toast.style.display = "block";
      toast.style.color = "#f0b6aa";
      toast.textContent = "Network error. Please try again.";
      this.classList.remove("not-ready");
      this.textContent = "Submit vote";
    }
  });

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

  // --- Waiting-room card carousel ---
  var _carouselCards = [];
  var _carouselIdx = 0;

  var SEED_CARDS = [];

  function _escHtml(s) {
    return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
  }

  function _hopRabbit() {
    var r = document.getElementById("carouselRabbit");
    if (!r) return;
    r.classList.remove("hopping");
    void r.offsetHeight;
    r.classList.add("hopping");
    setTimeout(function(){ r.classList.remove("hopping"); }, 1300);
  }

  function _renderCarouselCard(idx) {
    var card = document.getElementById("carouselCard");
    var dots = document.getElementById("carouselDots");
    if (!card || !_carouselCards.length) return;
    var c = _carouselCards[idx];
    var deleteBtn = c.id
      ? '<button class="card-delete-btn" data-id="' + c.id + '" title="Delete this card">\u00d7</button>'
      : "";
    card.innerHTML = deleteBtn
      + '<div class="card-text">\u201c' + _escHtml(c.text) + '\u201d</div>'
      + '<div class="card-author">\u2014 ' + _escHtml(c.author) + '</div>';
    card.style.animation = "none";
    void card.offsetHeight;
    card.style.animation = "";
    if (dots) dots.textContent = (idx + 1) + " / " + _carouselCards.length;
    var db = card.querySelector(".card-delete-btn");
    if (db) db.addEventListener("click", async function() {
      if (!confirm("Delete this card? This cannot be undone.")) return;
      var resp = await fetch("/vote/cards/" + c.id, {method: "DELETE"});
      if (!resp.ok) { alert("Failed to delete card."); return; }
      _carouselCards.splice(idx, 1);
      if (!_carouselCards.length) {
        var stage = document.getElementById("carouselStage");
        if (stage) stage.style.display = "none";
        return;
      }
      _carouselIdx = Math.min(idx, _carouselCards.length - 1);
      _renderCarouselCard(_carouselIdx);
    });
  }

  async function initCarousel(isWaiting) {
    var wrap = document.getElementById("cardCarousel");
    if (!wrap) return;
    var dbCards = [];
    try {
      var cr = await fetch("/vote/cards");
      var cd = await cr.json();
      dbCards = (cd.cards || []).slice().reverse();
    } catch(e) {}
    _carouselCards = SEED_CARDS.concat(dbCards.map(function(c){ return {text:c.text, author:c.author, id:c.id}; }));
    _carouselIdx = 0;
    var ctaText = isWaiting
      ? "While we await the final votes &mdash; browse some cards &#8594;"
      : "Browse some cards &#8594;";
    wrap.innerHTML =
      '<div class="card-carousel-wrap">'
      + '<div class="card-carousel-cta" id="carouselCTA">' + ctaText + '</div>'
      + '<div id="carouselStage" style="display:none;width:100%;">'
      +   '<div class="card-stage"><div id="carouselCard" class="carousel-card"></div></div>'
      +   '<div class="rabbit-gif" id="carouselRabbit"></div>'
      +   '<div class="carousel-nav" id="carouselNav">'
      +     '<button id="carouselPrev">&#8592;</button>'
      +     '<div class="carousel-dots" id="carouselDots"></div>'
      +     '<button id="carouselNext">&#8594;</button>'
      +   '</div>'
      + '</div>'
      + '<div class="add-card-wrap" id="addCardWrap" style="display:none;">'
      +   '<button class="add-card-btn" id="addCardBtn">+ Add a card</button>'
      +   '<div class="add-card-form" id="addCardForm">'
      +     '<p class="add-card-prompt">Add something funny, interesting, or share who you think is most likely to be kicked out of the club.</p>'
      +     '<textarea id="cardText" placeholder="Your thought..." maxlength="280"></textarea>'
      +     '<div class="char-count"><span id="cardCharCount">0</span> / 280</div>'
      +     '<div class="add-card-actions">'
      +       '<button class="add-card-cancel" id="addCardCancel">Cancel</button>'
      +       '<button class="add-card-submit" id="addCardSubmit">Add Card</button>'
      +     '</div>'
      +   '</div>'
      + '</div>'
      + '</div>';
    document.getElementById("carouselCTA").addEventListener("click", function(){
      this.style.display = "none";
      var stage = document.getElementById("carouselStage");
      var addWrap = document.getElementById("addCardWrap");
      if (stage) stage.style.display = "";
      if (addWrap) addWrap.style.display = "";
      _renderCarouselCard(_carouselIdx);
      document.getElementById("carouselPrev").addEventListener("click", function(){
        _carouselIdx = (_carouselIdx - 1 + _carouselCards.length) % _carouselCards.length;
        _renderCarouselCard(_carouselIdx);
        _hopRabbit();
      });
      document.getElementById("carouselNext").addEventListener("click", function(){
        _carouselIdx = (_carouselIdx + 1) % _carouselCards.length;
        _renderCarouselCard(_carouselIdx);
        _hopRabbit();
      });
      document.getElementById("addCardBtn").addEventListener("click", function(){
        document.getElementById("addCardForm").classList.add("open");
        this.style.display = "none";
      });
      document.getElementById("addCardCancel").addEventListener("click", function(){
        document.getElementById("addCardForm").classList.remove("open");
        document.getElementById("addCardBtn").style.display = "";
        document.getElementById("cardText").value = "";
        document.getElementById("cardCharCount").textContent = "0";
      });
      document.getElementById("cardText").addEventListener("input", function(){
        document.getElementById("cardCharCount").textContent = this.value.length;
      });
      document.getElementById("addCardSubmit").addEventListener("click", async function(){
        var text = (document.getElementById("cardText").value || "").trim();
        if (!text) return;
        var author = (document.getElementById("displayName").value || "").trim() || "Anonymous";
        this.textContent = "Adding...";
        this.disabled = true;
        try {
          var resp = await fetch("/vote/cards", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({author: author, text: text})
          });
          if (!resp.ok) throw new Error("fail");
          var result = await resp.json();
          _carouselCards.push({text: result.card.text, author: result.card.author});
          _carouselIdx = _carouselCards.length - 1;
          document.getElementById("addCardForm").classList.remove("open");
          document.getElementById("addCardBtn").style.display = "";
          document.getElementById("cardText").value = "";
          document.getElementById("cardCharCount").textContent = "0";
          _renderCarouselCard(_carouselIdx);
          _hopRabbit();
        } catch(e) {}
        this.textContent = "Add Card";
        this.disabled = false;
      });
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
          + "<td>" + _escHtml(b.rank1||"") + "</td>"
          + "<td>" + _escHtml(b.rank2||"") + "</td>"
          + "<td>" + _escHtml(b.rank3||"") + "</td>"
          + "<td>" + _escHtml(b.rank4||"") + "</td>"
          + "<td class=\\"veto-cell\\">" + _escHtml(b.veto||"\\u2014") + "</td>"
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

  // --- History tab ---
  async function loadHistory() {
    const wrap = document.getElementById("historyList");
    const empty = document.getElementById("historyEmpty");
    wrap.innerHTML = "";
    try {
      const resp = await fetch("/vote/history");
      const data = await resp.json();
      const rounds = data.rounds || [];
      empty.style.display = rounds.length ? "none" : "block";
      wrap.innerHTML = rounds.map(function(r) {
        const date = r.created_at
          ? new Date(r.created_at + "Z").toLocaleDateString(undefined, {year: "numeric", month: "long", day: "numeric"})
          : "";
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
    };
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
