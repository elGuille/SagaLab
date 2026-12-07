"""A timed message exercise in English and Spanish, using the blog's shared template."""
import json
from html import escape

SITE = "https://aisagalab.com/"
PAGES = {
    "en": ("blog/dictate-a-text-message-iphone.html", "How to dictate a text message on iPhone", "Send words your recipient can skim. Try the same message by voice and by hand, including the time it takes to fix mistakes."),
    "es": ("blog/es/dictar-mensaje-texto-iphone.html", "Cómo dictar un mensaje de texto en el iPhone", "Habla tú y que la otra persona pueda leerte. Compara el tiempo que tardas en dictar y escribir el mismo mensaje, incluidas las correcciones."),
}
BODY = {
    "en": """<p>In Messages, tap the text field so the keyboard opens. Tap the microphone on the keyboard, say your message, stop dictation and check the words before you tap Send. The recipient gets ordinary text they can read on a silent train.</p>
<h2>Which microphone should I tap?</h2><p>Use the dictation microphone on the keyboard. The Audio option in Messages creates a recording that the recipient can play. If you see a waveform ready to send and you wanted text, cancel the recording. If the keyboard microphone is missing, open Settings → General → Keyboard and turn on Enable Dictation. In a multilingual conversation, check the keyboard language first.</p>
<h2>Time one real reply</h2><blockquote>Can you meet me at the north entrance at six fifteen? The south gate closes at six. Bring the blue folder and text me when you get there.</blockquote>
<p>Open an empty draft. Start the timer below, type the reply and stop when you would send it. Repeat by dictating. Include every correction and compare the two times. The entrance and the two different times matter more than a missing comma. Leave the drafts unsent.</p>""",
    "es": """<p>En Mensajes, toca el campo de texto para abrir el teclado. Pulsa el micrófono del teclado, dicta, detén el dictado y lee el resultado antes de pulsar Enviar. A la otra persona le llega un mensaje escrito que puede leer incluso en el vagón silencioso de un tren.</p>
<h2>¿Qué micrófono tengo que pulsar?</h2><p>Usa el micrófono de dictado del teclado. La opción Audio de Mensajes crea una grabación que el destinatario puede reproducir. Si ves una onda de sonido lista para enviar y querías texto, cancela la grabación. Si falta el micrófono del teclado, abre Ajustes → General → Teclado y activa el dictado. En una conversación bilingüe, comprueba también el idioma del teclado.</p>
<h2>Cronometra una respuesta de verdad</h2><blockquote>¿Me esperas en la entrada norte a las seis y cuarto? La puerta sur cierra a las seis. Trae la carpeta azul y avísame cuando llegues.</blockquote>
<p>Abre un borrador vacío. Arranca el cronómetro, escribe la respuesta y páralo cuando la enviarías. Repite dictando. Cuenta el tiempo de corregirla y compara los dos resultados. La puerta y las dos horas distintas importan más que una coma. Puedes dejar los borradores sin enviar.</p>""",
}
END = {
    "en": """<h2>What does this tell you about screen time?</h2><p>If correcting “north” or “six fifteen” takes longer than typing, that reply is a poor fit for dictation. Try again with a longer update you would normally put off writing. This measures time spent composing one reply. To investigate total phone use, compare your Messages activity in Screen Time across similar days.</p>
<p>Apple Dictation is built in. Our dictation keyboard is another option for composing with on-device speech recognition. Open the app to set it up and download the model before testing it away from Wi-Fi. For an optional offline check, dictate into a local draft in Airplane Mode with Wi-Fi off. Reconnect before sending.</p>""",
    "es": """<h2>¿Dice algo sobre tu tiempo de pantalla?</h2><p>Si corregir «norte» o «seis y cuarto» te lleva más que escribir, ese mensaje te conviene teclearlo. Repite con una actualización más larga que normalmente dejarías para luego. El cronómetro mide el tiempo de redactar una respuesta. Si quieres investigar el uso total, compara la actividad de Mensajes en Tiempo de uso entre días parecidos.</p>
<p>El iPhone trae el dictado de Apple. Nuestro teclado es otra opción para redactar con reconocimiento de voz en el dispositivo. Abre la app para configurarla y descargar el modelo antes de probarla fuera de casa. Para comprobar el uso sin conexión, dicta en un borrador local con el modo avión activado y el wifi apagado. Vuelve a conectarte antes de enviarlo.</p>""",
}

def build(render, hreflang):
    for lang, (path, title, desc) in PAGES.items():
        en = lang == "en"
        labels = ("Start", "Stop", "seconds", "Writing timer") if en else ("Iniciar", "Parar", "segundos", "Cronómetro de redacción")
        timer = f'''<div aria-label="{labels[3]}"><button type="button" id="start">{labels[0]}</button> <button type="button" id="stop" disabled>{labels[1]}</button> <output id="elapsed" aria-live="polite"></output></div>
<script>(() => {{ const start = document.getElementById('start'), stop = document.getElementById('stop'), out = document.getElementById('elapsed'); let t; start.onclick = () => {{ t = Date.now(); start.disabled = true; stop.disabled = false; out.textContent = '…'; }}; stop.onclick = () => {{ out.textContent = ((Date.now()-t)/1000).toLocaleString(document.documentElement.lang, {{maximumFractionDigits: 1}}) + ' {labels[2]}'; stop.disabled = true; start.disabled = false; }}; }})();</script>'''
        apple = "https://support.apple.com/" + ("en-us" if en else "es-es") + "/guide/iphone/iph2c0651d2/ios"
        store = "https://apps.apple.com/app/apple-store/id6834709098?pt=118348020&amp;ct=saga-message-" + lang + "&amp;mt=8"
        links = f'<p><a href="{apple}">{"Apple’s guide to dictating text" if en else "Guía de Apple para dictar texto"}</a> · <a href="{store}">{"Our keyboard on the App Store" if en else "Nuestro teclado en el App Store"}</a></p>'
        date = "7 December 2026" if en else "7 de diciembre de 2026"
        body = f'<article><h1>{title}</h1><p class="article-meta">Saga Labs · <time datetime="2026-12-07">{date}</time></p><div class="article-body">{BODY[lang]}{timer}{END[lang]}{links}</div></article>'
        schema = {"@context":"https://schema.org","@type":"Article","headline":title,"datePublished":"2026-12-07","author":{"@type":"Organization","name":"Saga Labs","url":SITE},"mainEntityOfPage":SITE+path,"inLanguage":lang}
        yield render(path=path,lang=lang,title=escape(title)+" | Saga Labs",desc=escape(desc,quote=True),og_title=escape(title),body=body,jsonld=json.dumps(schema,ensure_ascii=False),alternates=hreflang(PAGES["en"][0],PAGES["es"][0]))
