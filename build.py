import os
OUT=os.path.dirname(os.path.abspath(__file__))
APP='Car TV Player'
FULL='Car TV Player: IPTV Video Pro'
MAIL='hiepzxc16@gmail.com'
ARROW='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>'
CHEV='<span class="faq-chevron" aria-hidden="true"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></span>'
SHIELD='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.3 7.5 9.5 4.3-1.2 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/></svg>'
I={
'info':'<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
'help':'<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7M12 17h.01"/>',
'shield':'<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.3 7.5 9.5 4.3-1.2 7.5-4.9 7.5-9.5V6z"/>',
'doc':'<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h6"/>',
'link':'<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',
'server':'<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>',
'search':'<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
'alert':'<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17h.01"/>',
'list':'<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
'car':'<path d="M5 16h14M6 16l1.5-5h9L18 16"/><path d="M4 16v3h3v-3M17 16v3h3v-3"/><path d="M7.5 11 9 7h6l1.5 4"/>',
'pause':'<rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/>',
'pin':'<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
'play':'<polygon points="7 4 20 12 7 20 7 4"/>',
'wifi':'<path d="M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M12 19.5h.01"/>',
'phone':'<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
'lock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
'trash':'<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
}
def icon(name,tile='tile--surface',sm=True):
    return f'<span class="icon-tile {"icon-tile--sm " if sm else ""}{tile}" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{I[name]}</svg></span>'

LANGS = ['en', 'zh-Hans', 'ja', 'de']


def build(T):
    """Writes every page of one language. English stays at the site root (the links the app shipped with); the others
    go to a folder named after the language, so assets are one level up."""
    lang = T['lang']
    out = OUT if lang == 'en' else os.path.join(OUT, lang)
    os.makedirs(out, exist_ok=True)
    up = '' if lang == 'en' else '../'

    def fill(s):
        return s.replace('{APP}', APP).replace('{FULL}', FULL).replace('{MAIL}', MAIL)

    def page(fname, title, desc, main):
        F = T['footer']
        html = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#000000">
  <meta name="description" content="{desc}">
  <title>{title} — {APP}</title>
  <link rel="preload" href="{up}fonts/figtree-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="icon" type="image/png" href="{up}favicon.png">
  <link rel="apple-touch-icon" href="{up}app-icon.png">
  <link rel="stylesheet" href="{up}style.css">
</head>
<body>
  <div class="bg-blooms" aria-hidden="true">
    <div class="bloom bloom--sky"></div>
    <div class="bloom bloom--blue"></div>
    <div class="bloom bloom--deep"></div>
  </div>

  <div class="site-shell">
    <header class="site-header">
      <a class="brand" href="index.html">
        <img class="logo-tile" src="{up}app-icon.png" width="44" height="44" alt="">
        <span class="brand-copy">
          <span class="brand-wordmark">{APP}</span>
          <span class="brand-tagline">{T['tagline']}</span>
        </span>
      </a>
    </header>

    <main class="main-content">
{main}
    </main>

    <footer class="site-footer">
      <span>© 2026 {APP}</span>
      <div class="footer-links">
        <a href="faq.html">{F['faq']}</a>
        <span aria-hidden="true">·</span>
        <a href="privacy.html">{F['privacy']}</a>
        <span aria-hidden="true">·</span>
        <a href="terms.html">{F['terms']}</a>
      </div>
    </footer>
  </div>
</body>
</html>
'''
        open(os.path.join(out, fname), 'w').write(fill(html))

    def contact(text):
        C = T['contact']
        return f'''      <section class="contact-card" aria-label="{C['aria']}">
        <div>
          <span class="eyebrow">{C['eyebrow']}</span>
          <h2 class="contact-title">{C['title']}</h2>
          <p class="contact-desc">{text}</p>
        </div>
        <a class="contact-btn" href="mailto:{MAIL}"><span>{C['button']}</span>{ARROW}</a>
      </section>'''

    def hub(href, ic, tile, card):
        return f'''          <a class="glass-card hub-card" href="{href}">
            {icon(ic,tile,sm=False)}
            <span class="hub-card-body">
              <span class="hub-card-meta">{card['meta']}</span>
              <span class="hub-card-title">{card['title']}</span>
              <span class="hub-card-desc">{card['desc']}</span>
            </span>
            <span class="arrow-circle">{ARROW}</span>
          </a>'''

    N = T['notice']
    notice = f'''<div class="notice-card">{SHIELD}<div><strong>{N['title']}</strong>{N['body']}</div></div>'''

    # ---------- index ----------
    X = T['index']
    c1, c2, c3 = X['cards']
    page('index.html', X['title'], X['desc'], f'''      <div class="hub-layout">
        <section class="hub-hero">
          <span class="eyebrow">{X['eyebrow']}</span>
          <h1 class="display-title">{X['heading']}</h1>
          <p class="hero-intro">{X['intro']}</p>
          {notice}
        </section>
        <div class="hub-cards">
{hub("faq.html","help","tile--brand",c1)}
{hub("privacy.html","shield","tile--surface",c2)}
{hub("terms.html","doc","tile--graphite",c3)}
        </div>
      </div>

{contact(X['contact'])}''')

    # ---------- faq ----------
    def q(ic, question, answer, open_=False):
        return f'''              <details class="glass-card faq-item"{" open" if open_ else ""}>
                <summary class="faq-summary">{icon(ic)}<span class="faq-question">{question}</span>{CHEV}</summary>
                <div class="faq-answer">{answer}</div>
              </details>'''
    Q = T['faq']
    groups = Q['groups']
    n = len(groups)
    toc = ''.join(f'<a class="toc-link" href="#{g["id"]}"><span>{g["title"]}</span><span>{i+1:02d}</span></a>' for i, g in enumerate(groups))
    secs = ''.join(f'''          <section id="{g['id']}" class="faq-group">
            <div class="faq-group-head"><span class="eyebrow">{g['title']}</span><span class="section-num">{i+1:02d} / {n:02d}</span></div>
            <div class="faq-list">
{chr(10).join(q(*item) for item in g['items'])}
            </div>
          </section>
