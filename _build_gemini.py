# -*- coding: utf-8 -*-
from _compare_lib import render

SLUG = "charlie-vs-gemini.html"
COMP = "Google Gemini"

def rel(p):
    base = "/" + (p + "/" if p else "")
    return (base,
            base + "charlie-vs-chatgpt.html",
            base + "charlie-vs-character-ai.html",
            base + "charlie-vs-apple-intelligence.html",
            base + "#faq",
            base + "#data-privacy")

content = {}

# ---------------- English ----------------
hp, gp, cp, ap, fp, pp = rel("")
content[""] = {
"title": "Charlie vs Gemini | Private AI Comparison",
"desc": "Charlie vs Gemini: compare privacy, sign-in, 70 historical minds, multi-model routing, Apple device support, and price.",
 "keywords": "Charlie vs Gemini, Google Gemini alternative, private Gemini, AI without Google account, no-ads AI, on-device AI, multi-model AI app, Gemini alternative iPhone, Claude Fable, DeepSeek, Mistral, Kimi, free Gemini alternative",
"ogdesc": "Charlie vs Gemini: compare privacy, sign-in, 70 historical minds, multi-model routing, Apple device support, and price.",
"twdesc": "Charlie vs Gemini: compare privacy, sign-in, 70 historical minds, multi-model routing, Apple device support, and price.",
 "h1": "Charlie vs Google Gemini",
 "subtitle": "Both are powerful AI assistants. Only one collects nothing, shows no ads, and answers to you alone — while still using Gemini as one of many models.",
 "intro": "Google Gemini is a capable assistant — built by a company whose core business is advertising, and woven into the Google account that already follows you across the web. <strong>Charlie — Infinity Memory</strong> answers to a different master: <strong>you</strong>. No ads, only anonymous device analytics, every conversation on your own device — and it still draws on <strong>many frontier models, Gemini included</strong>. Here's the honest comparison.",
 "glance": "At a glance",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Who the AI serves", "<span class='yes'>Only you</span> — never monetizes your attention or data; 50% of app profits pledged to education", "Built by Google, whose core business is advertising; part of the wider Google ecosystem"),
  ("Your conversations", "<span class='yes'>Stored only on your device</span> and in your own iCloud — never warehoused or used to train", "Tied to your Google account; activity can be reviewed and used to improve Google's services"),
  ("Data collection", "<span class='yes'>Limited</span> — anonymous device identifier for analytics; Apple: “Data Not Linked to You”", "Collects account, usage, and conversation data"),
  ("Sign-in required", "<span class='yes'>No</span> — no account, email, or phone number", "Requires a Google account"),
  ("AI models", "<span class='yes'>Many frontier models</span> — Claude's Fable, DeepSeek, Mistral, Kimi, and Gemini — the best picked per task", "Google's Gemini models only"),
  ("History's wisest minds", "<span class='yes'>Yes</span> — Geniuses: AI versions of Charlie Munger, Steve Jobs, Einstein, Marcus Aurelius and others — 70 minds in total, grounded in how they actually reasoned", "A single general-purpose assistant"),
  ("Beyond chat", "A full Apple super app — live headlines with one-tap analysis, markets, productivity, travel, education &amp; 40+ workflows, on iPhone, iPad, Mac &amp; Vision", "An assistant across Google's apps and services"),
  ("Price", "<span class='yes'>Free</span> to download (optional in-app purchases)", "Free tier; paid plans for more"),
 ],
 "note": "Comparison reflects publicly available information as of June 2026. Google and Gemini are trademarks of Google LLC; Charlie is an independent app and is not affiliated with or endorsed by it.",
 "sections": [
  ("Who the AI works for", [
   "This is the difference that matters most. Google's core business is <strong>advertising</strong>, and Gemini lives inside the same account that already tracks your search, your email, and your browsing. Charlie has no ad business and nothing to sell: it <strong>serves only you</strong>, never monetizes your attention or your data, and pledges 50% of app profits to education.",
   "Concretely, that means <strong>no sign-in</strong> — no Google account, no email, no phone number — and your conversations <strong>stored only on your device and in your own iCloud</strong>. Apple's official App Privacy label for Charlie reads <a href='" + pp + "'>“Data Not Linked to You”</a>, the strictest there is.",
  ]),
  ("Yes, Charlie uses Gemini too — as one of many", [
   "You don't have to give up Gemini's strengths to get privacy. Charlie routes each request to the best of <strong>many frontier models</strong> — Anthropic's Claude (Fable), DeepSeek, Mistral, Kimi, and Google's Gemini among them — so you get Gemini-class capability when it's the right tool, without being locked to a single provider. The difference: your content runs through these models' APIs without being stored on our servers or tied to an ad profile.",
  ]),
  ("More than an assistant: a private Apple super app", [
   "Gemini is an assistant spread across Google's apps. Charlie is a <strong>full Apple super app</strong> built for iPhone, iPad, Mac, and Apple Vision: live global headlines with one-tap analysis, 40+ ready-made workflows across markets, productivity, travel, education, and life admin, and an investing brain built by the team behind TradingTransformer, inspired by Claude Shannon's vision of AI stock-picking. Its <strong>Geniuses</strong> tab lets you bring real questions to AI versions of history's wisest minds — Charlie Munger, Steve Jobs, Marcus Aurelius, and others — 70 minds in total — grounded in how they actually reasoned.",
  ]),
 ],
 "related_heading": "Keep reading",
 "related": [
  (hp, "Charlie — Infinity Memory: the intelligent AI OS & super app"),
  (gp, "Charlie vs ChatGPT"),
  (cp, "Charlie vs Character.AI"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Frequently asked questions about Charlie"),
 ],
 "faq": [
  ("Is Charlie a private Google Gemini alternative?", "Yes. Charlie gives you frontier-model AI without a Google account and without data collection: your conversations stay on your own device and in your own iCloud, never used to train any model. Apple labels it “Data Not Linked to You.” It also routes to many models — including Gemini — and is a full Apple super app."),
  ("Does Charlie use my data for ads?", "No. Charlie shows no ads and never monetizes your attention or your data. It has no advertising business and collects only an anonymous device identifier for analytics — Apple's App Privacy label reads “Data Not Linked to You.” It serves only you."),
  ("Does Charlie use Gemini too?", "Yes — Gemini is one of the several frontier models Charlie can route to, alongside Anthropic's Claude (Fable), DeepSeek, Mistral, and Kimi. You get Gemini-class capability when it's the best tool, but your content isn't stored on our servers or tied to a Google ad profile."),
  ("Does Charlie need a Google account or sign-in?", "No. There's no account of any kind — no Google sign-in, no email, no phone number. You download Charlie and start, and nothing ties what you ask to who you are."),
  ("Is Charlie free?", "Charlie is free to download on iPhone, iPad, Mac, and Apple Vision, with optional in-app purchases. There's no account and only anonymous device analytics required to start."),
 ],
}

