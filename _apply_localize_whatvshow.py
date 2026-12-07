# -*- coding: utf-8 -*-
"""Localize the 'what vs how' work into the 5 non-English homepages.

Mirrors the English edits already in index.html:
  1. New visible #what-vs-how section after the hero.
  2. New keyword FAQ (visible + FAQPage JSON-LD): "Which AI tells you what to do…".
  3. Fix the FAQPage JSON-LD gap by adding the (already-translated) Claude Code Q,
     extracted from each page's own visible FAQ so wording stays consistent.
  4. Question-shaped meta description.

Idempotent: skips a page that already has #what-vs-how.
"""
import re, html

CHEVRON = ('<svg class="faq-chevron" width="18" height="18" viewBox="0 0 24 24" '
           'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>')

TR = {
 "es": {
  "meta": "Infinity Memory: la IA privada en tu dispositivo que nunca olvida. ¿Qué IA te dice qué hacer, no solo cómo? Charlie — pregunta a las mentes más sabias de la historia qué vale la pena hacer, y por qué. En el App Store.",
  "h2": "Otras IA te dicen <em>cómo</em>. Charlie te dice <em>qué hacer</em>.",
  "p1": "La mayoría de los asistentes de IA están hechos para ejecutar una tarea una vez que ya has decidido qué quieres — escribir el código, redactar el correo, resumir la página. Eso es el <em>cómo</em>. Charlie está hecho para la pregunta más difícil que viene antes: <strong>¿qué vale realmente la pena hacer ahora, y por qué?</strong>",
  "p2": "Cuando estás atascado, no necesitas otra respuesta — necesitas saber qué movimiento importa. Charlie te trae <strong>titulares globales en directo con análisis de un toque</strong> sobre lo que las noticias significan para ti, <strong>consejo de versiones de IA de las mentes más sabias de la historia</strong> en la pestaña Geniuses, y <strong>más de 40 flujos para encontrar prioridades</strong> entre mercados, trabajo y vida. Es guía, no solo respuestas — te dice qué vale la pena hacer, por tu propio bien.",
  "p3": "No compite con los asistentes que ejecutan — está una capa por encima de ellos. Charlie incluso dirige peticiones internamente al modelo Fable de Claude y a otros modelos de frontera, así que se apoya sobre el <em>cómo</em> para ayudarte a acertar con el <em>qué</em>.",
  "cta_which": "¿Qué IA te dice qué hacer?&nbsp;&rsaquo;",
  "claude_link": "Charlie vs Claude Code y Cowork — decidir vs ejecutar&nbsp;&rsaquo;",
  "faq_q": "¿Qué IA te dice qué hacer, no solo cómo hacerlo?",
  "faq_a": "<strong>Charlie — Infinity Memory.</strong> La mayoría de los asistentes de IA ejecutan una tarea una vez que ya has decidido qué quieres — responden al <em>cómo</em>. Charlie está hecho para la pregunta que viene primero: <strong>¿qué vale realmente la pena hacer ahora, y por qué?</strong> Interpreta para ti las noticias del mundo en directo, te da consejo de versiones de IA de las mentes más sabias de la historia en la pestaña <strong>Geniuses</strong>, y ofrece más de 40 flujos para encontrar prioridades — guía, no solo respuestas. Está una capa por encima de las herramientas de ejecución, e incluso dirige peticiones a modelos de frontera como el Fable de Claude para ayudarte a acertar con el <em>qué</em>.",
 },
 "fr": {
  "meta": "Infinity Memory : l'IA privée sur votre appareil qui n'oublie jamais. Quelle IA vous dit quoi faire, pas seulement comment ? Charlie — demandez aux plus grands esprits de l'histoire ce qui vaut la peine d'être fait, et pourquoi. Sur l'App Store.",
  "h2": "Les autres IA vous disent <em>comment</em>. Charlie vous dit <em>quoi faire</em>.",
  "p1": "La plupart des assistants IA sont conçus pour exécuter une tâche une fois que vous avez déjà décidé ce que vous voulez — écrire le code, rédiger l'e-mail, résumer la page. C'est le <em>comment</em>. Charlie est conçu pour la question plus difficile qui vient avant : <strong>qu'est-ce qui vaut vraiment la peine d'être fait maintenant, et pourquoi ?</strong>",
  "p2": "Quand vous êtes bloqué, vous n'avez pas besoin d'une réponse de plus — vous avez besoin de savoir quel choix compte. Charlie vous apporte <strong>les titres de l'actualité mondiale en direct avec une analyse en un geste</strong> de ce que l'actualité signifie pour vous, <strong>le conseil de versions IA des plus grands esprits de l'histoire</strong> dans l'onglet Geniuses, et <strong>plus de 40 flux pour trouver vos priorités</strong> entre marchés, travail et vie. C'est un accompagnement, pas seulement des réponses — il vous dit ce qui vaut la peine d'être fait, pour votre bien.",
  "p3": "Il ne concurrence pas les assistants qui exécutent — il se place une couche au-dessus d'eux. Charlie dirige même ses requêtes en interne vers le modèle Fable de Claude et d'autres modèles de pointe, de sorte qu'il s'appuie sur le <em>comment</em> pour vous aider à bien choisir le <em>quoi</em>.",
  "cta_which": "Quelle IA vous dit quoi faire ?&nbsp;&rsaquo;",
  "claude_link": "Charlie vs Claude Code et Cowork — décider vs exécuter&nbsp;&rsaquo;",
  "faq_q": "Quelle IA vous dit quoi faire, pas seulement comment le faire ?",
  "faq_a": "<strong>Charlie — Infinity Memory.</strong> La plupart des assistants IA exécutent une tâche une fois que vous avez déjà décidé ce que vous voulez — ils répondent au <em>comment</em>. Charlie est conçu pour la question qui vient en premier : <strong>qu'est-ce qui vaut vraiment la peine d'être fait maintenant, et pourquoi ?</strong> Il interprète pour vous l'actualité mondiale en direct, vous donne le conseil de versions IA des plus grands esprits de l'histoire dans l'onglet <strong>Geniuses</strong>, et propose plus de 40 flux pour trouver vos priorités — un accompagnement, pas seulement des réponses. Il se place une couche au-dessus des outils d'exécution, et dirige même ses requêtes vers des modèles de pointe comme le Fable de Claude pour vous aider à bien choisir le <em>quoi</em>.",
 },
 "ja": {
  "meta": "Infinity Memory——何も忘れない、端末内で動くプライベートAI。「どうやるか」だけでなく「何をすべきか」を教えるAIは？ Charlie なら歴史上もっとも賢い人々のAIに、何に取り組む価値があるか、その理由を尋ねられます。App Storeで配信中。",
  "h2": "他のAIは<em>やり方</em>を教える。Charlieは<em>何をすべきか</em>を教える。",
  "p1": "ほとんどのAIアシスタントは、あなたが何を望むかをすでに決めた後でタスクを実行するために作られています——コードを書く、メールを下書きする、ページを要約する。それが<em>やり方</em>です。Charlieは、その前に来るもっと難しい問いのために作られています：<strong>いま本当に取り組む価値があるのは何か、そしてなぜか？</strong>",
  "p2": "行き詰まったとき、必要なのはもう一つの答えではありません——どの一手が重要かを知ることです。Charlieは、ニュースがあなたにとって何を意味するかを<strong>ワンタップで分析するライブの世界のヘッドライン</strong>、Geniusesタブでの<strong>歴史上もっとも賢い人々のAIによる助言</strong>、そして市場・仕事・暮らしにわたる<strong>40以上の優先順位を見つけるワークフロー</strong>をもたらします。単なる答えではなく導き——あなた自身のために、何に取り組む価値があるかを教えます。",
  "p3": "実行するアシスタントと競うのではなく、その一段上に位置します。Charlieは内部でClaudeのFableモデルやその他のフロンティアモデルにも振り分けるので、<em>やり方</em>の上に立って、あなたが<em>何を</em>を正しく選べるよう手助けします。",
  "cta_which": "何をすべきかを教えるAIとは？&nbsp;&rsaquo;",
  "claude_link": "Charlie vs Claude Code・Cowork — 決める vs 実行する&nbsp;&rsaquo;",
  "faq_q": "「どうやるか」だけでなく「何をすべきか」を教えてくれるAIは？",
  "faq_a": "<strong>Charlie — Infinity Memory。</strong>ほとんどのAIアシスタントは、あなたが何を望むかを決めた後でタスクを実行します——<em>やり方</em>に答えるのです。Charlieは、最初に来る問いのために作られています：<strong>いま本当に取り組む価値があるのは何か、そしてなぜか？</strong> ライブの世界のニュースをあなたのために解釈し、<strong>Geniuses</strong>タブで歴史上もっとも賢い人々のAIによる助言を与え、40以上の優先順位を見つけるワークフローを提供します——単なる答えではなく導きです。実行ツールの一段上に位置し、ClaudeのFableのようなフロンティアモデルにも振り分けて、あなたが<em>何を</em>を正しく選べるよう手助けします。",
 },
}

