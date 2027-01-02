# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best Meditation Bell Apps for iPhone (2027)» (2 ene 2027), solo EN.

Termino: «meditation bell» (sugerencias de busqueda de la App Store, EE. UU., 2 ene 2027; variantes: meditation bell & timer, meditation bell, bowls, chants, meditation bell: mindful pause). App nuestra: White Noise Sleep Sounds: Drop (id 1462269642).
Angulo propio: apps que suenan una campana o cuenco para empezar, marcar intervalos o cerrar una sentada. Distinto de best-singing-bowl-apps-iphone (cuencos como sonido) y best-breathing-exercise-apps-iphone.
Datos de la competencia: servicio lookup de iTunes, leidos el 2 ene 2027. Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas.
Los rivales con web de producto propia (sellerUrl) enlazan a ella; los demas, a su ficha de la App Store.
"""
import html
import json
import re

ISO = "2027-01-02"
DATE = "2 January 2027"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

DROP_URL = "https://apps.apple.com/us/app/white-noise-sleep-sounds-drop/id1462269642?pt=118348020&ct=aisagalab-meditation-bell"
DROP_PAGE = '<a href="../drop.html">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "it": app("Insight Timer: Meditate, Sleep", "337472899", "insight-timer-meditate-sleep"),
    "mb": app("Mindfulness Bell", "380816407", "mindfulness-bell"),
    "mt": app("Meditation Time 2.0", "794980636", "meditation-time-2-0"),
    "pb": app("Presence Bell Meditation Timer", "6757796409", "presence-bell-meditation-timer"),
    "mp": app("Meditation Bell: Mindful Pause", "6835092856", "meditation-bell-mindful-pause"),
    "dr": ("White Noise Sleep Sounds: Drop", DROP_URL),
}
OFFICIAL = {
    "it": "http://www.insighttimer.com",
    "mb": "https://www.spotlightsix.com",
    "pb": "https://presence-bell.pages.dev",
    "mp": "https://luisasatlas.com/",
}

SRC_INTRO = "Each app's listing on the US App Store and the App Store lookup service, read on 2 January 2027, plus the official site where the listing names one:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-meditation-bell-apps-iphone",
    h1="Best Meditation Bell Apps for iPhone (2027)",
    section="Wellness",
    desc="Six iPhone apps that ring a bell for your meditation, compared from their US App Store pages on 2 January 2027: Insight Timer, Mindfulness Bell, Meditation Time 2.0, Presence Bell, Meditation Bell: Mindful Pause and Drop, with what each listing says about bells, intervals and price.",
    stand="Six iPhone apps that ring a bell to start, pace or close a sit, compared from their App Store listings: which bells, how the intervals work and what it costs.",
    short=("<strong>Short answer: for a bell that rings through the day, Mindfulness Bell or Meditation Bell: Mindful Pause; for a sit with interval bells, Presence Bell or Meditation Time 2.0; and for the largest library with a meditation timer, Insight Timer.</strong> "
           "Drop lists singing bowls and a meditation bell among its Pro sounds, next to guided breathing and nature sounds, but it is not a timer with interval bells."),
    note=("Checked on 2 January 2027 from each app's US App Store page and the App Store lookup service. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is ordered by number of ratings, highest first."),
    order=["it", "mb", "mt", "dr", "pb", "mp"],
    th=("#", "App", "Bells, per its listing", "Price (from its listing)", "Rating, version and last update (checked 2 Jan 2027)"),
    rows={
        "it": ("A meditation timer among a large library of guided meditations, sleep music and talks", "Free to download; optional Insight Premium Meditation at US$59.99 a year or US$9.99 a month", "4.9 (about 451,300 ratings), v21.0.1, 25 Dec 2026"),
        "mb": ("A Tibetan singing bowl that rings at set or random intervals through the day, plus a meditation timer", "Free to download; no in-app price in the listing text", "4.6 (about 12,000 ratings), v6.4.1, 20 Oct 2021"),
        "mt": ("A timer that ends with a singing bowl or instrument, optional interval chimes, nature sounds and guided meditations", "Free to download; no in-app price in the listing text", "4.8 (about 4,100 ratings), v5.3, 27 Oct 2026"),
        "dr": ("Singing bowls and a meditation bell (Pro) among guided breathing, nature sounds and binaural beats; no interval timer listed", "Free to download; Pro unlocks the bowls, bell and some sounds, no price in the listing text", "4.4 (12 ratings), v2.19, 17 Nov 2026"),
        "pb": ("A calm unguided timer with interval bells and a different sound for start, intervals and finish, four bells and five ambient recordings", "Free to download; Pro by monthly subscription or one-time lifetime purchase, no price in the listing text", "5.0 (2 ratings), v1.0.2, 31 Oct 2026"),
        "mp": ("A bell, bowl or spoken line that comes to you through the day, every few seconds to every hour or at surprise moments", "Free to download; one optional payment unlocks every other place, sound and voice line", "No ratings yet, v1.1.2, 24 Dec 2026"),
    },
    secs={
        "it": ("Insight Timer: a meditation timer inside a huge library",
               ["The listing describes a free meditation and wellness app with guided meditation, breathwork, yoga, sleep music and more, with 100+ new free guided practices added daily, and it names its meditation timer among its features. It does not describe the bells in detail.",
                "An optional subscription, Insight Premium Meditation, adds courses and offline listening, and the listing states US$59.99 a year or US$9.99 a month. Version 21.0.1, updated 25 December 2026, iOS 15.0 or later, rated 12+.",
                "Limits: the bell is one small part of a very large app. Suits: people who want a timer and a library of guided sessions in the same place."]),
        "mb": ("Mindfulness Bell: a bell that rings through the day",
               ["The listing says it rings a Tibetan singing bowl at a specified interval or at random intervals throughout the day. You set the times you want to hear the bell, tap Start and leave the app, and the bells keep ringing through the scheduled period. A meditation timer using the same bells is included.",
                "The listing does not state an in-app price. Version 6.4.1 was updated on 20 October 2021, iOS 15.0 or later, rated 4+, with about 12,000 ratings.",
                "Limits: no update since 2021, and one bowl sound is described. Suits: people who want a reminder bell through the day to come back to the present."]),
        "mt": ("Meditation Time 2.0: a timer with bowls, chimes and guidance",
               ["The listing says you set the timer and one of many singing bowls and instruments marks the end of your meditation, and that you can also set a mindfulness chime at any interval to bring you back if your thoughts wander. It lists switchable nature sounds as background, guided meditations by professional speakers and a short teaching on meditation practice.",
                "It says that since version 4.0 there are a Master Mode for up to 4 hours of meditation at a time and a Zen Mode that sounds the end chime three times. The listing does not state an in-app price. Version 5.3, updated 27 October 2026, iOS 15.6 or later, rated 4+.",
                "Limits: the listing reads long and mixes a timer with guidance. Suits: people who want a timer with a choice of bowls, interval chimes and some guidance."]),
        "dr": ("White Noise Sleep Sounds: Drop: singing bowls and a bell among breathing and nature sounds",
               ["The listing names singing bowls and a meditation bell (Pro) next to binaural beats in delta, theta, alpha and gamma (Pro, with headphones), a mix of up to three sounds each with its own volume, and the option to record or import your own sound and play it as a seamless loop. Around that sit guided breathing sessions of 2, 5, 10 and 20 minutes, nature sounds such as gentle rain, a campfire and ocean waves, and a mindfulness garden that grows with your sessions.",
                "It works offline, has no ads and is rated 4+. Version 2.19, updated 17 November 2026, iOS 18.0 or later. It is free to download and the listing does not state the Pro price. More on the app: " + DROP_PAGE + ".",
                "Limits: the listing does not describe a timer with interval bells, and the bowls and bell are Pro. Suits: people who want a bell or bowl as one of several calming sounds, with breathing sessions and saved mixes in the same app."]),
        "pb": ("Presence Bell Meditation Timer: an unguided timer with interval bells",
               ["Presence Bell is described as a calm, unguided meditation timer for iPhone and iPad with no ads, no account and no tracking. You choose how long to sit, add interval bells, and pick a different sound for the start, the intervals and the finish from four bells: Temple Bell, Singing Bowl, Soft Chime and Crystal Bell, or keep it silent.",
                "It lists five ambient recordings to layer (gentle rain, heavy rain, ocean waves, forest and fireplace), presets you can start from a widget or Control Center, and, with Pro, stats and random reminders through the day. Pro is a monthly subscription or a one-time lifetime purchase; the price is not in the listing text. Version 1.0.2, updated 31 October 2026, iOS 18.0 or later, rated 4+, with 2 ratings so far.",
                "Limits: new and needs a recent iOS. Suits: people who want a plain timer with interval bells and little else."]),
        "mp": ("Meditation Bell: Mindful Pause: a bell that finds you during the day",
               ["The listing says most meditation apps ask you to stop and sit down, while this one comes to you: every so often a soft bell, a singing bowl or a few quiet words. You pick the reminder sounds, choose how often from every 5 seconds to every hour or at a surprise moment within a range, add a background place, and tap Start. It runs until you turn it off or stops after 30 minutes, 1, 2 or 4 hours.",
                "It lists nine reminder sounds, including a chapel bell, a temple bell, a singing bowl, a tingsha and a gong, five spoken lines and seven background places recorded in real spots. Birdsong, the singing bowl and one voice line are free, and one optional payment unlocks the rest once. It works offline, with no account, ads or tracking. Version 1.1.2, updated 24 December 2026, iOS 16.4 or later, rated 4+, with no ratings yet.",
                "Limits: new, with no ratings yet, and it is built for reminders through the day rather than a timed sit. Suits: people who want a gentle bell to pause during work or a walk."]),
    },
    who_h="Which one fits which way of using a bell",
    who=[("Insight Timer", "if you want a timer inside a large library of guided sessions."),
         ("Mindfulness Bell", "if you want a bowl to ring at intervals through the day and can live with an older app."),
         ("Meditation Time 2.0", "if you want a timer that ends with a bowl, with optional interval chimes and guidance."),
         ("Presence Bell", "if you want an unguided sit with different sounds for start, intervals and finish."),
         ("Meditation Bell: Mindful Pause", "if you want a bell that finds you during the day, at fixed or surprise moments."),
         ("Drop", "if you want a bowl or bell as one of several calming sounds, with breathing sessions and mixes.")],
    use_h="Where meditation bell apps help most",
    use=[("Timing a sit.", "Presence Bell lists interval bells with separate start and finish sounds, and Meditation Time 2.0 lists a timer that ends with a bowl."),
         ("Pausing during the day.", "Mindfulness Bell and Meditation Bell: Mindful Pause list bells at set or random moments while you work or walk."),
         ("Going deeper with guidance.", "Insight Timer and Meditation Time 2.0 list guided meditations next to the timer."),
         ("Mixing a bowl with other sounds.", "Drop lists singing bowls and a meditation bell among nature sounds, binaural beats and a saved mix of up to three sounds.")],
    method=("We read each app's US App Store page and the App Store lookup service on 2 January 2027, and took versions, ratings and update dates from them. "
            "We searched the store for the phrase the App Store suggests, meditation bell, and kept apps whose own description lists a bell, bowl or chime for meditation, plus Drop. "
            "Rankings of singing bowl apps, breathing exercise apps and nature sounds are separate lists. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best meditation bell app for iPhone?",
          "It depends on how you use the bell. Mindfulness Bell lists a singing bowl that rings at intervals through the day, Presence Bell lists an unguided timer with interval bells, Meditation Time 2.0 lists a timer that ends with a bowl or instrument, and Insight Timer has a meditation timer inside the largest library, with about 451,300 ratings."),
         ("Is there a free meditation bell app?",
          "All six are free to download. Insight Timer states US$59.99 a year or US$9.99 a month for its optional Premium, Presence Bell says Pro is a monthly subscription or a lifetime purchase, and Meditation Bell: Mindful Pause says one optional payment unlocks the rest. The other listings do not state a price, so check the payment sheet."),
         ("Can a meditation bell app ring with the screen off?",
          "Mindfulness Bell says the bells keep ringing after you exit the app during the scheduled period. Meditation Bell: Mindful Pause says it works offline and runs until you turn it off or for the time you choose. The other listings do not say, so test it once before a long sit."),
         ("Can I set bells at intervals during a sit?",
          "Presence Bell lists interval bells with a different sound for start, intervals and finish, and Meditation Time 2.0 lists a mindfulness chime at any interval. Mindfulness Bell lists intervals or random intervals across the day."),
         ("Do these apps work offline?",
          "Drop and Meditation Bell: Mindful Pause say they work offline, and Presence Bell says your data stays on the device. The other listings do not say, so test with Airplane Mode on.")],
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
