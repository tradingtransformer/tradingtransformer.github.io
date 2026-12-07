# -*- coding: utf-8 -*-
from _compare_lib import render

SLUG = "charlie-vs-chatgpt.html"
COMP = "ChatGPT"

def rel(p):
    base = "/" + (p + "/" if p else "")
    return (base,                                   # hp home
            base + "charlie-vs-character-ai.html",     # cp character.ai
            base + "charlie-vs-apple-intelligence.html",  # ap apple
            base + "#faq",                           # fp faq
            base + "#data-privacy")                  # pp privacy

content = {}

# ---------------- English ----------------
hp, cp, ap, fp, pp = rel("")
content[""] = {
"title": "Charlie vs ChatGPT | Private AI Comparison",
"desc": "Charlie vs ChatGPT: compare sign-in, privacy, 70 historical minds, multi-model routing, Apple device support, and price.",
 "keywords": "Charlie vs ChatGPT, ChatGPT alternative, private ChatGPT, AI without sign-in, AI without account, on-device AI, multi-model AI app, ChatGPT alternative iPhone, Claude Fable, DeepSeek, Mistral, Kimi, Gemini, free ChatGPT alternative",
"ogdesc": "Charlie vs ChatGPT: compare sign-in, privacy, 70 historical minds, multi-model routing, Apple device support, and price.",
"twdesc": "Charlie vs ChatGPT: compare sign-in, privacy, 70 historical minds, multi-model routing, Apple device support, and price.",
 "h1": "Charlie vs ChatGPT",
 "subtitle": "Both answer almost anything. Only one asks for no account, keeps every conversation on your device, and picks the best of many AI models for each task.",
 "intro": "ChatGPT made conversational AI mainstream. <strong>Charlie — Infinity Memory</strong> keeps what's great about it and removes the trade-offs people quietly accept: <strong>no account, only anonymous device analytics, your conversations on your own device</strong>, and the freedom of <strong>many frontier models</strong> instead of one. It's also a full Apple super app, with AI versions of history's wisest minds. Here's the honest comparison.",
 "glance": "At a glance",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Sign-in required", "<span class='yes'>No</span> — no account, email, or phone number", "Requires an account to use"),
  ("Your conversations", "<span class='yes'>Stored only on your device</span> and in your own iCloud — never warehoused or used to train", "Sent to the company's servers; by default may be used to improve its models (opt-out available)"),
  ("Data collection", "<span class='yes'>Limited</span> — anonymous device identifier for analytics; Apple: “Data Not Linked to You”", "Collects account, usage, and conversation data"),
  ("AI models", "<span class='yes'>Many frontier models</span> — Claude's Fable, DeepSeek, Mistral, Kimi, Gemini — the best picked per task", "OpenAI's own GPT models only"),
  ("History's wisest minds", "<span class='yes'>Yes</span> — Geniuses: AI versions of Charlie Munger, Steve Jobs, Einstein, Marcus Aurelius and others — 70 minds in total, grounded in how they actually reasoned", "A single general-purpose assistant"),
  ("Beyond chat", "A full Apple super app — live headlines with one-tap analysis, markets, productivity, travel, education &amp; 40+ workflows, on iPhone, iPad, Mac &amp; Vision", "Chat plus built-in tools"),
  ("Business model", "Serves only you — never monetizes your attention or data; 50% of app profits pledged to education", "Subscription and a free tier, plus a growing agent &amp; enterprise business"),
  ("Price", "<span class='yes'>Free</span> to download (optional in-app purchases)", "Free tier; paid plans for more"),
 ],
 "note": "Comparison reflects publicly available information as of June 2026. ChatGPT is a trademark of OpenAI; Charlie is an independent app and is not affiliated with or endorsed by it.",
 "sections": [
  ("No account, only anonymous device analytics", [
   "To use ChatGPT you create an account, and your conversations are sent to the company's servers — by default they can be used to improve its models. Charlie takes the opposite path: there's <strong>no sign-in at all</strong> — no email, no phone number — and your chats are <strong>stored only on your device and in your own iCloud</strong>, never warehoused on our servers and never used to train anyone's model.",
   "Apple's official App Privacy label for Charlie reads <a href='" + pp + "'>“Data Not Linked to You”</a>, the strictest there is. The most personal questions you ask an AI never become someone else's training data.",
  ]),
  ("Many frontier models, not locked to one", [
   "ChatGPT can only ever be as good as OpenAI's own GPT models. Charlie isn't tied to a single provider: it routes each request to the best of <strong>many frontier models</strong> — Anthropic's Claude (Fable), DeepSeek, Mistral, Kimi, and Google's Gemini among them — so the thinking behind each answer is the strongest available for that task, not whatever one lab shipped last.",
  ]),
  ("More than a chatbox: a native Apple super app", [
   "ChatGPT is, at heart, a chat window. Charlie is a <strong>full Apple super app</strong> built for iPhone, iPad, Mac, and Apple Vision: live global headlines with one-tap analysis, 40+ ready-made workflows across markets, productivity, travel, education, and life admin, and an investing brain built by the team behind TradingTransformer, inspired by Claude Shannon's vision of AI stock-picking. Its <strong>Geniuses</strong> tab lets you bring real questions to AI versions of history's wisest minds — Charlie Munger, Steve Jobs, Marcus Aurelius, and others — 70 minds in total — grounded in how they actually reasoned.",
   "It's part of the same shift toward proactive, autonomous AI agents that products like Manus point to — but kept private, on your own device, and woven into the apps you already use.",
  ]),
 ],
 "related_heading": "Keep reading",
 "related": [
  (hp, "Charlie — Infinity Memory: the intelligent AI OS & super app"),
  (cp, "Charlie vs Character.AI"),
  (hp + "charlie-vs-gemini.html", "Charlie vs Gemini"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Frequently asked questions about Charlie"),
 ],
 "faq": [
  ("Is Charlie a private ChatGPT alternative?", "Yes. Charlie answers almost anything ChatGPT can, but with no account and only anonymous device analytics: your conversations stay on your own device and in your own iCloud, never used to train any model. Apple labels it “Data Not Linked to You.” It also routes to many frontier models and is a full Apple super app."),
  ("Does Charlie need a login like ChatGPT?", "No. There's no sign-in — no email, no phone number, no account at all. You can download Charlie and start immediately, and nothing ties what you ask to who you are."),
  ("Which AI models does Charlie use vs ChatGPT?", "ChatGPT uses OpenAI's own GPT models. Charlie isn't locked to one provider — it routes each request to the best of many frontier models, including Anthropic's Claude (Fable), DeepSeek, Mistral, Kimi, and Google's Gemini."),
  ("Does Charlie train on my conversations?", "No. Your conversations are stored only on your device and in your own iCloud — never warehoused on our servers and never used to train models. When Charlie calls frontier models through their APIs, your content isn't stored or used to train them either."),
  ("Is Charlie free?", "Charlie is free to download on iPhone, iPad, Mac, and Apple Vision, with optional in-app purchases. There's no account and only anonymous device analytics required to start."),
 ],
}

