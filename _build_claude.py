# -*- coding: utf-8 -*-
from _compare_lib import render

SLUG = "charlie-vs-claude.html"
COMP = "Claude Code &amp; Cowork"

def rel(p):
    base = "/" + (p + "/" if p else "")
    return (base,
            base + "charlie-vs-chatgpt.html",
            base + "charlie-vs-character-ai.html",
            base + "charlie-vs-gemini.html",
            base + "charlie-vs-perplexity.html",
            base + "charlie-vs-manus.html",
            base + "charlie-vs-apple-intelligence.html",
            base + "#faq",
            base + "#data-privacy")

content = {}

# ---------------- English ----------------
hp, gp, cp, mp, pp, mnp, ap, fp, dp = rel("")
content[""] = {
"title": "Charlie vs Claude Code & Cowork | Decide vs Execute",
"desc": "Charlie vs Claude Code and Cowork: Charlie helps choose what is worth doing; Claude executes defined tasks. Compare privacy, workflows, and AI models.",
 "keywords": "Charlie vs Claude, Charlie vs Claude Code, Charlie vs Claude Cowork, decide what to do AI, AI for priorities, AI for reasoning, Claude alternative, Claude complement, Anthropic Claude, Claude Fable, AI coach iPhone, on-device AI, private AI",
"ogdesc": "Charlie vs Claude Code and Cowork: Charlie helps choose what is worth doing; Claude executes defined tasks. Compare privacy, workflows, and AI models.",
"twdesc": "Charlie vs Claude Code and Cowork: Charlie helps choose what is worth doing; Claude executes defined tasks. Compare privacy, workflows, and AI models.",
 "h1": "Charlie vs Claude Code &amp; Claude Cowork",
 "subtitle": "Two different jobs, one stack. Claude Code and Claude Cowork are built to execute the tasks you give them. Charlie is built to help you decide which tasks deserve your attention in the first place.",
 "intro": "Anthropic's <strong>Claude Code</strong> and <strong>Claude Cowork</strong> are excellent at one thing: <em>once you know what you want done</em>, they do it — write the function, refactor the module, draft the report, run the workflow. <strong>Charlie — Infinity Memory</strong> sits one layer up: it's built for the question that comes <em>before</em> execution — <strong>what's actually worth doing right now, and why?</strong> Live global headlines with one-tap analysis tell you what's changing in the world, the <strong>Geniuses</strong> tab brings real questions to AI versions of history's wisest minds (Munger, Jobs, Marcus Aurelius, and others — 70 minds in total), and 40+ Apple-native workflows help you set priorities across markets, life, and work. Charlie routes internally to Claude's <strong>Fable</strong> model alongside DeepSeek, Mistral, Kimi, and Gemini — so it doesn't replace Claude, it stands on top of it.",
 "glance": "At a glance",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Layer of the stack", "<span class='yes'>Decide</span> — what's worth doing, what matters most, why now", "Execute — once a task is defined, get it done well"),
  ("Core question answered", "<span class='yes'>“What should I do, and why?”</span> — orienting, prioritizing, sense-making", "“How do I do this task?” — coding, drafting, building, running tools"),
  ("Live world signal", "<span class='yes'>Live global headlines</span> with one-tap analysis that interprets what news <em>means</em> for you and the markets", "Not the focus — the user brings the situation in"),
  ("Counsel from wisest minds", "<span class='yes'>Yes</span> — Geniuses: AI versions of Charlie Munger, Steve Jobs, Einstein, Marcus Aurelius and others — 70 minds in total, grounded in how they actually reasoned", "A general-purpose assistant; no curated council of mentors"),
  ("Priority-finding workflows", "<span class='yes'>40+ ready-made workflows</span> across markets, productivity, travel, education, life admin", "Task execution and tool use — workflows are user-defined"),
  ("Underlying models", "<span class='yes'>Many frontier models, including Claude</span> — Anthropic's Claude (Fable), DeepSeek, Mistral, Kimi, Gemini", "Anthropic's Claude family"),
  ("Sign-in required", "<span class='yes'>No</span> — no account, email, or phone number", "Anthropic account required"),
  ("Your conversations", "<span class='yes'>Stored only on your device</span> and your own iCloud — never warehoused or used to train", "Sent to Anthropic's servers"),
  ("Data collection", "<span class='yes'>Limited</span> — anonymous device identifier for analytics; Apple: “Data Not Linked to You”", "Account, usage, and conversation data"),
  ("Price", "<span class='yes'>Free</span> to download (optional in-app purchases)", "Pro plans for Claude Code &amp; Cowork (paid)"),
 ],
 "note": "Comparison reflects publicly available information as of June 2026. Claude, Claude Code, and Claude Cowork are products of Anthropic; Charlie is an independent app and is not affiliated with or endorsed by Anthropic. Charlie uses Anthropic's Claude (Fable) as one of several frontier models it routes to.",
 "sections": [
  ("Decide what to do — before you do it", [
   "The dominant story of agent products in 2026 is <strong>execution</strong>: Claude Code writes and refactors your code; Claude Cowork drives multi-step workflows in your browser. They're remarkably good at it. But execution presupposes that you already know what's worth executing — and for most people, most of the time, <em>that's the actual hard part</em>. Markets move, events break, your portfolio shifts, your week fills up with possibilities, and the question isn't “how do I do this task?” but <strong>“of all the things I could do right now, which one matters most, and why?”</strong>",
   "Charlie is built for that question. The home surface is a stream of <strong>live global headlines</strong>, and a single tap gives you analysis that interprets what a story <em>means</em> for you and the markets. The <strong>Geniuses</strong> tab lets you bring the same situation to an AI Charlie Munger for the inversion test, an AI Steve Jobs for the focus test, an AI Marcus Aurelius for the equanimity test — each grounded in how that person actually reasoned. And 40+ ready-made workflows help you turn raw signal into a short-list of things actually worth doing. By the time you hand a task off to Claude Code or Claude Cowork to execute, you've already chosen the right task.",
  ]),
  ("Built on Claude — not against it", [
   "Charlie is not a Claude alternative; it's a layer above. Internally, Charlie routes each request to the best of many frontier models — <strong>Anthropic's Claude (Fable)</strong>, DeepSeek, Mistral, Kimi, and Google's Gemini — instead of relying on one. So when you tap “analyze this headline” or ask Munger what he'd avoid this week, you're often getting a Claude-quality answer underneath, with Charlie doing the surrounding work of context, persona, memory, and Apple-native presentation. The two products complement each other: use Charlie to decide what's worth your attention, then let Claude Code or Claude Cowork carry it out.",
  ]),
  ("Private by default — no account, only anonymous device analytics", [
   "Claude Code and Claude Cowork require an Anthropic account, and your prompts and code are sent to Anthropic's servers. Charlie takes the opposite path on the privacy of your <em>thinking</em>: there's <strong>no sign-in</strong> — no email, no phone number — and your conversations, headline analyses, and Geniuses dialogues are <strong>stored only on your device and in your own iCloud</strong>, never warehoused on our servers and never used to train any model. Apple's official App Privacy label for Charlie reads <a href='" + dp + "'>“Data Not Linked to You”</a>, the strictest there is. The reasoning you do about your life stays yours.",
  ]),
  ("More than a model — a full Apple super app", [
   "Beyond the headlines and Geniuses, Charlie is a <strong>full Apple super app</strong> for iPhone, iPad, Mac, and Apple Vision: 40+ ready-made workflows across markets, productivity, travel, education, and life admin, with an investing brain built by the team behind TradingTransformer, inspired by Claude Shannon's vision of AI stock-picking. Claude Code &amp; Cowork are powerful in a developer's terminal and a knowledge worker's browser; Charlie is what you reach for in the moments <em>between</em> — when you're trying to figure out what to do next.",
  ]),
 ],
 "related_heading": "Keep reading",
 "related": [
  (hp, "Charlie — Infinity Memory: the intelligent AI OS & super app"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (pp, "Charlie vs Perplexity"),
  (mnp, "Charlie vs Manus"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (fp, "Frequently asked questions about Charlie"),
 ],
 "faq": [
  ("Is Charlie a Claude alternative?", "Not exactly — Charlie is a different layer of the AI stack. Claude Code and Claude Cowork focus on how to execute tasks you've defined: writing code, running workflows, completing well-scoped jobs. Charlie focuses on the step before execution — helping you reason about which tasks are worth your attention in the first place — using live world news, counsel from AI versions of history's wisest minds (Munger, Jobs, Marcus Aurelius, and others — 70 minds in total), and 40+ priority-finding workflows. Internally, Charlie routes to many frontier models including Anthropic's Claude (Fable), so it stands on Claude rather than against it."),
  ("How is Charlie different from Claude Code?", "Claude Code is built to do programming tasks — write functions, refactor modules, run tests — once you've decided what to build. Charlie is built to help you decide what's worth building (or working on at all) in the first place: it surfaces what's changing in the world via live headlines with one-tap analysis, lets you bring real questions to AI Charlie Munger or Steve Jobs in the Geniuses tab, and provides 40+ workflows for setting priorities across markets and life. Use Charlie to choose the right task, then hand the execution to Claude Code."),
  ("How is Charlie different from Claude Cowork?", "Claude Cowork drives multi-step workflows — research, writing, browser automation — once a goal is given. Charlie helps you arrive at the right goal in the first place. Its home is a stream of live global headlines with one-tap interpretation; its Geniuses tab brings AI versions of history's wisest minds to bear on real questions; and its 40+ workflows help turn raw world signal into a short-list of things actually worth doing. Then Cowork can carry one out."),
  ("Does Charlie use Claude?", "Yes. Charlie routes each request to the best of many frontier models, and Anthropic's Claude (Fable) is one of them — alongside DeepSeek, Mistral, Kimi, and Google's Gemini. So when you tap one-touch analysis on a headline or ask a Geniuses mentor a question, the underlying answer is often Claude-powered."),
  ("Why focus on “what to do” instead of “how to do it”?", "Because for most people, most days, the bottleneck isn't execution — it's choosing what deserves attention. Markets move, headlines break, calendars fill up, and the cost of working hard on the wrong task is far greater than the cost of working slightly slower on the right one. Charlie's design assumes that helping you reason and prioritize before you act is more valuable than shaving minutes off the act itself."),
  ("Is my work private with Charlie?", "Yes. There's no sign-in and only anonymous device analytics: your conversations, headline analyses, and Geniuses dialogues stay on your own device and in your own iCloud, never warehoused on our servers and never used to train models. Apple's App Privacy label reads “Data Not Linked to You.” That's stricter than Claude Code or Claude Cowork, which require an Anthropic account and send your prompts and code to Anthropic's servers."),
  ("Is Charlie free?", "Charlie is free to download on iPhone, iPad, Mac, and Apple Vision, with optional in-app purchases. There's no account and only anonymous device analytics required to start."),
 ],
}

# ---------------- Spanish ----------------
hp, gp, cp, mp, pp, mnp, ap, fp, dp = rel("es")
content["es"] = {
"title": "Charlie vs Claude Code y Cowork | Decidir vs ejecutar",
"desc": "Charlie vs Claude Code y Cowork: Charlie ayuda a decidir qué merece la pena; Claude ejecuta tareas definidas. Compara privacidad, flujos y modelos.",
 "keywords": "Charlie vs Claude, Charlie vs Claude Code, Charlie vs Claude Cowork, IA para decidir qué hacer, IA para prioridades, IA para razonar, alternativa a Claude, complemento de Claude, Anthropic Claude, Claude Fable, coach de IA iPhone, IA en el dispositivo, IA privada",
"ogdesc": "Charlie vs Claude Code y Cowork: Charlie ayuda a decidir qué merece la pena; Claude ejecuta tareas definidas. Compara privacidad, flujos y modelos.",
"twdesc": "Charlie vs Claude Code y Cowork: Charlie ayuda a decidir qué merece la pena; Claude ejecuta tareas definidas. Compara privacidad, flujos y modelos.",
 "h1": "Charlie vs Claude Code y Claude Cowork",
 "subtitle": "Dos trabajos distintos, una misma pila. Claude Code y Claude Cowork están hechos para ejecutar las tareas que les das. Charlie está hecho para ayudarte a decidir qué tareas merecen tu atención en primer lugar.",
 "intro": "El <strong>Claude Code</strong> y <strong>Claude Cowork</strong> de Anthropic son excelentes en una cosa: <em>una vez que sabes qué quieres hecho</em>, lo hacen — escriben la función, refactorizan el módulo, redactan el informe, ejecutan el flujo. <strong>Charlie — Infinity Memory</strong> está una capa por encima: está hecho para la pregunta que viene <em>antes</em> de la ejecución — <strong>¿qué vale la pena hacer ahora mismo, y por qué?</strong> Los titulares globales en directo con análisis de un toque te dicen qué cambia en el mundo, la pestaña <strong>Geniuses</strong> lleva preguntas reales a versiones de IA de las mentes más sabias de la historia (Munger, Jobs, Marco Aurelio y otras — 70 mentes en total), y más de 40 flujos nativos de Apple te ayudan a fijar prioridades entre mercados, vida y trabajo. Charlie dirige internamente al modelo <strong>Fable</strong> de Claude junto a DeepSeek, Mistral, Kimi y Gemini — así que no reemplaza a Claude, se apoya sobre él.",
 "glance": "De un vistazo",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Capa de la pila", "<span class='yes'>Decidir</span> — qué vale la pena hacer, qué importa más, por qué ahora", "Ejecutar — una vez que la tarea está definida, hacerla bien"),
  ("Pregunta central", "<span class='yes'>«¿Qué debería hacer, y por qué?»</span> — orientar, priorizar, dar sentido", "«¿Cómo hago esta tarea?» — programar, redactar, construir, usar herramientas"),
  ("Señal del mundo en directo", "<span class='yes'>Titulares globales en directo</span> con análisis de un toque que interpreta lo que la noticia <em>significa</em> para ti y para los mercados", "No es el foco — el usuario aporta la situación"),
  ("Consejo de las mentes más sabias", "<span class='yes'>Sí</span> — Geniuses: versiones de IA de Charlie Munger, Steve Jobs, Einstein, Marco Aurelio y otras — 70 mentes en total, basadas en cómo razonaban de verdad", "Un asistente generalista; sin consejo curado de mentores"),
  ("Flujos para priorizar", "<span class='yes'>Más de 40 flujos listos</span> en mercados, productividad, viajes, educación y gestión diaria", "Ejecución de tareas y uso de herramientas — los flujos los define el usuario"),
  ("Modelos subyacentes", "<span class='yes'>Muchos modelos de frontera, incluido Claude</span> — Claude (Fable) de Anthropic, DeepSeek, Mistral, Kimi, Gemini", "La familia Claude de Anthropic"),
  ("Registro obligatorio", "<span class='yes'>No</span> — sin cuenta, correo ni número de teléfono", "Cuenta de Anthropic obligatoria"),
  ("Tus conversaciones", "<span class='yes'>Guardadas solo en tu dispositivo</span> y en tu propio iCloud — nunca almacenadas ni usadas para entrenar", "Enviadas a los servidores de Anthropic"),
  ("Recopilación de datos", "<span class='yes'>Limitada</span> — identificador anónimo para análisis; Apple: «Datos no vinculados contigo»", "Datos de cuenta, uso y conversación"),
  ("Precio", "<span class='yes'>Gratis</span> (compras opcionales dentro de la app)", "Planes Pro para Claude Code y Cowork (de pago)"),
 ],
 "note": "Comparativa basada en información pública a junio de 2026. Claude, Claude Code y Claude Cowork son productos de Anthropic; Charlie es una app independiente, no afiliada ni respaldada por Anthropic. Charlie utiliza Claude (Fable) de Anthropic como uno de varios modelos de frontera a los que dirige peticiones.",
 "sections": [
  ("Decide qué hacer — antes de hacerlo", [
   "La historia dominante de los productos agénticos en 2026 es la <strong>ejecución</strong>: Claude Code escribe y refactoriza tu código; Claude Cowork lleva flujos de varios pasos en tu navegador. Lo hacen notablemente bien. Pero ejecutar presupone que ya sabes qué vale la pena ejecutar — y para la mayoría de la gente, la mayor parte del tiempo, <em>esa es la parte difícil</em>. Los mercados se mueven, las noticias rompen, tu cartera cambia, tu semana se llena de posibilidades, y la pregunta no es «¿cómo hago esta tarea?» sino <strong>«de todas las cosas que podría hacer ahora, ¿cuál importa más, y por qué?»</strong>",
   "Charlie está hecho para esa pregunta. La pantalla principal es un flujo de <strong>titulares globales en directo</strong>, y un solo toque te da análisis que interpreta lo que una noticia <em>significa</em> para ti y para los mercados. La pestaña <strong>Geniuses</strong> te deja llevar la misma situación a una IA de Charlie Munger para la prueba de la inversión, a una IA de Steve Jobs para la prueba del foco, a una IA de Marco Aurelio para la prueba de la ecuanimidad — cada una basada en cómo razonaba esa persona. Y más de 40 flujos listos te ayudan a convertir la señal en una lista corta de cosas que de verdad merecen hacerse. Cuando le pasas una tarea a Claude Code o Claude Cowork para que la ejecute, ya elegiste la tarea correcta.",
  ]),
  ("Apoyado en Claude — no contra Claude", [
   "Charlie no es una alternativa a Claude; es una capa por encima. Internamente, Charlie dirige cada petición al mejor de muchos modelos de frontera — <strong>Claude (Fable) de Anthropic</strong>, DeepSeek, Mistral, Kimi y Gemini de Google — en lugar de depender de uno solo. Así que cuando tocas «analizar este titular» o le preguntas a Munger qué evitaría esta semana, a menudo recibes una respuesta de calidad Claude por debajo, con Charlie haciendo el trabajo de contexto, personaje, memoria y presentación nativa de Apple alrededor. Los dos productos se complementan: usa Charlie para decidir qué merece tu atención, y deja que Claude Code o Claude Cowork lo lleven a cabo.",
  ]),
  ("Privado por defecto — sin cuenta, sin recopilar nada", [
   "Claude Code y Claude Cowork requieren una cuenta de Anthropic, y tus prompts y tu código se envían a sus servidores. Charlie hace lo contrario con la privacidad de tu <em>pensamiento</em>: <strong>no hay registro</strong> — ni correo ni número de teléfono — y tus conversaciones, análisis de titulares y diálogos en Geniuses se <strong>guardan solo en tu dispositivo y en tu propio iCloud</strong>, nunca almacenados en nuestros servidores ni usados para entrenar ningún modelo. La etiqueta oficial de privacidad de Apple para Charlie dice <a href='" + dp + "'>«Datos no vinculados contigo»</a>, la más estricta que existe. El razonamiento que haces sobre tu vida sigue siendo tuyo.",
  ]),
  ("Más que un modelo — una súper app de Apple completa", [
   "Más allá de los titulares y Geniuses, Charlie es una <strong>súper app de Apple completa</strong> para iPhone, iPad, Mac y Apple Vision: más de 40 flujos listos en mercados, productividad, viajes, educación y gestión diaria, con un cerebro inversor creado por el equipo de TradingTransformer, inspirado en la visión de Claude Shannon sobre la IA que elige acciones. Claude Code y Cowork son potentes en la terminal del programador y en el navegador del trabajador del conocimiento; Charlie es lo que sacas en los momentos <em>intermedios</em> — cuando intentas decidir qué hacer a continuación.",
  ]),
 ],
 "related_heading": "Sigue leyendo",
 "related": [
  (hp, "Charlie — Infinity Memory: el SO inteligente y súper app de IA"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (pp, "Charlie vs Perplexity"),
  (mnp, "Charlie vs Manus"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (fp, "Preguntas frecuentes sobre Charlie"),
 ],
 "faq": [
  ("¿Es Charlie una alternativa a Claude?", "No exactamente — Charlie vive en otra capa de la pila de IA. Claude Code y Claude Cowork se centran en cómo ejecutar las tareas que ya definiste: escribir código, llevar flujos, completar trabajos bien acotados. Charlie se centra en el paso anterior — ayudarte a razonar qué tareas merecen tu atención en primer lugar — con noticias del mundo en directo, consejo de versiones de IA de las mentes más sabias de la historia (Munger, Jobs, Marco Aurelio y otras — 70 mentes en total) y más de 40 flujos para encontrar prioridades. Internamente, Charlie dirige peticiones a muchos modelos de frontera, incluido Claude (Fable) de Anthropic, así que se apoya en Claude en vez de oponérsele."),
  ("¿En qué se diferencia Charlie de Claude Code?", "Claude Code está hecho para tareas de programación — escribir funciones, refactorizar módulos, ejecutar pruebas — una vez que decidiste qué construir. Charlie está hecho para ayudarte a decidir qué vale la pena construir (o trabajar) en primer lugar: muestra qué cambia en el mundo con titulares en directo y análisis de un toque, te deja llevar preguntas reales a una IA de Charlie Munger o Steve Jobs en la pestaña Geniuses y ofrece más de 40 flujos para fijar prioridades entre mercados y vida. Usa Charlie para elegir la tarea correcta, y luego pasa la ejecución a Claude Code."),
  ("¿En qué se diferencia Charlie de Claude Cowork?", "Claude Cowork lleva flujos de varios pasos — investigación, redacción, automatización del navegador — una vez que se le da un objetivo. Charlie te ayuda a llegar al objetivo correcto en primer lugar. Su pantalla principal es un flujo de titulares globales en directo con interpretación de un toque; su pestaña Geniuses trae versiones de IA de las mentes más sabias para preguntas reales; y sus más de 40 flujos ayudan a convertir la señal del mundo en una lista corta de cosas que de verdad merecen hacerse. Después, Cowork puede llevar una a cabo."),
  ("¿Charlie usa Claude?", "Sí. Charlie dirige cada petición al mejor de muchos modelos de frontera, y Claude (Fable) de Anthropic es uno de ellos — junto a DeepSeek, Mistral, Kimi y Gemini de Google. Así que cuando tocas el análisis de un toque sobre un titular o le haces una pregunta a un mentor de Geniuses, la respuesta de fondo a menudo viene de Claude."),
  ("¿Por qué centrarse en «qué hacer» en vez de «cómo hacerlo»?", "Porque para la mayoría de la gente, la mayoría de los días, el cuello de botella no es la ejecución — es elegir qué merece atención. Los mercados se mueven, las noticias rompen, las agendas se llenan, y el coste de trabajar duro en la tarea equivocada es mucho mayor que el de trabajar un poco más lento en la correcta. El diseño de Charlie asume que ayudarte a razonar y priorizar antes de actuar es más valioso que ahorrar minutos al acto en sí."),
  ("¿Mi trabajo es privado con Charlie?", "Sí. No hay registro ni recopilación de datos: tus conversaciones, análisis de titulares y diálogos en Geniuses se quedan en tu propio dispositivo y en tu propio iCloud, nunca almacenados en nuestros servidores ni usados para entrenar modelos. La etiqueta de privacidad de Apple dice «Datos no vinculados contigo». Es más estricto que Claude Code o Claude Cowork, que requieren una cuenta de Anthropic y envían tus prompts y código a sus servidores."),
  ("¿Es Charlie gratis?", "Charlie es gratis en iPhone, iPad, Mac y Apple Vision, con compras opcionales dentro de la app. No hace falta cuenta ni recopilación de datos para empezar."),
 ],
}

# ---------------- French ----------------
hp, gp, cp, mp, pp, mnp, ap, fp, dp = rel("fr")
content["fr"] = {
"title": "Charlie vs Claude Code et Cowork | Décider vs exécuter",
"desc": "Charlie vs Claude Code et Cowork : Charlie aide à décider quoi faire ; Claude exécute les tâches définies. Comparez confidentialité, flux et modèles.",
 "keywords": "Charlie vs Claude, Charlie vs Claude Code, Charlie vs Claude Cowork, IA pour décider quoi faire, IA pour les priorités, IA pour raisonner, alternative à Claude, complément de Claude, Anthropic Claude, Claude Fable, coach IA iPhone, IA sur l'appareil, IA privée",
"ogdesc": "Charlie vs Claude Code et Cowork : Charlie aide à décider quoi faire ; Claude exécute les tâches définies. Comparez confidentialité, flux et modèles.",
"twdesc": "Charlie vs Claude Code et Cowork : Charlie aide à décider quoi faire ; Claude exécute les tâches définies. Comparez confidentialité, flux et modèles.",
 "h1": "Charlie vs Claude Code et Claude Cowork",
 "subtitle": "Deux jobs différents, une seule pile. Claude Code et Claude Cowork sont faits pour exécuter les tâches que vous leur donnez. Charlie est fait pour vous aider à décider quelles tâches méritent votre attention en premier lieu.",
 "intro": "<strong>Claude Code</strong> et <strong>Claude Cowork</strong> d'Anthropic excellent dans une chose : <em>une fois que vous savez ce que vous voulez fait</em>, ils le font — écrivent la fonction, refactorisent le module, rédigent le rapport, lancent le flux. <strong>Charlie — Infinity Memory</strong> se situe un étage au-dessus : il est fait pour la question qui vient <em>avant</em> l'exécution — <strong>qu'est-ce qui vaut vraiment la peine d'être fait, et pourquoi maintenant ?</strong> L'actualité mondiale en direct avec analyse en un geste vous dit ce qui change dans le monde, l'onglet <strong>Geniuses</strong> apporte de vraies questions à des versions IA des plus grands esprits de l'histoire (Munger, Jobs, Marc Aurèle et d’autres — 70 esprits au total), et plus de 40 flux Apple-natifs vous aident à fixer vos priorités entre marchés, vie et travail. Charlie route en interne vers le modèle <strong>Fable</strong> de Claude, aux côtés de DeepSeek, Mistral, Kimi et Gemini — il ne remplace donc pas Claude, il s'appuie dessus.",
 "glance": "En un coup d'œil",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("Étage de la pile", "<span class='yes'>Décider</span> — ce qui mérite d'être fait, ce qui compte le plus, pourquoi maintenant", "Exécuter — une fois la tâche définie, la mener à bien"),
  ("Question centrale", "<span class='yes'>« Que devrais-je faire, et pourquoi ? »</span> — s'orienter, prioriser, donner du sens", "« Comment fais-je cette tâche ? » — coder, rédiger, construire, utiliser des outils"),
  ("Signal du monde en direct", "<span class='yes'>Actualité mondiale en direct</span> avec analyse en un geste qui interprète ce que l'actualité <em>signifie</em> pour vous et les marchés", "Pas le focus — l'utilisateur apporte la situation"),
  ("Conseil des plus grands esprits", "<span class='yes'>Oui</span> — Geniuses : versions IA de Charlie Munger, Steve Jobs, Einstein, Marc Aurèle et d’autres — 70 esprits au total, ancrées dans leur vraie façon de raisonner", "Un assistant généraliste ; pas de conseil de mentors curé"),
  ("Flux pour prioriser", "<span class='yes'>Plus de 40 flux prêts à l'emploi</span> couvrant marchés, productivité, voyage, éducation et gestion du quotidien", "Exécution de tâches et usage d'outils — les flux sont définis par l'utilisateur"),
  ("Modèles sous-jacents", "<span class='yes'>De nombreux modèles de pointe, dont Claude</span> — Claude (Fable) d'Anthropic, DeepSeek, Mistral, Kimi, Gemini", "La famille Claude d'Anthropic"),
  ("Inscription requise", "<span class='yes'>Non</span> — pas de compte, d'e-mail ni de numéro de téléphone", "Compte Anthropic requis"),
  ("Vos conversations", "<span class='yes'>Stockées uniquement sur votre appareil</span> et dans votre propre iCloud — jamais entreposées ni utilisées pour entraîner", "Envoyées aux serveurs d'Anthropic"),
  ("Collecte de données", "<span class='yes'>Limitée</span> — identifiant anonyme pour l’analyse ; Apple : « Données non liées à vous »", "Données de compte, d'usage et de conversation"),
  ("Prix", "<span class='yes'>Gratuit</span> (achats intégrés optionnels)", "Plans Pro pour Claude Code et Cowork (payants)"),
 ],
 "note": "Comparaison fondée sur des informations publiques en juin 2026. Claude, Claude Code et Claude Cowork sont des produits d'Anthropic ; Charlie est une app indépendante, ni affiliée ni approuvée par Anthropic. Charlie utilise Claude (Fable) d'Anthropic comme l'un des nombreux modèles de pointe vers lesquels il route ses requêtes.",
 "sections": [
  ("Décider quoi faire — avant de le faire", [
   "L'histoire dominante des produits agentiques en 2026, c'est l'<strong>exécution</strong> : Claude Code écrit et refactorise votre code ; Claude Cowork mène des flux multi-étapes dans votre navigateur. Ils le font remarquablement bien. Mais exécuter présuppose que vous savez déjà ce qui vaut la peine d'être exécuté — et pour la plupart des gens, la plupart du temps, <em>c'est ça la vraie partie difficile</em>. Les marchés bougent, l'actualité éclate, votre portefeuille évolue, votre semaine se remplit de possibilités, et la question n'est pas « comment je fais cette tâche ? » mais <strong>« parmi tout ce que je pourrais faire maintenant, qu'est-ce qui compte le plus, et pourquoi ? »</strong>",
   "Charlie est fait pour cette question. L'écran principal est un flux d'<strong>actualité mondiale en direct</strong>, et un seul geste vous donne une analyse qui interprète ce qu'une nouvelle <em>signifie</em> pour vous et les marchés. L'onglet <strong>Geniuses</strong> vous laisse apporter la même situation à un IA Charlie Munger pour le test d'inversion, à un IA Steve Jobs pour le test du focus, à un IA Marc Aurèle pour le test de l'équanimité — chacun ancré dans la vraie façon de raisonner de la personne. Et plus de 40 flux prêts à l'emploi vous aident à transformer le signal en une liste courte de choses qui valent vraiment la peine. Au moment où vous confiez une tâche à Claude Code ou Claude Cowork pour qu'ils l'exécutent, vous avez déjà choisi la bonne tâche.",
  ]),
  ("Bâti sur Claude — pas contre Claude", [
   "Charlie n'est pas une alternative à Claude ; c'est une couche au-dessus. En interne, Charlie route chaque requête vers le meilleur de nombreux modèles de pointe — <strong>Claude (Fable) d'Anthropic</strong>, DeepSeek, Mistral, Kimi et Gemini de Google — au lieu de dépendre d'un seul. Ainsi, quand vous touchez « analyser ce titre » ou demandez à Munger ce qu'il éviterait cette semaine, vous obtenez souvent une réponse de qualité Claude en arrière-plan, Charlie faisant le travail autour : contexte, persona, mémoire et présentation Apple-native. Les deux produits se complètent : utilisez Charlie pour décider de ce qui mérite votre attention, puis laissez Claude Code ou Claude Cowork s'en charger.",
  ]),
  ("Privé par défaut — sans compte, rien de collecté", [
   "Claude Code et Claude Cowork exigent un compte Anthropic, et vos prompts et votre code sont envoyés à leurs serveurs. Charlie fait l'inverse pour la confidentialité de votre <em>réflexion</em> : il n'y a <strong>aucune inscription</strong> — pas d'e-mail, pas de numéro de téléphone — et vos conversations, analyses de titres et dialogues Geniuses sont <strong>stockés uniquement sur votre appareil et dans votre propre iCloud</strong>, jamais entreposés sur nos serveurs ni utilisés pour entraîner un modèle. L'étiquette officielle de confidentialité d'Apple pour Charlie indique <a href='" + dp + "'>« Données non liées à vous »</a>, la plus stricte qui soit. Le raisonnement que vous menez sur votre vie reste à vous.",
  ]),
  ("Plus qu'un modèle — une super app Apple complète", [
   "Au-delà des titres et de Geniuses, Charlie est une <strong>super app Apple complète</strong> pour iPhone, iPad, Mac et Apple Vision : plus de 40 flux prêts à l'emploi couvrant marchés, productivité, voyage, éducation et gestion du quotidien, avec un cerveau d'investisseur créé par l'équipe de TradingTransformer, inspiré par la vision de Claude Shannon d'une IA qui choisit les actions. Claude Code et Cowork sont puissants dans le terminal d'un développeur et le navigateur d'un travailleur du savoir ; Charlie, c'est ce que vous attrapez dans les moments <em>entre les deux</em> — quand vous essayez de décider quoi faire ensuite.",
  ]),
 ],
 "related_heading": "À lire ensuite",
 "related": [
  (hp, "Charlie — Infinity Memory : l'OS intelligent et la super app IA"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (pp, "Charlie vs Perplexity"),
  (mnp, "Charlie vs Manus"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (fp, "Questions fréquentes sur Charlie"),
 ],
 "faq": [
  ("Charlie est-elle une alternative à Claude ?", "Pas exactement — Charlie vit à un autre étage de la pile d'IA. Claude Code et Claude Cowork se concentrent sur la façon d'exécuter les tâches que vous avez définies : écrire du code, mener des flux, terminer des travaux bien cadrés. Charlie se concentre sur l'étape précédente — vous aider à raisonner sur les tâches qui méritent votre attention en premier lieu — avec l'actualité mondiale en direct, le conseil de versions IA des plus grands esprits de l'histoire (Munger, Jobs, Marc Aurèle et d’autres — 70 esprits au total) et plus de 40 flux pour trouver vos priorités. En interne, Charlie route vers de nombreux modèles de pointe dont Claude (Fable) d'Anthropic, donc il s'appuie sur Claude plutôt que de s'y opposer."),
  ("En quoi Charlie diffère-t-elle de Claude Code ?", "Claude Code est fait pour des tâches de programmation — écrire des fonctions, refactoriser des modules, lancer des tests — une fois que vous avez décidé quoi construire. Charlie est faite pour vous aider à décider quoi vaut la peine d'être construit (ou travaillé) en premier lieu : elle fait remonter ce qui change dans le monde via l'actualité en direct avec analyse en un geste, vous laisse apporter de vraies questions à un IA Charlie Munger ou Steve Jobs dans l'onglet Geniuses, et fournit plus de 40 flux pour fixer des priorités entre marchés et vie. Utilisez Charlie pour choisir la bonne tâche, puis confiez l'exécution à Claude Code."),
  ("En quoi Charlie diffère-t-elle de Claude Cowork ?", "Claude Cowork mène des flux multi-étapes — recherche, rédaction, automatisation de navigateur — une fois qu'un objectif est donné. Charlie vous aide à arriver au bon objectif en premier lieu. Son écran principal est un flux d'actualité mondiale en direct avec interprétation en un geste ; son onglet Geniuses apporte des versions IA des plus grands esprits sur de vraies questions ; et ses plus de 40 flux aident à transformer le signal du monde en une liste courte de choses qui valent vraiment la peine. Ensuite, Cowork peut en mener une à bien."),
  ("Charlie utilise-t-elle Claude ?", "Oui. Charlie route chaque requête vers le meilleur de nombreux modèles de pointe, et Claude (Fable) d'Anthropic en fait partie — aux côtés de DeepSeek, Mistral, Kimi et Gemini de Google. Donc, quand vous touchez l'analyse en un geste sur un titre ou que vous posez une question à un mentor Geniuses, la réponse sous-jacente vient souvent de Claude."),
  ("Pourquoi se concentrer sur « quoi faire » plutôt que « comment le faire » ?", "Parce que pour la plupart des gens, la plupart des jours, le goulot d'étranglement n'est pas l'exécution — c'est de choisir ce qui mérite l'attention. Les marchés bougent, l'actualité éclate, les agendas se remplissent, et le coût de travailler dur sur la mauvaise tâche est bien plus élevé que celui de travailler un peu plus lentement sur la bonne. Le design de Charlie suppose que vous aider à raisonner et à prioriser avant d'agir vaut plus que de gagner quelques minutes sur l'acte lui-même."),
  ("Mon travail est-il privé avec Charlie ?", "Oui. Aucune inscription ni collecte de données : vos conversations, analyses de titres et dialogues Geniuses restent sur votre propre appareil et dans votre propre iCloud, jamais entreposés sur nos serveurs ni utilisés pour entraîner des modèles. L'étiquette de confidentialité d'Apple indique « Données non liées à vous ». C'est plus strict que Claude Code ou Claude Cowork, qui exigent un compte Anthropic et envoient vos prompts et votre code à leurs serveurs."),
  ("Charlie est-elle gratuite ?", "Charlie est gratuite sur iPhone, iPad, Mac et Apple Vision, avec des achats intégrés optionnels. Aucun compte ni seulement un identifiant anonyme pour l’analyse n'est nécessaire pour commencer."),
 ],
}

# ---------------- Japanese ----------------
hp, gp, cp, mp, pp, mnp, ap, fp, dp = rel("ja")
content["ja"] = {
"title": "Charlie vs Claude Code・Cowork｜判断と実行",
"desc": "Charlie と Claude Code・Cowork を比較。Charlie は何をすべきかの判断を助け、Claude は決めた仕事を実行します。",
 "keywords": "Charlie vs Claude, Charlie vs Claude Code, Charlie vs Claude Cowork, 何をすべきかを決める AI, 優先順位 AI, 推論する AI, Claude 代替, Claude 補完, Anthropic Claude, Claude Fable, AI コーチ iPhone, オンデバイス AI, プライベート AI",
"ogdesc": "Charlie と Claude Code・Cowork を比較。Charlie は何をすべきかの判断を助け、Claude は決めた仕事を実行します。",
"twdesc": "Charlie と Claude Code・Cowork を比較。Charlie は何をすべきかの判断を助け、Claude は決めた仕事を実行します。",
 "h1": "Charlie vs Claude Code・Claude Cowork",
 "subtitle": "ふたつの異なる仕事、ひとつのスタック。Claude Code と Claude Cowork は、あなたが渡したタスクを実行するために作られています。Charlie は、そもそもどのタスクが注意に値するかをあなたが決めるのを助けるために作られています。",
 "intro": "Anthropic の <strong>Claude Code</strong> と <strong>Claude Cowork</strong> はひとつのことに優れています。<em>何をしたいかが分かっていれば</em>、それをやってくれます — 関数を書き、モジュールをリファクタリングし、レポートを下書きし、ワークフローを走らせる。<strong>Charlie — Infinity Memory</strong> は一段上にいます。実行の<em>前</em>に来る問い — <strong>「いま本当にやる価値があるのは何で、なぜなのか？」</strong> のために作られています。ワンタップ分析つきのライブ世界ニュースが世界の変化を伝え、<strong>Geniuses</strong> タブは歴史上の賢人のAI版（マンガー、ジョブズ、マルクス・アウレリウスなど70人）に本当の問いを持ち込ませ、40以上の Apple ネイティブのワークフローが市場・暮らし・仕事の優先順位づけを助けます。Charlie は内部で Claude の <strong>Fable</strong> モデルに、DeepSeek・Mistral・Kimi・Gemini と並べてリクエストをルーティングします。だから Claude を置き換えるのではなく、その上に立ちます。",
 "glance": "ひと目でわかる比較",
 "col_noark": "Charlie — Infinity Memory",
 "rows": [
  ("スタックの層", "<span class='yes'>決める</span> — 何をやる価値があるか、何が一番大事か、なぜいまか", "実行する — タスクが定まれば、それをうまく仕上げる"),
  ("中心的な問い", "<span class='yes'>「私は何をすべきか、なぜか？」</span> — 方向づけ、優先順位、意味づけ", "「このタスクをどうやるか？」 — コード、文章、構築、ツール利用"),
  ("ライブな世界の信号", "<span class='yes'>ライブ世界ニュース</span>＋ワンタップ分析。記事があなたと市場にとって何を<em>意味するか</em>を解釈", "焦点ではない — 状況はユーザーが持ち込む"),
  ("賢人からの助言", "<span class='yes'>あり</span> — Geniuses：チャーリー・マンガー、スティーブ・ジョブズ、アインシュタイン、マルクス・アウレリウスなど70人のAI版。実際の考え方に基づく", "汎用アシスタント。キュレーションされたメンター評議会はなし"),
  ("優先順位づけのワークフロー", "<span class='yes'>40以上の即戦力ワークフロー</span> — 市場・生産性・旅行・教育・生活の雑務", "タスクの実行とツール利用 — ワークフローはユーザー定義"),
  ("基盤モデル", "<span class='yes'>Claude を含む多数のフロンティアモデル</span> — Anthropic の Claude（Fable）、DeepSeek、Mistral、Kimi、Gemini", "Anthropic の Claude ファミリー"),
  ("サインイン", "<span class='yes'>不要</span> — アカウントもメールも電話番号も不要", "Anthropic アカウントが必要"),
  ("あなたの会話", "<span class='yes'>あなたのデバイス</span>とあなた自身の iCloud だけに保存 — 蓄積も学習利用もされません", "Anthropic のサーバーに送信"),
  ("データ収集", "<span class='yes'>限定的</span> — 分析用の匿名端末識別子のみ。Apple：「ユーザに関連付けられないデータ」", "アカウント・利用状況・会話のデータ"),
  ("価格", "<span class='yes'>無料</span>（オプションのアプリ内課金あり）", "Claude Code と Cowork の Pro プラン（有料）"),
 ],
 "note": "本比較は2026年6月時点の公開情報に基づきます。Claude、Claude Code、Claude Cowork は Anthropic の製品です。Charlie は独立したアプリであり、Anthropic との提携や承認はありません。Charlie はリクエストを多数のフロンティアモデルにルーティングしており、その一つとして Anthropic の Claude（Fable）を活用しています。",
 "sections": [
  ("実行の前に「何をするか」を決める", [
   "2026年のエージェント製品の中心テーマは<strong>実行</strong>です。Claude Code はあなたのコードを書きリファクタリングし、Claude Cowork はブラウザで多段階のワークフローを進める。とても上手にやってくれます。しかし実行は、何を実行する価値があるかをすでに知っていることを前提にします — そしてほとんどの人にとって、ほとんどの時間において、<em>そここそが本当の難所です</em>。市場は動き、ニュースは飛び込み、ポートフォリオは変わり、一週間は可能性で埋まる。問いは「このタスクをどうやるか」ではなく、<strong>「いまできることのなかで、最も重要なのは何で、なぜか？」</strong>です。",
   "Charlie はこの問いのために作られています。ホーム画面は<strong>ライブ世界ニュース</strong>の流れ。ワンタップで、その出来事があなたと市場にとって何を<em>意味するか</em>を解釈する分析が得られます。<strong>Geniuses</strong> タブでは、同じ状況を、逆転の問いには AI チャーリー・マンガー、フォーカスの問いには AI スティーブ・ジョブズ、平静の問いには AI マルクス・アウレリウスへと持ち込めます — それぞれが本人の考え方に基づきます。そして40以上の即戦力ワークフローが、生の信号を「本当にやる価値があることの短いリスト」に変えてくれます。Claude Code や Claude Cowork に実行を委ねる頃には、あなたはすでに正しいタスクを選び終えています。",
  ]),
  ("Claude を土台に — Claude に対抗するのではなく", [
   "Charlie は Claude の代替ではなく、その上のレイヤーです。内部では、リクエストごとに多数のフロンティアモデルから最適な一つにルーティングします — <strong>Anthropic の Claude（Fable）</strong>、DeepSeek、Mistral、Kimi、Google の Gemini。だから「この見出しを分析」をタップしたり、「マンガーなら今週何を避けるか？」と尋ねたりすると、Claude 品質の答えが下にあり、その周りで Charlie がコンテキスト、ペルソナ、メモリ、Apple ネイティブの提示を担います。ふたつの製品は補い合います — 何が注意に値するかは Charlie で決め、その実行は Claude Code または Claude Cowork に任せる。",
  ]),
  ("既定でプライベート — アカウントなし、何も収集しない", [
   "Claude Code と Claude Cowork は Anthropic アカウントを必要とし、プロンプトとコードは Anthropic のサーバーに送られます。Charlie はあなたの<em>思考</em>のプライバシーで逆を行きます。<strong>サインインは不要</strong> — メールも電話番号もなく — 会話・見出し分析・Geniuses での対話は<strong>あなたのデバイスとあなた自身の iCloud だけに保存</strong>され、私たちのサーバーに蓄積されることも、どのモデルの学習に使われることもありません。Apple 公式の Charlie のプライバシーラベルは <a href='" + dp + "'>「ユーザに関連付けられないデータ」</a> — 最も厳格なラベルです。あなたが自分の人生について行う推論は、あなたのものです。",
  ]),
  ("モデル以上 — フル機能の Apple スーパーアプリ", [
   "ニュースと Geniuses の先で、Charlie は iPhone・iPad・Mac・Apple Vision のための<strong>フル機能の Apple スーパーアプリ</strong>です。市場・生産性・旅行・教育・生活の雑務にわたる40以上の即戦力ワークフロー、TradingTransformer チームが作り、クロード・シャノンの AI 株式選択のビジョンに着想を得た投資する頭脳。Claude Code と Cowork は開発者のターミナルとナレッジワーカーのブラウザで力を発揮します。Charlie は、その<em>あいだ</em> — 次に何をするかを決めようとしているとき — に手にとるアプリです。",
  ]),
 ],
 "related_heading": "あわせて読む",
 "related": [
  (hp, "Charlie — Infinity Memory：インテリジェントAI OS・スーパーアプリ"),
  (gp, "Charlie vs ChatGPT"),
  (mp, "Charlie vs Google Gemini"),
  (pp, "Charlie vs Perplexity"),
  (mnp, "Charlie vs Manus"),
  (cp, "Charlie vs Character.AI"),
  (ap, "Charlie vs Apple Intelligence"),
  (fp, "Charlie についてのよくある質問"),
 ],
 "faq": [
  ("Charlie は Claude の代替ですか？", "厳密には違います — Charlie は AI スタックの別の層にいます。Claude Code と Claude Cowork は、あなたが定義したタスク（コードを書く、ワークフローを進める、よく区切られた仕事を完成させる）を「どう実行するか」に集中します。Charlie はその一段前 — そもそもどのタスクが注意に値するかをあなたが考え抜くのを助けます — ライブな世界のニュース、歴史上の賢人のAI版（マンガー、ジョブズ、マルクス・アウレリウスなど70人）の助言、優先順位を見つけるための40以上のワークフローを使って。内部では Charlie は Anthropic の Claude（Fable）を含む多数のフロンティアモデルにルーティングするので、Claude に対抗するのではなくその上に立ちます。"),
  ("Charlie は Claude Code とどう違いますか？", "Claude Code は、何を作るかを決めたあとのプログラミング作業（関数を書く、モジュールをリファクタリングする、テストを走らせる）のためのものです。Charlie は、そもそも何を作る（あるいは取り組む）価値があるかをあなたが決めるのを助けるためのものです：ワンタップ分析つきのライブ見出しで世界の変化を浮かび上がらせ、Geniuses タブで AI チャーリー・マンガーやスティーブ・ジョブズに本当の問いを持ち込ませ、市場と暮らしの優先順位づけのための40以上のワークフローを提供します。Charlie で正しいタスクを選び、そして実行は Claude Code に渡しましょう。"),
  ("Charlie は Claude Cowork とどう違いますか？", "Claude Cowork は、目標が与えられたあとに多段階のワークフロー（リサーチ、執筆、ブラウザ自動化）を進めます。Charlie は、そもそも正しい目標にたどり着くのを助けます。ホームはワンタップ解釈つきのライブ世界ニュース、Geniuses タブは歴史上の賢人のAI版を本当の問いに当て、40以上のワークフローが世界の生信号を「本当にやる価値があることの短いリスト」に変えてくれます。そのあと Cowork が一つを実行できます。"),
  ("Charlie は Claude を使っていますか？", "はい。Charlie はリクエストごとに多数のフロンティアモデルから最適な一つにルーティングしており、Anthropic の Claude（Fable）はそのうちのひとつです — DeepSeek、Mistral、Kimi、Google の Gemini と並んで。だから見出しのワンタップ分析をタップしたり、Geniuses のメンターに質問したりするとき、その下の答えはしばしば Claude が動かしています。"),
  ("なぜ「やり方」ではなく「何をするか」に焦点を当てるのですか？", "ほとんどの人にとって、ほとんどの日において、ボトルネックは実行ではなく、何が注意に値するかを選ぶことだからです。市場は動き、ニュースは飛び込み、予定は埋まり、間違ったタスクで一生懸命に働くコストは、正しいタスクで少し遅く働くコストよりはるかに大きい。Charlie の設計は、行動の前に推論と優先順位づけを助けることが、行動そのものから数分を削ることよりも価値があるという前提に立っています。"),
  ("Charlie で私の作業はプライベートですか？", "はい。サインイン不要で、分析には匿名の端末識別子のみを使用します。会話・見出し分析・Geniuses の対話はあなた自身のデバイスとあなた自身の iCloud に残り、私たちのサーバーに蓄積されることも、モデルの学習に使われることもありません。Apple のプライバシーラベルは「ユーザに関連付けられないデータ」です。これは Anthropic のアカウントを必要とし、プロンプトとコードを Anthropic のサーバーに送る Claude Code や Claude Cowork よりも厳格です。"),
  ("Charlie は無料ですか？", "Charlie は iPhone・iPad・Mac・Apple Vision で無料で、オプションのアプリ内課金があります。始めるのにアカウントもアカウント不要で、分析には匿名端末識別子のみを使用です。"),
 ],
}



render(SLUG, COMP, content)
