# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best voice to text notes apps for iPhone (2026)» (13 dic 2026), solo EN.

Termino: «voice to text notes» (sugerencias de busqueda de la App Store, EE. UU., 13 dic 2026). App nuestra: Voice to Text Keyboard & Notes (id 6834709098).
Misma estructura que posts_dec12.py. Datos de la competencia: fichas de la App Store de EE. UU. y servicio lookup, leidos el 13 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup).
"""
import html
import json
import re

ISO = "2026-12-13"
DATE = "13 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

VT_URL = "https://apps.apple.com/us/app/voice-to-text-keyboard-notes/id6834709098"
VT_PAGE = '<a href="../speakboard/">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "otter": app("Otter Transcribe Voice Notes", "1276437113", "otter-transcribe-voice-notes"),
    "voicenotes": app("Voicenotes AI Notes & Meetings", "6483293628", "voicenotes-ai-notes-meetings"),
    "speakapp": app("SpeakApp AI: Voice Notes", "6468764490", "speakapp-ai-voice-notes"),
    "vt": ("Voice to Text Keyboard & Notes", VT_URL),
    "transcribe": app("Transcribe - Speech to Text", "1241342461", "transcribe-speech-to-text"),
    "ibn": app("Voice to Text - Speech Notes", "1124772331", "voice-to-text-speech-notes"),
}
# Rivales: el nombre de la tabla enlaza a su web oficial (sellerUrl del lookup de iTunes), no a la ficha.
OFFICIAL = {
    "otter": "https://otter.ai",
    "voicenotes": "https://voicenotes.com/",
    "transcribe": "https://transcribe.com",
    "ibn": "https://ibn-software.com/",
}
# SpeakApp no tiene sellerUrl en el lookup: enlaza a su ficha.

SRC_INTRO = "App Store pages (US store) and the App Store lookup service, all read on 13 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-voice-to-text-notes-apps-iphone",
    h1="Best Voice to Text Notes Apps for iPhone (2026)",
    section="Voice",
    desc="Six voice to text notes apps for iPhone compared from their US App Store pages on 13 December 2026: Otter, Voicenotes, SpeakApp, Voice to Text, Transcribe and Voice to Text - Speech Notes, with what each does with your voice, price model and limits.",
    stand="Six apps that turn what you say into notes you can keep, compared from their App Store listings: meeting recorders, AI note takers and dictation notes, with what you pay.",
    short=("<strong>Short answer: Otter is the best-known option for transcribed meetings and voice notes, with about 92,300 ratings, and Voicenotes is the pick if you want AI summaries and 100+ languages. "
           "For quick dictated notes, Voice to Text says the iPhone transcribes on the device, with notes from Apple Watch, while Transcribe lists a 30-minute trial for turning audio and video files into text.</strong>"),
    note=("Checked on 13 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The order is not a score."),
    order=["otter", "voicenotes", "speakapp", "vt", "transcribe", "ibn"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "US ratings (count)"),
    rows={
        "otter": ("Real-time transcripts of meetings, interviews and lectures with summaries", "Free to start; Otter Pro subscription (price not in the listing text)", "about 92,300"),
        "voicenotes": ("Voice notes with instant transcription, AI summaries and recall, in 100+ languages", "Free to download; price not in the listing text", "about 7,400"),
        "speakapp": ("Tap-to-record voice notes turned into clean, ready-to-use text", "Free to download; price not in the listing text", "about 9,900"),
        "vt": ("Dictated notes saved in a searchable history, with Mac and Apple Watch", "Free to download; the listing says dictation on iPhone needs Pro (monthly or annual)", "none yet"),
        "transcribe": ("Turning audio, video and live speech into text in 100+ languages", "30 minutes free; Transcribe PRO subscription (price not in the listing text)", "about 11,100"),
        "ibn": ("Dictation, file transcription and translation in one app", "Free to download; subscriptions (prices not in the listing text)", "about 11,400"),
    },
    secs={
        "otter": ("Otter: transcripts for meetings and conversations",
                  ["The listing says Otter transcribes meetings, interviews, lectures and everyday conversations in real time, with an AI meeting assistant that writes notes, captures slides and generates summaries. "
                   "It is available in English, Spanish, French and Japanese, works with Zoom, Google Meet and Microsoft Teams, and lists Otter Pro for more playback speeds, skipping silence and bulk export. About 92,300 ratings, updated 5 December 2026.",
                   "Limits: it is built around meetings, and the listing does not state the Pro price. Suits: people who record conversations and want summaries."]),
        "voicenotes": ("Voicenotes: notes you can ask questions of",
                       ["The listing says you hit record and Voicenotes transcribes your speech, summarizes what matters and lets you ask your AI to recall details, dates and decisions later. "
                        "It lists transcription in 100+ languages, search across everything you recorded, apps for iOS, macOS and watchOS, and connections to Notion, Todoist, Readwise, WhatsApp via a bot and Zapier. About 7,400 ratings, updated 11 December 2026.",
                        "Limits: the listing does not state its price. Suits: people who think out loud and want notes that turn into summaries and content."]),
        "speakapp": ("SpeakApp: one tap, clean text",
                     ["The listing says SpeakApp captures your voice with a single tap and turns it into text, for meetings, voice notes, lectures, brainstorms and emails, with grammatically correct, punctuated text free of filler words. "
                      "It lists voice translation across languages and says your data stays confidential and is not shared with third parties. About 9,900 ratings, updated 11 December 2026.",
                      "Limits: the listing does not state its price. Suits: people who want a quick tap-and-talk note that comes back cleaned up."]),
        "vt": ("Voice to Text Keyboard & Notes: dictated notes on iPhone, Mac and Watch",
               ["Per its App Store listing, you switch to the Voice to Text keyboard, tap Speak and your words appear in the text field of the app you are in, and every dictation is kept in a history you can search. "
                "On Apple Watch you dictate a note of up to 2 minutes and it appears written on your iPhone, transcribed on the device, and a Journal records until you tap Stop and is written day by day. "
                "It lists more than 25 languages and a Mac shortcut that types where your cursor is.",
                "Limits: it has no ratings yet, it does not summarize or transcribe files, and the listing says dictation on iPhone requires Pro, as a monthly plan or an annual plan with a 3-day trial for eligible users. "
                "More on the app: " + VT_PAGE + ". Suits: quick dictated notes that you paste anywhere, kept on your own devices."]),
        "transcribe": ("Transcribe: audio and video files to text",
                       ["The listing says it transcribes voice notes, meetings, interviews, lectures and videos in 100+ languages and dialects, live with a built-in recorder or from an uploaded audio or video file, "
                        "and it even lists phone calls and WhatsApp voice messages. It says you get 30 free minutes to try, and Transcribe PRO adds unlimited live transcription, five more hours of file transcription a month and exports to DOCX, PDF and SRT. About 11,100 ratings, updated 7 August 2026.",
                        "Limits: the PRO price is not in the listing text, and the latest update is older than most apps here. Suits: turning existing recordings into text."]),
        "ibn": ("Voice to Text - Speech Notes: dictation plus transcription and translation",
                ["The listing says you can dictate notes, messages and journal entries in real time in more than 40 languages, transcribe voice memos, audio files, recordings, videos and YouTube links in over 100 languages, "
                 "and translate speech or text into more than 40 languages. It syncs across iPhone, iPad, Mac and Apple Watch with iCloud and lists an optional dictation privacy mode, depending on device capabilities. About 11,400 ratings, updated 11 November 2026.",
                 "Limits: subscription prices are not in the listing text. Suits: people who want dictation, file transcription and translation in one place."]),
    },
    who_h="Who should use what",
    who=[("Otter", "if your notes come from meetings and conversations."),
         ("Voicenotes", "if you want summaries and a notes library you can query."),
         ("SpeakApp", "if you want one tap and cleaned-up text."),
         ("Voice to Text", "if you want dictated notes from the keyboard, Mac and Apple Watch, transcribed on the device."),
         ("Transcribe", "if you have recordings or videos to turn into text."),
         ("Voice to Text - Speech Notes", "if you want dictation, transcription and translation together.")],
    use_h="Where voice to text notes help most",
    use=[("Meetings and lectures.", "Otter, Transcribe and SpeakApp list them."),
         ("Ideas on the go.", "Voicenotes, SpeakApp and Voice to Text list quick spoken notes, and Voice to Text lists Apple Watch notes."),
         ("Existing recordings.", "Transcribe and Voice to Text - Speech Notes say they transcribe audio and video files."),
         ("Keeping audio on your devices.", "Voice to Text says its iPhone transcribes on the device and audio and text stay on your devices.")],
    method=("We read each app's US App Store page and the App Store lookup service on 13 December 2026, and took rating counts, versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests for voice to text notes and kept apps whose own description centres on turning speech into notes or transcripts. "
            "We did not install or test any app. Rating counts are rounded. Prices are only those the listing text states."),
    faq=[("What is the best voice to text notes app for iPhone?",
          "It depends on what you record. Otter has about 92,300 ratings and is built around meetings, Voicenotes adds AI summaries in 100+ languages, "
          "Transcribe turns audio and video files into text, and Voice to Text keeps dictated notes in a searchable history. Check each payment sheet before you decide."),
         ("Can I turn a voice recording into text on iPhone?",
          "Transcribe says it transcribes uploaded audio and video files, and Voice to Text - Speech Notes says it transcribes voice memos, audio files, recordings and YouTube links. Otter and Voicenotes transcribe what you record in the app."),
         ("Is there a voice notes app that transcribes on the device?",
          "Voice to Text's listing says your iPhone transcribes on the device and audio and text stay on your devices. The other listings here do not say where the audio is processed, so read their privacy policies."),
         ("Can I take voice notes from Apple Watch?",
          "Voicenotes lists a watchOS app, and Voice to Text lists notes of up to 2 minutes dictated on Apple Watch and written on your iPhone, plus a Journal that records until you stop."),
         ("Are voice to text notes apps free?",
          "Most are free to download and paid for full use. Transcribe lists 30 free minutes, Otter and Voicenotes can be started without paying per their listings, and Voice to Text needs Pro to dictate on iPhone. Check the payment sheet.")],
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
