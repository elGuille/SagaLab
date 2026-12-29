# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best Bible Shorts Apps for iPhone (2026)» (29 dic 2026), solo EN.

Termino: «bible shorts» (sugerencias de busqueda de la App Store, EE. UU., 29 dic 2026; variantes: watch videos, animated stories, daily stories, watch & study). App nuestra: Bible Videos: Audio & Prayer (id 6833978906).
Angulo propio: cinco apps distintas se llaman «Bible Shorts»; cuales son y en que se diferencian. Misma estructura que posts_dec26.py, sin columna de valoraciones.
Datos de la competencia: servicio lookup de iTunes, leidos el 29 dic 2026. Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas.
Los rivales con web de producto propia (sellerUrl) enlazan a ella; los demas, a su ficha de la App Store.
"""
import html
import json
import re

ISO = "2026-12-29"
DATE = "29 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

BV_URL = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906?pt=118348020&ct=aisagalab-bible-shorts"
BV_PAGE = '<a href="../apps/bible-videos.html">page on this site</a>'
BV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.biblevideo&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-bible-shorts-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "an": app("Bible Shorts: Animated Stories", "6811471034", "bible-shorts-animated-stories"),
    "ep": app("Epic Bible Shorts", "6849981326", "epic-bible-shorts"),
    "wv": app("Bible Shorts: Watch Videos", "6502339552", "bible-shorts-watch-videos"),
    "ws": app("Bible Shorts: Watch & Study", "6795921981", "bible-shorts-watch-study"),
    "ds": app("Bible Shorts: Daily Stories", "6753601594", "bible-shorts-daily-stories"),
    "ba": app("Bible Shorts App", "6811091291", "bible-shorts-app"),
    "hs": app("Holy Shorts: Bible Stories", "6824006179", "holy-shorts-bible-stories"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
    "sa": app("Sacred Shorts: Bible Videos", "6759298323", "sacred-shorts-bible-videos"),
    "cs": app("CStory: Bible Shorts & Audio", "6752762919", "cstory-bible-shorts-audio"),
    "bt": app("Binge The Bible: Scroll Shorts", "6832820333", "binge-the-bible-scroll-shorts"),
}
OFFICIAL = {
    "an": "https://bibleshorts.app",
    "ep": "https://epicbibleshorts.com",
    "wv": "https://vulcanlabs.co",
    "ds": "https://bibleshorts.vercel.app/",
    "sa": "https://thesacredapp.com/",
    "bt": "https://www.bingethebible.app/",
}

SRC_INTRO = "Each app's listing on the US App Store and the App Store lookup service, read on 29 December 2026, plus the official site where the listing names one:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-bible-shorts-apps-iphone",
    h1="Best Bible Shorts Apps for iPhone (2026)",
    section="Faith",
    desc="Eleven iPhone apps that show the Bible as short videos, compared from their US App Store pages on 29 December 2026, including the five different apps all called Bible Shorts: length, free part, price and what comes with the videos.",
    stand="Five different iPhone apps are called Bible Shorts. Here they are with six other short Bible video apps, compared from their App Store listings: video length, free part, price and last update.",
    short=("<strong>Short answer: \"Bible Shorts\" is the name of five different iPhone apps from five publishers, so check the subtitle before you download. "
           "For one-minute animated stories with the first 25 free and the prices in the listing, Bible Shorts: Animated Stories fits; for painted films of about four minutes from the King James text, Epic Bible Shorts; and for shorts with a reader, devotionals and an AI chat, Bible Shorts: Watch Videos or Bible Shorts: Watch &amp; Study.</strong>"),
    note=("Checked on 29 December 2026 from each app's US App Store page and the App Store lookup service. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score; it starts with the apps whose listings state a video length and prices, then the other Bible Shorts, then the rest."),
    order=["an", "ep", "wv", "ws", "ds", "ba", "hs", "bv", "sa", "cs", "bt"],
    th=("#", "App", "Short videos, per its listing", "Price (from its listing)", "Version and last update (checked 29 Dec 2026)"),
    rows={
        "an": ("Animated stories of one minute with narration and captions, in Bible order, a new one every week", "Free to download; the first 25 stories are free, Pro is $2.99 a week with a 3-day trial, $6.99 a month or $39.99 a year", "v1.2.1, 26 Sep 2026"),
        "ep": ("Painted films of about 4 minutes from the King James Bible, with an AI storyteller you can ask questions", "Free to download; Pro is $39.99 a year with a 3-day trial or $7.99 a month", "v1.1.0, 25 Dec 2026"),
        "wv": ("Cinematic Bible videos you can watch in a minute, each linked to its passage, with a reader and devotionals", "Free to download; no plan price in the listing text", "v2.3, 24 Dec 2026"),
        "ws": ("Cinematic short films of Old and New Testament stories, with a Bible reader, reading plans and an AI chat", "Free to download; the full video library needs a paid subscription, no price in the listing text", "v1.6.6, 28 Dec 2026"),
        "ds": ("Cinematic story series episode by episode, plus vertical devotion reels and Hymns and Psalms", "Free to download; a monthly or yearly subscription with a 3-day trial, no price in the listing text", "v1.2.3, 19 Dec 2026"),
        "ba": ("Bible videos with daily verses, an audio Bible you can speed up and verse wallpapers", "Free to download with a limited free part; Premium unlocks all Bible Shorts, prices shown in the app", "v1.3, 5 Dec 2026"),
        "hs": ("Short cinematic films of well-known stories in Bible order, watched like reels, with an offline Bible", "Free to download; a subscription unlocks all stories, no price in the listing text", "v1.0.5, 25 Dec 2026"),
        "bv": ("Short cinematic story videos with Bible chapters read aloud, guided meditations and a daily spoken prayer", "Free to download; the listing says Daily Prayer, the whole Bible and the widgets are free and Premium unlocks every video and audio, with the price shown before you confirm", "v1.0.5, 26 Dec 2026"),
        "sa": ("Cinematic short films from Creation to Paul's journeys, with new series every week, a study Bible and guided prayer", "Free to download; a subscription is required, plans and prices shown in the app", "v3.6.5, 27 Dec 2026"),
        "cs": ("Bible Shorts in a Watch tab, plus narrated audio Bible stories paired with classic Christian art", "Free to download; a VIP subscription, weekly, quarterly or yearly, no price in the listing text", "v2.0.0, 15 Dec 2026"),
        "bt": ("The whole Bible as video, all 66 books, with story series of a minute or two each", "Free to download; a subscription is required for premium content, plans and prices shown in the app", "v1.0.2, 26 Dec 2026"),
    },
    secs={
        "an": ("Bible Shorts: Animated Stories: one-minute films in Bible order",
               ["The listing says every story in the Bible is told in sixty seconds, as a short animated film with narration and captions that works with the sound on or off. You swipe through them like a feed, double-tap to save a story, and tap Read to open the scripture it comes from. "
                "When a story ends it asks one question and keeps your answer in a private journal, and you can turn a reflection into a card to share. The Library lines the stories up in Bible order and remembers where you left off, and new stories arrive every week. The text is the World English Bible. It says no ads and no account. "
                "The listing states its prices: Pro is $2.99 a week with a 3-day free trial, $6.99 a month or $39.99 a year, and the first 25 stories are free. Version 1.2.1, updated 26 September 2026, iOS 16.4 or later, rated 9+. English only.",
                "Limits: only the video, the reading link and the journal, with no full Bible reader or audio listed. Suits: people who want a minute a day in Bible order and want to see the price before they open the app."]),
        "ep": ("Epic Bible Shorts: painted films of about four minutes",
               ["The listing says each episode is under four minutes, a painted short film drawn from the King James Bible, starting in Genesis and played in order, with the next episode starting on its own. A storyteller called Pastor Mark narrates, and you can pause and ask him a question. The listing says plainly that he is an AI storyteller, not a real pastor, and that his answers point back to the Bible. "
                "You can read the King James text of each episode with one tap and save episodes. It says there is nothing to sign up for, no advertising and that saved episodes, progress and questions stay on your phone. Pro is $39.99 a year with a 3-day free trial, or $7.99 a month. Version 1.1.0, updated 25 December 2026, released 22 December 2026, iOS 16.4 or later, rated 12+. English only.",
                "Limits: it is brand new and its length is closer to a short film than a reel. Suits: people who want a story told in a few minutes with the King James wording."]),
        "wv": ("Bible Shorts: Watch Videos: the one with the most around the videos",
               ["The listing says it turns Scripture into short cinematic videos you can watch in a minute, from Creation and Moses to the parables and the life of Jesus, each linked to the passage it comes from. "
                "It also lists a full Bible reader with highlights, bookmarks and reading plans, a short daily devotional, an AI Bible chat, a streak with reminders, and verse widgets and wallpapers. It has been on the App Store since October 2024, the oldest app in this list. Version 2.3, updated 24 December 2026, iOS 17.0 or later, rated 4+. English only.",
                "Limits: the listing gives no plan price, and it packs many features around the videos. Suits: people who want shorts plus a reader and devotionals in one app."]),
        "ws": ("Bible Shorts: Watch & Study: films with a study layer",
               ["The listing describes cinematic short films about people in the Old Testament and the life and teachings of Jesus, with the Holy Bible beside them so you can read the surrounding verses. It also lists reading plans, devotionals and prayer, an AI Bible chat, study streaks and a Home Screen widget. "
                "The AI section warns that answers can contain errors or miss context and tells you to check them against Scripture. It says full access to the video library needs a paid subscription and does not state a price. It lists 17 languages and variants. Version 1.6.6, updated 28 December 2026, iOS 17.2 or later, rated 4+.",
                "Limits: no plan price in the listing text, and it shares its name with four other apps. Suits: people who read in a language other than English or want to pair a film with the passage."]),
        "ds": ("Bible Shorts: Daily Stories: story series and devotion reels",
               ["The listing says you watch cinematic Bible story series episode by episode across the Old and New Testaments, swipe through short vertical devotion clips and a guided morning devotion video, and pick up with Continue Watching. "
                "It also lists a Bible reader with full translations you can download to read offline, Hymns and Psalms audio you can download, AI Bible insights, a daily devotional with a verse, reflection and prayer, and streaks. A monthly or yearly subscription with a 3-day free trial unlocks unlimited series, the devotion videos and the full Hymns and Psalms library. Version 1.2.3, updated 19 December 2026, iOS 18.6 or later, rated 12+. English only.",
                "Limits: it needs iOS 18.6, and the listing gives no plan price. Suits: people who like series with episodes and want worship audio offline."]),
        "ba": ("Bible Shorts App: videos with an audio Bible and wallpapers",
               ["The listing calls it a Bible app and study companion with Bible videos, daily verses, Bible stories, an audio Bible that reads aloud with a reading speed and voice you choose, verse wallpapers, bookmarks and sharing. It lists 16 languages and variants. "
                "It says it offers a limited free experience and that a Premium subscription unlocks all Bible Shorts and other premium content, with pricing and terms shown in the app before purchase. Version 1.3, updated 5 December 2026, iOS 15.1 or later, rated 4+.",
                "Limits: the listing leads with many features and gives few details about the videos themselves. Suits: people who want videos, daily verses and an audio Bible in one place."]),
        "hs": ("Holy Shorts: Bible Stories: reels in Bible order",
               ["The listing says it turns the best-known Bible stories into short cinematic films you watch like reels, from Creation and Noah's Ark to the Exodus, David and Goliath, the birth of Jesus, the Crucifixion and the Resurrection, in Bible order, full screen, with one swipe to the next part and a place to pick up where you left off. "
                "It also lists the full Berean Standard Bible offline with the words of Jesus in red, highlights, notes, cross-references and search, an audio Bible for any chapter, a way to ask questions whose answers quote Scripture, a daily reminder and a streak. A subscription unlocks all stories; the listing gives no price. Version 1.0.5, updated 25 December 2026, released 2 December 2026, iOS 18.0 or later, rated 12+. English only.",
                "Limits: new, iOS 18.0 or later, and no price in the listing text. Suits: people who want reels of the famous stories plus a study Bible that works offline."]),
        "bv": ("Bible Videos: Audio & Prayer: story videos with audio and a daily prayer",
               ["Per its App Store listing, Watch holds Bible stories as short cinematic videos: Moses and the Red Sea, Jonah, Daniel in the lions' den, the wedding at Cana, the Nativity, and David and Goliath, with new chapters added as they are made. "
                "Listen has eight guided Christian meditations and Bible chapters read aloud by a narrator, and Daily Word is a short spoken devotion each morning. Each day there is a verse, a short reflection and a prayer, and you hold the screen to say Amen. Read holds the whole World English Bible with no connection needed. There are Home Screen and Lock Screen widgets, Siri and Shortcuts, and a Control Center button. "
                "The listing says Daily Prayer, the whole Bible and the widgets are free, and Premium unlocks every video in Watch and every audio in Listen, with the price shown before you confirm. Version 1.0.5, updated 26 December 2026, iOS 17.0 or later, rated 12+. It is listed in nine languages and has no ratings yet.",
                "Limits: six videos are listed, so it is a small library next to the series above. More on the app: " + BV_PAGE + ", also on " + BV_PLAY + ". Suits: people who want a few story videos with audio, meditations and a daily prayer in one app."]),
        "sa": ("Sacred Shorts: Bible Videos: films with a study Bible and prayer",
               ["The listing says Sacred Shorts brings Scripture to life through cinematic short films, from Creation to the journeys of Paul, with new series and episodes every week. It also lists a complete Study Bible with daily reading plans, daily devotionals, guided prayer, an AI Bible chat, the Bible with audio, a daily streak and Home Screen widgets. "
                "It says a subscription is required to use the app, including Bible reading, with plans and prices shown in the app. It lists 19 languages. Version 3.6.5, updated 27 December 2026, iOS 15.1 or later, rated 17+.",
                "Limits: no free tier is described, and it is rated 17+. Suits: people who want a weekly stream of new films and are fine with a subscription from the start."]),
        "cs": ("CStory: Bible Shorts & Audio: shorts and audio stories with classic art",
               ["The listing says CStory has a Watch tab with featured Bible Shorts, short videos of Scripture stories you can play anytime, and narrated audio Bible stories paired with classic Christian art, naming painters such as Rembrandt, Caravaggio and Michelangelo. It names stories such as David and Goliath, Daniel in the lions' den, the Prodigal Son and the resurrection, and suggests listening hands-free while driving. "
                "It sells a VIP membership, weekly, quarterly or yearly, with no price in the listing text. Version 2.0.0, updated 15 December 2026, iOS 16.0 or later, rated 4+. English only.",
                "Limits: Bible Shorts are one tab of a mainly audio app, and no price is stated. Suits: people who want to listen to Bible stories while looking at paintings."]),
        "bt": ("Binge The Bible: Scroll Shorts: the whole Bible as video",
               ["The listing says it covers Genesis to Revelation, all 66 books and 1,189 chapters, each as a video you can watch from start to finish, with books in different visual styles. Its Bible shorts and reels are short series of a minute or two per episode that open the Scripture they come from, with autoplay into the next chapter, a sleep timer, daily streaks and a personal plan. "
                "It frames itself as a way to stop doomscrolling. A subscription is required for premium content, with plans, prices and any trial shown in the app. Version 1.0.2, updated 26 December 2026, released 22 November 2026, iOS 16.4 or later, rated 4+. English only.",
                "Limits: new, with no free part described and no price in the listing text. Suits: people who want to go through the whole Bible by video and not only the famous stories."]),
    },
    who_h="Which Bible Shorts is which",
    who=[("Bible Shorts: Animated Stories", "(Joseph Citrola) if you want one-minute animated films, 25 free and the prices up front."),
         ("Bible Shorts: Watch Videos", "(Vulcan Labs) if you want shorts plus a reader, devotionals and an AI chat; the oldest of the five."),
         ("Bible Shorts: Watch & Study", "(Beijing Parabola Technology) if you want films with a study layer and 17 languages."),
         ("Bible Shorts: Daily Stories", "(Pulse Reality) if you want story series by episode and worship audio offline."),
         ("Bible Shorts App", "(Gummy Bear Apps & Games) if you want videos with an audio Bible and wallpapers.")],
    use_h="Where short Bible videos help most",
    use=[("A minute of Scripture in your day.", "Bible Shorts: Animated Stories and Bible Shorts: Watch Videos list videos of about a minute, and Binge The Bible lists a minute or two per episode."),
         ("A story with a bit more depth.", "Epic Bible Shorts lists films of about four minutes from the King James text."),
         ("Reading the passage next to the film.", "Bible Shorts: Animated Stories, Bible Shorts: Watch Videos, Holy Shorts and Sacred Shorts list a reader or a link to the passage."),
         ("Listening when you cannot watch.", "CStory lists narrated audio stories, Bible Shorts App an audio Bible, and Bible Videos chapters read aloud and a spoken daily word.")],
    method=("We read each app's US App Store page and the App Store lookup service on 29 December 2026, and took versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests, bible shorts, and for its variants watch videos, animated stories and daily stories, and kept the apps with Shorts in their name whose own description says they show Bible stories as short videos, plus Bible Videos. "
            "Other short Bible video apps from the same results, such as BibleWatch and Bible Reels, are compared in our Bible stories list. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best Bible Shorts app for iPhone?",
          "It depends on what you want beside the videos. Bible Shorts: Animated Stories lists one-minute animated stories with the first 25 free, Epic Bible Shorts lists painted films of about four minutes, and Bible Shorts: Watch Videos and Watch &amp; Study list a reader, devotionals and an AI chat."),
         ("Why are there several apps called Bible Shorts?",
          "The App Store does not stop apps from sharing a name. In the US store on 29 December 2026 five apps use it, from Joseph Citrola, Vulcan Labs, Beijing Parabola Technology, Pulse Reality and Gummy Bear Apps &amp; Games, and each has a different subtitle. Check the publisher before you subscribe."),
         ("How long are Bible shorts?",
          "Bible Shorts: Animated Stories lists sixty seconds, Bible Shorts: Watch Videos lists videos you can watch in a minute, Binge The Bible lists a minute or two per episode and Epic Bible Shorts lists about four minutes. The other listings do not state a length."),
         ("Are Bible shorts apps free?",
          "All eleven are free to download, but most put the full library behind a subscription. Bible Shorts: Animated Stories says its first 25 stories are free and states its prices, and Bible Videos says Daily Prayer, the whole Bible and the widgets are free. Sacred Shorts and Binge The Bible say a subscription is required."),
         ("Can I read the Bible text as well as watch the videos?",
          "Yes in several. Bible Shorts: Watch Videos and Watch &amp; Study list a Bible reader, Holy Shorts lists the Berean Standard Bible offline, Bible Videos lists the whole World English Bible offline, and Sacred Shorts lists a Study Bible.")],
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
