# -*- coding: utf-8 -*-
from _compare_lib import render

SLUG = "charlie-vs-character-ai.html"
COMP = "Character.AI"

def rel(p):
    base = "/" + (p + "/" if p else "")
    return base, base + "charlie-vs-apple-intelligence.html", base + "#faq", base + "#data-privacy"

content = {}

# ---------------- English ----------------
hp, ap, fp, pp = rel("")
content[""] = {
"title": "Charlie vs Character.AI | Private AI Comparison",
"desc": "Charlie vs Character.AI: compare private conversations, 70 real historical minds, fictional roleplay, AI models, and price.",
 "keywords": "Charlie vs Character.AI, Character.AI alternative, private Character AI, talk to historical figures AI, AI Charlie Munger, AI Marcus Aurelius, on-device AI chat, AI without sign-in, multi-model AI app, Claude Fable, DeepSeek, Mistral, Kimi, Gemini",
"ogdesc": "Charlie vs Character.AI: compare private conversations, 70 real historical minds, fictional roleplay, AI models, and price.",
"twdesc": "Charlie vs Character.AI: compare private conversations, 70 real historical minds, fictional roleplay, AI models, and price.",
 "h1": "Charlie vs Character.AI",
 "subtitle": "Both let you chat with a cast of characters. Only one keeps every conversation private — and grounds its minds in how real people actually thought.",
 "intro": "Character.AI made talking to AI personalities mainstream. <strong>Charlie — Infinity Memory</strong> takes the idea somewhere more useful and more private: instead of fictional roleplay, you bring the real questions in your life to AI versions of history's wisest minds — and nothing you say is harvested. Here's the honest comparison.",
 "glance": "At a glance",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Who you talk to", "AI versions of <strong>real historical minds</strong> — Charlie Munger, Steve Jobs, Einstein, da Vinci, Marcus Aurelius and others — 70 minds in total, grounded in how they actually reasoned", "User-created and fictional characters, of variable quality"),
  ("Your conversations", "<span class='yes'>Stored only on your device</span> and in your own iCloud — never warehoused or used to train", "Sent to company servers and used to improve and train the service"),
  ("Data collection", "<span class='yes'>Limited</span> — anonymous device identifier for analytics; Apple: “Data Not Linked to You”", "Collects account, usage, and conversation data"),
  ("Sign-in required", "<span class='yes'>No</span> — no account, email, or phone number", "Requires an account"),
  ("AI models", "<span class='yes'>Many frontier models</span> — Claude's Fable, DeepSeek, Mistral, Kimi, Gemini — the best picked per task", "Character.AI's own in-house models"),
  ("Beyond chat", "A full AI super app — markets, productivity, travel, education, live headlines &amp; 40+ workflows", "Primarily character chat and roleplay"),
  ("Business model", "Serves only you — never monetizes your attention or data; 50% of app profits pledged to education", "Subscription and ads, built around engagement"),
  ("Price", "<span class='yes'>Free</span> to download (optional in-app purchases)", "Free tier with a paid subscription"),
 ],
 "note": "Comparison reflects publicly available information as of June 2026. Character.AI is a trademark of its respective owner; Charlie is an independent app and is not affiliated with or endorsed by it.",
 "sections": [
  ("Privacy: your conversations stay yours", [
   "The questions you bring to an AI character are often the most personal things you'll ever type — doubts, decisions, things you can't say out loud. With Character.AI, those conversations live on company servers and help train the service. Charlie takes the opposite path: your chats are <strong>stored only on your device and in your own iCloud</strong>, never warehoused on our servers and never used to train anyone's model.",
   "There's <strong>no sign-in</strong> — no email, no phone number, nothing that ties what you said to who you are. Apple's official App Privacy label for Charlie reads <a href='" + pp + "'>“Data Not Linked to You”</a>, the strictest there is.",
  ]),
  ("Real minds, grounded — not fictional roleplay", [
   "Character.AI is built for open-ended roleplay with user-created bots of wildly variable quality. Charlie's <strong>Geniuses</strong> tab is built for <strong>counsel</strong>: you bring a real question to AI versions of history's wisest minds — Charlie Munger, Steve Jobs, Albert Einstein, Leonardo da Vinci, Marcus Aurelius, and others — 70 minds in total — each grounded in how that person actually reasoned, not an improvised persona.",
   "And because Charlie routes to many <strong>frontier models</strong> — Claude's Fable, DeepSeek, Mistral, Kimi, Gemini — the thinking behind each answer is as strong as today's best AI, not a single in-house model.",
  ]),
  ("More than a chat app: a full life & markets super app", [
   "Character.AI mostly stops at conversation. Charlie is also a <strong>full AI super app</strong>: live global headlines with one-tap analysis, 40+ ready-made workflows across markets, productivity, travel, education, and life admin, and an investing brain built by the team behind TradingTransformer, inspired by Claude Shannon's vision of AI stock-picking. You can chat by <strong>text, voice, photo, or file</strong> — including PDFs, spreadsheets, and URLs.",
  ]),
 ],
 "related_heading": "Keep reading",
 "related": [
  (hp, "Charlie — Infinity Memory: the intelligent AI OS & super app"),
  (hp + "charlie-vs-chatgpt.html", "Charlie vs ChatGPT"),
  (hp + "charlie-vs-gemini.html", "Charlie vs Gemini"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Frequently asked questions about Charlie"),
 ],
 "faq": [
  ("Is Charlie a good Character.AI alternative?", "Yes, especially if you care about privacy and substance. Charlie lets you talk to AI versions of history's wisest minds — Charlie Munger, Steve Jobs, Marcus Aurelius, and others — 70 minds in total — while keeping every conversation on your own device with no sign-in. It's also a full life and markets super app, not just roleplay. Apple labels it “Data Not Linked to You.”"),
  ("Does Charlie train on or store my chats?", "No. Your conversations are stored only on your device and in your own iCloud — never warehoused on our servers and never used to train models. When Charlie calls frontier models through their APIs, your content isn't stored or used to train them either."),
  ("Can I talk to real historical figures, not just fictional characters?", "Yes. Charlie's Geniuses tab focuses on AI versions of real historical minds — Charlie Munger, Steve Jobs, Albert Einstein, Leonardo da Vinci, Marcus Aurelius, and others — 70 minds in total — each grounded in how that person actually reasoned, rather than open-ended fictional roleplay."),
  ("Is Charlie free like Character.AI?", "Charlie is free to download on iPhone, iPad, Mac, and Apple Vision, with optional in-app purchases. There's no account and only anonymous device analytics required to start."),
  ("Which AI models does Charlie use?", "Charlie routes each request to the best of many frontier models — Anthropic's Claude (Fable), DeepSeek, Mistral, Kimi, and Google's Gemini among them — instead of relying on a single in-house model."),
 ],
}

