# -*- coding: utf-8 -*-
"""Guia «Best apps for iPhone Duo (2026): picks by category» (18 dic 2026) en en, es, de, fr, pt, ja.

en y es se pintan aqui con render(); de, fr, pt y ja se escriben como i18n/<lang>/best-apps-iphone-duo.json y los pinta build_i18n.py.
Hechos del Duo: solo los del fichero de hechos verificados (Apple Tech Talks/HIG via ios-playbook/iphone-duo.md; iGeeks 14 nov 2026 y TechCrunch 24 oct 2026, releidos el 18 dic 2026).
Sin rayas largas, sin valoraciones, Dora sin gratis/monedas/tiempos. Nuestras apps nunca primeras de su lista; sin numerar encabezados.
"""
import html
import json
import os
import re

ISO = "2026-12-18"
SITE = "https://aisagalab.com"
ROOT = os.path.dirname(os.path.abspath(__file__))
SLUG = "best-apps-iphone-duo"
PATHS = {
    "en": "blog/best-apps-iphone-duo.html",
    "es": "blog/es/mejores-apps-iphone-duo.html",
    "de": "blog/de/beste-apps-iphone-duo.html",
    "fr": "blog/fr/meilleures-apps-iphone-duo.html",
    "pt": "blog/pt/melhores-apps-iphone-duo.html",
    "ja": "blog/ja/iphone-duo-osusume-apps.html",
}
AUTHOR = ('<a href="https://www.linkedin.com/in/maruta/" rel="author me noopener" target="_blank">Maruta G</a>')
IGEEKS = "https://www.igeeksblog.com/best-iphone-duo-apps/"
TC = "https://techcrunch.com/2026/10/24/these-clever-apps-show-off-the-iphone-duos-potential/"
STORE = "https://apps.apple.com/us/app/id%s"
IDS = {"dora": "6754180384", "pv": "1532670722", "pinku": "6754878073", "drop": "1462269642", "t3": "1553693943", "crypton": "1143691286"}
INTERNAL = {"pv": "photo-vault/index.html", "pinku": "pinku.html", "drop": "drop.html"}
NAMES = {"netflix": "Netflix", "prime": "Prime Video", "edits": "Edits", "dora": "Dora", "halide": "Halide Mark III", "pico": "Pico Cam",
         "pv": "Photo Vault", "detail": "Detail", "pinku": "Pinku", "fantastical": "Fantastical", "outlook": "Microsoft Outlook",
         "things": "Things 3", "t3": "3 Tasks", "drop": "Drop"}
CATS = [("video", ["netflix", "prime", "edits", "dora"]), ("camera", ["halide", "pico"]), ("privacy", ["pv"]),
        ("ai", ["detail", "pinku"]), ("prod", ["fantastical", "outlook", "things", "t3"]), ("sleep", ["drop"])]

T = {}

T["en"] = dict(
    lang="en", date="18 December 2026", more="More about %s", sec="Apps", kicker="Apps",
    h1="Best Apps for iPhone Duo (2026): Picks by Category",
    desc="The best apps for Apple's iPhone Duo in 2026, by category: video, camera, privacy, AI, productivity and sleep. What each app does on the closed and open Duo, from Apple, iGeeks and TechCrunch, plus Dora, Photo Vault, Pinku, Drop and 3 Tasks.",
    stand="Apple's foldable iPhone has been on sale since 23 October 2026. These are the apps that use its two screens, grouped by what you do with them.",
    short=("<strong>Short answer: Netflix, Halide Mark III, Fantastical and Detail are the third-party apps reviewers single out for using the Duo's two screens, and Dora, Photo Vault, Pinku, Drop and 3 Tasks have their own Duo layouts for video, private photos, offline AI, sleep sounds and tasks. "
           "Pick by category below: each entry says only what the app does on the closed or open Duo.</strong>"),
    intro=("The iPhone Duo has an outer screen like a regular iPhone and a large inner screen. It has five postures: closed, open, book, laptop and tent, and it runs Split View 50/50 on the inner screen. "
           "An app that is not adapted still runs, but only an adapted one uses the space. Third-party details come from iGeeks (14 November 2026) and TechCrunch (24 October 2026); Apple's own guidance covers the postures."),
    cat={"video": ("Video: watch, edit and create", "Netflix, Prime Video, Edits and Dora use the second screen for playback, editing and creating."),
         "camera": ("Photo and camera", "Camera apps change the viewfinder with the posture."),
         "privacy": ("Privacy: private photos", "Neither source covers privacy apps, so this category lists one app that supports the Duo."),
         "ai": ("AI: on-device models and offline chat", "Detail edits with on-device AI, and Pinku runs a chat model on the phone."),
         "prod": ("Productivity: calendar, mail and tasks", "The open inner screen gives lists and inboxes room to sit side by side."),
         "sleep": ("Sleep: white noise and sounds", "Neither source covers sleep apps, so this category lists one app that supports the Duo.")},
    app={
        "netflix": ("Netflix", "iGeeks says you can browse Clips on the outer display, then open the device to continue watching. TechCrunch says it opens on the larger inner display, and iGeeks adds the half-folded position for hands-free viewing.", "Clips on the outer screen, continue on the inner screen; half-folded for hands-free viewing"),
        "prime": ("Prime Video", "iGeeks says that with the Duo half-folded the video can sit on the upper portion while X-Ray information fills the lower portion.", "Video on top, X-Ray below when half-folded"),
        "edits": ("Edits (Instagram)", "iGeeks describes Edits, Instagram's video-editing app, as using the open display for more room to organize the timeline and controls.", "More room for the timeline and controls when open"),
        "dora": ("Dora", "Dora, an AI video generator, has Duo support from version 1.4.8. Closed, creating, the gallery, the store and settings fit on the outer screen. Open, the gallery becomes a sidebar (Generate, Templates, Profile), the paywall and the store take the full inner screen, and create and settings sit in a centered column.", "Closed: all screens on the outer one. Open: sidebar, full-screen store, centered create column"),
        "halide": ("Halide Mark III", "iGeeks says the viewfinder changes with the posture: a clean viewfinder for the outer screen when closed, a waist-level viewfinder when partly open, and manual exposure controls and focus peaking when fully open.", "A different viewfinder in each posture"),
        "pico": ("Pico Cam", "TechCrunch describes a Polaroid-style camera app that works open or closed. Closed, it gives you more screen space to see your photo gallery.", "Works open and closed; more gallery space when closed"),
        "pv": ("Photo Vault", "Photo Vault, a private photo vault with a passcode, works on the iPhone Duo from version 1.2.10 and is adapted to the closed Duo.", "Works on the Duo and adapted to the closed Duo"),
        "detail": ("Detail", "iGeeks says Detail uses on-device AI models through Apple's Core AI framework to edit videos, and that the open Duo shows the video next to its transcript.", "Video and transcript side by side when open"),
        "pinku": ("Pinku", "Pinku is a chat app with an AI model that runs on the device, with no account. Since version 1.2 it keeps the chat list as a fixed column when the Duo is open and shows Settings as a sheet, with adapted bars.", "Fixed chat-list column and Settings sheet when open"),
        "fantastical": ("Fantastical", "iGeeks says the open Duo lets you see more of your calendar, tasks and navigation menus together. TechCrunch lists it among apps adapted by launch.", "Calendar, tasks and menus together when open"),
        "outlook": ("Microsoft Outlook", "iGeeks says Outlook can now show your inbox beside a full email message on the open Duo.", "Inbox beside the full message when open"),
        "things": ("Things 3", "iGeeks says the fully open display gives you more room for task lists and project organization.", "More room for lists and projects when open"),
        "t3": ("3 Tasks", "3 Tasks, a to-do app that limits you to three tasks, has Duo support from version 1.4.1: with the Duo open, the cards sit in a centered column up to 700 points wide. Crypton, a crypto tracker, also supports the iPhone Duo.", "Centered column of cards when open"),
        "drop": ("Drop", "Drop plays white noise and sleep sounds. It supports the Duo from version 2.10, and version 2.11 makes the player full screen when the Duo is open.", "Full-screen player when open (2.11)"),
    },
    th=("Category", "App", "What it does on the Duo"),
    catname={"video": "Video", "camera": "Camera", "privacy": "Privacy", "ai": "AI", "prod": "Productivity", "sleep": "Sleep"},
    sum_h="Summary table",
    how_h="How we chose", how=("We kept apps for which a source states Duo behavior: Apple's guidance, the iGeeks and TechCrunch roundups, and the release notes of each app. We did not install or test them, so each entry repeats what its source says and no app is ranked. "
        "Within a category, third-party apps are listed as the sources describe them."),
    faq_h="Questions people ask",
    faq=[("What are the best apps for the iPhone Duo?", "It depends on the category. Netflix, Halide Mark III, Fantastical and Detail are the third-party picks the sources describe; Dora, Photo Vault, Pinku, Drop and 3 Tasks have Duo layouts for video, private photos, offline AI, sleep sounds and tasks."),
         ("What are the iPhone Duo's postures?", "Closed, open, book, laptop and tent. The inner screen also runs Split View 50/50, and the Duo has been on sale since 23 October 2026 with iOS 27.1."),
         ("Do all iPhone apps work on the Duo?", "They run, but not all use the two screens. iGeeks lists Google Docs, Microsoft Teams and Uber Eats among apps that are not optimized, with workarounds such as using Safari or the outer display."),
         ("How do I know an app supports the Duo?", "Check each app's version history. Dora lists it from 1.4.8, Photo Vault from 1.2.10, Pinku from 1.2, Drop from 2.10 and 3 Tasks from 1.4.1.")],
    src_h="Sources", src_intro="Read on 18 December 2026:",
    src=[('<a href="%s" target="_blank" rel="noopener">iGeeks, best iPhone Duo apps (14 November 2026)</a>' % IGEEKS),
         ('<a href="%s" target="_blank" rel="noopener">TechCrunch, these clever apps show off the iPhone Duo (24 October 2026)</a>' % TC),
         "Apple Tech Talks and the Human Interface Guidelines, for the postures and Split View."],
    src_note='If anything here is out of date, <a href="mailto:aisagalab@gmail.com">tell us</a> and we will correct the page.',
)

