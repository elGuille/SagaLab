# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best ocean sounds apps for iPhone (December 2026)» (23 dic 2026), solo EN.

Termino: «ocean sounds» (sugerencias de busqueda de la App Store, EE. UU., 23 dic 2026: «ocean sounds free», «ocean sounds for sleep», «ocean sounds for relaxation»).
App nuestra: White Noise Sleep Sounds: Drop (id 1462269642). Misma estructura que posts_dec22.py, sin columna de valoraciones.
Datos de la competencia: servicio lookup de iTunes, leidos el 23 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup) cuando existe, tambien en JSON-LD.
"""
import html
import json
import re

ISO = "2026-12-23"
DATE = "23 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

DROP_URL = "https://apps.apple.com/us/app/white-noise-sleep-sounds-drop/id1462269642"
DROP_PAGE = '<a href="../drop.html">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "sss": app("Soothing Sleep Sounds", "880195209", "soothing-sleep-sounds"),
    "ows": app("Ocean Wave Sounds for Sleep", "590198818", "ocean-wave-sounds-for-sleep"),
    "ow": app("Ocean Waves - Sleep Sounds", "969903863", "ocean-waves-sleep-sounds"),
    "osr": app("Ocean Sounds - Relaxing Music", "1151563958", "ocean-sounds-relaxing-music"),
    "drop": ("White Noise Sleep Sounds: Drop", DROP_URL),
}
# Rivales: el nombre enlaza a su web oficial (sellerUrl del lookup de iTunes) cuando el listado la da.
OFFICIAL = {
    "sss": "http://www.phase4mobile.com",
    "ow": "https://www.codepaint.app/post/ocean-waves-app-sleep-relaxation-sounds",
    "osr": "https://miniclues.app/sea-sound",
}

SRC_INTRO = "Each app's official site where the listing gives one, its listing on the US App Store and the App Store lookup service, read on 23 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-ocean-sounds-apps-iphone",
    h1="Best Ocean Sounds Apps for iPhone (December 2026)",
    section="Sleep",
    desc="Five iPhone ocean sounds apps compared from their US App Store pages on 23 December 2026: Soothing Sleep Sounds, Ocean Wave Sounds for Sleep, Ocean Waves, Ocean Sounds - Relaxing Music and Drop, with sleep timer, mixing and price.",
    stand="Five iPhone apps for ocean sounds, from a 300-sound sleep library to single-purpose wave players, compared from their App Store listings.",
    short=("<strong>Short answer: Soothing Sleep Sounds is the pick for ocean waves inside a 300-sound sleep library with mixing, Ocean Waves - Sleep Sounds for a simple wave player with a sleep timer and Apple Watch control, and Ocean Wave Sounds for Sleep for plain recordings of waves from around the world. "
           "Ocean Sounds - Relaxing Music adds river, sea and underwater loops, and Drop has an ocean waves sound next to guided breathing and a mindfulness garden.</strong>"),
    note=("Checked on 23 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score; it is ordered by number of App Store ratings, highest first."),
    order=["sss", "ows", "ow", "osr", "drop"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "sss": ("Waves on a pebble beach among 300 recorded sounds, with mixes of up to 6 sounds", "Free to download; 125+ sounds free, per the listing", "20 Dec 2026"),
        "ows": ("Plain ambient ocean wave recordings from around the world for sleep or meditation", "Free to download; no plan price in the listing text", "4 Jan 2024"),
        "ow": ("A simple wave player with a sleep timer, background play and Apple Watch control", "Free to download; one-time $15.99, annual $5.99 or monthly $2.99 for the paid version, per the listing", "1 Dec 2026"),
        "osr": ("Sea, river and underwater loops with a timer and background images", "Free to download; premium categories, no plan price in the listing text", "18 Nov 2024"),
        "drop": ("One ocean waves sound next to guided breathing, a mindfulness garden and binaural beats", "Free to download; ocean waves and binaural beats are Pro, prices shown before purchase", "17 Nov 2026"),
    },
    secs={
        "sss": ("Soothing Sleep Sounds: ocean waves in a 300-sound library",
               ["The listing says it has 300 high-quality, naturally recorded sounds and names waves on a pebble beach, soft rain, crickets, a campfire and wind chimes, plus white, pink and other steady noise. "
                "It says more than 125 sounds are free without a subscription, and that you can blend up to 6 sounds at a time into your own mixes for sleep, work, travel, naps or meditation. Version 6.0, updated 20 December 2026, iOS 15.0 or later, rated 4+.",
                "Limits: ocean is one theme among many, so you will browse a large catalog to find waves. Suits: people who want ocean waves and a lot of other sounds in one app."]),
        "ows": ("Ocean Wave Sounds for Sleep: plain recordings",
               ["The listing is short: it describes crisp, clear, ambient ocean wave sounds from around the world, for deep sleep, meditation or relaxation. "
                "It does not list a timer, mixing or prices in its text. Version 17.0.1, updated 4 January 2024, iOS 16.0 or later, rated 4+.",
                "Limits: the listing says little about features and the app was last updated in January 2024. Suits: people who only want ocean wave recordings."]),
        "ow": ("Ocean Waves - Sleep Sounds: a wave player with a timer",
               ["The listing says it keeps playing a wave sound, with a sleep timer set by a dial, background play, stereo sound, AirPlay and Bluetooth support, and control from Apple Watch. "
                "It lists a paid version that removes ads, extends the timer up to 12 hours and adds a night mode, at a one-time $15.99, an annual $5.99 or a monthly $2.99. Version 2.2.77, updated 1 December 2026, iOS 17.0 or later, rated 4+.",
                "Limits: it is built around one wave sound, and the listing notes that the timer may not work correctly if the device is locked. Suits: people who want a simple wave player with an Apple Watch button."]),
        "osr": ("Ocean Sounds - Relaxing Music: sea, river and underwater loops",
               ["The listing describes sea sounds for relaxing, sleeping, meditation and concentration, with loops such as calm ocean waves, sea waves, dolphins at the beach, river flowing, underwater fish and a fan sound, a timer that turns the app off, and background images. "
                "It lists premium categories without a price. Version 5.4, updated 18 November 2024, iOS 13.0 or later, rated 4+.",
                "Limits: the listing does not state plan prices and the app was last updated in 2024. Suits: people who want water sounds beyond the sea in one app."]),
        "drop": ("White Noise Sleep Sounds: Drop: an ocean sound with breathing",
               ["The listing names ocean waves among its nature sounds, next to gentle rain, crystal dewdrops, a crackling campfire and a mystical forest, with ocean waves, rain and dewdrops marked Pro. "
                "You can layer up to 3 sounds, each with its own volume, save a mix, and record or import your own sound for a seamless loop. It also lists guided breathing sessions of 2 to 20 minutes, binaural beats (Pro), a mindfulness garden, widgets and offline use. Version 2.19, updated 17 November 2026, iOS 18.0 or later, rated 4+. It has 12 ratings.",
                "Limits: it has one ocean sound rather than a catalog, and the ocean sound is Pro. More on the app: " + DROP_PAGE + ". Suits: people who want one ocean sound together with a short breathing session."]),
    },
    who_h="Who should use what",
    who=[("Soothing Sleep Sounds", "if you want ocean waves and hundreds of other sounds, with mixes."),
         ("Ocean Wave Sounds for Sleep", "if you only want plain wave recordings."),
         ("Ocean Waves - Sleep Sounds", "if you want a simple wave player with a sleep timer and an Apple Watch button."),
         ("Ocean Sounds - Relaxing Music", "if you want sea, river and underwater loops with a timer."),
         ("Drop", "if you want an ocean sound next to guided breathing and a mindfulness garden.")],
    use_h="Where ocean sounds help most",
    use=[("Falling asleep.", "Ocean Waves lists a sleep timer, Ocean Sounds - Relaxing Music lists a timer that turns the app off, and Drop lists a 20-minute meditation for sleep preparation."),
         ("Blocking out noise.", "Soothing Sleep Sounds says it can block out the outside world, for example in a hotel room."),
         ("Building your own mix.", "Soothing Sleep Sounds lists mixes of up to 6 sounds and Drop lists up to 3 layered sounds, each with its own volume."),
         ("Listening from your wrist.", "Ocean Waves says it is controllable via Apple Watch.")],
    method=("We read each app's US App Store page and the App Store lookup service on 23 December 2026, and took prices, versions, ages and update dates from them. "
            "We searched the store for the phrase the App Store suggests, ocean sounds, and kept apps whose own description is about ocean or sea sounds or names ocean waves among a library, with an official website where the listing gives one. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best ocean sounds app for iPhone?",
          "It depends on what you want. Soothing Sleep Sounds lists ocean waves inside 300 sounds with mixes, Ocean Waves - Sleep Sounds lists a wave player with a sleep timer and Apple Watch control, and Ocean Wave Sounds for Sleep lists plain wave recordings."),
         ("Which ocean sounds apps are free to download?",
          "All five are free to download. Soothing Sleep Sounds says more than 125 sounds are free without a subscription, Ocean Waves lists a paid version at a one-time $15.99, an annual $5.99 or a monthly $2.99, and Drop marks its ocean waves sound as Pro. The other two listings do not state plan prices."),
         ("Can I set a sleep timer with ocean sounds?",
          "Ocean Waves - Sleep Sounds lists a sleep timer, with a longer timer in the paid version, and Ocean Sounds - Relaxing Music lists a timer so the app turns off automatically. The Soothing Sleep Sounds and Drop listings we read do not describe a sleep timer."),
         ("Can I mix ocean waves with other sounds?",
          "Soothing Sleep Sounds lists blending up to 6 sounds at a time and Drop lists layering up to 3 sounds with a volume for each. Ocean Waves - Sleep Sounds and Ocean Wave Sounds for Sleep do not describe mixing."),
         ("Can I keep the ocean sounds playing while I use other apps?",
          "Ocean Waves - Sleep Sounds lists background play, so the waves keep playing while you use other apps that do not need sound. Drop lists offline use. The other listings do not describe background playback.")],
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
                                                          "operatingSystem": "iOS", "url": OFFICIAL.get(k, APPS[k][1])}}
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
