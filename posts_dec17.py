# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best Bible lock screen apps for iPhone (2026)» (17 dic 2026), solo EN.

Termino: «bible lock screen» (sugerencias de busqueda de la App Store, EE. UU., 17 dic 2026). App nuestra: Bible Videos (id 6833978906).
Misma estructura que posts_dec16.py, pero sin columna de valoraciones. Datos de la competencia: fichas de la App Store de EE. UU. y servicio lookup, leidos el 17 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup).
"""
import html
import json
import re

ISO = "2026-12-17"
DATE = "17 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

BV_URL = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906"
BV_PAGE = '<a href="../apps/bible-videos.html">page on this site</a>'
BV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.biblevideo&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-bible-lock-screen-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "bw": app("Bible Widget", "6468968478", "bible-widget"),
    "dbv": app("Daily Bible Verse Widget", "6739746345", "daily-bible-verse-widget"),
    "bc": app("Bible Chat: Daily Devotional", "6448849666", "bible-chat-daily-devotional"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
    "bws": app("Bible Widgets: Verses & Prayer", "6745089450", "bible-widgets-verses-prayer"),
}
# Rivales: el nombre de la tabla enlaza a su web oficial (sellerUrl del lookup de iTunes); Bible Widgets no tiene, va su ficha sin etiqueta.
OFFICIAL = {
    "bw": "https://www.biblewidget.org/",
    "dbv": "https://www.dailybibleversewidget.com/",
    "bc": "https://thebiblechat.com",
}

SRC_INTRO = "Each app's official site, and its listing on the US App Store and the App Store lookup service, read on 17 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-bible-lock-screen-apps-iphone",
    h1="Best Bible Lock Screen Apps for iPhone (2026)",
    section="Bible",
    desc="Five Bible lock screen apps for iPhone compared from their US App Store pages on 17 December 2026: Bible Widget, Daily Bible Verse Widget, Bible Chat, Bible Videos and Bible Widgets, with what each says about Lock Screen widgets, verses, audio and price.",
    stand="Five iPhone apps that put a Bible verse on your Lock Screen, compared from their App Store listings: widgets, themes, prayers, audio and price.",
    short=("<strong>Short answer: Bible Widget is the pick for a verse on the Lock Screen with a choice of themes and topics, Daily Bible Verse Widget keeps it simple with one verse a day and a favorite you set, and Bible Widgets: Verses & Prayer adds prayers to the widgets. "
           "Bible Chat has a verse widget inside a larger devotional app, and Bible Videos has a Lock Screen widget with a play button for a spoken devotion.</strong>"),
    note=("Checked on 17 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score, and it is not ordered by rating."),
    order=["bw", "dbv", "bws", "bc", "bv"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "bw": ("A verse on the Home and Lock Screen with themes, topics and a prayer for each verse", "Free to download; no plan price in the listing text", "12 Dec 2026"),
        "dbv": ("One verse a day, or a favorite you pick, on the Home or Lock Screen", "Free to download; no plan price in the listing text", "2 Nov 2026"),
        "bws": ("Verses and prayers on the Home and Lock Screens, customizable", "Free to download; no plan price in the listing text", "16 Dec 2026"),
        "bc": ("A verse widget inside a devotional, prayer and chat app", "Free to download; the listing states a weekly plan at $4.99 after a 7-day trial", "15 Dec 2026"),
        "bv": ("A Lock Screen verse widget with a play button for a spoken devotion", "Free to download; the listing says the widgets are free and Premium unlocks every video and audio", "24 Nov 2026"),
    },
    secs={
        "bw": ("Bible Widget: themes, topics and a prayer for every verse",
               ["The listing says it puts a verse on your Home Screen and Lock Screen, with a Home Screen widget on a background you choose and Lock Screen widgets, including one with larger text. "
                "A new verse can arrive several times a day or once a day, and tapping the widget opens the verse in the app. It lists themes (nature, textures, seasons, artwork) and topics such as love, faith, hope and peace, plus an explanation, a devotional and a prayer for each verse. Version 2.1.9, updated 12 December 2026, iOS 17.0 or later.",
                "Limits: the listing gives no price for any paid part. Suits: people who want to choose how the verse looks on the lock screen."]),
        "dbv": ("Daily Bible Verse Widget: one verse, kept simple",
                ["The listing says you get a fresh verse every day, can set a favorite verse to display any time, and have Home and Lock Screen widgets. You can also share verses by text, social media or messaging apps. Version 2.2.2, updated 2 November 2026, iOS 18.0 or later.",
                 "Limits: the listing is short and does not say what the Lock Screen widget looks like or whether anything is paid, and it needs iOS 18.0. Suits: people who want a plain daily verse and nothing else."]),
        "bws": ("Bible Widgets: Verses & Prayer: verses and prayers on every unlock",
                ["The listing says it delivers Scripture and prayers to your Home and Lock Screens, with fully customizable widgets, a new verse each morning and quotes through the day. "
                 "Version 7.14.1, updated 16 December 2026, iOS 18.0 or later.",
                 "Limits: the listing gives no seller website and no plan price, and it needs iOS 18.0. Suits: people who want prayers as well as verses in the widget."]),
        "bc": ("Bible Chat: a verse widget inside a devotional app",
               ["The listing describes a wider app for Bible reading, prayer and Christian community, with a Daily Plan and a chat feature. Among its features it lists a Bible verse widget that shows a new verse every day on your Lock Screen or Home Screen, and says Premium gives exclusive designs for the Daily Prayer Widgets. "
                "It states a free 7-day trial and then a weekly plan at $4.99. Version 6.0.1, updated 15 December 2026, iOS 17.0 or later.",
                "Limits: the widget is one feature among many and the listing leads with a subscription. Suits: people who want devotionals and prayer, with a widget on the side."]),
        "bv": ("Bible Videos: Audio & Prayer: a Lock Screen widget that plays",
               ["Per its App Store listing, there is a verse widget for the Home Screen and Lock Screen, with a play button for today's Daily Word, a short spoken devotion with a passage, a reflection and a prayer. "
                "Siri and Shortcuts can play today's Daily Word or a meditation, and there is a Control Center button. The listing says the widgets are free and Premium unlocks every video and audio, including the Daily Word.",
                "It also has short cinematic Bible story videos, 8 guided Christian meditations, chapters read aloud and the whole World English Bible in the app with no connection needed. Version 1.0, iOS 17.0 or later, English only.",
                "Limits: it is new and has no ratings yet, and the audio behind the play button is Premium. More on the app: " + BV_PAGE + ", also on " + BV_PLAY + ". Suits: people who want to hear the verse's devotion from the lock screen, not only read it."]),
    },
    who_h="Who should use what",
    who=[("Bible Widget", "if you want to choose the themes and topics of the verse on your lock screen."),
         ("Daily Bible Verse Widget", "if you want one plain verse a day."),
         ("Bible Widgets: Verses & Prayer", "if you want prayers in the widget as well as verses."),
         ("Bible Chat", "if you want a devotional and prayer app and a widget comes with it."),
         ("Bible Videos", "if you want a play button on the lock screen for a spoken devotion.")],
    use_h="Where a Bible lock screen app helps most",
    use=[("A verse every time you pick up the phone.", "Bible Widget lists a new verse several times a day or once a day."),
         ("Choosing what it looks like.", "Bible Widget lists themes and topics, and Bible Widgets lists customizable widgets."),
         ("Hearing it, not only reading it.", "Bible Videos lists a play button for the Daily Word, and Siri can start it."),
         ("Going deeper from the verse.", "Bible Widget lists a meaning, a devotional and a prayer for each verse.")],
    method=("We read each app's US App Store page and the App Store lookup service on 17 December 2026, and took versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests for a Bible lock screen and for Bible widgets, and kept apps whose own description says they show a Bible verse on the Lock Screen. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best Bible lock screen app for iPhone?",
          "It depends on what you want on the lock screen. Bible Widget lists themes, topics and a prayer for each verse. Daily Bible Verse Widget keeps to one verse a day. Bible Widgets: Verses & Prayer adds prayers, and Bible Videos adds a play button for a spoken devotion."),
         ("How do I put a Bible verse on my iPhone Lock Screen?",
          "Install an app that lists Lock Screen widgets, such as Bible Widget or Daily Bible Verse Widget. Then press and hold the lock screen, tap Customize, choose Lock Screen, tap the widget area and pick the app's widget. Each listing describes its own widgets."),
         ("Are there Bible lock screen apps with no subscription?",
          "The listings for Bible Widget, Daily Bible Verse Widget and Bible Widgets state no plan price. Bible Chat states a weekly plan at $4.99 after a 7-day trial, and Bible Videos says its widgets are free while Premium unlocks every video and audio."),
         ("Can a lock screen widget play audio?",
          "Bible Videos lists a play button on its widget for today's Daily Word, and Siri and Shortcuts can start it. The other listings describe verses, prayers and quotes as text."),
         ("Do these apps need an internet connection?",
          "Bible Videos says the whole World English Bible is in the app with no connection needed. The other listings do not say, so check the app before you rely on it offline.")],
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
                                                          "operatingSystem": "iOS, Android" if k in ("bv", "pv") else "iOS", "url": APPS[k][1]}}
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