T["es"] = dict(
    lang="es", date="18 de diciembre de 2026", more="Más sobre %s", kicker="Apps",
    h1="Mejores apps para iPhone Duo (2026): selección por categoría",
    desc="Las mejores apps para el iPhone Duo de Apple en 2026, por categoría: vídeo, cámara, privacidad, IA, productividad y sueño. Qué hace cada una con el Duo cerrado y abierto, según Apple, iGeeks y TechCrunch, más Dora, Photo Vault, Pinku, Drop y 3 Tasks.",
    stand="El iPhone plegable de Apple está a la venta desde el 23 de octubre de 2026. Estas son las apps que aprovechan sus dos pantallas, agrupadas por lo que haces con ellas.",
    short=("<strong>Respuesta corta: Netflix, Halide Mark III, Fantastical y Detail son las apps de terceros que los medios destacan por usar las dos pantallas del Duo, y Dora, Photo Vault, Pinku, Drop y 3 Tasks tienen diseño propio para el Duo en vídeo, fotos privadas, IA sin conexión, sonidos para dormir y tareas. "
           "Elige por categoría: cada ficha dice solo lo que hace la app con el Duo cerrado o abierto.</strong>"),
    intro=("El iPhone Duo tiene una pantalla exterior como la de un iPhone y una interior grande. Tiene cinco posturas: cerrado, abierto, libro, portátil y tienda, y en la interior ejecuta Split View al 50/50. "
           "Una app sin adaptar funciona, pero solo una adaptada aprovecha el espacio. Los datos de terceros salen de iGeeks (14 de noviembre de 2026) y TechCrunch (24 de octubre de 2026); las posturas, de la guía de Apple."),
    cat={"video": ("Vídeo: ver, editar y crear", "Netflix, Prime Video, Edits y Dora usan la segunda pantalla para reproducir, editar y crear."),
         "camera": ("Foto y cámara", "Las apps de cámara cambian el visor según la postura."),
         "privacy": ("Privacidad: fotos privadas", "Ninguna de las dos fuentes trata apps de privacidad, así que esta categoría recoge una app compatible con el Duo."),
         "ai": ("IA: modelos en el aparato y chat sin conexión", "Detail edita con IA en el aparato y Pinku ejecuta un modelo de chat en el teléfono."),
         "prod": ("Productividad: calendario, correo y tareas", "La pantalla interior abierta deja listas y bandejas una junto a otra."),
         "sleep": ("Sueño: ruido blanco y sonidos", "Ninguna de las dos fuentes trata apps de sueño, así que esta categoría recoge una app compatible con el Duo.")},
    app={
        "netflix": ("Netflix", "iGeeks cuenta que puedes ver Clips en la pantalla exterior y abrir el aparato para seguir viendo. TechCrunch dice que continúa en la pantalla interior más grande, e iGeeks añade la posición medio plegada para ver sin manos.", "Clips en la exterior, continúa en la interior; medio plegado para ver sin manos"),
        "prime": ("Prime Video", "Según iGeeks, con el Duo medio plegado el vídeo ocupa la parte superior y la información de X-Ray la inferior.", "Vídeo arriba y X-Ray abajo medio plegado"),
        "edits": ("Edits (Instagram)", "iGeeks describe Edits, la app de edición de vídeo de Instagram, con más espacio para organizar la línea de tiempo y los controles en la pantalla abierta.", "Más espacio para la línea de tiempo y los controles abierto"),
        "dora": ("Dora", "Dora, un generador de vídeo con IA, es compatible con el Duo desde la versión 1.4.8. Cerrado, crear, la galería, la tienda y los ajustes caben en la pantalla exterior. Abierto, la galería pasa a una barra lateral (Generate, Templates, Profile), el paywall y la tienda ocupan la pantalla interior completa, y crear y ajustes van en una columna centrada.", "Cerrado: todo en la exterior. Abierto: barra lateral, tienda a pantalla completa, columna centrada"),
        "halide": ("Halide Mark III", "Según iGeeks, el visor cambia con la postura: un visor limpio para la pantalla exterior cerrado, un visor a la altura de la cintura medio abierto y controles manuales de exposición y focus peaking totalmente abierto.", "Un visor distinto en cada postura"),
        "pico": ("Pico Cam", "TechCrunch describe una app de cámara tipo Polaroid que funciona abierta o cerrada. Cerrada, deja más espacio de pantalla para ver la galería de fotos.", "Funciona abierta y cerrada; más galería cerrada"),
        "pv": ("Photo Vault", "Photo Vault, una bóveda de fotos privada con código, funciona en el iPhone Duo desde la versión 1.2.10 y está adaptada al Duo cerrado.", "Funciona en el Duo y adaptada al Duo cerrado"),
        "detail": ("Detail", "Según iGeeks, Detail usa modelos de IA en el aparato mediante el marco Core AI de Apple para editar vídeo, y con el Duo abierto muestra el vídeo junto a su transcripción.", "Vídeo y transcripción a la vez abierto"),
        "pinku": ("Pinku", "Pinku es un chat con un modelo de IA que se ejecuta en el aparato, sin cuenta. Desde la versión 1.2 deja la lista de chats como columna fija con el Duo abierto y muestra Ajustes en una hoja, con las barras adaptadas.", "Columna fija de chats y hoja de Ajustes abierto"),
        "fantastical": ("Fantastical", "Según iGeeks, con el Duo abierto ves a la vez más calendario, tareas y menús de navegación. TechCrunch la incluye entre las apps adaptadas para el lanzamiento.", "Calendario, tareas y menús a la vez abierto"),
        "outlook": ("Microsoft Outlook", "Según iGeeks, Outlook ya muestra la bandeja de entrada junto a un correo completo con el Duo abierto.", "Bandeja junto al correo completo abierto"),
        "things": ("Things 3", "Según iGeeks, la pantalla totalmente abierta da más espacio a las listas de tareas y la organización de proyectos.", "Más espacio para listas y proyectos abierto"),
        "t3": ("3 Tasks", "3 Tasks, una app de tareas que limita a tres, es compatible con el Duo desde la versión 1.4.1: con el Duo abierto, las tarjetas van en una columna centrada de hasta 700 puntos. Crypton, un seguimiento de criptomonedas, también es compatible con el iPhone Duo.", "Columna centrada de tarjetas abierto"),
        "drop": ("Drop", "Drop reproduce ruido blanco y sonidos para dormir. Es compatible con el Duo desde la versión 2.10, y la 2.11 pone el reproductor a pantalla completa con el Duo abierto.", "Reproductor a pantalla completa abierto (2.11)"),
    },
    th=("Categoría", "App", "Qué hace en el Duo"),
    catname={"video": "Vídeo", "camera": "Cámara", "privacy": "Privacidad", "ai": "IA", "prod": "Productividad", "sleep": "Sueño"},
    sum_h="Tabla resumen",
    how_h="Cómo elegimos", how=("Dejamos las apps cuyo comportamiento en el Duo consta en una fuente: la guía de Apple, los resúmenes de iGeeks y TechCrunch y las notas de versión de cada app. No las hemos instalado ni probado, así que cada ficha repite lo que dice su fuente y no hay clasificación. "
        "Dentro de cada categoría, las apps de terceros van tal como las describen las fuentes."),
    faq_h="Preguntas frecuentes",
    faq=[("¿Cuáles son las mejores apps para el iPhone Duo?", "Depende de la categoría. Netflix, Halide Mark III, Fantastical y Detail son las opciones de terceros que describen las fuentes; Dora, Photo Vault, Pinku, Drop y 3 Tasks tienen diseño para el Duo en vídeo, fotos privadas, IA sin conexión, sonidos para dormir y tareas."),
         ("¿Qué posturas tiene el iPhone Duo?", "Cerrado, abierto, libro, portátil y tienda. La pantalla interior también ejecuta Split View al 50/50, y el Duo está a la venta desde el 23 de octubre de 2026 con iOS 27.1."),
         ("¿Funcionan todas las apps de iPhone en el Duo?", "Funcionan, pero no todas aprovechan las dos pantallas. iGeeks incluye Google Docs, Microsoft Teams y Uber Eats entre las apps no optimizadas, con alternativas como usar Safari o la pantalla exterior."),
         ("¿Cómo sé si una app es compatible con el Duo?", "Mira las notas de versión. Dora lo indica desde la 1.4.8, Photo Vault desde la 1.2.10, Pinku desde la 1.2, Drop desde la 2.10 y 3 Tasks desde la 1.4.1.")],
    src_h="Fuentes", src_intro="Leídas el 18 de diciembre de 2026:",
    src=[('<a href="%s" target="_blank" rel="noopener">iGeeks, mejores apps para iPhone Duo (14 de noviembre de 2026)</a>' % IGEEKS),
         ('<a href="%s" target="_blank" rel="noopener">TechCrunch, apps que muestran el potencial del iPhone Duo (24 de octubre de 2026)</a>' % TC),
         "Apple Tech Talks y las Human Interface Guidelines, para las posturas y Split View."],
    src_note='Si algo está desactualizado, <a href="mailto:aisagalab@gmail.com">avísanos</a> y corregiremos la página.',
)

