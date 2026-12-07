# -*- coding: utf-8 -*-
"""Dos articulos de Bible Videos (7 dic 2026), EN + ES + PT-BR.

1. Best Bible apps for beginners in 2026 (comparativa, nuestra a mitad de lista, con aviso).
2. Bible verses about hope (guia: 12 pasajes por situacion).

EN y ES se pintan aqui con render(); PT-BR sale del JSON de i18n/pt/ que escribe write_pt()
(build_i18n.py lo pinta con la misma plantilla y pone hreflang y selector de idioma en las tres).
Datos de las apps: fichas de la App Store de EE. UU. (API de lookup y pagina), 7 dic 2026.
Versiculos copiados literalmente de: web.json (WEB, EN), rv1909.json (Reina-Valera 1909, ES) y
bible.json de pt-BR (Biblia Livre, eBible.org, dominio publico), los de la app BibleVideo. Sin rayas largas.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
ISO = "2026-12-07"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

PAGES = {
    "beginners": {"en": "blog/best-bible-apps-for-beginners.html",
                  "es": "blog/es/mejores-apps-biblia-para-principiantes.html",
                  "pt": "blog/pt/melhores-apps-biblia-para-iniciantes.html"},
    "hope": {"en": "blog/bible-verses-about-hope.html",
             "es": "blog/es/versiculos-de-esperanza-biblia.html",
             "pt": "blog/pt/versiculos-de-esperanca-biblia.html"},
}
DATE = {"en": "7 December 2026", "es": "7 de diciembre de 2026", "pt": "7 de dezembro de 2026"}

BV = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906"


def a(u, t):
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (u, t)


# ---------------------------------------------------------------- datos de las apps
APPS = {
    "youversion": ("Bible (YouVersion)", "https://apps.apple.com/us/app/bible/id282935706", "282935706"),
    "dwell": ("Dwell: Audio Bible", "https://apps.apple.com/us/app/dwell-audio-bible/id1343917374", "1343917374"),
    "shorts": ("Bible Shorts: Watch & Study", "https://apps.apple.com/us/app/bible-shorts-watch-study/id6795921981", "6795921981"),
    "bv": ("Bible Videos: Audio & Prayer", BV, "6833978906"),
    "glorify": ("Glorify: Devotional & Prayer", "https://apps.apple.com/us/app/glorify-devotional-prayer/id1490587079", "1490587079"),
    "abide": ("Abide: Bible Prayer Meditation", "https://apps.apple.com/us/app/abide-bible-prayer-meditation/id726031617", "726031617"),
    "hallow": ("Hallow: Prayer & Meditation", "https://apps.apple.com/us/app/hallow-prayer-meditation/id1405323394", "1405323394"),
}
ORDER = ["youversion", "dwell", "shorts", "bv", "glorify", "abide", "hallow"]
RATING = {"youversion": "4.9 (13.9M)", "dwell": "4.9 (89,102)", "shorts": "4.7 (6,024)", "bv": None,
          "glorify": "4.9 (101,970)", "abide": "4.9 (122,249)", "hallow": "4.9 (390,870)"}

# ---------------------------------------------------------------- versiculos (literales)
VERSES = json.load(open(os.path.join(ROOT, "data", "verses_hope_dec07.json"), encoding="utf-8"))
GROUPS_HOPE = [
    ("anx", ["1PE5:7-7", "PHI4:6-7", "ISA41:10-10"]),
    ("grief", ["PSA34:18-18", "MAT5:4-4", "REV21:4-4"]),
    ("ill", ["PSA147:3-3", "ISA40:31-31", "PSA73:26-26"]),
    ("fut", ["JER29:11-11", "ROM15:13-13", "PRO3:5-6"]),
]
REF = {
    "en": {"1PE5:7-7": "1 Peter 5:7", "PHI4:6-7": "Philippians 4:6-7", "ISA41:10-10": "Isaiah 41:10", "PSA34:18-18": "Psalm 34:18",
           "MAT5:4-4": "Matthew 5:4", "REV21:4-4": "Revelation 21:4", "PSA147:3-3": "Psalm 147:3", "ISA40:31-31": "Isaiah 40:31",
           "PSA73:26-26": "Psalm 73:26", "JER29:11-11": "Jeremiah 29:11", "ROM15:13-13": "Romans 15:13", "PRO3:5-6": "Proverbs 3:5-6"},
    "es": {"1PE5:7-7": "1 Pedro 5:7", "PHI4:6-7": "Filipenses 4:6-7", "ISA41:10-10": "Isaías 41:10", "PSA34:18-18": "Salmo 34:18",
           "MAT5:4-4": "Mateo 5:4", "REV21:4-4": "Apocalipsis 21:4", "PSA147:3-3": "Salmo 147:3", "ISA40:31-31": "Isaías 40:31",
           "PSA73:26-26": "Salmo 73:26", "JER29:11-11": "Jeremías 29:11", "ROM15:13-13": "Romanos 15:13", "PRO3:5-6": "Proverbios 3:5-6"},
    "pt": {"1PE5:7-7": "1 Pedro 5:7", "PHI4:6-7": "Filipenses 4:6-7", "ISA41:10-10": "Isaías 41:10", "PSA34:18-18": "Salmo 34:18",
           "MAT5:4-4": "Mateus 5:4", "REV21:4-4": "Apocalipse 21:4", "PSA147:3-3": "Salmo 147:3", "ISA40:31-31": "Isaías 40:31",
           "PSA73:26-26": "Salmo 73:26", "JER29:11-11": "Jeremias 29:11", "ROM15:13-13": "Romanos 15:13", "PRO3:5-6": "Provérbios 3:5-6"},
}

# =============================================================== ARTICULO 1: apps para empezar
B = {}
B["en"] = dict(
    h1="Best Bible apps for beginners in 2026: how to start reading the Bible",
    desc="Seven Bible apps for people starting out, compared from their App Store pages on 7 December 2026: YouVersion, Dwell, Bible Shorts, Bible Videos, Glorify, Abide and Hallow, with prices, ratings and a simple first-month reading plan. We make Bible Videos.",
    stand="Seven apps for someone who has never read the Bible, or has tried and stopped, with a plan for the first month.",
    short=("<strong>Short answer: for a free app that gives you the text and a reading plan, start with the YouVersion Bible app. "
           "If you would rather listen, try Dwell. If short videos are what keeps you coming back, look at Bible Shorts or Bible Videos.</strong> "
           "No app does the reading for you, so the plan further down matters more than the app you pick."),
    disc=("Disclosure: we make Bible Videos, number 4 on this list, and it has no ratings yet. Everything below comes from each app's "
          "US App Store page, read on 7 December 2026. We did not test the apps; each entry says what its listing says. "
          "Prices are the ones the listing shows and change by country and plan."),
    th=("#", "App", "Best if you want", "Price (from its listing)", "US rating (count)"),
    best={"youversion": "A free Bible with reading plans in many languages",
          "dwell": "To listen to the whole Bible, in 14 translations",
          "shorts": "Short cinematic videos of Bible stories, plus the full Bible and AI chat",
          "bv": "A daily verse, reflection and prayer, plus videos and the Bible",
          "glorify": "A 10-minute daily devotional and prayer routine",
          "abide": "Guided Christian meditations and audio for each Bible book",
          "hallow": "A prayer app with Catholic readings, the Rosary and sleep stories"},
    price={"youversion": "Free; no in-app purchases listed",
           "dwell": "7-day free trial, then $9.99 a month or $59.99 a year (Solo)",
           "shorts": "Free to download; first week $0.29, then $9.99 a week",
           "bv": "Bible and daily prayer free; Premium first week $0.29, then $9.99 a week, or $29.99 a year",
           "glorify": "Free to download; in-app purchases list Plus at $9.99 a month and $69.99 a year, among other tiers",
           "abide": "Free to download; in-app purchases list several Premium and Member tiers (for example $9.99 and $29.99)",
           "hallow": "Free to download; in-app purchases list $9.99 a month and $69.99 a year"},
    sec={
        "youversion": ("1. YouVersion Bible app: the default starting point",
                       "Its listing says it is free, with 3,500+ Bible versions in 2,300+ languages, reading plans in 100+ languages, audio Bibles, "
                       "videos, offline downloads, and prayer cards you can keep private or share. You can read with friends and share notes. It is the most-rated app here "
                       "(about 13.9 million ratings, 4.9 stars on the US store). The catch for a beginner is choice: with thousands of plans and versions, "
                       "it helps to pick one plan and one version on day one and ignore the rest. Best for: anyone who wants the text itself, for free."),
        "dwell": ("2. Dwell: the Bible to listen to",
                  "An audio Bible app. Its listing describes 20+ voice recordings, 14 translations (including ESV, NIV, NLT and KJV), Read Along text that scrolls "
                  "with the narrator, 75+ listening plans, offline downloads, daily devotionals and prayers, and a sleep mode. It offers a 7-day free trial and then "
                  "subscriptions (Solo $9.99 a month or $59.99 a year; Duo and Family plans too). Best for: commutes, walks and anyone who finds long text hard to start. "
                  "Not for: someone who wants everything free."),
        "shorts": ("3. Bible Shorts: Watch &amp; Study: videos first",
                   "Its listing describes cinematic short videos of Bible stories, the complete Bible with guided reading plans, daily devotionals, guided prayer, "
                   "an AI Bible chat, streaks and widgets, in more than a dozen languages. Its subscription text reads: first week $0.29, then $9.99 a week. The listing itself warns "
                   "that AI answers may not always be complete or error-free. Best for: people who start more easily with a video than with a page. Rated 4.7 from about 6,000 ratings."),
        "bv": ("4. Bible Videos: Audio &amp; Prayer (ours)",
               "See the section &ldquo;About Bible Videos&rdquo; below for what it does and what it does not do. In short: one verse, a short reflection and a prayer each day, "
               "the whole World English Bible, short story videos and a home screen widget, in a young app with no ratings yet."),
        "glorify": ("5. Glorify: a 10-minute daily routine",
                    "Its listing describes a daily quiet time: a quote, a Bible passage, a devotional, then a Daily Walk with God meditation, designed to fit in about 10 minutes. "
                    "It also lists sleep and calming meditations, Christian courses and a community to share prayer requests. Rated 4.9 from about 102,000 ratings. "
                    "Best for: building a habit around devotionals and prayer. Less suited to: reading the Bible straight through, since the passages come inside the devotional."),
        "abide": ("6. Abide: meditation and audio",
                  "Its listing describes 2,000+ meditations, 365+ bedtime stories, 50+ Bible book audio guides and audio of all chapters of the NIV, organized by themes "
                  "such as anxiety, trust and healing, from two to fifteen minutes. Best for: a short calm session at night or when you are anxious. "
                  "Check the price in the app: its in-app purchase list shows many tiers."),
        "hallow": ("7. Hallow: prayer first, Catholic by origin",
                   "Its listing calls it a Christian prayer app with 10,000+ audio sessions: daily prayer with the readings, the Rosary, meditation, music and sleep stories. "
                   "It describes itself as the number 1 Catholic app. Best for: Catholics, and anyone who wants guided prayer more than Bible study. "
                   "It is not built around reading the Bible from Genesis to Revelation."),
    },
    about_h="About Bible Videos",
    about=("<p>We make Bible Videos, number 4 above. According to its App Store listing, it gives you each day a verse, a short reflection and a prayer, and when you finish you hold the screen to say Amen; "
           "the days you prayed show on a calendar. It has the whole World English Bible in the app with no connection needed, a verse widget for the Home Screen and Lock Screen, "
           "Siri and Control Center shortcuts, 8 guided Christian meditations, Bible chapters read aloud, and short cinematic videos of Bible stories: Moses and the Red Sea, Jonah, "
           "Daniel in the lions' den, the wedding at Cana, the Nativity, and David and Goliath. The app is available for " + a(BV, "iPhone") + " and Android and "
           "is in English on iPhone and in English and Spanish on Android (Spanish on iPhone is coming). Its page on this site is <a href=\"../apps/bible-videos.html\">here</a>.</p>"
           "<p>Prices: the Bible, the daily prayer and the widgets are free. Premium unlocks every video and every audio, including the spoken Daily Word; it costs $0.29 for the first week, then $9.99 a week, "
           "or $29.99 a year.</p>"
           "<p>What it does not do: it has only one Bible text (the World English Bible), no choice of translations, and its listing mentions no reading plans, community or quizzes. "
           "Its story library is young, with six stories named in the listing. It has no ratings on the US App Store yet. "
           "If you want a famous translation such as the NIV or ESV, use YouVersion or Dwell.</p>"),
    plan_h="A simple first-month plan (no app needed)",
    plan_intro="Most beginners stop because they start in Genesis with no plan. Try this instead. Ten minutes a day is enough.",
    plan=[("Week 1: the Gospel of Mark.", "It has 16 chapters. Read one a day, or a little more if you feel like it."),
          ("Weeks 2 and 3: the Gospel of John.", "It has 21 chapters, one a day. It is the other main account of the life of Jesus, with more of his own words."),
          ("Alongside, one Psalm a day.", "There are 150 Psalms, short prayers you can read in a minute or two. Start with Psalm 23 or Psalm 121, or use our <a href=\"bible-verses-about-hope.html\">list of Bible verses about hope</a>."),
          ("Week 4: Genesis.", "It has 50 chapters. Go slowly, a chapter a day, and read it as the first part of one long story.")],
    plan_tips=["Pick one app and one translation and stay with them for the month.",
               "Same time every day, tied to something you already do (coffee, the commute, bed).",
               "If you miss a day, read the next chapter. Do not go back to catch up.",
               "After each chapter, write one sentence: what stood out, or what you did not understand."],
    faq_h="Questions people ask",
    faq=[("How do I start reading the Bible for the first time?",
          "Start with the Gospel of Mark (16 chapters) or John (21 chapters), not Genesis, and read about one chapter a day. Add one Psalm a day if you want something short to pray. A free app such as YouVersion lets you follow a plan and read in a modern translation."),
         ("What is the best free Bible app for beginners?",
          "The YouVersion Bible app is free, with no in-app purchases listed on its US App Store page, thousands of reading plans and 3,500+ versions. Bible Videos also keeps its Bible text and daily prayer free, but with one translation only."),
         ("Which Bible app is best for listening?",
          "Dwell is built as an audio Bible, with 20+ voice recordings and 14 translations, after a 7-day free trial. Abide has audio of all chapters of the NIV and guided meditations."),
         ("Is there a Bible app with short videos?",
          "Yes. Bible Shorts: Watch & Study and Bible Videos: Audio & Prayer both show Bible stories as short cinematic videos. Bible Shorts has more content and ratings; Bible Videos is newer, with six stories and no ratings yet."),
         ("Do I need to pay to read the Bible on my phone?",
          "No. The text is free in YouVersion, and the World English Bible is free inside Bible Videos. Payment is for extras such as audio libraries, videos, courses and meditations.")],
    src_h="Sources",
    src_intro="App Store pages (US store) and the App Store lookup service, all read on 7 December 2026:",
    src_note="Prices and ratings change by country and plan, and are quoted only where the listing states them. Chapter counts are from the World English Bible. If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.",
    switch_name="English",
)

B["es"] = dict(
    h1="Mejores apps de la Biblia para principiantes en 2026: cómo empezar a leerla",
    desc="Siete apps de la Biblia para empezar, comparadas con sus fichas de la App Store el 7 de diciembre de 2026: YouVersion, Dwell, Bible Shorts, Bible Videos, Glorify, Abide y Hallow, con precios, valoraciones y un plan sencillo para el primer mes. Nosotros hacemos Bible Videos.",
    stand="Siete apps para quien nunca ha leído la Biblia, o lo intentó y lo dejó, y un plan para el primer mes.",
    short=("<strong>Respuesta corta: si quieres una app gratis con el texto y un plan de lectura, empieza con la app Bible de YouVersion. "
           "Si prefieres escuchar, prueba Dwell. Si lo que te mantiene es ver vídeos cortos, mira Bible Shorts o Bible Videos.</strong> "
           "Ninguna app lee por ti, así que el plan de más abajo importa más que la app que elijas."),
    disc=("Aviso: nosotros hacemos Bible Videos, la n.º 4 de esta lista, y todavía no tiene valoraciones. Todo lo de abajo sale de la ficha de cada app "
          "en la App Store de EE. UU., leída el 7 de diciembre de 2026. No hemos probado las apps; cada entrada dice lo que dice su ficha. "
          "Los precios son los que muestra la ficha y cambian según el país y el plan."),
    th=("N.º", "App", "Mejor si quieres", "Precio (según su ficha)", "Nota en EE. UU. (valoraciones)"),
    best={"youversion": "Una Biblia gratis con planes de lectura en muchos idiomas",
          "dwell": "Escuchar la Biblia entera, en 14 traducciones",
          "shorts": "Vídeos cortos de historias bíblicas, la Biblia completa y un chat con IA",
          "bv": "Un versículo, una reflexión y una oración al día, más vídeos y la Biblia",
          "glorify": "Una rutina diaria de 10 minutos de devocional y oración",
          "abide": "Meditaciones cristianas guiadas y audio de cada libro de la Biblia",
          "hallow": "Una app de oración con lecturas católicas, el Rosario y cuentos para dormir"},
    price={"youversion": "Gratis; sin compras dentro de la app en su ficha",
           "dwell": "7 días gratis y luego 9,99 $ al mes o 59,99 $ al año (Solo)",
           "shorts": "Gratis al descargar; primera semana 0,29 $ y luego 9,99 $ a la semana",
           "bv": "Biblia y oración diaria gratis; Premium: primera semana 0,29 $ y luego 9,99 $ a la semana, o 29,99 $ al año",
           "glorify": "Gratis al descargar; sus compras dentro de la app incluyen Plus a 9,99 $ al mes y 69,99 $ al año, entre otros niveles",
           "abide": "Gratis al descargar; sus compras dentro de la app listan varios niveles Premium y Member (por ejemplo 9,99 $ y 29,99 $)",
           "hallow": "Gratis al descargar; sus compras dentro de la app incluyen 9,99 $ al mes y 69,99 $ al año"},
    sec={
        "youversion": ("1. YouVersion (app Bible): el punto de partida habitual",
                       "Su ficha dice que es gratis, con más de 3.500 versiones de la Biblia en más de 2.300 idiomas, planes de lectura en más de 100 idiomas, Biblias en audio, "
                       "vídeos, descargas sin conexión y tarjetas de oración privadas o compartidas. Puedes leer con amigos y compartir notas. Es la más valorada de la lista "
                       "(unos 13,9 millones de valoraciones, 4,9 estrellas en la tienda de EE. UU.). Lo difícil para un principiante es elegir: con miles de planes y versiones, "
                       "conviene escoger un plan y una versión el primer día y olvidarse del resto. Para quién: quien quiera el texto en sí, gratis."),
        "dwell": ("2. Dwell: la Biblia para escuchar",
                  "Una app de Biblia en audio. Su ficha habla de más de 20 grabaciones de voz, 14 traducciones (entre ellas ESV, NIV, NLT y KJV), texto que sigue al narrador, "
                  "más de 75 planes de escucha, descargas sin conexión, devocionales y oraciones diarias y un modo para dormir. Ofrece 7 días de prueba y luego "
                  "suscripciones (Solo 9,99 $ al mes o 59,99 $ al año; también planes Duo y Family). Para quién: trayectos, paseos y quien se atasca con el texto largo. "
                  "No es para quien quiere todo gratis."),
        "shorts": ("3. Bible Shorts: Watch &amp; Study: primero el vídeo",
                   "Su ficha describe vídeos cinematográficos cortos de historias bíblicas, la Biblia completa con planes de lectura guiados, devocionales diarios, oración guiada, "
                   "un chat bíblico con IA, rachas y widgets, en más de una docena de idiomas. Su texto de suscripción dice: primera semana 0,29 $ y luego 9,99 $ a la semana. La propia ficha avisa "
                   "de que las respuestas de la IA pueden no ser completas ni estar libres de errores. Para quién: quien empieza más fácil con un vídeo que con una página. Nota 4,7 con unas 6.000 valoraciones."),
        "bv": ("4. Bible Videos: Audio &amp; Prayer (la nuestra)",
               "Mira la sección «Sobre Bible Videos» más abajo: qué hace y qué no hace. En resumen: un versículo, una reflexión corta y una oración cada día, "
               "la World English Bible entera, vídeos cortos de historias y un widget para la pantalla de inicio, en una app joven y sin valoraciones todavía."),
        "glorify": ("5. Glorify: una rutina diaria de 10 minutos",
                    "Su ficha describe un rato diario de quietud: una frase, un pasaje de la Biblia, un devocional y luego una meditación «Daily Walk with God», pensado para unos 10 minutos. "
                    "También lista meditaciones para dormir y calmarse, cursos cristianos y una comunidad para compartir peticiones de oración. Nota 4,9 con unas 102.000 valoraciones. "
                    "Para quién: crear el hábito del devocional y la oración. Menos útil para leer la Biblia de principio a fin, porque los pasajes vienen dentro del devocional."),
        "abide": ("6. Abide: meditación y audio",
                  "Su ficha habla de más de 2.000 meditaciones, más de 365 cuentos para dormir, más de 50 guías en audio de libros de la Biblia y audio de todos los capítulos de la NIV, "
                  "organizados por temas como ansiedad, confianza y sanación, de dos a quince minutos. Para quién: una sesión breve y tranquila por la noche o cuando estás ansioso. "
                  "Mira el precio dentro de la app: su lista de compras muestra muchos niveles."),
        "hallow": ("7. Hallow: primero la oración, de origen católico",
                   "Su ficha la define como app de oración cristiana con más de 10.000 sesiones en audio: oración diaria con las lecturas, el Rosario, meditación, música y cuentos para dormir. "
                   "Se presenta como la app católica n.º 1. Para quién: católicos y quien quiera oración guiada más que estudio bíblico. "
                   "No está pensada para leer la Biblia de Génesis a Apocalipsis."),
    },
    about_h="Sobre Bible Videos",
    about=("<p>Nosotros hacemos Bible Videos, la n.º 4 de arriba. Según su ficha de la App Store, cada día te da un versículo, una reflexión corta y una oración, y al terminar mantienes pulsada la pantalla para decir Amén; "
           "los días que has orado aparecen en un calendario. Lleva la World English Bible entera dentro de la app, sin conexión, un widget de versículo para la pantalla de inicio y la de bloqueo, "
           "atajos de Siri y del Centro de control, 8 meditaciones cristianas guiadas, capítulos de la Biblia leídos en voz alta y vídeos cinematográficos cortos de historias bíblicas: Moisés y el Mar Rojo, Jonás, "
           "Daniel en el foso de los leones, las bodas de Caná, la Natividad, y David y Goliat. La app está disponible para " + a(BV, "iPhone") + " y Android y "
           "está en inglés en iPhone y en inglés y español en Android (el español en iPhone llega pronto). Su página en esta web está <a href=\"../../apps/bible-videos.html\">aquí</a>.</p>"
           "<p>Precios: la Biblia, la oración diaria y los widgets son gratis. Premium desbloquea todos los vídeos y todos los audios, incluida la Daily Word hablada; cuesta 0,29 $ la primera semana y luego 9,99 $ a la semana, "
           "o 29,99 $ al año.</p>"
           "<p>Lo que no hace: tiene un solo texto bíblico (la World English Bible), no deja elegir traducción, y su ficha no menciona planes de lectura, comunidad ni cuestionarios. "
           "Su biblioteca de historias es joven, con seis historias en la ficha. No tiene valoraciones en la App Store de EE. UU. todavía. "
           "Si quieres una traducción conocida como la NIV o la ESV, usa YouVersion o Dwell.</p>"),
    plan_h="Un plan sencillo para el primer mes (no hace falta ninguna app)",
    plan_intro="Mucha gente lo deja porque empieza por Génesis sin plan. Prueba esto. Con diez minutos al día basta.",
    plan=[("Semana 1: el Evangelio de Marcos.", "Tiene 16 capítulos. Lee uno al día, o algo más si te apetece."),
          ("Semanas 2 y 3: el Evangelio de Juan.", "Tiene 21 capítulos, uno al día. Es el otro gran relato de la vida de Jesús, con más palabras suyas."),
          ("Además, un Salmo al día.", "Hay 150 Salmos, oraciones cortas que se leen en uno o dos minutos. Empieza por el Salmo 23 o el 121, o usa nuestra <a href=\"versiculos-de-esperanza-biblia.html\">lista de versículos de esperanza</a>."),
          ("Semana 4: Génesis.", "Tiene 50 capítulos. Ve despacio, un capítulo al día, y léelo como la primera parte de una historia larga.")],
    plan_tips=["Elige una app y una traducción y quédate con ellas todo el mes.",
               "A la misma hora cada día, unida a algo que ya haces (el café, el trayecto, la cama).",
               "Si te saltas un día, lee el capítulo siguiente. No vuelvas atrás a ponerte al día.",
               "Al acabar cada capítulo, escribe una frase: qué te llamó la atención o qué no entendiste."],
    faq_h="Preguntas frecuentes",
    faq=[("¿Cómo empiezo a leer la Biblia por primera vez?",
          "Empieza por el Evangelio de Marcos (16 capítulos) o el de Juan (21), no por Génesis, y lee más o menos un capítulo al día. Añade un Salmo al día si quieres algo corto para orar. Una app gratis como YouVersion te deja seguir un plan y leer en una traducción moderna."),
         ("¿Cuál es la mejor app de la Biblia gratis para principiantes?",
          "La app Bible de YouVersion es gratis, sin compras dentro de la app en su ficha de la App Store de EE. UU., con miles de planes de lectura y más de 3.500 versiones. Bible Videos también deja gratis su texto bíblico y la oración diaria, pero con una sola traducción."),
         ("¿Qué app de la Biblia es mejor para escuchar?",
          "Dwell está hecha como Biblia en audio, con más de 20 grabaciones de voz y 14 traducciones, tras 7 días de prueba. Abide tiene audio de todos los capítulos de la NIV y meditaciones guiadas."),
         ("¿Hay una app de la Biblia con vídeos cortos?",
          "Sí. Bible Shorts: Watch & Study y Bible Videos: Audio & Prayer muestran historias bíblicas en vídeos cinematográficos cortos. Bible Shorts tiene más contenido y valoraciones; Bible Videos es más nueva, con seis historias y sin valoraciones todavía."),
         ("¿Hay que pagar para leer la Biblia en el móvil?",
          "No. El texto es gratis en YouVersion, y la Biblia entera es gratis dentro de Bible Videos (en Android, también la Reina-Valera 1909 en español). Se paga por extras como bibliotecas de audio, vídeos, cursos y meditaciones.")],
    src_h="Fuentes",
    src_intro="Fichas de la App Store (tienda de EE. UU.) y su servicio de consulta, todo leído el 7 de diciembre de 2026:",
    src_note="Los precios y las valoraciones cambian según el país y el plan, y solo se citan cuando la ficha los dice. Los capítulos se cuentan en la World English Bible. Si algo está desactualizado, <a href=\"mailto:aisagalab@gmail.com\">avísanos</a> y lo corregimos.",
    switch_name="Español",
)

B["pt"] = dict(
    h1="Melhores apps de Bíblia para iniciantes em 2026: como começar a ler a Bíblia",
    desc="Sete apps de Bíblia para quem está começando, comparados com as páginas da App Store em 7 de dezembro de 2026: YouVersion, Dwell, Bible Shorts, Bible Videos, Glorify, Abide e Hallow, com preços, avaliações e um plano simples para o primeiro mês. Nós fazemos o Bible Videos.",
    stand="Sete apps para quem nunca leu a Bíblia, ou tentou e parou, e um plano para o primeiro mês.",
    short=("<strong>Resposta curta: se você quer um app grátis com o texto e um plano de leitura, comece pelo app Bible da YouVersion. "
           "Se prefere ouvir, experimente o Dwell. Se o que faz você voltar são vídeos curtos, veja o Bible Shorts ou o Bible Videos.</strong> "
           "Nenhum app lê por você, então o plano mais abaixo importa mais do que o app que você escolher."),
    disc=("Aviso: nós fazemos o Bible Videos, o n.º 4 desta lista, e ele ainda não tem avaliações. Tudo abaixo vem da página de cada app "
          "na App Store dos EUA, lida em 7 de dezembro de 2026. Não testamos os apps; cada item diz o que a página dele diz. "
          "Os preços são os que a página mostra e mudam conforme o país e o plano."),
    th=("N.º", "App", "Melhor se você quer", "Preço (segundo a página)", "Nota nos EUA (avaliações)"),
    best={"youversion": "Uma Bíblia grátis com planos de leitura em muitos idiomas",
          "dwell": "Ouvir a Bíblia inteira, em 14 traduções",
          "shorts": "Vídeos curtos de histórias bíblicas, a Bíblia completa e um chat com IA",
          "bv": "Um versículo, uma reflexão e uma oração por dia, mais vídeos e a Bíblia",
          "glorify": "Uma rotina diária de 10 minutos de devocional e oração",
          "abide": "Meditações cristãs guiadas e áudio de cada livro da Bíblia",
          "hallow": "Um app de oração com leituras católicas, o Rosário e histórias para dormir"},
    price={"youversion": "Grátis; sem compras no app na página",
           "dwell": "7 dias grátis e depois US$ 9,99 por mês ou US$ 59,99 por ano (Solo)",
           "shorts": "Grátis para baixar; primeira semana US$ 0,29 e depois US$ 9,99 por semana",
           "bv": "Bíblia e oração diária grátis; Premium: primeira semana US$ 0,29 e depois US$ 9,99 por semana, ou US$ 29,99 por ano",
           "glorify": "Grátis para baixar; as compras no app incluem Plus a US$ 9,99 por mês e US$ 69,99 por ano, entre outros níveis",
           "abide": "Grátis para baixar; as compras no app listam vários níveis Premium e Member (por exemplo US$ 9,99 e US$ 29,99)",
           "hallow": "Grátis para baixar; as compras no app incluem US$ 9,99 por mês e US$ 69,99 por ano"},
    sec={
        "youversion": ("1. YouVersion (app Bible): o ponto de partida comum",
                       "A página diz que é grátis, com mais de 3.500 versões da Bíblia em mais de 2.300 idiomas, planos de leitura em mais de 100 idiomas, Bíblias em áudio, "
                       "vídeos, downloads para usar sem conexão e cartões de oração privados ou compartilhados. Dá para ler com amigos e compartilhar anotações. É o mais avaliado da lista "
                       "(cerca de 13,9 milhões de avaliações, 4,9 estrelas na loja dos EUA). A dificuldade do iniciante é escolher: com milhares de planos e versões, "
                       "vale escolher um plano e uma versão no primeiro dia e esquecer o resto. Para quem: quem quer o texto em si, de graça."),
        "dwell": ("2. Dwell: a Bíblia para ouvir",
                  "Um app de Bíblia em áudio. A página fala de mais de 20 gravações de voz, 14 traduções (entre elas ESV, NIV, NLT e KJV), texto que acompanha o narrador, "
                  "mais de 75 planos de escuta, downloads para ouvir sem conexão, devocionais e orações diárias e um modo para dormir. Oferece 7 dias de teste e depois "
                  "assinaturas (Solo US$ 9,99 por mês ou US$ 59,99 por ano; também há planos Duo e Family). Para quem: trajetos, caminhadas e quem trava diante de texto longo. "
                  "Não é para quem quer tudo grátis."),
        "shorts": ("3. Bible Shorts: Watch &amp; Study: primeiro o vídeo",
                   "A página descreve vídeos cinematográficos curtos de histórias bíblicas, a Bíblia completa com planos de leitura guiados, devocionais diários, oração guiada, "
                   "um chat bíblico com IA, sequências e widgets, em mais de uma dúzia de idiomas. O texto da assinatura diz: primeira semana US$ 0,29 e depois US$ 9,99 por semana. A própria página avisa "
                   "que as respostas da IA podem não ser completas nem isentas de erros. Para quem: quem começa mais fácil com um vídeo do que com uma página. Nota 4,7 com cerca de 6.000 avaliações."),
        "bv": ("4. Bible Videos: Audio &amp; Prayer (o nosso)",
               "Veja a seção «Sobre o Bible Videos» mais abaixo: o que ele faz e o que não faz. Em resumo: um versículo, uma reflexão curta e uma oração por dia, "
               "a World English Bible inteira, vídeos curtos de histórias e um widget para a tela inicial, num app jovem e ainda sem avaliações."),
        "glorify": ("5. Glorify: uma rotina diária de 10 minutos",
                    "A página descreve um momento diário de quietude: uma frase, uma passagem da Bíblia, um devocional e depois uma meditação «Daily Walk with God», pensado para cerca de 10 minutos. "
                    "Também lista meditações para dormir e se acalmar, cursos cristãos e uma comunidade para compartilhar pedidos de oração. Nota 4,9 com cerca de 102.000 avaliações. "
                    "Para quem: criar o hábito do devocional e da oração. Menos indicado para ler a Bíblia do começo ao fim, porque as passagens vêm dentro do devocional."),
        "abide": ("6. Abide: meditação e áudio",
                  "A página fala de mais de 2.000 meditações, mais de 365 histórias para dormir, mais de 50 guias em áudio de livros da Bíblia e áudio de todos os capítulos da NIV, "
                  "organizados por temas como ansiedade, confiança e cura, de dois a quinze minutos. Para quem: uma sessão curta e calma à noite ou quando você está ansioso. "
                  "Confira o preço dentro do app: a lista de compras mostra muitos níveis."),
        "hallow": ("7. Hallow: primeiro a oração, de origem católica",
                   "A página o define como app de oração cristã com mais de 10.000 sessões em áudio: oração diária com as leituras, o Rosário, meditação, música e histórias para dormir. "
                   "Ele se apresenta como o app católico n.º 1. Para quem: católicos e quem quer oração guiada mais do que estudo bíblico. "
                   "Não foi feito para ler a Bíblia de Gênesis a Apocalipse."),
    },
    about_h="Sobre o Bible Videos",
    about=("<p>Nós fazemos o Bible Videos, o n.º 4 acima. Segundo a página dele na App Store, cada dia traz um versículo, uma reflexão curta e uma oração, e ao terminar você segura a tela para dizer Amém; "
           "os dias em que você orou aparecem num calendário. Ele tem a World English Bible inteira no app, sem precisar de conexão, um widget de versículo para a tela inicial e a de bloqueio, "
           "atalhos da Siri e da Central de Controle, 8 meditações cristãs guiadas, capítulos da Bíblia lidos em voz alta e vídeos cinematográficos curtos de histórias bíblicas: Moisés e o Mar Vermelho, Jonas, "
           "Daniel na cova dos leões, o casamento em Caná, o Natal e Davi e Golias. O app está disponível para " + a(BV, "iPhone") + " e Android e "
           "está em inglês no iPhone e em inglês e espanhol no Android; o português chega em breve. A página dele neste site fica <a href=\"../apps/bible-videos.html\">aqui</a>.</p>"
           "<p>Preços: a Bíblia, a oração diária e os widgets são grátis. O Premium libera todos os vídeos e todos os áudios, incluindo a Daily Word falada; custa US$ 0,29 na primeira semana e depois US$ 9,99 por semana, "
           "ou US$ 29,99 por ano.</p>"
           "<p>O que ele não faz: tem um só texto bíblico (a World English Bible), não deixa escolher a tradução, e a página dele não menciona planos de leitura, comunidade nem questionários. "
           "A biblioteca de histórias é jovem, com seis histórias na página. Ainda não tem avaliações na App Store dos EUA. "
           "Se você quer uma tradução conhecida como a NIV ou a ESV, use o YouVersion ou o Dwell.</p>"),
    plan_h="Um plano simples para o primeiro mês (não precisa de app)",
    plan_intro="Muita gente desiste porque começa por Gênesis sem plano. Experimente isto. Dez minutos por dia bastam.",
    plan=[("Semana 1: o Evangelho de Marcos.", "Tem 16 capítulos. Leia um por dia, ou um pouco mais se quiser."),
          ("Semanas 2 e 3: o Evangelho de João.", "Tem 21 capítulos, um por dia. É o outro grande relato da vida de Jesus, com mais palavras dele."),
          ("Junto, um Salmo por dia.", "Há 150 Salmos, orações curtas que se leem em um ou dois minutos. Comece pelo Salmo 23 ou pelo 121, ou use a nossa <a href=\"bible-verses-about-hope.html\">lista de versículos de esperança</a>."),
          ("Semana 4: Gênesis.", "Tem 50 capítulos. Vá devagar, um capítulo por dia, e leia como a primeira parte de uma história longa.")],
    plan_tips=["Escolha um app e uma tradução e fique com eles o mês todo.",
               "Sempre na mesma hora, ligada a algo que você já faz (o café, o trajeto, a cama).",
               "Se pular um dia, leia o capítulo seguinte. Não volte atrás para recuperar.",
               "Ao fim de cada capítulo, escreva uma frase: o que chamou a sua atenção ou o que você não entendeu."],
    faq_h="Perguntas frequentes",
    faq=[("Como começo a ler a Bíblia pela primeira vez?",
          "Comece pelo Evangelho de Marcos (16 capítulos) ou pelo de João (21), não por Gênesis, e leia cerca de um capítulo por dia. Some um Salmo por dia se quiser algo curto para orar. Um app grátis como o YouVersion deixa você seguir um plano e ler numa tradução moderna."),
         ("Qual é o melhor app de Bíblia grátis para iniciantes?",
          "O app Bible da YouVersion é grátis, sem compras no app na página da App Store dos EUA, com milhares de planos de leitura e mais de 3.500 versões. O Bible Videos também deixa grátis o texto bíblico e a oração diária, mas com uma só tradução."),
         ("Qual app de Bíblia é melhor para ouvir?",
          "O Dwell foi feito como Bíblia em áudio, com mais de 20 gravações de voz e 14 traduções, depois de 7 dias de teste. O Abide tem áudio de todos os capítulos da NIV e meditações guiadas."),
         ("Existe app de Bíblia com vídeos curtos?",
          "Sim. O Bible Shorts: Watch & Study e o Bible Videos: Audio & Prayer mostram histórias bíblicas em vídeos cinematográficos curtos. O Bible Shorts tem mais conteúdo e avaliações; o Bible Videos é mais novo, com seis histórias e sem avaliações ainda."),
         ("Preciso pagar para ler a Bíblia no celular?",
          "Não. O texto é grátis no YouVersion, e a Bíblia inteira é grátis dentro do Bible Videos (por enquanto em inglês; o português chega em breve). Paga-se por extras como bibliotecas de áudio, vídeos, cursos e meditações.")],
    src_h="Fontes",
    src_intro="Páginas da App Store (loja dos EUA) e o serviço de consulta dela, tudo lido em 7 de dezembro de 2026:",
    src_note="Preços e avaliações mudam conforme o país e o plano, e só são citados quando a página os informa. Os capítulos foram contados na World English Bible. Se algo estiver desatualizado, <a href=\"mailto:aisagalab@gmail.com\">avise-nos</a> e corrigimos a página.",
    switch_name="Português",
)

# =============================================================== ARTICULO 2: versiculos de esperanza
H = {}
H["en"] = dict(
    h1="Bible verses about hope: 12 passages for anxiety, grief, illness and an uncertain future",
    desc="Twelve Bible verses about hope for hard moments, grouped by what you are going through (anxiety, grief, illness, the future), in the World English Bible, with a line of context for each and how to keep one verse and one prayer a day.",
    stand="Twelve short passages, grouped by what you are facing, and a simple way to keep one with you each day.",
    short=("<strong>Short answer: if you can only read one passage today, read Philippians 4:6-7 for anxiety, Psalm 34:18 for grief, Isaiah 40:31 for exhaustion and illness, or Jeremiah 29:11 for the future.</strong> "
           "All twelve are below, each with a line about where it comes from."),
    note=("The English text is the World English Bible (WEB), which is in the public domain. In the Spanish and Portuguese versions of this page the text is Reina-Valera 1909 and Bíblia Livre, also public domain. "
          "We copied each verse from the text the Bible Videos app uses, not from memory."),
    groups={"anx": "When you are anxious", "grief": "When you are grieving", "ill": "When you are ill or worn out", "fut": "When the future feels uncertain"},
    ctx={"1PE5:7-7": "Peter wrote this letter to Christians who were suffering for their faith. The verse is an invitation to hand your worries over, not to pretend you have none.",
         "PHI4:6-7": "Paul wrote to the church in Philippi. The promise is peace that &ldquo;guards&rdquo; you, which you can ask for in prayer even while the worry is still there.",
         "ISA41:10-10": "God speaks to the people of Israel. Several promises in one verse: I am with you, I am your God, I will strengthen, help and uphold you.",
         "PSA34:18-18": "A psalm attributed to David. It says God is near to the broken-hearted, which is different from saying the pain goes away.",
         "MAT5:4-4": "From the Beatitudes in the Sermon on the Mount. Jesus names mourning as something that will be met with comfort.",
         "REV21:4-4": "From the vision of a new heaven and a new earth, the last pages of the Bible. It is a promise about the end of mourning, often read at funerals.",
         "PSA147:3-3": "A psalm of praise. Short enough to memorize, and worth repeating when the hurt is emotional as much as physical.",
         "ISA40:31-31": "Written for people in exile who felt too tired to go on. Waiting here means hoping, not only passing time.",
         "PSA73:26-26": "A psalm that admits the body and heart fail, then names where strength comes from. Honest about weakness.",
         "JER29:11-11": "This is from a letter to Israelites exiled in Babylon, so it first speaks to them. Many people still read it as a reminder that a bad season is not the whole story.",
         "ROM15:13-13": "Paul's blessing to the Christians in Rome. It is written as a prayer, so you can pray it for yourself or for someone else.",
         "PRO3:5-6": "Wisdom literature for decisions. Useful when you cannot see the next step and need to act anyway."},
    use_h="How to keep one verse and one prayer a day with the Bible Videos app",
    use=("<p>Hope tends to come from small repeated things. The app we make, " + a(BV, "Bible Videos: Audio &amp; Prayer") + " (iPhone and Android), is built around that. According to its App Store listing:</p>"
         "<ul>"
         "<li><strong>Daily prayer, free:</strong> each day a verse, a short reflection and a prayer. When you finish, you hold the screen to say Amen, and the days you prayed show on a calendar.</li>"
         "<li><strong>Daily Word:</strong> the same idea spoken aloud, a passage, a reflection and a prayer read to you each morning, with a notification when it is ready. This one is part of Premium.</li>"
         "<li><strong>The whole Bible, free:</strong> the World English Bible is inside the app with no connection needed, so every verse on this page is there. You can save verses and share them as images.</li>"
         "<li><strong>Widget:</strong> a verse on your Home Screen and Lock Screen, free.</li>"
         "<li><strong>Also in Premium:</strong> 8 guided Christian meditations, one for each feeling, Bible chapters read aloud, and short cinematic videos of Bible stories.</li>"
         "</ul>"
         "<p>The app is in English on iPhone and in English and Spanish on Android (Spanish on iPhone is coming). It is new and has no ratings yet, and it is not a substitute for a pastor, a counselor or a doctor. "
         "Prices: Premium is $0.29 for the first week, then $9.99 a week, or $29.99 a year. If you are just starting to read, see our <a href=\"best-bible-apps-for-beginners.html\">comparison of Bible apps for beginners</a>.</p>"),
    care_h="If you are not safe",
    care="<p>Verses are not treatment. If you are in danger or thinking of harming yourself, contact your local emergency number. In the United States you can call or text 988, the Suicide &amp; Crisis Lifeline.</p>",
    faq_h="Questions people ask",
    faq=[("What is a good Bible verse for hope?",
          "Romans 15:13 names hope directly: \"Now may the God of hope fill you with all joy and peace in believing, that you may abound in hope in the power of the Holy Spirit.\" (WEB). Jeremiah 29:11 and Isaiah 40:31 are the most quoted."),
         ("Which Bible verse is best for anxiety?",
          "Philippians 4:6-7 and 1 Peter 5:7 are the two most used. Philippians says to bring your requests to God in prayer with thanksgiving, and promises the peace of God will guard your heart and thoughts."),
         ("Which Bible verses help with grief?",
          "Psalm 34:18 (\"The LORD is near to those who have a broken heart\"), Matthew 5:4 (\"Blessed are those who mourn, for they shall be comforted\") and Revelation 21:4, which speaks of every tear being wiped away."),
         ("Which Bible translation is this page using?",
          "The World English Bible, a modern English translation in the public domain. The Spanish version of this page uses Reina-Valera 1909 and the Portuguese version uses Bíblia Livre, both public domain.")],
    src_h="Sources",
    src_intro="Bible text: World English Bible (public domain, eBible.org), copied from the text file used by the Bible Videos app. App facts: its US App Store page, read on 7 December 2026:",
    switch_name="English",
)

H["es"] = dict(
    h1="Versículos de esperanza de la Biblia: 12 pasajes para la ansiedad, el duelo, la enfermedad y el futuro",
    desc="Doce versículos de esperanza de la Biblia para momentos difíciles, agrupados según lo que estés viviendo (ansiedad, duelo, enfermedad, futuro), en la Reina-Valera 1909, con una línea de contexto de cada uno y cómo guardar un versículo y una oración al día.",
    stand="Doce pasajes cortos, agrupados por lo que estés viviendo, y una forma sencilla de llevar uno contigo cada día.",
    short=("<strong>Respuesta corta: si solo puedes leer un pasaje hoy, lee Filipenses 4:6-7 para la ansiedad, el Salmo 34:18 para el duelo, Isaías 40:31 para el cansancio y la enfermedad, o Jeremías 29:11 para el futuro.</strong> "
           "Los doce están abajo, cada uno con una línea sobre su origen."),
    note=("El texto de esta página es la Reina-Valera 1909, que es de dominio público. En la versión inglesa se usa la World English Bible y en la portuguesa la Bíblia Livre, también de dominio público. "
          "Copiamos cada versículo del texto que usa la app Bible Videos, no de memoria."),
    groups={"anx": "Cuando tienes ansiedad", "grief": "Cuando estás de duelo", "ill": "Cuando estás enfermo o agotado", "fut": "Cuando el futuro es incierto"},
    ctx={"1PE5:7-7": "Pedro escribió esta carta a cristianos que sufrían por su fe. El versículo invita a entregar las preocupaciones, no a fingir que no las tienes.",
         "PHI4:6-7": "Pablo escribió a la iglesia de Filipos. La promesa es una paz que «guarda» tu corazón y que puedes pedir en oración aunque la preocupación siga ahí.",
         "ISA41:10-10": "Dios habla al pueblo de Israel. Varias promesas en un versículo: estoy contigo, soy tu Dios, te esfuerzo, te ayudaré y te sustentaré.",
         "PSA34:18-18": "Un salmo atribuido a David. Dice que Dios está cerca de los quebrantados de corazón, que no es lo mismo que decir que el dolor se va.",
         "MAT5:4-4": "De las Bienaventuranzas del Sermón del Monte. Jesús dice que quienes lloran recibirán consuelo.",
         "REV21:4-4": "De la visión de un cielo nuevo y una tierra nueva, en las últimas páginas de la Biblia. Es una promesa sobre el fin del llanto y se lee a menudo en los funerales.",
         "PSA147:3-3": "Un salmo de alabanza. Es lo bastante corto para aprenderlo de memoria y sirve cuando la herida es tanto del ánimo como del cuerpo.",
         "ISA40:31-31": "Escrito para gente en el exilio que se sentía demasiado cansada para seguir. Esperar aquí es tener esperanza, no solo dejar pasar el tiempo.",
         "PSA73:26-26": "Un salmo que admite que el cuerpo y el corazón fallan y luego dice de dónde viene la fuerza. Es sincero con la debilidad.",
         "JER29:11-11": "Es de una carta a los israelitas exiliados en Babilonia, así que habla primero a ellos. Mucha gente lo sigue leyendo como recordatorio de que una mala época no es toda la historia.",
         "ROM15:13-13": "La bendición de Pablo a los cristianos de Roma. Está escrita como oración, así que puedes rezarla por ti o por otra persona.",
         "PRO3:5-6": "Literatura sapiencial para decidir. Sirve cuando no ves el siguiente paso y aun así tienes que actuar."},
    use_h="Cómo guardar un versículo y una oración al día con la app Bible Videos",
    use=("<p>La esperanza suele venir de cosas pequeñas que se repiten. La app que hacemos, " + a(BV, "Bible Videos: Audio &amp; Prayer") + " (iPhone y Android), está hecha para eso. Según su ficha de la App Store:</p>"
         "<ul>"
         "<li><strong>Oración diaria, gratis:</strong> cada día un versículo, una reflexión corta y una oración. Al terminar mantienes pulsada la pantalla para decir Amén, y los días que has orado aparecen en un calendario.</li>"
         "<li><strong>Daily Word:</strong> la misma idea en voz alta, un pasaje, una reflexión y una oración que te leen cada mañana, con un aviso cuando está lista. Forma parte de Premium.</li>"
         "<li><strong>La Biblia entera, gratis:</strong> la World English Bible está dentro de la app, sin conexión, así que todos los versículos de esta página están ahí. Puedes guardar versículos y compartirlos como imagen.</li>"
         "<li><strong>Widget:</strong> un versículo en la pantalla de inicio y en la de bloqueo, gratis.</li>"
         "<li><strong>También en Premium:</strong> 8 meditaciones cristianas guiadas, una para cada sentimiento, capítulos de la Biblia leídos en voz alta y vídeos cinematográficos cortos de historias bíblicas.</li>"
         "</ul>"
         "<p>La app está en inglés en iPhone y en inglés y español en Android (el español en iPhone llega pronto). Es nueva, todavía no tiene valoraciones y no sustituye a un pastor, a un psicólogo ni a un médico. "
         "Precios: Premium cuesta 0,29 $ la primera semana y luego 9,99 $ a la semana, o 29,99 $ al año. Si estás empezando a leer, mira nuestra <a href=\"mejores-apps-biblia-para-principiantes.html\">comparativa de apps de la Biblia para principiantes</a>.</p>"),
    care_h="Si no estás a salvo",
    care="<p>Los versículos no son un tratamiento. Si estás en peligro o piensas en hacerte daño, llama a tu número de emergencias. En España puedes llamar al 024, la línea de atención a la conducta suicida.</p>",
    faq_h="Preguntas frecuentes",
    faq=[("¿Cuál es un buen versículo de la Biblia sobre la esperanza?",
          "Romanos 15:13 nombra la esperanza directamente: «Y el Dios de esperanza os llene de todo gozo y paz creyendo, para que abundéis en esperanza por la virtud del Espíritu Santo.» (Reina-Valera 1909). Jeremías 29:11 e Isaías 40:31 son de los más citados."),
         ("¿Qué versículo de la Biblia es mejor para la ansiedad?",
          "Filipenses 4:6-7 y 1 Pedro 5:7 son los dos más usados. Filipenses dice que presentes tus peticiones a Dios en oración y con acción de gracias, y promete que la paz de Dios guardará tu corazón y tus pensamientos."),
         ("¿Qué versículos de la Biblia ayudan en el duelo?",
          "El Salmo 34:18 («Cercano está Jehová a los quebrantados de corazón»), Mateo 5:4 («Bienaventurados los que lloran: porque ellos recibirán consolación») y Apocalipsis 21:4, que habla de que Dios limpiará toda lágrima."),
         ("¿Qué traducción de la Biblia usa esta página?",
          "La Reina-Valera 1909, de dominio público. La versión inglesa de la página usa la World English Bible y la portuguesa la Bíblia Livre, también de dominio público.")],
    src_h="Fuentes",
    src_intro="Texto bíblico: Reina-Valera 1909 (dominio público, eBible.org), copiado del archivo de texto que usa la app Bible Videos. Datos de la app: su ficha de la App Store de EE. UU., leída el 7 de diciembre de 2026:",
    switch_name="Español",
)

H["pt"] = dict(
    h1="Versículos de esperança da Bíblia: 12 passagens para ansiedade, luto, doença e futuro",
    desc="Doze versículos de esperança da Bíblia para momentos difíceis, agrupados pelo que você está vivendo (ansiedade, luto, doença, futuro), na Bíblia Livre, com uma linha de contexto de cada um e como guardar um versículo e uma oração por dia.",
    stand="Doze passagens curtas, agrupadas pelo que você está enfrentando, e um jeito simples de levar uma com você a cada dia.",
    short=("<strong>Resposta curta: se só puder ler uma passagem hoje, leia Filipenses 4:6-7 para a ansiedade, o Salmo 34:18 para o luto, Isaías 40:31 para o cansaço e a doença, ou Jeremias 29:11 para o futuro.</strong> "
           "As doze estão abaixo, cada uma com uma linha sobre a sua origem."),
    note=("O texto desta página é a Bíblia Livre, que é de domínio público (eBible.org). Na versão inglesa se usa a World English Bible e na espanhola a Reina-Valera 1909, também de domínio público. "
          "Copiamos cada versículo do texto que o app Bible Videos usa, não de memória."),
    groups={"anx": "Quando você está ansioso", "grief": "Quando você está de luto", "ill": "Quando você está doente ou esgotado", "fut": "Quando o futuro é incerto"},
    ctx={"1PE5:7-7": "Pedro escreveu esta carta a cristãos que sofriam por causa da fé. O versículo convida a entregar as preocupações, não a fingir que você não as tem.",
         "PHI4:6-7": "Paulo escreveu à igreja de Filipos. A promessa é uma paz que «guarda» o seu coração e que você pode pedir em oração mesmo com a preocupação ainda presente.",
         "ISA41:10-10": "Deus fala ao povo de Israel. Várias promessas em um versículo: estou com você, sou o seu Deus, vou fortalecê-lo, ajudá-lo e sustentá-lo.",
         "PSA34:18-18": "Um salmo atribuído a Davi. Diz que Deus está perto dos que têm o coração quebrantado, o que não é o mesmo que dizer que a dor passa.",
         "MAT5:4-4": "Das Bem-aventuranças do Sermão do Monte. Jesus diz que os que choram serão consolados.",
         "REV21:4-4": "Da visão de um novo céu e uma nova terra, nas últimas páginas da Bíblia. É uma promessa sobre o fim do pranto, muitas vezes lida em funerais.",
         "PSA147:3-3": "Um salmo de louvor. É curto o bastante para decorar e serve quando a ferida é tanto emocional quanto física.",
         "ISA40:31-31": "Escrito para gente no exílio que se sentia cansada demais para seguir. Esperar aqui é ter esperança, não só deixar o tempo passar.",
         "PSA73:26-26": "Um salmo que admite que o corpo e o coração falham e depois diz de onde vem a força. É sincero sobre a fraqueza.",
         "JER29:11-11": "É de uma carta aos israelitas exilados na Babilônia, então fala primeiro a eles. Muita gente ainda lê como lembrete de que uma fase ruim não é a história toda.",
         "ROM15:13-13": "A bênção de Paulo aos cristãos de Roma. Está escrita como oração, então você pode fazê-la por si ou por outra pessoa.",
         "PRO3:5-6": "Literatura de sabedoria para decidir. Serve quando você não vê o próximo passo e mesmo assim precisa agir."},
    use_h="Como guardar um versículo e uma oração por dia com o app Bible Videos",
    use=("<p>A esperança costuma vir de coisas pequenas que se repetem. O app que fazemos, " + a(BV, "Bible Videos: Audio &amp; Prayer") + " (iPhone e Android), foi feito para isso. Segundo a página dele na App Store:</p>"
         "<ul>"
         "<li><strong>Oração diária, grátis:</strong> cada dia um versículo, uma reflexão curta e uma oração. Ao terminar, você segura a tela para dizer Amém, e os dias em que você orou aparecem num calendário.</li>"
         "<li><strong>Daily Word:</strong> a mesma ideia em voz alta, uma passagem, uma reflexão e uma oração lidas para você a cada manhã, com um aviso quando está pronta. Faz parte do Premium.</li>"
         "<li><strong>A Bíblia inteira, grátis:</strong> a World English Bible está dentro do app, sem precisar de conexão, então todos os versículos desta página estão lá. Você pode salvar versículos e compartilhá-los como imagem.</li>"
         "<li><strong>Widget:</strong> um versículo na tela inicial e na de bloqueio, grátis.</li>"
         "<li><strong>Também no Premium:</strong> 8 meditações cristãs guiadas, uma para cada sentimento, capítulos da Bíblia lidos em voz alta e vídeos cinematográficos curtos de histórias bíblicas.</li>"
         "</ul>"
         "<p>O app está em inglês no iPhone e em inglês e espanhol no Android; o português chega em breve. Ele é novo, ainda não tem avaliações e não substitui um pastor, um psicólogo nem um médico. "
         "Preços: o Premium custa US$ 0,29 na primeira semana e depois US$ 9,99 por semana, ou US$ 29,99 por ano. Se você está começando a ler, veja a nossa <a href=\"best-bible-apps-for-beginners.html\">comparação de apps de Bíblia para iniciantes</a>.</p>"),
    care_h="Se você não está seguro",
    care="<p>Versículos não são tratamento. Se você está em perigo ou pensando em se machucar, ligue para o seu número de emergência. No Brasil você pode ligar para o 188, o CVV.</p>",
    faq_h="Perguntas frequentes",
    faq=[("Qual é um bom versículo da Bíblia sobre esperança?",
          "Romanos 15:13 nomeia a esperança diretamente: «Ora, que o Deus da esperança os encha de toda alegria e paz ao crerem, para que vocês transbordem de esperança no poder do Espírito Santo.» (Bíblia Livre). Jeremias 29:11 e Isaías 40:31 estão entre os mais citados."),
         ("Qual versículo da Bíblia é melhor para a ansiedade?",
          "Filipenses 4:6-7 e 1 Pedro 5:7 são os dois mais usados. Filipenses diz para apresentar os seus pedidos a Deus em oração e com ações de graças, e promete que a paz de Deus guardará o seu coração e os seus pensamentos."),
         ("Quais versículos da Bíblia ajudam no luto?",
          "O Salmo 34:18 («O SENHOR está perto dos que têm o coração quebrantado»), Mateus 5:4 («Bem-aventurados os que choram, pois eles serão consolados») e Apocalipse 21:4, que fala de Deus enxugar toda lágrima."),
         ("Que tradução da Bíblia esta página usa?",
          "A Bíblia Livre, de domínio público. A versão inglesa da página usa a World English Bible e a espanhola a Reina-Valera 1909, também de domínio público.")],
    src_h="Fontes",
    src_intro="Texto bíblico: Bíblia Livre (domínio público, eBible.org), copiado do arquivo de texto que o app Bible Videos usa. Dados do app: a página dele na App Store dos EUA, lida em 7 de dezembro de 2026:",
    switch_name="Português",
)

VLANG = {"en": "en", "es": "es", "pt": "pt"}


# ---------------------------------------------------------------- piezas HTML
def meta(lang, switches):
    return ('<p class="article-meta">%s &middot; %s\n            <span class="lang-switch"> &middot; %s</span>\n        </p>'
            % (AUTHOR, DATE[lang], switches))


def head(c, lang, switches):
    return ('\n        <h1>%s</h1>\n        <p class="article-standfirst">%s</p>\n        %s\n' % (c["h1"], c["stand"], meta(lang, switches)))


def beginners_body(lang, switches, up):
    """up: prefijo de rutas relativas al ficheros de la pagina (EN '', ES '../'). Los hrefs del JSON de PT van como en EN."""
    c = B[lang]
    rows = ""
    for i, k in enumerate(ORDER, 1):
        name, url, _ = APPS[k]
        rating = RATING[k] or {"en": "none yet", "es": "ninguna todavía", "pt": "nenhuma ainda"}[lang]
        rows += "<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>\n" % (
            i, a(url, name.replace("&", "&amp;")), c["best"][k], c["price"][k], rating)
    secs = ""
    for k in ORDER:
        h, p = c["sec"][k]
        secs += "<h2>%s</h2>\n<p>%s</p>\n" % (h, p)
    plan = "".join("<li><strong>%s</strong> %s</li>\n" % x for x in c["plan"])
    tips = "".join("<li>%s</li>\n" % t for t in c["plan_tips"])
    faq = "".join("<h3>%s</h3>\n<p>%s</p>\n" % (q.replace("&", "&amp;"), r.replace("&", "&amp;")) for q, r in c["faq"])
    about = c["about"].replace('href="../apps/', 'href="%sapps/' % ("../" + up))
    src = "".join("<li>%s</li>\n" % a(APPS[k][1], APPS[k][0].replace("&", "&amp;")) for k in ORDER)
    nt = {"en": "Where each section starts", "es": "", "pt": ""}
    return (head(c, lang, switches) +
            '        <div class="article-body">\n<p>%s</p>\n<p>%s</p>\n'
            '<div class="table-scroll"><table>\n<thead><tr>%s</tr></thead>\n<tbody>\n%s</tbody>\n</table></div>\n'
            '%s<h2>%s</h2>\n<p>%s</p>\n<ol>\n%s</ol>\n<p>%s</p>\n<ul>\n%s</ul>\n'
            '<h2>%s</h2>\n%s<h2>%s</h2>\n%s</div>\n'
            '        <div class="article-body article-sources">\n<h2>%s</h2>\n<p>%s</p>\n<ul>\n%s</ul>\n<p>%s</p>\n</div>'
            % (c["short"], c["disc"], "".join("<th>%s</th>" % h for h in c["th"]), rows,
               secs, c["plan_h"], c["plan_intro"], plan, {"en": "Four habits that help:", "es": "Cuatro hábitos que ayudan:", "pt": "Quatro hábitos que ajudam:"}[lang], tips,
               c["about_h"], about, c["faq_h"], faq, c["src_h"], c["src_intro"], src, c["src_note"]))


def hope_body(lang, switches, up):
    c = H[lang]
    refs = REF[lang]
    blocks = ""
    n = 0
    for g, ids in GROUPS_HOPE:
        blocks += "<h2>%s</h2>\n" % c["groups"][g]
        for vid in ids:
            n += 1
            text = VERSES[vid][lang].replace("&", "&amp;")
            blocks += ('<h3>%s</h3>\n<blockquote><p>%s</p></blockquote>\n<p>%s</p>\n' % (refs[vid], text, c["ctx"][vid]))
    faq = "".join("<h3>%s</h3>\n<p>%s</p>\n" % (q.replace("&", "&amp;"), r.replace("&", "&amp;")) for q, r in c["faq"])
    use = c["use"].replace('href="best-bible', 'href="best-bible')
    return (head(c, lang, switches) +
            '        <div class="article-body">\n<p>%s</p>\n<p class="article-note">%s</p>\n%s<h2>%s</h2>\n%s<h2>%s</h2>\n%s<h2>%s</h2>\n%s</div>\n'
            '        <div class="article-body article-sources">\n<h2>%s</h2>\n<p>%s</p>\n<ul>\n<li>%s</li>\n</ul>\n</div>'
            % (c["short"], c["note"], blocks, c["use_h"], use, c["care_h"], c["care"], c["faq_h"], faq,
               c["src_h"], c["src_intro"], a(BV, "Bible Videos: Audio &amp; Prayer")))


# ---------------------------------------------------------------- JSON-LD
def _author():
    return {"@type": "Person", "name": "Maruta G", "url": "https://www.linkedin.com/in/maruta/",
            "sameAs": ["https://www.linkedin.com/in/maruta/", "https://github.com/Saga-Labs", "https://x.com/SagaAILab"],
            "affiliation": {"@type": "Organization", "name": "Saga Labs", "url": "https://aisagalab.com/"}}


def jsonld(kind, lang):
    c = (B if kind == "beginners" else H)[lang]
    path = PAGES[kind][lang]
    art = {"@type": "BlogPosting", "headline": c["h1"], "description": c["desc"], "inLanguage": lang,
           "articleSection": "Bible", "datePublished": ISO, "dateModified": ISO,
           "mainEntityOfPage": {"@type": "WebPage", "@id": "%s/%s" % (SITE, path)},
           "author": _author(),
           "publisher": {"@type": "Organization", "name": "Saga Labs", "url": "https://aisagalab.com/",
                         "sameAs": ["https://aisagalab.com/", "https://x.com/SagaAILab", "https://github.com/Saga-Labs"]}}
    graph = [art]
    if kind == "beginners":
        items = []
        for i, k in enumerate(ORDER, 1):
            items.append({"@type": "ListItem", "position": i, "item": {"@type": "MobileApplication", "name": APPS[k][0],
                                                                      "operatingSystem": "iOS, Android" if k == "bv" else "iOS", "url": APPS[k][1]}})
        graph.append({"@type": "ItemList", "itemListOrder": "https://schema.org/ItemListOrderAscending",
                      "numberOfItems": len(ORDER), "itemListElement": items})
    graph.append({"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", r)}}
        for q, r in c["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def _switch_html(kind, lang, other_langs):
    out = []
    here = PAGES[kind][lang]
    import posixpath
    for ol in other_langs:
        rel = posixpath.relpath(PAGES[kind][ol], posixpath.dirname(here))
        code = {"en": "en", "es": "es", "pt": "pt-BR"}[ol]
        nm = {"en": "English", "es": "Espa&ntilde;ol", "pt": "Portugu&ecirc;s"}[ol]
        out.append('<a href="%s" hreflang="%s">%s</a>' % (rel, code, nm))
    return " &middot; ".join(out)


def _alts(kind):
    lines = []
    for lang, code in (("en", "en"), ("es", "es"), ("pt", "pt-BR")):
        lines.append('    <link rel="alternate" hreflang="%s" href="%s/%s">' % (code, SITE, PAGES[kind][lang]))
    lines.append('    <link rel="alternate" hreflang="x-default" href="%s/%s">' % (SITE, PAGES[kind]["en"]))
    return "\n".join(lines)


def write_pt():
    """Escribe i18n/pt/<slug-en>.json; build_i18n.py los pinta."""
    for kind, body in (("beginners", beginners_body), ("hope", hope_body)):
        c = (B if kind == "beginners" else H)["pt"]
        t = {"path": PAGES[kind]["pt"], "h1": c["h1"], "desc": c["desc"], "section": "Bíblia",
             "main": "\n" + body("pt", "<!--sw-->", "").replace("<!--sw-->", ""),
             "faq": [[q, re.sub(r"<[^>]+>", "", r)] for q, r in c["faq"]]}
        fn = os.path.join(ROOT, "i18n", "pt", os.path.basename(PAGES[kind]["en"])[:-5] + ".json")
        os.makedirs(os.path.dirname(fn), exist_ok=True)
        json.dump(t, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


def build(render):
    out = []
    write_pt()
    for kind, body in (("beginners", beginners_body), ("hope", hope_body)):
        for lang in ("en", "es"):
            c = (B if kind == "beginners" else H)[lang]
            sw = _switch_html(kind, lang, [l for l in ("en", "es", "pt") if l != lang])
            html_body = body(lang, sw, "" if lang == "en" else "../")
            out.append(render(path=PAGES[kind][lang], lang=lang, title=c["h1"] + " | Saga Labs", desc=c["desc"],
                              og_title=c["h1"], body=html_body, jsonld=jsonld(kind, lang), alternates=_alts(kind)))
    return out
