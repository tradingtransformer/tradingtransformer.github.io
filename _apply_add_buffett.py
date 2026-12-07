# -*- coding: utf-8 -*-
"""Add Warren Buffett to the Geniuses minds shown on every homepage (all locales):
  - a question card after Charlie Munger in "Ask the wisest people in history"
  - a row after Charlie Munger in the mentor table
  - "Munger, Jobs" name lists in FAQ answers (visible and JSON-LD)

The hero sentence lives in _apply_concise_copy.py.
Idempotent: skips any spot that already names Buffett.
"""
import re, urllib.parse

L = {
    "":   dict(munger="Charlie Munger", jobs="Steve Jobs", sep=", ", name="Warren Buffett", wiki="en", title="Warren_Buffett",
               q="How do I find great businesses and hold them for decades?"),
    "es": dict(munger="Charlie Munger", jobs="Steve Jobs", sep=", ", name="Warren Buffett", wiki="es", title="Warren_Buffett",
               q="¿Cómo encuentro grandes empresas y las mantengo durante décadas?"),
    "fr": dict(munger="Charlie Munger", jobs="Steve Jobs", sep=", ", name="Warren Buffett", wiki="fr", title="Warren_Buffett",
               q="Comment trouver de grandes entreprises et les garder pendant des décennies ?"),
    "ja": dict(munger="チャーリー・マンガー", jobs="スティーブ・ジョブズ", sep="、", name="ウォーレン・バフェット", wiki="ja", title="ウォーレン・バフェット",
               q="優れた企業を見つけ、何十年も持ち続けるにはどうすればいいですか？"),
}

def wiki_url(c):
    return f"https://{c['wiki']}.wikipedia.org/wiki/" + urllib.parse.quote(c["title"])

def munger_re(c):
    # Munger's link text in a card or table cell (link href may be percent-encoded)
    return re.escape(c["munger"])

def add_card(h, c):
    sec = re.search(r'<section id="wisest-minds".*?</section>', h, re.S)
    s = sec.group(0)
    if c["name"] in s:
        return h
    card = re.search(r'[ \t]*<div class="grid-item">\s*<p[^>]*><a href="[^"]*"[^>]*>' + munger_re(c) + r'</a></p>\s*<p[^>]*>.*?</p>\s*</div>\n', s, re.S)
    assert card, "munger card"
    b = card.group(0)
    b = re.sub(r'<a href="[^"]*"', f'<a href="{wiki_url(c)}"', b, count=1)
    b = b.replace(f">{c['munger']}</a>", f">{c['name']}</a>", 1)
    # swap Munger's question for Buffett's, keeping the card's own quote marks
    last = list(re.finditer(r'(<p[^>]*>)(&ldquo;|「)(.*?)(&rdquo;|」)(</p>)', b, re.S))[-1]
    b = b[:last.start(3)] + c["q"] + b[last.end(3):]
    s = s[:card.end()] + b + s[card.end():]
    return h[:sec.start()] + s + h[sec.end():]

def add_row(h, c):
    t = re.search(r'<table class="mentor-table">.*?</table>', h, re.S)
    s = t.group(0)
    if c["name"] in s:
        return h
    row = re.search(r'[ \t]*<tr><td><a href="[^"]*"[^>]*>' + munger_re(c) + r'</a></td><td>.*?</td></tr>\n', s, re.S)
    assert row, "munger row"
    r = row.group(0)
    r = re.sub(r'<a href="[^"]*"', f'<a href="{wiki_url(c)}"', r, count=1)
    r = r.replace(f">{c['munger']}</a>", f">{c['name']}</a>", 1)
    r = re.sub(r'</a></td><td>.*?</td></tr>', f'</a></td><td>{c["q"]}</td></tr>', r, count=1, flags=re.S)
    s = s[:row.end()] + r + s[row.end():]
    return h[:t.start()] + s + h[t.end():]

def add_to_lists(h, c):
    a = c["munger"] + c["sep"] + c["jobs"]
    return h.replace(a, c["munger"] + c["sep"] + c["name"] + c["sep"] + c["jobs"])

changed = 0
for pre, c in L.items():
    p = (pre + "/" if pre else "") + "index.html"
    old = open(p, encoding="utf-8").read()
    new = add_to_lists(add_row(add_card(old, c), c), c)
    if new != old:
        open(p, "w", encoding="utf-8").write(new)
        changed += 1
print(f"files changed: {changed}")