T["de"] = dict(
    lang="de", date="18. Dezember 2026", more="Mehr zu %s", kicker="Apps",
    h1="Die besten Apps für das iPhone Duo (2026): Auswahl nach Kategorie",
    desc="Die besten Apps für Apples iPhone Duo 2026 nach Kategorie: Video, Kamera, Privatsphäre, KI, Produktivität und Schlaf. Was jede App auf dem geschlossenen und geöffneten Duo macht, laut Apple, iGeeks und TechCrunch, dazu Dora, Photo Vault, Pinku, Drop und 3 Tasks.",
    stand="Apples faltbares iPhone ist seit dem 23. Oktober 2026 im Handel. Hier sind die Apps, die seine zwei Bildschirme nutzen, nach Einsatzzweck gruppiert.",
    short=("<strong>Kurz gesagt: Netflix, Halide Mark III, Fantastical und Detail sind die Drittanbieter-Apps, die Medien für die Nutzung der zwei Duo-Bildschirme hervorheben, und Dora, Photo Vault, Pinku, Drop und 3 Tasks haben eigene Duo-Layouts für Video, private Fotos, KI ohne Verbindung, Einschlafgeräusche und Aufgaben. "
           "Wähle unten nach Kategorie: Jeder Eintrag nennt nur, was die App auf dem geschlossenen oder geöffneten Duo macht.</strong>"),
    intro=("Das iPhone Duo hat einen äußeren Bildschirm wie ein normales iPhone und einen großen inneren. Es kennt fünf Haltungen: geschlossen, geöffnet, Buch, Laptop und Zelt, und im inneren Bildschirm läuft Split View 50/50. "
           "Eine nicht angepasste App läuft trotzdem, aber nur eine angepasste nutzt den Platz. Angaben zu Drittanbietern stammen von iGeeks (14. November 2026) und TechCrunch (24. Oktober 2026); die Haltungen aus Apples Leitfäden."),
    cat={"video": ("Video: ansehen, schneiden und erstellen", "Netflix, Prime Video, Edits und Dora nutzen den zweiten Bildschirm für Wiedergabe, Schnitt und Erstellung."),
         "camera": ("Foto und Kamera", "Kamera-Apps ändern den Sucher je nach Haltung."),
         "privacy": ("Privatsphäre: private Fotos", "Keine der beiden Quellen behandelt Datenschutz-Apps, daher nennt diese Kategorie eine App mit Duo-Unterstützung."),
         "ai": ("KI: Modelle auf dem Gerät und Offline-Chat", "Detail schneidet mit KI auf dem Gerät, und Pinku lässt ein Chat-Modell auf dem Telefon laufen."),
         "prod": ("Produktivität: Kalender, Mail und Aufgaben", "Der geöffnete innere Bildschirm lässt Listen und Postfächer nebeneinander stehen."),
         "sleep": ("Schlaf: weißes Rauschen und Klänge", "Keine der beiden Quellen behandelt Schlaf-Apps, daher nennt diese Kategorie eine App mit Duo-Unterstützung.")},
    app={
        "netflix": ("Netflix", "iGeeks schreibt, man könne Clips auf dem äußeren Display durchblättern und das Gerät dann öffnen, um weiterzuschauen. TechCrunch sagt, es geht auf dem größeren inneren Display weiter, und iGeeks nennt die halb gefaltete Haltung zum freihändigen Schauen.", "Clips außen, innen weiterschauen; halb gefaltet freihändig"),
        "prime": ("Prime Video", "Laut iGeeks kann bei halb gefaltetem Duo das Video oben stehen, während X-Ray-Infos den unteren Teil füllen.", "Video oben, X-Ray unten, halb gefaltet"),
        "edits": ("Edits (Instagram)", "iGeeks beschreibt Edits, Instagrams Videoschnitt-App, so, dass das geöffnete Display mehr Platz für Zeitleiste und Bedienelemente bietet.", "Mehr Platz für Zeitleiste und Bedienelemente, geöffnet"),
        "dora": ("Dora", "Dora, ein KI-Videogenerator, unterstützt das Duo ab Version 1.4.8. Geschlossen passen Erstellen, Galerie, Shop und Einstellungen auf den äußeren Bildschirm. Geöffnet wird die Galerie zur Seitenleiste (Generate, Templates, Profile), Paywall und Shop füllen den ganzen inneren Bildschirm, und Erstellen und Einstellungen stehen in einer zentrierten Spalte.", "Geschlossen: alles außen. Geöffnet: Seitenleiste, Shop im Vollbild, zentrierte Spalte"),
        "halide": ("Halide Mark III", "Laut iGeeks ändert sich der Sucher mit der Haltung: ein aufgeräumter Sucher für den äußeren Bildschirm geschlossen, ein Sucher auf Hüfthöhe halb geöffnet, und manuelle Belichtung samt Focus Peaking ganz geöffnet.", "Ein anderer Sucher in jeder Haltung"),
        "pico": ("Pico Cam", "TechCrunch beschreibt eine Kamera-App im Polaroid-Stil, die geöffnet und geschlossen funktioniert. Geschlossen bleibt mehr Bildschirmplatz für die Fotogalerie.", "Geöffnet und geschlossen; geschlossen mehr Galerie"),
        "pv": ("Photo Vault", "Photo Vault, ein privater Foto-Tresor mit Code, läuft ab Version 1.2.10 auf dem iPhone Duo und ist an das geschlossene Duo angepasst.", "Läuft auf dem Duo, an das geschlossene Duo angepasst"),
        "detail": ("Detail", "Laut iGeeks nutzt Detail KI-Modelle auf dem Gerät über Apples Core-AI-Framework zum Videoschnitt, und das geöffnete Duo zeigt das Video neben seinem Transkript.", "Video und Transkript nebeneinander, geöffnet"),
        "pinku": ("Pinku", "Pinku ist eine Chat-App mit einem KI-Modell, das auf dem Gerät läuft, ohne Konto. Seit Version 1.2 bleibt die Chatliste bei geöffnetem Duo eine feste Spalte, Einstellungen erscheinen als Sheet, und die Leisten sind angepasst.", "Feste Chatlisten-Spalte und Einstellungs-Sheet, geöffnet"),
        "fantastical": ("Fantastical", "Laut iGeeks zeigt das geöffnete Duo mehr von Kalender, Aufgaben und Navigationsmenüs zugleich. TechCrunch zählt die App zu den zum Start angepassten.", "Kalender, Aufgaben und Menüs zugleich, geöffnet"),
        "outlook": ("Microsoft Outlook", "Laut iGeeks zeigt Outlook auf dem geöffneten Duo das Postfach neben einer vollständigen E-Mail.", "Postfach neben der ganzen Mail, geöffnet"),
        "things": ("Things 3", "Laut iGeeks bietet das ganz geöffnete Display mehr Platz für Aufgabenlisten und Projektorganisation.", "Mehr Platz für Listen und Projekte, geöffnet"),
        "t3": ("3 Tasks", "3 Tasks, eine To-do-App, die dich auf drei Aufgaben begrenzt, unterstützt das Duo ab Version 1.4.1: Bei geöffnetem Duo stehen die Karten in einer zentrierten Spalte bis 700 Punkt Breite. Crypton, ein Krypto-Tracker, unterstützt das iPhone Duo ebenfalls.", "Zentrierte Kartenspalte, geöffnet"),
        "drop": ("Drop", "Drop spielt weißes Rauschen und Einschlafklänge. Es unterstützt das Duo ab Version 2.10, und 2.11 zeigt den Player bei geöffnetem Duo im Vollbild.", "Player im Vollbild, geöffnet (2.11)"),
    },
    th=("Kategorie", "App", "Was sie auf dem Duo macht"),
    catname={"video": "Video", "camera": "Kamera", "privacy": "Privatsphäre", "ai": "KI", "prod": "Produktivität", "sleep": "Schlaf"},
    sum_h="Übersichtstabelle",
    how_h="Wie wir ausgewählt haben", how=("Wir behalten Apps, deren Duo-Verhalten eine Quelle nennt: Apples Leitfäden, die Übersichten von iGeeks und TechCrunch und die Versionshinweise jeder App. Wir haben sie nicht installiert oder getestet, jeder Eintrag gibt also wieder, was seine Quelle sagt, und es gibt kein Ranking. "
        "Innerhalb einer Kategorie stehen Drittanbieter-Apps so, wie die Quellen sie beschreiben."),
    faq_h="Häufige Fragen",
    faq=[("Welche Apps sind die besten für das iPhone Duo?", "Das hängt von der Kategorie ab. Netflix, Halide Mark III, Fantastical und Detail sind die Drittanbieter-Tipps der Quellen; Dora, Photo Vault, Pinku, Drop und 3 Tasks haben Duo-Layouts für Video, private Fotos, KI ohne Verbindung, Einschlafgeräusche und Aufgaben."),
         ("Welche Haltungen hat das iPhone Duo?", "Geschlossen, geöffnet, Buch, Laptop und Zelt. Der innere Bildschirm führt außerdem Split View 50/50 aus, und das Duo ist seit dem 23. Oktober 2026 mit iOS 27.1 im Handel."),
         ("Laufen alle iPhone-Apps auf dem Duo?", "Sie laufen, nutzen aber nicht alle beide Bildschirme. iGeeks nennt Google Docs, Microsoft Teams und Uber Eats unter den nicht optimierten Apps, mit Auswegen wie Safari oder dem äußeren Display."),
         ("Woran erkenne ich, ob eine App das Duo unterstützt?", "Schau in die Versionshinweise. Dora nennt es ab 1.4.8, Photo Vault ab 1.2.10, Pinku ab 1.2, Drop ab 2.10 und 3 Tasks ab 1.4.1.")],
    src_h="Quellen", src_intro="Gelesen am 18. Dezember 2026:",
    src=[('<a href="%s" target="_blank" rel="noopener">iGeeks, beste iPhone-Duo-Apps (14. November 2026)</a>' % IGEEKS),
         ('<a href="%s" target="_blank" rel="noopener">TechCrunch, Apps zeigen das Potenzial des iPhone Duo (24. Oktober 2026)</a>' % TC),
         "Apple Tech Talks und die Human Interface Guidelines, für Haltungen und Split View."],
    src_note='Wenn etwas veraltet ist, <a href="mailto:aisagalab@gmail.com">sag uns Bescheid</a>, und wir korrigieren die Seite.',
)

