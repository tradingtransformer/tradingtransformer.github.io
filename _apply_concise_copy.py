# -*- coding: utf-8 -*-
"""Shorten homepage copy (all locales): hero, Meet Charlie, Infinity Memory,
what-vs-how, What the N stands for, Ask the wisest people, And it does much more.

Each locale keeps its own <p> opening tags (styles differ slightly per locale);
only the inner text changes, and surplus paragraphs are dropped.
Idempotent: re-running writes the same text.
"""
import re

S = '<strong style="color: var(--text);">'
E = "</strong>"
IM = '<a href="#orchestrator" style="color: var(--accent); text-decoration: none;">Infinity Memory</a>'

COPY = {
"": dict(
    hero=f"Chat with AI versions of Munger, Buffett, Jobs, Einstein, Marcus Aurelius and 65 more great minds, by text, voice or photo. {S}No sign-in.{E} Your chats stay on your device and in your iCloud, and Charlie never forgets them.",
    pet_intro=f"Not a chat window you forget. A {S}personal AI pet{E} you raise just by using him.",
    pet_close=f"He grows with you {S}forever{E}. With {IM} he never forgets, and he lives on your device. No sign-in needed.",
    orc=f"The {S}Infinity Memory Siri should have been{E}. Charlie keeps your context and conversations, so you pick up where you left off.",
    orc_cap="Human&nbsp;+&nbsp;Charlie at the center, across iPhone, iPad, Mac, Apple Watch and Apple Vision Pro.",
    wvh1=f"Most AI does the task after you've decided what you want. Charlie helps you decide {S}what's worth doing{E} first.",
    wvh2=f"{S}Live headlines with one-tap analysis · Advice from 70 great minds · 40+ workflows for markets, work and life{E}",
    ns1=f"Our logo reads {S}Charlie N inf M{E}. {S}inf M{E} is Infinity Memory. {S}N{E} is NoArk.",
    ns2=f"Noah built his Ark for {S}120 years{E} while his neighbors laughed, because he saw a flood coming. We're building ours for the agentic-AI era. Read it as {S}&ldquo;no ark&rdquo;{E} too: no one will hand you one, so Charlie helps you become your own.",
    wise="Bring the question you're wrestling with to AI versions of the people who thought hardest about it.",
    more=f"Live headlines with one-tap analysis, plus {S}40+ workflows{E} for markets, travel, languages and life. Use text, voice, photos or files.",
),
"es": dict(
    hero=f"Habla con versiones de IA de Munger, Buffett, Jobs, Einstein, Marco Aurelio y otras 65 grandes mentes, por texto, voz o foto. {S}Sin registro.{E} Tus chats se quedan en tu dispositivo y en tu iCloud, y Charlie nunca los olvida.",
    pet_intro=f"No es una ventana de chat que olvidas. Es una {S}mascota de IA personal{E} que crías con solo usarla.",
    pet_close=f"Crece contigo {S}para siempre{E}. Con {IM} nunca olvida, y vive en tu dispositivo. Sin registro.",
    orc=f"La {S}Infinity Memory que Siri debió ser{E}. Charlie guarda tu contexto y tus conversaciones, para que retomes donde lo dejaste.",
    orc_cap="Tú&nbsp;+&nbsp;Charlie en el centro, en iPhone, iPad, Mac, Apple Watch y Apple Vision Pro.",
    wvh1=f"La mayoría de las IA hacen la tarea cuando ya decidiste qué quieres. Charlie te ayuda a decidir primero {S}qué vale la pena hacer{E}.",
    wvh2=f"{S}Titulares en vivo con análisis en un toque · Consejos de 70 grandes mentes · Más de 40 flujos para mercados, trabajo y vida{E}",
    ns1=f"Nuestro logo dice {S}Charlie N inf M{E}. {S}inf M{E} es Infinity Memory. {S}N{E} es NoArk.",
    ns2=f"Noé construyó su Arca durante {S}120 años{E} mientras sus vecinos se reían, porque veía venir el diluvio. Nosotros construimos la nuestra para la era de la IA agéntica. Y léelo también como {S}&laquo;no ark&raquo;{E} (sin arca): nadie te dará una, así que Charlie te ayuda a ser la tuya.",
    wise="Lleva la pregunta que te inquieta a versiones de IA de quienes más pensaron en ella.",
    more=f"Titulares en vivo con análisis en un toque y {S}más de 40 flujos{E} para mercados, viajes, idiomas y vida. Con texto, voz, fotos o archivos.",
),
"fr": dict(
    hero=f"Discutez avec des versions IA de Munger, Buffett, Jobs, Einstein, Marc Aurèle et 65 autres grands esprits, par texte, voix ou photo. {S}Sans inscription.{E} Vos conversations restent sur votre appareil et dans votre iCloud, et Charlie ne les oublie jamais.",
    pet_intro=f"Pas une fenêtre de chat qu'on oublie. Un {S}animal de compagnie IA{E} que vous élevez simplement en l'utilisant.",
    pet_close=f"Il grandit avec vous {S}pour toujours{E}. Grâce à {IM}, il n'oublie rien, et il vit sur votre appareil. Sans inscription.",
    orc=f"L'{S}Infinity Memory que Siri aurait dû être{E}. Charlie garde votre contexte et vos conversations&nbsp;: vous reprenez là où vous vous étiez arrêté.",
    orc_cap="Vous&nbsp;+&nbsp;Charlie au centre, sur iPhone, iPad, Mac, Apple Watch et Apple Vision Pro.",
    wvh1=f"La plupart des IA exécutent la tâche une fois que vous savez ce que vous voulez. Charlie vous aide d'abord à décider {S}ce qui vaut la peine d'être fait{E}.",
    wvh2=f"{S}L'actualité en direct analysée en un geste · Les conseils de 70 grands esprits · Plus de 40 workflows pour les marchés, le travail et la vie{E}",
    ns1=f"Notre logo se lit {S}Charlie N inf M{E}. {S}inf M{E}, c'est Infinity Memory. {S}N{E}, c'est NoArk.",
    ns2=f"Noé a construit son arche pendant {S}120 ans{E} sous les moqueries de ses voisins, parce qu'il voyait venir le déluge. Nous construisons la nôtre pour l'ère de l'IA agentique. Lisez-le aussi comme {S}«&nbsp;no ark&nbsp;»{E} (pas d'arche)&nbsp;: personne ne vous en donnera une, alors Charlie vous aide à devenir la vôtre.",
    wise="Posez la question qui vous travaille aux versions IA de ceux qui y ont le plus réfléchi.",
    more=f"L'actualité en direct analysée en un geste, et {S}plus de 40 workflows{E} pour les marchés, les voyages, les langues et la vie. Par texte, voix, photos ou fichiers.",
),
"ja": dict(
    hero=f"マンガー、バフェット、ジョブズ、アインシュタイン、マルクス・アウレリウスなど70人の賢人の AI と、テキスト・音声・写真で話せます。{S}サインイン不要。{E}会話はあなたの端末と iCloud に保存され、Charlie は決して忘れません。",
    pet_intro=f"開いて忘れるチャット画面ではありません。使うだけで育つ、{S}あなただけの AI ペット{E}です。",
    pet_close=f"Charlie はあなたと{S}ずっと{E}一緒に成長します。{IM} で何も忘れず、あなたの端末の中で暮らします。サインイン不要です。",
    orc=f"{S}Siri がなるべきだった Infinity Memory{E}。Charlie は文脈と会話を覚えているので、いつでも続きから始められます。",
    orc_cap="あなた&nbsp;+&nbsp;Charlie を中心に、iPhone・iPad・Mac・Apple Watch・Apple Vision Pro をつなぎます。",
    wvh1=f"ほとんどの AI は、やりたいことが決まってから作業をこなします。Charlie はその前に、{S}何をする価値があるか{E}を一緒に決めます。",
    wvh2=f"{S}ワンタップ分析付きのライブニュース · 70人の賢人からの助言 · 市場・仕事・生活のための40以上のワークフロー{E}",
    ns1=f"ロゴは {S}Charlie N inf M{E}。{S}inf M{E} は Infinity Memory、{S}N{E} は NoArk の頭文字です。",
    ns2=f"ノアは周りに笑われながらも、洪水が来ると信じて{S}120年{E}かけて箱舟を造りました。私たちはエージェント型 AI の時代に向けて、自分たちの箱舟を造っています。そして{S}「no ark（箱舟はない）」{E}とも読めます。誰も箱舟をくれないから、Charlie はあなた自身が箱舟になる手助けをします。",
    wise="いま悩んでいる問いを、それを最も深く考え抜いた人たちの AI に投げかけてみましょう。",
    more=f"ワンタップ分析付きのライブニュースに加え、市場・旅行・語学・生活のための{S}40以上のワークフロー{E}。テキスト・音声・写真・ファイルで使えます。",
),
}