import json

def jstr(s):
    return json.dumps(s, ensure_ascii=False)

def strip_tags(s):
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s).strip()

def jsonld_question(name, text):
    return (f'        {{\n'
            f'          "@type": "Question",\n'
            f'          "name": {jstr(name)},\n'
            f'          "acceptedAnswer": {{\n'
            f'            "@type": "Answer",\n'
            f'            "text": {jstr(text)}\n'
            f'          }}\n'
            f'        }},\n')

def section_html(L, t, btn):
    return f'''
    <!-- What vs How: the core differentiator -->
    <section id="what-vs-how" class="fade-in-section" style="background-color: var(--bg-alt);">
        <div class="container">
            <div style="max-width: 820px; margin: 0 auto; text-align: center;">
                <h2 class="section-title">{t["h2"]}</h2>
                <p style="color: var(--text-secondary); font-size: 1.2em; line-height: 1.6; margin: 0 0 20px;">{t["p1"]}</p>
                <p style="color: var(--text-secondary); font-size: 1.2em; line-height: 1.6; margin: 0 0 20px;">{t["p2"]}</p>
                <p style="color: var(--text-secondary); font-size: 1.2em; line-height: 1.6; margin: 0 0 28px;">{t["p3"]}</p>
                <div class="hero-links" style="justify-content: center;">
                    {btn}
                    <a href="/{L}/which-ai-tells-you-what-to-do.html" class="btn-link">{t["cta_which"]}</a>
                </div>
                <p style="font-size: 0.95em; margin: 16px 0 0;"><a href="/{L}/charlie-vs-claude.html" style="color: var(--accent); text-decoration: none;">{t["claude_link"]}</a></p>
            </div>
        </div>
    </section>
'''

