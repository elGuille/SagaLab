# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best Prayer Reminder Apps for iPhone (2027)» (1 ene 2027), solo EN.

Termino: «prayer reminder» (sugerencias de busqueda de la App Store, EE. UU., 1 ene 2027; variantes: daily prayer reminder, prayer reminder call, prayer journal app). App nuestra: Bible Videos: Audio & Prayer (id 6833978906).
Angulo propio: apps cristianas que te avisan para rezar (recordatorio). Distinto de best-daily-bible-prayer-apps y best-morning-prayer-apps (reviewland): aqui manda el aviso, no la biblioteca.
Se dejan fuera las apps de horarios de oracion islamicos (Muslim Pro, Azan, FivePrayer): otra oracion y otra pregunta.
Datos de la competencia: servicio lookup de iTunes, leidos el 1 ene 2027. Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas.
Los rivales con web de producto propia (sellerUrl) enlazan a ella; los demas, a su ficha de la App Store.
"""
import html
import json
import re

ISO = "2027-01-01"
DATE = "1 January 2027"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

BV_URL = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906?pt=118348020&ct=aisagalab-prayer-reminder"
BV_PAGE = '<a href="../apps/bible-videos.html">page on this site</a>'
BV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.biblevideo&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-prayer-reminder-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "ha": app("Hallow: Prayer & Meditation", "1405323394", "hallow-prayer-meditation"),
    "ec": app("Echo Prayer", "880759027", "echo-prayer"),
    "pn": app("Prayer Notebook", "522373829", "prayer-notebook"),
    "pm": app("Prayminder", "1309466339", "prayminder"),
    "dp": app("Daily Prayer App", "1437016829", "daily-prayer-app"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
}
OFFICIAL = {
    "ha": "https://hallow.com",
    "ec": "http://echoprayer.com",
    "pn": "https://prayernotebookapp.com",
    "pm": "http://prayminder.com",
    "dp": "http://dailyprayer.church",
}

SRC_INTRO = "Each app's listing on the US App Store and the App Store lookup service, read on 1 January 2027, plus the official site where the listing names one:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-prayer-reminder-apps-iphone",
    h1="Best Prayer Reminder Apps for iPhone (2027)",
    section="Faith",
    desc="Six iPhone apps that remind you to pray, compared from their US App Store pages on 1 January 2027: Hallow, Echo Prayer, Prayer Notebook, Prayminder, Daily Prayer App and Bible Videos, with what each listing says about reminders, notifications and price.",
    stand="Six iPhone apps that nudge you to pray, compared from their App Store listings: how you set the reminder, what happens when it arrives and what it costs.",
    short=("<strong>Short answer: to keep your own prayer list and be reminded to pray through it, Prayminder or Echo Prayer; for scheduled prayers with an alert at a set time, Prayer Notebook; for fixed morning, midday and evening prayer times, Daily Prayer App; and for a guided audio prayer with a reminder, Hallow.</strong> "
           "Bible Videos sends a notification when the morning Daily Word is ready and shows the days you prayed on a calendar, but it does not list a reminder schedule you set yourself."),
    note=("Checked on 1 January 2027 from each app's US App Store page and the App Store lookup service. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is ordered by number of ratings, highest first. Apps for Muslim prayer times are a different search and are not included."),
    order=["ha", "ec", "pn", "pm", "dp", "bv"],
    th=("#", "App", "Reminders, per its listing", "Price (from its listing)", "Rating, version and last update (checked 1 Jan 2027)"),
    rows={
        "ha": ("Ability to set prayer reminders for daily audio prayers of 5, 10 or 15 minutes, among 10,000+ sessions", "Daily prayers and a 9-day intro challenge free; full access $9.99 a month or $69.99 a year (US)", "4.9 (about 396,100 ratings), v13.18.0, 31 Dec 2026"),
        "ec": ("Push notifications or emails that remind you to pray for your prayers, shared prayers or group prayers", "Many features free; all of them need Echo Plus+, which starts with a 14-day trial; price not in the listing text", "4.8 (about 21,800 ratings), v3.6.9, 30 Oct 2026"),
        "pn": ("A reminder alert for a prayer at a specific time or date, and prayers scheduled daily, weekly, monthly or for one day", "Free to download; no in-app price in the listing text", "4.7 (about 6,300 ratings), v3.1.2, 17 Jun 2021"),
        "pm": ("Your own reminder schedule, from a few times a day upwards, that brings your prayers and Scripture back to you", "The listing says it is free and works without an account", "4.9 (about 4,900 ratings), v1.5.4, 18 Dec 2026"),
        "dp": ("Custom notifications for each of four prayer times: morning, midday, evening and late evening", "Free to download; no price in the listing text", "4.8 (about 1,600 ratings), v7.5.4, 17 Mar 2025"),
        "bv": ("A notification when the morning Daily Word is ready; a calendar shows the days you prayed; no reminder schedule listed", "Daily Prayer, the whole Bible and widgets free; Premium unlocks all videos and audios, price shown before you confirm", "5.0 (1 rating), v1.0.5, 26 Dec 2026"),
    },
    secs={
        "ha": ("Hallow: guided audio prayer with reminders",
               ["The listing describes Hallow as a Christian prayer app with audio-guided sessions, more than 10,000 of them, covering contemplative prayer, meditation, Catholic Bible readings and music. Its list of features includes the ability to set prayer reminders, sessions in three lengths (typically 5, 10 or 15 minutes), background music such as Gregorian Chant and downloads for offline listening.",
                "The listing says daily prayers, including the rosary, are free to access, and that full access is $9.99 a month or $69.99 a year for US customers. Version 13.18.0, updated 31 December 2026, iOS 16.4 or later, rated 4+, in 7 languages.",
                "Limits: it leans Catholic, and the reminder is one feature of a large app. Suits: people who want the reminder to lead to a guided prayer rather than to a blank list."]),
        "ec": ("Echo Prayer: a prayer list with push and email reminders",
               ["Echo's listing starts from two problems: keeping a list of your prayers and remembering to pray for them when life gets busy. It lets you add as many prayers as you want, categorize them, mark them answered, and share requests with people and groups. Under \u201cRemind yourself to pray\u201d it says you can set up push notifications or emails to remind you to pray for your own prayers, prayers others shared with you or prayers from your groups, and it mentions an optional timer for how long you pray.",
                "The listing says Echo offers many features for free and that access to all of them needs a paid subscription, Echo Plus+, renewing monthly or yearly and starting with a 14-day free trial. It does not state the price. Version 3.6.9, updated 30 October 2026, iOS 13.0 or later, rated 4+, English only.",
                "Limits: the full feature set needs the paid plan, and no price is in the text. Suits: people who pray for others and want the reminders to cover shared prayers too."]),
        "pn": ("Prayer Notebook: scheduled prayers and a reminder alert",
               ["The listing says you can schedule prayers daily, weekly, monthly or for a specific day, organize them in categories, attach a contact or a photo, use a fullscreen prayer mode and \u201cset a reminder alert for prayers to remind you to pray at a specific time or date\u201d. You can also send a message to a contact when you have prayed for them and mark requests as answered.",
                "The listing does not state an in-app price. Version 3.1.2 was updated on 17 June 2021, iOS 11.0 or later, rated 4+. It also says syncing is not available in this version, so check that before you rely on it across devices.",
                "Limits: no update since 2021 and no sync. Suits: people who want a simple notebook with an alert at a set time and do not need a recent app."]),
        "pm": ("Prayminder: reminders across the day for prayers and Scripture",
               ["Prayminder's listing says it is a calm prayer app that turns prayer into a habit, and that more than 30 million prayer reminders have gone out. You write prayer topics, attach Bible verses, organize them into groups such as family, church or work, choose how often you want to be reminded and pray when the reminder arrives. It also lists a record of how your prayer rhythm is growing, Bible reading with translations provided through YouVersion, and reminders that arrive reliably even when the phone has been asleep for hours.",
                "The listing says it is free, private by design and works without an account. Version 1.5.4, updated 18 December 2026, iOS 17.0 or later, rated 4+, in 8 languages.",
                "Limits: it needs a recent iOS, and its audio prayer is left to you. Suits: people whose goal is simply to be nudged several times a day to pray for what is on their list."]),
        "dp": ("Daily Prayer App: custom notifications for four daily prayer times",
               ["The listing describes an ad-free app built on Anglican rhythms and the Book of Common Prayer, with prayer and Scripture reading in the morning, at midday, in the evening and late in the evening, and new content each day. It says you can set custom notifications for each prayer time, and that the referenced Scripture, in the ESV translation, is included with a play button to have it read to you.",
                "The listing does not state a price. Version 7.5.4, updated 17 March 2025, iOS 13.4 or later, rated 4+, English only.",
                "Limits: the prayers follow a set liturgy rather than your own list. Suits: people who want fixed times of prayer through the day with a notification for each."]),
        "bv": ("Bible Videos: Audio & Prayer: a notification for the Daily Word and a prayer calendar",
               ["Per its App Store listing, each day there is a verse, a short reflection and a prayer, and when you finish you hold to say Amen. The days you prayed show on your calendar. Daily Word is a short spoken devotion every morning, and a notification lets you know when it is ready. There is also a verse widget for the Home Screen and Lock Screen, Siri and Shortcuts, and a Control Center button.",
                "The listing says Daily Prayer, the whole Bible and the widgets are free, and Premium unlocks every video in Watch and every audio in Listen, including the Daily Word, with the price shown before you confirm. Version 1.0.5, updated 26 December 2026, iOS 17.0 or later, rated 12+, listed in nine languages. It has one rating so far, which is not enough to judge.",
                "Limits: the listing does not describe a reminder schedule you set yourself, and the spoken Daily Word is in Premium. More on the app: " + BV_PAGE + ", also on " + BV_PLAY + ". Suits: people who want a short daily prayer with a calendar of the days they prayed, plus Bible videos and audio in the same app."]),
    },
    who_h="Which one fits which kind of reminder",
    who=[("Prayminder", "if you want to be nudged several times a day to pray for your own list."),
         ("Echo Prayer", "if you also pray for other people and want reminders for shared and group prayers."),
         ("Prayer Notebook", "if you want a plain notebook with an alert at a set time and can live with an older app."),
         ("Daily Prayer App", "if you want set times of prayer through the day with a notification for each."),
         ("Hallow", "if you want the reminder to open a guided audio prayer."),
         ("Bible Videos", "if you want one short prayer a day, a notification for the morning devotion and a calendar of the days you prayed.")],
    use_h="Where prayer reminder apps help most",
    use=[("Making prayer a daily habit.", "Prayminder lists a record of how your prayer rhythm is growing, and Bible Videos shows the days you prayed on a calendar."),
         ("Remembering people you said you would pray for.", "Echo Prayer and Prayer Notebook keep a list of prayers and let you mark them answered."),
         ("Praying at set times.", "Daily Prayer App lists notifications for four prayer times, and Prayer Notebook lists an alert at a specific time or date."),
         ("Having something to pray with when the reminder arrives.", "Hallow lists guided sessions of 5, 10 or 15 minutes, and Bible Videos has a daily verse, reflection and prayer.")],
    method=("We read each app's US App Store page and the App Store lookup service on 1 January 2027, and took versions, ratings and update dates from them. "
            "We searched the store for the phrase the App Store suggests, prayer reminder, and kept Christian apps whose own description lists a reminder or a notification for prayer, plus Bible Videos. "
            "Apps for Muslim prayer times, such as Muslim Pro, Azan and FivePrayer, answer a different question and are not ranked here. "
            "Rankings of daily Bible and prayer apps, Christian meditation and morning prayer are separate lists. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best prayer reminder app for iPhone?",
          "It depends on how you pray. Prayminder lists reminders across the day for your own prayers and Scripture, Echo Prayer lists push and email reminders for your prayers and group prayers, Daily Prayer App lists custom notifications for four prayer times, and Hallow lists prayer reminders for guided audio prayers."),
         ("Is there a prayer reminder app that works without an account?",
          "Prayminder says it is free, private by design and works without an account. The other listings do not say whether an account is needed, so check the first screen after you install."),
         ("Can I set a reminder for a specific time?",
          "Prayer Notebook lists a reminder alert for a prayer at a specific time or date, Daily Prayer App lists custom notifications for each of its four prayer times, and Prayminder lists your own reminder schedule."),
         ("Do these apps remind you to pray for other people?",
          "Echo Prayer lists reminders for prayers others have shared with you and for your groups, and Prayer Notebook lets you assign a contact to a prayer and message them when you have prayed. Prayminder groups prayers under headings such as family, church or work."),
         ("Can I see which days I prayed?",
          "Prayminder lists a simple record of how your prayer rhythm is growing, and Bible Videos says the days you prayed show on your calendar. The other listings do not describe a history of days prayed.")],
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
