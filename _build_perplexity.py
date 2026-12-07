# -*- coding: utf-8 -*-
from _compare_lib import render

SLUG = "charlie-vs-perplexity.html"
COMP = "Perplexity"

def rel(p):
    base = "/" + (p + "/" if p else "")
    return (base,
            base + "charlie-vs-chatgpt.html",
            base + "charlie-vs-character-ai.html",
            base + "charlie-vs-gemini.html",
            base + "charlie-vs-apple-intelligence.html",
            base + "#faq",
            base + "#data-privacy")

content = {}

# ---------------- English ----------------
hp, gp, cp, mp, ap, fp, pp = rel("")
content[""] = {
"title": "Charlie vs Perplexity | Private AI Comparison",
"desc": "Charlie vs Perplexity: compare private conversations, live news analysis, 70 historical minds, citations, Apple devices, and price.",
 "keywords": "Charlie vs Perplexity, Perplexity alternative, private Perplexity, private AI search, AI news analysis, live headlines AI, AI without sign-in, on-device AI, Perplexity alternative iPhone, Claude Fable, DeepSeek, free Perplexity alternative",
"ogdesc": "Charlie vs Perplexity: compare private conversations, live news analysis, 70 historical minds, citations, Apple devices, and price.",
"twdesc": "Charlie vs Perplexity: compare private conversations, live news analysis, 70 historical minds, citations, Apple devices, and price.",
 "h1": "Charlie vs Perplexity",
 "subtitle": "Both turn questions into answers. Only one interprets the news for you, offers counsel from history's wisest minds, and keeps every search private with no account.",
 "intro": "Perplexity is a fast, useful answer engine: it searches the web and hands back a cited summary. <strong>Charlie — Infinity Memory</strong> goes a step further — it brings you <strong>live global headlines with one-tap analysis</strong> that interprets what the news <em>means</em>, adds <strong>counsel from history's wisest minds</strong>, and wraps it in a full Apple super app — all with <strong>no account</strong> and every conversation kept on your own device. Here's the honest comparison.",
 "glance": "At a glance",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("What it's built for", "<span class='yes'>Understanding</span> — live headlines, one-tap analysis, counsel, and 40+ workflows across your life and the markets", "Search — turning a query into a cited web answer"),
  ("News &amp; analysis", "<span class='yes'>Live global headlines</span> with one-tap analysis that interprets what a story means — not just a summary", "Summarized answers with source citations"),
  ("History's wisest minds", "<span class='yes'>Yes</span> — Geniuses: AI versions of Charlie Munger, Steve Jobs, Einstein, Marcus Aurelius and others — 70 minds in total, grounded in how they actually reasoned", "A general answer engine"),
  ("Your conversations", "<span class='yes'>Stored only on your device</span> and in your own iCloud — never warehoused or used to train", "Sent to the company's servers"),
  ("Data collection", "<span class='yes'>Limited</span> — anonymous device identifier for analytics; Apple: “Data Not Linked to You”", "Collects account, usage, and search data"),
  ("Sign-in required", "<span class='yes'>No</span> — no account, email, or phone number", "Requires an account for full use"),
  ("Beyond search", "A full Apple super app — markets, productivity, travel, education &amp; 40+ workflows, on iPhone, iPad, Mac &amp; Vision", "Primarily an answer &amp; research engine"),
  ("Price", "<span class='yes'>Free</span> to download (optional in-app purchases)", "Free tier; paid Pro for more"),
 ],
 "note": "Comparison reflects publicly available information as of June 2026. Perplexity is a trademark of its respective owner; Charlie is an independent app and is not affiliated with or endorsed by it.",
 "sections": [
  ("Analysis, not just answers", [
   "Perplexity is excellent at one thing: you ask, it searches the web and returns a summarized answer with citations. Charlie is built for the next step — <strong>understanding</strong>. Its home surface is a stream of <strong>live global headlines</strong>, and a single tap gives you <strong>analysis that interprets what a story actually means</strong> for you and the markets, drawing on many frontier models — Claude's Fable, DeepSeek, Mistral, Kimi, and Gemini. You don't just get the news; you get a reading of it.",
  ]),
  ("Private by default — no account, only anonymous device analytics", [
   "To get the most out of Perplexity you sign in, and your searches are sent to the company's servers. Charlie takes the opposite path: there's <strong>no sign-in</strong> — no email, no phone number — and your conversations are <strong>stored only on your device and in your own iCloud</strong>, never warehoused on our servers and never used to train any model. Apple's official App Privacy label for Charlie reads <a href='" + pp + "'>“Data Not Linked to You”</a>, the strictest there is. What you search stays yours.",
  ]),
  ("More than an answer engine: counsel + a full super app", [
   "Beyond the headlines, Charlie's <strong>Geniuses</strong> tab lets you bring real questions to AI versions of history's wisest minds — Charlie Munger, Steve Jobs, Marcus Aurelius, and others — 70 minds in total — grounded in how they actually reasoned. And it's a <strong>full Apple super app</strong> for iPhone, iPad, Mac, and Apple Vision: 40+ ready-made workflows across markets, productivity, travel, education, and life admin, with an investing brain built by the team behind TradingTransformer, inspired by Claude Shannon's vision of AI stock-picking.",
  ]),
 ],
 "related_heading": "Keep reading",
 "related": [
  (hp, "Charlie — Infinity Memory: the intelligent AI OS & super app"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Frequently asked questions about Charlie"),
 ],
 "faq": [
  ("Is Charlie a Perplexity alternative?", "Yes, and a broader one. Where Perplexity answers search queries with citations, Charlie gives you live global headlines with one-tap analysis that interprets what the news means, plus counsel from history's wisest minds and 40+ workflows — all with no account and every conversation kept on your own device. Apple labels it “Data Not Linked to You.”"),
  ("Does Charlie do news analysis?", "Yes. Charlie's home is a stream of live global headlines, and a single tap gives you analysis that interprets what a story means for you and the markets — drawing on many frontier models — rather than just summarizing it."),
  ("Is my search private with Charlie?", "Yes. There's no sign-in and only anonymous device analytics: your conversations and searches stay on your own device and in your own iCloud, never warehoused on our servers and never used to train models. Apple's App Privacy label reads “Data Not Linked to You.”"),
  ("Which AI models does Charlie use?", "Charlie routes each request to the best of many frontier models — Anthropic's Claude (Fable), DeepSeek, Mistral, Kimi, and Google's Gemini — instead of relying on a single one."),
  ("Is Charlie free?", "Charlie is free to download on iPhone, iPad, Mac, and Apple Vision, with optional in-app purchases. There's no account and only anonymous device analytics required to start."),
 ],
}