# ---------------- Spanish ----------------
hp, cp, ap, fp, pp = rel("es")
content["es"] = {
"title": "Charlie vs ChatGPT | Comparativa de IA privada",
"desc": "Charlie vs ChatGPT: compara registro, privacidad, 70 mentes históricas, múltiples modelos, dispositivos Apple y precio.",
 "keywords": "Charlie vs ChatGPT, alternativa a ChatGPT, ChatGPT privado, IA sin registro, IA sin cuenta, IA en el dispositivo, app de IA multimodelo, alternativa a ChatGPT iPhone, Claude Fable, DeepSeek, Mistral, Kimi, Gemini, alternativa gratis a ChatGPT",
"ogdesc": "Charlie vs ChatGPT: compara registro, privacidad, 70 mentes históricas, múltiples modelos, dispositivos Apple y precio.",
"twdesc": "Charlie vs ChatGPT: compara registro, privacidad, 70 mentes históricas, múltiples modelos, dispositivos Apple y precio.",
 "h1": "Charlie vs ChatGPT",
 "subtitle": "Ambas responden casi cualquier cosa. Solo una no pide cuenta, mantiene cada conversación en tu dispositivo y elige el mejor de muchos modelos de IA para cada tarea.",
 "intro": "ChatGPT popularizó la IA conversacional. <strong>Charlie — Infinity Memory</strong> conserva lo bueno y elimina las concesiones que la gente acepta en silencio: <strong>sin cuenta, sin recopilación, tus conversaciones en tu propio dispositivo</strong>, y la libertad de <strong>muchos modelos de frontera</strong> en lugar de uno. Además es una súper app de Apple, con versiones de IA de las mentes más sabias de la historia. Esta es la comparación honesta.",
 "glance": "De un vistazo",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Registro obligatorio", "<span class='yes'>No</span> — sin cuenta, correo ni número de teléfono", "Requiere una cuenta para usarlo"),
  ("Tus conversaciones", "<span class='yes'>Guardadas solo en tu dispositivo</span> y en tu propio iCloud — nunca almacenadas ni usadas para entrenar", "Enviadas a los servidores de la empresa; por defecto pueden usarse para mejorar sus modelos (con opción de exclusión)"),
  ("Recopilación de datos", "<span class='yes'>Limitada</span> — identificador anónimo para análisis; Apple: «Datos no vinculados contigo»", "Recopila datos de cuenta, uso y conversaciones"),
  ("Modelos de IA", "<span class='yes'>Muchos modelos de frontera</span> — Claude Fable, DeepSeek, Mistral, Kimi, Gemini — el mejor para cada tarea", "Solo los modelos GPT propios de OpenAI"),
  ("Las mentes más sabias de la historia", "<span class='yes'>Sí</span> — Geniuses: versiones de IA de Charlie Munger, Steve Jobs, Einstein, Marco Aurelio y otras — 70 mentes en total, basadas en cómo razonaban de verdad", "Un único asistente de uso general"),
  ("Más allá del chat", "Una súper app de Apple completa — titulares en directo con análisis de un toque, mercados, productividad, viajes, educación y más de 40 flujos de trabajo, en iPhone, iPad, Mac y Vision", "Chat más herramientas integradas"),
  ("Modelo de negocio", "Te sirve solo a ti — nunca monetiza tu atención ni tus datos; el 50% de los beneficios se destina a educación", "Suscripción y un nivel gratuito, además de un creciente negocio de agentes y empresas"),
  ("Precio", "<span class='yes'>Gratis</span> (compras opcionales dentro de la app)", "Nivel gratuito; planes de pago para más"),
 ],
 "note": "Comparativa basada en información pública a junio de 2026. ChatGPT es una marca de OpenAI; Charlie es una app independiente, no afiliada ni respaldada por aquella.",
 "sections": [
  ("Sin cuenta, sin recopilar nada", [
   "Para usar ChatGPT creas una cuenta, y tus conversaciones se envían a los servidores de la empresa — por defecto pueden usarse para mejorar sus modelos. Charlie hace lo contrario: <strong>no hay registro alguno</strong> — ni correo ni número de teléfono — y tus chats se <strong>guardan solo en tu dispositivo y en tu propio iCloud</strong>, nunca almacenados en nuestros servidores ni usados para entrenar el modelo de nadie.",
   "La etiqueta oficial de privacidad de Apple para Charlie dice <a href='" + pp + "'>«Datos no vinculados contigo»</a>, la más estricta que existe. Las preguntas más personales que le haces a una IA nunca se convierten en datos de entrenamiento de otro.",
  ]),
  ("Muchos modelos de frontera, no atado a uno", [
   "ChatGPT solo puede ser tan bueno como los propios modelos GPT de OpenAI. Charlie no está atado a un único proveedor: dirige cada petición al mejor de <strong>muchos modelos de frontera</strong> — Claude (Fable) de Anthropic, DeepSeek, Mistral, Kimi y Gemini de Google entre ellos — para que el razonamiento detrás de cada respuesta sea el más fuerte disponible para esa tarea, no lo último que lanzó un solo laboratorio.",
  ]),
  ("Más que un chat: una súper app nativa de Apple", [
   "ChatGPT es, en esencia, una ventana de chat. Charlie es una <strong>súper app de Apple completa</strong> para iPhone, iPad, Mac y Apple Vision: titulares globales en directo con análisis de un toque, más de 40 flujos de trabajo listos que abarcan mercados, productividad, viajes, educación y gestión diaria, y un cerebro inversor creado por el equipo de TradingTransformer, inspirado en la visión de Claude Shannon sobre la IA que elige acciones. Su pestaña <strong>Geniuses</strong> te deja llevar preguntas reales a versiones de IA de las mentes más sabias de la historia — Charlie Munger, Steve Jobs, Marco Aurelio y otras — 70 mentes en total — basadas en cómo razonaban de verdad.",
   "Forma parte del mismo giro hacia agentes de IA proactivos y autónomos que apuntan productos como Manus — pero mantenido en privado, en tu propio dispositivo, e integrado en las apps que ya usas.",
  ]),
 ],
 "related_heading": "Sigue leyendo",
 "related": [
  (hp, "Charlie — Infinity Memory: el SO inteligente y súper app de IA"),
  (cp, "Charlie vs Character.AI"),
  (hp + "charlie-vs-gemini.html", "Charlie vs Gemini"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Preguntas frecuentes sobre Charlie"),
 ],
 "faq": [
  ("¿Es Charlie una alternativa privada a ChatGPT?", "Sí. Charlie responde casi todo lo que responde ChatGPT, pero sin cuenta y solo con análisis mediante un identificador anónimo: tus conversaciones se quedan en tu propio dispositivo y en tu propio iCloud, sin usarse nunca para entrenar ningún modelo. Apple la etiqueta como «Datos no vinculados contigo». Además recurre a muchos modelos de frontera y es una súper app de Apple completa."),
  ("¿Charlie necesita iniciar sesión como ChatGPT?", "No. No hay registro — ni correo, ni número de teléfono, ni cuenta alguna. Puedes descargar Charlie y empezar de inmediato, y nada vincula lo que preguntas con quién eres."),
  ("¿Qué modelos de IA usa Charlie frente a ChatGPT?", "ChatGPT usa los propios modelos GPT de OpenAI. Charlie no está atado a un único proveedor — dirige cada petición al mejor de muchos modelos de frontera, incluidos Claude (Fable) de Anthropic, DeepSeek, Mistral, Kimi y Gemini de Google."),
  ("¿Charlie entrena con mis conversaciones?", "No. Tus conversaciones se guardan solo en tu dispositivo y en tu propio iCloud — nunca almacenadas en nuestros servidores ni usadas para entrenar modelos. Cuando Charlie llama a modelos de frontera por sus API, tu contenido tampoco se almacena ni se usa para entrenarlos."),
  ("¿Es Charlie gratis?", "Charlie es gratis en iPhone, iPad, Mac y Apple Vision, con compras opcionales dentro de la app. No hace falta cuenta ni recopilación de datos para empezar."),
 ],
}

