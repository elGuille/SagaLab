# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best Bible animation apps for iPhone (December 2026)» (21 dic 2026), solo EN.

Termino: «bible animation» (sugerencias de busqueda de la App Store, EE. UU., 21 dic 2026).
App nuestra: Bible Videos: Audio & Prayer (id 6833978906). Misma estructura que posts_dec20.py, sin columna de valoraciones.
Datos de la competencia: servicio lookup de iTunes, leidos el 21 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup), tambien en JSON-LD.
La ficha de Bible Videos dice «short cinematic videos», no «animation»: no se afirma que sea animacion.
"""
import html
import json
import re

ISO = "2026-12-21"
DATE = "21 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

BV_URL = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906"
BV_PAGE = '<a href="../apps/bible-videos.html">page on this site</a>'
BV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.biblevideo&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-bible-animation-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "sb": app("Superbook Kids Bible", "606378030", "superbook-kids-bible"),
    "bp": app("BibleProject", "1523687027", "bibleproject"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
    "bw": app("BibleWatch - Watch the Bible", "6761736440", "biblewatch-watch-the-bible"),
    "ab": app("AniBible - Animated Bible", "6756685737", "anibible-animated-bible"),
    "bk": app("Bible App for Kids", "668692393", "bible-app-for-kids"),
}
# Rivales: el nombre enlaza a su web oficial (sellerUrl del lookup de iTunes); AniBible no tiene sellerUrl.
OFFICIAL = {
    "sb": "https://superbook.cbn.com/app",
    "bp": "https://bibleproject.com/",
    "bw": "https://biblewatch.co",
    "bk": "http://www.bible.com/kids",
}

SRC_INTRO = "Each app's official site where the listing gives one, its listing on the US App Store and the App Store lookup service, read on 21 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-bible-animation-apps-iphone",
    h1="Best Bible Animation Apps for iPhone (December 2026)",
    section="Bible",
    desc="Six iPhone apps for watching Bible stories as video compared from their US App Store pages on 21 December 2026: Superbook Kids Bible, BibleProject, Bible Videos, BibleWatch, AniBible and Bible App for Kids, with what each says about episodes, animation, price and age.",
    stand="Six iPhone apps for watching the Bible as video, from full animated episodes to short story videos, compared from their App Store listings.",
    short=("<strong>Short answer: Superbook Kids Bible is the pick for full-length animated episodes, BibleProject for free animated explainers about each book, and Bible App for Kids for touch-activated animations for children. "
           "BibleWatch and AniBible are the closest to a daily habit of short Bible story videos, and Bible Videos puts short cinematic story videos next to chapters read aloud and a daily prayer.</strong>"),
    note=("Checked on 21 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score, and it is not ordered by rating."),
    order=["sb", "bp", "bv", "bw", "ab", "bk"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "sb": ("Full-length animated episodes of a Bible series, with games, for the whole family", "Free to download; the listing calls the app and its 68 episodes free", "28 Oct 2026"),
        "bp": ("Short visual explainers of each book of the Bible, plus podcasts and classes", "Free to download; the listing says it is all free with no paid subscription", "13 Oct 2026"),
        "bv": ("Short cinematic Bible story videos with chapters read aloud and a daily prayer", "Free to download; the listing says Daily Prayer, the Bible and the widgets are free and Premium unlocks every video and audio", "24 Nov 2026"),
        "bw": ("Cinematic short episodes of Bible stories, narrated and animated, with streaks", "Free to download; no plan price in the listing text", "9 Dec 2026"),
        "ab": ("Weekly animated Bible stories with widgets, guided prayers and an offline Bible", "Free to download; the listing says its main features need a subscription and offers a 3 day trial", "11 May 2026"),
        "bk": ("Touch-activated animations of the big Bible stories for kids", "Free to download; the listing says it is always completely free", "18 Dec 2026"),
    },
    secs={
        "sb": ("Superbook Kids Bible: full animated episodes",
               ["The listing says the app brings 68 full-length episodes of the Superbook series, including David and Goliath, the Ten Commandments and Daniel in the lions' den, together with a full Bible, images and more than 20 Bible games. "
                "It also lists videos and interactive content embedded in the Bible chapters and answers to common questions from children. Version 3.1.1, updated 28 October 2026, iOS 15.3 or later, rated 4+.",
                "Limits: it is built for children and families, and the episodes are a fixed series. Suits: families who want long animated episodes rather than short clips."]),
        "bp": ("BibleProject: animated explainers of each book",
               ["The listing describes short visual explanations that show the Bible as one story leading to Jesus, with a video, or two, for the structure, themes and story of each book. "
                "It also lists podcasts, blogs and a free class on Genesis, and says all of it is free with no paid subscription. Version 2.26, updated 13 October 2026, iOS 15.5 or later, rated 4+.",
                "Limits: the videos explain and teach, they do not retell each story scene by scene. Suits: people who want to understand how a book is built."]),
        "bv": ("Bible Videos: Audio & Prayer: story videos with chapters read aloud",
               ["Under Watch, the listing says Bible stories as short cinematic videos, such as Moses and the Red Sea, Jonah, Daniel in the lions' den, the wedding at Cana, the Nativity and David and Goliath, with new chapters as they are made. "
                "Under Listen it lists Bible chapters read aloud by a narrator and 8 guided Christian meditations, and every day there is a verse, a short reflection and a prayer. The whole World English Bible is in the app with no connection needed.",
                "The listing says Daily Prayer, the whole Bible and the widgets are free, and Premium unlocks every video in Watch and every audio in Listen. Version 1.0, updated 24 November 2026, iOS 17.0 or later, rated 12+, English only. The listing does not call the videos animation.",
                "Limits: it is new, has no ratings yet and has six videos listed. More on the app: " + BV_PAGE + ", also on " + BV_PLAY + ". Suits: people who want story videos, audio and a daily prayer in one app."]),
        "bw": ("BibleWatch: cinematic short episodes",
               ["The listing describes Bible stories brought to life as cinematic short videos, told faithfully from Scripture, narrated, scored and animated, with a library that keeps growing. "
                "It lists a background mode to keep listening on a walk or commute, daily quests, streaks and tiered achievements. Version 1.34, updated 9 December 2026, iOS 17.0 or later, rated 4+.",
                "Limits: the listing does not state plan prices and does not mention a text of the Bible. Suits: people who want a daily habit of short episodes."]),
        "ab": ("AniBible - Animated Bible: weekly animations and widgets",
               ["The listing says new cinematic Bible animations come every week, and lists Home Screen and Lock Screen widgets with daily verses and a streak, guided morning and night prayers, a full offline Bible with search and daily goals. "
                "It says the features marked with an asterisk need a subscription, and offers a 3 day free trial. Version 1.0.14, updated 11 May 2026, iOS 17.0 or later, rated 9+. The developer lists no website.",
                "Limits: the subscription gates most features and the listing gives no price. Suits: people who want animated stories plus widgets and prayers."]),
        "bk": ("Bible App for Kids: touch-activated animations",
               ["The listing describes interactive adventures and animations through which children explore the big Bible stories, with colorful illustrations, touch-activated animations, fun facts, activities and rewards. "
                "It comes from YouVersion with OneHope and says it is always completely free. Version 3.5.2, updated 18 December 2026, iOS 15.0 or later, rated 4+.",
                "Limits: it is made for children, not for adult daily reading. Suits: parents who want a gentle first look at Bible stories."]),
    },
    who_h="Who should use what",
    who=[("Superbook Kids Bible", "if you want long animated episodes the whole family can watch."),
         ("BibleProject", "if you want animated explainers that show how each book of the Bible fits together."),
         ("Bible Videos", "if you want short cinematic story videos with chapters read aloud and a daily prayer."),
         ("BibleWatch", "if you want a streak of short narrated Bible story episodes."),
         ("AniBible", "if you want weekly animated stories with widgets and prayers, and accept a subscription."),
         ("Bible App for Kids", "if you want animated stories made for children.")],
    use_h="Where a Bible video app helps most",
    use=[("Family time.", "Superbook Kids Bible lists full-length episodes and Bible App for Kids lists touch-activated animations."),
         ("Understanding a book.", "BibleProject lists a visual explainer for each book of the Bible."),
         ("A short daily habit.", "BibleWatch lists streaks and short episodes, AniBible lists daily goals, and Bible Videos lists a daily verse, reflection and prayer."),
         ("Listening on the move.", "BibleWatch lists a background mode and Bible Videos lists chapters that keep playing with the phone locked.")],
    method=("We read each app's US App Store page and the App Store lookup service on 21 December 2026, and took prices, versions, ages and update dates from them. "
            "We searched the store for the phrase the App Store suggests, bible animation, and kept apps whose own description says they show Bible stories or teaching as video or animation, with an official website where the listing gives one. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best Bible animation app for iPhone?",
          "It depends on who is watching. Superbook Kids Bible lists 68 full-length animated episodes, BibleProject lists free animated explainers for each book, BibleWatch lists cinematic short episodes with streaks, and Bible App for Kids lists touch-activated animations for children."),
         ("Which Bible animation apps are free?",
          "All six are free to download. BibleProject, Superbook Kids Bible and Bible App for Kids say the content is free. Bible Videos says Daily Prayer, the Bible and the widgets are free and Premium unlocks every video and audio, and AniBible says its main features need a subscription. BibleWatch does not state plan prices in its listing."),
         ("Is there a Bible video app for adults?",
          "BibleProject, BibleWatch, AniBible and Bible Videos are written for general audiences. Superbook Kids Bible and Bible App for Kids are made for children and families."),
         ("Which Bible video apps work offline?",
          "AniBible lists a full offline Bible, and Bible Videos says the whole World English Bible is in the app with no connection needed. The other listings do not say which videos can be watched offline."),
         ("Can I listen to Bible stories with the screen locked?",
          "BibleWatch lists a background mode, and Bible Videos lists Bible chapters read aloud that keep playing with the phone locked.")],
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