P_RE = re.compile(r'(<p\b[^>]*>)(.*?)(</p>)', re.S)

def section(h, opener):
    m = re.search(re.escape(opener) + r'.*?</section>', h, re.S)
    assert m, opener
    return m

def edit_section(h, opener, fn):
    m = section(h, opener)
    return h[:m.start()] + fn(m.group(0)) + h[m.end():]

def big_paras(sec):
    """Body paragraphs after the <h2>: secondary text, not the 1em card text."""
    start = sec.index("</h2>")
    return [m for m in P_RE.finditer(sec) if m.start() > start
            and "--text-secondary" in m.group(1) and "font-size: 1em" not in m.group(1)]

def rebuild(sec, paras, new_parts):
    """Replace the span covering `paras` with new_parts [(open_tag, inner)]."""
    a, b = paras[0].start(), paras[-1].end()
    indent = re.search(r'[ \t]*$', sec[:a]).group(0)
    body = ("\n" + indent).join(f"{o}{t}</p>" for o, t in new_parts)
    return sec[:a] + body + sec[b:]

def apply(pre, h):
    c = COPY[pre]

    def hero(sec):
        return re.sub(r'(<p class="hero-desc">).*?(</p>)', lambda m: m.group(1) + c["hero"] + m.group(2), sec, count=1, flags=re.S)

    def pet(sec):
        ps = big_paras(sec)
        assert len(ps) == 2, (pre, "pet", len(ps))
        # replace closing first so offsets of the intro stay valid
        sec = sec[:ps[1].start()] + ps[1].group(1) + c["pet_close"] + "</p>" + sec[ps[1].end():]
        return sec[:ps[0].start()] + ps[0].group(1) + c["pet_intro"] + "</p>" + sec[ps[0].end():]

    def orc(sec):
        ps = big_paras(sec)
        assert len(ps) == 1, (pre, "orc", len(ps))
        sec = sec[:ps[0].start()] + ps[0].group(1) + c["orc"] + "</p>" + sec[ps[0].end():]
        return re.sub(r'(<figcaption[^>]*>).*?(</figcaption>)', lambda m: m.group(1) + c["orc_cap"] + m.group(2), sec, count=1, flags=re.S)

    def wvh(sec):
        ps = big_paras(sec)
        assert len(ps) in (2, 3), (pre, "wvh", len(ps))
        return rebuild(sec, ps, [(ps[0].group(1), c["wvh1"]), (ps[-1].group(1), c["wvh2"])])

    def ns(sec):
        ps = big_paras(sec)
        assert len(ps) in (2, 4), (pre, "ns", len(ps))
        return rebuild(sec, ps, [(ps[0].group(1), c["ns1"]), (ps[-1].group(1), c["ns2"])])

    def wise(sec):
        start = sec.index("</h2>")
        m = next(m for m in P_RE.finditer(sec) if m.start() > start)
        return sec[:m.start()] + m.group(1) + c["wise"] + m.group(3) + sec[m.end():]

    def more(sec):
        m = next(m for m in P_RE.finditer(sec) if "margin: 0 auto 44px" in m.group(1))
        return sec[:m.start()] + m.group(1) + c["more"] + m.group(3) + sec[m.end():]

    for opener, fn in [('<section class="hero">', hero), ('<section id="ai-pet"', pet),
                       ('<section id="orchestrator"', orc), ('<section id="what-vs-how"', wvh),
                       ('<section id="name-story"', ns), ('<section id="wisest-minds"', wise),
                       ('<section id="learn-more"', more)]:
        h = edit_section(h, opener, fn)
    return h

changed = 0
for pre in COPY:
    p = (pre + "/" if pre else "") + "index.html"
    old = open(p, encoding="utf-8").read()
    new = apply(pre, old)
    if new != old:
        open(p, "w", encoding="utf-8").write(new)
        changed += 1
print(f"files changed: {changed}")
