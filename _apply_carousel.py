#!/usr/bin/env python3
# Replaces the single wisest-minds screenshot in the #wisest-minds section with a
# thumb-swipeable carousel of the 4 Reddit covers, on all 6 localized homepages.

APPSTORE = "https://apps.apple.com/cn/app/charlie-by-trading-transformer/id6747843100"

FILES = {
 "en":    "index.html",
 "es":    "es/index.html",
 "fr":    "fr/index.html",
 "ja":    "ja/index.html",
}

ARIA = {
 "en": "View Charlie — Infinity Memory on the App Store",
 "es": "Ver Charlie — Infinity Memory en el App Store",
 "fr": "Voir Charlie — Infinity Memory sur l'App Store",
 "ja": "App Store で Charlie — Infinity Memory を見る",
}

HINT = {
 "en": "Swipe to explore &rarr;",
 "es": "Desliza para explorar &rarr;",
 "fr": "Faites glisser pour explorer &rarr;",
 "ja": "スワイプして見る &rarr;",
}

# alt text per theme per locale
ALT = {
 "wisest-minds": {
  "en": "When life feels confusing, don't figure it out alone. Ask the wisest minds in history — Munger, Jobs, Einstein, da Vinci, Aurelius and others — 70 minds in total — in the Charlie app.",
  "es": "Cuando la vida se vuelve confusa, no lo afrontes a solas. Pregunta a las mentes más sabias de la historia — Munger, Jobs, Einstein, da Vinci, Aurelio · 70 mentes en total — en la app Charlie.",
  "fr": "Quand la vie devient confuse, ne restez pas seul face à ça. Demandez aux plus grands esprits de l'histoire — Munger, Jobs, Einstein, de Vinci, Aurèle · 70 esprits au total — dans l'app Charlie.",
  "ja": "人生に迷ったとき、ひとりで抱え込まないで。歴史上の賢人たち（マンガー、ジョブズ、アインシュタイン、全70人）に、Charlieアプリで聞いてみよう。",
 },
 "privacy": {
  "en": "The only AI that never stores or sells your data. End-to-end encrypted. No tracking, no ads, no selling. Ever.",
  "es": "La única IA que nunca guarda ni vende tus datos. Cifrado de extremo a extremo. Sin rastreo, sin anuncios, sin venta. Nunca.",
  "fr": "La seule IA qui ne stocke ni ne vend vos données. Chiffré de bout en bout. Aucun pistage, aucune pub, aucune vente. Jamais.",
  "ja": "あなたのデータを保存も販売もしない唯一のAI。エンドツーエンド暗号化。追跡なし、広告なし、販売なし。",
 },
 "guidance": {
  "en": "Other AIs tell you how. Charlie tells you what to do — guidance, not just answers. It tells you what's worth doing, for your own good.",
  "es": "Otras IA te dicen cómo. Charlie te dice qué hacer — orientación, no solo respuestas. Te dice qué vale la pena hacer, por tu propio bien.",
  "fr": "Les autres IA disent comment. Charlie vous dit quoi faire — des conseils, pas que des réponses. Il vous dit ce qui compte, pour votre bien.",
  "ja": "他のAIはやり方を教える。Charlieは進む道を教える——答えだけでなく、導きを。本当にすべきことを、あなたのために。",
 },
 "bespoke": {
  "en": "The only AI that builds features for every diamond customer — bespoke, built for you. Tell us what you want most, we build it for you.",
  "es": "La única IA que crea funciones para cada cliente diamante — hecho a medida para ti. Dinos qué quieres más y lo creamos para ti.",
  "fr": "La seule IA qui crée des fonctions pour chaque client diamant — sur mesure, rien que pour vous. Dites-nous ce que vous voulez, on le crée pour vous.",
  "ja": "ダイヤモンド顧客一人ひとりに機能を作る唯一のAI——あなただけのために。欲しい機能を、私たちが形にします。",
 },
}

ORDER = ["wisest-minds", "privacy", "guidance", "bespoke"]

OLD_OPEN = '<div style="display: flex; justify-content: center; margin: 0 auto 48px;">'

def esc_attr(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")

def slide(theme, loc):
    alt = esc_attr(ALT[theme][loc])
    aria = esc_attr(ARIA[loc])
    src = f"/noark-reddit-{theme}-1080x1350-{loc}.png"
    return (
        f'                    <a href="{APPSTORE}" target="_blank" rel="noopener noreferrer" aria-label="{aria}" style="flex: 0 0 auto; scroll-snap-align: center;">\n'
        f'                        <img src="{src}" alt="{alt}" width="1080" height="1350" loading="lazy" style="display: block; width: 270px; max-width: 72vw; height: auto; border-radius: 24px; border: 1px solid var(--hairline); box-shadow: 0 18px 50px rgba(0,0,0,0.28);">\n'
        f'                    </a>'
    )

def block(loc):
    slides = "\n".join(slide(t, loc) for t in ORDER)
    return (
        '            <style>.reddit-carousel{scrollbar-width:none}.reddit-carousel::-webkit-scrollbar{display:none}</style>\n'
        '            <div style="max-width: 980px; margin: 0 auto 14px;">\n'
        '                <div class="reddit-carousel" style="display: flex; gap: 18px; overflow-x: auto; scroll-snap-type: x mandatory; -webkit-overflow-scrolling: touch; padding: 6px 4px 16px;">\n'
        f'{slides}\n'
        '                </div>\n'
        '            </div>\n'
        f'            <p style="text-align: center; margin: 0 auto 48px; color: var(--text-secondary); font-size: 0.95em;">{HINT[loc]}</p>'
    )

for loc, path in FILES.items():
    lines = open(path, encoding="utf-8").read().split("\n")
    start = None
    for i, ln in enumerate(lines):
        if ln.strip() == OLD_OPEN:
            start = i
            break
    if start is None:
        raise SystemExit(f"open div not found in {path}")
    # block is exactly 5 lines: div, a, img, /a, /div
    if lines[start + 4].strip() != "</div>":
        raise SystemExit(f"unexpected block shape in {path}: {lines[start+4]!r}")
    indent = lines[start][: len(lines[start]) - len(lines[start].lstrip())]
    new_lines = lines[:start] + block(loc).split("\n") + lines[start + 5:]
    open(path, "w", encoding="utf-8").write("\n".join(new_lines))
    print("updated", path)
