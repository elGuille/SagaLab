# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best Focus Sounds Apps for iPhone (2026)» (30 dic 2026), solo EN.

Termino: «focus sounds» (sugerencias de busqueda de la App Store, EE. UU., 30 dic 2026; variantes: adhd focus sounds, focus sounds & noise). App nuestra: White Noise Sleep Sounds: Drop (id 1462269642).
Angulo propio: sonidos para concentrarse o estudiar (ruido de colores, binaural, mezclas, temporizador, modo ADHD), distinto de los rankings de white noise, binaural beats, nature sounds, rain y ocean. Misma estructura que posts_dec29.py, sin columna de valoraciones.
Datos de la competencia: servicio lookup de iTunes, leidos el 30 dic 2026. Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas.
Los rivales con web de producto propia (sellerUrl) enlazan a ella; los demas, a su ficha de la App Store sin pt.
"""
import html
import json
import re

ISO = "2026-12-30"
DATE = "30 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

DROP_URL = "https://apps.apple.com/us/app/white-noise-sleep-sounds-drop/id1462269642?pt=118348020&ct=aisagalab-focus-sounds"
DROP_PAGE = '<a href="../drop.html">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "en": app("Endel: Focus & Sleep Sounds", "1346247457", "endel-focus-sleep-sounds"),
    "bf": app("Brain.fm: Focus & Sleep Music", "1110684238", "brain-fm-focus-sleep-music"),
    "ti": app("TIDE: Sleep, Focus, Meditation", "1077776989", "tide-sleep-focus-meditation"),
    "sc": app("Soundscape: Focus Sleep Sounds", "6480119395", "soundscape-focus-sleep-sounds"),
    "dr": ("White Noise Sleep Sounds: Drop", DROP_URL),
    "sa": app("Study Ambience: Focus Sounds", "6739902695", "study-ambience-focus-sounds"),
    "fb": app("FocusBrain: 8D ADHD & Focus", "1569534844", "focusbrain-8d-adhd-focus"),
    "wn": app("White Noise Deep Sleep Sounds", "1083248251", "white-noise-deep-sleep-sounds"),
}
OFFICIAL = {
    "en": "https://endel.io",
    "bf": "https://brain.fm",
    "ti": "https://tide.fm",
    "sc": "https://www.soundscapemusic.se/",
    "sa": "https://klikklakstudio.com",
    "wn": "https://whitenoise.com/",
}

SRC_INTRO = "Each app's listing on the US App Store and the App Store lookup service, read on 30 December 2026, plus the official site where the listing names one:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-focus-sounds-apps-iphone",
    h1="Best Focus Sounds Apps for iPhone (2026)",
    section="Wellness",
    desc="Eight iPhone apps for focus sounds compared from their US App Store pages on 30 December 2026: Endel, Brain.fm, TIDE, Soundscape, Drop, Study Ambience, FocusBrain and White Noise Deep Sleep Sounds, with what each listing says about noise colors, brainwave audio, timers, mixing and price.",
    stand="Eight iPhone apps that play sound to help you concentrate, compared from their App Store listings: what kind of sound, which timer, whether you can mix it and what it costs.",
    short=("<strong>Short answer: for adaptive focus soundscapes with colored noise, Endel; for music made for focus with an ADHD mode, Brain.fm; for nature sounds with a Pomodoro timer, TIDE; and for focus music that also blocks distracting apps, Soundscape.</strong> "
           "If you would rather build your own background from a few layered sounds, Drop, Study Ambience and White Noise Deep Sleep Sounds do that, and FocusBrain is the one built around brainwave audio for ADHD."),
    note=("Checked on 30 December 2026 from each app's US App Store page and the App Store lookup service. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score; it starts with the apps whose listings are built around focus, then the mixers."),
    order=["en", "bf", "ti", "sc", "dr", "sa", "fb", "wn"],
    th=("#", "App", "Focus sound, per its listing", "Price (from its listing)", "Version and last update (checked 30 Dec 2026)"),
    rows={
        "en": ("AI-generated soundscapes for focus and study, 9 colors of noise and a focus timer", "Free to download; Premium by subscription or a one-time Lifetime purchase, no price in the listing text", "v4.9.8, 21 Dec 2026"),
        "bf": ("Music for focus that the listing says works through brainwave entrainment, adjustable stimulation with a boost for ADHD, Pomodoro mode", "Free to download; a 14-day free trial with full access, then a subscription, price shown in the app", "v3.5.62, 15 Dec 2026"),
        "ti": ("Nature sounds you can mix, with a Pomodoro or countdown timer and a focus history", "Free to download; extra content with a TIDE Plus subscription, plans and prices shown in the app", "v5.16.1, 23 Dec 2026"),
        "sc": ("Music with no vocals for deep work, layered rain or fire, timers and app blocking during a session", "Free to download with a free trial; a subscription, no price in the listing text", "v11.2.5, 13 Dec 2026"),
        "dr": ("5-minute focus sessions, crystal dewdrops for concentration and gamma or alpha binaural beats (Pro), mixes of up to 3 sounds", "Free to download; Pro unlocks the binaural beats and some sounds, no price in the listing text", "v2.19, 17 Nov 2026"),
        "sa": ("Rain, forest, fireplace and cafe ambience mixed with melodies, with a focus timer, most sounds offline", "Free to download; no plan price in the listing text", "v3.2.2, 9 Apr 2026"),
        "fb": ("8D spatial audio with 40Hz gamma, alpha and theta soundscapes aimed at ADHD and deep focus", "Free to download; a subscription, no price in the listing text", "v1.2.3, 31 Jul 2026"),
        "wn": ("A large sound library whose listing says it helps you study, focus or meditate by covering outside noise", "Free to download with some free sounds; an optional yearly subscription of $49.99", "v3.47.0, 21 Dec 2026"),
    },
    secs={
        "en": ("Endel: soundscapes that adapt, with colored noise",
               ["The listing says Endel creates AI-powered sounds from inputs such as location, environment and heart rate, and offers Focus, Sleep, Relax and Move soundscapes. The Premium package adds Colored Noise in nine colors, a Study soundscape, Dynamic Focus that tunes the sound in real time, and a Focus Timer built on the interval work method. "
                "It says you can subscribe to a plan or make a one-time Lifetime purchase and does not state a price. Version 4.9.8, updated 21 December 2026, iOS 26.0 or later, rated 4+, listed in 11 languages.",
                "Limits: the colored noise, study and timer features are Premium, and it needs a recent iOS. Suits: people who want the app to pick the sound and who like the choice of noise colors."]),
        "bf": ("Brain.fm: music made for the job",
               ["The listing calls Brain.fm science-backed music that changes brainwave patterns, funded in part by the National Science Foundation, with modes for focus, relaxing, meditation and sleep. It lists a stimulation level you can adjust, with a boost option for ADHD brains, genres from lofi to classical, nature soundscapes, offline downloads and a Pomodoro mode. "
                "It offers a 14-day free trial with full access, followed by a subscription whose price is shown in the app. Version 3.5.62, updated 15 December 2026, iOS 16.4 or later, rated 4+.",
                "Limits: the claims about brain effects are the publisher's own, and we did not test them. English only. Suits: people who want music, not nature sound, with a setting for ADHD."]),
        "ti": ("TIDE: nature sounds with a Pomodoro timer",
               ["The listing says TIDE combines nature sounds, guided meditation and simple timers. For focus, you pair sounds with a Pomodoro timer to alternate work and breaks, choose a countdown or an open-ended timer, and review your focus history. You can combine sounds into your own mix, play them over your own music and download favorites to listen offline. "
                "It also lists sleep tracking, a sleep timer, nap timer and guided breathing. Extra content comes with TIDE Plus, with plans and prices shown in the app. Version 5.16.1, updated 23 December 2026, iOS 16.0 or later, rated 4+, in 5 languages.",
                "Limits: much of the listing is about sleep, and prices are not in the text. Suits: people who want a timer, a focus history and mixable nature sounds in one app."]),
        "sc": ("Soundscape: focus music that also blocks apps",
               ["The listing says the music is composed for focus, with no vocals or drops: ambient, lofi, classical and piano, plus 432Hz and 528Hz brainwave tracks and white noise. You can layer rain, ocean, fire or thunder under any track. "
                "What sets it apart is app blocking: you choose the apps that distract you and they are locked for the session, with a Focus or Sleep Shield on a schedule and a strict mode. Timers include timeboxed, Pomodoro and custom end time, and it works with Spotify and Apple Music. It offers a free trial and a subscription, with no price in the listing text. Version 11.2.5, updated 13 December 2026, iOS 17.0 or later, rated 4+.",
                "Limits: it is the busiest app in this list, with to-dos, goals and streaks around the sound. Suits: people who lose focus to other apps and want the phone to help."]),
        "dr": ("White Noise Sleep Sounds: Drop: a focus session and a few layers",
               ["The listing names 5-minute focus sessions for work or study, among guided breathing sessions of 2 to 20 minutes, crystal dewdrops for concentration (Pro) and binaural beats in delta, theta, alpha and gamma (Pro, with headphones). You can layer up to three sounds, each with its own volume, save the mix, and record or import your own sound as a seamless loop. "
                "It works offline, has no ads and is rated 4+. Version 2.19, updated 17 November 2026. It is free to download and the listing does not state the Pro price. More on the app: " + DROP_PAGE + ".",
                "Limits: focus is one use among sleep, breathing and nature sounds, and the dewdrops and binaural beats are Pro. Suits: people who want a short focus session and a saved mix without a subscription-only app."]),
        "sa": ("Study Ambience: Focus Sounds: a study mixer",
               ["The listing describes a mixer of rain, forest, fireplace, cafe and water ambience with calming melodies on top, a built-in focus timer that stops the sound when time is up, and most soundscapes available offline. It says it gives more control than a simple white noise app. "
                "It is free to download and the listing gives no plan price. Version 3.2.2, updated 9 April 2026, iOS 15.0 or later, rated 4+, English only, on the store since December 2025.",
                "Limits: new, with few details on the free part. Suits: people who want a plain study background with rain or a cafe and a timer."]),
        "fb": ("FocusBrain: brainwave audio for ADHD",
               ["The listing says FocusBrain combines 8D spatial audio with brainwave frequencies, 40Hz gamma, alpha and theta soundscapes, for deep focus, calm and sleep, and describes some of them as designed to support ADHD minds. It suggests headphones. "
                "The listing makes claims about attention and clarity that we did not test, and it does not state a price. Version 1.2.3, updated 31 July 2026, iOS 16.0 or later, rated 4+, English only.",
                "Limits: no website is listed and the app has not been updated since July. Suits: people who want brainwave audio and are comfortable with the publisher's own claims."]),
        "wn": ("White Noise Deep Sleep Sounds: a large library for noise cover",
               ["The listing leads with sleep and baby sleep, and adds that the sounds help you study, focus or meditate by covering outside noise. It lists categories from sleep and meditation to ASMR and solfeggio frequencies, and some free sounds such as an air filter fan and a vacuum cleaner. "
                "It states an optional yearly subscription of $49.99. Version 3.47.0, updated 21 December 2026, iOS 15.0 or later, rated 4+, in 33 languages.",
                "Limits: focus is a short part of the listing, and it has no focus timer in the text. Suits: people who mainly want a long list of noises to cover a loud room."]),
    },
    who_h="Which one fits which kind of focus",
    who=[("Endel", "if you want the app to choose the sound and you like colored noise and an interval timer."),
         ("Brain.fm", "if you want music rather than nature sounds, with an ADHD boost setting."),
         ("TIDE", "if you want nature sounds with a Pomodoro timer and a focus history."),
         ("Soundscape", "if the problem is other apps, and you want them blocked during a session."),
         ("Drop", "if you want a 5-minute focus session and a saved mix of up to 3 sounds.")],
    use_h="Where focus sounds help most",
    use=[("Studying or reading.", "Study Ambience and TIDE pair sounds with a timer, and Endel lists a Study soundscape."),
         ("Deep work with no vocals.", "Soundscape lists music with no vocals, and Brain.fm lists focus modes for deep work."),
         ("An ADHD-aimed setting.", "Brain.fm lists a boost for ADHD brains and FocusBrain describes soundscapes for ADHD."),
         ("A quick reset.", "Drop lists 5-minute focus sessions and 2-minute resets.")],
    method=("We read each app's US App Store page and the App Store lookup service on 30 December 2026, and took versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests, focus sounds, and for its variants adhd focus sounds and study sounds, and kept apps whose own description presents sound as a way to concentrate, plus Drop. "
            "Rankings of white noise, binaural beats, nature sounds, rain and ocean sounds are separate lists on this site. "
            "We did not install or test any app, so what each does is what its listing says. Brain-effect claims are the publishers' own. Prices are only those the listing text states."),
    faq=[("What is the best focus sounds app for iPhone?",
          "It depends on the kind of sound. Endel lists adaptive soundscapes and nine colors of noise, Brain.fm lists music with an ADHD boost, TIDE lists nature sounds with a Pomodoro timer, and Soundscape lists focus music with app blocking."),
         ("Do focus sounds really help you concentrate?",
          "The listings say they do, and some cite research, but we did not test the apps. Brain.fm says it is funded in part by the National Science Foundation; FocusBrain and Drop describe brainwave or binaural audio. Treat those as the publishers' claims and try one for a week."),
         ("What is a good sound for studying?",
          "The listings point to rain, forest, cafe ambience, colored noise and music with no vocals. Study Ambience lists rain, forest, fireplace and cafe, Endel lists nine colors of noise and Soundscape lists music with no vocals."),
         ("Are there focus sounds apps for ADHD?",
          "Two listings name ADHD: Brain.fm lists a boost option for ADHD brains and FocusBrain describes soundscapes designed to support ADHD minds. Neither listing replaces medical advice."),
         ("Do I need headphones for binaural beats?",
          "Drop's listing says its binaural beats are for use with headphones, and FocusBrain's 8D spatial audio is described as something you feel when you put headphones on.")],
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
