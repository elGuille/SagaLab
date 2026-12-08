# -*- coding: utf-8 -*-
"""Cinco articulos de clasificacion «Best X for iPhone (2026)» (9 dic 2026), solo EN.

1. Best audio Bible apps for iPhone (Bible Videos)
2. Best daily devotional apps for iPhone (Bible Videos)
3. Best apps to share Bible verses as images on iPhone (Bible Videos)
4. Best private camera apps for iPhone that skip your camera roll (Photo Vault)
5. Best free photo vault apps for iPhone (Photo Vault)

Misma estructura que posts_dec07.py (respuesta corta, tabla, una seccion por app, quien usa que, usos, metodo, FAQ con JSON-LD, fuentes).
Datos de la competencia: fichas de la App Store de EE. UU. y servicio lookup, leidos el 9 dic 2026. Datos de nuestras apps: solo los verificados
(Bible Videos id 6833978906, Photo Vault id 1532670722). Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas.
"""
import html
import json
import re

ISO = "2026-12-09"
DATE = "9 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

BV_URL = "https://apps.apple.com/us/app/bible-videos-audio-prayer/id6833978906"
PV_URL = "https://apps.apple.com/us/app/photo-vault-hide-pics-video/id1532670722"
BV_PAGE = '<a href="../apps/bible-videos.html">page on this site</a>'
PV_PAGE = '<a href="../apps/photo-vault.html">page on this site</a>'


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "dwell": app("Dwell: Audio Bible", "1343917374", "dwell-audio-bible"),
    "bibleis": app("Bible - Audio & Video Bibles (Bible.is)", "378075859", "bible-audio-video-bibles"),
    "youversion": app("Bible (YouVersion, by Life.Church)", "282935706", "bible"),
    "bv": ("Bible Videos: Audio & Prayer", BV_URL),
    "gateway": app("Bible Gateway", "506512797", "bible-gateway"),
    "hosanna": app("Hosanna: The Audio Bible App", "6757749757", "hosanna-the-audio-bible-app"),
    "glorify": app("Glorify: Devotional & Prayer", "1490587079", "glorify-devotional-prayer"),
    "abide": app("Abide: Bible Prayer Meditation", "726031617", "abide-bible-prayer-meditation"),
    "biblechat": app("Bible Chat: Daily Devotional", "6448849666", "bible-chat-daily-devotional"),
    "cbn": app("CBN Daily Devotional Bible App", "521204380", "cbn-daily-devotional-bible-app"),
    "hallow": app("Hallow: Prayer & Meditation", "1405323394", "hallow-prayer-meditation"),
    "widgets": app("Bible Widgets: Verses & Prayer", "6745089450", "bible-widgets-verses-prayer"),
    "quote": app("Bible Quote of the Day", "1435987567", "bible-quote-of-the-day"),
    "votd": app("Bible Verse of the Day!", "1095877893", "bible-verse-of-the-day"),
    "keepsafe": app("Secret Photo Vault: Keepsafe", "510873505", "secret-photo-vault-keepsafe"),
    "sa": app("Secret Photo Album - SA", "1174964304", "secret-photo-album-sa"),
    "safelock": app("Safe Lock - Hidden Photo Vault", "1195429570", "safe-lock-hidden-photo-vault"),
    "nq": app("Vault - Hide photos & videos", "513852898", "vault-hide-photos-videos"),
    "arca": app("Arca Photo Vault - Hide & Lock", "6779157571", "arca-photo-vault-hide-lock"),
    "pv": ("Photo Vault: Hide Pics Video", PV_URL),
    "picsafe": app("Private Photo Vault - Pic Safe", "417571834", "private-photo-vault-pic-safe"),
    "pvsecret": app("PV - Secret Photo Album", "867586326", "pv-secret-photo-album"),
    "locker1": app("Secret Photo Album · 1Locker", "1462756877", "secret-photo-album-1locker"),
}

NO_RATING = "none yet"
SRC_INTRO = "App Store pages (US store) and the App Store lookup service, all read on 9 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing or the in-app purchase list states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

