# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best voice keyboard apps for iPhone (2026)» (12 dic 2026), solo EN.

Termino: «voice keyboard» (sugerencias de busqueda de la App Store, EE. UU., 12 dic 2026). App nuestra: Voice to Text Keyboard & Notes (id 6834709098).
Misma estructura que posts_dec11.py. Datos de la competencia: fichas de la App Store de EE. UU. y servicio lookup, leidos el 12 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup).
"""
import html
import json
import re

ISO = "2026-12-12"
DATE = "12 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

VT_URL = "https://apps.apple.com/us/app/voice-to-text-keyboard-notes/id6834709098"
VT_PAGE = '<a href="../speakboard/">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "grammarly": app("Grammarly: AI Keyboard & Voice", "1158877342", "grammarly-ai-keyboard-voice"),
    "wispr": app("Wispr Flow", "6497229487", "wispr-flow"),
    "dun": app("Dun: AI Voice Keyboard", "6792556839", "dun-ai-voice-keyboard"),
    "vt": ("Voice to Text Keyboard & Notes", VT_URL),
    "nano": app("NanoVoice: AI Voice Keyboard", "6760539688", "nanovoice-ai-voice-keyboard"),
    "voquill": app("Voquill | AI Voice Keyboard", "6759206881", "voquill-ai-voice-keyboard"),
}
# Rivales: el nombre de la tabla enlaza a su web oficial (sellerUrl del lookup de iTunes), no a la ficha.
OFFICIAL = {
    "grammarly": "https://grammarly.com",
    "wispr": "https://wisprflow.ai",
    "dun": "https://meetdun.com",
    "voquill": "https://voquill.com/",
}
# NanoVoice no tiene sellerUrl en el lookup: enlaza a su ficha.

SRC_INTRO = "App Store pages (US store) and the App Store lookup service, all read on 12 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-voice-keyboard-apps-iphone",
    h1="Best Voice Keyboard Apps for iPhone (2026)",
    section="Voice",
    desc="Six voice keyboard apps for iPhone compared from their US App Store pages on 12 December 2026: Grammarly, Wispr Flow, Dun, Voice to Text, NanoVoice and Voquill, with what each does with your voice, price model and limits.",
    stand="Six keyboards that let you talk instead of type, compared from their App Store listings: how they clean up your words, where the audio is processed, and what you pay.",
    short=("<strong>Short answer: Wispr Flow is the best-known dedicated voice keyboard, and its listing says dictation is free with a weekly word limit before Pro. "
           "Grammarly adds voice dictation with automatic cleanup to a full writing keyboard, while Dun, NanoVoice and Voice to Text say they transcribe on the iPhone itself, so your voice is not sent to a server. "
           "Voice to Text also works offline once its speech model is downloaded.</strong>"),
    note=("Checked on 12 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The order is not a score."),
    order=["wispr", "grammarly", "dun", "vt", "nano", "voquill"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "US ratings (count)"),
    rows={
        "wispr": ("Dictation that removes filler words, plus meeting notes, in 100+ languages", "Free with a weekly word limit; Pro for unlimited dictation (price not in the listing text)", "about 21,500"),
        "grammarly": ("A full AI writing keyboard with voice dictation and automatic cleanup", "Free; Premium adds more suggestions (price not in the listing text)", "about 230,800"),
        "dun": ("On-device dictation with writing styles and built-in translation", "Pro subscription or one-time purchase required; prices shown before purchase", "about 130"),
        "vt": ("A voice keyboard that works offline, plus a Mac shortcut and notes from Apple Watch", "Free to download; the listing says dictation on iPhone needs Pro (monthly or annual)", "none yet"),
        "nano": ("Private, offline dictation in 99 languages with no account", "Free to download; price not in the listing text", "about 13"),
        "voquill": ("Dictation that rewrites run-on speech into clean sentences in a chosen tone", "Free with a daily word limit; Pro for unlimited words", "about 12"),
    },
    secs={
        "wispr": ("Wispr Flow: the dedicated voice keyboard",
                  ["The listing calls it an AI voice keyboard that turns speech into text in apps like Messages, Gmail, Slack, WhatsApp, ChatGPT and Notion, removing filler words and handling punctuation and formatting. "
                   "It adds a personal dictionary, quiet whispered dictation, 100+ languages, and a Notetaker that records in-person meetings into a transcript, summary and action items. About 21,500 ratings, updated 11 December 2026.",
                   "Limits: dictation is free only up to a weekly word limit, and the listing does not state the Pro price. Suits: heavy daily dictators who want polish and meeting notes in one app. "
                   "We compare it with other options in our <a href=\"best-wispr-flow-alternatives-iphone-mac.html\">Wispr Flow alternatives</a> guide."]),
        "grammarly": ("Grammarly: a writing keyboard that also listens",
                      ["The listing describes an AI keyboard with spelling, grammar and conciseness suggestions in 20+ languages, generative rewrites, tone detection and voice dictation with automatic cleanup that removes filler words and fixes grammar. "
                       "It says audio is never stored once you are done. It has by far the most ratings here, about 230,800.",
                       "Limits: you can type in 6 languages, and several features, such as tone transformations and advanced suggestions, are Premium only per the listing. Suits: people who want one keyboard for typing, correcting and dictating."]),
        "dun": ("Dun: dictation that stays on the phone",
                ["The listing says Dun runs speech recognition on your iPhone, the microphone is on only while you dictate, and there is no account and no training on your speech. "
                 "It offers writing styles from exact to polished and translates your voice into another language in the same text field. About 130 ratings, updated 6 December 2026.",
                 "Limits: Dun Pro, as a weekly, monthly or yearly subscription or a one-time purchase, is required to dictate at all, and it needs iOS 26. Suits: people who value on-device privacy and want style and translation controls."]),
        "vt": ("Voice to Text Keyboard & Notes: offline dictation across iPhone, Mac and Watch",
               ["Per its App Store listing, you switch to the Voice to Text keyboard, tap Speak and your words appear in the text field of the app you are in, with recent dictations kept as chips above the keys and a searchable history. "
                "The iPhone transcribes on the device, recordings are not uploaded, and after a one-time download of the speech model it works without internet, in airplane mode too. "
                "It lists more than 25 languages, a Mac shortcut that types where your cursor is, and Apple Watch notes of up to 2 minutes written on your iPhone.",
                "Limits: it has no ratings yet, no writing styles or translation, and the listing says dictation on iPhone requires Pro, as a monthly plan or an annual plan with a 3-day trial for eligible users. "
                "Pro lists unlimited words, sessions of up to 20 minutes and full history. More on the app: " + VT_PAGE + ". Suits: private, offline dictation that follows you to the Mac and the wrist."]),
        "nano": ("NanoVoice: private by design",
                 ["The listing says transcription is on the device, audio and transcripts stay on your iPhone, it works offline and needs no account. "
                  "It lists 99 languages in multilingual mode, smart formatting and replacements for names and acronyms, and starting or stopping dictation from the Action Button while the keyboard is open. About 13 ratings, updated 8 December 2026.",
                  "Limits: very few ratings, and the listing does not state its price. Suits: someone who wants private dictation without an account."]),
        "voquill": ("Voquill: speech rewritten into clean sentences",
                    ["The listing says Voquill removes filler words, restructures run-on thoughts into clear sentences and lets you pick a style such as Polished, Email or Formal from the keyboard. "
                     "It is free with a daily word limit, and Pro adds unlimited words, advanced AI post-processing and custom tones. About 12 ratings, last updated 16 November 2026.",
                     "Limits: very few ratings, and the listing does not say where your audio is processed. Suits: people who want their speech turned into polished text, not a literal transcript."]),
    },
    who_h="Who should use what",
    who=[("Wispr Flow", "if you dictate a lot and also want meeting notes."),
         ("Grammarly", "if you want a single keyboard that corrects, rewrites and dictates."),
         ("Dun", "if you want on-device dictation with styles and translation."),
         ("Voice to Text", "if you want offline dictation that also works on your Mac and from Apple Watch."),
         ("NanoVoice", "if you want private dictation with no account."),
         ("Voquill", "if you want your speech rewritten into a chosen tone.")],
    use_h="Where a voice keyboard helps most",
    use=[("Replying while walking or carrying things.", "Wispr Flow, Dun and Voquill list dictation into messaging and email apps."),
         ("When privacy matters.", "Dun, NanoVoice and Voice to Text say transcription is on the device, and Grammarly says audio is not stored."),
         ("With no signal.", "NanoVoice and Voice to Text say they work offline."),
         ("Writing in more than one language.", "Dun translates your voice, Wispr Flow lists 100+ languages and NanoVoice lists 99.")],
    method=("We read each app's US App Store page and the App Store lookup service on 12 December 2026, and took rating counts, versions and update dates from them. "
            "We searched the store for voice keyboard apps and kept apps whose own description centres on dictating into any text field, including one large writing keyboard with voice dictation. "
            "We did not install or test any app. Rating counts are rounded. Prices are only those the listing text states."),
    faq=[("What is the best voice keyboard app for iPhone?",
          "It depends on what you want. Wispr Flow is the best-known dedicated voice keyboard, Grammarly adds dictation to a writing keyboard, "
          "and Dun, NanoVoice and Voice to Text say they transcribe on the device. Check each payment sheet before you decide."),
         ("Is there a voice keyboard that works offline?",
          "NanoVoice's listing says it works offline, and Voice to Text's listing says it works without internet, in airplane mode too, after the speech model has been downloaded once."),
         ("Do voice keyboards send my voice to the cloud?",
          "Dun, NanoVoice and Voice to Text say transcription happens on your iPhone. Grammarly says audio is never stored. Wispr Flow and Voquill do not say in their listing text where audio is processed, so read their privacy policies."),
         ("Can I use a voice keyboard for free?",
          "Wispr Flow and Voquill list a free tier with a word limit, Grammarly's keyboard is free with Premium features, and Dun and Voice to Text need a paid plan to dictate on iPhone per their listings."),
         ("Does a voice keyboard work in every app?",
          "A keyboard works wherever iOS shows a keyboard. You have to add it in iOS keyboard settings first, and some keyboards ask for Full Access, so check what each app says about it.")],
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
