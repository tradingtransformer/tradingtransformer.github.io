# -*- coding: utf-8 -*-
"""Move investing content off the consumer homepage onto /investing.html (all locales).

For each locale homepage (en, es, fr, ja) this:
  - moves the Performance block (<div class="performance-banner" id="performance">)
  - moves the investing FAQ entries (visible <details> + FAQPage JSON-LD), matched by
    question text with INVEST_Q below
  - builds <prefix>/investing.html from the same page's chrome (head CSS, header, disclaimer,
    footer, scripts), with its own SEO head and an Organization + FAQPage JSON-LD
  - points the homepage nav "Performance" item at the new page
  - adds the new pages to sitemap.xml

Idempotent: once a homepage no longer holds the Performance block, the extracted
content is cached in the existing investing.html and only the chrome is re-synced.
"""
import re, json, html as H

BASE = "https://www.tradingtransformer.com/"
LOCALES = ["", "es", "fr", "ja"]
HREFLANG = [("en", ""), ("es", "es"), ("fr", "fr"), ("ja", "ja")]
SLUG = "investing.html"
TODAY = "2026-12-07"

# Investing FAQ questions, in every locale's wording.
INVEST_Q = re.compile(
    r"vibe|バイブ|prediction market|predicci|prédicti|予測市場|TradingView|entrop|エントロピー|"
    r"Maxwell|マクスウェル|D[eé]mon|Demonio|デーモン|Black.?Scholes|ブラック|Sharpe|シャープ|"
    r"stock-picking|selección de acciones|sélection d.actions|銘柄選定", re.I)
EXPECTED_FAQ = 9

T = {
    "": dict(
        nav="Investing",
        title="Investing — TradingTransformer",
        desc="TradingTransformer's investing results and answers about AI-driven investing: vibe trading, prediction markets, Claude Shannon's ideas, Black-Scholes and the Sharpe Ratio.",
        back="Looking for Charlie, our AI app? Go to the homepage&nbsp;&rsaquo;",
        strategy_link="See our performance and investing FAQ&nbsp;&rsaquo;",
    ),
    "es": dict(
        nav="Inversión",
        title="Inversión — TradingTransformer",
        desc="Resultados de inversión de TradingTransformer y respuestas sobre la inversión con IA: vibe trading, mercados de predicción, las ideas de Claude Shannon, Black-Scholes y el ratio de Sharpe.",
        back="¿Buscas Charlie, nuestra app de IA? Ir a la página principal&nbsp;&rsaquo;",
        strategy_link="Ver nuestro rendimiento y las preguntas sobre inversión&nbsp;&rsaquo;",
    ),
    "fr": dict(
        nav="Investissement",
        title="Investissement — TradingTransformer",
        desc="Les résultats d'investissement de TradingTransformer et nos réponses sur l'investissement par IA : vibe trading, marchés prédictifs, les idées de Claude Shannon, Black-Scholes et le ratio de Sharpe.",
        back="Vous cherchez Charlie, notre app d'IA ? Aller à l'accueil&nbsp;&rsaquo;",
        strategy_link="Voir nos performances et la FAQ investissement&nbsp;&rsaquo;",
    ),
    "ja": dict(
        nav="投資",
        title="投資 — TradingTransformer",
        desc="TradingTransformer の運用実績と、AI による投資についての解説：バイブトレーディング、予測市場、クロード・シャノンの考え方、ブラック・ショールズ式、シャープレシオ。",
        back="AI アプリ Charlie をお探しですか？ホームページへ&nbsp;&rsaquo;",
        strategy_link="運用実績と投資に関するよくある質問を見る&nbsp;&rsaquo;",
    ),
}

def home_path(pre): return (pre + "/" if pre else "") + "index.html"
def page_path(pre): return (pre + "/" if pre else "") + SLUG
def root(pre): return "/" + (pre + "/" if pre else "")
def abs_url(pre): return BASE + (pre + "/" if pre else "") + SLUG

LD_RE = re.compile(r'([ \t]*)<script type="application/ld\+json">\s*(.*?)\s*</script>\n?', re.S)

def dump_ld(obj, indent="    "):
    body = json.dumps(obj, indent=2, ensure_ascii=False)
    body = "\n".join(indent + l for l in body.split("\n"))
    return f'{indent}<script type="application/ld+json">\n{body}\n{indent}</script>\n'

