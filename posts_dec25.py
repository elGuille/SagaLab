# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best secret folder apps for iPhone (December 2026)» (25 dic 2026), solo EN.

Termino: «secret folder» (sugerencias de busqueda de la App Store, EE. UU., 25 dic 2026). App nuestra: Photo Vault - Private Gallery (id 1532670722).
Misma estructura que posts_dec18.py, sin columna de valoraciones. Datos de la competencia: servicio lookup de iTunes, leidos el 25 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup), tambien en JSON-LD.
"""
import html
import json
import re

ISO = "2026-12-25"
DATE = "25 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

PV_URL = "https://apps.apple.com/us/app/photo-vault-private-gallery/id1532670722?pt=118348020&ct=aisagalab-secret-folder"
PV_PAGE = '<a href="../photo-vault/index.html">page on this site</a>'
PV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.photovault&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-secret-folder-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "ppv": app("Private Photo Vault - Pic Safe", "417571834", "private-photo-vault-pic-safe"),
    "ks": app("Secret Photo Vault: Keepsafe", "510873505", "secret-photo-vault-keepsafe"),
    "spv": app("SPV - Secret Photo Vault", "1449239240", "spv-secret-photo-vault"),
    "sa": app("Secret Photo Album - SA", "1174964304", "secret-photo-album-sa"),
    "bsf": app("Best Secret Folder", "488030828", "best-secret-folder"),
    "pv": ("Photo Vault - Private Gallery", PV_URL),
}
# Rivales: el nombre enlaza a su web oficial (sellerUrl del lookup de iTunes).
OFFICIAL = {
    "ppv": "https://privatephotovault.com",
    "ks": "https://www.getkeepsafe.com",
    "spv": "http://maplelabs.co/",
    "sa": "http://bpmobile.com/",
    "bsf": "http://www.rvappstudios.com",
}

SRC_INTRO = "Each app's official site, and its listing on the US App Store and the App Store lookup service, read on 25 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-secret-folder-apps-iphone",
    h1="Best Secret Folder Apps for iPhone (December 2026)",
    section="Privacy",
    desc="Six secret folder apps for iPhone compared from their US App Store pages on 25 December 2026: Private Photo Vault, Keepsafe, SPV, Secret Photo Album, Best Secret Folder and Photo Vault, with what each says about locks, decoys, backup and price.",
    stand="Six iPhone apps that keep photos and videos in a secret folder behind a lock, compared from their App Store listings: locks, decoys, intruder alerts, backup and price.",
    short=("<strong>Short answer: Private Photo Vault is the pick for a secret folder with a break-in report and a decoy password, Keepsafe for PIN-locked albums with a private cloud, and Best Secret Folder for an icon that is hard to notice and an intruder photo with its location. "
           "SPV - Secret Photo Vault also stores passwords and contacts, Secret Photo Album - SA adds a fake PIN, a private browser and cloud backup, and Photo Vault - Private Gallery opens with a passcode or Face ID and needs no sign-up.</strong>"),
    note=("Checked on 25 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score; it is ordered by number of App Store ratings, highest first."),
    order=["ppv", "ks", "spv", "sa", "bsf", "pv"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "ppv": ("A break-in report with a photo and GPS, a decoy password and a private browser", "Free to download; encrypted cloud backup is an option, no plan price in the listing text", "15 Dec 2026"),
        "ks": ("PIN-locked albums with a private cloud and sync across devices", "Free to download; Premium is a subscription, no price in the listing text", "23 Dec 2026"),
        "spv": ("A PIN-locked vault that also stores passwords and contacts", "Free to download; weekly, monthly or yearly subscription from USD 2.99, per the listing", "15 Dec 2026"),
        "sa": ("A fake PIN, intruder alerts, a private browser and cloud backup", "Free to download; no plan price in the listing text", "6 Oct 2026"),
        "bsf": ("An icon that is hard to notice, with an intruder photo and its location", "Free to download; a yearly auto-renewable subscription, no price in the listing text", "21 Dec 2026"),
        "pv": ("A passcode or Face ID gallery with no sign-up, album passwords and a 30-day recovery", "Free to download; Premium unlocks unlimited items, a decoy vault and iCloud backup, prices shown before purchase", "16 Dec 2026"),
    },
    secs={
        "ppv": ("Private Photo Vault - Pic Safe: break-in report and decoy password",
                ["The listing says it keeps photos hidden behind password-protected app entry (PIN or pattern/dot lock) and password-protected albums, with a break-in report that records a photo and GPS, a decoy password and a face-down lock. "
                 "It also lists creating albums, importing and exporting from Photos, wireless photo transfer, a slideshow, a private web browser that downloads photos straight into the app, and an encrypted cloud backup, the Cloud Vault, protected by its own password. Version 30.3, updated 15 December 2026, iOS 15.0 or later, rated 17+.",
                 "Limits: the listing gives no plan prices, and it is a large app with a browser and transfer tools that go beyond a simple folder. Suits: people who want intruder evidence and a decoy."]),
        "ks": ("Keepsafe: PIN-locked albums with a private cloud",
               ["The listing says Keepsafe locks photos and videos with PIN protection, a fingerprint and encryption, and lists custom albums, full-screen and slideshow viewing, an integrated camera, Safe Send for sharing pictures for a limited time, and syncing across all your Keepsafe installs. "
                "Premium adds an album lock with its own PIN, a private cloud of up to 10,000 items and a space saver. Version 13.37.4, updated 23 December 2026, iOS 17.0 or later, rated 4+.",
                "Limits: the listing gives no plan prices, and the cloud and album locks are Premium. Suits: people who want one vault synced across phone and tablet."]),
        "spv": ("SPV - Secret Photo Vault: a vault for more than photos",
                ["The listing says it locks photos, contacts, passwords and the browser behind PIN protection, and lists albums, saving photos and videos into the vault, storing passwords and contacts and browsing without leaving traces. "
                 "It says the app does not keep your photos on any server and uses the internal storage of your device only, so deleting the app deletes what is in it unless you exported it first. It lists an optional subscription from USD 2.99, weekly, monthly or yearly, with a 7-day trial on the yearly plan. Version 7.7.2, updated 15 December 2026, iOS 15.0 or later, rated 17+.",
                 "Limits: no backup, so export before you delete the app, and the paid part is a subscription. Suits: people who want one PIN-locked place for photos and also passwords."]),
        "sa": ("Secret Photo Album - SA: a fake PIN and intruder alerts",
               ["The listing describes hiding photos and videos in a secret folder, with encrypted PIN-protected storage, PIN, Touch ID and Face ID access, a decoy PIN, break-in alerts with intruders' photos and security reports. "
                "It also lists secure cloud backup, unlimited storage, an in-app camera and a private browser with an ad blocker. Version 2.18, updated 6 October 2026, iOS 15.0 or later, rated 17+.",
                "Limits: the listing gives no plan prices. Suits: people who want a decoy PIN and cloud backup in one app."]),
        "bsf": ("Best Secret Folder: a hard-to-notice icon and intruder photos",
                ["The listing says the app icon is extremely hard to notice on your iPhone, and that videos and photos sit in password-protected albums you can open with a password, a pattern, Face ID or Touch ID. "
                 "It lists secret notes, a log of successful and failed logins, a photo and location of an intruder after four failed logins, an email of that photo and an intruder stopper that shows fake videos. It offers a yearly auto-renewable subscription. Version 6.54, updated 21 December 2026, iOS 15.0 or later, rated 4+.",
                 "Limits: the listing gives no plan price. Suits: people who want the folder itself to be inconspicuous and to catch snoopers."]),
        "pv": ("Photo Vault - Private Gallery: a passcode gallery with no sign-up",
               ["Per its App Store listing, the vault opens with your passcode or Face ID and needs no sign-up. After importing, you choose whether to keep the originals in Photos or ask iOS to delete them, and you can touch and hold an album to set its password. "
                "Something deleted by mistake can be recovered within 30 days. The listing also lists a discreet Home Screen icon, Flip to Hide when the phone is face down, a private camera that saves straight to the vault, and albums viewable full screen and offline.",
                "The vault is stored on the device and left out of regular device backups; you can export an encrypted backup file protected by a password. Premium unlocks unlimited items (the listing says you can save one photo or video to try the vault), a separate decoy vault with a second code and an optional encrypted iCloud copy, with plan prices shown before purchase. Version 1.4.9, updated 16 December 2026, iOS 17.0 or later, rated 4+. It is newer than the others here and has few ratings.",
                "Limits: the vault is not backed up unless you export or turn on the iCloud copy, and it has no private browser or Wi-Fi transfer. More on the app: " + PV_PAGE + ", also on " + PV_PLAY + ". Suits: people who want a plain, passcode-only secret folder without an account."]),
    },
    who_h="Who should use what",
    who=[("Private Photo Vault", "if you want a break-in report with a photo and GPS and a decoy password."),
         ("Keepsafe", "if you want PIN-locked albums and a private cloud that syncs across devices."),
         ("SPV - Secret Photo Vault", "if you want one PIN-locked place for photos, contacts and passwords."),
         ("Secret Photo Album - SA", "if you want a fake PIN, intruder alerts and cloud backup."),
         ("Best Secret Folder", "if you want an inconspicuous icon and an intruder photo with its location."),
         ("Photo Vault - Private Gallery", "if you want a simple passcode vault with no account and a 30-day recovery.")],
    use_h="Where a secret folder helps most",
    use=[("Keeping a few photos out of the camera roll.", "Photo Vault lets you choose to keep or delete the originals after import."),
         ("Handing your phone to someone.", "Private Photo Vault and Secret Photo Album list decoy or fake PINs, and Photo Vault lists a decoy vault."),
         ("Catching someone who tries to open it.", "Private Photo Vault, Secret Photo Album and Best Secret Folder list intruder photos or alerts."),
         ("Not losing the photos.", "Keepsafe and Secret Photo Album list cloud backup, Photo Vault an encrypted backup file or iCloud copy, and SPV warns that deleting the app deletes what is inside.")],
    method=("We read each app's US App Store page and the App Store lookup service on 25 December 2026, and took versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests, secret folder, and kept apps whose own description says they keep photos and videos in a locked folder, with an official website. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best secret folder app for iPhone?",
          "It depends on what you need. Private Photo Vault lists a break-in report and a decoy password, Keepsafe lists PIN-locked albums and a private cloud, and Best Secret Folder lists an icon that is hard to notice. SPV also stores passwords, Secret Photo Album adds a fake PIN and cloud backup, and Photo Vault needs no sign-up."),
         ("Can iPhone hide photos in a secret folder without an app?",
          "These listings are for apps that keep photos and videos behind their own lock. The apps here add what the Photos app does not list, such as album passwords, decoy codes, intruder alerts or an encrypted backup file."),
         ("What happens to my secret folder if I delete the app?",
          "It depends on the app. SPV says it keeps your data only on the device, so deleting the app deletes what is in it, and Photo Vault says the vault is left out of regular device backups unless you export a backup file or turn on its iCloud copy. Keepsafe and Secret Photo Album list cloud backup."),
         ("Are secret folder apps free?",
          "All six are free to download. SPV lists a subscription from USD 2.99, Best Secret Folder a yearly subscription, and Keepsafe, Private Photo Vault, Secret Photo Album and Photo Vault paid parts, and only some say the price. Photo Vault says plan prices appear before purchase."),
         ("Can a secret folder app catch someone who tries to open it?",
          "Private Photo Vault lists a break-in report with a photo and GPS, Secret Photo Album lists break-in alerts with intruders' photos, and Best Secret Folder lists a photo and location of an intruder after four failed logins.")],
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
                                                          "operatingSystem": "iOS, Android" if k == "pv" else "iOS", "url": OFFICIAL.get(k, APPS[k][1])}}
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