T["fr"] = dict(
    lang="fr", date="18 décembre 2026", more="En savoir plus sur %s", kicker="Apps",
    h1="Les meilleures apps pour l'iPhone Duo (2026) : sélection par catégorie",
    desc="Les meilleures apps pour l'iPhone Duo d'Apple en 2026, par catégorie : vidéo, photo, confidentialité, IA, productivité et sommeil. Ce que fait chaque app sur le Duo fermé et ouvert, selon Apple, iGeeks et TechCrunch, plus Dora, Photo Vault, Pinku, Drop et 3 Tasks.",
    stand="L'iPhone pliable d'Apple est en vente depuis le 23 octobre 2026. Voici les apps qui exploitent ses deux écrans, regroupées par usage.",
    short=("<strong>En bref : Netflix, Halide Mark III, Fantastical et Detail sont les apps tierces que la presse cite pour l'usage des deux écrans du Duo, et Dora, Photo Vault, Pinku, Drop et 3 Tasks ont leur propre mise en page Duo pour la vidéo, les photos privées, l'IA hors ligne, les sons pour dormir et les tâches. "
           "Choisissez par catégorie ci-dessous : chaque fiche dit seulement ce que l'app fait sur le Duo fermé ou ouvert.</strong>"),
    intro=("L'iPhone Duo a un écran extérieur comme un iPhone ordinaire et un grand écran intérieur. Il a cinq postures : fermé, ouvert, livre, ordinateur portable et tente, et l'écran intérieur gère Split View 50/50. "
           "Une app non adaptée fonctionne, mais seule une app adaptée profite de la place. Les détails sur les apps tierces viennent d'iGeeks (14 novembre 2026) et de TechCrunch (24 octobre 2026) ; les postures, des consignes d'Apple."),
    cat={"video": ("Vidéo : regarder, monter et créer", "Netflix, Prime Video, Edits et Dora utilisent le second écran pour la lecture, le montage et la création."),
         "camera": ("Photo et caméra", "Les apps photo changent de viseur selon la posture."),
         "privacy": ("Confidentialité : photos privées", "Aucune des deux sources ne traite d'apps de confidentialité ; cette catégorie présente donc une app compatible Duo."),
         "ai": ("IA : modèles sur l'appareil et chat hors ligne", "Detail monte avec une IA sur l'appareil, et Pinku exécute un modèle de chat sur le téléphone."),
         "prod": ("Productivité : agenda, mail et tâches", "L'écran intérieur ouvert place listes et boîtes de réception côte à côte."),
         "sleep": ("Sommeil : bruit blanc et sons", "Aucune des deux sources ne traite d'apps de sommeil ; cette catégorie présente donc une app compatible Duo.")},
    app={
        "netflix": ("Netflix", "iGeeks explique qu'on peut parcourir les Clips sur l'écran extérieur puis ouvrir l'appareil pour continuer à regarder. TechCrunch indique que cela continue sur le grand écran intérieur, et iGeeks ajoute la position à moitié pliée pour regarder sans les mains.", "Clips à l'extérieur, suite à l'intérieur ; à moitié plié, mains libres"),
        "prime": ("Prime Video", "Selon iGeeks, avec le Duo à moitié plié, la vidéo peut occuper la partie haute tandis que les infos X-Ray remplissent la partie basse.", "Vidéo en haut, X-Ray en bas, à moitié plié"),
        "edits": ("Edits (Instagram)", "iGeeks décrit Edits, l'app de montage vidéo d'Instagram, avec plus de place sur l'écran ouvert pour la timeline et les commandes.", "Plus de place pour la timeline et les commandes, ouvert"),
        "dora": ("Dora", "Dora, un générateur de vidéo par IA, est compatible Duo depuis la version 1.4.8. Fermé, la création, la galerie, la boutique et les réglages tiennent sur l'écran extérieur. Ouvert, la galerie devient une barre latérale (Generate, Templates, Profile), le paywall et la boutique occupent tout l'écran intérieur, et la création et les réglages s'affichent dans une colonne centrée.", "Fermé : tout à l'extérieur. Ouvert : barre latérale, boutique plein écran, colonne centrée"),
        "halide": ("Halide Mark III", "Selon iGeeks, le viseur change avec la posture : un viseur épuré pour l'écran extérieur une fois fermé, un viseur à hauteur de taille à moitié ouvert, et des commandes manuelles d'exposition et le focus peaking tout ouvert.", "Un viseur différent selon la posture"),
        "pico": ("Pico Cam", "TechCrunch décrit une app photo façon Polaroid qui fonctionne ouverte ou fermée. Fermée, elle laisse plus d'écran pour voir la galerie de photos.", "Ouverte et fermée ; plus de galerie fermée"),
        "pv": ("Photo Vault", "Photo Vault, un coffre de photos privé protégé par code, fonctionne sur l'iPhone Duo depuis la version 1.2.10 et est adapté au Duo fermé.", "Fonctionne sur le Duo, adapté au Duo fermé"),
        "detail": ("Detail", "Selon iGeeks, Detail utilise des modèles d'IA sur l'appareil via le framework Core AI d'Apple pour monter des vidéos, et le Duo ouvert affiche la vidéo à côté de sa transcription.", "Vidéo et transcription côte à côte, ouvert"),
        "pinku": ("Pinku", "Pinku est une app de chat avec un modèle d'IA qui tourne sur l'appareil, sans compte. Depuis la version 1.2, la liste des conversations reste une colonne fixe quand le Duo est ouvert, les Réglages s'affichent en feuille, et les barres sont adaptées.", "Colonne fixe de conversations et feuille de réglages, ouvert"),
        "fantastical": ("Fantastical", "Selon iGeeks, le Duo ouvert montre davantage d'agenda, de tâches et de menus de navigation à la fois. TechCrunch la compte parmi les apps adaptées au lancement.", "Agenda, tâches et menus à la fois, ouvert"),
        "outlook": ("Microsoft Outlook", "Selon iGeeks, Outlook affiche désormais la boîte de réception à côté d'un e-mail complet sur le Duo ouvert.", "Boîte à côté du message complet, ouvert"),
        "things": ("Things 3", "Selon iGeeks, l'écran entièrement ouvert donne plus de place aux listes de tâches et à l'organisation des projets.", "Plus de place pour listes et projets, ouvert"),
        "t3": ("3 Tasks", "3 Tasks, une app de tâches qui vous limite à trois, est compatible Duo depuis la version 1.4.1 : Duo ouvert, les cartes s'alignent dans une colonne centrée de 700 points au plus. Crypton, un suivi de cryptomonnaies, est aussi compatible avec l'iPhone Duo.", "Colonne centrée de cartes, ouvert"),
        "drop": ("Drop", "Drop diffuse du bruit blanc et des sons pour dormir. Il est compatible Duo depuis la version 2.10, et la 2.11 affiche le lecteur en plein écran quand le Duo est ouvert.", "Lecteur plein écran, ouvert (2.11)"),
    },
    th=("Catégorie", "App", "Ce qu'elle fait sur le Duo"),
    catname={"video": "Vidéo", "camera": "Photo", "privacy": "Confidentialité", "ai": "IA", "prod": "Productivité", "sleep": "Sommeil"},
    sum_h="Tableau récapitulatif",
    how_h="Comment nous avons choisi", how=("Nous avons gardé les apps dont une source décrit le comportement sur le Duo : les consignes d'Apple, les sélections d'iGeeks et de TechCrunch et les notes de version de chaque app. Nous ne les avons ni installées ni testées : chaque fiche reprend ce que dit sa source et il n'y a pas de classement. "
        "Dans une catégorie, les apps tierces sont présentées comme les sources les décrivent."),
    faq_h="Questions fréquentes",
    faq=[("Quelles sont les meilleures apps pour l'iPhone Duo ?", "Cela dépend de la catégorie. Netflix, Halide Mark III, Fantastical et Detail sont les choix tiers décrits par les sources ; Dora, Photo Vault, Pinku, Drop et 3 Tasks ont une mise en page Duo pour la vidéo, les photos privées, l'IA hors ligne, les sons pour dormir et les tâches."),
         ("Quelles sont les postures de l'iPhone Duo ?", "Fermé, ouvert, livre, ordinateur portable et tente. L'écran intérieur gère aussi Split View 50/50, et le Duo est en vente depuis le 23 octobre 2026 avec iOS 27.1."),
         ("Toutes les apps iPhone fonctionnent-elles sur le Duo ?", "Elles fonctionnent, mais toutes n'exploitent pas les deux écrans. iGeeks place Google Docs, Microsoft Teams et Uber Eats parmi les apps non optimisées, avec des solutions comme Safari ou l'écran extérieur."),
         ("Comment savoir si une app est compatible Duo ?", "Consultez les notes de version. Dora l'indique depuis la 1.4.8, Photo Vault depuis la 1.2.10, Pinku depuis la 1.2, Drop depuis la 2.10 et 3 Tasks depuis la 1.4.1.")],
    src_h="Sources", src_intro="Lues le 18 décembre 2026 :",
    src=[('<a href="%s" target="_blank" rel="noopener">iGeeks, meilleures apps iPhone Duo (14 novembre 2026)</a>' % IGEEKS),
         ('<a href="%s" target="_blank" rel="noopener">TechCrunch, des apps qui montrent le potentiel de l\'iPhone Duo (24 octobre 2026)</a>' % TC),
         "Apple Tech Talks et les Human Interface Guidelines, pour les postures et Split View."],
    src_note='Si quelque chose est périmé, <a href="mailto:aisagalab@gmail.com">dites-le-nous</a> et nous corrigerons la page.',
)

