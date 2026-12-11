# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best voice journal apps for iPhone (2026)» (11 dic 2026), solo EN.

Termino: «voice journal» (sugerencias de busqueda de la App Store, EE. UU., 11 dic 2026). App nuestra: Voice to Text Keyboard & Notes (id 6834709098).
Misma estructura que posts_dec10.py. Datos de la competencia: fichas de la App Store de EE. UU. y servicio lookup, leidos el 11 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup).
"""
import html
import json
import re

ISO = "2026-12-11"
DATE = "11 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

VT_URL = "https://apps.apple.com/us/app/voice-to-text-keyboard-notes/id6834709098"
VT_PAGE = '<a href="../speakboard/">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "untold": app("Untold - Voice Journal", "6451427834", "untold-voice-journal"),
    "glimpse": app("Glimpse - Voice Journal", "6744384970", "glimpse-voice-journal"),
    "journal": app("Journal (Apple)", "6447391597", "journal"),
    "vt": ("Voice to Text Keyboard & Notes", VT_URL),
    "lifelog": app("Lifelog: Daily Voice Journal", "6755670819", "lifelog-daily-voice-journal"),
    "pillow": app("pillowtalk - voice reflection", "6484401671", "pillowtalk-voice-reflection"),
}
# Rivales: el nombre de la tabla enlaza a su web oficial (sellerUrl del lookup de iTunes), no a la ficha.
OFFICIAL = {
    "untold": "https://untoldapp.com",
    "glimpse": "https://www.glimpseapp.ai/",
    "journal": "https://www.apple.com/apps",
    "lifelog": "https://www.lifelogdoodles.com",
    "pillow": "https://talkpillowtalk.com",
}

SRC_INTRO = "App Store pages (US store) and the App Store lookup service, all read on 11 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-voice-journal-apps-iphone",
    h1="Best Voice Journal Apps for iPhone (2026)",
    section="Voice",
    desc="Six apps for journaling by voice on iPhone compared from their US App Store pages on 11 December 2026: Untold, Glimpse, Apple Journal, Voice to Text, Lifelog and pillowtalk, with what each does with your words, privacy and limits.",
    stand="Six apps for keeping a journal by talking instead of typing, compared from their App Store listings: what they do with your voice, what stays private, and who each one suits.",
    short=("<strong>Short answer: Apple's own Journal app is the simplest free start, since its listing says it transcribes a voice recording into the entry automatically and syncs through iCloud. "
           "Glimpse and Untold add AI replies and prompts to a spoken journal, and Lifelog turns each recording into a searchable calendar. "
           "For a plain, private journal from your wrist, Voice to Text records on Apple Watch and your iPhone writes it up on the device.</strong>"),
    note=("Checked on 11 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The order is not a score."),
    order=["journal", "glimpse", "untold", "vt", "lifelog", "pillow"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "US ratings (count)"),
    rows={
        "journal": ("A simple journal with photos, places and a voice recording that is transcribed", "Free", "about 352,000"),
        "glimpse": ("Spoken entries, AI replies, summaries and a chat with your journal", "Free to download; subscription price not in the listing text", "about 380"),
        "untold": ("An encrypted journal with speech-to-text, prompts and follow-up questions", "Free to download; subscription price not in the listing text", "about 2,300"),
        "vt": ("A voice journal you start on Apple Watch, written up on your iPhone and searchable by day", "Free to download; the listing says dictation on iPhone needs Pro (monthly or annual)", "none yet"),
        "lifelog": ("A private audio diary shown as a calendar, with transcripts and a doodle per entry", "Free to download; subscription mentioned, price not in the listing text", "about 94"),
        "pillow": ("Talking or typing to an AI that replies, with transcripts in 99+ languages", "Free to download; price not in the listing text", "about 360"),
    },
    secs={
        "journal": ("Journal (Apple): the free default",
                    ["The listing describes capturing entries with photos, videos, audio recordings, places and your state of mind, with journaling suggestions made on the device and entries stored in iCloud. "
                     "It says you can record your voice into an entry and have it transcribed automatically. About 352,000 ratings on the US store, the most on this list.",
                     "Limits: it is a general journal, so there is no AI conversation about your entries, and it needs iOS 17.2 or later per the listing. Suits: anyone who wants a free, no-account start."]),
        "glimpse": ("Glimpse: speak, then talk back",
                    ["The listing says you speak your thoughts and they become transcribed entries, with AI replies, summaries of daily, weekly or monthly reflections, prompts, and a chat with your journal. "
                     "Entries can have password or biometric protection and an encrypted cloud backup. About 380 ratings, updated 10 December 2026.",
                     "Limits: the AI features mean your entries are processed by an AI service, and the listing does not state the price. Suits: people who want a journal that responds."]),
        "untold": ("Untold: journaling with prompts and AI follow-ups",
                   ["The listing says everything you share is encrypted, that speech-to-text lets you journal as fast as you think, and that prompts follow up on your entries. "
                    "It also describes a feed of short stories and personality breakdowns written about you. About 2,300 ratings.",
                    "Limits: English only per the listing, and the price is not in the text. Suits: people who want guidance and reflection built in."]),
        "vt": ("Voice to Text Keyboard & Notes: a wrist-first voice journal",
               ["Per its App Store listing, the Journal starts on your Apple Watch and records until you tap Stop. Your iPhone then writes what was said in the Journal tab, day by day, and you can search it. "
                "The listing says audio and text stay on your devices and that the iPhone transcribes on the device, so recordings are not uploaded. "
                "The app is mainly a dictation keyboard, with a Mac shortcut, and it lists more than 25 languages.",
                "Limits: it has no prompts, mood tracking or AI replies, and it is a dictation app first. The listing says dictation on iPhone requires Pro, as a monthly plan or an annual plan with a 3-day trial for eligible users, and does not say which plan covers the Watch Journal. "
                "More on the app: " + VT_PAGE + ". Suits: a private, searchable log you start from your wrist."]),
        "lifelog": ("Lifelog: a calendar of your voice",
                    ["The listing calls it a private audio diary: press record and it transcribes your words, suggests a title and gives each entry a custom black-ink doodle, laid out by day, week and month. "
                     "Transcripts are searchable, and playback highlights the words as you listen. About 94 ratings.",
                     "Limits: recordings and transcripts are stored in a private account rather than only on the device, and it mentions a subscription without a price in the text. Suits: people who like a visual calendar of entries."]),
        "pillow": ("pillowtalk: a journal that answers",
                   ["The listing says you talk or type, the AI replies with insights, and there are guided prompts, transcripts in 99+ languages, and encryption at rest (AES-256) and in transit. "
                    "It suggests recording dreams and venting as uses. About 360 ratings; the latest version in the lookup dates from January 2026, the oldest on this list.",
                    "Limits: it is built around AI conversation. Suits: people who want to unpack feelings with prompts."]),
    },
    who_h="Who should use what",
    who=[("Journal (Apple)", "if you want a free, simple journal where a voice recording is transcribed for you."),
         ("Glimpse", "if you want AI summaries and a chat about your entries."),
         ("Untold", "if you want prompts and follow-up questions."),
         ("Voice to Text", "if you want to start an entry from Apple Watch and keep the text on your devices."),
         ("Lifelog", "if you want a calendar view of everything you said."),
         ("pillowtalk", "if you want to talk through feelings and get replies.")],
    use_h="Where a voice journal helps most",
    use=[("On a walk or a commute.", "Talking is faster than typing: Glimpse and Untold list speech-to-text, and Voice to Text starts from the Watch."),
         ("Before bed.", "pillowtalk's listing mentions recording dreams, and Lifelog is built around one-minute or longer recordings at the end of the day."),
         ("When privacy matters.", "Voice to Text says audio and text stay on your devices, Untold says everything is encrypted, and Glimpse lists optional password or biometric lock."),
         ("Searching later.", "Voice to Text lets you search the Journal tab, and Lifelog lists full-text search across entries.")],
    method=("We read each app's US App Store page and the App Store lookup service on 11 December 2026, and took rating counts, versions and update dates from them. "
            "We searched the store for voice journal apps and kept apps whose own description centres on journaling by voice, plus Apple's Journal as the built-in baseline. "
            "We did not install or test any app. Rating counts are rounded. Prices are only those the listing text states."),
    faq=[("What is the best voice journal app for iPhone?",
          "It depends on what you want back. Apple's Journal is free and transcribes a voice recording into an entry. Glimpse and pillowtalk reply with AI, Untold adds prompts, Lifelog shows a calendar, "
          "and Voice to Text keeps a private log you start from Apple Watch."),
         ("Can I journal with my voice for free?",
          "Apple's Journal app is free and its listing says a recording can be transcribed automatically. The other apps are free to download, but several mention subscriptions, so check each payment sheet."),
         ("Which voice journal apps keep my recordings on my phone?",
          "Voice to Text's listing says audio and text stay on your devices and the iPhone transcribes on the device. Apple's Journal stores entries in iCloud. Lifelog says recordings are stored in a private account, "
          "and Glimpse lists an encrypted cloud backup."),
         ("Can I start a journal entry from Apple Watch?",
          "Voice to Text lists a Journal you start on Apple Watch, written up on your iPhone. We did not find Apple Watch support in the listing text of the other apps here."),
         ("Do these apps work in other languages?",
          "Voice to Text lists more than 25 languages and pillowtalk lists transcripts in 99+ languages. Untold lists English only. Check the other listings before you download.")],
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