# ======================================================================= 1. AUDIO
ARTICLES.append(dict(
    slug="best-audio-bible-apps-iphone",
    h1="Best Audio Bible Apps for iPhone (2026)",
    section="Bible",
    desc="Six audio Bible apps for iPhone compared from their US App Store pages on 9 December 2026: Dwell, Bible.is, YouVersion, Bible Videos, Bible Gateway and Hosanna, with prices, translations, offline listening and limits.",
    stand="Six apps that read the Bible aloud, compared from their App Store listings: translations, offline listening, price and limits.",
    short=("<strong>Short answer: Dwell is the app built around audio, with 14 translations and 20+ voice recordings, and it is a subscription app. "
           "For free audio, look at Bible.is, Hosanna or the YouVersion Bible app. For one short spoken devotion each morning, Bible Videos is an option, with its audio in Premium.</strong>"),
    note=("Checked on 9 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are the ones the listing and its in-app purchase list show. The order is not a score."),
    order=["dwell", "bibleis", "youversion", "bv", "gateway", "hosanna"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "US rating (count)"),
    rows={
        "dwell": ("Audio first, with a choice of narrators and translations", "Free to download; in-app purchases list Monthly $9.99, Family Plan $17.99 and Yearly $59.99 to $69.99", "4.9 (89,154)"),
        "bibleis": ("Free dramatized audio and Gospel films, in many languages", "Free; no in-app purchases listed", "4.9 (132,487)"),
        "youversion": ("A free Bible app with audio for selected versions", "Free; no in-app purchases listed", "4.9 (13.9M)"),
        "bv": ("A short spoken devotion and Bible chapters read aloud, in English", "Free to download; in-app purchases list Premium Yearly $29.99 and Premium Weekly $9.99", NO_RATING),
        "gateway": ("Audio Bibles next to 200+ text translations", "Free to download; Bible Gateway Plus listed at $6.99 monthly and $58.99 to $69.99 yearly", "3.7 (10,129)"),
        "hosanna": ("Free audio in thousands of languages, with downloads", "Free; its listing says no subscriptions, no paywalls, no third-party ads", "too few to show"),
    },
    secs={
        "dwell": ("Dwell: the app built around listening",
                  ["Its listing calls it an audio Bible app. It lists 20+ voice recordings and 14 translations (ESV, NIV, NLT, KJV, CSB, NKJV, NASB, The Message and more), "
                   "a Read Along view where the text scrolls in step with the narrator, 75+ listening plans, offline downloads, daily devotionals and guided prayers, and a sleep mode. "
                   "It has about 89,000 ratings at 4.9 on the US store.",
                   "Limits: the in-app purchase list shows monthly, yearly and family plans, and the listing text we read does not say what is free, so check the app before you pay. "
                   "Suits: people who want to choose the voice and the translation."]),
        "bibleis": ("Bible.is: free dramatized audio",
                    ["The app is a ministry of Faith Comes By Hearing, according to its listing. It describes dramatized Scripture, plans and playlists you can build or follow, "
                     "search by language or country, bookmarks, highlights and notes, Gospel Films and the JESUS film, and one-tap sharing of a verse. About 132,000 ratings at 4.9.",
                     "Limits: the listing does not name specific English translations or narrators, and it does not mention offline downloads or a sleep timer. "
                     "Suits: free listening, and people who want the Bible in a language other than English."]),
        "youversion": ("YouVersion Bible app: audio inside the biggest free Bible app",
                       ["Its listing offers 3,500+ Bible versions, reading plans in 100+ languages, prayer cards and offline Bibles for select versions. For audio it lists skip, playback speed and timer controls. "
                        "It is the most-rated app here, about 13.9 million ratings at 4.9.",
                        "Limits: the listing says audio Bibles are available for select versions and are not downloadable, so listening needs a connection. "
                        "Suits: people who already read in YouVersion and want to listen in the same app."]),
        "bv": ("Bible Videos: Audio & Prayer: a short spoken devotion",
               ["Per its App Store listing, Bible chapters are read aloud by a narrator, each with its own cover, and there are 8 guided Christian meditations. "
                "The Daily Word is a short spoken devotion every morning, with a passage, a reflection and a prayer, and a notification tells you when it is ready. "
                "Audio keeps playing with the phone locked. A Home Screen and Lock Screen widget has a play button for today's Daily Word, and Siri, Shortcuts and a Control Center button can start it.",
                "Limits: it was released on 24 November 2026 and has no ratings yet. It is in English only and has one Bible text, the World English Bible. "
                "Premium unlocks every audio in Listen, including the Daily Word, while the Bible text, the daily prayer and the widgets are free. "
                "The listing does not mention a choice of narrators, a sleep timer or downloads for offline listening. "
                "More on the app: " + BV_PAGE + ". Suits: a short daily listen, not hearing the whole Bible in the translation of your choice."]),
        "gateway": ("Bible Gateway: audio as one feature of a reading app",
                    ["The listing says the app was rebuilt in spring 2026. It lists 200+ translations and 30+ audio Bibles in English, Spanish, Chinese and more, "
                     "says audio Bibles in 15+ languages are free to use, and offers a free account to sync highlights and notes. Bible Gateway Plus adds an ad-free experience and 60+ study tools.",
                     "Limits: the listing is mostly about reading and study. Its US rating is 3.7 from about 10,000 ratings, the lowest on this list. "
                     "Suits: people who want one app for many translations and some audio."]),
        "hosanna": ("Hosanna: free audio with downloads, still new",
                    ["From Faith Comes By Hearing, the same group as Bible.is. Its listing describes Bibles in thousands of languages, streaming or downloading a full Bible or single books, a choice of sound quality, "
                     "an offline mode, text and audio together in many Bibles, and word-for-word Bible films. It says no account is needed, and no subscriptions, paywalls or third-party ads.",
                     "Limits: it has only a few hundred ratings, so there is little public feedback yet, and the listing does not name the English translations or narrators. "
                     "Suits: free listening with downloads."]),
    },
    who_h="Who should use what",
    who=[("Dwell", "if you want to pick the narrator and the translation and do not mind a subscription."),
         ("Bible.is or Hosanna", "if you want free audio, or a language other than English. Hosanna lists downloads for offline use."),
         ("YouVersion", "if you already follow reading plans there and are fine streaming the audio."),
         ("Bible Gateway", "if you compare translations and want some audio in the same app."),
         ("Bible Videos", "if you want one short spoken devotion a day with a prayer, and accept English only and Premium for the audio.")],
    use_h="Where audio helps most",
    use=[("Commute or walk.", "Offline matters. Dwell lists offline downloads and Hosanna lists downloads and an offline mode. YouVersion says its audio Bibles are not downloadable."),
         ("Sleep.", "Dwell lists a sleep mode. Bible Videos lists 8 guided meditations and audio that keeps playing with the phone locked."),
         ("Reading and listening together.", "Dwell has Read Along, and Hosanna says many of its Bibles include text and audio."),
         ("Beginners.", "If you are new to the Bible, see our <a href=\"best-bible-apps-for-beginners.html\">Bible apps for beginners</a> guide for a first-month reading plan.")],
    method=("We read each app's US App Store page and the App Store lookup service on 9 December 2026, and took ratings, in-app purchase lists and update dates from them. "
            "Every app had an update in 2026. We did not install or test any app. Ratings are shown only for apps with thousands of ratings, rounded to one decimal. "
            "The in-app purchase list on the US page can include older products, so the ranges may be wider than what you see in the app. "
            "Bible Videos is placed in the middle of the list; the order is not a ranking by quality."),
    faq=[("What is the best audio Bible app for iPhone?",
          "It depends on what you want. Dwell is built around audio, with 14 translations, 20+ voice recordings and offline downloads, and it is a subscription app. "
          "Bible.is and Hosanna are free to download and focus on audio in many languages. YouVersion adds audio for select versions to a free Bible app. Bible Videos offers a short spoken devotion and chapters read aloud, in English."),
         ("Is there a free audio Bible app for iPhone?",
          "Yes. Bible.is, Hosanna and YouVersion are free to download and list no in-app purchases. Hosanna's listing says there are no subscriptions, paywalls or third-party ads. "
          "Bible Gateway's listing says its audio Bibles are free to use, with a paid Plus plan for ad-free study tools."),
         ("Can I listen to the Bible offline on iPhone?",
          "Dwell lists offline downloads and Hosanna lists downloads and an offline mode. YouVersion says its audio Bibles are not downloadable. "
          "The Bible.is and Bible Gateway listings do not mention offline audio. In Bible Videos the Bible text works offline, and the listing does not say the same for audio."),
         ("Which audio Bible app has a dramatized reading?",
          "Bible.is describes dramatized Scripture in its listing and also lists Gospel Films. Hosanna lists word-for-word Bible films. Dwell lists 20+ voice recordings but does not call them dramatized."),
         ("Can I keep listening with my iPhone locked?",
          "Bible Videos says audio keeps playing with the phone locked. The other listings we read do not say either way, so check in the app.")],
))