T["pt"] = dict(
    lang="pt", date="18 de dezembro de 2026", more="Mais sobre %s", kicker="Apps",
    h1="Melhores apps para iPhone Duo (2026): seleção por categoria",
    desc="Os melhores apps para o iPhone Duo da Apple em 2026, por categoria: vídeo, câmera, privacidade, IA, produtividade e sono. O que cada app faz com o Duo fechado e aberto, segundo Apple, iGeeks e TechCrunch, mais Dora, Photo Vault, Pinku, Drop e 3 Tasks.",
    stand="O iPhone dobrável da Apple está à venda desde 23 de outubro de 2026. Estes são os apps que usam as duas telas, agrupados pelo que você faz com eles.",
    short=("<strong>Resposta curta: Netflix, Halide Mark III, Fantastical e Detail são os apps de terceiros que a imprensa destaca pelo uso das duas telas do Duo, e Dora, Photo Vault, Pinku, Drop e 3 Tasks têm layout próprio para o Duo em vídeo, fotos privadas, IA sem conexão, sons para dormir e tarefas. "
           "Escolha por categoria abaixo: cada item diz só o que o app faz com o Duo fechado ou aberto.</strong>"),
    intro=("O iPhone Duo tem uma tela externa como a de um iPhone comum e uma tela interna grande. Tem cinco posturas: fechado, aberto, livro, notebook e tenda, e a tela interna roda Split View 50/50. "
           "Um app não adaptado funciona, mas só um adaptado aproveita o espaço. Os dados de terceiros vêm do iGeeks (14 de novembro de 2026) e do TechCrunch (24 de outubro de 2026); as posturas, das orientações da Apple."),
    cat={"video": ("Vídeo: assistir, editar e criar", "Netflix, Prime Video, Edits e Dora usam a segunda tela para reproduzir, editar e criar."),
         "camera": ("Foto e câmera", "Apps de câmera mudam o visor conforme a postura."),
         "privacy": ("Privacidade: fotos privadas", "Nenhuma das duas fontes trata de apps de privacidade, então esta categoria traz um app compatível com o Duo."),
         "ai": ("IA: modelos no aparelho e chat sem conexão", "O Detail edita com IA no aparelho e o Pinku roda um modelo de chat no telefone."),
         "prod": ("Produtividade: agenda, e-mail e tarefas", "A tela interna aberta deixa listas e caixas de entrada lado a lado."),
         "sleep": ("Sono: ruído branco e sons", "Nenhuma das duas fontes trata de apps de sono, então esta categoria traz um app compatível com o Duo.")},
    app={
        "netflix": ("Netflix", "O iGeeks diz que dá para navegar pelos Clips na tela externa e abrir o aparelho para continuar assistindo. O TechCrunch diz que continua na tela interna maior, e o iGeeks acrescenta a posição meio dobrada para assistir sem as mãos.", "Clips na externa, continua na interna; meio dobrado sem as mãos"),
        "prime": ("Prime Video", "Segundo o iGeeks, com o Duo meio dobrado o vídeo pode ficar na parte de cima enquanto as informações do X-Ray ocupam a de baixo.", "Vídeo em cima, X-Ray embaixo, meio dobrado"),
        "edits": ("Edits (Instagram)", "O iGeeks descreve o Edits, app de edição de vídeo do Instagram, com mais espaço na tela aberta para organizar a linha do tempo e os controles.", "Mais espaço para a linha do tempo e os controles, aberto"),
        "dora": ("Dora", "O Dora, um gerador de vídeo com IA, é compatível com o Duo desde a versão 1.4.8. Fechado, criar, a galeria, a loja e os ajustes cabem na tela externa. Aberto, a galeria vira uma barra lateral (Generate, Templates, Profile), o paywall e a loja ocupam a tela interna inteira, e criar e ajustes ficam numa coluna centralizada.", "Fechado: tudo na externa. Aberto: barra lateral, loja em tela cheia, coluna centralizada"),
        "halide": ("Halide Mark III", "Segundo o iGeeks, o visor muda com a postura: um visor limpo para a tela externa fechado, um visor na altura da cintura meio aberto e controles manuais de exposição e focus peaking totalmente aberto.", "Um visor diferente em cada postura"),
        "pico": ("Pico Cam", "O TechCrunch descreve um app de câmera estilo Polaroid que funciona aberto ou fechado. Fechado, deixa mais espaço de tela para ver a galeria de fotos.", "Funciona aberto e fechado; mais galeria fechado"),
        "pv": ("Photo Vault", "O Photo Vault, um cofre de fotos privado com código, funciona no iPhone Duo desde a versão 1.2.10 e está adaptado ao Duo fechado.", "Funciona no Duo, adaptado ao Duo fechado"),
        "detail": ("Detail", "Segundo o iGeeks, o Detail usa modelos de IA no aparelho por meio do framework Core AI da Apple para editar vídeos, e com o Duo aberto mostra o vídeo ao lado da transcrição.", "Vídeo e transcrição lado a lado, aberto"),
        "pinku": ("Pinku", "O Pinku é um chat com um modelo de IA que roda no aparelho, sem conta. Desde a versão 1.2, a lista de conversas fica numa coluna fixa com o Duo aberto e os Ajustes aparecem numa folha, com as barras adaptadas.", "Coluna fixa de conversas e folha de ajustes, aberto"),
        "fantastical": ("Fantastical", "Segundo o iGeeks, o Duo aberto mostra mais de agenda, tarefas e menus de navegação ao mesmo tempo. O TechCrunch o inclui entre os apps adaptados no lançamento.", "Agenda, tarefas e menus juntos, aberto"),
        "outlook": ("Microsoft Outlook", "Segundo o iGeeks, o Outlook agora mostra a caixa de entrada ao lado de um e-mail completo no Duo aberto.", "Caixa ao lado do e-mail completo, aberto"),
        "things": ("Things 3", "Segundo o iGeeks, a tela totalmente aberta dá mais espaço às listas de tarefas e à organização de projetos.", "Mais espaço para listas e projetos, aberto"),
        "t3": ("3 Tasks", "O 3 Tasks, um app de tarefas que limita você a três, é compatível com o Duo desde a versão 1.4.1: com o Duo aberto, os cartões ficam numa coluna centralizada de até 700 pontos. O Crypton, um acompanhamento de criptomoedas, também é compatível com o iPhone Duo.", "Coluna centralizada de cartões, aberto"),
        "drop": ("Drop", "O Drop toca ruído branco e sons para dormir. É compatível com o Duo desde a versão 2.10, e a 2.11 põe o player em tela cheia com o Duo aberto.", "Player em tela cheia, aberto (2.11)"),
    },
    th=("Categoria", "App", "O que faz no Duo"),
    catname={"video": "Vídeo", "camera": "Câmera", "privacy": "Privacidade", "ai": "IA", "prod": "Produtividade", "sleep": "Sono"},
    sum_h="Tabela resumo",
    how_h="Como escolhemos", how=("Mantivemos os apps cujo comportamento no Duo consta em uma fonte: as orientações da Apple, as seleções do iGeeks e do TechCrunch e as notas de versão de cada app. Não os instalamos nem testamos, então cada item repete o que diz a fonte e não há classificação. "
        "Dentro de cada categoria, os apps de terceiros aparecem como as fontes os descrevem."),
    faq_h="Perguntas frequentes",
    faq=[("Quais são os melhores apps para o iPhone Duo?", "Depende da categoria. Netflix, Halide Mark III, Fantastical e Detail são as opções de terceiros descritas pelas fontes; Dora, Photo Vault, Pinku, Drop e 3 Tasks têm layout para o Duo em vídeo, fotos privadas, IA sem conexão, sons para dormir e tarefas."),
         ("Quais são as posturas do iPhone Duo?", "Fechado, aberto, livro, notebook e tenda. A tela interna também roda Split View 50/50, e o Duo está à venda desde 23 de outubro de 2026 com iOS 27.1."),
         ("Todos os apps de iPhone funcionam no Duo?", "Funcionam, mas nem todos aproveitam as duas telas. O iGeeks lista Google Docs, Microsoft Teams e Uber Eats entre os apps não otimizados, com alternativas como usar o Safari ou a tela externa."),
         ("Como saber se um app é compatível com o Duo?", "Veja as notas de versão. O Dora indica a partir da 1.4.8, o Photo Vault da 1.2.10, o Pinku da 1.2, o Drop da 2.10 e o 3 Tasks da 1.4.1.")],
    src_h="Fontes", src_intro="Lidas em 18 de dezembro de 2026:",
    src=[('<a href="%s" target="_blank" rel="noopener">iGeeks, melhores apps para iPhone Duo (14 de novembro de 2026)</a>' % IGEEKS),
         ('<a href="%s" target="_blank" rel="noopener">TechCrunch, apps que mostram o potencial do iPhone Duo (24 de outubro de 2026)</a>' % TC),
         "Apple Tech Talks e as Human Interface Guidelines, para as posturas e o Split View."],
    src_note='Se algo estiver desatualizado, <a href="mailto:aisagalab@gmail.com">avise-nos</a> e corrigiremos a página.',
)