# ---------------- Spanish ----------------
hp, gp, cp, mp, ap, fp, pp = rel("es")
content["es"] = {
"title": "Charlie vs Perplexity | Comparativa de IA privada",
"desc": "Charlie vs Perplexity: compara chats privados, análisis de noticias, 70 mentes históricas, citas, dispositivos Apple y precio.",
 "keywords": "Charlie vs Perplexity, alternativa a Perplexity, Perplexity privado, búsqueda con IA privada, análisis de noticias con IA, titulares en directo IA, IA sin registro, IA en el dispositivo, alternativa a Perplexity iPhone, Claude Fable, DeepSeek, alternativa gratis a Perplexity",
"ogdesc": "Charlie vs Perplexity: compara chats privados, análisis de noticias, 70 mentes históricas, citas, dispositivos Apple y precio.",
"twdesc": "Charlie vs Perplexity: compara chats privados, análisis de noticias, 70 mentes históricas, citas, dispositivos Apple y precio.",
 "h1": "Charlie vs Perplexity",
 "subtitle": "Ambos convierten preguntas en respuestas. Solo uno interpreta las noticias por ti, ofrece consejo de las mentes más sabias de la historia y mantiene cada búsqueda privada sin cuenta.",
 "intro": "Perplexity es un motor de respuestas rápido y útil: busca en la web y te devuelve un resumen con citas. <strong>Charlie — Infinity Memory</strong> va un paso más allá — te trae <strong>titulares globales en directo con análisis de un toque</strong> que interpreta lo que <em>significan</em> las noticias, añade <strong>consejo de las mentes más sabias de la historia</strong> y lo envuelve en una súper app de Apple completa — todo <strong>sin cuenta</strong> y con cada conversación en tu propio dispositivo. Esta es la comparación honesta.",
 "glance": "De un vistazo",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Para qué está hecho", "<span class='yes'>Comprender</span> — titulares en directo, análisis de un toque, consejo y más de 40 flujos de trabajo de tu vida y los mercados", "Buscar — convertir una consulta en una respuesta web con citas"),
  ("Noticias y análisis", "<span class='yes'>Titulares globales en directo</span> con análisis de un toque que interpreta lo que significa una noticia — no solo un resumen", "Respuestas resumidas con citas de fuentes"),
  ("Las mentes más sabias de la historia", "<span class='yes'>Sí</span> — Geniuses: versiones de IA de Charlie Munger, Steve Jobs, Einstein, Marco Aurelio y otras — 70 mentes en total, basadas en cómo razonaban de verdad", "Un motor de respuestas general"),
  ("Tus conversaciones", "<span class='yes'>Guardadas solo en tu dispositivo</span> y en tu propio iCloud — nunca almacenadas ni usadas para entrenar", "Enviadas a los servidores de la empresa"),
  ("Recopilación de datos", "<span class='yes'>Limitada</span> — identificador anónimo para análisis; Apple: «Datos no vinculados contigo»", "Recopila datos de cuenta, uso y búsquedas"),
  ("Registro obligatorio", "<span class='yes'>No</span> — sin cuenta, correo ni número de teléfono", "Requiere una cuenta para el uso completo"),
  ("Más allá de la búsqueda", "Una súper app de Apple completa — mercados, productividad, viajes, educación y más de 40 flujos de trabajo, en iPhone, iPad, Mac y Vision", "Sobre todo un motor de respuestas e investigación"),
  ("Precio", "<span class='yes'>Gratis</span> (compras opcionales dentro de la app)", "Nivel gratuito; Pro de pago para más"),
 ],
 "note": "Comparativa basada en información pública a junio de 2026. Perplexity es una marca de su titular; Charlie es una app independiente, no afiliada ni respaldada por aquella.",
 "sections": [
  ("Análisis, no solo respuestas", [
   "Perplexity es excelente en una cosa: preguntas, busca en la web y devuelve una respuesta resumida con citas. Charlie está hecho para el paso siguiente — <strong>comprender</strong>. Su pantalla principal es un flujo de <strong>titulares globales en directo</strong>, y un solo toque te da <strong>análisis que interpreta lo que una noticia significa de verdad</strong> para ti y para los mercados, recurriendo a muchos modelos de frontera — Claude Fable, DeepSeek, Mistral, Kimi y Gemini. No solo recibes la noticia; recibes una lectura de ella.",
  ]),
  ("Privado por defecto — sin cuenta, sin recopilar nada", [
   "Para aprovechar Perplexity al máximo inicias sesión, y tus búsquedas se envían a los servidores de la empresa. Charlie hace lo contrario: <strong>no hay registro</strong> — ni correo ni número de teléfono — y tus conversaciones se <strong>guardan solo en tu dispositivo y en tu propio iCloud</strong>, nunca almacenadas en nuestros servidores ni usadas para entrenar ningún modelo. La etiqueta oficial de privacidad de Apple para Charlie dice <a href='" + pp + "'>«Datos no vinculados contigo»</a>, la más estricta que existe. Lo que buscas sigue siendo tuyo.",
  ]),
  ("Más que un motor de respuestas: consejo + una súper app completa", [
   "Más allá de los titulares, la pestaña <strong>Geniuses</strong> de Charlie te deja llevar preguntas reales a versiones de IA de las mentes más sabias de la historia — Charlie Munger, Steve Jobs, Marco Aurelio y otras — 70 mentes en total — basadas en cómo razonaban de verdad. Y es una <strong>súper app de Apple completa</strong> para iPhone, iPad, Mac y Apple Vision: más de 40 flujos de trabajo listos que abarcan mercados, productividad, viajes, educación y gestión diaria, con un cerebro inversor creado por el equipo de TradingTransformer, inspirado en la visión de Claude Shannon sobre la IA que elige acciones.",
  ]),
 ],
 "related_heading": "Sigue leyendo",
 "related": [
  (hp, "Charlie — Infinity Memory: el SO inteligente y súper app de IA"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Preguntas frecuentes sobre Charlie"),
 ],
 "faq": [
  ("¿Es Charlie una alternativa a Perplexity?", "Sí, y más amplia. Donde Perplexity responde búsquedas con citas, Charlie te da titulares globales en directo con análisis de un toque que interpreta lo que significan las noticias, además de consejo de las mentes más sabias de la historia y más de 40 flujos de trabajo — todo sin cuenta y con cada conversación en tu propio dispositivo. Apple la etiqueta como «Datos no vinculados contigo»."),
  ("¿Charlie hace análisis de noticias?", "Sí. La pantalla principal de Charlie es un flujo de titulares globales en directo, y un solo toque te da análisis que interpreta lo que una noticia significa para ti y para los mercados — recurriendo a muchos modelos de frontera — en lugar de solo resumirla."),
  ("¿Mi búsqueda es privada con Charlie?", "Sí. No hay registro ni recopilación de datos: tus conversaciones y búsquedas se quedan en tu propio dispositivo y en tu propio iCloud, nunca almacenadas en nuestros servidores ni usadas para entrenar modelos. La etiqueta de privacidad de Apple dice «Datos no vinculados contigo»."),
  ("¿Qué modelos de IA usa Charlie?", "Charlie dirige cada petición al mejor de muchos modelos de frontera — Claude (Fable) de Anthropic, DeepSeek, Mistral, Kimi y Gemini de Google — en lugar de depender de uno solo."),
  ("¿Es Charlie gratis?", "Charlie es gratis en iPhone, iPad, Mac y Apple Vision, con compras opcionales dentro de la app. No hace falta cuenta ni recopilación de datos para empezar."),
 ],
}