# ======================================================================= 2. DEVOTIONAL
ARTICLES.append(dict(
    slug="best-daily-devotional-apps-iphone",
    h1="Best Daily Devotional Apps for iPhone (2026)",
    section="Bible",
    desc="Six daily devotional apps for iPhone compared from their US App Store pages on 9 December 2026: Glorify, Abide, Bible Chat, Bible Videos, CBN and Hallow, with prices, what each daily routine includes and limits.",
    stand="Six apps for a daily devotion and prayer routine, compared from their App Store listings: what each day looks like, the price and the limits.",
    short=("<strong>Short answer: for a guided quiet time of about ten minutes, look at Glorify. For audio meditations, Abide. For a free app with 365 days of devotionals, CBN. "
           "For Catholic prayer, Hallow. For one verse, a short reflection and a prayer a day, plus a spoken Daily Word, Bible Videos is a newer option.</strong>"),
    note=("Checked on 9 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are the ones the listing and its in-app purchase list show. The order is not a score."),
    order=["glorify", "abide", "biblechat", "bv", "cbn", "hallow"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "US rating (count)"),
    rows={
        "glorify": ("A guided quiet time: quote, passage, devotional, meditation", "Free to download; in-app purchases list Plus plans from $6.99 to $69.99", "4.9 (101,999)"),
        "abide": ("Audio meditations and bedtime stories based on Scripture", "Free to download; in-app purchases list Premium and Member tiers from $4.99 to $44.99", "4.9 (122,255)"),
        "biblechat": ("A daily plan, Bible study plans, prayer and a verse widget", "Free to download; many weekly, monthly and yearly tiers listed, from $2.99 to $59.99", "4.9 (380,857)"),
        "bv": ("One verse, a reflection and a prayer a day, plus a spoken Daily Word", "Daily prayer free; in-app purchases list Premium Yearly $29.99 and Premium Weekly $9.99", NO_RATING),
        "cbn": ("365 daily devotionals, reading plans and a prayer community, free", "Free; no in-app purchases listed", "4.9 (3,040)"),
        "hallow": ("Guided prayer and meditation, with Catholic readings", "Free to download; in-app purchases list $9.99 monthly and $69.99 yearly", "4.9 (391,524)"),
    },
    secs={
        "glorify": ("Glorify: a ten-minute guided routine",
                    ["Its listing describes a daily quiet time that starts with a quote, then a Bible passage and a devotional, and ends with a Daily Walk with God, a meditation on Scripture. "
                     "It also lists sleep and calming meditations, Bible courses, several translations including the KJV, and a community for sharing prayer requests. About 102,000 ratings at 4.9.",
                     "Limits: it is an auto-renewing subscription app, and the listing does not say which parts are free. Suits: people who want a set order for the day."]),
        "abide": ("Abide: meditation and audio first",
                  ["The listing describes 2,000+ meditations, 365+ bedtime stories, full-production kids' stories, 50+ Bible book audio guides and audio of all chapters of the NIV. "
                   "Content is grouped by themes such as anxiety, trust, healing and worship, and sessions run from two to fifteen minutes. About 122,000 ratings at 4.9.",
                   "Limits: the in-app purchase list has many tiers, so check the plan in the app. It is closer to a meditation library than a written devotional. Suits: a calm audio session in the evening or when you are stressed."]),
        "biblechat": ("Bible Chat: a daily plan with study and prayer tools",
                      ["The listing describes a Daily Plan, structured Bible study plans on topics such as healing, wisdom, leadership and grief, a Holy Calendar of Christian days, "
                       "Live Prayer for sharing prayer intentions, Bible stories for kids, several Bible versions and a verse widget for the Lock Screen and Home Screen. About 381,000 ratings at 4.9.",
                       "Limits: the in-app purchase list shows many weekly, monthly and yearly tiers at different prices, so compare the plan shown at the paywall. Suits: people who want one app for a plan, study and prayer."]),
        "bv": ("Bible Videos: Audio & Prayer: a short daily prayer",
               ["Per its listing, each day brings a verse, a short reflection and a prayer. When you finish, you hold the screen to say Amen, and the days you prayed show on a calendar. "
                "The Daily Word is a short spoken devotion every morning, with a passage, a reflection and a prayer read aloud. The listing also mentions one Bible reading a day from 1 to 24 December for Advent. "
                "A verse widget and Siri shortcuts are included.",
                "Limits: it was released on 24 November 2026 and has no ratings yet. It is in English only, with one Bible text (the World English Bible) and no reading plans. "
                "Daily Prayer, the whole Bible and the widgets are free; Premium unlocks every video and audio, including the Daily Word. More on the app: " + BV_PAGE + ". "
                "Suits: a very short daily habit."]),
        "cbn": ("CBN Daily Devotional Bible App: free, with a prayer wall",
                ["The listing describes 365 days of hand-picked daily devotionals, free reading plans, popular translations (NLT, KJV, ESV, NASB and more), audio Bibles in NLT and NASB, "
                 "a Prayer Wall in a moderated community, and verse and Scripture image sharing. It lists no in-app purchases. About 3,000 ratings at 4.9, and an age rating of 9+.",
                 "Limits: far fewer ratings than the big names, and the latest update was in July 2026. Suits: people who want a free devotional with a community."]),
        "hallow": ("Hallow: prayer first, with Catholic readings",
                   ["The listing describes a Christian prayer app with 10,000+ sessions of contemplative prayer, meditation, Catholic Bible readings and music. "
                    "It lists Lectio Divina on the daily readings, the Rosary, the Divine Mercy Chaplet, sleep Bible stories and a Pray25 Advent Challenge. About 392,000 ratings at 4.9.",
                    "Limits: the in-app purchases are $9.99 monthly and $69.99 yearly, and the content leans Catholic. Suits: Catholics, and anyone who wants guided prayer more than a written devotional."]),
    },
    who_h="Who should use what",
    who=[("Glorify", "if you want a fixed morning order: quote, passage, devotional, meditation."),
         ("Abide", "if you prefer to listen, especially at night."),
         ("Bible Chat", "if you want a daily plan, Bible study plans and a verse widget in one app."),
         ("CBN", "if you want a free devotional with a prayer community."),
         ("Hallow", "if you are Catholic or want the Rosary and daily readings."),
         ("Bible Videos", "if you want only a verse, a short reflection and a prayer each day, and accept English only.")],
    use_h="Picking for a situation",
    use=[("Advent.", "Hallow lists a Pray25 Advent Challenge. Bible Videos lists one Bible reading a day from 1 to 24 December."),
         ("Your first devotional habit.", "Keep it short. Bible Videos is built around a short daily prayer. Glorify is designed around about ten minutes. For a plan to read the Bible itself, see our <a href=\"best-bible-apps-for-beginners.html\">Bible apps for beginners</a>."),
         ("A free option.", "CBN lists no in-app purchases. Bible Videos keeps Daily Prayer, the whole Bible and the widgets free. The other apps are free to download with paid plans.")],
    method=("We read each app's US App Store page and the App Store lookup service on 9 December 2026, and took ratings, in-app purchase lists and update dates from them. "
            "Every app on the list had an update in 2026. We did not install or test any app. Ratings are shown only for apps with thousands of ratings, rounded to one decimal. "
            "The in-app purchase list on the US page can include older products, so the ranges may be wider than what you see in the app. "
            "Bible Videos is placed in the middle of the list; the order is not a ranking by quality."),
    faq=[("What is the best daily devotional app for iPhone?",
          "There is no single answer. Glorify suits a guided ten-minute routine, Abide suits listening, Bible Chat combines a daily plan with study and prayer, CBN is free with 365 days of devotionals, "
          "and Hallow is built for Catholic prayer. Bible Videos is a newer app for a short daily verse, reflection and prayer, with no ratings yet."),
         ("Is there a free daily devotional app for iPhone?",
          "CBN Daily Devotional Bible App lists no in-app purchases and 365 days of devotionals. In Bible Videos, Daily Prayer and the whole Bible are free, while the Daily Word is in Premium. "
          "Glorify, Abide, Bible Chat and Hallow are free to download with paid plans."),
         ("Which devotional app is Catholic?",
          "Hallow. Its listing describes Catholic Bible readings, Lectio Divina on the daily readings, the Rosary and the Divine Mercy Chaplet."),
         ("Which devotional app works for Advent?",
          "Hallow lists a Pray25 Advent Challenge. Bible Videos lists one Bible reading a day from 1 to 24 December, read aloud."),
         ("Which devotional apps have audio?",
          "Abide has meditations, bedtime stories and NIV audio. Hallow has audio-guided sessions. Glorify lists guided meditations. Bible Videos has a spoken Daily Word and chapters read aloud, in Premium. "
          "CBN lists audio Bibles in NLT and NASB.")],
))

