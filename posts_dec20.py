# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best World English Bible apps for iPhone (2026)» (20 dic 2026), solo EN.

Termino: «world english bible» (sugerencias de busqueda de la App Store, EE. UU., 20 dic 2026: «world english bible audio», «world english bible offline»).
App nuestra: Bible Videos: Audio & Prayer (id 6833978906). Misma estructura que posts_dec17.py, sin columna de valoraciones.
Datos de la competencia: servicio lookup de iTunes, leidos el 20 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup), tambien en JSON-LD.
"""
import html
import json
import re

ISO = "2026-12-20"
DATE = "20 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

BV_URL = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906"
BV_PAGE = '<a href="../apps/bible-videos.html">page on this site</a>'
BV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.biblevideo&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-world-english-bible-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "sw": app("SpokenWord Audio Bible", "304085181", "spokenword-audio-bible"),
    "wbo": app("WEB Bible Offline - Apocrypha", "1324797524", "web-bible-offline-apocrypha"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
    "web": app("World English Bible: WEB", "1251900790", "world-english-bible-web"),
    "weo": app("World English Bible Offline", "1483614022", "world-english-bible-offline"),
}
# Rivales: el nombre enlaza a su web oficial (sellerUrl del lookup de iTunes).
OFFICIAL = {
    "sw": "http://www.timbecca.com/",
    "wbo": "https://howtopraythescriptures.com",
    "web": "https://www.nsource.by",
    "weo": "http://www.bibleall.net",
}

SRC_INTRO = "Each app's official site, and its listing on the US App Store and the App Store lookup service, read on 20 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-world-english-bible-apps-iphone",
    h1="Best World English Bible Apps for iPhone (2026)",
    section="Bible",
    desc="Five iPhone apps for the World English Bible compared from their US App Store pages on 20 December 2026: SpokenWord Audio Bible, WEB Bible Offline, Bible Videos, World English Bible: WEB and World English Bible Offline, with what each says about audio, offline use, notes and price.",
    stand="Five iPhone apps for reading or hearing the World English Bible, compared from their App Store listings: audio, offline use, search, notes and price.",
    short=("<strong>Short answer: SpokenWord Audio Bible is the pick if you want the whole World English Bible read aloud by one person, with a sleep timer and playback speed. "
           "WEB Bible Offline - Apocrypha and World English Bible: WEB are plain offline readers with search and notes, World English Bible Offline adds reading plans, a quiz and a dictionary, "
           "and Bible Videos puts the text next to chapters read aloud, short story videos and a daily prayer.</strong>"),
    note=("Checked on 20 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score, and it is not ordered by rating."),
    order=["sw", "wbo", "bv", "web", "weo"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "sw": ("The whole World English Bible read aloud by one person, with a sleep timer and playback speed", "$0.99 on the US App Store", "3 Mar 2020"),
        "wbo": ("An offline World English Bible with daily verses, notes and highlights, plus the Apocrypha", "Free to download; no plan price in the listing text", "23 Jun 2025"),
        "bv": ("The World English Bible with chapters read aloud, short Bible story videos and a daily prayer", "Free to download; the listing says the Bible and the daily prayer are free and Premium unlocks every video and audio", "24 Nov 2026"),
        "web": ("A plain offline reader with search, adjustable font and tabs", "Free to download; no plan price in the listing text", "9 Sep 2026"),
        "weo": ("An offline reader with reading plans, a quiz, a dictionary and verse images", "Free to download; no plan price in the listing text", "16 Oct 2019"),
    },
    secs={
        "sw": ("SpokenWord Audio Bible: the whole Bible read aloud",
               ["The listing says the entire World English Bible is in audio form, read by a real person in an American accent, carefully and slowly, with no dramatic effect or background music. All the audio is embedded, so it plays without a connection. "
                "It remembers your audio position, keeps playing after the screen locks, and lets you change the playback speed without changing the voice. You can navigate by book, chapter and verse, skip back and forward, repeat playback between books, chapters or verses, set a sleep timer and read along with the scripture text in sync with the audio. "
                "It costs $0.99 on the US App Store, and the App Store shows version 13.0, last updated 3 March 2020, iOS 13.0 or later.",
                "Limits: the listing is old, and it has no widgets, notes or search in its description. Suits: people who want one steady voice for the whole Bible, for example at bedtime."]),
        "wbo": ("WEB Bible Offline - Apocrypha: an offline reader with notes",
                ["The listing describes the World English Bible as completely offline, and adds that the app is optimized for tablets with an enlarged font. "
                 "It lists a daily Bible verse each morning at a time you set, with 7am as the default, a notes section and an easy way to highlight your favorite verses. The title mentions the Apocrypha. "
                 "Version 45.0, updated 23 June 2025, iOS 13.0 or later.",
                 "Limits: the listing does not mention audio or plan prices, and it has not been updated this year. Suits: people who want a plain offline text with notes and a daily verse."]),
        "bv": ("Bible Videos: Audio & Prayer: the text with chapters read aloud",
               ["Per its App Store listing, the whole World English Bible is in the app with no connection needed: you turn the pages or scroll, jump from the index, save verses and share them as images. "
                "Under Listen it lists Bible chapters read aloud by a narrator, each with its own cover, that keep playing with the phone locked, plus 8 guided Christian meditations. Under Watch it lists Bible stories as short cinematic videos, and every day there is a verse, a short reflection and a prayer. "
                "The listing says Daily Prayer, the whole Bible and the widgets are free, and Premium unlocks every video in Watch and every audio in Listen, including the Daily Word. Version 1.0, updated 24 November 2026, iOS 17.0 or later, English only.",
                "Limits: it is new and has no ratings yet, and the audio is Premium. The listing does not say which chapters have audio. More on the app: " + BV_PAGE + ", also on " + BV_PLAY + ". Suits: people who want the text, some audio and a daily prayer in one app."]),
        "web": ("World English Bible: WEB: a plain offline reader",
                ["The listing describes the World English Bible as a free updated revision of the 1901 American Standard Version, one of the few public domain, modern-English translations of the whole Bible. "
                 "It lists working without an internet connection, search, a font you can increase or decrease and an unlimited number of tabs. Version 1.9, updated 9 September 2026, iOS 16.0 or later.",
                 "Limits: the listing does not mention audio or plan prices. Suits: people who want a clean text and search, with several passages open in tabs."]),
        "weo": ("World English Bible Offline: reading plans, a quiz and a dictionary",
                ["The listing says it holds the 66 books of the Old and New Testament on your device, so it works without a connection. "
                 "It lists a reading plan you can follow or create, a Bible quiz, categorized Bible quotes, a Bible dictionary, reading progress with a resume option, colored bookmarks and notes, and custom images of up to 10 verses to share. Version 1.0, updated 16 October 2019, iOS 8.0 or later.",
                 "Limits: the listing has not been updated since 2019, and it does not mention audio or plan prices. Suits: people who want study extras such as a quiz and a dictionary next to the text."]),
    },
    who_h="Who should use what",
    who=[("SpokenWord Audio Bible", "if you want the whole World English Bible in one steady voice with a sleep timer."),
         ("WEB Bible Offline - Apocrypha", "if you want an offline text with a daily verse, notes and the Apocrypha."),
         ("Bible Videos", "if you want the text, chapters read aloud, story videos and a daily prayer in one app."),
         ("World English Bible: WEB", "if you want a clean offline reader with search and tabs."),
         ("World English Bible Offline", "if you want reading plans, a quiz and a dictionary.")],
    use_h="Where a World English Bible app helps most",
    use=[("Listening at bedtime.", "SpokenWord Audio Bible lists a sleep timer, and Bible Videos lists chapters read aloud that keep playing with the phone locked."),
         ("Reading without a connection.", "All five say they work offline or hold the Bible on the device."),
         ("Studying a passage.", "World English Bible: WEB lists search and tabs, and World English Bible Offline lists a dictionary and reading plans."),
         ("A short daily moment.", "WEB Bible Offline lists a daily verse at a time you set, and Bible Videos lists a daily verse, reflection and prayer.")],
    method=("We read each app's US App Store page and the App Store lookup service on 20 December 2026, and took prices, versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests for the World English Bible and kept apps whose own description says they contain that translation, with an official website where the listing gives one. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the World English Bible?",
          "SpokenWord Audio Bible's listing calls it a public domain Modern English update of the American Standard Version of 1901. World English Bible: WEB's listing describes it as a free updated revision of the 1901 American Standard Version, one of the few public domain, modern-English translations of the whole Bible."),
         ("Which iPhone app reads the World English Bible aloud?",
          "SpokenWord Audio Bible lists the entire World English Bible in audio, read by one person with no background music, and Bible Videos lists chapters read aloud by a narrator. Bible Videos' listing does not say which chapters have audio."),
         ("Which World English Bible apps work offline?",
          "SpokenWord Audio Bible says the audio is embedded, WEB Bible Offline, World English Bible: WEB and World English Bible Offline say they work without an internet connection, and Bible Videos says the whole Bible is in the app with no connection needed."),
         ("Can I set a sleep timer for the Bible audio?",
          "SpokenWord Audio Bible lists a sleep timer. Bible Videos lists chapters that keep playing with the phone locked, and its listing does not mention a sleep timer."),
         ("Are World English Bible apps free?",
          "Four of the five are free to download. SpokenWord Audio Bible costs $0.99 on the US App Store. Bible Videos says the Bible, the daily prayer and the widgets are free and Premium unlocks every video and audio. The other listings do not state plan prices, so check the payment sheet in each app.")],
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
                                                          "operatingSystem": "iOS, Android" if k == "bv" else "iOS", "url": OFFICIAL.get(k, APPS[k][1])}}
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