# ---------------- Spanish ----------------
hp, ap, fp, pp = rel("es")
content["es"] = {
"title": "Charlie vs Character.AI | Comparativa de IA privada",
"desc": "Charlie vs Character.AI: compara conversaciones privadas, 70 mentes históricas reales, roleplay, modelos de IA y precio.",
 "keywords": "Charlie vs Character.AI, alternativa a Character.AI, Character AI privado, hablar con figuras históricas IA, IA Charlie Munger, IA Marco Aurelio, IA en el dispositivo, IA sin registro, app de IA multimodelo, Claude Fable, DeepSeek, Mistral, Kimi, Gemini",
"ogdesc": "Charlie vs Character.AI: compara conversaciones privadas, 70 mentes históricas reales, roleplay, modelos de IA y precio.",
"twdesc": "Charlie vs Character.AI: compara conversaciones privadas, 70 mentes históricas reales, roleplay, modelos de IA y precio.",
 "h1": "Charlie vs Character.AI",
 "subtitle": "Ambas te dejan conversar con un elenco de personajes. Solo una mantiene cada conversación en privado — y basa sus mentes en cómo pensaban realmente las personas.",
 "intro": "Character.AI popularizó hablar con personalidades de IA. <strong>Charlie — Infinity Memory</strong> lleva la idea a un lugar más útil y más privado: en lugar de roleplay ficticio, llevas las preguntas reales de tu vida a versiones de IA de las mentes más sabias de la historia — y nada de lo que dices se recopila. Esta es la comparación honesta.",
 "glance": "De un vistazo",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Con quién hablas", "Versiones de IA de <strong>mentes históricas reales</strong> — Charlie Munger, Steve Jobs, Einstein, da Vinci, Marco Aurelio y otras — 70 mentes en total, basadas en cómo razonaban de verdad", "Personajes ficticios creados por usuarios, de calidad variable"),
  ("Tus conversaciones", "<span class='yes'>Guardadas solo en tu dispositivo</span> y en tu propio iCloud — nunca almacenadas ni usadas para entrenar", "Enviadas a servidores de la empresa y usadas para mejorar y entrenar el servicio"),
  ("Recopilación de datos", "<span class='yes'>Limitada</span> — identificador anónimo para análisis; Apple: «Datos no vinculados contigo»", "Recopila datos de cuenta, uso y conversaciones"),
  ("Registro obligatorio", "<span class='yes'>No</span> — sin cuenta, correo ni número de teléfono", "Requiere una cuenta"),
  ("Modelos de IA", "<span class='yes'>Muchos modelos de frontera</span> — Claude Fable, DeepSeek, Mistral, Kimi, Gemini — el mejor para cada tarea", "Los modelos propios de Character.AI"),
  ("Más allá del chat", "Una súper app de IA completa — mercados, productividad, viajes, educación, titulares en directo y más de 40 flujos de trabajo", "Sobre todo chat de personajes y roleplay"),
  ("Modelo de negocio", "Te sirve solo a ti — nunca monetiza tu atención ni tus datos; el 50% de los beneficios se destina a educación", "Suscripción y anuncios, construido en torno a la interacción"),
  ("Precio", "<span class='yes'>Gratis</span> (compras opcionales dentro de la app)", "Nivel gratuito con suscripción de pago"),
 ],
 "note": "Comparativa basada en información pública a junio de 2026. Character.AI es una marca de su titular; Charlie es una app independiente, no afiliada ni respaldada por aquella.",
 "sections": [
  ("Privacidad: tus conversaciones siguen siendo tuyas", [
   "Las preguntas que le llevas a un personaje de IA suelen ser lo más personal que escribirás — dudas, decisiones, cosas que no puedes decir en voz alta. Con Character.AI, esas conversaciones viven en servidores de la empresa y ayudan a entrenar el servicio. Charlie hace lo contrario: tus chats se <strong>guardan solo en tu dispositivo y en tu propio iCloud</strong>, nunca almacenados en nuestros servidores ni usados para entrenar el modelo de nadie.",
   "No hay <strong>registro</strong> — ni correo, ni número de teléfono, nada que vincule lo que dijiste con quién eres. La etiqueta oficial de privacidad de Apple para Charlie dice <a href='" + pp + "'>«Datos no vinculados contigo»</a>, la más estricta que existe.",
  ]),
  ("Mentes reales, fundamentadas — no roleplay ficticio", [
   "Character.AI está hecha para el roleplay abierto con bots creados por usuarios de calidad muy variable. La pestaña <strong>Geniuses</strong> de Charlie está hecha para el <strong>consejo</strong>: llevas una pregunta real a versiones de IA de las mentes más sabias de la historia — Charlie Munger, Steve Jobs, Albert Einstein, Leonardo da Vinci, Marco Aurelio y otras — 70 mentes en total — cada una basada en cómo razonaba de verdad esa persona, no en un personaje improvisado.",
   "Y como Charlie recurre a muchos <strong>modelos de frontera</strong> — Claude Fable, DeepSeek, Mistral, Kimi, Gemini — el razonamiento detrás de cada respuesta es tan fuerte como la mejor IA de hoy, no un único modelo propio.",
  ]),
  ("Más que una app de chat: una súper app de vida y mercados", [
   "Character.AI suele quedarse en la conversación. Charlie es además una <strong>súper app de IA completa</strong>: titulares globales en directo con análisis de un toque, más de 40 flujos de trabajo listos que abarcan mercados, productividad, viajes, educación y gestión diaria, y un cerebro inversor creado por el equipo de TradingTransformer, inspirado en la visión de Claude Shannon sobre la IA que elige acciones. Puedes conversar por <strong>texto, voz, foto o archivo</strong> — incluidos PDF, hojas de cálculo y URL.",
  ]),
 ],
 "related_heading": "Sigue leyendo",
 "related": [
  (hp, "Charlie — Infinity Memory: el SO inteligente y súper app de IA"),
  (hp + "charlie-vs-chatgpt.html", "Charlie vs ChatGPT"),
  (hp + "charlie-vs-gemini.html", "Charlie vs Gemini"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Preguntas frecuentes sobre Charlie"),
 ],
 "faq": [
  ("¿Es Charlie una buena alternativa a Character.AI?", "Sí, sobre todo si te importan la privacidad y el fondo. Charlie te deja hablar con versiones de IA de las mentes más sabias de la historia — Charlie Munger, Steve Jobs, Marco Aurelio y otras — 70 mentes en total — manteniendo cada conversación en tu propio dispositivo y sin registro. Además es una súper app de vida y mercados, no solo roleplay. Apple la etiqueta como «Datos no vinculados contigo»."),
  ("¿Charlie entrena con mis chats o los almacena?", "No. Tus conversaciones se guardan solo en tu dispositivo y en tu propio iCloud — nunca almacenadas en nuestros servidores ni usadas para entrenar modelos. Cuando Charlie llama a modelos de frontera por sus API, tu contenido tampoco se almacena ni se usa para entrenarlos."),
  ("¿Puedo hablar con figuras históricas reales, no solo con personajes ficticios?", "Sí. La pestaña Geniuses de Charlie se centra en versiones de IA de mentes históricas reales — Charlie Munger, Steve Jobs, Albert Einstein, Leonardo da Vinci, Marco Aurelio y otras — 70 mentes en total — cada una basada en cómo razonaba de verdad esa persona, en vez de roleplay ficticio abierto."),
  ("¿Es Charlie gratis como Character.AI?", "Charlie es gratis en iPhone, iPad, Mac y Apple Vision, con compras opcionales dentro de la app. No hace falta cuenta ni recopilación de datos para empezar."),
  ("¿Qué modelos de IA usa Charlie?", "Charlie dirige cada petición al mejor de muchos modelos de frontera — Claude (Fable) de Anthropic, DeepSeek, Mistral, Kimi y Gemini de Google entre ellos — en lugar de depender de un único modelo propio."),
 ],
}