# ======================================================================= 3. VERSE IMAGES
ARTICLES.append(dict(
    slug="best-apps-to-share-bible-verses-as-images-iphone",
    h1="Best Apps to Share Bible Verses as Images on iPhone (2026)",
    section="Bible",
    desc="Six iPhone apps that turn a Bible verse into an image to share, compared from their US App Store pages on 9 December 2026: YouVersion, Bible Widgets, Bible Quote of the Day, Bible Videos, Bible Verse of the Day and CBN.",
    stand="Six apps whose own listings say you can turn a verse into an image or share it over a photo, with prices and limits.",
    short=("<strong>Short answer: to put a verse on your own photo and export it as an image, Bible Widgets lists exactly that. "
           "For verse images inside a full Bible app, YouVersion lists Verse Images. For a daily verse that already comes with a picture, look at Bible Verse of the Day or Bible Quote of the Day. "
           "Bible Videos can save verses and share them as images too, with less choice of looks.</strong>"),
    note=("Checked on 9 December 2026 from each app's US App Store page. We only included apps whose listing mentions verse images, sharing over a photo, or exporting quotes as images. "
          "We did not install or test the apps. The order is not a score."),
    order=["youversion", "widgets", "quote", "bv", "votd", "cbn"],
    th=("#", "App", "What the listing says about images", "Price (from its listing)", "US rating (count)"),
    rows={
        "youversion": ("\"Verse Images turn Bible verses into shareable art\"; verses also shared by social networks, email or text", "Free; no in-app purchases listed", "4.9 (13.9M)"),
        "widgets": ("Export quotes as images for social media or private messages; upload your own background photo or pick from a gallery", "Free to download; Premium in several plans from $14.99 to $59.99, and lifetime options listed", "4.9 (135,628)"),
        "quote": ("Share verses with family and friends over a photo", "Free to download; subscriptions listed at $4.99 monthly and $29.99 yearly, plus smaller supporter purchases", "5.0 (12,819)"),
        "bv": ("Save verses and share them as images", "Whole Bible free; in-app purchases list Premium Yearly $29.99 and Premium Weekly $9.99", NO_RATING),
        "votd": ("A new verse each day with an image; a collection of background images; use the verse as wallpaper", "Free with some ads; ad-removal purchases listed from $0.99", "4.9 (24,211)"),
        "cbn": ("Share verses and Scripture images from the app", "Free; no in-app purchases listed", "4.9 (3,040)"),
    },
    secs={
        "youversion": ("YouVersion Bible app: verse images in a full Bible app",
                       ["The listing names Verse Images as a way to turn Bible verses into shareable art, and also lists sharing verses by social networks, email or text. "
                        "The same app has 3,500+ Bible versions and reading plans in 100+ languages. About 13.9 million ratings at 4.9.",
                        "Limits: the listing says little about the look of the images, such as fonts or backgrounds. Suits: people who already read in YouVersion."]),
        "widgets": ("Bible Widgets: Verses & Prayer: your own photo as the background",
                    ["The listing says you can upload your own background photo or choose one from a gallery, and export spiritual quotes as images for social media or private messages. "
                     "It also offers Home Screen and Lock Screen widgets, daily reminders and collections. About 135,000 ratings at 4.9.",
                     "Limits: its library covers verses, prayers, quotes and affirmations, so not everything is Scripture. The in-app purchase list shows many Premium price points and lifetime options. "
                     "Suits: making your own picture from a verse."]),
        "quote": ("Bible Quote of the Day: verses over nature photos",
                  ["The listing describes a new verse every morning (KJV) with its reference, a home screen widget, daily reminders, and sharing verses with family and friends over a photo. "
                   "It lists nature photos, relaxing music, topical studies and prayers. About 12,800 ratings at 5.0.",
                   "Limits: the listing says the daily verse is in the KJV, and it does not mention using your own photo. Subscriptions are listed at $4.99 monthly and $29.99 yearly. "
                   "Suits: a daily verse picture to send to a friend."]),
        "bv": ("Bible Videos: Audio & Prayer: images from the reader",
               ["Per its listing, you turn the pages or scroll through the whole World English Bible, save verses and share them as images. The app also has a verse widget, a daily prayer, short Bible story videos and audio. "
                "More on the app: " + BV_PAGE + ".",
                "Limits: it was released on 24 November 2026 and has no ratings yet. The listing does not describe backgrounds, fonts or templates for the images, and the Bible text is in English only. "
                "The whole Bible is free; Premium unlocks the videos and audio. Suits: a quick image of a verse you just read, not designing one."]),
        "votd": ("Bible Verse of the Day!: a picture with the daily verse",
                 ["The listing describes a new verse each day with a beautiful image, a collection of background images, posting to Facebook, Twitter, SMS, Instagram or other apps, "
                  "and using the verse of the day as wallpaper. It offers KJV, ASV, WEB, NIV and Reina-Valera Antigua, and a home screen widget. About 24,000 ratings at 4.9.",
                  "Limits: the listing says the app is free with some ads, and a low-priced subscription removes them. Suits: a free daily verse picture."]),
        "cbn": ("CBN Daily Devotional Bible App: free verse images",
                ["The listing mentions daily devotions and verse images, and sharing verses and Scripture images with friends from the app. It also lists 365 devotionals, reading plans, a Prayer Wall and audio Bibles. "
                 "It lists no in-app purchases. About 3,000 ratings at 4.9.",
                 "Limits: the listing does not describe how you style the images. Suits: people who want a free devotional app that also shares verse images."]),
    },
    who_h="Who should use what",
    who=[("Bible Widgets", "if you want to choose the background yourself or use your own photo."),
         ("Bible Quote of the Day", "if you want a ready verse over a nature photo to message to someone."),
         ("Bible Verse of the Day!", "if you want the daily verse picture, a choice of translations and wallpaper use, and accept some ads."),
         ("YouVersion", "if you want verse images inside a full Bible with many versions."),
         ("CBN", "if you want free sharing with daily devotionals."),
         ("Bible Videos", "if you read the World English Bible there and want to save a verse and share it as an image.")],
    use_h="Where these images help",
    use=[("Messages and social posts.", "Bible Verse of the Day! names Facebook, Twitter, SMS and Instagram. Bible Widgets names social media and private messages."),
         ("A wallpaper.", "Bible Verse of the Day! says you can use the verse of the day as wallpaper. Bible Widgets puts verses on the Home Screen and Lock Screen as widgets, which is not the same as a wallpaper."),
         ("Reading first, sharing second.", "If you want a Bible app for reading with sharing as an extra, YouVersion and CBN fit better than a verse-picture app. For starting out, see our <a href=\"best-bible-apps-for-beginners.html\">Bible apps for beginners</a>.")],
    method=("We read each app's US App Store page and the App Store lookup service on 9 December 2026. We kept apps whose own listing mentions verse images, sharing over a photo, or exporting quotes as images, "
            "and left out apps not updated since 2025. We did not install or test any app, so how good the images look is not covered. "
            "Ratings are shown only for apps with thousands of ratings, rounded to one decimal. Bible Videos is placed in the middle of the list; the order is not a ranking by quality."),
    faq=[("What is the best app to share Bible verses as images on iPhone?",
          "It depends on how much control you want. Bible Widgets lists your own background photo and exporting quotes as images. YouVersion lists Verse Images inside a full Bible app. "
          "Bible Quote of the Day and Bible Verse of the Day! send a daily verse with a picture. Bible Videos can save a verse and share it as an image, with fewer options."),
         ("Can I put my own photo behind a Bible verse?",
          "Bible Widgets says you can upload your own background photo or select one from its gallery. The listings of Bible Quote of the Day and Bible Verse of the Day! describe their own photos and background images and do not mention your own."),
         ("Is there a free app to make Bible verse images?",
          "YouVersion and CBN are free and list no in-app purchases. Bible Verse of the Day! is free with some ads. In Bible Videos the whole Bible is free."),
         ("Can I use a Bible verse image as my iPhone wallpaper?",
          "Bible Verse of the Day! says you can use the verse of the day as wallpaper. Bible Widgets and Bible Quote of the Day list widgets for the Home Screen instead."),
         ("Which translations can I share as images?",
          "The listings do not tie each translation to image sharing. Bible Verse of the Day! lists KJV, ASV, WEB, NIV and Reina-Valera Antigua, Bible Quote of the Day lists the KJV for its daily verse, "
          "and YouVersion lists 3,500+ Bible versions. Bible Videos has the World English Bible only.")],
))

