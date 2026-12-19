# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best breathing exercise apps for iPhone (2026)» (19 dic 2026), solo EN.

Termino: «breathing exercises» (sugerencias de busqueda de la App Store, EE. UU., 19 dic 2026: «breathing app», «breathing exercises», «breathing timer»).
App nuestra: White Noise Sleep Sounds: Drop (id 1462269642). Misma estructura que posts_dec18.py, sin columna de valoraciones.
Datos de la competencia: servicio lookup de iTunes, leidos el 19 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup), tambien en JSON-LD.
"""
import html
import json
import re

ISO = "2026-12-19"
DATE = "19 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

DROP_URL = "https://apps.apple.com/us/app/white-noise-sleep-sounds-drop/id1462269642?pt=118348020&ct=aisagalab-breathing-apps"
DROP_PAGE = '<a href="../drop.html">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "ib": app("iBreathe - Relax and Breathe", "1296605806", "ibreathe-relax-and-breathe"),
    "bz": app("Breathing Zone: Breathwork", "369838631", "breathing-zone-breathwork"),
    "drop": ("White Noise Sleep Sounds: Drop", DROP_URL),
    "whm": app("Wim Hof Method: Breathwork", "890471578", "wim-hof-method-breathwork"),
    "bp": app("Breathing Exercises: Breathe+", "1106998959", "breathing-exercises-breathe"),
}
# Rivales: el nombre enlaza a su web oficial (sellerUrl del lookup de iTunes).
OFFICIAL = {
    "ib": "https://www.jadelizardsoftware.com/ibreathe",
    "bz": "http://breathing.zone",
    "whm": "https://www.wimhofmethod.com/wim-hof-method-mobile-app",
    "bp": "http://dynamicappdesign.com/",
}

SRC_INTRO = "Each app's official site, and its listing on the US App Store and the App Store lookup service, read on 19 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-breathing-exercise-apps-iphone",
    h1="Best Breathing Exercise Apps for iPhone (2026)",
    section="Wellness",
    desc="Five breathing exercise apps for iPhone compared from their US App Store pages on 19 December 2026: iBreathe, Breathing Zone, Drop, Wim Hof Method and Breathe+, with what each says about patterns, Apple Watch, reminders and extras.",
    stand="Five iPhone apps that guide your breathing, compared from their App Store listings: patterns, session length, Apple Watch and what else each one adds.",
    short=("<strong>Short answer: iBreathe is the pick for a plain breathing app with custom exercises, reminders and an Apple Watch app, Breathing Zone for named patterns such as box breathing and 4-7-8, "
           "and Breathe+ for a full-screen visual with inhale, hold and exhale lengths you set yourself. "
           "Wim Hof Method adds cold exposure and guided sessions in Wim Hof's voice, and Drop pairs short guided breathing with nature sounds and a garden that grows as you practise.</strong>"),
    note=("Checked on 19 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score, and it is not ordered by rating."),
    order=["ib", "bz", "drop", "whm", "bp"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "ib": ("Custom breathing exercises, reminders through the day and an Apple Watch app", "Free to download; no plan price in the listing text", "28 Nov 2026"),
        "bz": ("Named patterns (box breathing, 4-7-8, coherent breathing) with voice, sound or Apple Watch haptics", "Free to download; no plan price in the listing text", "30 Nov 2026"),
        "drop": ("Guided breathing of 2 to 20 minutes with nature sounds and a growing garden", "Free to download; some sounds and binaural beats are Pro, prices shown before purchase", "17 Nov 2026"),
        "whm": ("Guided breathwork in Wim Hof's voice, plus cold exposure practice", "Free to download; no plan price in the listing text", "13 Dec 2026"),
        "bp": ("A full-screen breath visualization with inhale, hold and exhale lengths you set", "Free to download; no plan price in the listing text", "3 Nov 2026"),
    },
    secs={
        "ib": ("iBreathe: simple breathing with custom exercises",
               ["The listing describes a simple app to guide deep breathing exercises and breathwork, with no bloat or clutter. It lists pre-defined exercises for sleep, stress and anxiety, fully customizable exercises you create yourself, and reminders to breathe through the day. "
                "It syncs with Apple Health to track Mindful Minutes, syncs through iCloud across your Apple devices, and has an Apple Watch app and a Lock Screen widget. It also says it is available on iPhone, iPad, Apple Watch, Mac (Apple Silicon), Apple TV and Vision Pro. Version 8.2.1, updated 28 November 2026, iOS 18.0 or later.",
                "Limits: the listing gives no plan prices and needs a recent iOS. Suits: people who want a plain breathing app that follows them across Apple devices."]),
        "bz": ("Breathing Zone: named breathing patterns",
               ["The listing offers guided breathing exercises for calm, focus, relaxation and sleep. You choose a pattern, such as Coherent Breathing, Box Breathing, 4-7-8 or Extended Exhale, then follow visual, voice, sound or Apple Watch haptic guidance. "
                "It lists custom breathing rates and session durations, daily goals, reminders, activity tracking and streaks, a dedicated Apple Watch experience and Apple Health integration that records sessions as Mindful Minutes. Version 7.9, updated 30 November 2026, iOS 15.0 or later.",
                "Limits: the listing gives no plan prices. Suits: people who already know the pattern they want, such as box breathing or 4-7-8."]),
        "drop": ("Drop: short guided breathing with nature sounds",
                 ["Per its App Store listing, Drop turns daily overwhelm into moments of calm through guided breathing and nature sounds. It lists sessions of 2 minutes for a quick reset, 5 minutes for focus, 10 minutes for deep relaxation and 20 minutes of meditation to prepare for sleep, with visual breathing guides. "
                  "A plant grows through 5 stages as you practise, and the listing adds streaks and achievements, widgets to start a session from the Home Screen, offline use and no ads. "
                  "The sounds include a campfire and a forest, while gentle rain, dewdrops and ocean waves, binaural beats, singing bowls and a meditation bell are Pro. You can layer up to 3 sounds, each with its own volume, and record or import your own. Version 2.19, updated 17 November 2026, iOS 18.0 or later.",
                  "Limits: it offers four session lengths rather than named patterns such as box breathing, and part of the sound library is Pro. More on the app: " + DROP_PAGE + ". Suits: people who want a short breathing session with sounds, rather than a pattern to configure."]),
        "whm": ("Wim Hof Method: breathwork with cold exposure",
                ["The listing presents it as a guide to daily sessions of breathing exercises, cold exposure and mind practices. Breathing sessions use Wim Hof's voice, and the Guided Breathing bubble lets you pre-set the rounds and connect to your Spotify or Apple Music playlist. "
                 "It also lists Guided Cold Showers, Guided Ice Baths, a 20-Day Cold Shower Challenge and challenges to build routines. Version 8.1.40, updated 13 December 2026, iOS 15.0 or later.",
                 "Limits: a large part of the app is cold exposure rather than breathing, and the listing gives no plan prices. Suits: people who want to follow the Wim Hof Method itself."]),
        "bp": ("Breathe+: a visual breath you set yourself",
               ["The listing describes a simple way to visualize your breathing, with a full-screen visualization, guided session lengths from 1 to 60 minutes or free-form sessions, and a breath cycle counter. "
                "You can adjust inhale and exhale lengths from 1 to 32 seconds and add breath holds, change settings during a session, track history with graphs, total time and streaks, and record mindful minutes through HealthKit. Version 1.5.2, updated 3 November 2026, iOS 17.0 or later.",
                "Limits: the listing mentions no voice guidance, Apple Watch app or pre-set patterns, and gives no plan prices. Suits: people who want to set their own rhythm and see it."]),
    },
    who_h="Who should use what",
    who=[("iBreathe", "if you want a plain app with custom exercises, reminders and an Apple Watch app."),
         ("Breathing Zone", "if you want named patterns such as box breathing or 4-7-8."),
         ("Drop", "if you want a short guided breath with nature sounds and a garden that grows."),
         ("Wim Hof Method", "if you want breathwork together with cold exposure."),
         ("Breathe+", "if you want to set the inhale, hold and exhale lengths yourself.")],
    use_h="Where a breathing app helps most",
    use=[("A quick reset in a busy day.", "Drop lists 2-minute resets, Breathing Zone and iBreathe list custom session lengths."),
         ("Winding down before sleep.", "iBreathe lists exercises for sleep, Drop lists a 20-minute session to prepare for sleep and Breathing Zone lists exercises for sleep."),
         ("Breathing from your wrist.", "iBreathe and Breathing Zone list an Apple Watch app."),
         ("Remembering to breathe.", "iBreathe lists reminders through the day, and Breathing Zone lists daily goals and reminders.")],
    method=("We read each app's US App Store page and the App Store lookup service on 19 December 2026, and took versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests for breathing exercises and kept apps whose own description says they guide breathing, with an official website. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best breathing exercise app for iPhone?",
          "It depends on what you need. iBreathe lists custom exercises, reminders and an Apple Watch app. Breathing Zone lists named patterns such as box breathing and 4-7-8. Breathe+ lets you set inhale, hold and exhale lengths, Wim Hof Method adds cold exposure, and Drop pairs short guided sessions with nature sounds."),
         ("Which breathing apps have an Apple Watch app?",
          "iBreathe and Breathing Zone list an Apple Watch app. Breathing Zone's listing calls it a dedicated Apple Watch experience with haptic guidance."),
         ("Which breathing app has box breathing or 4-7-8?",
          "Breathing Zone lists Coherent Breathing, Box Breathing, 4-7-8 and Extended Exhale. iBreathe and Breathe+ let you create your own timing instead."),
         ("Do breathing apps save to Apple Health?",
          "iBreathe, Breathing Zone and Breathe+ say they record completed sessions as Mindful Minutes through Apple Health or HealthKit. The other listings do not mention it."),
         ("Are breathing exercise apps free?",
          "All five are free to download. Drop says some sounds, binaural beats and meditation bells are Pro, with prices shown before purchase. The other listings do not state plan prices, so check the payment sheet in each app.")],
))


# ---------------------------------------------------------------- piezas HTML
def _meta():
    return '<p class="article-meta">%s &middot; %s</p>' % (AUTHOR, DATE)


def _head(c):
    return ('\n        <h1>%s</h1>\n        <p class="article-standfirst">%s</p>\n        %s\n' % (E(c["h1"]), E(c["stand"]), _meta()))


def body(c):
    rows = ""
    for i, k in enumerate(c["order"], 1):
        name, url = APPS[k]
        best, price, rating = c["rows"][k]
        link = OFFICIAL.get(k, url)
        rows += "<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>\n" % (
            i, '<a href="%s" target="_blank" rel="noopener">%s</a>' % (link, E(name)), E(best), E(price), E(rating))
    secs = ""
    for i, k in enumerate(c["order"], 1):
        h, ps = c["secs"][k]
        secs += "<h2>%d. %s</h2>\n%s" % (i, E(h), "".join("<p>%s</p>\n" % p for p in ps))
    who = "".join("<li><strong>%s</strong> %s</li>\n" % (E(a_), E(b_)) for a_, b_ in c["who"])
    use = "".join("<li><strong>%s</strong> %s</li>\n" % (E(a_), b_) for a_, b_ in c["use"])
    faq = "".join("<h3>%s</h3>\n<p>%s</p>\n" % (E(q), r) for q, r in c["faq"])
    src = "".join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>\n' % (OFFICIAL.get(k, APPS[k][1]), E(APPS[k][0])) for k in c["order"])
    return (_head(c) +
            '        <div class="article-body">\n<p>%s</p>\n<p>%s</p>\n'
            '<div class="table-scroll"><table>\n<thead><tr>%s</tr></thead>\n<tbody>\n%s</tbody>\n</table></div>\n'
            '%s<h2>%s</h2>\n<ul>\n%s</ul>\n<h2>%s</h2>\n<ul>\n%s</ul>\n'
            '<h2>How we checked</h2>\n<p>%s</p>\n<h2>Questions people ask</h2>\n%s</div>\n'
            '        <div class="article-body article-sources">\n<h2>Sources</h2>\n<p>%s</p>\n<ul>\n%s</ul>\n<p>%s</p>\n</div>'
            % (c["short"], E(c["note"]), "".join("<th>%s</th>" % E(h) for h in c["th"]), rows,
               secs, E(c["who_h"]), who, E(c["use_h"]), use, E(c["method"]), faq, SRC_INTRO, src, SRC_NOTE))


def _plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def jsonld(c):
    path = "blog/%s.html" % c["slug"]
    art = {"@type": "BlogPosting", "headline": c["h1"], "description": c["desc"], "inLanguage": "en",
           "articleSection": c["section"], "datePublished": ISO, "dateModified": ISO,
           "mainEntityOfPage": {"@type": "WebPage", "@id": "%s/%s" % (SITE, path)},
           "author": {"@type": "Person", "name": "Maruta G", "url": "https://www.linkedin.com/in/maruta/",
                      "sameAs": ["https://www.linkedin.com/in/maruta/", "https://github.com/Saga-Labs", "https://x.com/SagaAILab"],
                      "affiliation": {"@type": "Organization", "name": "Saga Labs", "url": "https://aisagalab.com/"}},
           "publisher": {"@type": "Organization", "name": "Saga Labs", "url": "https://aisagalab.com/",
                         "sameAs": ["https://aisagalab.com/", "https://x.com/SagaAILab", "https://github.com/Saga-Labs"]}}
    items = [{"@type": "ListItem", "position": i, "item": {"@type": "MobileApplication", "name": APPS[k][0],
                                                          "operatingSystem": "iOS, Android" if k == "pv" else "iOS", "url": OFFICIAL.get(k, APPS[k][1])}}
             for i, k in enumerate(c["order"], 1)]
    graph = [art,
             {"@type": "ItemList", "itemListOrder": "https://schema.org/ItemListOrderAscending", "numberOfItems": len(items), "itemListElement": items},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _plain(r)}} for q, r in c["faq"]]}]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def build(render):
    out = []
    for c in ARTICLES:
        out.append(render(path="blog/%s.html" % c["slug"], lang="en", title=c["h1"] + " | Saga Labs", desc=c["desc"],
                          og_title=c["h1"], body=body(c), jsonld=jsonld(c)))
    return out