# ---------------- French ----------------
hp, ap, fp, pp = rel("fr")
content["fr"] = {
"title": "Charlie vs Character.AI | Comparatif d’IA privée",
"desc": "Charlie vs Character.AI : comparez conversations privées, 70 esprits historiques, jeu de rôle, modèles d’IA et prix.",
 "keywords": "Charlie vs Character.AI, alternative à Character.AI, Character AI privé, parler aux figures historiques IA, IA Charlie Munger, IA Marc Aurèle, IA sur l'appareil, IA sans inscription, app IA multi-modèles, Claude Fable, DeepSeek, Mistral, Kimi, Gemini",
"ogdesc": "Charlie vs Character.AI : comparez conversations privées, 70 esprits historiques, jeu de rôle, modèles d’IA et prix.",
"twdesc": "Charlie vs Character.AI : comparez conversations privées, 70 esprits historiques, jeu de rôle, modèles d’IA et prix.",
 "h1": "Charlie vs Character.AI",
 "subtitle": "Les deux vous laissent discuter avec une galerie de personnages. Une seule garde chaque conversation privée — et ancre ses esprits dans la façon dont les gens pensaient vraiment.",
 "intro": "Character.AI a popularisé le fait de parler à des personnalités IA. <strong>Charlie — Infinity Memory</strong> pousse l'idée vers quelque chose de plus utile et de plus privé : au lieu d'un jeu de rôle fictif, vous apportez les vraies questions de votre vie à des versions IA des plus grands esprits de l'histoire — et rien de ce que vous dites n'est collecté. Voici la comparaison honnête.",
 "glance": "En un coup d'œil",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Avec qui vous parlez", "Des versions IA d'<strong>esprits historiques réels</strong> — Charlie Munger, Steve Jobs, Einstein, da Vinci, Marc Aurèle et d’autres — 70 esprits au total, ancrées dans leur vraie façon de raisonner", "Des personnages fictifs créés par les utilisateurs, de qualité variable"),
  ("Vos conversations", "<span class='yes'>Stockées uniquement sur votre appareil</span> et dans votre propre iCloud — jamais entreposées ni utilisées pour entraîner", "Envoyées aux serveurs de l'entreprise et utilisées pour améliorer et entraîner le service"),
  ("Collecte de données", "<span class='yes'>Limitée</span> — identifiant anonyme pour l’analyse ; Apple : « Données non liées à vous »", "Collecte des données de compte, d'usage et de conversation"),
  ("Inscription requise", "<span class='yes'>Non</span> — pas de compte, d'e-mail ni de numéro de téléphone", "Nécessite un compte"),
  ("Modèles d'IA", "<span class='yes'>De nombreux modèles de pointe</span> — Claude Fable, DeepSeek, Mistral, Kimi, Gemini — le meilleur pour chaque tâche", "Les modèles maison de Character.AI"),
  ("Au-delà du chat", "Une super app IA complète — marchés, productivité, voyage, éducation, actualité en direct et plus de 40 flux de travail", "Surtout du chat de personnages et du jeu de rôle"),
  ("Modèle économique", "Ne sert que vous — ne monétise jamais votre attention ni vos données ; 50 % des profits promis à l'éducation", "Abonnement et publicité, bâti autour de l'engagement"),
  ("Prix", "<span class='yes'>Gratuit</span> (achats intégrés optionnels)", "Offre gratuite avec abonnement payant"),
 ],
 "note": "Comparaison fondée sur des informations publiques en juin 2026. Character.AI est une marque de son détenteur respectif ; Charlie est une app indépendante, ni affiliée ni approuvée par celui-ci.",
 "sections": [
  ("Confidentialité : vos conversations restent les vôtres", [
   "Les questions que vous apportez à un personnage IA comptent souvent parmi les choses les plus personnelles que vous écrirez — doutes, décisions, choses que vous ne pouvez dire à voix haute. Avec Character.AI, ces conversations vivent sur les serveurs de l'entreprise et aident à entraîner le service. Charlie fait l'inverse : vos conversations sont <strong>stockées uniquement sur votre appareil et dans votre propre iCloud</strong>, jamais entreposées sur nos serveurs ni utilisées pour entraîner le modèle de qui que ce soit.",
   "Il n'y a <strong>aucune inscription</strong> — pas d'e-mail, pas de numéro de téléphone, rien qui relie ce que vous avez dit à qui vous êtes. L'étiquette officielle de confidentialité d'Apple pour Charlie indique <a href='" + pp + "'>« Données non liées à vous »</a>, la plus stricte qui soit.",
  ]),
  ("De vrais esprits, ancrés — pas du jeu de rôle fictif", [
   "Character.AI est conçue pour le jeu de rôle libre avec des bots créés par les utilisateurs, de qualité très variable. L'onglet <strong>Geniuses</strong> de Charlie est conçu pour le <strong>conseil</strong> : vous apportez une vraie question à des versions IA des plus grands esprits de l'histoire — Charlie Munger, Steve Jobs, Albert Einstein, Léonard de Vinci, Marc Aurèle et d’autres — 70 esprits au total — chacun ancré dans la vraie façon de raisonner de cette personne, et non un personnage improvisé.",
   "Et comme Charlie fait appel à de nombreux <strong>modèles de pointe</strong> — Claude Fable, DeepSeek, Mistral, Kimi, Gemini — le raisonnement derrière chaque réponse est aussi solide que la meilleure IA d'aujourd'hui, et non un unique modèle maison.",
  ]),
  ("Plus qu'une app de chat : une super app de vie et de marchés", [
   "Character.AI s'arrête le plus souvent à la conversation. Charlie est aussi une <strong>super app IA complète</strong> : actualité mondiale en direct avec analyse en un geste, plus de 40 flux de travail prêts à l'emploi couvrant marchés, productivité, voyage, éducation et gestion du quotidien, et un cerveau d'investisseur créé par l'équipe de TradingTransformer, inspiré par la vision de Claude Shannon d'une IA qui choisit les actions. Vous pouvez discuter par <strong>texte, voix, photo ou fichier</strong> — y compris PDF, feuilles de calcul et URL.",
  ]),
 ],
 "related_heading": "À lire ensuite",
 "related": [
  (hp, "Charlie — Infinity Memory : l'OS intelligent et la super app IA"),
  (hp + "charlie-vs-chatgpt.html", "Charlie vs ChatGPT"),
  (hp + "charlie-vs-gemini.html", "Charlie vs Gemini"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Questions fréquentes sur Charlie"),
 ],
 "faq": [
  ("Charlie est-elle une bonne alternative à Character.AI ?", "Oui, surtout si la confidentialité et le fond comptent pour vous. Charlie vous laisse parler à des versions IA des plus grands esprits de l'histoire — Charlie Munger, Steve Jobs, Marc Aurèle et d’autres — 70 esprits au total — tout en gardant chaque conversation sur votre propre appareil, sans inscription. C'est aussi une super app de vie et de marchés, pas seulement du jeu de rôle. Apple l'étiquette « Données non liées à vous »."),
  ("Charlie s'entraîne-t-elle sur mes conversations ou les stocke-t-elle ?", "Non. Vos conversations sont stockées uniquement sur votre appareil et dans votre propre iCloud — jamais entreposées sur nos serveurs ni utilisées pour entraîner des modèles. Quand Charlie appelle des modèles de pointe via leurs API, votre contenu n'est pas non plus stocké ni utilisé pour les entraîner."),
  ("Puis-je parler à de vraies figures historiques, pas seulement à des personnages fictifs ?", "Oui. L'onglet Geniuses de Charlie se concentre sur des versions IA d'esprits historiques réels — Charlie Munger, Steve Jobs, Albert Einstein, Léonard de Vinci, Marc Aurèle et d’autres — 70 esprits au total — chacun ancré dans la vraie façon de raisonner de cette personne, plutôt que du jeu de rôle fictif libre."),
  ("Charlie est-elle gratuite comme Character.AI ?", "Charlie est gratuite sur iPhone, iPad, Mac et Apple Vision, avec des achats intégrés optionnels. Aucun compte ni seulement un identifiant anonyme pour l’analyse n'est nécessaire pour commencer."),
  ("Quels modèles d'IA Charlie utilise-t-elle ?", "Charlie route chaque requête vers le meilleur de nombreux modèles de pointe — Claude (Fable) d'Anthropic, DeepSeek, Mistral, Kimi et Gemini de Google notamment — au lieu de dépendre d'un seul modèle maison."),
 ],
}