# ======================================================================= 4. PRIVATE CAMERA
ARTICLES.append(dict(
    slug="best-private-camera-apps-iphone-photo-vault",
    h1="Best Private Camera Apps for iPhone That Skip Your Camera Roll (2026)",
    section="Photo Vault",
    desc="Six photo vault apps for iPhone with an in-app camera, compared from their US App Store pages on 9 December 2026: Keepsafe, Secret Photo Album, Photo Vault, Safe Lock, Vault and Arca, and what each listing says about the camera roll.",
    stand="Six photo vaults with their own camera. Listings use different words: some say the photo skips the camera roll, others only say there is an in-app camera.",
    short=("<strong>Short answer: the listings of Arca and Photo Vault say their private camera shoots straight into the vault and keeps the photo out of your camera roll. "
           "Vault says newly taken photos can be encrypted and saved instead of appearing in your photo album. "
           "Keepsafe, Secret Photo Album and Safe Lock list an in-app camera but do not say anything about the camera roll.</strong>"),
    note=("Checked on 9 December 2026 from each app's US App Store page. We say only what each listing says, and we did not install or test the apps. "
          "A listing that does not mention the camera roll does not mean its photos do or do not reach it. The order is not a score."),
    order=["keepsafe", "sa", "pv", "safelock", "nq", "arca"],
    th=("#", "App", "What the listing says about its camera", "Price (from its listing)", "US rating (count)"),
    rows={
        "keepsafe": ("\"Integrated camera for taking photos directly in Keepsafe\"", "Free to download; in-app purchases list Premium from $4.99 to $35.99", "4.8 (387,645)"),
        "sa": ("Take pictures with the in-app Secret Album camera or import from Photos", "Free to download; in-app purchases list Premium from $1.99 to $51.99", "4.6 (38,922)"),
        "pv": ("Private Camera: shoot straight into the vault, so the photo never touches the camera roll", "Free to download; Premium billed yearly", "very few ratings"),
        "safelock": ("A built-in hidden camera, with zoom, adds pictures to the locked album", "Free to download; in-app purchases list Premium from $4.99 to $29.99", "4.8 (25,056)"),
        "nq": ("Newly taken photos can be encrypted and saved instead of showing in your photo album", "Free to download; listing gives 1 month $2.99, 3 months $7.99, 12 months $19.99", "4.3 (8,821)"),
        "arca": ("Private camera shoots straight into the vault, bypassing the camera roll", "Free to download; Premium monthly $3.99, annual $29.99, lifetime $49.99 in the list", "too few to show"),
    },
    secs={
        "keepsafe": ("Keepsafe: an integrated camera, plus cloud",
                     ["The listing places the integrated camera under its basic features, next to PIN access, custom albums, photo backup and syncing across your devices. "
                      "Premium adds album lock with separate PINs, a private cloud for up to 10,000 items, a Space Saver, trash recovery and no ads. About 388,000 ratings at 4.8, updated 3 December 2026.",
                      "Limits: the listing does not say whether camera photos stay out of the camera roll. Suits: people who also want cloud sync."]),
        "sa": ("Secret Photo Album - SA: camera, browser and cloud",
               ["The listing says you can take pictures with the in-app Secret Album camera or import from Photos, and that friends and family will only see what is in the Photos app, not in your vault. "
                "It also lists a private browser with an ad blocker, and secure cloud storage with unlimited cloud space in Premium. It mentions an introductory period for the paid plan. About 39,000 ratings at 4.6, with an age rating of 17+.",
                "Limits: the in-app purchase list is long, from $1.99 to $51.99, so read the plan before buying. Suits: a vault with a browser and cloud sync."]),
        "pv": ("Photo Vault: Hide Pics Video: the camera is a core feature",
               ["Per its listing, Private Camera shoots straight into the vault, so the photo never touches the camera roll. The vault opens with Face ID, Touch ID or a passcode, and each album can have its own password. "
                "The icon can look like Calculator, Notes or Weather, and flipping the phone face down jumps to Safari, Calendar or Messages. There is no account and no server, it works offline, "
                "and an encrypted backup exports the whole vault to one password-locked file. An iCloud copy is optional and off unless you turn it on. "
                "More on the app: " + PV_PAGE + ", and a longer explanation on our <a href=\"../photo-vault-security.html\">security page</a>.",
                "Limits: it is free to download, and Premium, billed yearly, gives unlimited photos and videos and the optional iCloud copy. The listing gives no number for the free limit. "
                "It has very few ratings, so there is little public feedback yet. Suits: people who want the camera to bypass the camera roll and nothing stored in the cloud by default."]),
        "safelock": ("Safe Lock - Hidden Photo Vault: a hidden camera with zoom",
                     ["The listing says you can capture new pictures with the built-in hidden camera and add them to your locked photo album, with a zoom option. "
                      "It also stores videos and notes, supports several lock types including PIN, Touch ID, Face ID and DotLock, and moves files by Wi-Fi or from cloud services such as Dropbox and Google Drive. "
                      "It says photos and videos are saved only on your device. About 25,000 ratings at 4.8, updated 17 August 2026.",
                      "Limits: the listing does not mention the camera roll, and it says a Premium subscription unlocks all features. Suits: a vault that also holds notes and videos."]),
        "nq": ("Vault - Hide photos & videos: new photos saved encrypted",
               ["The listing says newly taken photos can be immediately encrypted and saved rather than showing up in your photo album. It also lists Touch ID, exit to another app when you face the screen down, "
                "and, as premium services, a photo of someone who enters a wrong password, a disguise as the Camera app and a private cloud space. About 8,800 ratings at 4.3, updated 6 November 2026.",
                "Limits: it has the lowest rating on this list, and the listing shows 1-month, 3-month and 12-month Pro plans. Suits: people who want intruder photos and a camera disguise."]),
        "arca": ("Arca Photo Vault: camera and encryption details",
                 ["The listing says its private camera shoots straight into the vault, bypassing your camera roll, and names ID cards, documents and licenses as things to keep off the camera roll. "
                  "It describes AES-256 encryption of each photo and video with keys protected by the Secure Enclave, no server, no account and no cloud, an encrypted backup file for Files or iCloud Drive, "
                  "a decoy vault and a break-in report. Premium is monthly, annual or lifetime, and the listing says exports stay free.",
                  "Limits: the app is new, with only about 40 ratings, so we show none. Suits: people who want a documented encryption design."]),
    },
    who_h="Who should use what",
    who=[("Arca or Photo Vault", "if you want a listing that says the photo skips the camera roll, and no cloud by default."),
         ("Vault", "if you want that wording plus intruder photos and a camera disguise, and accept the lowest rating on the list."),
         ("Keepsafe or Secret Photo Album", "if you want cloud sync across devices."),
         ("Safe Lock", "if you also want to keep notes and videos, with a hidden camera that has zoom.")],
    use_h="Where a private camera matters",
    use=[("Photos of IDs and documents.", "Arca names them in its listing and Keepsafe lists protecting copies of a driver's license and ID cards. See also our guide on how to <a href=\"../photo-vault/protect-photos-of-id-passport-cards-iphone.html\">protect photos of IDs and passports</a>."),
         ("A shared or lent phone.", "A photo that never reaches the camera roll cannot show up in Photos or in a shared album. Before lending a phone, read our <a href=\"../photo-vault/before-lending-iphone-or-taking-it-to-repair.html\">checklist</a>."),
         ("Choosing a vault in general.", "For the wider comparison, including backups and per-album passwords, see our <a href=\"best-photo-vault-apps-iphone.html\">photo vault apps for iPhone</a> guide.")],
    method=("We read each app's US App Store page and the App Store lookup service on 9 December 2026, and quote only what the listing says about its camera. "
            "We kept apps that mention an in-app or private camera and were updated in 2025 or 2026. We did not install or test any app, so we cannot say how any camera behaves in practice. "
            "Ratings are shown only for apps with thousands of ratings, rounded to one decimal. In-app purchase lists on the US page can include older products. "
            "Apps are listed roughly by number of US ratings, with Photo Vault, which has too few ratings to rank that way, placed in the middle; the order is not a ranking by quality."),
    faq=[("What is the best private camera app for iPhone that skips the camera roll?",
          "Based on the listings, Arca and Photo Vault say their private camera shoots straight into the vault and keeps the photo out of your camera roll. Vault says newly taken photos can be encrypted and saved instead of appearing in your photo album. "
          "Keepsafe, Secret Photo Album and Safe Lock list an in-app camera without mentioning the camera roll."),
         ("Does Keepsafe have a private camera?",
          "Yes. Its listing lists an integrated camera for taking photos directly in Keepsafe, among its basic features. The listing does not say whether those photos stay out of the camera roll."),
         ("Can I take photos straight into a vault without saving them to Photos?",
          "Arca and Photo Vault say so in their listings. Vault says newly taken photos can be encrypted and saved rather than showing in your photo album. Check the behaviour in the app before you rely on it."),
         ("Is the private camera free?",
          "Keepsafe lists the camera among its basic features, and Arca's Premium list does not include it. The other listings do not say whether the camera needs a paid plan. All six apps are free to download."),
         ("What happens to my photos if I delete a vault app?",
          "It depends on the app. Photo Vault and Arca list an encrypted backup file, Photo Vault also lists an optional iCloud copy, and Keepsafe lists a private cloud in Premium. "
          "Back up before deleting. Our guide on <a href=\"../photo-vault/delete-photo-vault-app-lose-photos.html\">what happens when you delete a photo vault app</a> explains the risk.")],
))