# ---------------- French ----------------
hp, cp, ap, fp, pp = rel("fr")
content["fr"] = {
"title": "Charlie vs ChatGPT | Comparatif d’IA privée",
"desc": "Charlie vs ChatGPT : comparez connexion, confidentialité, 70 esprits historiques, modèles multiples, appareils Apple et prix.",
 "keywords": "Charlie vs ChatGPT, alternative à ChatGPT, ChatGPT privé, IA sans inscription, IA sans compte, IA sur l'appareil, app IA multi-modèles, alternative à ChatGPT iPhone, Claude Fable, DeepSeek, Mistral, Kimi, Gemini, alternative gratuite à ChatGPT",
"ogdesc": "Charlie vs ChatGPT : comparez connexion, confidentialité, 70 esprits historiques, modèles multiples, appareils Apple et prix.",
"twdesc": "Charlie vs ChatGPT : comparez connexion, confidentialité, 70 esprits historiques, modèles multiples, appareils Apple et prix.",
 "h1": "Charlie vs ChatGPT",
 "subtitle": "Les deux répondent à presque tout. Une seule ne demande aucun compte, garde chaque conversation sur votre appareil et choisit le meilleur de nombreux modèles d'IA pour chaque tâche.",
 "intro": "ChatGPT a popularisé l'IA conversationnelle. <strong>Charlie — Infinity Memory</strong> en garde le meilleur et supprime les compromis que l'on accepte en silence : <strong>aucun compte, rien de collecté, vos conversations sur votre propre appareil</strong>, et la liberté de <strong>nombreux modèles de pointe</strong> plutôt qu'un seul. C'est aussi une super app Apple, avec des versions IA des plus grands esprits de l'histoire. Voici la comparaison honnête.",
 "glance": "En un coup d'œil",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Inscription requise", "<span class='yes'>Non</span> — pas de compte, d'e-mail ni de numéro de téléphone", "Nécessite un compte pour l'utiliser"),
  ("Vos conversations", "<span class='yes'>Stockées uniquement sur votre appareil</span> et dans votre propre iCloud — jamais entreposées ni utilisées pour entraîner", "Envoyées aux serveurs de l'entreprise ; par défaut, peuvent servir à améliorer ses modèles (option de retrait)"),
  ("Collecte de données", "<span class='yes'>Limitée</span> — identifiant anonyme pour l’analyse ; Apple : « Données non liées à vous »", "Collecte des données de compte, d'usage et de conversation"),
  ("Modèles d'IA", "<span class='yes'>De nombreux modèles de pointe</span> — Claude Fable, DeepSeek, Mistral, Kimi, Gemini — le meilleur pour chaque tâche", "Uniquement les modèles GPT maison d'OpenAI"),
  ("Les plus grands esprits de l'histoire", "<span class='yes'>Oui</span> — Geniuses : des versions IA de Charlie Munger, Steve Jobs, Einstein, Marc Aurèle et d’autres — 70 esprits au total, ancrées dans leur vraie façon de raisonner", "Un unique assistant généraliste"),
  ("Au-delà du chat", "Une super app Apple complète — actualité en direct avec analyse en un geste, marchés, productivité, voyage, éducation et plus de 40 flux de travail, sur iPhone, iPad, Mac et Vision", "Chat et outils intégrés"),
  ("Modèle économique", "Ne sert que vous — ne monétise jamais votre attention ni vos données ; 50 % des profits promis à l'éducation", "Abonnement et offre gratuite, plus un business croissant d'agents et d'entreprises"),
  ("Prix", "<span class='yes'>Gratuit</span> (achats intégrés optionnels)", "Offre gratuite ; forfaits payants pour plus"),
 ],
 "note": "Comparaison fondée sur des informations publiques en juin 2026. ChatGPT est une marque d'OpenAI ; Charlie est une app indépendante, ni affiliée ni approuvée par celle-ci.",
 "sections": [
  ("Aucun compte, rien de collecté", [
   "Pour utiliser ChatGPT, vous créez un compte, et vos conversations sont envoyées aux serveurs de l'entreprise — par défaut, elles peuvent servir à améliorer ses modèles. Charlie fait l'inverse : il n'y a <strong>aucune inscription</strong> — pas d'e-mail, pas de numéro de téléphone — et vos conversations sont <strong>stockées uniquement sur votre appareil et dans votre propre iCloud</strong>, jamais entreposées sur nos serveurs ni utilisées pour entraîner le modèle de qui que ce soit.",
   "L'étiquette officielle de confidentialité d'Apple pour Charlie indique <a href='" + pp + "'>« Données non liées à vous »</a>, la plus stricte qui soit. Les questions les plus personnelles que vous posez à une IA ne deviennent jamais les données d'entraînement d'un autre.",
  ]),
  ("De nombreux modèles de pointe, sans en dépendre d'un seul", [
   "ChatGPT ne peut jamais être meilleur que les propres modèles GPT d'OpenAI. Charlie n'est pas lié à un seul fournisseur : il route chaque requête vers le meilleur de <strong>nombreux modèles de pointe</strong> — Claude (Fable) d'Anthropic, DeepSeek, Mistral, Kimi et Gemini de Google notamment — pour que le raisonnement derrière chaque réponse soit le plus solide disponible pour cette tâche, et non ce qu'un seul laboratoire a livré en dernier.",
  ]),
  ("Plus qu'un chat : une super app Apple native", [
   "ChatGPT est, au fond, une fenêtre de chat. Charlie est une <strong>super app Apple complète</strong> pour iPhone, iPad, Mac et Apple Vision : actualité mondiale en direct avec analyse en un geste, plus de 40 flux de travail prêts à l'emploi couvrant marchés, productivité, voyage, éducation et gestion du quotidien, et un cerveau d'investisseur créé par l'équipe de TradingTransformer, inspiré par la vision de Claude Shannon d'une IA qui choisit les actions. Son onglet <strong>Geniuses</strong> vous laisse apporter de vraies questions à des versions IA des plus grands esprits de l'histoire — Charlie Munger, Steve Jobs, Marc Aurèle et d’autres — 70 esprits au total — ancrées dans leur vraie façon de raisonner.",
   "Cela s'inscrit dans le même tournant vers des agents IA proactifs et autonomes que pointent des produits comme Manus — mais en restant privé, sur votre propre appareil, et intégré aux apps que vous utilisez déjà.",
  ]),
 ],
 "related_heading": "À lire ensuite",
 "related": [
  (hp, "Charlie — Infinity Memory : l'OS intelligent et la super app IA"),
  (cp, "Charlie vs Character.AI"),
  (hp + "charlie-vs-gemini.html", "Charlie vs Gemini"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Questions fréquentes sur Charlie"),
 ],
 "faq": [
  ("Charlie est-elle une alternative privée à ChatGPT ?", "Oui. Charlie répond à presque tout ce que ChatGPT sait faire, mais sans compte ni collecte de données : vos conversations restent sur votre propre appareil et dans votre propre iCloud, jamais utilisées pour entraîner un modèle. Apple l'étiquette « Données non liées à vous ». Elle fait aussi appel à de nombreux modèles de pointe et c'est une super app Apple complète."),
  ("Charlie nécessite-t-elle une connexion comme ChatGPT ?", "Non. Il n'y a aucune inscription — pas d'e-mail, pas de numéro de téléphone, aucun compte. Vous pouvez télécharger Charlie et commencer immédiatement, et rien ne relie ce que vous demandez à qui vous êtes."),
  ("Quels modèles d'IA Charlie utilise-t-elle face à ChatGPT ?", "ChatGPT utilise les propres modèles GPT d'OpenAI. Charlie n'est pas lié à un seul fournisseur — il route chaque requête vers le meilleur de nombreux modèles de pointe, dont Claude (Fable) d'Anthropic, DeepSeek, Mistral, Kimi et Gemini de Google."),
  ("Charlie s'entraîne-t-elle sur mes conversations ?", "Non. Vos conversations sont stockées uniquement sur votre appareil et dans votre propre iCloud — jamais entreposées sur nos serveurs ni utilisées pour entraîner des modèles. Quand Charlie appelle des modèles de pointe via leurs API, votre contenu n'est pas non plus stocké ni utilisé pour les entraîner."),
  ("Charlie est-elle gratuite ?", "Charlie est gratuite sur iPhone, iPad, Mac et Apple Vision, avec des achats intégrés optionnels. Aucun compte ni seulement un identifiant anonyme pour l’analyse n'est nécessaire pour commencer."),
 ],
}