# ---------------- Spanish ----------------
hp, gp, cp, ap, fp, pp = rel("es")
content["es"] = {
"title": "Charlie vs Gemini | Comparativa de IA privada",
"desc": "Charlie vs Gemini: compara privacidad, registro, 70 mentes históricas, múltiples modelos, dispositivos Apple y precio.",
 "keywords": "Charlie vs Gemini, alternativa a Google Gemini, Gemini privado, IA sin cuenta de Google, IA sin anuncios, IA en el dispositivo, app de IA multimodelo, alternativa a Gemini iPhone, Claude Fable, DeepSeek, Mistral, Kimi, alternativa gratis a Gemini",
"ogdesc": "Charlie vs Gemini: compara privacidad, registro, 70 mentes históricas, múltiples modelos, dispositivos Apple y precio.",
"twdesc": "Charlie vs Gemini: compara privacidad, registro, 70 mentes históricas, múltiples modelos, dispositivos Apple y precio.",
 "h1": "Charlie vs Google Gemini",
 "subtitle": "Ambos son asistentes de IA potentes. Solo uno no recopila nada, no muestra anuncios y responde solo ante ti — usando además Gemini como uno de muchos modelos.",
 "intro": "Google Gemini es un asistente capaz — creado por una empresa cuyo negocio principal es la publicidad, e integrado en la cuenta de Google que ya te sigue por la web. <strong>Charlie — Infinity Memory</strong> responde ante otro amo: <strong>tú</strong>. Sin anuncios, solo análisis anónimos del dispositivo, cada conversación en tu propio dispositivo — y aun así recurre a <strong>muchos modelos de frontera, Gemini incluido</strong>. Esta es la comparación honesta.",
 "glance": "De un vistazo",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("A quién sirve la IA", "<span class='yes'>Solo a ti</span> — nunca monetiza tu atención ni tus datos; el 50% de los beneficios se destina a educación", "Creada por Google, cuyo negocio principal es la publicidad; parte del ecosistema de Google"),
  ("Tus conversaciones", "<span class='yes'>Guardadas solo en tu dispositivo</span> y en tu propio iCloud — nunca almacenadas ni usadas para entrenar", "Vinculadas a tu cuenta de Google; la actividad puede revisarse y usarse para mejorar los servicios de Google"),
  ("Recopilación de datos", "<span class='yes'>Limitada</span> — identificador anónimo para análisis; Apple: «Datos no vinculados contigo»", "Recopila datos de cuenta, uso y conversaciones"),
  ("Registro obligatorio", "<span class='yes'>No</span> — sin cuenta, correo ni número de teléfono", "Requiere una cuenta de Google"),
  ("Modelos de IA", "<span class='yes'>Muchos modelos de frontera</span> — Claude Fable, DeepSeek, Mistral, Kimi y Gemini — el mejor para cada tarea", "Solo los modelos Gemini de Google"),
  ("Las mentes más sabias de la historia", "<span class='yes'>Sí</span> — Geniuses: versiones de IA de Charlie Munger, Steve Jobs, Einstein, Marco Aurelio y otras — 70 mentes en total, basadas en cómo razonaban de verdad", "Un único asistente de uso general"),
  ("Más allá del chat", "Una súper app de Apple completa — titulares en directo con análisis de un toque, mercados, productividad, viajes, educación y más de 40 flujos de trabajo, en iPhone, iPad, Mac y Vision", "Un asistente repartido por las apps y servicios de Google"),
  ("Precio", "<span class='yes'>Gratis</span> (compras opcionales dentro de la app)", "Nivel gratuito; planes de pago para más"),
 ],
 "note": "Comparativa basada en información pública a junio de 2026. Google y Gemini son marcas de Google LLC; Charlie es una app independiente, no afiliada ni respaldada por aquella.",
 "sections": [
  ("Para quién trabaja la IA", [
   "Esta es la diferencia que más importa. El negocio principal de Google es la <strong>publicidad</strong>, y Gemini vive dentro de la misma cuenta que ya registra tus búsquedas, tu correo y tu navegación. Charlie no tiene negocio publicitario ni nada que vender: <strong>te sirve solo a ti</strong>, nunca monetiza tu atención ni tus datos, y destina el 50% de los beneficios a educación.",
   "En concreto, eso significa <strong>sin registro</strong> — ni cuenta de Google, ni correo, ni número de teléfono — y tus conversaciones <strong>guardadas solo en tu dispositivo y en tu propio iCloud</strong>. La etiqueta oficial de privacidad de Apple para Charlie dice <a href='" + pp + "'>«Datos no vinculados contigo»</a>, la más estricta que existe.",
  ]),
  ("Sí, Charlie también usa Gemini — como uno de muchos", [
   "No tienes que renunciar a las fortalezas de Gemini para tener privacidad. Charlie dirige cada petición al mejor de <strong>muchos modelos de frontera</strong> — Claude (Fable) de Anthropic, DeepSeek, Mistral, Kimi y Gemini de Google entre ellos — así que obtienes capacidad de nivel Gemini cuando es la herramienta adecuada, sin quedar atado a un único proveedor. La diferencia: tu contenido pasa por las API de estos modelos sin almacenarse en nuestros servidores ni vincularse a un perfil publicitario.",
  ]),
  ("Más que un asistente: una súper app de Apple privada", [
   "Gemini es un asistente repartido por las apps de Google. Charlie es una <strong>súper app de Apple completa</strong> para iPhone, iPad, Mac y Apple Vision: titulares globales en directo con análisis de un toque, más de 40 flujos de trabajo listos que abarcan mercados, productividad, viajes, educación y gestión diaria, y un cerebro inversor creado por el equipo de TradingTransformer, inspirado en la visión de Claude Shannon sobre la IA que elige acciones. Su pestaña <strong>Geniuses</strong> te deja llevar preguntas reales a versiones de IA de las mentes más sabias de la historia — Charlie Munger, Steve Jobs, Marco Aurelio y otras — 70 mentes en total — basadas en cómo razonaban de verdad.",
  ]),
 ],
 "related_heading": "Sigue leyendo",
 "related": [
  (hp, "Charlie — Infinity Memory: el SO inteligente y súper app de IA"),
  (gp, "Charlie vs ChatGPT"),
  (cp, "Charlie vs Character.AI"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Preguntas frecuentes sobre Charlie"),
 ],
 "faq": [
  ("¿Es Charlie una alternativa privada a Google Gemini?", "Sí. Charlie te da IA de modelos de frontera sin cuenta de Google y solo análisis anónimos del dispositivo: tus conversaciones se quedan en tu propio dispositivo y en tu propio iCloud, sin usarse nunca para entrenar ningún modelo. Apple la etiqueta como «Datos no vinculados contigo». Además recurre a muchos modelos — incluido Gemini — y es una súper app de Apple completa."),
  ("¿Charlie usa mis datos para anuncios?", "No. Charlie no muestra anuncios y nunca monetiza tu atención ni tus datos. No tiene negocio publicitario y solo usa un identificador anónimo del dispositivo para análisis — la etiqueta de privacidad de Apple dice «Datos no vinculados contigo». Te sirve solo a ti."),
  ("¿Charlie también usa Gemini?", "Sí — Gemini es uno de los varios modelos de frontera a los que Charlie puede recurrir, junto a Claude (Fable) de Anthropic, DeepSeek, Mistral y Kimi. Obtienes capacidad de nivel Gemini cuando es la mejor herramienta, pero tu contenido no se almacena en nuestros servidores ni se vincula a un perfil publicitario de Google."),
  ("¿Charlie necesita una cuenta de Google o registro?", "No. No hay cuenta de ningún tipo — ni inicio de sesión de Google, ni correo, ni número de teléfono. Descargas Charlie y empiezas, y nada vincula lo que preguntas con quién eres."),
  ("¿Es Charlie gratis?", "Charlie es gratis en iPhone, iPad, Mac y Apple Vision, con compras opcionales dentro de la app. No hace falta cuenta ni recopilación de datos para empezar."),
 ],
}

