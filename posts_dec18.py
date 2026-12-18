# -*- coding: utf-8 -*-
"""Un articulo de clasificacion «Best photo locker apps for iPhone (2026)» (18 dic 2026), solo EN.

Termino: «photo locker» (sugerencias de busqueda de la App Store, EE. UU., 18 dic 2026). App nuestra: Photo Vault - Private Gallery (id 1532670722).
Misma estructura que posts_dec17.py, sin columna de valoraciones. Datos de la competencia: servicio lookup de iTunes, leidos el 18 dic 2026.
Sin aviso de propiedad dentro del articulo (Marta, 2 nov 2026). Sin rayas largas. Los rivales enlazan a su web oficial (sellerUrl del lookup), tambien en JSON-LD.
"""
import html
import json
import re

ISO = "2026-12-18"
DATE = "18 December 2026"
SITE = "https://aisagalab.com"
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')

PV_URL = "https://apps.apple.com/us/app/photo-vault-private-gallery/id1532670722?pt=118348020&ct=aisagalab-photo-locker"
PV_PAGE = '<a href="../photo-vault/index.html">page on this site</a>'
PV_PLAY = ('<a href="https://play.google.com/store/apps/details?id=com.sagalabs.photovault&amp;referrer='
           'utm_source%3Daisagalab%26utm_medium%3Darticle%26utm_campaign%3Dbest-photo-locker-apps-iphone">Google Play</a>')


def E(s):
    return html.escape(s, quote=False)


def app(name, id_, slug):
    return (name, "https://apps.apple.com/us/app/%s/id%s" % (slug, id_))


APPS = {
    "ppv": app("Private Photo Vault - Pic Safe", "417571834", "private-photo-vault-pic-safe"),
    "ks": app("Secret Photo Vault: Keepsafe", "510873505", "secret-photo-vault-keepsafe"),
    "calc": app("Calculator# Hide Photos Videos", "1165276801", "calculator-hide-photos-videos"),
    "pv": ("Photo Vault - Private Gallery", PV_URL),
    "pvc": app("PV - Secret Photo Album", "867586326", "pv-secret-photo-album"),
}
# Rivales: el nombre enlaza a su web oficial (sellerUrl del lookup de iTunes).
OFFICIAL = {
    "ppv": "https://privatephotovault.com",
    "ks": "https://www.getkeepsafe.com",
    "calc": "https://www.newsoftwares.net/ns-vault/",
    "pvc": "https://photovault.cn",
}

SRC_INTRO = "Each app's official site, and its listing on the US App Store and the App Store lookup service, read on 18 December 2026:"
SRC_NOTE = ("Prices change by country and plan, and are quoted only where the listing text states them. "
            "If anything here is out of date, <a href=\"mailto:aisagalab@gmail.com\">tell us</a> and we will correct the page.")

ARTICLES = []