# ---------------- Japanese ----------------
hp, cp, ap, fp, pp = rel("ja")
content["ja"] = {
"title": "Charlie vs ChatGPT｜プライベートAI比較",
"desc": "Charlie と ChatGPT を比較。ログイン、プライバシー、歴史上の70人、複数モデル、Apple端末、料金の違いを解説します。",
 "keywords": "Charlie vs ChatGPT, ChatGPT 代替, プライベート ChatGPT, サインイン不要 AI, アカウント不要 AI, オンデバイス AI, マルチモデルAIアプリ, ChatGPT 代替 iPhone, Claude Fable, DeepSeek, Mistral, Kimi, Gemini, 無料 ChatGPT 代替",
"ogdesc": "Charlie と ChatGPT を比較。ログイン、プライバシー、歴史上の70人、複数モデル、Apple端末、料金の違いを解説します。",
"twdesc": "Charlie と ChatGPT を比較。ログイン、プライバシー、歴史上の70人、複数モデル、Apple端末、料金の違いを解説します。",
 "h1": "Charlie vs ChatGPT",
 "subtitle": "どちらもほぼ何でも答えます。しかし、アカウントを求めず、すべての会話をデバイスに保ち、タスクごとに多数のAIモデルから最適なものを選ぶのは一方だけです。",
 "intro": "ChatGPT は対話型AIを広めました。<strong>Charlie — Infinity Memory</strong> はその良さを保ちつつ、人々が黙って受け入れている妥協を取り除きます。<strong>アカウント不要、収集なし、会話はあなた自身のデバイスに</strong>、そして単一ではなく<strong>多数のフロンティアモデル</strong>を使える自由。さらに歴史上の賢人のAI版を備えた Apple スーパーアプリでもあります。これが率直な比較です。",
 "glance": "ひと目でわかる比較",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("サインイン", "<span class='yes'>不要</span> — アカウントもメールも電話番号も不要", "利用にアカウントが必要"),
  ("あなたの会話", "<span class='yes'>あなたのデバイス</span>とあなた自身の iCloud だけに保存 — 蓄積も学習利用もされません", "企業のサーバーに送信。既定ではモデル改善に使われることがあります（オプトアウト可）"),
  ("データ収集", "<span class='yes'>限定的</span> — 分析用の匿名端末識別子のみ。Apple：「ユーザに関連付けられないデータ」", "アカウント・利用状況・会話のデータを収集"),
  ("AIモデル", "<span class='yes'>多数のフロンティアモデル</span> — Claude Fable、DeepSeek、Mistral、Kimi、Gemini — タスクごとに最適なものを選択", "OpenAI 独自の GPT モデルのみ"),
  ("歴史上の賢人", "<span class='yes'>あり</span> — Geniuses：チャーリー・マンガー、スティーブ・ジョブズ、アインシュタイン、マルクス・アウレリウスなど70人のAI版。実際の考え方に基づく", "単一の汎用アシスタント"),
  ("チャットの先", "フル機能の Apple スーパーアプリ — ワンタップ分析つきライブニュース、市場、生産性、旅行、教育、40以上のワークフロー。iPhone・iPad・Mac・Vision 対応", "チャットと内蔵ツール"),
  ("ビジネスモデル", "あなただけに仕える — 注意もデータも収益化しません。利益の50%を教育に寄付", "サブスクと無料プラン、さらに拡大するエージェント・法人事業"),
  ("価格", "<span class='yes'>無料</span>（オプションのアプリ内課金あり）", "無料プラン。さらに使うには有料プラン"),
 ],
 "note": "本比較は2026年6月時点の公開情報に基づきます。ChatGPT は OpenAI の商標です。Charlie は独立したアプリであり、提携や承認はありません。",
 "sections": [
  ("アカウント不要、何も収集しない", [
   "ChatGPT を使うにはアカウントを作成し、会話は企業のサーバーに送られます — 既定ではモデル改善に使われることがあります。Charlie は逆です。<strong>サインインは一切不要</strong> — メールも電話番号もなく — あなたの会話は<strong>あなたのデバイスとあなた自身の iCloud だけに保存</strong>され、私たちのサーバーに蓄積されることも、誰のモデルの学習に使われることもありません。",
   "Apple 公式の Charlie のプライバシーラベルは <a href='" + pp + "'>「ユーザに関連付けられないデータ」</a> — 最も厳格なラベルです。AIに尋ねる最も個人的な問いが、他社の学習データになることは決してありません。",
  ]),
  ("多数のフロンティアモデル、ひとつに縛られない", [
   "ChatGPT は、OpenAI 自身の GPT モデルの良さ以上にはなれません。Charlie は単一のプロバイダーに縛られません。各リクエストを<strong>多数のフロンティアモデル</strong> — Anthropic の Claude（Fable）、DeepSeek、Mistral、Kimi、Google の Gemini など — の中で最適なものへ振り分けるため、各回答の背後にある思考は、ある研究所が最後に出したものではなく、そのタスクに対して利用できる最も強いものです。",
  ]),
  ("チャット画面以上：ネイティブな Apple スーパーアプリ", [
   "ChatGPT は本質的にチャット画面です。Charlie は iPhone・iPad・Mac・Apple Vision のための<strong>フル機能の Apple スーパーアプリ</strong>です。ワンタップ分析つきのライブ世界ニュース、市場・生産性・旅行・教育・生活の雑務にわたる40以上の即戦力ワークフロー、そして TradingTransformer チームが作り、クロード・シャノンのAI株式選択のビジョンに着想を得た投資する頭脳。<strong>Geniuses</strong> タブでは、本当の問いを歴史上の賢人のAI版 — チャーリー・マンガー、スティーブ・ジョブズ、マルクス・アウレリウスなど70人 — に持ち込めます。いずれも実際の考え方に基づいています。",
   "これは Manus のような製品が示す、能動的で自律的なAIエージェントへの同じ流れの一部です — ただしプライベートに、あなた自身のデバイスで、すでに使っているアプリに織り込まれています。",
  ]),
 ],
 "related_heading": "あわせて読む",
 "related": [
  (hp, "Charlie — Infinity Memory：インテリジェントAI OS・スーパーアプリ"),
  (cp, "Charlie vs Character.AI"),
  (hp + "charlie-vs-gemini.html", "Charlie vs Gemini"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Charlie についてのよくある質問"),
 ],
 "faq": [
  ("Charlie はプライベートな ChatGPT の代替になりますか？", "はい。Charlie は ChatGPT ができることのほとんどに答えますが、アカウント不要。分析には匿名の端末識別子のみ使用です。会話はあなた自身のデバイスとあなた自身の iCloud に残り、どのモデルの学習にも使われません。Apple のラベルは「ユーザに関連付けられないデータ」です。さらに多数のフロンティアモデルを使い分け、フル機能の Apple スーパーアプリでもあります。"),
  ("Charlie は ChatGPT のようにログインが必要ですか？", "いいえ。サインインはありません — メールも電話番号も、アカウントも一切不要です。Charlie をダウンロードしてすぐに始められ、あなたの尋ねることとあなたの身元を結び付けるものは何もありません。"),
  ("Charlie は ChatGPT と比べてどのAIモデルを使いますか？", "ChatGPT は OpenAI 自身の GPT モデルを使います。Charlie は単一のプロバイダーに縛られず、各リクエストを多数のフロンティアモデル — Anthropic の Claude（Fable）、DeepSeek、Mistral、Kimi、Google の Gemini を含む — の中で最適なものへ振り分けます。"),
  ("Charlie は私の会話で学習しますか？", "いいえ。あなたの会話はあなたのデバイスとあなた自身の iCloud だけに保存され、私たちのサーバーに蓄積されることも、モデルの学習に使われることもありません。Charlie が API 経由でフロンティアモデルを呼び出すときも、あなたのコンテンツは保存も学習利用もされません。"),
  ("Charlie は無料ですか？", "Charlie は iPhone・iPad・Mac・Apple Vision で無料で、オプションのアプリ内課金があります。始めるのにアカウントもアカウント不要で、分析には匿名端末識別子のみを使用です。"),
 ],
}



render(SLUG, COMP, content)