T["ja"] = dict(
    lang="ja", date="2026年12月18日", more="%sについて", kicker="アプリ",
    h1="iPhone Duoのおすすめアプリ(2026年):カテゴリ別",
    desc="2026年のAppleのiPhone Duoに合うおすすめアプリをカテゴリ別に紹介します。動画、カメラ、プライバシー、AI、仕事効率化、睡眠。Apple、iGeeks、TechCrunchに基づき、閉じた状態と開いた状態での動きを説明し、Dora、Photo Vault、Pinku、Drop、3 Tasksも取り上げます。",
    stand="Appleの折りたたみiPhoneは2026年10月23日に発売されました。2つの画面を使うアプリを、使い道ごとにまとめました。",
    short=("<strong>結論:Duoの2つの画面を使うサードパーティ製アプリとして報道で挙がっているのはNetflix、Halide Mark III、Fantastical、Detailです。Dora、Photo Vault、Pinku、Drop、3 Tasksは、動画、非公開の写真、オフラインAI、睡眠用サウンド、タスクの各分野でDuo向けレイアウトを備えています。"
           "下でカテゴリを選んでください。各項目には、Duoを閉じた状態か開いた状態でそのアプリが行うことだけを書いています。</strong>"),
    intro=("iPhone Duoには通常のiPhoneと同じ外側の画面と、大きな内側の画面があります。姿勢は閉じる、開く、ブック、ノートパソコン、テントの5つで、内側の画面ではSplit Viewを50/50で使えます。"
           "未対応のアプリも動きますが、広さを生かせるのは対応したアプリだけです。サードパーティ製アプリの情報はiGeeks(2026年11月14日)とTechCrunch(2026年10月24日)、姿勢についてはAppleのガイドによります。"),
    cat={"video": ("動画:見る、編集する、作る", "Netflix、Prime Video、Edits、Doraは2つ目の画面を再生、編集、作成に使います。"),
         "camera": ("写真とカメラ", "カメラアプリは姿勢に合わせてファインダーを変えます。"),
         "privacy": ("プライバシー:非公開の写真", "どちらの情報源もプライバシー系アプリを扱っていないため、このカテゴリではDuo対応の1本を紹介します。"),
         "ai": ("AI:端末上のモデルとオフラインチャット", "Detailは端末上のAIで編集し、Pinkuはチャット用モデルを端末内で動かします。"),
         "prod": ("仕事効率化:カレンダー、メール、タスク", "開いた内側の画面では、リストと受信トレイを並べて表示できます。"),
         "sleep": ("睡眠:ホワイトノイズとサウンド", "どちらの情報源も睡眠アプリを扱っていないため、このカテゴリではDuo対応の1本を紹介します。")},
    app={
        "netflix": ("Netflix", "iGeeksによると、外側の画面でクリップを閲覧し、本体を開いて続きを見られます。TechCrunchは、より大きな内側の画面で続きを見られると伝え、iGeeksは半分折りの姿勢でハンズフリー視聴ができるとしています。", "外側でクリップ、内側で続き。半折りでハンズフリー"),
        "prime": ("Prime Video", "iGeeksによると、Duoを半分折りにすると、上側に動画、下側にX-Rayの情報を表示できます。", "半折りで上に動画、下にX-Ray"),
        "edits": ("Edits(Instagram)", "iGeeksは、Instagramの動画編集アプリEditsが、開いた画面でタイムラインと操作部のための広い領域を使えると説明しています。", "開くとタイムラインと操作部が広い"),
        "dora": ("Dora", "AI動画ジェネレーターのDoraは、バージョン1.4.8からDuoに対応しています。閉じた状態では、作成、ギャラリー、ストア、設定が外側の画面に収まります。開くと、ギャラリーはサイドバー(Generate、Templates、Profile)になり、ペイウォールとストアは内側の画面全体を使い、作成と設定は中央の列に表示されます。", "閉:すべて外側。開:サイドバー、全画面ストア、中央の列"),
        "halide": ("Halide Mark III", "iGeeksによると、ファインダーは姿勢で変わります。閉じると外側の画面向けのすっきりしたファインダー、半分開くとウエストレベルのファインダー、完全に開くと手動露出とフォーカスピーキングが使えます。", "姿勢ごとに別のファインダー"),
        "pico": ("Pico Cam", "TechCrunchは、開いても閉じても使えるポラロイド風カメラアプリと説明しています。閉じた状態では、写真ギャラリーを見るための画面領域が広くなります。", "開閉どちらも可。閉じるとギャラリーが広い"),
        "pv": ("Photo Vault", "コードで守る非公開の写真保管アプリPhoto Vaultは、バージョン1.2.10からiPhone Duoで動作し、閉じたDuoに合わせて調整されています。", "Duoで動作、閉じたDuoに調整済み"),
        "detail": ("Detail", "iGeeksによると、DetailはAppleのCore AIフレームワークを通じて端末上のAIモデルで動画を編集し、Duoを開くと動画と文字起こしを並べて表示します。", "開くと動画と文字起こしを並べて表示"),
        "pinku": ("Pinku", "Pinkuは、端末上で動くAIモデルを使うチャットアプリで、アカウントは不要です。バージョン1.2から、Duoを開くとチャット一覧が固定の列になり、設定はシートで表示され、バーも調整されています。", "開くとチャット一覧が固定列、設定はシート"),
        "fantastical": ("Fantastical", "iGeeksによると、Duoを開くとカレンダー、タスク、ナビゲーションメニューをより多く同時に表示できます。TechCrunchは発売時点で対応済みのアプリに挙げています。", "開くとカレンダー、タスク、メニューを同時表示"),
        "outlook": ("Microsoft Outlook", "iGeeksによると、Outlookは開いたDuoで受信トレイとメール本文全体を並べて表示できます。", "開くと受信トレイとメール全文を並べて表示"),
        "things": ("Things 3", "iGeeksによると、完全に開いた画面ではタスクリストとプロジェクト整理の領域が広がります。", "開くとリストとプロジェクトの領域が広い"),
        "t3": ("3 Tasks", "タスクを3つに絞るToDoアプリ3 Tasksは、バージョン1.4.1からDuoに対応しています。Duoを開くと、カードは幅700ポイントまでの中央の列に並びます。暗号資産トラッカーのCryptonもiPhone Duoに対応しています。", "開くとカードが中央の列に並ぶ"),
        "drop": ("Drop", "Dropはホワイトノイズや睡眠用サウンドを再生します。バージョン2.10からDuoに対応し、2.11ではDuoを開くとプレーヤーが全画面になります。", "開くとプレーヤーが全画面(2.11)"),
    },
    th=("カテゴリ", "アプリ", "Duoでの動き"),
    catname={"video": "動画", "camera": "カメラ", "privacy": "プライバシー", "ai": "AI", "prod": "仕事効率化", "sleep": "睡眠"},
    sum_h="一覧表",
    how_h="選び方", how=("Duoでの動作を情報源が示しているアプリに絞りました。Appleのガイド、iGeeksとTechCrunchのまとめ、各アプリのリリースノートです。インストールや実機テストは行っていないため、各項目は情報源の記述を繰り返したもので、順位付けはしていません。"
        "各カテゴリ内のサードパーティ製アプリは、情報源の説明どおりに載せています。"),
    faq_h="よくある質問",
    faq=[("iPhone Duoのおすすめアプリは?", "カテゴリによります。情報源が挙げるサードパーティ製はNetflix、Halide Mark III、Fantastical、Detailです。Dora、Photo Vault、Pinku、Drop、3 Tasksは、動画、非公開の写真、オフラインAI、睡眠用サウンド、タスクの各分野でDuo向けレイアウトを備えています。"),
         ("iPhone Duoにはどんな姿勢がありますか?", "閉じる、開く、ブック、ノートパソコン、テントの5つです。内側の画面ではSplit Viewを50/50で使え、Duoは2026年10月23日にiOS 27.1で発売されました。"),
         ("iPhoneのアプリはすべてDuoで動きますか?", "動きますが、2つの画面をすべて使うとは限りません。iGeeksは、Google Docs、Microsoft Teams、Uber Eatsを最適化されていないアプリに挙げ、Safariや外側の画面を使う回避策を示しています。"),
         ("アプリがDuoに対応しているかどうやって分かりますか?", "アップデートの説明を確認してください。Doraは1.4.8から、Photo Vaultは1.2.10から、Pinkuは1.2から、Dropは2.10から、3 Tasksは1.4.1から対応しています。")],
    src_h="情報源", src_intro="2026年12月18日に確認:",
    src=[('<a href="%s" target="_blank" rel="noopener">iGeeks、iPhone Duoのおすすめアプリ(2026年11月14日)</a>' % IGEEKS),
         ('<a href="%s" target="_blank" rel="noopener">TechCrunch、iPhone Duoの可能性を示すアプリ(2026年10月24日)</a>' % TC),
         "Apple Tech TalksとHuman Interface Guidelines(姿勢とSplit View)。"],
    src_note='古い情報があれば<a href="mailto:aisagalab@gmail.com">お知らせください</a>。ページを修正します。',
)
T["en"]["sec"] = "Apps"