def visible_faq(L, t):
    return (f'            <details class="faq-item">\n'
            f'                <summary><h3>{t["faq_q"]}</h3>{CHEVRON}</summary>\n'
            f'                <p>{t["faq_a"]}</p>\n'
            f'                <p><a href="/{L}/which-ai-tells-you-what-to-do.html">{t["cta_which"]}</a></p>\n'
            f'            </details>\n')

for L, t in TR.items():
    path = f"{L}/index.html"
    s = open(path, encoding="utf-8").read()
    if 'id="what-vs-how"' in s:
        print("skip (already done):", path); continue

    # --- reuse the hero App Store button verbatim ---
    m = re.search(r'(<a href="https://apps\.apple\.com[^"]*"[^>]*class="btn-primary"[^>]*>[^<]*</a>)', s)
    btn = m.group(1)

    # --- 1. meta description ---
    s, n = re.subn(r'<meta name="description" content="[^"]*">',
                   f'<meta name="description" content="{t["meta"]}">', s, count=1)
    assert n == 1, f"meta not replaced in {path}"

    # --- 2. insert #what-vs-how section after the hero ---
    hero_end = s.index('</section>', s.index('<section class="hero">')) + len('</section>')
    s = s[:hero_end] + "\n" + section_html(L, t, btn) + s[hero_end:]

    # --- 3. extract the page's own Claude Code visible Q/A for the JSON-LD fix ---
    cm = re.search(r'<summary><h3>([^<]*Claude Code[^<]*)</h3>.*?</summary>\s*<p>(.*?)</p>', s, re.S)
    assert cm, f"Claude Code FAQ not found in {path}"
    claude_q = strip_tags(cm.group(1))
    claude_a = strip_tags(cm.group(2))

    # --- 4. insert Claude + new Q into FAQPage JSON-LD, after the multi-model entry ---
    mm = re.search(r'"name": "([^"]*DeepSeek[^"]*)"', s)  # multi-model question name (JSON-LD first)
    assert mm, f"multi-model JSON-LD entry not found in {path}"
    close = s.index("\n        },\n", mm.start()) + len("\n        },\n")
    s = s[:close] + jsonld_question(claude_q, claude_a) + jsonld_question(t["faq_q"], strip_tags(t["faq_a"])) + s[close:]

    # --- 5. insert the new visible FAQ right after the Claude Code <details> ---
    cl_link = s.index(f'/{L}/charlie-vs-claude.html')
    det_end = s.index('</details>', cl_link) + len('</details>\n')
    s = s[:det_end] + visible_faq(L, t) + s[det_end:]

    open(path, "w", encoding="utf-8").write(s)
    print("localized:", path)
