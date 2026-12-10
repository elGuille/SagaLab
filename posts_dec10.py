# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best Bible meditation apps for iPhone (2026)» (10 dic 2026), solo EN.

Termino: «bible meditation» (sugerencias de busqueda de la App Store, EE. UU., 10 dic 2026). App nuestra: Bible Videos (id 6833978906).
Misma estructura que posts_dec09.py. Datos de la competencia: fichas de la App Store de EE. UU. y servicio lookup, leidos el 10 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas.
"""
import html
import json
import re

ISO = "2026-12-10"
DATE = "10 December 2026"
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
    "hallow": app("Hallow: Prayer & Meditation", "1405323394", "hallow-prayer-meditation"),
    "glorify": app("Glorify: Devotional & Prayer", "1490587079", "glorify-devotional-prayer"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
    "soulspace": app("Soulspace: Bible Meditation", "1474323716", "soulspace-bible-meditation"),
    "soultime": app("Soultime Christian Meditation", "1369059690", "soultime-christian-meditation"),
}

NO_RATING = "none yet"
SRC_INTRO = "App Store pages (US store) and the App Store lookup service, all read on 10 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-bible-meditation-apps-iphone",
    h1="Best Bible Meditation Apps for iPhone (2026)",
    section="Bible",
    desc="Six Christian and Bible meditation apps for iPhone compared from their US App Store pages on 10 December 2026: Abide, Hallow, Glorify, Bible Videos, Soulspace and Soultime, with what is free, what needs a subscription, and the limits of each.",
    stand="Six apps for guided Christian meditation on iPhone, compared from their App Store listings: what each offers, what is free, and who it suits.",
    short=("<strong>Short answer: Abide is the biggest library of Bible-based meditations and sleep stories (2,000+ meditations per its listing), Hallow leads for Catholic prayer and the Rosary, "
           "and Glorify pairs meditation with a daily devotional. For a short daily meditation with a verse and a prayer, Bible Videos has 8 guided meditations, one for each feeling.</strong>"),
    note=("Checked on 10 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The order is not a score."),
    order=["abide", "hallow", "glorify", "bv", "soulspace", "soultime"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "US ratings (count)"),
    rows={
        "abide": ("The largest library of Bible-based meditations and sleep stories", "Free to download; a yearly subscription unlocks sleep stories and music", "122,264"),
        "hallow": ("Audio-guided prayer and meditation with a Catholic focus", "Free to download; $9.99 a month or $69.99 a year", "392,211"),
        "glorify": ("A daily devotional that ends in guided meditation", "Free to download; auto-renewing subscription, price not in the listing text", "102,050"),
        "bv": ("8 short guided meditations, one for each feeling, plus a spoken daily devotion", "Free to download; Premium unlocks every audio (listing: $29.99 a year or $9.99 a week)", NO_RATING),
        "soulspace": ("A daily 5-minute meditation with a Holy Spirit focus", "Free to download; Soulspace Plus at $37 a year", "4,840"),
        "soultime": ("250+ meditations for anxiety, sleep and stress, with mood tracking", "Free to download; annual subscription, price not in the listing text", "5,378"),
    },
    secs={
        "abide": ("Abide: the biggest library",
                  ["Its listing describes 2,000+ meditations, 365+ bedtime stories, kids' Bible stories, 50+ Bible book audio guides and audio of all chapters of the NIV Bible. Content is grouped by themes such as anxiety, trust and healing, "
                   "and sessions run from two to fifteen minutes. It has about 122,000 ratings on the US store.",
                   "Limits: a yearly subscription adds the 365+ sleep stories and 500+ music tracks, according to the listing. "
                   "Suits: people who want a lot to choose from, especially for sleep."]),
        "hallow": ("Hallow: guided prayer, with a Catholic focus",
                   ["The listing says it has over 10,000 sessions on contemplative prayer, Christian meditation, Catholic Bible readings and music. Daily prayers include Lectio Divina, the Rosary and the Divine Mercy Chaplet, "
                    "and it lists Night Prayer and sleep Bible stories. It has about 392,000 ratings on the US store, the most on this list.",
                    "Limits: its content leans Catholic. The listing says daily prayers, including the Rosary, are free, and the full app costs $9.99 a month or $69.99 a year. "
                    "Suits: Catholic readers, and anyone who wants audio-guided prayer."]),
        "glorify": ("Glorify: meditation inside a daily routine",
                    ["The listing describes a quiet-time routine of a quote, a Bible passage and a devotional, then a Daily Walk with God, a virtual walk meditating on the Word. It also lists sleep and calming meditations, "
                     "Christian courses, Bible translations including the KJV, a journal and worship music. About 102,000 ratings.",
                     "Limits: it is a subscription app and the listing text we read does not state the prices, so check the payment sheet. "
                     "Suits: people who want meditation as one part of a daily devotional."]),
        "bv": ("Bible Videos: Audio & Prayer: short meditations and a daily word",
               ["Per its App Store listing, there are 8 guided Christian meditations, one for each feeling, and Bible chapters read aloud by a narrator. "
                "The Daily Word is a short spoken devotion every morning, with a passage, a reflection and a prayer, and audio keeps playing with the phone locked. "
                "The whole World English Bible is in the app, readable without a connection. A widget has a play button for today's Daily Word, and Siri and Shortcuts can start a meditation.",
                "Limits: it was released on 24 November 2026 and has no ratings yet. It is in English only. "
                "Premium unlocks every video and audio, including the meditations and the Daily Word, while the daily prayer, the Bible text and the widgets are free. "
                "The listing does not mention sleep timers or a large library. More on the app: " + BV_PAGE + ". Suits: a short daily meditation tied to a verse and a prayer."]),
        "soulspace": ("Soulspace: a short daily meditation",
                      ["The listing says the free version has a daily 5-minute guided meditation and no ads, and Soulspace Plus at $37 a year adds 300+ meditations. "
                       "Its content has a Holy Spirit focus, which the listing states directly. About 4,800 ratings.",
                       "Limits: the focus is specific, so read the listing to see if it fits your tradition. Suits: a free daily five minutes."]),
        "soultime": ("Soultime: meditations with mood tracking",
                     ["The listing says it has more than 250 meditations for anxiety, sleep and stress, a mood checker with stats over time, and a feature that lets you invite up to 5 friends. "
                      "It says an AI feature can suggest Bible verses and guided meditations for your mood. About 5,400 ratings.",
                      "Limits: it offers an annual subscription, and the last update was on 6 September 2026, the oldest on this list. "
                      "Suits: people who want to track how they feel next to the meditation."]),
    },
    who_h="Who should use what",
    who=[("Abide", "if you want the most to choose from, including bedtime stories."),
         ("Hallow", "if you are Catholic or want audio-guided prayer like the Rosary."),
         ("Glorify", "if you want a daily devotional that ends in meditation."),
         ("Bible Videos", "if you want one short meditation or spoken devotion a day with a verse and a prayer, in English."),
         ("Soulspace", "if you want a free five-minute daily meditation."),
         ("Soultime", "if you want meditation with mood tracking.")],
    use_h="Where Bible meditation helps most",
    use=[("Mornings.", "A five-minute start: Soulspace lists a daily 5-minute meditation and Bible Videos a spoken Daily Word with a notification."),
         ("Bedtime.", "Abide lists 365+ bedtime stories, Hallow lists Night Prayer and sleep Bible stories, and Glorify lists sleep and calming meditations."),
         ("Anxious days.", "Abide groups content by themes such as anxiety, Soultime lists meditations for anxiety, and Bible Videos has one guided meditation for each feeling."),
         ("Reading as well.", "If you are new to the Bible, see our <a href=\"best-bible-apps-for-beginners.html\">Bible apps for beginners</a> guide for a first-month reading plan.")],
    method=("We read each app's US App Store page and the App Store lookup service on 10 December 2026, and took rating counts, versions and update dates from them. "
            "We searched the store for Bible meditation apps, kept apps whose own description is mainly about Christian meditation, and left out other apps with similar names. "
            "We did not install or test any app. Rating counts are rounded. Prices are only those the listing text states."),
    faq=[("What is the best Bible meditation app for iPhone?",
          "It depends on what you want. Abide has the largest library, with 2,000+ meditations per its listing. Hallow is the choice for Catholic prayer. Glorify combines meditation with a daily devotional. "
          "Bible Videos has 8 guided meditations, one for each feeling, and no ratings yet."),
         ("Is there a free Bible meditation app?",
          "Several are free to download, with limits. Soulspace's listing says its daily 5-minute meditation is free. Hallow says its daily prayers, including the Rosary, are free. In Bible Videos the daily prayer, the Bible text and the widgets are free, and Premium unlocks the audio."),
         ("Which apps help you fall asleep with Bible stories?",
          "Abide lists 365+ bedtime stories, Hallow lists sleep Bible stories and Night Prayer, and Glorify lists sleep and calming meditations. Soultime lists meditations for sleep."),
         ("What is Christian meditation?",
          "Hallow's listing describes it as being comfortable in silence, with the goal of lifting your heart and mind to God and listening to Him, unlike mindfulness meditation. Soultime's listing points to Genesis 24:63, Psalm 19:14 and Philippians 4:8."),
         ("Which of these apps work in English only?",
          "Bible Videos: Audio & Prayer is in English only, according to its listing. Check the other listings for languages before you download.")],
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
        rows += "<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>\n" % (
            i, '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, E(name)), E(best), E(price), E(rating))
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
