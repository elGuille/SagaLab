# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best singing bowl apps for iPhone (December 2026)» (28 dic 2026), solo EN.

Termino: «singing bowl» (sugerencias de busqueda de la App Store, EE. UU., 28 dic 2026). App nuestra: White Noise Sleep Sounds: Drop (id 1462269642).
Misma estructura que posts_dec27.py, sin columna de valoraciones. Datos de la competencia: servicio lookup de iTunes, leidos el 28 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales con web oficial (sellerUrl) enlazan a ella; los que no la tienen van en texto plano.
"""
import html
import json
import re

ISO = "2026-12-28"
DATE = "28 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

DROP_URL = "https://apps.apple.com/us/app/white-noise-sleep-sounds-drop/id1462269642?pt=118348020&ct=aisagalab-singing-bowls"
DROP_PAGE = '<a href="../drop.html">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "mb": app("Mindfulness Bell", "380816407", "mindfulness-bell"),
    "tsb": app("Tibetan Singing Bowls Bell", "6446351088", "tibetan-singing-bowls-bell"),
    "sbs": app("Singing Bowl Studio", "6444586063", "singing-bowl-studio"),
    "drop": ("White Noise Sleep Sounds: Drop", DROP_URL),
    "gl": app("Glideophone: Singing Bowls", "6777526433", "glideophone-singing-bowls"),
    "isb": app("Interactive Singing Bowls", "6763084403", "interactive-singing-bowls"),
    "hsb": app("Himalayan Singing Bowls", "6476550031", "himalayan-singing-bowls"),
}
OFFICIAL = {
    "mb": "https://www.spotlightsix.com",
    "hsb": "https://linespotting.com/",
}

SRC_INTRO = "Each app's listing on the US App Store and the App Store lookup service, read on 28 December 2026, plus the official site where the listing names one:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-singing-bowl-apps-iphone",
    h1="Best Singing Bowl Apps for iPhone (December 2026)",
    section="Wellness",
    desc="Seven singing bowl apps for iPhone compared from their US App Store pages on 28 December 2026: Mindfulness Bell, Tibetan Singing Bowls Bell, Singing Bowl Studio, Drop, Glideophone, Interactive Singing Bowls and Himalayan Singing Bowls, with what each says about bowls, timers, mixing and price.",
    stand="Seven iPhone apps for singing bowl sounds, compared from their App Store listings: recorded or synthesized bowls, bells on a schedule, timers, mixing and price.",
    short=("<strong>Short answer: Mindfulness Bell is the pick for a Tibetan bowl that rings on a schedule through the day with a meditation timer, Singing Bowl Studio for tibetan and crystal bowls with nature layers and a sleep timer, and Interactive Singing Bowls for studio-recorded bowls you strike and make sing, in up to four at once. "
           "Tibetan Singing Bowls Bell is a bowl player sold by subscription, Glideophone is an instrument you play by drawing loops, Himalayan Singing Bowls is built around tuned bowls and three short sessions, and Drop (Pro) adds singing bowls and a meditation bell next to guided breathing and a mix of up to three sounds.</strong>"),
    note=("Checked on 28 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score; it is ordered by number of App Store ratings, highest first, with apps that have almost none last."),
    order=["mb", "tsb", "sbs", "drop", "gl", "isb", "hsb"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "mb": ("A Tibetan bowl that rings at set or random times through the day, plus a meditation timer", "Free to download, no plan price in the listing text", "20 Oct 2021"),
        "tsb": ("A simple bowl player with a subscription", "Free to download; subscription, no price in the listing text", "4 Nov 2026"),
        "sbs": ("Tibetan and crystal bowls with storm, river, ocean or forest underneath and a sleep timer", "Free to download, no plan price in the listing text", "12 Dec 2026"),
        "drop": ("Singing bowls and a meditation bell (Pro) next to guided breathing and mixes of up to 3 sounds", "Free to download; Pro unlocks the bowls, prices shown in the app", "17 Nov 2026"),
        "gl": ("An instrument you play by drawing loops, with up to 5 bowls stacked into a chord", "Free to download, no plan price in the listing text", "20 Jul 2026"),
        "isb": ("Studio-recorded bowls you strike and make sing, in up to 4 at once", "Free to download, no plan price in the listing text", "18 May 2026"),
        "hsb": ("Synthesized bowls tuned to a chakra and a Tree of Life layout, with three short sessions", "Free to download, no plan price in the listing text", "26 Dec 2026"),
    },
    secs={
        "mb": ("Mindfulness Bell: a bowl that rings through the day",
               ["The listing says it rings a Tibetan singing bowl at a specified interval, or at random intervals, throughout the day. You set the times, tap Start and can leave the app while the bells keep ringing in that period. It also includes a meditation timer that uses the same bells. "
                "Version 6.4.1, updated 20 October 2021, iOS 15.0 or later, rated 4+. It has by far the most ratings of the apps here, about 12,000.",
                "Limits: one bowl sound, no mixing, and the listing has not been updated since 2021. Suits: people who want a bell to bring them back to the present during the day, not a long session."]),
        "tsb": ("Tibetan Singing Bowls Bell: a bowl player on subscription",
                ["The listing presents bowl sounds for relaxing, preparing for meditation, focusing around yoga and sleep naps, and sells a subscription renewing through your Apple ID. It also makes health claims about the sounds, which we do not repeat. "
                 "Version 5.2.1, updated 4 November 2026, iOS 15.0 or later, rated 4+. It has a sister app from the same seller, Tibetan Singing Bowls: Crystal, with near-identical text.",
                 "Limits: the listing gives no plan price and no list of bowls or features. Suits: people who want a plain bowl player and are fine with a subscription."]),
        "sbs": ("Singing Bowl Studio: bowls with nature layers and a sleep timer",
                ["The listing says to pick a bowl, add a layer of nature underneath and set the level of each. There are two bowls, Tibetan and Crystal, and four ambient layers: storm, river, ocean and forest, with separate volume sliders and crossfades when switching layers. "
                 "The sleep timer offers 5, 15, 30 minutes, 1 hour or 2 hours and fades out. It lists seamless loops, offline use, background and lock-screen play, no sign-up, no ads and no data collected. Version 3.1, updated 12 December 2026, iOS 18.0 or later, rated 4+. It has 19 ratings.",
                 "Limits: only two bowls, and no plan price in the listing text. Suits: people who want a bowl under rain or waves for a long session or sleep."]),
        "drop": ("White Noise Sleep Sounds: Drop: bowls and a bell next to breathing",
                 ["The listing names singing bowls and a meditation bell (Pro) next to binaural beats (Pro), nature sounds such as rain, crystal dewdrops, a campfire, a forest and ocean waves, and guided breathing sessions of 2 to 20 minutes. "
                  "You can layer up to 3 sounds, each with its own volume, save a mix, and record or import your own sound for a seamless loop. It also lists a mindfulness garden, widgets, offline use and no ads. Version 2.19, updated 17 November 2026, iOS 18.0 or later, rated 4+. It has 12 ratings.",
                  "Limits: the bowls and the bell are Pro, and the listing does not say how many bowls there are. More on the app: " + DROP_PAGE + ". Suits: people who want a bowl or bell together with breathing sessions and nature sounds."]),
        "gl": ("Glideophone: an instrument you play by drawing",
               ["The listing says you trace a loop on the screen and a bowl rings, then holds; close the loop and the drone sustains. You can stack up to 5 bowls into a chord, drag a bowl to change its timbre and double-tap to mute it. "
                "Every tone is synthesized live from the partials of a real bowl, tuned to Asian pentatonic and meditative modes such as Hirajoshi and Kumoi. The listing says plainly that it is an instrument you play, with no guided sessions, no voice-overs, no stock audio, and that it is not a sleep-sounds player. "
                "Version 1.3, updated 20 July 2026, iOS 17.0 or later, rated 4+. It has 1 rating.",
                "Limits: it is new, has almost no ratings and plays nothing by itself. Suits: people who want to shape a sound bath with one finger."]),
        "isb": ("Interactive Singing Bowls: recorded bowls you play",
                ["The listing says each bowl is individually photographed and recorded in a studio. You strike the bowls with different tools or make them sing with a circular motion, and a multi-bowl mode lets you use 2 to 4 bowls at once. "
                 "It adds ambient sounds such as rain, wind and birds, ready-made sessions it calls tonal journeys, and short texts on the origin and use of the bowls. It is available in French, English, Spanish and German. "
                 "Version 1.0.1, updated 18 May 2026, iOS 15.1 or later, rated 4+. It has no ratings yet.",
                 "Limits: no ratings yet, no plan price in the listing text, and it does not say how many bowls there are. Suits: people who want a realistic strike-and-sing feel with several bowls at once."]),
        "hsb": ("Himalayan Singing Bowls: tuned, synthesized bowls and short sessions",
                ["The listing says all audio is generated in real time by a physics-based synthesis engine modeling struck metal bowls. You tap a bowl to strike it. It has two layouts, an altar of seven bowls tuned to the classical chakra column and a Tree of Life of ten bowls tuned to planetary frequencies, and three pre-rendered sessions of 5 or 6 minutes. "
                 "It says audio keeps playing in silent mode and recommends headphones. Version 2.0.9, updated 26 December 2026, iOS 17.0 or later, rated 4+. It has no ratings yet.",
                 "Limits: no ratings yet, and the sessions are short. Suits: people who want to play tuned bowls and listen closely with headphones."]),
    },
    who_h="Who should use what",
    who=[("Mindfulness Bell", "if you want a bowl that rings at set or random times during the day."),
         ("Tibetan Singing Bowls Bell", "if you want a plain bowl player and accept a subscription."),
         ("Singing Bowl Studio", "if you want a bowl under storm, river, ocean or forest with a sleep timer."),
         ("Drop", "if you want bowls and a meditation bell next to guided breathing and mixes."),
         ("Glideophone", "if you want to play bowls by drawing, not play a recording."),
         ("Interactive Singing Bowls", "if you want recorded bowls you strike and make sing, several at once."),
         ("Himalayan Singing Bowls", "if you want to play tuned bowls with headphones.")],
    use_h="Where a singing bowl app helps most",
    use=[("Meditation sessions.", "Mindfulness Bell lists a meditation timer, Singing Bowl Studio a sleep timer and Drop guided sessions of 2 to 20 minutes."),
         ("Marking time during the day.", "Mindfulness Bell rings its bowl at set or random intervals and keeps ringing after you leave the app."),
         ("Layering sounds.", "Singing Bowl Studio blends a bowl with four nature layers and Drop layers up to 3 sounds, each with its own volume."),
         ("Playing the bowls yourself.", "Interactive Singing Bowls and Glideophone let you play several bowls at once, and Himalayan Singing Bowls lets you tap tuned bowls.")],
    method=("We read each app's US App Store page and the App Store lookup service on 28 December 2026, and took versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests, singing bowl, and for meditation bell, and kept apps whose own description says they play or ring a bowl. "
            "We left out apps that only mention bowls in passing. We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best singing bowl app for iPhone?",
          "It depends on how you want to use it. Mindfulness Bell rings a Tibetan bowl on a schedule, Singing Bowl Studio blends tibetan and crystal bowls with nature layers and a sleep timer, Interactive Singing Bowls lists studio-recorded bowls you play, Glideophone and Himalayan Singing Bowls synthesize their bowls, and Drop lists bowls next to guided breathing."),
         ("Can a singing bowl app ring a bell during the day?",
          "Mindfulness Bell says it rings a Tibetan singing bowl at a specified interval or at random intervals through the day and keeps ringing after you exit the app. Drop lists a meditation bell as a Pro sound."),
         ("Can I play a singing bowl app while I sleep?",
          "Singing Bowl Studio lists a sleep timer of 5 minutes to 2 hours that fades out, and background and lock-screen play. Glideophone says it is not a sleep-sounds player."),
         ("Are singing bowl apps free?",
          "All seven are free to download. Tibetan Singing Bowls Bell sells a subscription, and Drop marks its singing bowls and meditation bell as Pro. Most listings here do not state a plan price, so check the payment sheet before you subscribe."),
         ("Do singing bowl apps use real recordings?",
          "It differs. Interactive Singing Bowls says each bowl was recorded in a studio. Glideophone and Himalayan Singing Bowls say their sound is synthesized live from the partials of real bowls, not pre-recorded.")],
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
        link = OFFICIAL.get(k, url if k == "drop" else None)
        cell = '<a href="%s" target="_blank" rel="noopener">%s</a>' % (link, E(name)) if link else E(name)
        rows += "<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>\n" % (
            i, cell, E(best), E(price), E(rating))
    secs = ""
    for i, k in enumerate(c["order"], 1):
        h, ps = c["secs"][k]
        secs += "<h2>%d. %s</h2>\n%s" % (i, E(h), "".join("<p>%s</p>\n" % p for p in ps))
    who = "".join("<li><strong>%s</strong> %s</li>\n" % (E(a_), E(b_)) for a_, b_ in c["who"])
    use = "".join("<li><strong>%s</strong> %s</li>\n" % (E(a_), b_) for a_, b_ in c["use"])
    faq = "".join("<h3>%s</h3>\n<p>%s</p>\n" % (E(q), r) for q, r in c["faq"])
    src = "".join(('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>\n' % (OFFICIAL[k], E(APPS[k][0]))) if k in OFFICIAL else ('<li>%s (App Store listing and lookup service)</li>\n' % E(APPS[k][0])) for k in c["order"] if k != "drop")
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
    items = []
    for i, k in enumerate(c["order"], 1):
        it = {"@type": "MobileApplication", "name": APPS[k][0], "operatingSystem": "iOS"}
        u = OFFICIAL.get(k, APPS[k][1] if k == "drop" else None)
        if u:
            it["url"] = u
        items.append({"@type": "ListItem", "position": i, "item": it})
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