def E(s):
    return html.escape(s, quote=False)


def link_for(t, k, prefix):
    if k not in INTERNAL and k not in IDS:
        return ""
    bits = []
    if k in INTERNAL:
        bits.append('<a href="%s%s">%s</a>' % (prefix, INTERNAL[k], E(t["more"] % NAMES[k])))
    if k in IDS:
        bits.append('<a href="%s" target="_blank" rel="noopener">App Store</a>' % (STORE % IDS[k]))
    return " " + " &middot; ".join(bits)


def main_html(lang, prefix):
    t = T[lang]
    cats = ""
    rows = ""
    for cid, keys in CATS:
        h, intro = t["cat"][cid]
        cats += "<h2>%s</h2>\n<p>%s</p>\n" % (E(h), E(intro))
        for k in keys:
            nm, para, row = t["app"][k]
            cats += "<h3>%s</h3>\n<p>%s%s</p>\n" % (E(nm), E(para), link_for(t, k, prefix))
            rows += "<tr><td>%s</td><td>%s</td><td>%s</td></tr>\n" % (E(t["catname"][cid]), E(nm), E(row))
    faq = "".join("<h3>%s</h3>\n<p>%s</p>\n" % (E(q), E(a)) for q, a in t["faq"])
    src = "".join("<li>%s</li>\n" % s for s in t["src"])
    meta = '<p class="article-meta">%s &middot; %s\n            <span class="lang-switch"></span>\n        </p>' % (AUTHOR, t["date"])
    return ('\n        <p class="article-kicker">%s</p>\n        <h1>%s</h1>\n        <p class="article-standfirst">%s</p>\n        %s\n'
            '        <div class="article-body">\n<p>%s</p>\n<p>%s</p>\n%s'
            '<h2>%s</h2>\n<div class="table-scroll"><table>\n<thead><tr>%s</tr></thead>\n<tbody>\n%s</tbody>\n</table></div>\n'
            '<h2>%s</h2>\n<p>%s</p>\n<h2>%s</h2>\n%s</div>\n'
            '        <div class="article-body article-sources">\n<h2>%s</h2>\n<p>%s</p>\n<ul>\n%s</ul>\n<p>%s</p>\n</div>'
            % (E(t["kicker"]), E(t["h1"]), E(t["stand"]), meta, t["short"], E(t["intro"]), cats,
               E(t["sum_h"]), "".join("<th>%s</th>" % E(h) for h in t["th"]), rows,
               E(t["how_h"]), E(t["how"]), E(t["faq_h"]), faq, E(t["src_h"]), E(t["src_intro"]), src, t["src_note"]))