# ---------------- French ----------------
hp, gp, cp, mp, ap, fp, pp = rel("fr")
content["fr"] = {
"title": "Charlie vs Perplexity | Comparatif d’IA privée",
"desc": "Charlie vs Perplexity : comparez conversations privées, analyse de l’actualité, 70 esprits historiques, citations et prix.",
 "keywords": "Charlie vs Perplexity, alternative à Perplexity, Perplexity privé, recherche IA privée, analyse d'actualité IA, actualité en direct IA, IA sans inscription, IA sur l'appareil, alternative à Perplexity iPhone, Claude Fable, DeepSeek, alternative gratuite à Perplexity",
"ogdesc": "Charlie vs Perplexity : comparez conversations privées, analyse de l’actualité, 70 esprits historiques, citations et prix.",
"twdesc": "Charlie vs Perplexity : comparez conversations privées, analyse de l’actualité, 70 esprits historiques, citations et prix.",
 "h1": "Charlie vs Perplexity",
 "subtitle": "Les deux transforment les questions en réponses. Une seule interprète l'actualité pour vous, offre le conseil des plus grands esprits de l'histoire et garde chaque recherche privée, sans compte.",
 "intro": "Perplexity est un moteur de réponses rapide et utile : il cherche sur le web et vous renvoie un résumé sourcé. <strong>Charlie — Infinity Memory</strong> va un cran plus loin — il vous apporte <strong>l'actualité mondiale en direct avec une analyse en un geste</strong> qui interprète ce que l'actualité <em>signifie</em>, ajoute le <strong>conseil des plus grands esprits de l'histoire</strong> et enveloppe le tout dans une super app Apple complète — le tout <strong>sans compte</strong> et avec chaque conversation gardée sur votre propre appareil. Voici la comparaison honnête.",
 "glance": "En un coup d'œil",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Conçu pour", "<span class='yes'>Comprendre</span> — actualité en direct, analyse en un geste, conseil et plus de 40 flux de travail de votre vie et des marchés", "Chercher — transformer une requête en réponse web sourcée"),
  ("Actualité et analyse", "<span class='yes'>Actualité mondiale en direct</span> avec une analyse en un geste qui interprète ce que signifie une nouvelle — pas qu'un résumé", "Réponses résumées avec citations de sources"),
  ("Les plus grands esprits de l'histoire", "<span class='yes'>Oui</span> — Geniuses : des versions IA de Charlie Munger, Steve Jobs, Einstein, Marc Aurèle et d’autres — 70 esprits au total, ancrées dans leur vraie façon de raisonner", "Un moteur de réponses généraliste"),
  ("Vos conversations", "<span class='yes'>Stockées uniquement sur votre appareil</span> et dans votre propre iCloud — jamais entreposées ni utilisées pour entraîner", "Envoyées aux serveurs de l'entreprise"),
  ("Collecte de données", "<span class='yes'>Limitée</span> — identifiant anonyme pour l’analyse ; Apple : « Données non liées à vous »", "Collecte des données de compte, d'usage et de recherche"),
  ("Inscription requise", "<span class='yes'>Non</span> — pas de compte, d'e-mail ni de numéro de téléphone", "Nécessite un compte pour un usage complet"),
  ("Au-delà de la recherche", "Une super app Apple complète — marchés, productivité, voyage, éducation et plus de 40 flux de travail, sur iPhone, iPad, Mac et Vision", "Surtout un moteur de réponses et de recherche"),
  ("Prix", "<span class='yes'>Gratuit</span> (achats intégrés optionnels)", "Offre gratuite ; Pro payant pour plus"),
 ],
 "note": "Comparaison fondée sur des informations publiques en juin 2026. Perplexity est une marque de son détenteur respectif ; Charlie est une app indépendante, ni affiliée ni approuvée par celle-ci.",
 "sections": [
  ("De l'analyse, pas seulement des réponses", [
   "Perplexity excelle dans une chose : vous demandez, il cherche sur le web et renvoie une réponse résumée avec citations. Charlie est conçu pour l'étape suivante — <strong>comprendre</strong>. Son écran principal est un flux d'<strong>actualité mondiale en direct</strong>, et un seul geste vous donne une <strong>analyse qui interprète ce qu'une nouvelle signifie vraiment</strong> pour vous et les marchés, en faisant appel à de nombreux modèles de pointe — Claude Fable, DeepSeek, Mistral, Kimi et Gemini. Vous ne recevez pas seulement l'actualité ; vous en recevez une lecture.",
  ]),
  ("Privé par défaut — sans compte, rien de collecté", [
   "Pour tirer le meilleur de Perplexity, vous vous connectez, et vos recherches sont envoyées aux serveurs de l'entreprise. Charlie fait l'inverse : il n'y a <strong>aucune inscription</strong> — pas d'e-mail, pas de numéro de téléphone — et vos conversations sont <strong>stockées uniquement sur votre appareil et dans votre propre iCloud</strong>, jamais entreposées sur nos serveurs ni utilisées pour entraîner un modèle. L'étiquette officielle de confidentialité d'Apple pour Charlie indique <a href='" + pp + "'>« Données non liées à vous »</a>, la plus stricte qui soit. Ce que vous cherchez reste à vous.",
  ]),
  ("Plus qu'un moteur de réponses : du conseil + une super app complète", [
   "Au-delà de l'actualité, l'onglet <strong>Geniuses</strong> de Charlie vous laisse apporter de vraies questions à des versions IA des plus grands esprits de l'histoire — Charlie Munger, Steve Jobs, Marc Aurèle et d’autres — 70 esprits au total — ancrées dans leur vraie façon de raisonner. Et c'est une <strong>super app Apple complète</strong> pour iPhone, iPad, Mac et Apple Vision : plus de 40 flux de travail prêts à l'emploi couvrant marchés, productivité, voyage, éducation et gestion du quotidien, avec un cerveau d'investisseur créé par l'équipe de TradingTransformer, inspiré par la vision de Claude Shannon d'une IA qui choisit les actions.",
  ]),
 ],
 "related_heading": "À lire ensuite",
 "related": [
  (hp, "Charlie — Infinity Memory : l'OS intelligent et la super app IA"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Questions fréquentes sur Charlie"),
 ],
 "faq": [
  ("Charlie est-elle une alternative à Perplexity ?", "Oui, et plus large. Là où Perplexity répond aux recherches avec des citations, Charlie vous donne l'actualité mondiale en direct avec une analyse en un geste qui interprète ce que signifie l'actualité, plus le conseil des plus grands esprits de l'histoire et plus de 40 flux de travail — le tout sans compte et avec chaque conversation gardée sur votre propre appareil. Apple l'étiquette « Données non liées à vous »."),
  ("Charlie fait-elle de l'analyse d'actualité ?", "Oui. L'écran principal de Charlie est un flux d'actualité mondiale en direct, et un seul geste vous donne une analyse qui interprète ce qu'une nouvelle signifie pour vous et les marchés — en faisant appel à de nombreux modèles de pointe — plutôt que de simplement la résumer."),
  ("Ma recherche est-elle privée avec Charlie ?", "Oui. Il n'y a aucune inscription ni collecte de données : vos conversations et recherches restent sur votre propre appareil et dans votre propre iCloud, jamais entreposées sur nos serveurs ni utilisées pour entraîner des modèles. L'étiquette de confidentialité d'Apple indique « Données non liées à vous »."),
  ("Quels modèles d'IA Charlie utilise-t-elle ?", "Charlie route chaque requête vers le meilleur de nombreux modèles de pointe — Claude (Fable) d'Anthropic, DeepSeek, Mistral, Kimi et Gemini de Google — au lieu de dépendre d'un seul."),
  ("Charlie est-elle gratuite ?", "Charlie est gratuite sur iPhone, iPad, Mac et Apple Vision, avec des achats intégrés optionnels. Aucun compte ni seulement un identifiant anonyme pour l’analyse n'est nécessaire pour commencer."),
 ],
}

