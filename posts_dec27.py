# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best private photos apps for iPhone (December 2026)» (27 dic 2026), solo EN.

Termino: «private photos» (sugerencias de busqueda de la App Store, EE. UU., 27 dic 2026). App nuestra: Photo Vault - Private Gallery (id 1532670722).
Misma estructura que posts_dec25.py, sin columna de valoraciones. Datos de la competencia: servicio lookup de iTunes, leidos el 27 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup), tambien en JSON-LD.
"""
import html
import json
import re

ISO = "2026-12-27"
DATE = "27 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

PV_URL = "https://apps.apple.com/us/app/photo-vault-private-gallery/id1532670722?pt=118348020&ct=aisagalab-private-photos"
PV_PAGE = '<a href="../photo-vault/index.html">page on this site</a>'
PV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.photovault&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-private-photos-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "ppv": app("Private Photo Vault - Pic Safe", "417571834", "private-photo-vault-pic-safe"),
    "ks": app("Secret Photo Vault: Keepsafe", "510873505", "secret-photo-vault-keepsafe"),
    "pvc": app("PV - Secret Photo Album", "867586326", "pv-secret-photo-album"),
    "pam": app("Photo Album Private Manager", "496799120", "photo-album-private-manager"),
    "bk": app("Brass Key - Private Photos", "6814915053", "brass-key-private-photos"),
    "pv": ("Photo Vault - Private Gallery", PV_URL),
}
# Rivales: el nombre enlaza a su web oficial (sellerUrl del lookup de iTunes).
OFFICIAL = {
    "ppv": "https://privatephotovault.com",
    "ks": "https://www.getkeepsafe.com",
    "pvc": "https://photovault.cn",
    "pam": "http://www.ebensoftware.com",
    "bk": "https://brasskey.app",
}

SRC_INTRO = "Each app's official site, and its listing on the US App Store and the App Store lookup service, read on 27 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-private-photos-apps-iphone",
    h1="Best Private Photos Apps for iPhone (December 2026)",
    section="Privacy",
    desc="Six apps for keeping private photos on iPhone compared from their US App Store pages on 27 December 2026: Private Photo Vault, Keepsafe, PV, Photo Album Private Manager, Photo Vault and Brass Key, with what each says about encryption, backup, location data and price.",
    stand="Six iPhone apps for keeping private photos out of your camera roll, compared from their App Store listings: encryption, what happens to the originals, backup and price.",
    short=("<strong>Short answer: Private Photo Vault is the pick for private photos with a break-in report and a decoy password, Keepsafe for PIN-locked albums with a private cloud, and Brass Key for a vault that says everything is encrypted on the device with no account and no recovery if you forget the passcode. "
           "PV - Secret Photo Album lists free unlimited storage and deletes the originals from your library after hiding, Photo Album Private Manager adds three layers of privacy and iCloud or Dropbox sync, and Photo Vault - Private Gallery lets you choose whether to keep or delete the originals after import.</strong>"),
    note=("Checked on 27 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score; it is ordered by number of App Store ratings, highest first, with apps that have almost none last."),
    order=["ppv", "ks", "pvc", "pam", "pv", "bk"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "ppv": ("A break-in report with a photo and GPS, a decoy password and an encrypted cloud backup", "Free to download; Cloud Vault is an option, no plan price in the listing text", "15 Dec 2026"),
        "ks": ("PIN-locked albums with a private cloud of up to 10,000 items", "Free to download; Premium is a subscription, no price in the listing text", "23 Dec 2026"),
        "pvc": ("Free unlimited storage, a fake password and the originals removed from your library", "Free to download; a monthly or yearly subscription for cloud sync and Wi-Fi transfer, no price in the listing text", "6 Dec 2026"),
        "pam": ("Three layers of privacy, an access report and sync with iCloud or Dropbox", "Free to download; Premium is a subscription, no price in the listing text", "24 Dec 2026"),
        "pv": ("A passcode or Face ID gallery with no sign-up, a choice to keep or delete the originals and a 30-day recovery", "Free to download; Premium unlocks unlimited items, a decoy vault and iCloud backup, prices shown before purchase", "16 Dec 2026"),
        "bk": ("Everything encrypted on the device, no account and no recovery if you forget the passcode", "Free to download; a yearly Pro subscription adds albums, locked albums and device syncing, no price in the listing text", "20 Nov 2026"),
    },
    secs={
        "ppv": ("Private Photo Vault - Pic Safe: break-in report and decoy password",
                ["The listing says it keeps photos hidden behind password-protected app entry (PIN or pattern/dot lock) and password-protected albums, with a break-in report that records a photo and GPS, a decoy password and a face-down lock. "
                 "It also lists importing and exporting from Photos, wireless photo transfer, a private web browser, and an encrypted Cloud Vault backup protected by its own password, which the listing says the company cannot view. Version 30.3, updated 15 December 2026, iOS 15.0 or later, rated 17+.",
                 "Limits: the listing gives no plan prices, and it is a large app with a browser and transfer tools. Suits: people who want intruder evidence, a decoy and a cloud copy."]),
        "ks": ("Keepsafe: PIN-locked albums with a private cloud",
               ["The listing says Keepsafe locks photos and videos with PIN protection, a fingerprint and encryption, and lists custom albums, full-screen and slideshow viewing, an integrated camera, Safe Send for sharing pictures for a limited time, and syncing across your Keepsafe installs. "
                "Premium adds an album lock with its own PIN, a private cloud of up to 10,000 items, a space saver and trash recovery. Version 13.37.4, updated 23 December 2026, iOS 17.0 or later, rated 4+.",
                "Limits: the listing gives no plan prices, and the cloud and album locks are Premium. Suits: people who want one vault synced across phone and tablet."]),
        "pvc": ("PV - Secret Photo Album: free storage and a fake password",
                ["The listing says PV hides private photos and videos in the app with encrypted data transfer, offers free unlimited storage, and automatically deletes photos from the public library after hiding them. "
                 "It lists password and Face ID protection, a fake password, a trash folder, a photo editor, tags, notes and search, a customizable app icon and an Emergency Switch that jumps to another app when the phone faces down. It warns that if you delete the app without a backup, the photos are gone. "
                 "The paid part is a monthly or yearly Super Membership for cloud sync, third-party cloud backup, Wi-Fi transfer and the fake password, and it removes ads. Version 7.7.15, updated 6 December 2026, iOS 17.0 or later, rated 4+.",
                 "Limits: the listing gives no plan prices, and the fake password is in the paid tier. Suits: people who want a free vault that clears the originals from the library."]),
        "pam": ("Photo Album Private Manager: three layers of privacy",
                ["The listing says it has a passcode of 4 to 10 digits, a password and an invisible mode for private albums, Face ID and Touch ID, an ultra double lock that needs a passcode and Face ID, and an intruder break-in report with photo, date and time. "
                 "It also lists an access report of who logged in, photo categories and face search, similar-photo search for duplicates, slideshows, Wi-Fi sync, and backup and restore with iCloud or Dropbox. It sells a Premium subscription. Version 28.0, updated 24 December 2026, iOS 17.0 or later, rated 4+.",
                 "Limits: the listing gives no plan price, and it is as much a photo manager as a vault. Suits: people who want privacy layers plus organizing and sync."]),
        "pv": ("Photo Vault - Private Gallery: a passcode gallery with no sign-up",
               ["Per its App Store listing, the vault opens with your passcode or Face ID and needs no sign-up. After importing, you choose whether to keep the originals in Photos or ask iOS to delete them, and you can touch and hold an album to set its password. "
                "Something deleted by mistake can be recovered within 30 days. The listing also lists a discreet Home Screen icon, Flip to Hide when the phone is face down, a private camera that saves straight to the vault without adding it to Photos, and albums viewable full screen and offline.",
                "The vault is stored on the device and left out of regular device backups; you can export an encrypted backup file protected by a password. Premium unlocks unlimited items (the listing says you can save one photo or video to try the vault), a separate decoy vault with a second code and an optional encrypted iCloud copy, with plan prices shown before purchase. Version 1.4.9, updated 16 December 2026, iOS 17.0 or later, rated 4+. It is newer than the others here and has few ratings.",
                "Limits: the vault is not backed up unless you export or turn on the iCloud copy, and it has no private browser or Wi-Fi transfer. More on the app: " + PV_PAGE + ", also on " + PV_PLAY + ". Suits: people who want a plain, passcode-only place for private photos without an account."]),
        "bk": ("Brass Key - Private Photos: encrypted on the device, no recovery",
               ["The listing says the vault lives on your iPhone and iPad and nowhere else, with AES-256 encryption for every photo, thumbnail, album name, caption and tag, no account, no server and no analytics, and that the passcode is never stored. "
                "It lists a vault that locks when you leave the app, a cover in the app switcher, exclusion from iCloud and computer backups, hiding while the screen is recorded, albums inside albums, editing that keeps the original, search by tag or caption, and viewing or removing a photo's location data. Deleted photos wait thirty days. "
                "A yearly Pro subscription adds unlimited albums, locked albums and device-to-device syncing. The listing says plainly that if you forget your passcode your photos are gone, with no reset and no recovery. Version 1.1, updated 20 November 2026, iOS 17.0 or later, rated 17+. It has no ratings yet.",
                "Limits: it is new, has no ratings yet and offers no recovery. Suits: people who want strict on-device encryption and accept that trade."]),
    },
    who_h="Who should use what",
    who=[("Private Photo Vault", "if you want a break-in report with a photo and GPS, a decoy password and a cloud copy."),
         ("Keepsafe", "if you want PIN-locked albums and a private cloud that syncs across devices."),
         ("PV - Secret Photo Album", "if you want free unlimited storage and the originals cleared from your library."),
         ("Photo Album Private Manager", "if you want privacy layers, an access report and iCloud or Dropbox sync."),
         ("Photo Vault - Private Gallery", "if you want a simple passcode vault with no account, a keep-or-delete choice for the originals and a 30-day recovery."),
         ("Brass Key - Private Photos", "if you want everything encrypted on the device and accept that a forgotten passcode cannot be recovered.")],
    use_h="Where a private photos app helps most",
    use=[("Keeping photos out of the camera roll.", "PV deletes the originals from the library after hiding, and Photo Vault lets you choose to keep or delete them after import."),
         ("Handing your phone to someone.", "Private Photo Vault and PV list a decoy or fake password, and Photo Vault lists a decoy vault."),
         ("Sharing a photo without its location.", "Brass Key lists viewing or removing a photo's location data."),
         ("Not losing the photos.", "Private Photo Vault and Keepsafe list a cloud copy, Photo Album Private Manager lists iCloud and Dropbox, Photo Vault an encrypted backup file or iCloud copy, and PV and Brass Key warn that without a backup or recovery the photos can be lost.")],
    method=("We read each app's US App Store page and the App Store lookup service on 27 December 2026, and took versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests, private photos, and kept apps whose own description says they keep photos and videos behind a lock, with an official website. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best app for keeping private photos on iPhone?",
          "It depends on what you need. Private Photo Vault lists a break-in report and a decoy password, Keepsafe lists PIN-locked albums and a private cloud, PV lists free unlimited storage, Photo Album Private Manager lists three privacy layers and sync, Brass Key lists on-device encryption with no recovery, and Photo Vault needs no sign-up."),
         ("Do private photos apps delete the originals from my camera roll?",
          "It depends on the app. PV says it automatically deletes photos from the public library after hiding them, and Photo Vault lets you choose whether to keep the originals in Photos or ask iOS to delete them. Check the app's import screen before you hide anything you cannot replace."),
         ("What happens to my private photos if I forget the passcode or delete the app?",
          "Brass Key says that if you forget your passcode your photos are gone, with no reset and no recovery. PV says deleting the app deletes what is inside unless you backed it up, and Photo Vault says the vault is left out of regular device backups unless you export a backup file or turn on its iCloud copy."),
         ("Are private photos apps free?",
          "All six are free to download. Private Photo Vault, Keepsafe, PV, Photo Album Private Manager, Photo Vault and Brass Key have a paid part or subscription, and none of these listings states a plan price. Photo Vault says plan prices appear before purchase."),
         ("Can a private photos app remove the location from a photo?",
          "Brass Key lists seeing a photo's location data or removing it so a shared photo does not say where it was taken. The other five listings do not mention it.")],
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
