# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best daily Bible prayer apps for iPhone (2026)» (15 dic 2026), solo EN.

Termino: «daily bible prayer» (sugerencias de busqueda de la App Store, EE. UU., 15 dic 2026). App nuestra: Bible Videos (id 6833978906).
Misma estructura que posts_dec14.py. Datos de la competencia: fichas de la App Store de EE. UU. y servicio lookup, leidos el 15 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup).
"""
import html
import json
import re

ISO = "2026-12-15"
DATE = "15 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

BV_URL = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906"
BV_PAGE = '<a href="../apps/bible-videos.html">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "abide": app("Abide: Bible Prayer Meditation", "726031617", "abide-bible-prayer-meditation"),
    "blessed": app("Blessed - Daily Verse & Prayer", "1634567736", "blessed-daily-verse-prayer"),
    "pray": app("Pray Daily - KJV Bible & Verse", "6476599889", "pray-daily-kjv-bible-verse"),
    "dp": app("Daily Prayer App", "1437016829", "daily-prayer-app"),
    "ai": app("Daily Bible Verse & Prayer AI", "6758070312", "daily-bible-verse-prayer-ai"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
}
# Rivales: el nombre de la tabla enlaza a su web oficial (sellerUrl del lookup de iTunes), no a la ficha.
OFFICIAL = {
    "abide": "https://abide.com/",
    "blessed": "https://blessedapp.com",
    "pray": "https://www.woombit.com",
    "dp": "http://dailyprayer.church",
    "ai": "https://prettyboamedia.com/",
}

SRC_INTRO = "App Store pages (US store) and the App Store lookup service, all read on 15 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-daily-bible-prayer-apps-iphone",
    h1="Best Daily Bible Prayer Apps for iPhone (2026)",
    section="Bible",
    desc="Six daily Bible prayer apps for iPhone compared from their US App Store pages on 15 December 2026: Abide, Blessed, Pray Daily, Daily Prayer App, Daily Bible Verse & Prayer AI and Bible Videos, with what each says about daily verses, prayers, audio and price.",
    stand="Six apps that give you a Bible verse and a prayer every day, compared from their App Store listings: guided meditations, morning and night routines, liturgical prayer times and spoken devotions.",
    short=("<strong>Short answer: Abide (about 122,000 ratings) and Blessed (about 104,000 ratings) are the most-rated daily prayer apps, Abide with a large library of Bible meditations and Blessed with a personalized morning blessing and a night prayer. "
           "Pray Daily adds a KJV Bible with audio and an AI chat, Daily Prayer App follows the Anglican Daily Office with four prayer times a day, Daily Bible Verse &amp; Prayer AI writes a verse, prayer and reflection around your topics, and Bible Videos gives you a verse, a short reflection and a prayer you finish by holding to say Amen.</strong>"),
    note=("Checked on 15 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is ordered by number of ratings, most first, and the apps with none yet go last. It is not a score."),
    order=["abide", "blessed", "pray", "dp", "ai", "bv"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "US ratings (count)"),
    rows={
        "abide": ("Guided Christian meditations and Bible audio, from two minutes", "Free to download; a yearly subscription unlocks the rest (price not in the listing text)", "about 122,000"),
        "blessed": ("A morning blessing, a daily verse with prayer and a night prayer", "Free to download; 1-week or annual Premium (prices not in the listing text)", "about 104,000"),
        "pray": ("A KJV Bible with a daily prayer verse, audio and offline reading", "Free to download; VIP weekly $1.99, monthly $4.99 or yearly $29.99, with a 3-day trial (per its listing)", "about 29,000"),
        "dp": ("Four set prayer times a day from the Anglican Daily Office", "Free to download; the listing mentions no paid plan", "about 1,600"),
        "ai": ("A verse, a prayer and a reflection shaped around your topics", "Free to download; Bible Pro subscription (price not in the listing text)", "about 1,300"),
        "bv": ("A daily verse, reflection and prayer, plus a spoken Daily Word", "Free to download; the listing says Daily Prayer and the whole Bible are free and Premium unlocks every video and audio", "none yet"),
    },
    secs={
        "abide": ("Abide: the largest library of Bible meditations",
                  ["The listing describes a Christian meditation app with more than 2,000 meditations, more than 365 bedtime stories, more than 50 Bible book audio guides and audio of all chapters of the NIV Bible. "
                   "It says sessions fit two minutes or fifteen, and the themes run from anxiety and trust to healing and worship. A yearly subscription unlocks exclusive content such as the sleep stories, audio guides and more than 500 music tracks. About 122,000 ratings, updated 8 December 2026, iOS 15.0 or later.",
                   "Limits: it is built around meditation and sleep audio more than a short daily prayer, and the subscription price is not in the listing text. Suits: people who want a deep library to pray and rest with."]),
        "blessed": ("Blessed: a morning, noon and night routine",
                    ["The listing describes four steps: a personalized morning blessing that matches how you feel with a Bible verse and a prayer, a daily verse with a guided prayer, a night prayer with an evening Scripture, and daily live streams. "
                     "It also lists an audio Bible, a verse widget, a community where you can comment and curated audio plans. Premium is a 1-week or annual subscription. About 104,000 ratings, updated 15 December 2026, iOS 15.0 or later.",
                     "Limits: the Premium prices are not in the listing text. Suits: people who want a set daily rhythm with a prayer for the morning and the evening."]),
        "pray": ("Pray Daily: scripture, prayer and an AI chat in one",
                 ["The listing says it combines a daily prayer verse each morning and night with a KJV Bible you can highlight and annotate, Bible audio, offline reading and an AI chat it calls the AI Priest. "
                  "It states VIP Membership at $1.99 a week, $4.99 a month or $29.99 a year, with a 3-day free trial. About 29,000 ratings, updated 21 September 2026, iOS 13.0 or later.",
                  "Limits: it is the KJV text and the AI chat is not a substitute for a pastor. Suits: people who want a Bible reader and a daily prayer in one place."]),
        "dp": ("Daily Prayer App: the Daily Office, four times a day",
               ["The listing describes an ad-free app built on the Anglican rhythms of the Book of Common Prayer, with prayer and scripture reading in the morning, midday, evening and late evening. "
                "All referenced scripture is included in the ESV and can be read aloud, you can set a notification for each prayer time, and the readings come from the Daily Office Lectionary. About 1,600 ratings, last updated 17 March 2025, iOS 13.4 or later.",
                "Limits: its last update is older than the other apps here, and the content follows Anglican liturgy. Suits: people who want fixed times and liturgical prayer."]),
        "ai": ("Daily Bible Verse & Prayer AI: a verse, prayer and reflection for your topics",
               ["The listing says it gives you a personalized verse, prayer and reflection each day, shaped around your faith, your preferred Bible version and the topics on your heart. "
                "It lists a chat to ask about any verse or situation, an audio Bible and guided prayers. The Bible Pro subscription unlocks unlimited AI chat, no ads and full guided devotions and prayers. About 1,300 ratings, updated 15 October 2026, iOS 16.0 or later.",
                "Limits: much of it is behind Bible Pro and the price is not in the listing text. Suits: people who want a prayer written around what they are going through."]),
        "bv": ("Bible Videos: Audio & Prayer: a verse, a reflection and a prayer you finish with Amen",
               ["Per its App Store listing, every day brings a verse, a short reflection and a prayer, and when you finish you hold to say Amen, with the days you prayed shown on a calendar. "
                "It also lists a Daily Word, a short spoken devotion read aloud every morning with a notification, a verse widget with a play button, Siri and Shortcuts, and a Control Center button. "
                "Besides prayer it has short cinematic Bible story videos, 8 guided Christian meditations, Bible chapters read aloud and the whole World English Bible with no connection needed.",
                "Limits: it is new and has no ratings yet, it is in English only, and the listing says Premium unlocks every video and audio. The Daily Prayer, the whole Bible and the widgets are free to use, per the listing. More on the app: " + BV_PAGE + ". Suits: a short daily verse and prayer, with audio and story videos when you want more."]),
    },
    who_h="Who should use what",
    who=[("Abide", "if you want a big library of Bible meditations and sleep audio."),
         ("Blessed", "if you want a morning blessing, a daily verse and a night prayer."),
         ("Pray Daily", "if you want a KJV Bible with a daily prayer verse and an AI chat."),
         ("Daily Prayer App", "if you want set prayer times from the Anglican Daily Office."),
         ("Daily Bible Verse & Prayer AI", "if you want a prayer written around your own topics."),
         ("Bible Videos", "if you want a short verse and prayer you finish with Amen, plus a spoken daily devotion.")],
    use_h="Where a daily prayer app helps most",
    use=[("Starting the morning.", "Blessed, Pray Daily and Bible Videos list a daily verse with a prayer."),
         ("Ending the day.", "Blessed lists a night prayer and Abide lists sleep stories and meditations."),
         ("A set rhythm.", "Daily Prayer App lists four prayer times a day with a notification for each."),
         ("Listening instead of reading.", "Abide, Blessed, Pray Daily, Daily Bible Verse &amp; Prayer AI and Bible Videos list audio.")],
    method=("We read each app's US App Store page and the App Store lookup service on 15 December 2026, and took rating counts, versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests for a daily Bible prayer and kept apps whose own description says they give a daily prayer with scripture. "
            "We did not install or test any app, so what each does is what its listing says. Rating counts are rounded. Prices are only those the listing text states."),
    faq=[("What is the best daily Bible prayer app for iPhone?",
          "It depends on how you pray. Abide has the most ratings, about 122,000 ratings, and the largest library of Bible meditations. Blessed has about 104,000 ratings and gives a morning blessing, a daily verse and a night prayer. Daily Prayer App follows set times from the Anglican Daily Office."),
         ("Is there a daily Bible prayer app with audio?",
          "Abide lists audio of every NIV chapter and meditations, Blessed lists an audio Bible, Pray Daily lists Bible audio, Daily Bible Verse &amp; Prayer AI lists verses and guided prayers to listen to, and Bible Videos lists a spoken Daily Word and Bible chapters read aloud."),
         ("Which daily prayer apps work offline?",
          "Pray Daily's listing says scriptures work even without an internet connection, and Bible Videos says the whole World English Bible is in the app with no connection needed. The other listings do not say, so check before you rely on them."),
         ("Do daily Bible prayer apps cost money?",
          "All six are free to download. Pray Daily states VIP at $1.99 a week, $4.99 a month or $29.99 a year with a 3-day trial. Abide, Blessed and Daily Bible Verse &amp; Prayer AI list subscriptions without prices in their text, and Bible Videos says Daily Prayer and the whole Bible are free with Premium unlocking videos and audio."),
         ("Is there a daily prayer app that follows a liturgy?",
          "Daily Prayer App is built on the Anglican Daily Office and the Book of Common Prayer, with readings from the Daily Office Lectionary at four times a day.")],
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
    src = "".join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>\n' % (APPS[k][1], E(APPS[k][0])) for k in c["order"])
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