def find_faq_ld(h):
    for m in LD_RE.finditer(h):
        obj = json.loads(m.group(2))
        if obj.get("@type") == "FAQPage":
            return m, obj
    raise SystemExit("no FAQPage JSON-LD")

PERF_RE = re.compile(r'[ \t]*<div class="performance-banner" id="performance">.*?\n    </div>\n\n?', re.S)
DETAILS_RE = re.compile(r'[ \t]*<details class="faq-item"[^>]*>.*?</details>\n', re.S)

def summary_text(block):
    return H.unescape(re.search(r"<summary><h3>(.*?)</h3>", block, re.S).group(1))

def extract_and_strip(pre, h):
    """Return (stripped homepage, perf block, [details blocks], [LD questions])."""
    perf = PERF_RE.search(h)
    assert perf, pre
    h = h[:perf.start()] + h[perf.end():]

    sec = re.search(r'<section id="faq".*?</section>', h, re.S)
    moved, kept_sec = [], sec.group(0)
    for d in DETAILS_RE.findall(sec.group(0)):
        if INVEST_Q.search(summary_text(d)):
            moved.append(d)
            kept_sec = kept_sec.replace(d, "", 1)
    h = h[:sec.start()] + kept_sec + h[sec.end():]

    m, obj = find_faq_ld(h)
    ld_moved = [q for q in obj["mainEntity"] if INVEST_Q.search(q["name"])]
    obj["mainEntity"] = [q for q in obj["mainEntity"] if not INVEST_Q.search(q["name"])]
    h = h[:m.start()] + dump_ld(obj, m.group(1)) + h[m.end():]

    assert len(moved) == len(ld_moved) == EXPECTED_FAQ, (pre, len(moved), len(ld_moved))
    norm = lambda s: re.sub(r"\s+", " ", s.replace("’", "'")).strip()
    assert sorted(norm(summary_text(d)) for d in moved) == sorted(norm(q["name"]) for q in ld_moved), pre
    return h, perf.group(0), moved, ld_moved

def fix_nav(pre, h, on_page):
    t = T[pre]
    link = root(pre) + SLUG
    cur = ' aria-current="page"' if on_page else ""
    item = f'<li><a href="{link}"{cur}>{t["nav"]}</a></li>'
    h = re.sub(r'<li><a href="#performance">[^<]*</a></li>', item, h)
    h = re.sub(r'<li><a href="[^"]*' + re.escape(SLUG) + r'"[^>]*>[^<]*</a></li>', item, h)
    return h

STRAT_MARK = "<!-- investing-link -->"

def add_strategy_link(pre, h):
    """Link from the homepage's Investment Strategy section to the investing page."""
    if STRAT_MARK in h:
        return h
    sec = re.search(r'<section id="strategy".*?\n        </div>\n    </section>', h, re.S)
    assert sec, pre
    link = (f'            {STRAT_MARK}\n'
            f'            <p style="text-align: center; margin: 48px 0 0;"><a href="{root(pre)}{SLUG}" class="btn-link">{T[pre]["strategy_link"]}</a></p>\n')
    end = sec.end() - len("        </div>\n    </section>")
    return h[:end] + link + h[end:]

