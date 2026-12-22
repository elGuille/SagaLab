# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best nature sounds apps for iPhone (December 2026)» (22 dic 2026), solo EN.

Termino: «nature sounds» (sugerencias de busqueda de la App Store, EE. UU., 22 dic 2026: «nature sounds for sleep», «nature sounds free», «nature soundscapes»).
App nuestra: White Noise Sleep Sounds: Drop (id 1462269642). Misma estructura que posts_dec21.py, sin columna de valoraciones.
Datos de la competencia: servicio lookup de iTunes, leidos el 22 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup), tambien en JSON-LD.
"""
import html
import json
import re

ISO = "2026-12-22"
DATE = "22 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

DROP_URL = "https://apps.apple.com/us/app/white-noise-sleep-sounds-drop/id1462269642"
DROP_PAGE = '<a href="../drop.html">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "ns": app("Naturespace Holographic Audio", "312618509", "naturespace-holographic-audio"),
    "pn": app("Pure Nature: Immersive Sounds", "1357380255", "pure-nature-immersive-sounds"),
    "drop": ("White Noise Sleep Sounds: Drop", DROP_URL),
    "nsc": app("Nature Soundscapes", "971949061", "nature-soundscapes"),
    "ss": app("Sleep Sounds: Nature & Ambient", "762004969", "sleep-sounds-nature-ambient"),
    "at": app("Atmosphere: Relaxing Sounds", "1259186300", "atmosphere-relaxing-sounds"),
}
# Rivales: el nombre enlaza a su web oficial (sellerUrl del lookup de iTunes).
OFFICIAL = {
    "ns": "http://www.naturespace.org/ios/",
    "pn": "https://musicofnature.com/",
    "nsc": "http://www.MobyPixel.com",
    "ss": "https://zipoapps.com/sleepsoundsios/",
    "at": "https://peakpocketstudios.com",
}

SRC_INTRO = "Each app's official site where the listing gives one, its listing on the US App Store and the App Store lookup service, read on 22 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-nature-sounds-apps-iphone",
    h1="Best Nature Sounds Apps for iPhone (December 2026)",
    section="Sleep",
    desc="Six iPhone nature sounds apps compared from their US App Store pages on 22 December 2026: Naturespace, Pure Nature, Drop, Nature Soundscapes, Sleep Sounds: Nature & Ambient and Atmosphere, with recordings, mixing, sleep timer and price.",
    stand="Six iPhone apps for nature sounds, from 3D recordings made in the field to simple loops and mixers, compared from their App Store listings.",
    short=("<strong>Short answer: Naturespace and Pure Nature are the pick for immersive field recordings you listen to with headphones, Sleep Sounds: Nature &amp; Ambient and Atmosphere for mixing several sounds with a sleep timer, and Nature Soundscapes for a few plain loops such as ocean, rain and stream. "
           "Drop puts a smaller set of nature sounds next to guided breathing, a mindfulness garden and binaural beats.</strong>"),
    note=("Checked on 22 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score, and it is not ordered by rating."),
    order=["ns", "pn", "drop", "nsc", "ss", "at"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "ns": ("Field recordings in 3D sound, to listen to with headphones, over a spoken audiobook or on their own", "Free to download; buy single tracks or subscribe, per the listing", "10 Dec 2026"),
        "pn": ("130+ binaural nature soundscapes recorded outdoors, with a monthly new release", "Free to download with one free album; subscription or lifetime purchase for the library", "18 Nov 2026"),
        "drop": ("A few nature sounds layered with guided breathing, binaural beats and a growing garden", "Free to download; some sounds and binaural beats are Pro, prices shown before purchase", "17 Nov 2026"),
        "nsc": ("Five plain loops (ocean, rain, brown noise, stream, wilderness) with a sleep timer", "Free to download; 10 more loops through in-app purchase", "9 Sep 2025"),
        "ss": ("36 nature and ambient sounds you can mix, each with its own volume, and a timer up to 8 hours", "Free to download; 12 free sounds, 24 more through in-app purchase", "19 Aug 2026"),
        "at": ("70+ sounds in environments such as beach, forest and underwater, with mixes and binaural beats", "Free to download; no plan price in the listing text", "15 Aug 2024"),
    },
    secs={
        "ns": ("Naturespace Holographic Audio: field recordings in 3D",
               ["The listing describes more than 170 recordings of real places, such as thunderstorms, oceans, streams and forests, made for headphones, and says it can play behind an audiobook or spoken program with its own volume. "
                "It says there is no data tracking, and that you can buy individual tracks and keep them or subscribe for full access. Version 7.1.2, updated 10 December 2026, iOS 16.0 or later, rated 4+.",
                "Limits: the listing is built around headphones, and it does not describe a mixer. Suits: people who want recordings that sound like being outdoors."]),
        "pn": ("Pure Nature: Immersive Sounds: binaural soundscapes",
               ["The listing describes over 130 binaural soundscapes recorded by Lang Elliott, among them thunderstorms, rain, wind, waves, night insects and frogs and dawn bird choruses, with a new one added each month. "
                "It includes one free album, and says full access is a monthly or annual subscription or a one-time lifetime purchase. Individual recordings and albums can loop, with an optional timer. Version 2.3.3, updated 18 November 2026, iOS 15.6 or later, rated 4+.",
                "Limits: the 3D effect works best with headphones, and most of the library needs a paid plan. Suits: people who want detailed, long-form recordings of one place."]),
        "drop": ("White Noise Sleep Sounds: Drop: nature sounds with breathing",
               ["The listing names a crackling campfire, a mystical forest, gentle rain, crystal dewdrops and ocean waves, with rain, dewdrops and ocean waves marked Pro. "
                "You can layer up to 3 sounds, each with its own volume, save a mix, and record or import your own sound for a seamless loop. It also lists guided breathing sessions of 2 to 20 minutes, binaural beats (Pro), singing bowls (Pro), a mindfulness garden, widgets and offline use. Version 2.19, updated 17 November 2026, iOS 18.0 or later, rated 4+.",
                "Limits: it has a handful of nature sounds rather than a large library, and part of it is Pro. More on the app: " + DROP_PAGE + ". Suits: people who want a short breathing session or a sleep mix in one app."]),
        "nsc": ("Nature Soundscapes: five plain loops",
               ["The listing says it has five nature and ambient audio loops, ocean, rain, calm (brown noise), stream and wilderness, plus a volume oscillator, a sleep timer and background audio, and that it is fully optimized for VoiceOver. "
                "Ten more loops, such as campfire, waterfall and old fan, are an in-app purchase. Version 26.0, updated 9 September 2025, iOS 13.0 or later, rated 4+.",
                "Limits: it plays one loop at a time as far as the listing says, and it was last updated in 2025. Suits: people who want something minimal and accessible."]),
        "ss": ("Sleep Sounds: Nature & Ambient: a mixer with a long timer",
               ["The listing says it offers 36 ambient sounds and music, 12 of them free and 24 through in-app purchase, which you can play singly or together with a volume slider for each. "
                "It lists a sleep timer from 5 minutes to 8 hours and playback while you use other apps. Version 16.5.3, updated 19 August 2026, iOS 16.0 or later, rated 4+.",
                "Limits: two thirds of the sounds are behind a purchase. Suits: people who want to build a mix and set a long timer."]),
        "at": ("Atmosphere: Relaxing Sounds: environments and mixes",
               ["The listing says it has more than 70 sounds grouped in environments such as beach, forest, city, home, underwater and countryside, lets you mix sounds from any environment and save your mixes, and adds binaural beats and isochronic tones. "
                "It lists a timer that closes the app and background playback. Version 5.2, updated 15 August 2024, iOS 13.0 or later, rated 4+.",
                "Limits: the listing does not state plan prices and the app was last updated in 2024. Suits: people who want one app with many environments and mixes."]),
    },
    who_h="Who should use what",
    who=[("Naturespace", "if you want real recordings in 3D sound for headphones."),
         ("Pure Nature", "if you want long binaural soundscapes of wild places, with new ones each month."),
         ("Drop", "if you want a few nature sounds together with short guided breathing."),
         ("Nature Soundscapes", "if you want five plain loops and a sleep timer."),
         ("Sleep Sounds: Nature & Ambient", "if you want to mix sounds and set a timer of up to 8 hours."),
         ("Atmosphere", "if you want many environments and saved mixes.")],
    use_h="Where nature sounds help most",
    use=[("Falling asleep.", "Sleep Sounds lists a timer up to 8 hours, Nature Soundscapes and Atmosphere list sleep timers, and Drop lists a 20-minute meditation for sleep preparation."),
         ("Listening on headphones.", "Naturespace and Pure Nature list recordings made for headphone listening."),
         ("Building your own mix.", "Sleep Sounds, Atmosphere and Drop list per-sound volume for mixes of several sounds."),
         ("Focus and breathing.", "Drop lists 5-minute focus sessions and guided breathing next to its nature sounds.")],
    method=("We read each app's US App Store page and the App Store lookup service on 22 December 2026, and took prices, versions, ages and update dates from them. "
            "We searched the store for the phrase the App Store suggests, nature sounds, and kept apps whose own description centres on nature sounds, with an official website where the listing gives one. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best nature sounds app for iPhone?",
          "It depends on what you want. Naturespace and Pure Nature list field recordings made for headphones, Sleep Sounds: Nature & Ambient and Atmosphere list mixers with timers, and Nature Soundscapes lists five simple loops."),
         ("Which nature sounds apps are free to download?",
          "All six are free to download. Pure Nature includes one free album, Sleep Sounds lists 12 free sounds out of 36, Nature Soundscapes lists five loops with ten more as in-app purchases, and Drop marks some sounds and binaural beats as Pro. Naturespace and Atmosphere do not state plan prices in the part of the listing we read."),
         ("Can I mix several nature sounds at once?",
          "Sleep Sounds: Nature & Ambient, Atmosphere and Drop list mixing, with a volume control for each sound. Nature Soundscapes lists one loop at a time."),
         ("Which nature sounds apps are made for headphones?",
          "Naturespace and Pure Nature both describe recordings made for headphone listening, and Drop lists binaural beats that it says are used with headphones."),
         ("Can I leave the app and keep the sounds playing?",
          "Nature Soundscapes, Sleep Sounds: Nature & Ambient and Atmosphere list playback while you use other apps. Naturespace says it plays in the background behind other audio. Drop lists offline use.")],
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