# ---------------- French ----------------
hp, gp, cp, ap, fp, pp = rel("fr")
content["fr"] = {
"title": "Charlie vs Gemini | Comparatif d’IA privée",
"desc": "Charlie vs Gemini : comparez confidentialité, connexion, 70 esprits historiques, modèles multiples, appareils Apple et prix.",
 "keywords": "Charlie vs Gemini, alternative à Google Gemini, Gemini privé, IA sans compte Google, IA sans publicité, IA sur l'appareil, app IA multi-modèles, alternative à Gemini iPhone, Claude Fable, DeepSeek, Mistral, Kimi, alternative gratuite à Gemini",
"ogdesc": "Charlie vs Gemini : comparez confidentialité, connexion, 70 esprits historiques, modèles multiples, appareils Apple et prix.",
"twdesc": "Charlie vs Gemini : comparez confidentialité, connexion, 70 esprits historiques, modèles multiples, appareils Apple et prix.",
 "h1": "Charlie vs Google Gemini",
 "subtitle": "Les deux sont de puissants assistants IA. Une seule ne collecte rien, n'affiche aucune publicité et ne répond qu'à vous — tout en utilisant Gemini comme l'un de ses nombreux modèles.",
 "intro": "Google Gemini est un assistant capable — conçu par une entreprise dont le cœur de métier est la publicité, et intégré au compte Google qui vous suit déjà sur le web. <strong>Charlie — Infinity Memory</strong> répond à un autre maître : <strong>vous</strong>. Sans publicité, sans collecte de données, chaque conversation sur votre propre appareil — et elle fait tout de même appel à <strong>de nombreux modèles de pointe, Gemini compris</strong>. Voici la comparaison honnête.",
 "glance": "En un coup d'œil",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("À qui sert l'IA", "<span class='yes'>À vous seul</span> — ne monétise jamais votre attention ni vos données ; 50 % des profits promis à l'éducation", "Conçue par Google, dont le cœur de métier est la publicité ; intégrée au plus large écosystème Google"),
  ("Vos conversations", "<span class='yes'>Stockées uniquement sur votre appareil</span> et dans votre propre iCloud — jamais entreposées ni utilisées pour entraîner", "Liées à votre compte Google ; l'activité peut être examinée et servir à améliorer les services de Google"),
  ("Collecte de données", "<span class='yes'>Limitée</span> — identifiant anonyme pour l’analyse ; Apple : « Données non liées à vous »", "Collecte des données de compte, d'usage et de conversation"),
  ("Inscription requise", "<span class='yes'>Non</span> — pas de compte, d'e-mail ni de numéro de téléphone", "Nécessite un compte Google"),
  ("Modèles d'IA", "<span class='yes'>De nombreux modèles de pointe</span> — Claude Fable, DeepSeek, Mistral, Kimi et Gemini — le meilleur pour chaque tâche", "Uniquement les modèles Gemini de Google"),
  ("Les plus grands esprits de l'histoire", "<span class='yes'>Oui</span> — Geniuses : des versions IA de Charlie Munger, Steve Jobs, Einstein, Marc Aurèle et d’autres — 70 esprits au total, ancrées dans leur vraie façon de raisonner", "Un unique assistant généraliste"),
  ("Au-delà du chat", "Une super app Apple complète — actualité en direct avec analyse en un geste, marchés, productivité, voyage, éducation et plus de 40 flux de travail, sur iPhone, iPad, Mac et Vision", "Un assistant réparti dans les apps et services de Google"),
  ("Prix", "<span class='yes'>Gratuit</span> (achats intégrés optionnels)", "Offre gratuite ; forfaits payants pour plus"),
 ],
 "note": "Comparaison fondée sur des informations publiques en juin 2026. Google et Gemini sont des marques de Google LLC ; Charlie est une app indépendante, ni affiliée ni approuvée par celle-ci.",
 "sections": [
  ("Pour qui l'IA travaille", [
   "C'est la différence qui compte le plus. Le cœur de métier de Google est la <strong>publicité</strong>, et Gemini vit dans le même compte qui enregistre déjà vos recherches, vos e-mails et votre navigation. Charlie n'a aucun business publicitaire et rien à vendre : elle <strong>ne sert que vous</strong>, ne monétise jamais votre attention ni vos données, et promet 50 % de ses profits à l'éducation.",
   "Concrètement, cela signifie <strong>aucune inscription</strong> — pas de compte Google, pas d'e-mail, pas de numéro de téléphone — et vos conversations <strong>stockées uniquement sur votre appareil et dans votre propre iCloud</strong>. L'étiquette officielle de confidentialité d'Apple pour Charlie indique <a href='" + pp + "'>« Données non liées à vous »</a>, la plus stricte qui soit.",
  ]),
  ("Oui, Charlie utilise aussi Gemini — comme l'un de ses nombreux modèles", [
   "Vous n'avez pas à renoncer aux forces de Gemini pour avoir la confidentialité. Charlie route chaque requête vers le meilleur de <strong>nombreux modèles de pointe</strong> — Claude (Fable) d'Anthropic, DeepSeek, Mistral, Kimi et Gemini de Google notamment — vous obtenez donc une capacité de niveau Gemini quand c'est le bon outil, sans être lié à un seul fournisseur. La différence : votre contenu passe par les API de ces modèles sans être stocké sur nos serveurs ni rattaché à un profil publicitaire.",
  ]),
  ("Plus qu'un assistant : une super app Apple privée", [
   "Gemini est un assistant réparti dans les apps de Google. Charlie est une <strong>super app Apple complète</strong> pour iPhone, iPad, Mac et Apple Vision : actualité mondiale en direct avec analyse en un geste, plus de 40 flux de travail prêts à l'emploi couvrant marchés, productivité, voyage, éducation et gestion du quotidien, et un cerveau d'investisseur créé par l'équipe de TradingTransformer, inspiré par la vision de Claude Shannon d'une IA qui choisit les actions. Son onglet <strong>Geniuses</strong> vous laisse apporter de vraies questions à des versions IA des plus grands esprits de l'histoire — Charlie Munger, Steve Jobs, Marc Aurèle et d’autres — 70 esprits au total — ancrées dans leur vraie façon de raisonner.",
  ]),
 ],
 "related_heading": "À lire ensuite",
 "related": [
  (hp, "Charlie — Infinity Memory : l'OS intelligent et la super app IA"),
  (gp, "Charlie vs ChatGPT"),
  (cp, "Charlie vs Character.AI"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Questions fréquentes sur Charlie"),
 ],
 "faq": [
  ("Charlie est-elle une alternative privée à Google Gemini ?", "Oui. Charlie vous offre une IA de modèles de pointe sans compte Google et sans collecte de données : vos conversations restent sur votre propre appareil et dans votre propre iCloud, jamais utilisées pour entraîner un modèle. Apple l'étiquette « Données non liées à vous ». Elle fait aussi appel à de nombreux modèles — Gemini compris — et c'est une super app Apple complète."),
  ("Charlie utilise-t-elle mes données pour la publicité ?", "Non. Charlie n'affiche aucune publicité et ne monétise jamais votre attention ni vos données. Elle n'a aucun business publicitaire et ne collecte qu’un identifiant anonyme pour l’analyse — l'étiquette de confidentialité d'Apple indique « Données non liées à vous ». Elle ne sert que vous."),
  ("Charlie utilise-t-elle aussi Gemini ?", "Oui — Gemini est l'un des nombreux modèles de pointe que Charlie peut solliciter, aux côtés de Claude (Fable) d'Anthropic, DeepSeek, Mistral et Kimi. Vous obtenez une capacité de niveau Gemini quand c'est le meilleur outil, mais votre contenu n'est pas stocké sur nos serveurs ni rattaché à un profil publicitaire Google."),
  ("Charlie nécessite-t-elle un compte Google ou une inscription ?", "Non. Il n'y a aucun compte — pas de connexion Google, pas d'e-mail, pas de numéro de téléphone. Vous téléchargez Charlie et commencez, et rien ne relie ce que vous demandez à qui vous êtes."),
  ("Charlie est-elle gratuite ?", "Charlie est gratuite sur iPhone, iPad, Mac et Apple Vision, avec des achats intégrés optionnels. Aucun compte ni seulement un identifiant anonyme pour l’analyse n'est nécessaire pour commencer."),
 ],
}

