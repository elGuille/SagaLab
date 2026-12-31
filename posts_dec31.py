# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best Bible Sleep Apps for iPhone (2026)» (31 dic 2026), solo EN.

Termino: «bible sleep» (sugerencias de busqueda de la App Store, EE. UU., 31 dic 2026; variantes: bible sleep meditation, bible sleep stories, bible sleep kjv). App nuestra: Bible Videos: Audio & Prayer (id 6833978906).
Angulo propio: escuchar la Biblia o meditaciones al acostarse. Distinto de best-audio-bible-apps, best-bible-meditation-apps y best-daily-bible-prayer-apps.
Datos de la competencia: servicio lookup de iTunes, leidos el 31 dic 2026. Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas.
Los rivales con web de producto propia (sellerUrl) enlazan a ella; los demas, a su ficha de la App Store.
"""
import html
import json
import re

ISO = "2026-12-31"
DATE = "31 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

BV_URL = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906?pt=118348020&ct=aisagalab-bible-sleep"
BV_PAGE = '<a href="../apps/bible-videos.html">page on this site</a>'
BV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.biblevideo&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-bible-sleep-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "ha": app("Hallow: Prayer & Meditation", "1405323394", "hallow-prayer-meditation"),
    "ab": app("Abide: Bible Prayer Meditation", "726031617", "abide-bible-prayer-meditation"),
    "dw": app("Dwell: Audio Bible", "1343917374", "dwell-audio-bible"),
    "ng": app("NightGrace: Sleep & Podcasts", "6755228595", "nightgrace-sleep-podcasts"),
    "bb": app("Bedtime Bible: Christian Sleep", "1672878800", "bedtime-bible-christian-sleep"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
}
OFFICIAL = {
    "ha": "https://hallow.com",
    "ab": "https://abide.com/",
    "dw": "https://dwellapp.io",
    "ng": "https://www.blessedid.com/#/night-grace",
    "bb": "https://bedtime.bible",
}

SRC_INTRO = "Each app's listing on the US App Store and the App Store lookup service, read on 31 December 2026, plus the official site where the listing names one:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-bible-sleep-apps-iphone",
    h1="Best Bible Sleep Apps for iPhone (2026)",
    section="Faith",
    desc="Six iPhone apps for falling asleep to Scripture compared from their US App Store pages on 31 December 2026: Hallow, Abide, Dwell, NightGrace, Bedtime Bible and Bible Videos, with what each listing says about bedtime readings, stories, meditations and price.",
    stand="Six iPhone apps for winding down with the Bible, compared from their App Store listings: what you hear at bedtime, how it ends and what it costs.",
    short=("<strong>Short answer: for a nightly Bible chapter followed by a prayer and a sleep sound, Bedtime Bible; for bedtime stories rooted in Scripture, Abide; for a full audio Bible with a free trial, Dwell; and for Catholic night prayer and Bible stories, Hallow.</strong> "
           "NightGrace is a faith-inspired sleep app with sounds, podcasts and night Bible readings, and Bible Videos has narrated Bible chapters and guided meditations without a sleep feature of its own."),
    note=("Checked on 31 December 2026 from each app's US App Store page and the App Store lookup service. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is ordered by number of ratings, highest first."),
    order=["ha", "ab", "dw", "ng", "bb", "bv"],
    th=("#", "App", "At bedtime, per its listing", "Price (from its listing)", "Rating, version and last update (checked 31 Dec 2026)"),
    rows={
        "ha": ("Sleep Bible stories, Night Prayer from the Liturgy of the Hours and Catholic Bible readings, among 10,000+ prayer sessions", "Free daily prayers and a 9-day intro challenge; full access $9.99 a month or $69.99 a year (US)", "4.9 (about 396,000 ratings), v13.17.0, 15 Dec 2026"),
        "ab": ("365+ bedtime stories rooted in Scripture, 2,000+ meditations, NIV chapter audio and 500+ music tracks", "Free to download; yearly subscription with a free trial, price not in the listing text", "4.9 (about 122,400 ratings), v3.100.1, 15 Dec 2026"),
        "dw": ("An audio Bible with 20+ voices and 14 translations, read-along text, listening plans, devotionals and prayers; the listing names falling asleep as one use", "7-day free trial, then Solo $59.99 a year or $9.99 a month (US)", "4.9 (about 89,700 ratings), v2026.12.2, 25 Dec 2026"),
        "ng": ("Sleep plans with sounds and music, faith-inspired meditations and podcasts, Bible reading for night, a sleep calendar", "Free to download; no plan price in the listing text", "4.9 (about 7,100 ratings), v1.5.9, 31 Dec 2026"),
        "bb": ("A Bible chapter, a short reflection, a prayer and then a sleep sound you choose; a devotional chapter in the morning", "Free to download; no plan price in the listing text", "4.8 (about 3,500 ratings), v5.2, 29 Nov 2026"),
        "bv": ("Bible chapters read aloud by a narrator and eight guided Christian meditations, with the phone locked; no sleep timer or sleep sounds listed", "Daily Prayer, the whole Bible and widgets free; Premium unlocks all videos and audios, price shown before you confirm", "No ratings yet, v1.0.5, 26 Dec 2026"),
    },
    secs={
        "ha": ("Hallow: Catholic night prayer and Bible stories",
               ["The listing describes Hallow as a Christian prayer app with audio-guided sessions, over 10,000 of them, covering contemplative prayer, meditation, Catholic Bible readings and music. For sleep it names Sleep Bible Stories: Night Prayer from the Liturgy of the Hours and Catholic Bible stories read by actors and priests it names.",
                "It also lists the Rosary, the Ignatian Examen and Lectio Divina. The listing says daily prayers, including the rosary, and a 9-day intro challenge are free, and that full access is $9.99 a month or $69.99 a year for US customers. Version 13.17.0, updated 15 December 2026, iOS 16.4 or later, rated 4+, in 7 languages.",
                "Limits: it leans Catholic, and sleep is one section of a large app. Suits: people who want night prayer and Bible stories inside a wider prayer routine."]),
        "ab": ("Abide: bedtime stories and meditations rooted in Scripture",
               ["The listing says Abide has more than 2,000 meditations, 365+ bedtime stories, kids' stories, more than 50 Bible book audio guides and audio of all chapters of the NIV Bible. It describes the bedtime stories as a way to drift to sleep with God's Word, and lists over 500 relaxing music tracks as a premium feature.",
                "It sells a yearly subscription with a free trial and does not state a price in the listing text. Version 3.100.1, updated 15 December 2026, iOS 15.0 or later, rated 4+, in English and Spanish.",
                "Limits: much of the content sits behind the subscription, and the price is not in the text. Suits: people who want one bedtime story a night and a large library of meditations."]),
        "dw": ("Dwell: an audio Bible you can fall asleep to",
               ["The listing calls Dwell the audio Bible app for commuting, cooking, falling asleep or sitting in quiet. It lists 20+ voice recordings, 14 translations including ESV, NIV, NLT, KJV and NKJV, Read Along text that scrolls with the narrator, 75+ listening plans, offline downloads, devotionals, prayers, audiobooks and kids content.",
                "It offers a 7-day free trial, then Solo at $59.99 a year or $9.99 a month, with Duo and Family plans at higher prices. Version 2026.12.2, updated 25 December 2026, iOS 17.0 or later, rated 4+, English only.",
                "Limits: sleep is one use among many, and full access needs a subscription. Suits: people who want to choose a translation and narrator and let a plan play through the night."]),
        "ng": ("NightGrace: a faith-inspired sleep app",
               ["The listing says NightGrace helps you unwind with peaceful stories, meditations and gentle music, and lists sleep plans with soothing music and ambient soundscapes, faith-inspired meditations and bedtime podcasts, and Bible reading for night, where you read or listen to selected passages. It also lists dream interpretation and a sleep calendar and tracker.",
                "The listing does not state a plan price. Version 1.5.9, updated 31 December 2026, iOS 15.0 or later, rated 12+, English only, with a website at blessedid.com.",
                "Limits: the Bible is one part next to sounds and dream interpretation, and no price is stated. Suits: people who want sounds and podcasts with some Scripture at night."]),
        "bb": ("Bedtime Bible: one chapter, a reflection, a prayer, a sleep sound",
               ["The listing describes a nightly routine: you listen to a chapter of the Holy Bible, then a short reflection and a prayer, then a sleep sound of your choice, so you can finish the entire Bible one night at a time. In the morning you hear another chapter followed by a custom devotional, and it tracks your progress chapter by chapter.",
                "It also says it includes Bible Chat, which it calls the original Bible AI. The listing does not state a plan price. Version 5.2, updated 29 November 2026, iOS 26.0 or later, rated 12+, English only.",
                "Limits: it needs a very recent iOS, and no price is in the text. Suits: people who want a fixed bedtime routine built around reading through the Bible."]),
        "bv": ("Bible Videos: Audio & Prayer: narrated chapters and meditations, no sleep feature",
               ["Per its App Store listing, Listen has eight guided Christian meditations, one for each feeling, and Bible chapters read aloud by a narrator, each with its own cover, and you can keep listening with your phone locked. Each day there is a verse, a short reflection and a prayer, and Daily Word is a short spoken devotion every morning. Read holds the whole World English Bible with no connection needed, and Watch has short cinematic Bible story videos.",
                "The listing says Daily Prayer, the whole Bible and the widgets are free, and Premium unlocks every video in Watch and every audio in Listen, with the price shown before you confirm. Version 1.0.5, updated 26 December 2026, iOS 17.0 or later, rated 12+. It is listed in nine languages and has no ratings yet.",
                "Limits: the listing does not mention sleep, a sleep timer or sleep sounds, and the audios sit in Premium. More on the app: " + BV_PAGE + ", also on " + BV_PLAY + ". Suits: people who want a narrated chapter or a short meditation to listen to before bed, and also a daily prayer and Bible videos in the same app."]),
    },
    who_h="Which one fits which kind of bedtime",
    who=[("Bedtime Bible", "if you want a fixed routine of a chapter, a prayer and a sleep sound each night."),
         ("Abide", "if you want a different bedtime story rooted in Scripture every night."),
         ("Dwell", "if you want to pick a translation and narrator and keep a listening plan going."),
         ("Hallow", "if you want Catholic night prayer and Bible stories."),
         ("NightGrace", "if you want sleep sounds and podcasts with some Scripture."),
         ("Bible Videos", "if you want a narrated chapter or meditation plus a daily prayer, with no sleep sounds.")],
    use_h="Where Bible sleep apps help most",
    use=[("Winding down with Scripture instead of a screen.", "Bedtime Bible, Abide and Dwell list audio you can play with the phone locked or set down."),
         ("Reading through the whole Bible slowly.", "Bedtime Bible says you can finish the entire Bible one night at a time, and Dwell lists 75+ listening plans."),
         ("A story to fall asleep to.", "Abide lists 365+ bedtime stories and Hallow lists Sleep Bible Stories."),
         ("A choice of translation.", "Dwell lists 14 translations, including KJV and NIV.")],
    method=("We read each app's US App Store page and the App Store lookup service on 31 December 2026, and took versions, ratings and update dates from them. "
            "We searched the store for the phrase the App Store suggests, bible sleep, and kept apps whose own description presents the Bible, prayer or Bible stories as a way to wind down or fall asleep, plus Bible Videos. "
            "Rankings of audio Bibles, Bible meditation and daily prayer are separate lists on this site. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best Bible sleep app for iPhone?",
          "It depends on how you like to wind down. Bedtime Bible lists a nightly chapter, reflection, prayer and sleep sound, Abide lists 365+ bedtime stories, Dwell lists an audio Bible with 14 translations, and Hallow lists Sleep Bible Stories and Night Prayer."),
         ("Is there a free Bible sleep app?",
          "Hallow says its daily prayers and a 9-day intro challenge are free, and Dwell offers a 7-day free trial. Bible Videos says Daily Prayer, the whole Bible and widgets are free, with narrated audios in Premium. Abide offers a free trial on its yearly plan. Check each payment sheet before you subscribe."),
         ("Can I listen to the Bible while the phone is locked?",
          "Bible Videos says you can keep listening with your phone locked. The other listings describe audio you play at bedtime, but we did not test how each behaves with the screen off."),
         ("Which Bible sleep apps let me choose the translation?",
          "Dwell lists 14 translations, including ESV, NIV, NLT, KJV, CSB, NKJV and NASB. Abide lists audio of all chapters of the NIV Bible, and Bible Videos has the World English Bible."),
         ("Does listening to Scripture at night help you sleep?",
          "The listings say it does, with testimonials in some, but we did not test the apps and these are the publishers' claims. If you struggle with sleep, a doctor is the right person to ask.")],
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