# ---------------- Japanese ----------------
hp, gp, cp, mp, ap, fp, pp = rel("ja")
content["ja"] = {
"title": "Charlie vs Perplexity｜プライベートAI比較",
"desc": "Charlie と Perplexity を比較。非公開の会話、ニュース分析、歴史上の70人、引用、Apple端末、料金の違いを解説します。",
 "keywords": "Charlie vs Perplexity, Perplexity 代替, プライベート Perplexity, プライベート AI 検索, AI ニュース分析, ライブニュース AI, サインイン不要 AI, オンデバイス AI, Perplexity 代替 iPhone, Claude Fable, DeepSeek, 無料 Perplexity 代替",
"ogdesc": "Charlie と Perplexity を比較。非公開の会話、ニュース分析、歴史上の70人、引用、Apple端末、料金の違いを解説します。",
"twdesc": "Charlie と Perplexity を比較。非公開の会話、ニュース分析、歴史上の70人、引用、Apple端末、料金の違いを解説します。",
 "h1": "Charlie vs Perplexity",
 "subtitle": "どちらも問いを回答に変えます。しかし、ニュースをあなたのために解釈し、歴史上の賢人の助言を提供し、すべての検索をアカウント不要で非公開に保つのは一方だけです。",
 "intro": "Perplexity は速くて便利な回答エンジンです。ウェブを検索し、出典つきの要約を返します。<strong>Charlie — Infinity Memory</strong> はもう一歩進みます。<strong>ワンタップ分析つきのライブ世界ニュース</strong>で、その出来事が何を<em>意味するか</em>を解釈し、<strong>歴史上の賢人の助言</strong>を加え、フル機能の Apple スーパーアプリに包みます — すべて<strong>アカウント不要</strong>で、会話はあなた自身のデバイスに保たれます。これが率直な比較です。",
 "glance": "ひと目でわかる比較",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("何のためのものか", "<span class='yes'>理解</span> — ライブニュース、ワンタップ分析、助言、暮らしと市場にわたる40以上のワークフロー", "検索 — 問い合わせを出典つきのウェブ回答に変える"),
  ("ニュースと分析", "<span class='yes'>ライブ世界ニュース</span>＋ワンタップ分析。記事が何を意味するかを解釈 — 単なる要約ではありません", "出典を引いた要約回答"),
  ("歴史上の賢人", "<span class='yes'>あり</span> — Geniuses：チャーリー・マンガー、スティーブ・ジョブズ、アインシュタイン、マルクス・アウレリウスなど70人のAI版。実際の考え方に基づく", "汎用の回答エンジン"),
  ("あなたの会話", "<span class='yes'>あなたのデバイス</span>とあなた自身の iCloud だけに保存 — 蓄積も学習利用もされません", "企業のサーバーに送信"),
  ("データ収集", "<span class='yes'>限定的</span> — 分析用の匿名端末識別子のみ。Apple：「ユーザに関連付けられないデータ」", "アカウント・利用状況・検索のデータを収集"),
  ("サインイン", "<span class='yes'>不要</span> — アカウントもメールも電話番号も不要", "本格利用にアカウントが必要"),
  ("検索の先", "フル機能の Apple スーパーアプリ — 市場、生産性、旅行、教育、40以上のワークフロー。iPhone・iPad・Mac・Vision 対応", "主に回答・リサーチエンジン"),
  ("価格", "<span class='yes'>無料</span>（オプションのアプリ内課金あり）", "無料プラン。さらに使うには有料 Pro"),
 ],
 "note": "本比較は2026年6月時点の公開情報に基づきます。Perplexity は各権利者の商標です。Charlie は独立したアプリであり、提携や承認はありません。",
 "sections": [
  ("回答だけでなく、分析を", [
   "Perplexity はひとつのことに優れています。尋ねれば、ウェブを検索し、出典つきの要約回答を返します。Charlie はその次の一歩 — <strong>理解</strong> のために作られています。ホーム画面は<strong>ライブ世界ニュース</strong>の流れで、ワンタップで、その出来事があなたと市場にとって<strong>本当は何を意味するかを解釈する分析</strong>が得られます。多数のフロンティアモデル — Claude Fable、DeepSeek、Mistral、Kimi、Gemini — を活用します。ニュースを受け取るだけでなく、その読み解きが得られます。",
  ]),
  ("既定でプライベート — アカウントなし、何も収集しない", [
   "Perplexity を最大限使うにはサインインし、検索は企業のサーバーに送られます。Charlie は逆です。<strong>サインインは不要</strong> — メールも電話番号もなく — あなたの会話は<strong>あなたのデバイスとあなた自身の iCloud だけに保存</strong>され、私たちのサーバーに蓄積されることも、どのモデルの学習に使われることもありません。Apple 公式の Charlie のプライバシーラベルは <a href='" + pp + "'>「ユーザに関連付けられないデータ」</a> — 最も厳格なラベルです。あなたが検索したものは、あなたのものです。",
  ]),
  ("回答エンジン以上：助言＋フル機能のスーパーアプリ", [
   "ニュースの先で、Charlie の <strong>Geniuses</strong> タブでは、本当の問いを歴史上の賢人のAI版 — チャーリー・マンガー、スティーブ・ジョブズ、マルクス・アウレリウスなど70人 — に持ち込めます。いずれも実際の考え方に基づいています。そして iPhone・iPad・Mac・Apple Vision のための<strong>フル機能の Apple スーパーアプリ</strong>です。市場・生産性・旅行・教育・生活の雑務にわたる40以上の即戦力ワークフローと、TradingTransformer チームが作り、クロード・シャノンのAI株式選択のビジョンに着想を得た投資する頭脳を備えます。",
  ]),
 ],
 "related_heading": "あわせて読む",
 "related": [
  (hp, "Charlie — Infinity Memory：インテリジェントAI OS・スーパーアプリ"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Charlie についてのよくある質問"),
 ],
 "faq": [
  ("Charlie は Perplexity の代替になりますか？", "はい、しかもより広範です。Perplexity が出典つきで検索に答えるのに対し、Charlie はワンタップ分析つきのライブ世界ニュースで、その意味を解釈し、さらに歴史上の賢人の助言と40以上のワークフローを提供します — すべてアカウント不要で、会話はあなた自身のデバイスに保たれます。Apple のラベルは「ユーザに関連付けられないデータ」です。"),
  ("Charlie はニュース分析をしますか？", "はい。Charlie のホームはライブ世界ニュースの流れで、ワンタップで、その出来事があなたと市場にとって何を意味するかを解釈する分析が得られます — 多数のフロンティアモデルを活用し — 単に要約するだけではありません。"),
  ("Charlie では私の検索はプライベートですか？", "はい。サインイン不要で、分析には匿名の端末識別子のみを使用します。あなたの会話と検索はあなた自身のデバイスとあなた自身の iCloud に残り、私たちのサーバーに蓄積されることも、モデルの学習に使われることもありません。Apple のプライバシーラベルは「ユーザに関連付けられないデータ」です。"),
  ("Charlie はどのAIモデルを使いますか？", "Charlie はリクエストごとに、Anthropic の Claude（Fable）、DeepSeek、Mistral、Kimi、Google の Gemini など多数のフロンティアモデルから最適なものを選びます。単一のモデルに頼りません。"),
  ("Charlie は無料ですか？", "Charlie は iPhone・iPad・Mac・Apple Vision で無料で、オプションのアプリ内課金があります。始めるのにアカウントもアカウント不要で、分析には匿名端末識別子のみを使用です。"),
 ],
}



render(SLUG, COMP, content)
