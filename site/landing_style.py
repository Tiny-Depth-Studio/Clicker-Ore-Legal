"""Stylesheet of every generated page (written to assets/site.css): landing pages, player guides, 404.

The studio's shared base (base_style.py, the same file on every Tiny Depth Studio site) plus the Clicker Ore theme:
warm mine colours (dark, light by prefers-color-scheme), gold gradient buttons with a glow, the store art blurred
behind the hero. The player guides use the same base and theme, plus the guide's currency cards.
"""

from base_style import BASE_CSS

THEME = """
  :root {
    --bg: #0e0c0a;
    --bg-soft: #171310;
    --card: rgba(255, 247, 232, 0.045);
    --card-hover: rgba(255, 247, 232, 0.085);
    --text: #f3ece0;
    --text-dim: #b3a693;
    --text-faint: #7d7264;
    --accent: #f0b45c;
    --accent-strong: #ffcd7d;
    --on-accent: #17120b;
    --accent-2: #7fd0c2;
    --line: rgba(255, 233, 200, 0.14);
    --line-strong: rgba(255, 233, 200, 0.28);
    --glow: rgba(240, 180, 92, 0.22);
    --radius: 16px;
    --radius-sm: 14px;
    --radius-btn: 999px;
  }

  @media (prefers-color-scheme: light) {
    :root {
      --bg: #f6f1e7;
      --bg-soft: #efe7d8;
      --card: rgba(20, 15, 8, 0.04);
      --card-hover: rgba(20, 15, 8, 0.075);
      --text: #1e1810;
      --text-dim: #5b5140;
      --text-faint: #877a65;
      --accent: #b06a15;
      --accent-strong: #8d5210;
      --accent-2: #237c6d;
      --line: rgba(30, 24, 16, 0.14);
      --line-strong: rgba(30, 24, 16, 0.26);
      --glow: rgba(176, 106, 21, 0.18);
    }
  }

  .btn {
    background: linear-gradient(135deg, var(--accent-strong), var(--accent));
    box-shadow: 0 8px 24px -10px var(--glow);
  }
  .btn:hover { transform: translateY(-2px); box-shadow: 0 14px 30px -12px var(--glow); }
  .btn.ghost { backdrop-filter: blur(6px); }
  .chip { backdrop-filter: blur(6px); }

  .hero-bg { filter: blur(26px) saturate(120%); transform: scale(1.15); opacity: 0.5; }
  .hero::after {
    content: "";
    position: absolute;
    inset: 0;
    z-index: -1;
    background:
      radial-gradient(60% 50% at 50% 0%, var(--glow), transparent 70%),
      linear-gradient(180deg, color-mix(in srgb, var(--bg) 55%, transparent) 0%, var(--bg) 78%);
  }
  .hero-art {
    box-shadow: 0 30px 70px -34px rgba(0, 0, 0, 0.85), 0 0 0 1px rgba(255, 255, 255, 0.03) inset;
    transition: transform 0.2s ease;
  }
  .hero-art:hover { transform: translateY(-3px); }

  .card-meta { font-family: var(--font-mono); font-size: 0.72rem; }

  .lang-card:hover .lang-flag { transform: scale(1.06); }
  .lang-flag { transition: transform 0.16s ease; }

  /* ---------- player guide: currency cards ---------- */
  .currency-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(210px, 100%), 1fr)); gap: 0.8rem; margin: 1.4rem 0; }
  .cur-card {
    padding: 0.95rem 1rem 1.05rem;
    border: 1px solid var(--line);
    border-top: 3px solid var(--dot);
    border-radius: var(--radius-sm);
    background: var(--card);
  }
  .cur-card h4 { display: flex; align-items: center; gap: 0.5rem; margin: 0 0 0.5rem; font-family: var(--font-display); font-size: 0.98rem; }
  .cur-card .dot { flex: none; width: 9px; height: 9px; border-radius: 50%; background: var(--dot); }
  .cur-card p { margin: 0.15rem 0; font-size: 0.86rem; color: var(--text-dim); }
  .cur-card p b { color: var(--text); font-weight: 600; }
  .cur-gold { --dot: #e0a752; }
  .cur-diamond { --dot: #7fd1e0; }
  .cur-essence { --dot: #b79ef0; }
  .cur-taskium { --dot: #93a8d6; }
  .cur-key { --dot: #d98a63; }
  .cur-skillstone { --dot: #7fc9a0; }
  .cur-orestone { --dot: #b5a68c; }
  .cur-abysskey { --dot: #8f7fd6; }
  .cur-pureessence { --dot: #d7bff5; }
  .cur-elementium { --dot: #e07f9e; }
  .cur-ectoplasm { --dot: #8fe3b4; }

  /* The unlock table scrolls inside its own frame on phones instead of widening the whole guide. */
  @media (max-width: 860px) {
    .guide { grid-template-columns: minmax(0, 1fr); }
  }
"""

CSS = BASE_CSS + THEME