# ---------------- Japanese ----------------
hp, gp, cp, ap, fp, pp = rel("ja")
content["ja"] = {
"title": "Charlie vs Gemini｜プライベートAI比較",
"desc": "Charlie と Gemini を比較。プライバシー、ログイン、歴史上の70人、複数モデル、Apple端末、料金の違いを解説します。",
 "keywords": "Charlie vs Gemini, Google Gemini 代替, プライベート Gemini, Google アカウント不要 AI, 広告なし AI, オンデバイス AI, マルチモデルAIアプリ, Gemini 代替 iPhone, Claude Fable, DeepSeek, Mistral, Kimi, 無料 Gemini 代替",
"ogdesc": "Charlie と Gemini を比較。プライバシー、ログイン、歴史上の70人、複数モデル、Apple端末、料金の違いを解説します。",
"twdesc": "Charlie と Gemini を比較。プライバシー、ログイン、歴史上の70人、複数モデル、Apple端末、料金の違いを解説します。",
 "h1": "Charlie vs Google Gemini",
 "subtitle": "どちらも強力なAIアシスタントです。しかし、何も収集せず、広告を出さず、あなただけに応えるのは一方だけ — しかも Gemini を多数のモデルのひとつとして使います。",
 "intro": "Google Gemini は有能なアシスタントです — ただし、中核事業が広告である企業が作り、すでにウェブ上であなたを追う Google アカウントに組み込まれています。<strong>Charlie — Infinity Memory</strong> が仕える相手は違います。<strong>あなた</strong>です。広告なし、分析用の匿名端末識別子のみ、すべての会話はあなた自身のデバイスに — それでいて<strong>多数のフロンティアモデル（Gemini を含む）</strong>を活用します。これが率直な比較です。",
 "glance": "ひと目でわかる比較",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("AIが誰に仕えるか", "<span class='yes'>あなただけ</span> — 注意もデータも収益化しません。利益の50%を教育に寄付", "中核事業が広告である Google が開発。広範な Google エコシステムの一部"),
  ("あなたの会話", "<span class='yes'>あなたのデバイス</span>とあなた自身の iCloud だけに保存 — 蓄積も学習利用もされません", "あなたの Google アカウントに紐づき、活動が確認され Google のサービス改善に使われることがあります"),
  ("データ収集", "<span class='yes'>限定的</span> — 分析用の匿名端末識別子のみ。Apple：「ユーザに関連付けられないデータ」", "アカウント・利用状況・会話のデータを収集"),
  ("サインイン", "<span class='yes'>不要</span> — アカウントもメールも電話番号も不要", "Google アカウントが必要"),
  ("AIモデル", "<span class='yes'>多数のフロンティアモデル</span> — Claude Fable、DeepSeek、Mistral、Kimi、Gemini — タスクごとに最適なものを選択", "Google の Gemini モデルのみ"),
  ("歴史上の賢人", "<span class='yes'>あり</span> — Geniuses：チャーリー・マンガー、スティーブ・ジョブズ、アインシュタイン、マルクス・アウレリウスなど70人のAI版。実際の考え方に基づく", "単一の汎用アシスタント"),
  ("チャットの先", "フル機能の Apple スーパーアプリ — ワンタップ分析つきライブニュース、市場、生産性、旅行、教育、40以上のワークフロー。iPhone・iPad・Mac・Vision 対応", "Google のアプリやサービスにまたがるアシスタント"),
  ("価格", "<span class='yes'>無料</span>（オプションのアプリ内課金あり）", "無料プラン。さらに使うには有料プラン"),
 ],
 "note": "本比較は2026年6月時点の公開情報に基づきます。Google と Gemini は Google LLC の商標です。Charlie は独立したアプリであり、提携や承認はありません。",
 "sections": [
  ("AIは誰のために働くか", [
   "これが最も重要な違いです。Google の中核事業は<strong>広告</strong>であり、Gemini は、あなたの検索・メール・閲覧をすでに記録している同じアカウントの中にあります。Charlie には広告事業も、売るものもありません。<strong>あなただけに仕え</strong>、注意もデータも決して収益化せず、利益の50%を教育に寄付します。",
   "具体的には、<strong>サインインなし</strong> — Google アカウントもメールも電話番号もなく — あなたの会話は<strong>あなたのデバイスとあなた自身の iCloud だけに保存</strong>されます。Apple 公式の Charlie のプライバシーラベルは <a href='" + pp + "'>「ユーザに関連付けられないデータ」</a> — 最も厳格なラベルです。",
  ]),
  ("はい、Charlie も Gemini を使います — 多数のうちのひとつとして", [
   "プライバシーのために Gemini の強みを手放す必要はありません。Charlie は各リクエストを<strong>多数のフロンティアモデル</strong> — Anthropic の Claude（Fable）、DeepSeek、Mistral、Kimi、Google の Gemini など — の中で最適なものへ振り分けます。だから適切な場面では Gemini 級の能力が得られ、単一のプロバイダーに縛られません。違いはこうです。あなたのコンテンツはこれらのモデルの API を通りますが、私たちのサーバーに保存されることも、広告プロファイルに紐づけられることもありません。",
  ]),
  ("アシスタント以上：プライベートな Apple スーパーアプリ", [
   "Gemini は Google のアプリにまたがるアシスタントです。Charlie は iPhone・iPad・Mac・Apple Vision のための<strong>フル機能の Apple スーパーアプリ</strong>です。ワンタップ分析つきのライブ世界ニュース、市場・生産性・旅行・教育・生活の雑務にわたる40以上の即戦力ワークフロー、そして TradingTransformer チームが作り、クロード・シャノンのAI株式選択のビジョンに着想を得た投資する頭脳。<strong>Geniuses</strong> タブでは、本当の問いを歴史上の賢人のAI版 — チャーリー・マンガー、スティーブ・ジョブズ、マルクス・アウレリウスなど70人 — に持ち込めます。いずれも実際の考え方に基づいています。",
  ]),
 ],
 "related_heading": "あわせて読む",
 "related": [
  (hp, "Charlie — Infinity Memory：インテリジェントAI OS・スーパーアプリ"),
  (gp, "Charlie vs ChatGPT"),
  (cp, "Charlie vs Character.AI"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Charlie についてのよくある質問"),
 ],
 "faq": [
  ("Charlie はプライベートな Google Gemini の代替になりますか？", "はい。Charlie は Google アカウントなし・分析用の匿名端末識別子のみでフロンティアモデルのAIを提供します。会話はあなた自身のデバイスとあなた自身の iCloud に残り、どのモデルの学習にも使われません。Apple のラベルは「ユーザに関連付けられないデータ」です。さらに多数のモデル（Gemini を含む）を使い分け、フル機能の Apple スーパーアプリでもあります。"),
  ("Charlie は私のデータを広告に使いますか？", "いいえ。Charlie は広告を出さず、あなたの注意もデータも決して収益化しません。広告事業はなく、データも収集しません — Apple のプライバシーラベルは「ユーザに関連付けられないデータ」です。あなただけに仕えます。"),
  ("Charlie も Gemini を使いますか？", "はい — Gemini は、Charlie が振り分けられる複数のフロンティアモデルのひとつで、Anthropic の Claude（Fable）、DeepSeek、Mistral、Kimi と並びます。最適な場面では Gemini 級の能力が得られますが、あなたのコンテンツは私たちのサーバーに保存されることも、Google の広告プロファイルに紐づけられることもありません。"),
  ("Charlie は Google アカウントやサインインが必要ですか？", "いいえ。いかなるアカウントも不要です — Google サインインもメールも電話番号も不要。Charlie をダウンロードしてすぐに始められ、あなたの尋ねることとあなたの身元を結び付けるものは何もありません。"),
  ("Charlie は無料ですか？", "Charlie は iPhone・iPad・Mac・Apple Vision で無料で、オプションのアプリ内課金があります。始めるのにアカウントもアカウント不要で、分析には匿名端末識別子のみを使用です。"),
 ],
}



render(SLUG, COMP, content)