''' for i, g in enumerate(groups))
    page('faq.html', Q['title'], Q['desc'], f'''      <div class="editorial-split">
        <aside class="editorial-aside">
          <span class="eyebrow">{Q['eyebrow']}</span>
          <h1 class="display-title display-title--sub">{Q['heading']}</h1>
          <p class="hero-intro">{Q['intro']}</p>
          <nav class="aside-toc" aria-label="{Q['tocAria']}">{toc}</nav>
        </aside>
        <div class="editorial-flow">
{secs}        </div>
      </div>

{contact(Q['contact'])}''')

    # ---------- policy pages ----------
    def cards(items):
        n = len(items)
        return ''.join(f'''            <article class="glass-card policy-card" id="s{i+1}">
              <div class="policy-card-head"><h2 class="policy-title">{t}</h2><span class="section-num">{i+1:02d} / {n:02d}</span></div>
              <div class="policy-body">{b}</div>
            </article>
''' for i, (t, b) in enumerate(items))

    def legal(fname, L):
        bl = ''.join(f'<li>{b}</li>' for b in L['bullets'])
        items = L['items']
        # A translation says the English text is the one that counts.
        prevails = f'\n          <p class="effective-date">{T["prevails"]}</p>' if T['prevails'] else ''
        page(fname, L['title'], L['desc'], f'''      <div class="editorial-split">
        <aside class="editorial-aside">
          <span class="eyebrow">{L['meta']}</span>
          <h1 class="display-title display-title--sub">{L['title']}</h1>
          <p class="effective-date">{T['effectiveDate']}</p>{prevails}
          <p class="hero-intro">{L['intro']}</p>
          <nav class="aside-toc" aria-label="{T['sectionsAria']}">{''.join(f'<a class="toc-link" href="#s{i+1}"><span>{t}</span><span>{i+1:02d}</span></a>' for i,(t,_) in enumerate(items))}</nav>
        </aside>
        <div class="editorial-flow">
          <section class="summary-card" aria-label="{T['summaryAria']}">
            <span class="eyebrow">{T['overview']}</span>
            <h2 class="summary-title">{L['summaryTitle']}</h2>
            <ul class="bullet-list">{bl}</ul>
          </section>
          <div class="policy-cards">
{cards(items)}          </div>
        </div>
      </div>

{contact(L['contact'])}''')

    legal('privacy.html', T['privacy'])
    legal('terms.html', T['terms'])


import json
for lang in LANGS:
    path = os.path.join(OUT, 'i18n', f'{lang}.json')
    if os.path.exists(path):
        build(json.load(open(path)))

open(os.path.join(OUT,'README.md'),'w').write(f'''# {APP} help & legal

Help center, FAQ, Privacy Policy and Terms of Use for the {FULL} iOS app, hosted with GitHub Pages.

- https://dohiep990507.github.io/cartv-legal/
- https://dohiep990507.github.io/cartv-legal/faq.html: Settings → FAQ (`AppEnvironmentValues.faqURL`)
- https://dohiep990507.github.io/cartv-legal/privacy.html: Settings → Privacy policy (`privacyURL`)
- https://dohiep990507.github.io/cartv-legal/terms.html: every Terms of Use link (`AppLinks.terms`)

Translations live in a folder per language, with the same page names: `zh-Hans/`, `ja/`, `de/`
(for example https://dohiep990507.github.io/cartv-legal/ja/terms.html). The app opens the folder of the language picked in
the app (`AppLinks.helpPage`); English stays at the root.

## Editing

The pages are generated: the text lives in `i18n/<lang>.json` (`en`, `zh-Hans`, `ja`, `de`), the markup in `build.py`.
Edit the JSON, then run `python3 build.py` and commit. Styles live in `style.css`.

- English is the source. Change `i18n/en.json` first, then the same keys in every other language, so no page falls behind.
- Each translation sets `prevails` ("if it differs, the English version prevails"), shown under the effective date of
  Privacy and Terms. English leaves it `null`.
- In-app names (buttons, screens) must match the app's String Catalog (`Localizable.xcstrings`) in that language.

- Each page stands alone (no page tabs), because the app opens one page at a time in its in-app browser.
- Design: the app's OLED system (black canvas, #141416 surfaces, #242428 borders, #FF9900 brand, Figtree). Layout follows the TV Cast help site.
- Figtree is self-hosted (`fonts/figtree-latin.woff2`, SIL OFL) and preloaded. Don't go back to a Google Fonts `@import`: it chains two extra domains before the first paint.
- `app-icon.png` (header logo, apple-touch-icon, 180px) and `favicon.png` (64px) are exported from the app's `AppIcon.icon` with Icon Composer's `ictool` (`--export-image --platform iOS --rendition Default`). Export them again whenever the app icon changes.
- The DMCA contact must match the bundled `terms-of-use.html` in the app.

## Content rules

- Every statement must match what the app does today; check the code before adding one.
- Privacy says the app collects no personal data (no accounts, analytics, ads or tracking; playlists, logins and location stay on the iPhone). Adding Firebase, Crashlytics, ads or in-app purchases means updating Privacy (and Terms, for subscriptions) in the same release, along with the App Store privacy label.
- Driving numbers in the FAQ and Privacy (hide above 20 km/h, show after 5 s below 10 km/h) come from `CarPlayDrivingGate`; change them together.
''')
print('ok')