def jsonld(lang="en"):
    t = T[lang]
    art = {"@type": "BlogPosting", "headline": t["h1"], "description": t["desc"], "inLanguage": t["lang"],
           "articleSection": t["kicker"], "datePublished": ISO, "dateModified": ISO,
           "mainEntityOfPage": {"@type": "WebPage", "@id": "%s/%s" % (SITE, PATHS[lang])},
           "author": {"@type": "Person", "name": "Maruta G", "url": "https://www.linkedin.com/in/maruta/",
                      "sameAs": ["https://www.linkedin.com/in/maruta/", "https://github.com/Saga-Labs", "https://x.com/SagaAILab"],
                      "affiliation": {"@type": "Organization", "name": "Saga Labs", "url": "https://aisagalab.com/"}},
           "publisher": {"@type": "Organization", "name": "Saga Labs", "url": "https://aisagalab.com/",
                         "sameAs": ["https://aisagalab.com/", "https://x.com/SagaAILab", "https://github.com/Saga-Labs"]}}
    faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    return json.dumps({"@context": "https://schema.org", "@graph": [art, faq]}, ensure_ascii=False, indent=2)


def _alts():
    lines = ['    <link rel="alternate" hreflang="%s" href="%s/%s">' % (c, SITE, PATHS[l]) for l, c in (("en", "en"), ("es", "es"))]
    lines.append('    <link rel="alternate" hreflang="x-default" href="%s/%s">' % (SITE, PATHS["en"]))
    return "\n".join(lines)


def write_i18n():
    for lang in ("de", "fr", "pt", "ja"):
        t = T[lang]
        d = os.path.join(ROOT, "i18n", lang)
        os.makedirs(d, exist_ok=True)
        data = {"path": PATHS[lang], "h1": t["h1"], "desc": t["desc"], "section": t["kicker"],
                "main": main_html(lang, "../"), "faq": [[q, a] for q, a in t["faq"]]}
        with open(os.path.join(d, SLUG + ".json"), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
            f.write("\n")


def build(render):
    write_i18n()
    out = []
    for lang, prefix in (("en", "../"), ("es", "../../")):
        t = T[lang]
        out.append(render(path=PATHS[lang], lang=lang, title=t["h1"] + " | Saga Labs", desc=t["desc"], og_title=t["h1"],
                          body=main_html(lang, prefix), jsonld=jsonld(lang), alternates=_alts()))
    return out