# ---------------- Japanese ----------------
hp, ap, fp, pp = rel("ja")
content["ja"] = {
"title": "Charlie vs Character.AI｜プライベートAI比較",
"desc": "Charlie と Character.AI を比較。非公開の会話、実在する歴史上の70人、ロールプレイ、AIモデル、料金の違いを解説します。",
 "keywords": "Charlie vs Character.AI, Character.AI 代替, プライベート Character AI, 歴史上の人物と話す AI, AI チャーリー・マンガー, AI マルクス・アウレリウス, オンデバイス AI チャット, サインイン不要 AI, マルチモデルAIアプリ, Claude Fable, DeepSeek, Mistral, Kimi, Gemini",
"ogdesc": "Charlie と Character.AI を比較。非公開の会話、実在する歴史上の70人、ロールプレイ、AIモデル、料金の違いを解説します。",
"twdesc": "Charlie と Character.AI を比較。非公開の会話、実在する歴史上の70人、ロールプレイ、AIモデル、料金の違いを解説します。",
 "h1": "Charlie vs Character.AI",
 "subtitle": "どちらもキャラクターと話せます。しかし、すべての会話を非公開に保ち、知性を実在の人物の実際の思考に基づかせるのは一方だけです。",
 "intro": "Character.AI は、AIキャラクターと話す体験を広めました。<strong>Charlie — Infinity Memory</strong> はその発想を、より役立ち、よりプライベートな方向へ進めます。架空のロールプレイではなく、人生の本当の問いを歴史上の賢人のAI版に持ち込めて、しかもあなたの発言は一切収集されません。これが率直な比較です。",
 "glance": "ひと目でわかる比較",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("話す相手", "<strong>実在の歴史的知性</strong>のAI版 — チャーリー・マンガー、スティーブ・ジョブズ、アインシュタイン、ダ・ヴィンチ、マルクス・アウレリウスなど70人。実際の考え方に基づく", "ユーザー作成の架空キャラクター。品質はさまざま"),
  ("あなたの会話", "<span class='yes'>あなたのデバイス</span>とあなた自身の iCloud だけに保存 — 蓄積も学習利用もされません", "企業のサーバーに送られ、サービスの改善・学習に利用"),
  ("データ収集", "<span class='yes'>限定的</span> — 分析用の匿名端末識別子のみ。Apple：「ユーザに関連付けられないデータ」", "アカウント・利用状況・会話のデータを収集"),
  ("サインイン", "<span class='yes'>不要</span> — アカウントもメールも電話番号も不要", "アカウントが必要"),
  ("AIモデル", "<span class='yes'>多数のフロンティアモデル</span> — Claude Fable、DeepSeek、Mistral、Kimi、Gemini — タスクごとに最適なものを選択", "Character.AI 独自のモデル"),
  ("チャットの先", "フル機能のAIスーパーアプリ — 市場、生産性、旅行、教育、ライブ世界ニュース、40以上のワークフロー", "主にキャラクターチャットとロールプレイ"),
  ("ビジネスモデル", "あなただけに仕える — 注意もデータも収益化しません。利益の50%を教育に寄付", "サブスクと広告。エンゲージメント中心"),
  ("価格", "<span class='yes'>無料</span>（オプションのアプリ内課金あり）", "無料プランと有料サブスク"),
 ],
 "note": "本比較は2026年6月時点の公開情報に基づきます。Character.AI は各権利者の商標です。Charlie は独立したアプリであり、提携や承認はありません。",
 "sections": [
  ("プライバシー：あなたの会話はあなたのもの", [
   "AIキャラクターに持ち込む問いは、しばしばあなたが書く中で最も個人的なもの — 迷い、決断、声に出して言えないこと — です。Character.AI ではそうした会話が企業のサーバーに保存され、サービスの学習に使われます。Charlie は逆です。あなたの会話は<strong>あなたのデバイスとあなた自身の iCloud だけに保存</strong>され、私たちのサーバーに蓄積されることも、誰のモデルの学習に使われることもありません。",
   "<strong>サインインは不要</strong>です — メールも電話番号も、あなたの発言と身元を結び付けるものは何もありません。Apple 公式の Charlie のプライバシーラベルは <a href='" + pp + "'>「ユーザに関連付けられないデータ」</a> — 最も厳格なラベルです。",
  ]),
  ("実在の知性に基づく — 架空のロールプレイではなく", [
   "Character.AI は、品質がさまざまなユーザー作成ボットとの自由なロールプレイのために作られています。Charlie の <strong>Geniuses</strong> タブは<strong>助言</strong>のために作られています。本当の問いを、歴史上の賢人のAI版 — チャーリー・マンガー、スティーブ・ジョブズ、アインシュタイン、レオナルド・ダ・ヴィンチ、マルクス・アウレリウスなど70人 — に持ち込めます。それぞれが、その人物の実際の考え方に基づいており、即興のキャラクターではありません。",
   "さらに Charlie は多数の<strong>フロンティアモデル</strong> — Claude Fable、DeepSeek、Mistral、Kimi、Gemini — を使い分けるため、各回答の背後にある思考は、単一の自社モデルではなく、今日最高のAIと同じ強さです。",
  ]),
  ("チャットアプリ以上：人生と市場のフルスーパーアプリ", [
   "Character.AI はたいてい会話で止まります。Charlie はさらに<strong>フル機能のAIスーパーアプリ</strong>です。ワンタップ分析つきのライブ世界ニュース、市場・生産性・旅行・教育・生活の雑務にわたる40以上の即戦力ワークフロー、そして TradingTransformer チームが作り、クロード・シャノンのAI株式選択のビジョンに着想を得た投資する頭脳。<strong>テキスト・音声・写真・ファイル</strong>（PDF、表計算、URL を含む）で対話できます。",
  ]),
 ],
 "related_heading": "あわせて読む",
 "related": [
  (hp, "Charlie — Infinity Memory：インテリジェントAI OS・スーパーアプリ"),
  (hp + "charlie-vs-chatgpt.html", "Charlie vs ChatGPT"),
  (hp + "charlie-vs-gemini.html", "Charlie vs Gemini"),
  (hp + "charlie-vs-perplexity.html", "Charlie vs Perplexity"),
  (ap, "Charlie vs Apple Intelligence"),
  (hp + "charlie-vs-manus.html", "Charlie vs Manus"),
  (fp, "Charlie についてのよくある質問"),
 ],
 "faq": [
  ("Charlie は Character.AI の良い代替になりますか？", "はい。特にプライバシーと中身を重視するならおすすめです。Charlie では、歴史上の賢人のAI版 — チャーリー・マンガー、スティーブ・ジョブズ、マルクス・アウレリウスなど70人 — と話せて、すべての会話をあなたのデバイスに保ち、サインインも不要です。単なるロールプレイではなく、人生と市場のスーパーアプリでもあります。Apple のラベルは「ユーザに関連付けられないデータ」です。"),
  ("Charlie は私の会話で学習したり、保存したりしますか？", "いいえ。あなたの会話はあなたのデバイスとあなた自身の iCloud だけに保存され、私たちのサーバーに蓄積されることも、モデルの学習に使われることもありません。Charlie が API 経由でフロンティアモデルを呼び出すときも、あなたのコンテンツは保存も学習利用もされません。"),
  ("架空のキャラクターではなく、実在の歴史上の人物と話せますか？", "はい。Charlie の Geniuses タブは、実在の歴史的知性のAI版 — チャーリー・マンガー、スティーブ・ジョブズ、アインシュタイン、レオナルド・ダ・ヴィンチ、マルクス・アウレリウスなど70人 — に焦点を当てています。自由な架空のロールプレイではなく、その人物の実際の考え方に基づいています。"),
  ("Charlie は Character.AI のように無料ですか？", "Charlie は iPhone・iPad・Mac・Apple Vision で無料で、オプションのアプリ内課金があります。始めるのにアカウントもアカウント不要で、分析には匿名端末識別子のみを使用です。"),
  ("Charlie はどのAIモデルを使っていますか？", "Charlie はリクエストごとに、Anthropic の Claude（Fable）、DeepSeek、Mistral、Kimi、Google の Gemini など多数のフロンティアモデルから最適なものを選びます。単一の自社モデルに頼りません。"),
 ],
}



render(SLUG, COMP, content)