def build_page(pre, home, perf, moved, ld_moved):
    t = T[pre]
    head_end = home.index("</head>")
    head = home[:head_end]
    # SEO head
    head = re.sub(r"<title>.*?</title>", f"<title>{t['title']}</title>", head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{t["desc"]}">', head)
    head = re.sub(r'[ \t]*<meta name="keywords"[^>]*>\n', "", head)
    head = re.sub(r'[ \t]*<!-- Apple Smart App Banner[^\n]*\n', "", head)
    head = re.sub(r'[ \t]*<meta name="apple-itunes-app"[^>]*>\n', "", head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{abs_url(pre)}">', head)
    head = re.sub(r'(<link rel="alternate" hreflang="([^"]+)" href=")[^"]*(">)',
                  lambda m: m.group(1) + abs_url(dict(HREFLANG, **{"x-default": ""}).get(m.group(2), "")) + m.group(3), head)
    for prop in ("og:url", "twitter:url"):
        head = re.sub(rf'(<meta property="{prop}" content=")[^"]*', lambda m: m.group(1) + abs_url(pre), head)
    for prop in ("og:title", "twitter:title"):
        head = re.sub(rf'(<meta property="{prop}" content=")[^"]*', lambda m: m.group(1) + t["title"], head)
    for prop in ("og:description", "twitter:description"):
        head = re.sub(rf'(<meta property="{prop}" content=")[^"]*', lambda m: m.group(1) + t["desc"], head)
    # JSON-LD: keep Organization, replace FAQPage with the moved items, drop the rest
    def ld_sub(m):
        obj = json.loads(m.group(2))
        if obj.get("@type") == "Organization":
            return m.group(0)
        if obj.get("@type") == "FAQPage":
            obj["mainEntity"] = ld_moved
            return dump_ld(obj, m.group(1))
        return ""
    head = LD_RE.sub(ld_sub, head)

    body_start = home.index("<body>")
    header_end = home.index("</header>") + len("</header>")
    chrome_top = home[head_end:header_end]
    chrome_top = re.sub(r'href="#', f'href="{root(pre)}#', chrome_top)
    chrome_top = fix_nav(pre, chrome_top, on_page=True)
    tail = home[home.index('    <div class="disclaimer">'):]
    tail = re.sub(r'<a href="https://www\.tradingtransformer\.com/((?:es|fr|ja)/)?"',
                  lambda m: f'<a href="{BASE}{m.group(1) or ""}{SLUG}"', tail)

    perf_page = re.sub(r'<h2 style="margin-bottom: 56px;">(.*?)</h2>',
                       r'<h1 style="margin-bottom: 56px; color: #f5f5f7; font-size: 2.6em;">\1</h1>', perf)
    faq_heading = re.search(r'<section id="faq".*?<h2 class="section-title">(.*?)</h2>', home, re.S).group(1)
    items = "".join(re.sub(r'href="#', f'href="{root(pre)}#', d) for d in moved)
    items = items.replace('<details class="faq-item" open>', '<details class="faq-item">')
    main = (
        f"\n\n    <main>\n{perf_page}"
        f'    <section id="faq" class="fade-in-section">\n        <div class="container">\n'
        f'            <h2 class="section-title">{faq_heading}</h2>\n{items}'
        f'            <p style="text-align: center; margin-top: 40px;"><a href="{root(pre)}" class="btn-link">{t["back"]}</a></p>\n'
        f"        </div>\n    </section>\n    </main>\n\n"
    )
    return head + chrome_top + main + tail

def read(p):
    with open(p, encoding="utf-8") as f: return f.read()

def write(p, s):
    try:
        if read(p) == s: return False
    except FileNotFoundError:
        pass
    with open(p, "w", encoding="utf-8") as f: f.write(s)
    return True

changed = 0
for pre in LOCALES:
    home = read(home_path(pre))
    if PERF_RE.search(home):
        new_home, perf, moved, ld_moved = extract_and_strip(pre, home)
    else:  # already applied: recover the moved content from the existing page
        page = read(page_path(pre))
        new_home = home
        perf = PERF_RE.search(re.sub(r'<h1 style="margin-bottom: 56px; color: #f5f5f7; font-size: 2.6em;">(.*?)</h1>',
                                     r'<h2 style="margin-bottom: 56px;">\1</h2>', page)).group(0)
        sec = re.search(r'<section id="faq".*?</section>', page, re.S).group(0)
        moved = [re.sub(r'href="' + re.escape(root(pre)) + '#', 'href="#', d) for d in DETAILS_RE.findall(sec)]
        ld_moved = find_faq_ld(page)[1]["mainEntity"]
    new_home = fix_nav(pre, new_home, on_page=False)
    new_home = add_strategy_link(pre, new_home)
    changed += write(home_path(pre), new_home)
    changed += write(page_path(pre), build_page(pre, new_home, perf, moved, ld_moved))

sm = read("sitemap.xml")
if SLUG not in sm:
    alts = "".join(f'    <xhtml:link rel="alternate" hreflang="{c}" href="{abs_url(p)}"/>\n' for c, p in HREFLANG)
    alts += f'    <xhtml:link rel="alternate" hreflang="x-default" href="{abs_url("")}"/>\n'
    entries = "".join(
        f"  <url>\n    <loc>{abs_url(p)}</loc>\n    <lastmod>{TODAY}</lastmod>\n"
        f"    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n{alts}  </url>\n"
        for _, p in HREFLANG)
    sm = sm.replace("</urlset>", entries + "</urlset>")
    changed += write("sitemap.xml", sm)

print(f"files changed: {changed}")
