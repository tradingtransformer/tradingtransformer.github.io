# -*- coding: utf-8 -*-
"""Retire the Simplified (zh-cn) and Traditional (zh-tw) Chinese locales.

- Every page under zh-cn/ and zh-tw/ becomes a noindex redirect stub pointing at
  the English page with the same path, so old links and search results still land.
- All other HTML loses its zh-Hans / zh-Hant hreflang alternates and the
  简体中文 / 繁體中文 links in the footer language nav.
- sitemap.xml loses the Chinese <url> entries and zh xhtml:link alternates.

Idempotent: re-running leaves files unchanged.
"""
import os, re, subprocess

BASE = "https://www.tradingtransformer.com/"
ZH = ("zh-cn", "zh-tw")

STUB = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Moved to English</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{abs}">
<meta http-equiv="refresh" content="0; url={rel}">
<script>location.replace({rel_js} + location.hash);</script>
<style>body{{font-family:-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;background:#fff;color:#1d1d1f;text-align:center;padding:80px 16px}}a{{color:#0066cc}}</style>
</head>
<body>
<p>This page has moved. <a href="{rel}">Continue to the English version</a>.</p>
</body>
</html>
"""

def tracked():
    out = subprocess.check_output(["git", "ls-files"], text=True)
    return out.split("\n")

def english_target(path):
    # "zh-cn/blog/index.html" -> "/blog/" ; "zh-tw/index.html" -> "/"
    base = path.split("/", 1)[1]
    if base == "index.html":
        return "/"
    if base.endswith("/index.html"):
        return "/" + base[: -len("index.html")]
    return "/" + base

HREFLANG_RE = re.compile(r'^[ \t]*<link rel="alternate" hreflang="zh-Han[st]"[^>]*>[ \t]*\r?\n', re.M)
LANGLINK_RE = re.compile(r'^[ \t]*<a href="[^"]*/zh-(?:cn|tw)/[^"]*"[^>]*>(?:简体中文|繁體中文)</a>[ \t]*\r?\n', re.M)

def write_if_changed(path, new):
    with open(path, encoding="utf-8") as f:
        old = f.read()
    if old != new:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
        return True
    return False

changed = 0
for path in tracked():
    if not path.endswith(".html"):
        continue
    if path.startswith(tuple(p + "/" for p in ZH)):
        rel = english_target(path)
        stub = STUB.format(abs=BASE + rel.lstrip("/"), rel=rel, rel_js='"' + rel + '"')
        changed += write_if_changed(path, stub)
        continue
    with open(path, encoding="utf-8") as f:
        html = f.read()
    new = LANGLINK_RE.sub("", HREFLANG_RE.sub("", html))
    changed += write_if_changed(path, new)

# sitemap: drop Chinese <url> blocks and zh alternates inside the others
with open("sitemap.xml", encoding="utf-8") as f:
    sm = f.read()
sm2 = re.sub(r'[ \t]*<url>\s*<loc>' + re.escape(BASE) + r'zh-(?:cn|tw)/.*?</url>[ \t]*\r?\n', "", sm, flags=re.S)
sm2 = re.sub(r'^[ \t]*<xhtml:link rel="alternate" hreflang="zh-Han[st]"[^>]*/>[ \t]*\r?\n', "", sm2, flags=re.M)
if sm2 != sm:
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sm2)
    changed += 1

print(f"files changed: {changed}")
