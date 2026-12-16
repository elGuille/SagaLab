# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best Bible podcast apps for iPhone (2026)» (16 dic 2026), solo EN.

Termino: «bible podcast» (sugerencias de busqueda de la App Store, EE. UU., 16 dic 2026). App nuestra: Bible Videos (id 6833978906).
Misma estructura que posts_dec15.py, pero sin columna de valoraciones. Datos de la competencia: fichas de la App Store de EE. UU. y servicio lookup, leidos el 16 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup).
"""
import html
import json
import re

ISO = "2026-12-16"
DATE = "16 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

BV_URL = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906"
BV_PAGE = '<a href="../apps/bible-videos.html">page on this site</a>'
BV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.biblevideo&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-bible-podcast-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "bp": app("BibleProject", "1523687027", "bibleproject"),
    "dab": app("Daily Audio Bible Mobile App", "1215838266", "daily-audio-bible-mobile-app"),
    "dwell": app("Dwell: Audio Bible", "1343917374", "dwell-audio-bible"),
    "one": app("OnePlace: Christian Podcasts", "354975208", "oneplace-christian-podcasts"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
    "bpp": app("Bible Podcast Player", "1518953311", "bible-podcast-player"),
}
# Rivales: el nombre de la tabla enlaza a su web oficial (sellerUrl del lookup de iTunes), no a la ficha.
OFFICIAL = {
    "bp": "https://bibleproject.com/",
    "dab": "https://www.dailyaudiobible.com",
    "dwell": "https://dwellapp.io",
    "one": "https://www.oneplace.com/",
    "bpp": "https://lamhuynh.web.app/bibleproject",
}

SRC_INTRO = "Each app's official site, and its listing on the US App Store and the App Store lookup service, read on 16 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-bible-podcast-apps-iphone",
    h1="Best Bible Podcast Apps for iPhone (2026)",
    section="Bible",
    desc="Six Bible podcast apps for iPhone compared from their US App Store pages on 16 December 2026: BibleProject, Daily Audio Bible, Dwell, OnePlace, Bible Videos and Bible Podcast Player, with what each says about episodes, daily listening, offline use and price.",
    stand="Six iPhone apps for listening to the Bible and Bible teaching every day, compared from their App Store listings: podcasts, a daily audio Bible, sermons, spoken devotions and a podcast player.",
    short=("<strong>Short answer: BibleProject is the pick for Bible podcasts and videos with no subscription, Daily Audio Bible reads the Bible aloud every day with a community, Dwell is the audio Bible with narrators, listening plans and a sleep mode, and OnePlace carries Christian broadcast ministries and sermons. "
           "Bible Videos gives you a short spoken devotion every morning, and Bible Podcast Player searches podcasts for you and plays them one after another.</strong>"),
    note=("Checked on 16 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score, and it is not ordered by rating."),
    order=["bp", "dab", "dwell", "one", "bv", "bpp"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "bp": ("Short Bible videos, a theology podcast and classes", "Free to download; the listing says it is all free, with no paid subscription", "13 Oct 2026"),
        "dab": ("The Bible read aloud every day, with a prayer wall and community", "Free to download; the listing mentions no paid plan", "2 Nov 2026"),
        "dwell": ("An audio Bible with 20+ voices, 14 translations and a sleep mode", "Free to download; the listing states Solo Annual $59.99 and Solo Monthly $9.99, with a 7-day trial", "19 Nov 2026"),
        "one": ("Sermons and broadcasts from more than 100 Christian ministries", "Free to download; the listing says it is ad-free at no cost to you", "17 Oct 2026"),
        "bv": ("A short spoken devotion each morning, a verse and a prayer", "Free to download; the listing says Premium unlocks every video and audio, including the Daily Word", "11 Dec 2026"),
        "bpp": ("Searching Bible podcasts and playing them in a row", "Free to download; an Ad-Free subscription, weekly or annual (price not in the listing text)", "5 Sep 2024"),
    },
    secs={
        "bp": ("BibleProject: Bible videos, a podcast and classes",
               ["The listing describes a nonprofit app with short visual explanations of each book of the Bible, a podcast of conversations between Tim and Jon about the theology of each book and its themes, and a class on Genesis, with more classes to be added. "
                "It says all of it is free and there is no paid subscription. Version 2.26, updated 13 October 2026, iOS 15.5 or later.",
                "Limits: it is a teaching resource, not a Bible reader, and it does not read Scripture aloud. Suits: people who want to understand the Bible, not only hear it."]),
        "dab": ("Daily Audio Bible: the Bible read aloud, day after day",
                ["The listing describes version 2.0 of the app, with a rebuilt player, chronological listening, favorite channels, episode downloads and a personalized listen next. "
                 "It lists a redesigned Prayer Wall, a Watch tab with vertical full-screen video, music, journaling tied to what you hear, listening progress and a prayer hotline. Version 2.0.5, updated 2 November 2026, iOS 15.0 or later.",
                 "Limits: the listing leans on community and video features more than on a single daily episode. Suits: people who want a daily listening habit with others."]),
        "dwell": ("Dwell: Audio Bible: voices, plans and a sleep mode",
                  ["The listing says the entire Bible is narrated, with more than 20 voice recordings and 14 translations, including ESV, NIV, NLT, KJV, CSB, NKJV and NASB. "
                   "It lists a Read Along view, more than 75 listening plans, offline downloads, devotionals and prayers, audiobooks, kids content, Scripture playlists and a sleep mode. "
                   "It states Solo Annual at $59.99 a year and Solo Monthly at $9.99 a month, with a 7-day trial. Version 2026.11.2, updated 19 November 2026, iOS 17.0 or later.",
                   "Limits: it is a subscription app and it needs iOS 17.0. Suits: people who want to choose the translation and the voice."]),
        "one": ("OnePlace: Christian podcasts and broadcasts",
                ["The listing describes access to thousands of episodes from more than 100 Christian ministries, on demand, with offline downloads, following your favorite shows, progress indicators and live broadcasts when available. "
                 "It names ministries such as Turning Point, Grace to You and Truth for Life. Version 7.1, updated 17 October 2026, iOS 18.0 or later.",
                 "Limits: it is sermons and teaching, not the Bible text read aloud, and it needs iOS 18.0. Suits: people who want sermons and radio ministries in one place."]),
        "bv": ("Bible Videos: Audio & Prayer: a spoken devotion every morning",
               ["Per its App Store listing, the Daily Word is a short spoken devotion every morning, a passage, a reflection and a prayer read aloud, and a notification tells you when it is ready. "
                "There is a Lock Screen and Home Screen verse widget with a play button, and Siri and Shortcuts can start today's Daily Word. You can also listen to 8 guided Christian meditations and Bible chapters read aloud by a narrator, and keep listening with your phone locked.",
                "It also has short cinematic Bible story videos and the whole World English Bible in the app with no connection needed. Version 1.0, iOS 17.0 or later, English only.",
                "Limits: it is new and has no ratings yet, it is not a podcast catalog, and the listing says Premium unlocks every video and audio including the Daily Word. More on the app: " + BV_PAGE + ", also on " + BV_PLAY + ". Suits: one short devotion a day rather than a feed of episodes."]),
        "bpp": ("Bible Podcast Player: search podcasts, play them in a row",
                ["The listing says you search Bible podcasts through the iTunes API, play one episode at a time, keep playing in the background, cache downloaded audio inside the app and use a playlist that plays the next episode automatically, with speed control. "
                 "It needs an internet connection to stream. The app is free to use, and an Ad-Free subscription, weekly or annual, removes the ads. Version 20240901, updated 5 September 2024, iOS 14.0 or later.",
                 "Limits: its last update is from 2024, it shows ads in the free version and it has no content of its own. Suits: people who just want a simple player for the podcasts they already follow."]),
    },
    who_h="Who should use what",
    who=[("BibleProject", "if you want to understand each book of the Bible through short videos and a podcast."),
         ("Daily Audio Bible", "if you want the Bible read to you every day, with a community."),
         ("Dwell", "if you want to pick the translation and narrator, or fall asleep to Scripture."),
         ("OnePlace", "if you want sermons and radio ministries."),
         ("Bible Videos", "if you want one short spoken devotion each morning."),
         ("Bible Podcast Player", "if you want a plain player for Bible podcasts.")],
    use_h="Where a Bible podcast app helps most",
    use=[("On the commute.", "Dwell, OnePlace and Daily Audio Bible list offline or downloaded episodes."),
         ("A short start to the morning.", "Bible Videos lists a spoken Daily Word with a notification."),
         ("Understanding what you read.", "BibleProject lists a podcast and videos on every book."),
         ("Falling asleep.", "Dwell lists a sleep mode, and Bible Videos lists chapters read aloud that keep playing with the phone locked.")],
    method=("We read each app's US App Store page and the App Store lookup service on 16 December 2026, and took versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests for a Bible podcast and kept apps whose own description says they play Bible audio, podcasts or spoken devotions. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best Bible podcast app for iPhone?",
          "It depends on what you want to hear. BibleProject has a podcast and short videos on every book of the Bible and says it is all free. Daily Audio Bible reads the Bible aloud each day. Dwell lets you choose the translation and the narrator. OnePlace carries sermons from more than 100 ministries."),
         ("Is there a Bible podcast app with no subscription?",
          "BibleProject says its listing is all free with no paid subscription, and OnePlace says it is ad-free at no cost to you. Dwell states a paid plan at $59.99 a year or $9.99 a month with a 7-day trial, and Bible Videos says Premium unlocks every video and audio."),
         ("Which Bible podcast apps work offline?",
          "Dwell, OnePlace and Daily Audio Bible list downloads, and Bible Videos says the whole World English Bible is in the app with no connection needed. Bible Podcast Player says it needs an internet connection to stream."),
         ("Is there a short daily Bible devotion I can listen to?",
          "Bible Videos lists a Daily Word, a short spoken devotion every morning with a passage, a reflection and a prayer, and Siri can play it. Dwell lists daily devotionals and prayers."),
         ("Can I listen to the Bible while falling asleep?",
          "Dwell lists a sleep mode that reads Scripture over you. Bible Videos lists chapters read aloud by a narrator that keep playing with the phone locked.")],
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
