# -*- coding: utf-8 -*-
from _compare_lib import render

SLUG = "charlie-vs-manus.html"
COMP = "Manus"

def rel(p):
    base = "/" + (p + "/" if p else "")
    return (base,
            base + "charlie-vs-chatgpt.html",
            base + "charlie-vs-character-ai.html",
            base + "charlie-vs-gemini.html",
            base + "charlie-vs-perplexity.html",
            base + "charlie-vs-apple-intelligence.html",
            base + "#faq",
            base + "#data-privacy")

content = {}

# ---------------- English ----------------
hp, gp, cp, mp, pp, ap, fp, dp = rel("")
content[""] = {
"title": "Charlie vs Manus | Private AI Comparison",
"desc": "Charlie vs Manus: compare private on-device AI, autonomous agents, 70 historical minds, Apple support, workflows, and price.",
 "keywords": "Charlie vs Manus, Manus alternative, cheap Manus alternative, unlimited AI agent, AI agent flat price, Manus credits expensive, agentic AI iPhone, private AI agent, Claude Fable, DeepSeek, $99 unlimited AI, Manus heavy user cost",
"ogdesc": "Charlie vs Manus: compare private on-device AI, autonomous agents, 70 historical minds, Apple support, workflows, and price.",
"twdesc": "Charlie vs Manus: compare private on-device AI, autonomous agents, 70 historical minds, Apple support, workflows, and price.",
 "h1": "Charlie vs Manus",
 "subtitle": "Both run AI agents that get real work done. Only one charges a flat $99.99/month for unlimited use — instead of a credit meter that can drain thousands a month.",
 "intro": "Manus is a capable autonomous AI agent — but it runs on a <strong>credit meter</strong>, and heavy users routinely report burning <strong>$1,000–$5,000+ per month</strong> on add-on credit packs once a single complex task can cost 500–1,000 credits and a runaway loop can chew through 88,000 in one sitting. <strong>Charlie — Infinity Memory</strong> takes the opposite approach: a <strong>flat $99.99/month Diamond plan</strong> with <strong>unlimited agentic workflows</strong>, no credit anxiety, no sign-in, and every conversation kept on your own device. Here's the honest comparison.",
 "glance": "At a glance",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Pricing model", "<span class='yes'>Flat-rate, unlimited</span> — Diamond plan $99.99/month for unlimited agentic workflows; Gold from $49.99/month early-bird", "Credit meter — every task burns credits, heavy users add packs"),
  ("Heavy-user real cost", "<span class='yes'>$99.99/month, full stop</span> — same price whether you run 10 tasks or 10,000", "$1,000–$5,000+/month is common once add-on credit packs kick in"),
  ("Single complex task cost", "<span class='yes'>$0 marginal</span> — already covered by your flat plan", "500–1,000+ credits each; complex agents can hit 5,000+ on one job"),
  ("Predictability", "<span class='yes'>Fully predictable</span> — one bill, no surprise overages", "Unpredictable — users report burning a month's credits in an hour"),
  ("Sign-in required", "<span class='yes'>No</span> — no account, email, or phone number", "Account required"),
  ("Your conversations", "<span class='yes'>Stored only on your device</span> and your own iCloud — never warehoused or used to train", "Sent to the company's servers"),
  ("Data collection", "<span class='yes'>Limited</span> — anonymous device identifier for analytics; Apple: “Data Not Linked to You”", "Collects account, usage, and task data"),
  ("Beyond agents", "A full Apple super app — live news with one-tap analysis, counsel from history's wisest minds, 40+ workflows on iPhone, iPad, Mac &amp; Vision", "Primarily a single autonomous agent in a browser tab"),
 ],
 "note": "Comparison reflects publicly available information as of June 2026. Manus is a trademark of its respective owner; Charlie is an independent app and is not affiliated with or endorsed by it. Heavy-user cost figures for Manus reflect publicly reported user experience with credit consumption and add-on packs; your actual bill will vary with usage.",
 "sections": [
  ("The credit meter problem — and why a flat $99.99 changes the math", [
   "Manus's pricing is built around credits. The published tiers — $20 for 4,000 credits, $40 for 8,000, and $200 for 40,000 — look reasonable on paper, but the moment you actually use Manus the way it's marketed (as an autonomous agent that researches, writes, builds, and analyzes for hours), the meter runs hot. Users on Reddit consistently describe burning <strong>40% of a monthly allocation in a single hour</strong>, exhausting the free 1,000 starter credits on their <strong>first request</strong>, and watching looping tasks consume <strong>88,000 credits</strong> in one go. Once your monthly bucket is empty, the only way to keep working is to buy <strong>add-on credit packs</strong>, and that's where heavy agentic users routinely land at <strong>$1,000–$5,000+ per month</strong>.",
   "Charlie's <strong>Diamond plan is a flat $99.99/month for unlimited agentic workflows</strong>. There's no credit balance to watch, no surprise drain, and no incentive to write smaller prompts to save tokens. Run one task or ten thousand — the price is the same. For anyone using AI agents seriously, the math isn't close.",
  ]),
  ("Private by default — no account, only anonymous device analytics", [
   "Manus requires you to sign in, and your tasks and data are sent to the company's servers. Charlie takes the opposite path: there is <strong>no sign-in</strong> — no email, no phone number — and your conversations are <strong>stored only on your device and in your own iCloud</strong>, never warehoused on our servers and never used to train any model. Apple's official App Privacy label for Charlie reads <a href='" + dp + "'>“Data Not Linked to You”</a>, the strictest there is. The work your agents do for you stays yours.",
  ]),
  ("More than an agent: a full Apple super app", [
   "Manus is one thing — an autonomous agent in a browser tab. Charlie is a <strong>full Apple super app</strong> for iPhone, iPad, Mac, and Apple Vision: <strong>live global headlines with one-tap analysis</strong>, the <strong>Geniuses</strong> tab where you bring real questions to AI versions of history's wisest minds (Charlie Munger, Steve Jobs, Marcus Aurelius, and others — 70 minds in total), and <strong>40+ ready-made workflows</strong> across markets, productivity, travel, education, and life admin — with an investing brain built by the team behind TradingTransformer, inspired by Claude Shannon's vision of AI stock-picking. All powered by many frontier models — Claude Fable, DeepSeek, Mistral, Kimi, and Gemini.",
  ]),
 ],
 "related_heading": "Keep reading",
 "related": [
  (hp, "Charlie — Infinity Memory: the intelligent AI OS & super app"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (pp, "Charlie vs Perplexity"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (fp, "Frequently asked questions about Charlie"),
 ],
 "faq": [
  ("Is Charlie a cheaper Manus alternative?", "Dramatically cheaper for heavy users. Manus charges by credits — a single complex task can cost 500–1,000+ credits, and Reddit users routinely report spending $1,000–$5,000+ a month once add-on credit packs kick in. Charlie's Diamond plan is a flat $99.99/month for unlimited agentic workflows, with Gold available from $49.99/month early-bird. Same price whether you run 10 tasks or 10,000."),
  ("Does Charlie have unlimited AI agents?", "Yes. The Diamond plan is $99.99/month flat for unlimited agentic functions — no credit meter, no per-task billing, and no surprise overages."),
  ("Why is Manus so expensive for heavy users?", "Manus runs on credits, and the published tiers cap monthly credits at 4,000, 8,000, or 40,000. Once a complex agentic task can burn 500–1,000+ credits — and looping tasks have been reported consuming 88,000 in one run — heavy users have to buy add-on credit packs to keep working, which is how monthly bills routinely reach $1,000–$5,000+."),
  ("Is my work private with Charlie?", "Yes. There's no sign-in and only anonymous device analytics: your conversations and agent runs stay on your own device and in your own iCloud, never warehoused on our servers and never used to train models. Apple's App Privacy label reads “Data Not Linked to You.”"),
  ("Which AI models does Charlie use?", "Charlie routes each request to the best of many frontier models — Anthropic's Claude (Fable), DeepSeek, Mistral, Kimi, and Google's Gemini — instead of relying on a single one."),
  ("Is Charlie free?", "Charlie is free to download on iPhone, iPad, Mac, and Apple Vision, with optional in-app purchases. There's no account and only anonymous device analytics required to start. The Diamond unlimited tier is $99.99/month; Gold from $49.99/month early-bird."),
 ],
}

# ---------------- Spanish ----------------
hp, gp, cp, mp, pp, ap, fp, dp = rel("es")
content["es"] = {
"title": "Charlie vs Manus | Comparativa de IA privada",
"desc": "Charlie vs Manus: compara IA privada, agentes autónomos, 70 mentes históricas, dispositivos Apple, flujos y precio.",
 "keywords": "Charlie vs Manus, alternativa a Manus, alternativa barata a Manus, agente de IA ilimitado, IA agéntica precio plano, Manus créditos caros, agente de IA iPhone, agente de IA privado, Claude Fable, DeepSeek, IA ilimitada $99, coste Manus usuario intensivo",
"ogdesc": "Charlie vs Manus: compara IA privada, agentes autónomos, 70 mentes históricas, dispositivos Apple, flujos y precio.",
"twdesc": "Charlie vs Manus: compara IA privada, agentes autónomos, 70 mentes históricas, dispositivos Apple, flujos y precio.",
 "h1": "Charlie vs Manus",
 "subtitle": "Ambos ejecutan agentes de IA que hacen trabajo real. Solo uno cobra $99,99/mes plano por uso ilimitado — en lugar de un medidor de créditos que puede drenar miles al mes.",
 "intro": "Manus es un agente de IA autónomo capaz, pero funciona con un <strong>medidor de créditos</strong>, y los usuarios intensivos informan habitualmente de gastar <strong>entre $1.000 y $5.000+ al mes</strong> en paquetes adicionales una vez que una sola tarea compleja puede costar 500–1.000 créditos y un bucle puede consumir 88.000 de una sentada. <strong>Charlie — Infinity Memory</strong> toma el camino contrario: un <strong>plan Diamond plano de $99,99/mes</strong> con <strong>flujos de trabajo agénticos ilimitados</strong>, sin angustia por créditos, sin registro y con cada conversación en tu propio dispositivo. Esta es la comparación honesta.",
 "glance": "De un vistazo",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Modelo de precios", "<span class='yes'>Tarifa plana, ilimitada</span> — plan Diamond $99,99/mes por flujos agénticos ilimitados; Gold desde $49,99/mes early-bird", "Medidor de créditos — cada tarea consume créditos, los usuarios intensivos compran paquetes"),
  ("Coste real para usuario intensivo", "<span class='yes'>$99,99/mes, punto</span> — el mismo precio para 10 o 10.000 tareas", "$1.000–$5.000+/mes es habitual una vez que entran los paquetes de créditos"),
  ("Coste de una tarea compleja", "<span class='yes'>$0 marginal</span> — ya cubierto por tu plan plano", "500–1.000+ créditos cada una; agentes complejos pueden alcanzar 5.000+ en un trabajo"),
  ("Previsibilidad", "<span class='yes'>Totalmente previsible</span> — una factura, sin sorpresas", "Imprevisible — usuarios informan de quemar los créditos del mes en una hora"),
  ("Registro obligatorio", "<span class='yes'>No</span> — sin cuenta, correo ni número de teléfono", "Cuenta obligatoria"),
  ("Tus conversaciones", "<span class='yes'>Guardadas solo en tu dispositivo</span> y en tu propio iCloud — nunca almacenadas ni usadas para entrenar", "Enviadas a los servidores de la empresa"),
  ("Recopilación de datos", "<span class='yes'>Limitada</span> — identificador anónimo para análisis; Apple: «Datos no vinculados contigo»", "Recopila datos de cuenta, uso y tareas"),
  ("Más allá de los agentes", "Una súper app de Apple completa — noticias en directo con análisis de un toque, consejo de las mentes más sabias, más de 40 flujos en iPhone, iPad, Mac y Vision", "Sobre todo un único agente autónomo en una pestaña del navegador"),
 ],
 "note": "Comparativa basada en información pública a junio de 2026. Manus es una marca de su titular; Charlie es una app independiente, no afiliada ni respaldada por aquella. Las cifras de coste para usuario intensivo de Manus reflejan la experiencia pública reportada con consumo de créditos y paquetes adicionales; tu factura real variará según el uso.",
 "sections": [
  ("El problema del medidor — y por qué un plano de $99,99 cambia la matemática", [
   "El precio de Manus se basa en créditos. Los planes publicados — $20 por 4.000 créditos, $40 por 8.000 y $200 por 40.000 — parecen razonables sobre el papel, pero en cuanto usas Manus como se anuncia (un agente autónomo que investiga, escribe, construye y analiza durante horas), el medidor se calienta. Los usuarios en Reddit describen sistemáticamente quemar <strong>el 40% de la asignación mensual en una hora</strong>, agotar los 1.000 créditos iniciales gratuitos en su <strong>primera petición</strong> y ver tareas en bucle consumir <strong>88.000 créditos</strong> de una vez. Cuando se vacía el cubo mensual, la única forma de seguir trabajando es comprar <strong>paquetes de créditos adicionales</strong>, y ahí es donde los usuarios agénticos intensivos aterrizan habitualmente en <strong>$1.000–$5.000+ al mes</strong>.",
   "El <strong>plan Diamond de Charlie es plano: $99,99/mes por flujos agénticos ilimitados</strong>. No hay saldo de créditos que vigilar, ni drenajes por sorpresa, ni incentivo para escribir prompts más cortos por ahorrar tokens. Ejecuta una tarea o diez mil: el precio es el mismo. Para quien usa agentes de IA en serio, la cuenta no está reñida.",
  ]),
  ("Privado por defecto — sin cuenta, sin recopilar nada", [
   "Manus exige iniciar sesión, y tus tareas y datos se envían a sus servidores. Charlie hace lo contrario: <strong>no hay registro</strong> — ni correo ni número de teléfono — y tus conversaciones se <strong>guardan solo en tu dispositivo y en tu propio iCloud</strong>, nunca almacenadas en nuestros servidores ni usadas para entrenar ningún modelo. La etiqueta oficial de privacidad de Apple para Charlie dice <a href='" + dp + "'>«Datos no vinculados contigo»</a>, la más estricta que existe. El trabajo que tus agentes hacen por ti sigue siendo tuyo.",
  ]),
  ("Más que un agente: una súper app de Apple completa", [
   "Manus es una sola cosa — un agente autónomo en una pestaña del navegador. Charlie es una <strong>súper app de Apple completa</strong> para iPhone, iPad, Mac y Apple Vision: <strong>titulares globales en directo con análisis de un toque</strong>, la pestaña <strong>Geniuses</strong> donde llevas preguntas reales a versiones de IA de las mentes más sabias (Charlie Munger, Steve Jobs, Marco Aurelio y otras — 70 mentes en total), y <strong>más de 40 flujos de trabajo</strong> listos para usar en mercados, productividad, viajes, educación y gestión diaria — con un cerebro inversor creado por el equipo de TradingTransformer, inspirado en la visión de Claude Shannon sobre la IA que elige acciones. Todo impulsado por muchos modelos de frontera — Claude Fable, DeepSeek, Mistral, Kimi y Gemini.",
  ]),
 ],
 "related_heading": "Sigue leyendo",
 "related": [
  (hp, "Charlie — Infinity Memory: el SO inteligente y súper app de IA"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (pp, "Charlie vs Perplexity"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (fp, "Preguntas frecuentes sobre Charlie"),
 ],
 "faq": [
  ("¿Es Charlie una alternativa más barata a Manus?", "Mucho más barata para usuarios intensivos. Manus cobra por créditos — una sola tarea compleja puede costar 500–1.000+ créditos, y los usuarios de Reddit informan habitualmente de gastar $1.000–$5.000+ al mes una vez que entran los paquetes adicionales. El plan Diamond de Charlie es plano: $99,99/mes por flujos agénticos ilimitados, con Gold desde $49,99/mes early-bird. El mismo precio para 10 o 10.000 tareas."),
  ("¿Charlie tiene agentes de IA ilimitados?", "Sí. El plan Diamond cuesta $99,99/mes plano por funciones agénticas ilimitadas — sin medidor de créditos, sin facturación por tarea y sin sorpresas."),
  ("¿Por qué es Manus tan caro para usuarios intensivos?", "Manus funciona con créditos, y los planes publicados topan los créditos mensuales en 4.000, 8.000 o 40.000. Cuando una tarea agéntica compleja puede consumir 500–1.000+ créditos — y se han reportado bucles que consumen 88.000 en una sola ejecución —, los usuarios intensivos tienen que comprar paquetes adicionales para seguir trabajando, y por eso las facturas mensuales llegan habitualmente a $1.000–$5.000+."),
  ("¿Mi trabajo es privado con Charlie?", "Sí. No hay registro ni recopilación de datos: tus conversaciones y ejecuciones de agentes se quedan en tu propio dispositivo y en tu propio iCloud, nunca almacenadas en nuestros servidores ni usadas para entrenar modelos. La etiqueta de privacidad de Apple dice «Datos no vinculados contigo»."),
  ("¿Qué modelos de IA usa Charlie?", "Charlie dirige cada petición al mejor de muchos modelos de frontera — Claude (Fable) de Anthropic, DeepSeek, Mistral, Kimi y Gemini de Google — en lugar de depender de uno solo."),
  ("¿Es Charlie gratis?", "Charlie es gratis en iPhone, iPad, Mac y Apple Vision, con compras opcionales dentro de la app. No hace falta cuenta ni recopilación de datos para empezar. El nivel Diamond ilimitado cuesta $99,99/mes; Gold desde $49,99/mes early-bird."),
 ],
}

# ---------------- French ----------------
hp, gp, cp, mp, pp, ap, fp, dp = rel("fr")
content["fr"] = {
"title": "Charlie vs Manus | Comparatif d’IA privée",
"desc": "Charlie vs Manus : comparez IA privée, agents autonomes, 70 esprits historiques, appareils Apple, flux et prix.",
 "keywords": "Charlie vs Manus, alternative à Manus, alternative pas chère à Manus, agent IA illimité, IA agentique prix forfaitaire, crédits Manus chers, agent IA iPhone, agent IA privé, Claude Fable, DeepSeek, IA illimitée 99 $, coût Manus utilisateur intensif",
"ogdesc": "Charlie vs Manus : comparez IA privée, agents autonomes, 70 esprits historiques, appareils Apple, flux et prix.",
"twdesc": "Charlie vs Manus : comparez IA privée, agents autonomes, 70 esprits historiques, appareils Apple, flux et prix.",
 "h1": "Charlie vs Manus",
 "subtitle": "Les deux exécutent des agents IA qui font du vrai travail. Une seule facture 99,99 $/mois forfaitaire pour un usage illimité — au lieu d'un compteur de crédits qui peut drainer des milliers par mois.",
 "intro": "Manus est un agent IA autonome capable — mais il fonctionne avec un <strong>compteur de crédits</strong>, et les utilisateurs intensifs rapportent couramment dépenser <strong>1 000 à 5 000+ $ par mois</strong> en packs supplémentaires dès qu'une seule tâche complexe peut coûter 500 à 1 000 crédits et qu'une boucle peut en consommer 88 000 d'un coup. <strong>Charlie — Infinity Memory</strong> prend le chemin inverse : un <strong>plan Diamond forfaitaire à 99,99 $/mois</strong> avec <strong>des flux agentiques illimités</strong>, sans angoisse de crédits, sans inscription, et chaque conversation gardée sur votre propre appareil. Voici la comparaison honnête.",
 "glance": "En un coup d'œil",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Modèle de prix", "<span class='yes'>Forfait, illimité</span> — plan Diamond 99,99 $/mois pour des flux agentiques illimités ; Gold à partir de 49,99 $/mois early-bird", "Compteur de crédits — chaque tâche consomme des crédits, les utilisateurs intensifs achètent des packs"),
  ("Coût réel utilisateur intensif", "<span class='yes'>99,99 $/mois, point final</span> — même prix pour 10 ou 10 000 tâches", "1 000 à 5 000+ $/mois est courant dès que les packs de crédits entrent en jeu"),
  ("Coût d'une tâche complexe", "<span class='yes'>0 $ marginal</span> — déjà couvert par votre forfait", "500 à 1 000+ crédits chacune ; des agents complexes peuvent atteindre 5 000+ sur un seul travail"),
  ("Prévisibilité", "<span class='yes'>Totalement prévisible</span> — une facture, aucune surprise", "Imprévisible — des utilisateurs rapportent avoir brûlé un mois de crédits en une heure"),
  ("Inscription requise", "<span class='yes'>Non</span> — pas de compte, d'e-mail ni de numéro de téléphone", "Compte requis"),
  ("Vos conversations", "<span class='yes'>Stockées uniquement sur votre appareil</span> et dans votre propre iCloud — jamais entreposées ni utilisées pour entraîner", "Envoyées aux serveurs de l'entreprise"),
  ("Collecte de données", "<span class='yes'>Limitée</span> — identifiant anonyme pour l’analyse ; Apple : « Données non liées à vous »", "Collecte des données de compte, d'usage et de tâches"),
  ("Au-delà des agents", "Une super app Apple complète — actualité en direct avec analyse en un geste, conseil des plus grands esprits, plus de 40 flux sur iPhone, iPad, Mac et Vision", "Surtout un seul agent autonome dans un onglet de navigateur"),
 ],
 "note": "Comparaison fondée sur des informations publiques en juin 2026. Manus est une marque de son détenteur respectif ; Charlie est une app indépendante, ni affiliée ni approuvée par celle-ci. Les chiffres de coût utilisateur intensif pour Manus reflètent l'expérience publique rapportée avec la consommation de crédits et les packs supplémentaires ; votre facture réelle variera selon votre usage.",
 "sections": [
  ("Le problème du compteur — et pourquoi un forfait à 99,99 $ change le calcul", [
   "Le prix de Manus est bâti sur des crédits. Les paliers publiés — 20 $ pour 4 000 crédits, 40 $ pour 8 000, 200 $ pour 40 000 — semblent raisonnables sur le papier, mais dès que vous utilisez Manus comme il est vendu (un agent autonome qui cherche, écrit, construit et analyse pendant des heures), le compteur s'emballe. Sur Reddit, les utilisateurs décrivent systématiquement <strong>brûler 40 % de leur allocation mensuelle en une heure</strong>, épuiser les 1 000 crédits gratuits initiaux dès leur <strong>première requête</strong> et voir des tâches en boucle consommer <strong>88 000 crédits</strong> d'un coup. Une fois le seau mensuel vide, la seule façon de continuer est d'acheter des <strong>packs de crédits supplémentaires</strong>, et c'est là que les utilisateurs agentiques intensifs atterrissent couramment à <strong>1 000 à 5 000+ $ par mois</strong>.",
   "Le <strong>plan Diamond de Charlie est forfaitaire : 99,99 $/mois pour des flux agentiques illimités</strong>. Pas de solde à surveiller, pas de drainage surprise, et pas d'incitation à raccourcir vos prompts pour économiser des tokens. Lancez une tâche ou dix mille — le prix est identique. Pour qui utilise sérieusement des agents IA, le calcul ne souffre aucune ambiguïté.",
  ]),
  ("Privé par défaut — sans compte, rien de collecté", [
   "Manus exige une connexion, et vos tâches et données sont envoyées à ses serveurs. Charlie fait l'inverse : il n'y a <strong>aucune inscription</strong> — pas d'e-mail, pas de numéro de téléphone — et vos conversations sont <strong>stockées uniquement sur votre appareil et dans votre propre iCloud</strong>, jamais entreposées sur nos serveurs ni utilisées pour entraîner un modèle. L'étiquette officielle de confidentialité d'Apple pour Charlie indique <a href='" + dp + "'>« Données non liées à vous »</a>, la plus stricte qui soit. Le travail que vos agents font pour vous reste à vous.",
  ]),
  ("Plus qu'un agent : une super app Apple complète", [
   "Manus, c'est une seule chose — un agent autonome dans un onglet de navigateur. Charlie est une <strong>super app Apple complète</strong> pour iPhone, iPad, Mac et Apple Vision : <strong>actualité mondiale en direct avec analyse en un geste</strong>, l'onglet <strong>Geniuses</strong> où vous apportez de vraies questions à des versions IA des plus grands esprits (Charlie Munger, Steve Jobs, Marc Aurèle et d’autres — 70 esprits au total) et <strong>plus de 40 flux de travail</strong> prêts à l'emploi couvrant marchés, productivité, voyage, éducation et gestion du quotidien — avec un cerveau d'investisseur créé par l'équipe de TradingTransformer, inspiré par la vision de Claude Shannon d'une IA qui choisit les actions. Le tout propulsé par de nombreux modèles de pointe — Claude Fable, DeepSeek, Mistral, Kimi et Gemini.",
  ]),
 ],
 "related_heading": "À lire ensuite",
 "related": [
  (hp, "Charlie — Infinity Memory : l'OS intelligent et la super app IA"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (pp, "Charlie vs Perplexity"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (fp, "Questions fréquentes sur Charlie"),
 ],
 "faq": [
  ("Charlie est-elle une alternative moins chère à Manus ?", "Bien moins chère pour les utilisateurs intensifs. Manus facture aux crédits — une seule tâche complexe peut coûter 500 à 1 000+ crédits, et les utilisateurs Reddit rapportent couramment 1 000 à 5 000+ $/mois dès que les packs de crédits supplémentaires entrent en jeu. Le plan Diamond de Charlie est forfaitaire : 99,99 $/mois pour des flux agentiques illimités, avec Gold à partir de 49,99 $/mois early-bird. Même prix pour 10 ou 10 000 tâches."),
  ("Charlie a-t-elle des agents IA illimités ?", "Oui. Le plan Diamond est à 99,99 $/mois forfaitaire pour des fonctions agentiques illimitées — pas de compteur de crédits, pas de facturation à la tâche, pas de surprise."),
  ("Pourquoi Manus est-il si cher pour les utilisateurs intensifs ?", "Manus fonctionne aux crédits, et les paliers publiés plafonnent à 4 000, 8 000 ou 40 000 crédits par mois. Quand une tâche agentique complexe peut consommer 500 à 1 000+ crédits — et que des boucles ont été rapportées consommant 88 000 en une seule exécution —, les utilisateurs intensifs doivent acheter des packs supplémentaires pour continuer, et c'est ainsi que les factures mensuelles atteignent couramment 1 000 à 5 000+ $."),
  ("Mon travail est-il privé avec Charlie ?", "Oui. Aucune inscription ni collecte de données : vos conversations et exécutions d'agents restent sur votre propre appareil et dans votre propre iCloud, jamais entreposées sur nos serveurs ni utilisées pour entraîner des modèles. L'étiquette de confidentialité d'Apple indique « Données non liées à vous »."),
  ("Quels modèles d'IA Charlie utilise-t-elle ?", "Charlie route chaque requête vers le meilleur de nombreux modèles de pointe — Claude (Fable) d'Anthropic, DeepSeek, Mistral, Kimi et Gemini de Google — au lieu de dépendre d'un seul."),
  ("Charlie est-elle gratuite ?", "Charlie est gratuite sur iPhone, iPad, Mac et Apple Vision, avec des achats intégrés optionnels. Aucun compte ni seulement un identifiant anonyme pour l’analyse n'est nécessaire pour commencer. Le palier Diamond illimité est à 99,99 $/mois ; Gold à partir de 49,99 $/mois early-bird."),
 ],
}

# ---------------- Japanese ----------------
hp, gp, cp, mp, pp, ap, fp, dp = rel("ja")
content["ja"] = {
"title": "Charlie vs Manus｜プライベートAI比較",
"desc": "Charlie と Manus を比較。プライベートAI、自律エージェント、歴史上の70人、Apple端末、ワークフロー、料金を解説します。",
 "keywords": "Charlie vs Manus, Manus 代替, 安い Manus 代替, AI エージェント 無制限, エージェント型 AI 定額, Manus クレジット 高い, AI エージェント iPhone, プライベート AI エージェント, Claude Fable, DeepSeek, 月額99ドル 無制限 AI, Manus ヘビーユーザー コスト",
"ogdesc": "Charlie と Manus を比較。プライベートAI、自律エージェント、歴史上の70人、Apple端末、ワークフロー、料金を解説します。",
"twdesc": "Charlie と Manus を比較。プライベートAI、自律エージェント、歴史上の70人、Apple端末、ワークフロー、料金を解説します。",
 "h1": "Charlie vs Manus",
 "subtitle": "どちらも実務をこなす AI エージェントを動かします。しかし、月に何千ドルも吸い取りかねないクレジットメーターではなく、月額99.99ドル定額で無制限利用を提供するのは一方だけです。",
 "intro": "Manus は有能な自律型 AI エージェントですが、<strong>クレジットメーター</strong>で動きます。複雑なタスク1件で500～1,000クレジット、暴走ループ1回で88,000クレジットを使い切る事例もあり、ヘビーユーザーは追加パックで<strong>月1,000～5,000ドル超</strong>を払う事例が珍しくありません。<strong>Charlie — Infinity Memory</strong> は逆の道を行きます。<strong>月額99.99ドル定額の Diamond プラン</strong>で<strong>エージェント型ワークフローが無制限</strong>。クレジットの不安なし、サインインなし、すべての会話をあなた自身のデバイスに保ちます。これが率直な比較です。",
 "glance": "ひと目でわかる比較",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("価格モデル", "<span class='yes'>定額・無制限</span> — Diamond プラン月額99.99ドルでエージェント型ワークフロー無制限、Gold は早期割で月額49.99ドルから", "クレジットメーター — タスクごとに消費、ヘビーユーザーは追加パックを購入"),
  ("ヘビーユーザーの実コスト", "<span class='yes'>月99.99ドル、それだけ</span> — 10タスクでも10,000タスクでも同じ価格", "追加クレジットパックを買い始めると月1,000～5,000ドル超は一般的"),
  ("複雑なタスク1件のコスト", "<span class='yes'>追加0ドル</span> — 定額プランに含まれる", "1件あたり500～1,000クレジット超。複雑なエージェントは1ジョブで5,000クレジット超に達することも"),
  ("予測可能性", "<span class='yes'>完全に予測可能</span> — 1本の請求、想定外の超過なし", "予測不能 — 1か月分のクレジットを1時間で使い切る報告も"),
  ("サインイン", "<span class='yes'>不要</span> — アカウントもメールも電話番号も不要", "アカウントが必要"),
  ("あなたの会話", "<span class='yes'>あなたのデバイス</span>とあなた自身の iCloud だけに保存 — 蓄積も学習利用もされません", "企業のサーバーに送信"),
  ("データ収集", "<span class='yes'>限定的</span> — 分析用の匿名端末識別子のみ。Apple：「ユーザに関連付けられないデータ」", "アカウント・利用状況・タスクのデータを収集"),
  ("エージェントの先", "フル機能の Apple スーパーアプリ — ライブニュース＋ワンタップ分析、歴史上の賢人の助言、iPhone・iPad・Mac・Vision で40以上のワークフロー", "主にブラウザタブで動く単一の自律エージェント"),
 ],
 "note": "本比較は2026年6月時点の公開情報に基づきます。Manus は各権利者の商標です。Charlie は独立したアプリであり、提携や承認はありません。Manus のヘビーユーザーのコスト数値は、クレジット消費と追加パックに関して公開報告されたユーザー体験を反映したものです。実際の請求額は利用状況により変動します。",
 "sections": [
  ("メーター問題 — そして月99.99ドル定額が計算を変える理由", [
   "Manus の価格はクレジットを軸に組まれています。公開ティア — 4,000クレジットで20ドル、8,000で40ドル、40,000で200ドル — は紙の上では妥当に見えますが、宣伝どおりの使い方（数時間にわたって調査・執筆・構築・分析を行う自律エージェント）をした瞬間、メーターは過熱します。Reddit のユーザーは一様に、<strong>月の割り当ての40％を1時間で焼き切る</strong>、無料スターター1,000クレジットを<strong>初回リクエスト</strong>で使い切る、ループしたタスクが<strong>88,000クレジット</strong>を一気に消費する、と報告しています。月のバケツが空になれば、続けるには<strong>追加クレジットパックを買う</strong>しかなく、ヘビーなエージェント利用者はそこから<strong>月1,000～5,000ドル超</strong>に着地するのが通例です。",
   "<strong>Charlie の Diamond プランは月額99.99ドル定額でエージェント型ワークフロー無制限</strong>です。残高を気にする必要も、不意の枯渇も、トークン節約のためにプロンプトを縮める動機もありません。1タスクでも10,000タスクでも価格は同じ。AI エージェントを真剣に使う人にとって、この計算に競争はありません。",
  ]),
  ("既定でプライベート — アカウントなし、何も収集しない", [
   "Manus はサインインを必須とし、タスクとデータは企業のサーバーに送られます。Charlie は逆です。<strong>サインインは不要</strong> — メールも電話番号もなく — あなたの会話は<strong>あなたのデバイスとあなた自身の iCloud だけに保存</strong>され、私たちのサーバーに蓄積されることも、どのモデルの学習に使われることもありません。Apple 公式の Charlie のプライバシーラベルは <a href='" + dp + "'>「ユーザに関連付けられないデータ」</a> — 最も厳格なラベルです。エージェントがあなたのために行った仕事は、あなたのものです。",
  ]),
  ("エージェント以上：フル機能の Apple スーパーアプリ", [
   "Manus はひとつのこと — ブラウザタブの中の自律エージェント — です。Charlie は iPhone・iPad・Mac・Apple Vision のための<strong>フル機能の Apple スーパーアプリ</strong>です。<strong>ライブ世界ニュース＋ワンタップ分析</strong>、本物の問いを歴史上の賢人のAI版（チャーリー・マンガー、スティーブ・ジョブズ、マルクス・アウレリウスなど70人）に持ち込める <strong>Geniuses</strong> タブ、市場・生産性・旅行・教育・生活の雑務にわたる<strong>40以上の即戦力ワークフロー</strong>、そして TradingTransformer チームが作り、クロード・シャノンのAI株式選択のビジョンに着想を得た投資する頭脳。すべてが多数のフロンティアモデル — Claude Fable、DeepSeek、Mistral、Kimi、Gemini — で動きます。",
  ]),
 ],
 "related_heading": "あわせて読む",
 "related": [
  (hp, "Charlie — Infinity Memory：インテリジェントAI OS・スーパーアプリ"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (pp, "Charlie vs Perplexity"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (fp, "Charlie についてのよくある質問"),
 ],
 "faq": [
  ("Charlie は Manus より安い代替になりますか？", "ヘビーユーザーには圧倒的に安価です。Manus はクレジット課金で、複雑なタスク1件で500～1,000クレジット超になることもあり、Reddit のユーザーは追加パックを買い始めると月1,000～5,000ドル超を払う事例が珍しくありません。Charlie の Diamond プランは月額99.99ドル定額でエージェント型ワークフロー無制限。Gold は早期割で月額49.99ドルから。10タスクでも10,000タスクでも同じ価格です。"),
  ("Charlie には無制限の AI エージェントがありますか？", "あります。Diamond プランは月額99.99ドル定額でエージェント機能が無制限 — クレジットメーターも、タスクごとの課金も、想定外の超過もありません。"),
  ("なぜ Manus はヘビーユーザーにとって高くつくのですか？", "Manus はクレジットで動き、公開ティアは月4,000・8,000・40,000クレジットでキャップされます。複雑なエージェント型タスク1件で500～1,000クレジット超を消費しうること、そして1回の実行で88,000クレジットを消費したループの報告もあることから、ヘビーユーザーは追加パックを買って続行するしかなく、月の請求が1,000～5,000ドル超に達するのが通例になります。"),
  ("Charlie で私の作業はプライベートですか？", "はい。サインイン不要で、分析には匿名の端末識別子のみを使用します。会話とエージェントの実行はあなた自身のデバイスとあなた自身の iCloud に残り、私たちのサーバーに蓄積されることも、モデルの学習に使われることもありません。Apple のプライバシーラベルは「ユーザに関連付けられないデータ」です。"),
  ("Charlie はどの AI モデルを使いますか？", "Charlie はリクエストごとに、Anthropic の Claude（Fable）、DeepSeek、Mistral、Kimi、Google の Gemini など多数のフロンティアモデルから最適なものを選びます。単一のモデルに頼りません。"),
  ("Charlie は無料ですか？", "Charlie は iPhone・iPad・Mac・Apple Vision で無料で、オプションのアプリ内課金があります。始めるのにアカウントもアカウント不要で、分析には匿名端末識別子のみを使用です。Diamond の無制限ティアは月額99.99ドル、Gold は早期割で月額49.99ドルから。"),
 ],
}



render(SLUG, COMP, content)
