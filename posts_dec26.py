# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best Jesus video apps for iPhone (2026)» (26 dic 2026), solo EN.

Termino: «jesus video» (sugerencias de busqueda de la App Store, EE. UU., 26 dic 2026). App nuestra: Bible Videos: Audio & Prayer (id 6833978906).
Misma estructura que posts_dec18.py, sin columna de valoraciones. Datos de la competencia: servicio lookup de iTunes, leidos el 26 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup), tambien en JSON-LD.
"""
import html
import json
import re

ISO = "2026-12-26"
DATE = "26 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

BV_URL = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906?pt=118348020&ct=aisagalab-jesus-video"
BV_PAGE = '<a href="../apps/bible-videos.html">page on this site</a>'
BV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.biblevideo&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-jesus-video-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "jf": app("Jesus Film Project", "550525738", "jesus-film-project"),
    "ch": app("The Chosen", "6443956656", "the-chosen"),
    "sb": app("Superbook Kids Bible", "606378030", "superbook-kids-bible"),
    "mi": app("Minno - Kids Bible Videos", "705286113", "minno-kids-bible-videos"),
    "bs": app("Bible Shorts: Watch Videos", "6502339552", "bible-shorts-watch-videos"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
    "hf": app("HolyFeed: Bible Videos", "6826159402", "holyfeed-bible-videos"),
}
# Rivales: el nombre enlaza a su web oficial (sellerUrl del lookup de iTunes).
OFFICIAL = {
    "jf": "http://www.jesusfilm.org",
    "ch": "https://watch.thechosen.tv/",
    "sb": "https://superbook.cbn.com/app",
    "mi": "https://www.gominno.com/",
    "bs": "https://vulcanlabs.co",
    "hf": "https://holyfeed.com",
}

SRC_INTRO = "Each app's official site, and its listing on the US App Store and the App Store lookup service, read on 26 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-jesus-video-apps-iphone",
    h1="Best Jesus Video Apps for iPhone (2026)",
    section="Faith",
    desc="Seven iPhone apps for watching videos about Jesus and the Bible, compared from their US App Store pages on 26 December 2026: Jesus Film Project, The Chosen, Superbook, Minno, Bible Shorts, Bible Videos and HolyFeed.",
    stand="Seven iPhone apps for watching Jesus and Bible videos, from full-length films to short cinematic stories, compared from their App Store listings: what you watch, who it is for, price and last update.",
    short=("<strong>Short answer: Jesus Film Project is the pick for full-length films and short films about Jesus in a free library, and The Chosen for a multi-season drama about his life. "
           "Superbook and Minno are for children, Bible Shorts, Bible Videos and HolyFeed are for short Bible story videos with prayer or reading beside them.</strong>"),
    note=("Checked on 26 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score; it groups full films first, then children's video, then short Bible videos."),
    order=["jf", "ch", "sb", "mi", "bs", "bv", "hf"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "jf": ("A library of 200+ full-length movies, miniseries and short films about Jesus", "Free to download; the listing says everything is free to watch, download and share", "27 Oct 2026"),
        "ch": ("A multi-season drama about the life of Jesus, with bonus content and many subtitle languages", "Free to download; the listing says no subscriptions and no paywalls", "18 Dec 2026"),
        "sb": ("Animated Bible episodes for the whole family, with games", "Free to download; the listing says the 68 episodes are free", "28 Oct 2026"),
        "mi": ("Christian shows and devotionals for kids, such as VeggieTales and Young David", "Free to download; the listing mentions a free 7-day trial, no plan price in the listing text", "18 Dec 2026"),
        "bs": ("Cinematic Bible shorts you can watch in a minute, with a reader, devotionals and prayers", "Free to download; no plan price in the listing text", "24 Dec 2026"),
        "bv": ("Short cinematic Bible story videos with chapters read aloud and a daily prayer", "Free to download; the listing says Premium unlocks every video and audio, and you see the price before you confirm", "24 Nov 2026"),
        "hf": ("A swipe feed of short Christian videos, with prayer and a journal", "Free to download with ads; HolyFeed Plus removes ads as a subscription, no price in the listing text", "17 Dec 2026"),
    },
    secs={
        "jf": ("Jesus Film Project: a free library of films about Jesus",
               ["The listing describes a digital library of more than 200 full-length movies, miniseries and short films made to help people know Jesus, all free to watch, download and share. It is listed in 23 languages. Version 3.33.3, updated 27 October 2026, iOS 15.5 or later, rated 12+.",
                "Limits: the listing says little about daily reading or prayer. Suits: people who want to watch a full film about Jesus or share one in their own language."]),
        "ch": ("The Chosen: a drama series about the life of Jesus",
               ["The listing describes a multi-season drama about the life of Jesus, set in first-century Israel, seen through the eyes of those who knew him. It says all seasons are ad-free with no account required, that you can stream on iPhone, iPad or cast to a TV, and that you can pick subtitle or audio language from the player. "
                "It also lists app-exclusive bonus content such as aftershows and Bible roundtables, offline downloads, search, and the key passages behind your favorite scenes through the YouVersion Bible App. It says the app is available in 197 languages and the show is translated in 175. Version 4.10.0, updated 18 December 2026, iOS 17.0 or later, rated 12+.",
                "Limits: it is a drama series, not a Bible reader. Suits: people who want a long, story-driven watch about Jesus."]),
        "sb": ("Superbook Kids Bible: animated episodes for children",
               ["The listing says it holds 68 full-length Superbook episodes, including David and Goliath, The Ten Commandments, Daniel and the Lions' Den, The First Christmas and Miracles of Jesus, plus a full Bible, images and more than 20 Bible games. It is listed in 23 languages. Version 3.1.1, updated 28 October 2026, iOS 15.3 or later, rated 4+.",
                "Limits: it is aimed at children, and the episodes cover the whole Bible, not only Jesus. Suits: families who want animated Bible stories the kids can watch and play with."]),
        "mi": ("Minno - Kids Bible Videos: faith-filled shows for kids",
               ["The listing describes a streaming service of Christian shows and devotionals for kids, naming VeggieTales, Young David, Laugh and Grow Bible for Kids, The Chosen Adventures and Minno 5 Minute Family Devotionals. It offers a free 7-day trial, and says the content passes a checklist for children. Version 7.0.4, updated 18 December 2026, iOS 18.0 or later, rated 4+.",
                "Limits: the listing gives no plan price, and much of the catalog is general children's content with a faith slant. Suits: parents who want a curated place for Christian kids' shows."]),
        "bs": ("Bible Shorts: Watch Videos: cinematic shorts with study tools",
               ["The listing says it turns Scripture into short cinematic videos you can watch in a minute, from Creation and Moses to the parables and the life of Jesus, each linked to its passage. "
                "It also lists a full Bible reader with highlights and reading plans, daily devotionals, guided prayer, an AI Bible chat, verse widgets and wallpapers, and a streak with reminders. It is listed in English only. Version 2.3, updated 24 December 2026, iOS 17.0 or later, rated 4+.",
                "Limits: the listing gives no plan price, and it packs many features around the videos. Suits: people who want short Bible videos plus a reader and devotionals in one app."]),
        "bv": ("Bible Videos: Audio & Prayer: story videos with audio and prayer",
               ["Per its App Store listing, Watch holds Bible stories as short cinematic videos: Moses and the Red Sea, Jonah, Daniel in the lions' den, the wedding at Cana, the Nativity, and David and Goliath, with new chapters added as they are made. "
                "Listen has eight guided Christian meditations and Bible chapters read aloud by a narrator, and Daily Word is a short spoken devotion each morning. Read holds the whole World English Bible with no connection needed, and there are Home Screen and Lock Screen widgets, Siri and Shortcuts. "
                "The listing says Daily Prayer, the whole Bible and the widgets are free, and Premium unlocks every video in Watch and every audio in Listen, with the price shown before you confirm. Version 1.0, updated 24 November 2026, iOS 17.0 or later, rated 12+. It is new and has no ratings yet.",
                "Limits: six videos are listed, it is English only and it focuses on Old and New Testament stories rather than the life of Jesus as a series. More on the app: " + BV_PAGE + ", also on " + BV_PLAY + ". Suits: people who want short story videos, audio and a daily prayer in one app."]),
        "hf": ("HolyFeed: Bible Videos: a swipe feed of short videos",
               ["The listing says you swipe through more than 10,000 Christian videos: Bible stories, verses, prayers, devotionals and lessons, each with its own illustrated style, music and narration, with scripture from public-domain translations such as the King James Version. "
                "You can tell it what you want to see, including the life of Jesus, watch the Bible one passage at a time, pray along with a two-thumb prayer, keep a prayer journal and a daily candle streak, and like, follow and share. "
                "It says HolyFeed is free with ads and HolyFeed Plus removes ads as an auto-renewing subscription. It is listed in English only. Version 1.0.6, updated 17 December 2026, iOS 16.4 or later, rated 12+. It was released in November 2026 and has few ratings.",
                "Limits: the listing gives no subscription price, and a feed can pull you from one video to the next. Suits: people who like a short-video feed with a faith focus."]),
    },
    who_h="Who should use what",
    who=[("Jesus Film Project", "if you want full-length films and short films about Jesus, free to watch and share."),
         ("The Chosen", "if you want a multi-season drama about the life of Jesus."),
         ("Superbook Kids Bible", "if you want animated Bible episodes and games for children."),
         ("Minno - Kids Bible Videos", "if you want a curated library of Christian shows for kids."),
         ("Bible Shorts: Watch Videos", "if you want one-minute Bible videos with a reader, devotionals and an AI chat."),
         ("Bible Videos: Audio & Prayer", "if you want short Bible story videos with audio chapters, a daily spoken word and a prayer calendar."),
         ("HolyFeed: Bible Videos", "if you want a swipe feed of short Christian videos with a prayer journal.")],
    use_h="Where Jesus videos help most",
    use=[("Seeing the life of Jesus as a story.", "Jesus Film Project and The Chosen list films and a drama series about him."),
         ("Watching with children.", "Superbook and Minno list episodes and shows made for kids."),
         ("A minute of Scripture in your day.", "Bible Shorts, Bible Videos and HolyFeed list short videos with the passage, a prayer or a devotional beside them."),
         ("Watching in your own language.", "The Chosen lists the app in 197 languages and Jesus Film Project in 23, while Bible Shorts, Bible Videos and HolyFeed list English only.")],
    method=("We read each app's US App Store page and the App Store lookup service on 26 December 2026, and took versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests, jesus video, and kept apps whose own description says they show videos about Jesus or the Bible, with an official website. "
            "We left out apps in the same search that are not about Jesus or Bible video, such as a general short-video social app, a church broadcast app and a Bible study series. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best app to watch Jesus videos on iPhone?",
          "It depends on what you want to watch. Jesus Film Project lists more than 200 films and short films about Jesus, The Chosen lists a multi-season drama, and Bible Shorts, Bible Videos and HolyFeed list short Bible videos. Superbook and Minno are made for children."),
         ("Is there an app with full movies about Jesus?",
          "Jesus Film Project lists full-length movies, miniseries and short films, and The Chosen lists all seasons of its series. Both are free to download, and Jesus Film Project says everything is free to watch."),
         ("What Jesus video apps are good for kids?",
          "Superbook Kids Bible lists 68 animated episodes and more than 20 games, and Minno - Kids Bible Videos lists shows such as VeggieTales and Young David with a free 7-day trial. Both are rated 4+."),
         ("Are Jesus video apps free?",
          "All seven are free to download. Jesus Film Project and The Chosen say their content is free, Superbook says its 68 episodes are free, and Bible Videos, HolyFeed and Minno list a paid part or a subscription. Only some listings state a price."),
         ("Can I watch short Bible videos with a prayer or devotional?",
          "Bible Shorts lists devotionals and guided prayer, Bible Videos lists a daily prayer and spoken Daily Word, and HolyFeed lists a prayer with a journal.")],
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