ARTICLES.append(dict(
    slug="best-photo-locker-apps-iphone",
    h1="Best Photo Locker Apps for iPhone (2026)",
    section="Privacy",
    desc="Five photo locker apps for iPhone compared from their US App Store pages on 18 December 2026: Private Photo Vault, Keepsafe, Calculator# Hide Photos Videos, Photo Vault and PV, with what each says about locks, decoys, backup and price.",
    stand="Five iPhone apps that lock photos and videos behind a passcode, compared from their App Store listings: locks, disguises, backup and price.",
    short=("<strong>Short answer: Keepsafe is the pick for a photo locker with a PIN, albums and private cloud backup, Private Photo Vault adds a break-in report and a decoy password, and Calculator# Hide Photos Videos disguises the app as a calculator and also locks documents, notes and passwords. "
           "Photo Vault - Private Gallery opens with a passcode or Face ID and needs no sign-up, and PV - Secret Photo Album adds a fake password and Wi-Fi transfer.</strong>"),
    note=("Checked on 18 December 2026 from each app's US App Store page. We did not install or test the apps, so each entry says what its listing says. "
          "Prices are quoted only where the listing text states them. The list is not a score, and it is not ordered by rating."),
    order=["ks", "ppv", "calc", "pv", "pvc"],
    th=("#", "App", "Good fit if you want", "Price (from its listing)", "Listing last updated"),
    rows={
        "ks": ("PIN-locked albums with private cloud backup and sync across devices", "Free to download; Premium is a monthly or yearly subscription, no price in the listing text", "14 Dec 2026"),
        "ppv": ("A break-in report with a photo and GPS, a decoy password and a private browser", "Free to download; Premium is a subscription, no price in the listing text", "15 Dec 2026"),
        "calc": ("An app that looks like a calculator and also locks notes, documents and passwords", "Free to download; no plan price in the listing text", "30 Oct 2026"),
        "pv": ("A passcode or Face ID gallery with no sign-up, album passwords and a 30-day recovery", "Free to download; Premium unlocks unlimited items, a decoy vault and iCloud backup, prices shown before purchase", "16 Dec 2026"),
        "pvc": ("A fake password, Wi-Fi transfer and a face-down emergency switch", "Free to download; Super and Pro subscriptions, no price in the listing text", "6 Dec 2026"),
    },
    secs={
        "ks": ("Keepsafe: PIN-locked albums with a private cloud",
               ["The listing calls it a photo locker and album vault that locks photos and videos with a PIN, Touch ID and encryption, and says it has over 70 million users. It lists custom albums, an integrated camera, slideshow viewing, photo backup, Safe Send for sharing pictures for a limited time, and syncing across your Keepsafe installs on any platform. "
                "Premium adds album locks with their own PINs, a private cloud of up to 10,000 items, a space saver, trash recovery, no ads and custom album covers. Version 13.37.2, updated 14 December 2026, iOS 17.0 or later.",
                "Limits: the listing gives no plan prices, and the cloud and album locks are Premium. Suits: people who want one vault synced across phone and tablet."]),
        "ppv": ("Private Photo Vault: break-in report and decoy password",
                ["The listing lists a password, PIN or pattern to open the app, passwords on single albums, a break-in report with a photo and GPS, a decoy password and a face-down lock. It also lists albums, import and export, wireless transfer, a slideshow, a private web browser and an encrypted cloud backup with a Cloud Vault password that its employees cannot see. "
                 "Version 30.3, updated 15 December 2026, iOS 15.0 or later, rated 17+.",
                 "Limits: the cloud backup needs a Premium subscription with no price in the listing text, and a forgotten Cloud Vault password cannot be recovered. Suits: people who want to know when someone tried to get in."]),
        "calc": ("Calculator# Hide Photos Videos: a calculator that is a vault",
                 ["The listing says the app looks like a calculator and hides photos, videos, documents, passwords, notes, contacts and to-dos. It lists a calculator, PIN, password, pattern or Touch ID or Face ID to open it, Wi-Fi transfer from a computer, a built-in browser, secure voice notes and cloud backup, and a panic switch and hack monitoring. "
                  "Version 3.4.13, updated 30 October 2026, iOS 15.0 or later, rated 17+.",
                  "Limits: it does far more than photos, and the listing gives no plan price. Suits: people who want the app itself to look like something else."]),
        "pv": ("Photo Vault - Private Gallery: a passcode gallery with no sign-up",
               ["Per its App Store listing, the vault opens with your passcode or Face ID and needs no sign-up. After importing you choose whether to keep the originals in Photos or ask iOS to delete them, and you can touch and hold an album to set its password. "
                "Something deleted by mistake can be recovered within 30 days. The listing also lists a discreet Home Screen icon, Flip to Hide when the phone is face down, a private camera that saves straight to the vault, and albums viewable full screen and offline.",
                "The vault is stored on the device and left out of regular device backups; you can export an encrypted backup file protected by a password. Premium unlocks unlimited items (the free version saves one photo or video to try it), a separate decoy vault with a second code and an optional encrypted iCloud copy, with plan prices shown before purchase. Version 1.4.9, updated 16 December 2026, iOS 17.0 or later, rated 4+.",
                "Limits: the free version holds a single item, and the vault is not backed up unless you export or turn on the iCloud copy. More on the app: " + PV_PAGE + ", also on " + PV_PLAY + ". Suits: people who want a plain, passcode-only vault without an account."]),
        "pvc": ("PV - Secret Photo Album: fake password and Wi-Fi transfer",
                ["The listing lists passcode, Touch ID and encryption, a fake password, a slideshow, custom album covers, a trash folder, an all-in-one photo editor, a custom app icon, nearby drop between phones, tags and notes, and an emergency switch that jumps to another app when the phone faces down. "
                 "Ad-free use, cloud sync, third-party cloud backup and Wi-Fi transfer are tied to its Super and Pro subscriptions. The listing warns that photos live only on the device, so deleting the app deletes them unless you backed up. Version 7.7.15, updated 6 December 2026, iOS 17.0 or later.",
                 "Limits: the listing gives no plan prices, and backup is a paid part. Suits: people who want extras such as an editor and phone-to-phone transfer."]),
    },
    who_h="Who should use what",
    who=[("Keepsafe", "if you want PIN-locked albums and a private cloud that syncs across devices."),
         ("Private Photo Vault", "if you want a break-in report and a decoy password."),
         ("Calculator# Hide Photos Videos", "if you want the app to pass as a calculator and to lock more than photos."),
         ("Photo Vault - Private Gallery", "if you want a simple passcode vault with no account and a 30-day recovery."),
         ("PV - Secret Photo Album", "if you want a fake password and Wi-Fi transfer.")],
    use_h="Where a photo locker helps most",
    use=[("Keeping a few photos out of the camera roll.", "Photo Vault lets you choose to keep or delete the originals after import."),
         ("Handing your phone to someone.", "Private Photo Vault, Photo Vault and PV list decoy or fake passwords."),
         ("Not leaving a trail.", "Calculator# and Photo Vault list a disguise or a discreet Home Screen icon."),
         ("Not losing the photos.", "Keepsafe lists private cloud backup, Photo Vault an encrypted backup file or iCloud copy, and PV warns that deleting the app deletes the photos.")],
    method=("We read each app's US App Store page and the App Store lookup service on 18 December 2026, and took versions and update dates from them. "
            "We searched the store for the phrase the App Store suggests for a photo locker and kept apps whose own description says they lock photos and videos behind a passcode, with an official website. "
            "We did not install or test any app, so what each does is what its listing says. Prices are only those the listing text states."),
    faq=[("What is the best photo locker app for iPhone?",
          "It depends on what you need. Keepsafe lists PIN-locked albums and a private cloud. Private Photo Vault lists a break-in report and a decoy password. Calculator# Hide Photos Videos disguises itself as a calculator. Photo Vault needs no sign-up, and PV - Secret Photo Album adds a fake password and Wi-Fi transfer."),
         ("Is a photo locker app safe?",
          "The listings describe passcodes, Face ID or Touch ID and encryption, but we did not test any app. Check whether the vault is backed up: Photo Vault and PV say the photos live on the device, so deleting the app can delete them unless you export or back up."),
         ("Can a photo locker app look like another app?",
          "Calculator# Hide Photos Videos says it looks like a calculator, and Photo Vault lists a discreet Home Screen icon."),
         ("Are photo locker apps free?",
          "All five are free to download. Keepsafe, Private Photo Vault, Photo Vault and PV list paid Premium or subscription parts, and only some say what is paid. Photo Vault says the free version saves one photo or video to try it."),
         ("Do photo locker apps delete the originals from Photos?",
          "It varies. Photo Vault asks you whether to keep or delete the originals after import, PV lists automatic deletion from the public library, and Calculator# says it can delete them from the gallery as an option.")],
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