# ======================================================================= 5. FREE VAULT
ARTICLES.append(dict(
    slug="best-free-photo-vault-apps-iphone",
    h1="Best Free Photo Vault Apps for iPhone (2026)",
    section="Photo Vault",
    desc="Six photo vault apps for iPhone that are free to download, compared from their US App Store pages on 9 December 2026: Pic Safe, Keepsafe, Photo Vault, PV, 1Locker and Arca, and what each listing says is free or limited.",
    stand="Six photo vaults that are free to download. What is free, what is paid and what the listing leaves unsaid.",
    short=("<strong>Short answer: all six apps are free to download, and all six sell paid plans. "
           "PV's listing states free unlimited storage, 1Locker lists no ads, and Pic Safe's listing says its free version has no cloud backup. "
           "Photo Vault and Arca say they have no account and no server. Read the paid plan before you rely on any of them for photos you cannot replace.</strong>"),
    note=("Checked on 9 December 2026 from each app's US App Store page and in-app purchase list. We say only what each listing says, and we did not install or test the apps. "
          "No listing here says that every feature costs nothing. The order is not a score."),
    order=["picsafe", "keepsafe", "pv", "pvsecret", "locker1", "arca"],
    th=("#", "App", "What the listing says is free or limited", "Paid plans in the US list", "US rating (count)"),
    rows={
        "picsafe": ("Free to download; the free version does not back up to Cloud Vault", "Premium from $6.99 to $39.99, and an upgrade listed", "4.8 (1,021,302)"),
        "keepsafe": ("Free to download; basic features include an integrated camera and photo backup; Premium adds album lock, a private cloud and no ads", "Premium from $4.99 to $35.99", "4.8 (387,645)"),
        "pv": ("Free to download; Premium (billed yearly) gives unlimited photos and videos and the optional iCloud copy", "Yearly plan; no dollar amount given here", "very few ratings"),
        "pvsecret": ("Free to download; lists \"free unlimited storage\"; ad-free, cloud sync and third-party cloud backup are paid", "From $3.99 a month to $79.99 for the largest cloud plan", "4.7 (30,342)"),
        "locker1": ("Free to download; lists \"no annoying ads\"; cloud backup needs an in-app purchase", "From $2.99 to $49.99", "4.7 (13,720)"),
        "arca": ("Free to download; Premium adds unlimited items, decoy vault, break-in report, encrypted backup and disguised icons", "Monthly $3.99, annual $29.99, lifetime $49.99 in the list", "too few to show"),
    },
    secs={
        "picsafe": ("Private Photo Vault - Pic Safe: the largest user base",
                    ["The listing describes password-protected entry with PIN or pattern lock, password-protected albums, a break-in report with photo and GPS, a decoy password and a face-down lock. "
                     "It says the free version does not back up your files to Cloud Vault, and that Cloud Vault backup is encrypted with a password only you know. About 1.0 million ratings at 4.8, with an age rating of 17+.",
                     "Limits: the listing does not say what other limits the free version has. Suits: people who want a well-known app and will back up their photos elsewhere."]),
        "keepsafe": ("Keepsafe: free basics, paid cloud",
                     ["The listing puts PIN access, custom albums, photo backup, an integrated camera, Safe Send and syncing across installs among its basic features. "
                      "Premium is listed as album lock with separate PINs, a private cloud for up to 10,000 items, a Space Saver, trash recovery, no ads and custom album covers. About 388,000 ratings at 4.8.",
                      "Limits: the listing does not say how many photos the free version holds. Suits: people who want a cloud backup and will pay for it."]),
        "pv": ("Photo Vault: Hide Pics Video: free to download, yearly Premium",
               ["Per its listing, the app is free to download and Premium is billed yearly. Premium gives unlimited photos and videos and the optional iCloud copy. "
                "The listing says you can cancel anytime in your Apple account settings and that everything you saved stays accessible even if you cancel. "
                "The vault opens with Face ID, Touch ID or a passcode, albums can have their own passwords, the icon can look like Calculator, Notes or Weather, and a Private Camera shoots straight into the vault. "
                "There is no account and no server, and it works offline. More on the app: " + PV_PAGE + ".",
                "Limits: the listing gives no number for the free limit. The US in-app purchase list also shows older products, so we give no dollar amount: open the paywall in the app to see the current plan. "
                "It has very few ratings. Suits: people who want no account and no cloud unless they choose it."]),
        "pvsecret": ("PV - Secret Photo Album: a free-storage claim",
                     ["The listing lists free unlimited storage, Face ID and password protection, a fake password, a customizable app icon, a face-down switch to other apps, tags, notes and a photo editor as basic features. "
                      "Ad removal, cloud sync, third-party cloud backup and Wi-Fi transfer are listed as advanced features, some for Pro or Super members. Plans in the list include Pro monthly, Pro yearly, a permanent membership and cloud plans of 20G and 100G. About 30,000 ratings at 4.7.",
                      "Limits: the paid tiers are many, and the listing names ad removal as a paid feature. Suits: people who want a free vault with a long feature list."]),
        "locker1": ("Secret Photo Album · 1Locker: no ads, paid cloud",
                    ["The listing lists PIN and Face ID or Touch ID protection, a decoy account, backup over Wi-Fi, customizable albums and no annoying ads. Backing up all media to the cloud needs an in-app purchase. "
                     "Premium is monthly, annual or a one-time payment. About 14,000 ratings at 4.7, with an age rating of 17+.",
                     "Limits: the listing warns that deleting the app loses your personal data, so back up first. Suits: people who want an ad-free vault and no cloud."]),
        "arca": ("Arca Photo Vault: free export, paid extras",
                 ["The listing describes AES-256 encryption of each item, no server, no account and no cloud, and lossless export of your original photos for free, which it says stays free forever. "
                  "Premium adds unlimited items, a decoy vault, a break-in report, an encrypted backup and disguised icons, as monthly, annual or lifetime plans.",
                  "Limits: the free version caps items, as the Premium line implies, and the listing gives no number. The app is new, with only about 40 ratings, so we show none. Suits: people who want free export and a clear encryption description."]),
    },
    who_h="Who should use what",
    who=[("Pic Safe or Keepsafe", "if you want an established app with a large user base."),
         ("PV - Secret Photo Album", "if the free unlimited storage claim matters and you accept paid ad removal."),
         ("1Locker", "if you want no ads and do not need cloud backup."),
         ("Photo Vault or Arca", "if you want no account and no cloud by default."),
         ("Keepsafe or Pic Safe's Cloud Vault", "if you want a paid cloud backup.")],
    use_h="What to check before you rely on a free vault",
    use=[("The free limit.", "Most listings do not give a number. Add a few photos and see what the app says."),
         ("Backups.", "Several listings say the free version has no cloud backup. Export or back up your photos elsewhere. Photo Vault and Arca list an encrypted backup file."),
         ("Ads.", "Keepsafe lists no ads under Premium and PV lists Ad Free as a paid feature. 1Locker lists no annoying ads."),
         ("The wider comparison.", "See our <a href=\"best-photo-vault-apps-iphone.html\">photo vault apps for iPhone</a> guide, and how to <a href=\"hide-photos-iphone-without-icloud.html\">hide photos without iCloud</a>.")],
    method=("We read each app's US App Store page and the App Store lookup service on 9 December 2026, and took ratings, in-app purchase lists and update dates from them. "
            "Every app on the list had an update in 2026. We did not install or test any app, so we cannot say where a free limit sits. "
            "Ratings are shown only for apps with thousands of ratings, rounded to one decimal. The US in-app purchase list can include older products, so ranges may be wider than what you see in the app. "
            "Apps are listed roughly by number of US ratings, with Photo Vault, which has too few ratings to rank that way, placed in the middle; the order is not a ranking by quality."),
    faq=[("What is the best free photo vault app for iPhone?",
          "Every app here is free to download and sells paid plans. PV's listing states free unlimited storage, 1Locker's lists no ads, Keepsafe lists a free basic set with a paid private cloud, "
          "and Photo Vault and Arca say they need no account. The right choice depends on whether you need cloud backup, no ads or no account."),
         ("Is any photo vault app free with no paid plan?",
          "None of the listings in this guide says so. All six sell paid plans: Premium, Pro, membership or lifetime options. Check the paywall in the app."),
         ("Do free photo vault apps back up my photos?",
          "Not necessarily. Pic Safe's listing says its free version does not back up to Cloud Vault. Keepsafe's private cloud is a Premium feature. 1Locker lists cloud backup as an in-app purchase. "
          "Photo Vault and Arca list an encrypted backup file, and Photo Vault also lists an optional iCloud copy that is off unless you turn it on."),
         ("Do free photo vault apps show ads?",
          "Some may. Keepsafe and PV list no ads as a paid feature. 1Locker's listing says no annoying ads. The Photo Vault listing text we read does not say either way."),
         ("Can I lose my photos if I delete a vault app?",
          "Yes, in some apps. 1Locker's listing warns that deleting the app loses your personal data. Photo Vault's listing says the vault is excluded from regular iCloud backups. Export a backup first.")],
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
        rows += "<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>\n" % (
            i, '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, E(name)), E(best), E(price), E(rating))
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
