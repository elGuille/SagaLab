# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best offline dictation apps for iPhone (2026)» (14 dic 2026), solo EN.

Termino: «offline dictation» (sugerencias de busqueda de la App Store, EE. UU., 14 dic 2026). App nuestra: Voice to Text Keyboard & Notes (id 6834709098).
Misma estructura que posts_dec13.py. Datos de la competencia: fichas de la App Store de EE. UU. y servicio lookup, leidos el 14 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup).
"""
import html
import json
import re

ISO = "2026-12-14"
DATE = "14 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

VT_URL = "https://apps.apple.com/us/app/voice-to-text-keyboard-notes/id6834709098"
VT_PAGE = '<a href="../speakboard/">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "wn": app("Whisper Notes - Speech to Text", "6447090616", "whisper-notes-speech-to-text"),
    "hex": app("Hex: voice dictation keyboard", "6836837368", "hex-voice-dictation-keyboard"),
    "eloquent": app("Google AI Edge Eloquent", "6756505519", "google-ai-edge-eloquent"),
    "keysay": app("KeySay: Private Dictation", "6762168533", "keysay-private-dictation"),
    "dictly": app("Dictly: On-device dictation", "6752733596", "dictly-on-device-dictation"),
    "lt": app("LocalTyper: Offline Dictation", "6828223966", "localtyper-offline-dictation"),
    "vt": ("Voice to Text Keyboard & Notes", VT_URL),
}
# Rivales: el nombre de la tabla enlaza a su web oficial (sellerUrl del lookup de iTunes), no a la ficha.
OFFICIAL = {
    "wn": "https://whispernotes.app",
    "hex": "https://anoma.ly/hex",
    "keysay": "https://keysay.app",
    "dictly": "https://dictly.app",
    "lt": "https://vladmon-1981.github.io/localtyper/",
}
# Google AI Edge Eloquent no tiene sellerUrl en el lookup: enlaza a su ficha.

SRC_INTRO = "App Store pages (US store) and the App Store lookup service, all read on 14 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-offline-dictation-apps-iphone",
    h1="Best Offline Dictation Apps for iPhone (2026)",
    section="Voice",
    desc="Seven offline dictation apps for iPhone compared from their US App Store pages on 14 December 2026: Whisper Notes, Hex, Google AI Edge Eloquent, KeySay, Dictly, LocalTyper and Voice to Text, with what each says about on-device speech, price model and limits.",
    stand="Seven apps that turn speech into text on the iPhone itself, compared from their App Store listings: keyboards, note apps and a Google dictation app, with what you pay and what each needs.",
    short=("<strong>Short answer: Whisper Notes is the most-rated offline option, with about 760 ratings, a one-time $7.99 price and on-device models, and Hex is the keyboard to try first if you want dictation with no account or subscription, per its listing. "
           "Google AI Edge Eloquent cleans up filler words on the device, KeySay and LocalTyper run speech recognition locally in a keyboard, and Voice to Text says its iPhone transcribes on the device and works in airplane mode after a one-time speech model download.</strong>"),
    note=("Checked on 14 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is ordered by number of ratings, most first, and the apps with none yet go last. It is not a score."),
    order=["wn", "hex", "eloquent", "keysay", "dictly", "lt", "vt"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "US ratings (count)"),
    rows={
        "wn": ("Live offline transcription, voice memos and a voice keyboard, with your choice of on-device model", "$7.99 one-time purchase, no subscription (per its listing)", "about 760"),
        "hex": ("A keyboard you talk to, free of accounts and subscriptions", "Free; the listing says no account, no subscription and no cloud", "about 140"),
        "eloquent": ("Dictation that removes filler words and fixes self-corrections, on the device", "Free to download; price not in the listing text", "about 34"),
        "keysay": ("A voice keyboard using the open-source Whisper model locally", "Free to download; the listing says one purchase unlocks unlimited dictation", "7"),
        "dictly": ("On-device dictation with workflows that format the text", "Free to download; Pro unlocks more features (price not in the listing text)", "4"),
        "lt": ("Offline dictation in a keyboard, with your own voice and start and stop phrases", "Free to download; Pro lifts a word limit (one-time or one-year, price not in the listing text)", "none yet"),
        "vt": ("Dictation in any app, on Mac and on Apple Watch, with a searchable history", "Free to download; the listing says dictation on iPhone needs Pro (monthly or annual)", "none yet"),
    },
    secs={
        "wn": ("Whisper Notes: the most-rated, one purchase, fully offline",
               ["The listing says Whisper Notes turns voice memos, lectures, interviews and meetings into text live as you speak, with speaker labels, 100% offline on your iPhone and iPad. "
                "You choose the on-device model (Parakeet, Whisper, SenseVoice, or Apple Speech on iOS 26), it lists 99 languages through Whisper, records from the Lock Screen, Control Center, Action button or Apple Watch, and includes a voice keyboard. "
                "It says it is a one-time purchase with no subscription, no in-app purchases and no ads. About 760 ratings, updated 1 December 2026, iOS 18.0 or later.",
                "Limits: it is a paid app ($7.99 in the US) and needs iOS 18. Suits: people who want long recordings and a keyboard, all processed on the device."]),
        "hex": ("Hex: a keyboard you can talk to",
                ["The listing says you tap the Hex key in any app, say what you mean and your words land where you are typing, with a Control Center control and an Action Button shortcut. "
                 "It says what you say is turned into text on your iPhone and never sent anywhere, there is no account, no subscription and no cloud, and once a language's speech model is downloaded, dictation works offline. "
                 "It lists spoken punctuation in six languages, swipe typing in English and Spanish and keyboards for many languages. About 140 ratings, updated 8 December 2026, iOS 18.0 or later.",
                 "Limits: it needs iOS 18 and has a modest number of ratings. Suits: people who want a full keyboard with dictation built in."]),
        "eloquent": ("Google AI Edge Eloquent: dictation that edits itself",
                     ["The listing says it is a dictation app from Google, powered by Gemma, that uses on-device models to turn speech into clean text, editing out filler words and mid-sentence self-corrections. "
                      "It says all machine learning processing runs on your device, with some advanced optional features requiring the cloud, and lists a personal dictionary learned from your vocabulary. "
                      "About 34 ratings, rated 17+, updated 5 November 2026, iOS 16.0 or later.",
                      "Limits: some optional features use the cloud, and the listing does not state a price. Suits: people who want polished text rather than a verbatim transcript."]),
        "keysay": ("KeySay: Whisper in a keyboard",
                   ["The listing says KeySay is a voice keyboard that turns speech into text entirely on your device with the open-source Whisper model, with no servers, analytics or ads, and says it works in Airplane Mode. "
                    "It lists custom vocabulary, your own fixes for misheard words, a cleanup step on iPhones with Apple Intelligence and a full QWERTY keyboard as well. It says one purchase unlocks unlimited dictation. "
                    "7 ratings, updated 23 November 2026, iOS 17.0 or later.",
                    "Limits: with only 7 ratings the score is early, and the price is not in the listing text. Suits: people who want local Whisper in a keyboard."]),
        "dictly": ("Dictly: on-device dictation with workflows",
                   ["The listing says Dictly turns your voice into styled text entirely on your device, with no cloud and no connection required, and lists real-time transcription, multi-language dictation, a custom dictionary, history and search. "
                    "Its Workflows transform your text into structured formats, and Pro unlocks unlimited workflows, dictionaries and sharing. 4 ratings, updated 7 April 2026, iOS 26.0 or later.",
                    "Limits: it needs iOS 26 and the latest update is older than most apps here. Suits: people who want formatted output, such as to-do lists, from a spoken note."]),
        "lt": ("LocalTyper: offline dictation with your own voice",
               ["The listing says audio never leaves your iPhone, recognition runs on the device and the recording is deleted right after it is recognized. "
                "It lists a \"My voice\" mode that types only you and cuts out other voices, start and stop phrases to dictate without touching the screen, automatic translation to English, a replacement dictionary and a Mac version. "
                "It says Pro lifts the word limit, as a one-time purchase or a one-year subscription. No ratings yet, updated 14 December 2026, iOS 17.0 or later.",
                "Limits: it has no ratings yet and the Pro price is not in the listing text. Suits: people who dictate in noisy rooms or want hands-free start and stop."]),
        "vt": ("Voice to Text Keyboard & Notes: offline after one download, on iPhone, Mac and Watch",
               ["Per its App Store listing, you switch to the Voice to Text keyboard, tap Speak and your words appear in the text field of the app you are in, and every dictation is kept in a history you can copy from. "
                "It says it transcribes on your iPhone, voice recordings are not uploaded, and after the one-time download of the speech model it works without internet, in airplane mode too. "
                "It lists more than 25 languages, Apple Watch notes of up to 2 minutes written on your iPhone and a Mac shortcut that types where your cursor is.",
                "Limits: it has no ratings yet, it does not transcribe files, and the listing says dictation on iPhone requires Pro, as a monthly plan or an annual plan with a 3-day trial for eligible users. "
                "More on the app: " + VT_PAGE + ". Suits: dictation that stays on your devices, across iPhone, Mac and Apple Watch."]),
    },
    who_h="Who should use what",
    who=[("Whisper Notes", "if you want long recordings and a keyboard processed offline, and prefer a one-time purchase."),
         ("Hex", "if you want a full keyboard with dictation and no account or subscription."),
         ("Google AI Edge Eloquent", "if you want polished text with filler words removed."),
         ("KeySay", "if you want Whisper running locally in a keyboard."),
         ("Dictly", "if you want spoken notes formatted into lists and messages."),
         ("LocalTyper", "if you want your own voice recognized and hands-free start and stop."),
         ("Voice to Text", "if you want dictation across iPhone, Mac and Apple Watch that stays on your devices.")],
    use_h="Where offline dictation helps most",
    use=[("Flights and weak signal.", "Whisper Notes, Hex, KeySay and Voice to Text say they work without a connection once models are on the phone."),
         ("Private conversations and notes.", "Hex, KeySay, LocalTyper and Voice to Text say audio is not uploaded."),
         ("Writing in any app.", "Hex, KeySay, LocalTyper, Whisper Notes and Voice to Text list a keyboard."),
         ("Quick notes from the wrist.", "Whisper Notes and Voice to Text list Apple Watch recording.")],
    method=("We read each app's US App Store page and the App Store lookup service on 14 December 2026, and took rating counts, versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests for offline dictation and kept apps whose own description says speech is recognized on the device. "
            "We did not install or test any app, so \"offline\" is what each listing claims. Rating counts are rounded. Prices are only those the listing text states."),
    faq=[("What is the best offline dictation app for iPhone?",
          "It depends on what you dictate. Whisper Notes has the most ratings, about 760, and is a one-time $7.99 purchase that works offline with on-device models. Hex is a free keyboard with no account or subscription per its listing, and Google AI Edge Eloquent cleans up filler words on the device."),
         ("Does dictation work without internet on iPhone?",
          "Several listings say so. Hex says dictation works offline once a language's speech model is downloaded, KeySay says to try it in Airplane Mode, and Voice to Text says it works without internet after a one-time download of the speech model."),
         ("Is there a dictation keyboard that never sends audio to a server?",
          "Hex, KeySay, LocalTyper and Voice to Text each say speech is recognized on your iPhone and not uploaded. Google AI Edge Eloquent says its processing runs locally, with some optional advanced features using the cloud."),
         ("Do offline dictation apps cost money?",
          "Most are free to download. Whisper Notes is $7.99 once, KeySay says one purchase unlocks unlimited dictation, LocalTyper and Dictly list a Pro tier, and Voice to Text lists Pro as a monthly or annual plan. Hex's listing says no subscription. Check the payment sheet in each app."),
         ("Can I dictate offline on Apple Watch or Mac?",
          "Voice to Text lists Apple Watch notes and a Mac shortcut, Whisper Notes lists Apple Watch recording and a Mac App Store version, and LocalTyper lists a Mac version.")],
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
