# -*- coding: utf-8 -*-
"""Pagina de Voice to Text (dictado en iPhone y Mac): /voice-to-text/ (EN) y /voice-to-text/es/.

Estilo de las capturas de App Store v3 (crema, tinta, violeta, amarillo) en una sola
columna, como Ko-fi. Fuente Fredoka (licencia OFL, alojada en fonts/fredoka.woff2).
No carga studio.css: la pagina lleva todo su CSS. Solo los precios van en recuadro.
Dos dibujos: la mascota (micro) y el candado. El DMG y appcast.xml (Sparkle) viven en
speakboard/downloads/ y los sube quien compila la app.

Comparativa con Wispr Flow (1 dic 2026): /voice-to-text/wispr-flow-alternative/ y
/voice-to-text/es/alternativa-a-wispr-flow/. Cada dato lleva su fuente en la propia pagina;
si cambia un precio de Wispr Flow, se cambia aqui y se pone la fecha nueva en "checked".

La app se llama «Voice to Text» (Marta, 8 dic 2026: la marca antigua no se usa en nada visible).
Las paginas vivian en /speakboard/...; en cada ruta vieja queda una redireccion minima
(REDIRECTS, abajo) porque esos enlaces estan en App Store Connect, en la app publicada y en
guias. El DMG y appcast.xml NO se mueven: la app de Mac publicada los busca en su URL vieja.
El ct= de la tienda tampoco cambia (es el identificador de la campana en App Store Connect).

Uso: python3 build_speakboard.py
"""
import html as H
import json

STORE = "https://apps.apple.com/app/id6834709098?pt=118348020&ct=aisagalab-speakboard"

SITE = "https://aisagalab.com"
DMG = "/speakboard/downloads/Speakboard-1.0.0-7.dmg"  # subir con cada release (build) y borrar el anterior
LAPTOP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 6.5A1.5 1.5 0 0 1 6.5 5h11A1.5 1.5 0 0 1 19 6.5V15H5zM2.5 18.5h19" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6.5" y="2.5" width="11" height="19" rx="3" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M10.5 18.2h3" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'
UNDERLINE = '<svg class="ul" viewBox="0 0 330 40" aria-hidden="true"><path d="M8 26C80 10 170 8 230 18S306 30 322 12" fill="none" stroke="#F6C343" stroke-width="13" stroke-linecap="round"/></svg>'

# Dibujos con el trazo de las capturas v3: contorno violeta grueso, cuerpo crema, mofletes rosas, chispas amarillas.
FACE = '<circle cx="{lx}" cy="{y}" r="18" fill="#7113FB"/><circle cx="{rx}" cy="{y}" r="18" fill="#7113FB"/><circle cx="{lh}" cy="{yh}" r="6" fill="#fff"/><circle cx="{rh}" cy="{yh}" r="6" fill="#fff"/>'
MASCOT = '''<svg class="mascot" viewBox="0 0 480 560" aria-hidden="true" focusable="false">
<g stroke="#F6C343" stroke-width="18" stroke-linecap="round"><path d="M98 128 62 118M116 88 92 60M148 46 142 14"/></g>
<g fill="none" stroke="#7113FB" stroke-width="18" stroke-linecap="round"><path d="M378 152a40 40 0 0 1 0 62M402 124a78 78 0 0 1 0 118M426 96a116 116 0 0 1 0 174"/></g>
<path d="M98 292v28a142 142 0 0 0 284 0v-28M240 462v48M170 516h140" fill="none" stroke="#7113FB" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="140" y="36" width="200" height="330" rx="100" fill="#FFF8EC" stroke="#7113FB" stroke-width="26"/>
<path d="M178 110v80" stroke="#fff" stroke-width="16" stroke-linecap="round"/>
''' + FACE.format(lx=208, rx=272, y=198, lh=214, rh=278, yh=191) + '''
<ellipse cx="182" cy="244" rx="20" ry="11" fill="#FF8FB8" opacity=".55"/><ellipse cx="298" cy="244" rx="20" ry="11" fill="#FF8FB8" opacity=".55"/>
<path d="M213 236q27 44 54 0z" fill="#7113FB" stroke="#7113FB" stroke-width="6" stroke-linejoin="round"/>
</svg>'''
LOCK = '''<svg class="lock" viewBox="0 0 360 392" aria-hidden="true" focusable="false">
<g stroke="#F6C343" stroke-width="20" stroke-linecap="round"><path d="M278 92 300 66M298 122 336 110M258 62 256 24"/></g>
<path d="M112 196v-66a68 68 0 0 1 136 0v66" fill="none" stroke="#7113FB" stroke-width="30" stroke-linecap="round"/>
<rect x="58" y="168" width="244" height="200" rx="62" fill="#FFF8EC" stroke="#7113FB" stroke-width="26"/>
<path d="M98 214v62" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".95"/>
<path d="M266 226v100" stroke="#E9DCF8" stroke-width="14" stroke-linecap="round" opacity=".9"/>
''' + FACE.format(lx=148, rx=212, y=252, lh=154, rh=218, yh=245) + '''
<ellipse cx="116" cy="296" rx="21" ry="11" fill="#FF8FB8" opacity=".6"/><ellipse cx="244" cy="296" rx="21" ry="11" fill="#FF8FB8" opacity=".6"/>
<path d="M158 292q22 36 44 0-22 9-44 0z" fill="#7113FB" stroke="#7113FB" stroke-width="6" stroke-linejoin="round"/>
</svg>'''

CSS = """
:root{--ink:#1B1530;--ink2:#625C6C;--v:#7113FB;--v2:#5B0BD6;--cream:#F2EDE4;--paper:#FFFDF8;--y:#F6C343;--on-ink2:#CFC8E0;--ink-h:#352C55;
--display:"Fredoka",ui-rounded,"Arial Rounded MT Bold",system-ui,sans-serif;
--body:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;color-scheme:light}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--cream);color:var(--ink);font:18px/1.55 var(--body)}
a{color:inherit}
a:focus-visible,summary:focus-visible{outline:3px solid var(--v);outline-offset:3px;border-radius:8px}
.skip{position:absolute;left:-9999px}
.skip:focus{left:16px;top:12px;z-index:10;background:var(--paper);padding:8px 12px;border-radius:8px}
h1,h2,h3,.brand,.top nav,.btn,summary,.price{font-family:var(--display)}
h1,h2,h3{margin:0;text-wrap:balance}
.col{max-width:760px;margin:0 auto;padding:0 24px}
.wide{max-width:1100px;margin:0 auto;padding:0 24px}
.top{display:flex;align-items:center;justify-content:space-between;gap:16px;max-width:1200px;margin:0 auto;padding:20px 24px}
.brand{display:flex;align-items:center;gap:10px;font-size:22px;font-weight:600;text-decoration:none}
.brand img{width:36px;height:36px;border-radius:9px}
.top nav{display:flex;gap:24px;font-size:17px;font-weight:500}
.top nav a,.foot a{text-decoration:none}
.top nav a:hover,.foot a:hover{color:var(--v)}
.hero{text-align:center;padding:64px 0 88px}
.hero .col{max-width:1100px}
.kicker{margin:0 0 16px;font-size:17px;color:var(--ink2)}
h1{font-size:clamp(54px,8.6vw,112px);line-height:1.02;font-weight:700;letter-spacing:-.01em}
.em{position:relative;z-index:0;white-space:nowrap;color:var(--v)}
.ul{position:absolute;z-index:-1;left:-3%;top:74%;width:106%;height:auto}
.lead{max-width:40ch;margin:28px auto 0;font-size:clamp(19px,2vw,21px);color:var(--ink2)}
.btns{display:grid;grid-template-columns:repeat(2,minmax(0,280px));justify-content:center;gap:14px;margin-top:32px}
.btn{display:flex;align-items:center;justify-content:center;gap:10px;min-height:58px;padding:0 20px;border-radius:999px;background:var(--v);color:#fff;font-size:19px;font-weight:600;text-decoration:none;transition:transform .15s,background-color .15s}
.btn:hover{background:var(--v2);transform:translateY(-2px)}
.btn svg{width:24px;height:24px;flex:none}
.btn.ios{background:var(--ink)}
.btn.ios:hover{background:var(--ink-h)}
.note{margin:14px 0 0;font-size:15px;color:var(--ink2)}
.mascot{display:block;width:min(240px,56vw);height:auto;margin:48px auto 0}
.how{background:var(--ink);color:var(--paper);padding:88px 0 96px;text-align:center}
.sec{padding:104px 0 0}
h2{font-size:clamp(38px,5.4vw,58px);line-height:1.06;font-weight:700;text-align:center}
.steps{list-style:none;margin:56px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:48px}
.steps li{min-width:0}
.n{display:block;font-family:var(--display);font-size:60px;font-weight:700;line-height:1;color:var(--y)}
.steps h3{margin-top:14px;font-size:24px;line-height:1.2;font-weight:600}
.steps p{margin:10px auto 0;max-width:34ch;color:var(--on-ink2)}
.priv{text-align:center}
.lock{display:block;width:190px;height:auto;margin:0 auto 32px}
.priv p{max-width:46ch;margin:18px auto 0;font-size:19px;color:var(--ink2)}
.priv a{color:var(--v);font-weight:600}
.plans{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:56px}
.plan{min-width:0;background:var(--paper);border:3px solid var(--ink);border-radius:24px;padding:28px 26px 30px}
.plan.best{box-shadow:8px 8px 0 var(--v)}
.plan h3{font-size:22px;font-weight:600}
.price{margin:6px 0 16px;font-size:46px;font-weight:700;line-height:1.1}
.price small{white-space:nowrap;font-family:var(--body);font-size:16px;font-weight:500;color:var(--ink2)}
.plan ul{margin:0;padding-left:20px;color:var(--ink2)}
.plan li+li{margin-top:6px}
.pnote{max-width:60ch;margin:32px auto 0;text-align:center;font-size:16px;color:var(--ink2)}
.qs{margin-top:40px}
details{padding:16px 0}
summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:baseline;gap:16px;font-size:22px;font-weight:600}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";flex:none;font-size:30px;line-height:1;color:var(--v)}
details[open] summary::after{content:"\\2212"}
details p{margin:10px 0 0;color:var(--ink2)}
.foot{margin-top:104px;padding:32px 0 44px;font-size:15px;color:var(--ink2)}
.foot .wide{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px 24px}
.foot nav{display:flex;flex-wrap:wrap;gap:20px}
@media(max-width:900px){
.steps,.plans{grid-template-columns:minmax(0,1fr)}
.plans{max-width:520px;margin-left:auto;margin-right:auto}
}
@media(max-width:620px){.btns{grid-template-columns:minmax(0,320px)}}
@media(max-width:760px){
.top,.col,.wide{padding-left:16px;padding-right:16px}
.top nav{gap:16px}
.hero{padding:40px 0 64px}
.how{padding:64px 0 72px}
.sec{padding-top:80px}
.steps{gap:36px}
.plan.best{box-shadow:6px 6px 0 var(--v)}
.foot{margin-top:80px}
}
.pnote .vs{color:var(--v);font-weight:600}
@media(prefers-reduced-motion:reduce){.btn{transition:none}.btn:hover{transform:none}}
"""

T = {
 "en": dict(lang="en", path="/voice-to-text/", skip="Skip to content",
  title="Voice to Text Keyboard & Notes for iPhone and Mac | Saga Lab",
  desc="Dictation for iPhone and Mac. Speech recognition runs on your device, your voice is never uploaded, and Pro costs less than the alternatives.",
  plat="Dictation · iPhone and Mac", h1="Speak. It types.",
  lead="Voice dictation for iPhone and Mac that runs on your device. Your voice is never uploaded.",
  mac="Download for Mac", macn="macOS 14+ · Apple silicon", ios="Get it on iPhone",
  how="How it works", steps=[("Press the key or the microphone", "On iPhone, switch to the Voice to Text keyboard and tap the microphone. On Mac, hold the dictation key (Fn by default) and release it when you finish."), ("Speak normally", "Speech is recognized on your device."), ("Text appears where you type", "Messages, mail, notes or a browser: it is inserted where your cursor is. The Mac app also drops hesitation sounds such as um and uh.")],
  priv="Your voice stays on your device", privp=("Speech recognition runs locally on your iPhone and your Mac. Audio is never sent to a server.", "Nothing is processed in the cloud. On iPhone, after the one-time download of the speech model, Voice to Text dictates without internet, in airplane mode too. We tested it in airplane mode on iPhone on December 4, 2026."), privl="Privacy policy", privu="/privacy.html",
  price="Pricing", free="Earlier versions", freeli=["iPhone 1.0.1 and Mac 1.0.0 include a weekly allowance.", "iPhone 1.0.2 requires Pro to dictate. See the version in the App Store."], mo="/ month", yr="/ year",
  pro="Pro Monthly", proa="Pro Annual", proli=["Unlimited words", "iPhone sessions of 20 minutes or until you stop", "Full history", "One account on iPhone and Mac"], annli=["Unlimited words", "iPhone sessions of 20 minutes or until you stop", "Full history", "One account on iPhone and Mac", "3-day free trial"],
  pn="Prices shown are in US dollars. One Pro account works on iPhone and Mac. On iPhone you subscribe in the app. On Mac you subscribe from the app after signing in.",
  faq="Questions",
  faqs=[("Which languages are supported?", "More than 25, including most European languages plus others such as Japanese, Chinese and Korean. The full list is in the language settings of the app."), ("Is one subscription enough for iPhone and Mac?", "Yes. Pro is tied to one account and works on both devices."), ("Can I cancel anytime?", "Yes. Cancel whenever you want and Pro stays active until the end of the paid period."), ("Is my voice uploaded?", "No. Audio is processed on your device and is not sent anywhere."), ("Does it work without internet?", "On iPhone, after the one-time download of the speech model, Voice to Text dictates without internet, in airplane mode too. We tested it in airplane mode on iPhone on December 4, 2026. Sign-in, purchases and the speech model download need a connection.")],
  vs="Voice to Text vs Wispr Flow: price and privacy, side by side",
  foot=("Saga Lab", "Privacy", "Terms", "Support"), termsu="/terms.html", supu="/support.html", home="/index.html"),
 "es": dict(lang="es", path="/voice-to-text/es/", skip="Saltar al contenido",
  title="Teclado de voz y notas para iPhone y Mac | Saga Lab",
  desc="Dictado para iPhone y Mac. El reconocimiento de voz se ejecuta en tu dispositivo, tu voz nunca se sube y Pro cuesta menos que las alternativas.",
  plat="Dictado · iPhone y Mac", h1="Habla. Se escribe.",
  lead="Dictado por voz para iPhone y Mac que funciona en tu dispositivo. Tu voz nunca se sube a ningún servidor.",
  mac="Descargar para Mac", macn="macOS 14+ · Apple silicon", ios="Instalar en iPhone",
  how="Cómo funciona", steps=[("Pulsa la tecla o el micrófono", "En iPhone, cambia al teclado Voice to Text y toca el micrófono. En Mac, mantén pulsada la tecla de dictado (Fn por defecto) y suéltala al terminar."), ("Habla con normalidad", "La voz se reconoce en tu dispositivo."), ("El texto aparece donde escribes", "Mensajes, correo, notas o el navegador: se inserta donde está el cursor. La app de Mac también quita muletillas como eh y um.")],
  priv="Tu voz no sale de tu dispositivo", privp=("El reconocimiento de voz se ejecuta en local, en tu iPhone y en tu Mac. El audio no se envía a ningún servidor.", "No se procesa nada en la nube. En el iPhone, después de descargar una vez el modelo de voz, Voice to Text dicta sin internet, también en modo avión. Lo probamos en modo avión en un iPhone el 4 de diciembre de 2026."), privl="Política de privacidad", privu="/privacy.html",
  price="Precios", free="Versiones anteriores", freeli=["iPhone 1.0.1 y Mac 1.0.0 incluyen una cuota semanal.", "En iPhone 1.0.2 hace falta Pro para dictar. Consulta la versión en el App Store."], mo="/ mes", yr="/ año",
  pro="Pro mensual", proa="Pro anual", proli=["Palabras ilimitadas", "Sesiones de 20 minutos o hasta que las pares en iPhone", "Historial completo", "Una cuenta en iPhone y Mac"], annli=["Palabras ilimitadas", "Sesiones de 20 minutos o hasta que las pares en iPhone", "Historial completo", "Una cuenta en iPhone y Mac", "3 días de prueba gratis"],
  pn="El checkout web muestra su moneda. En el App Store español son 6,99 € al mes o 34,99 € al año. Una cuenta Pro funciona en iPhone y Mac. En iPhone te suscribes en la app. En Mac te suscribes desde la app tras iniciar sesión.",
  faq="Preguntas frecuentes",
  faqs=[("¿Qué idiomas admite?", "Más de 25, entre ellos la mayoría de los idiomas europeos y otros como japonés, chino y coreano. La lista completa está en los ajustes de idioma de la app."), ("¿Una suscripción sirve para iPhone y Mac?", "Sí. Pro va ligado a una cuenta y funciona en ambos dispositivos."), ("¿Puedo cancelar cuando quiera?", "Sí. Cancela en cualquier momento y Pro sigue activo hasta el final del periodo pagado."), ("¿Se sube mi voz?", "No. El audio se procesa en tu dispositivo y no se envía a ningún sitio."), ("¿Funciona sin internet?", "En el iPhone, después de descargar una vez el modelo de voz, Voice to Text dicta sin internet, también en modo avión. Lo probamos en modo avión en un iPhone el 4 de diciembre de 2026. Iniciar sesión, comprar y descargar el modelo de voz sí necesitan conexión.")],
  vs="Voice to Text vs Wispr Flow: precio y privacidad, frente a frente",
  foot=("Saga Lab", "Privacidad", "Términos", "Soporte"), termsu="/terms.html", supu="/support.html", home="/index.html"),
}


def page(t):
    up = "../../" if t["lang"] == "es" else "../"
    e = H.escape
    first, rest = t["h1"].split(" ", 1)
    steps = "".join('<li><span class="n" aria-hidden="true">%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(t["steps"]))
    faqs = "".join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in t["faqs"])
    li = lambda xs: "".join("<li>%s</li>" % e(x) for x in xs)
    en_url, es_url = SITE + "/voice-to-text/", SITE + "/voice-to-text/es/"
    btns = '<div class="btns"><a class="btn mac" href="%s" download>%s%s</a><a class="btn ios" href="%s">%s%s</a></div>' % (DMG, LAPTOP, e(t["mac"]), STORE, PHONE, e(t["ios"]))
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="UTF-8">
<meta name="darkreader-lock">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{SITE}{t['path']}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="es" href="{es_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:title" content="Voice to Text: {e(t['h1'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{SITE}{t['path']}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}/images/apps/voice-to-text/icon.webp">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#F2EDE4">
<link rel="icon" href="{up}images/apps/voice-to-text/icon.webp" type="image/webp">
<link rel="preload" href="{up}fonts/fredoka.woff2" as="font" type="font/woff2" crossorigin>
<style>@font-face{{font-family:"Fredoka";src:url("{up}fonts/fredoka.woff2") format("woff2");font-weight:300 700;font-display:swap}}{CSS}</style>
<script src="/umami.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="top">
  <a class="brand" href="{t['path']}"><img src="{up}images/apps/voice-to-text/icon.webp" alt="" width="36" height="36">Voice to Text</a>
  <nav aria-label="Voice to Text"><a href="#pricing">{e(t['price'])}</a></nav>
</header>
<main id="main">
  <section class="hero"><div class="col">
    <p class="kicker">{e(t['plat'])}</p>
    <h1>{e(first)} <span class="em">{e(rest)}{UNDERLINE}</span></h1>
    <p class="lead">{e(t['lead'])}</p>
    {btns}
    <p class="note"><a href="/voice-to-text/demo/?utm_source=sagalab">{'Watch a 10-second iPhone dictation demo' if t['lang']=='en' else 'Ver la demo de dictado de 10 segundos (en inglés)'}</a></p>
    <p class="note">{e(t['macn'])}</p>
    <p class="note"><a href="{'/blog/dictate-a-text-message-iphone.html' if t['lang']=='en' else '/blog/es/dictar-mensaje-texto-iphone.html'}">{'Time a message by voice and by hand' if t['lang']=='en' else 'Cronometra un mensaje dictado y escrito a mano'}</a></p>
    {MASCOT}
  </div></section>
  <section class="how" id="how"><div class="wide"><h2>{e(t['how'])}</h2><ol class="steps">{steps}</ol></div></section>
  <section class="sec priv" id="privacy"><div class="col">{LOCK}<h2>{e(t['priv'])}</h2><p>{e(t['privp'][0])}</p><p>{e(t['privp'][1])} <a href="{t['privu']}">{e(t['privl'])}</a></p></div></section>
  <section class="sec" id="pricing"><div class="wide"><h2>{e(t['price'])}</h2><div class="plans">
    <div class="plan"><h3>{e(t['free'])}</h3><p class="price">$0</p><ul>{li(t['freeli'])}</ul></div>
    <div class="plan"><h3>{e(t['pro'])}</h3><p class="price">$5.99 <small>{e(t['mo'])}</small></p><ul>{li(t['proli'])}</ul></div>
    <div class="plan best"><h3>{e(t['proa'])}</h3><p class="price">$29.99 <small>{e(t['yr'])}</small></p><ul>{li(t['annli'])}</ul></div>
  </div><p class="pnote">{e(t['pn'])}</p>{btns}<p class="pnote"><a class="vs" href="{VS[t['lang']]['path']}">{e(t['vs'])}</a></p></div></section>
  <section class="sec" id="faq"><div class="col"><h2>{e(t['faq'])}</h2><div class="qs">{faqs}</div></div></section>
</main>
<footer class="foot">
  <div class="wide">
    <span>&copy; 2026 Saga Lab</span>
    <nav aria-label="Saga Lab"><a href="{t['home']}">{t['foot'][0]}</a><a href="{t['privu']}">{t['foot'][1]}</a><a href="{t['termsu']}">{t['foot'][2]}</a><a href="{t['supu']}">{t['foot'][3]}</a></nav>
  </div>
</footer>
</body>
</html>
'''


# Comparativa con Wispr Flow. Datos comprobados el 1 dic 2026: precios de Wispr Flow en wisprflow.ai/pricing,
# docs.wisprflow.ai y su ficha del App Store (EE. UU. y Espana); Voice to Text en su codigo (iOS ac8d489, Mac 8a63f6c)
# y en App Store Connect. Sin internet: probado en un iPhone el 4 dic 2026 (iPhone si, Mac no probado).
VS_CSS = """
.art{padding:48px 0 0}
.art h1{font-size:clamp(40px,6.4vw,74px);line-height:1.06}
.art .lead{max-width:none;margin:24px 0 0}
.disc{margin:18px 0 0;font-size:16px;color:var(--ink2)}
.bars{margin:44px 0 0}
.bar{margin:0 0 22px}
.bar p{display:flex;justify-content:space-between;flex-wrap:wrap;gap:4px 12px;margin:0 0 8px;font-family:var(--display);font-size:20px;font-weight:600}
.bar i{display:block;height:30px;border:3px solid var(--ink);border-radius:999px;background:#E4DCCD}
.bar.sb i{background:var(--v)}
.bars figcaption{font-size:15px;color:var(--ink2)}
.art h2{margin:88px 0 0;font-size:clamp(30px,4.2vw,42px);text-align:left}
.art p{margin:16px 0 0}
.art ul,.art ol{margin:20px 0 0;padding-left:22px}
.art li+li{margin-top:14px}
.art a{color:var(--v);font-weight:600}
.art .btn{color:#fff}
.srcs h2{font-size:26px}
.tbl{margin-top:28px;overflow-x:auto;background:var(--paper);border:3px solid var(--ink);border-radius:24px}
table{width:100%;border-collapse:collapse;font-size:16px;line-height:1.45}
th,td{padding:13px 16px;text-align:left;vertical-align:top}
thead th{font-family:var(--display);font-size:19px;font-weight:600;border-bottom:3px solid var(--ink)}
tbody tr+tr>*{border-top:1px solid #E4DCCD}
tbody th{width:31%;font-weight:600}
.art .src{font-size:15px;color:var(--ink2)}
.src li+li{margin-top:6px}
.src a{font-weight:500}
.cta{text-align:center}
.cta h2{text-align:center}
.cta .mascot{margin-top:72px}
@media(max-width:760px){.art{padding-top:32px}table{font-size:15px}th,td{padding:11px 12px}.art h2{margin-top:72px}}
"""

WISPR_SRC = [
    ("Wispr Flow pricing", "https://wisprflow.ai/pricing"),
    ("Wispr Flow: Flow plans and what's included", "https://docs.wisprflow.ai/articles/9559327591-flow-plans-and-what-s-included"),
    ("Wispr Flow: data controls", "https://wisprflow.ai/data-controls"),
    ("Wispr Flow: accuracy and known limitations", "https://docs.wisprflow.ai/articles/4048537120-what-to-expect-from-flow-accuracy-and-known-limitations"),
    ("Wispr Flow: set up the Flow keyboard on iPhone", "https://docs.wisprflow.ai/articles/7453988911-set-up-the-flow-keyboard-on-iphone"),
    ("Wispr Flow: setup guide", "https://docs.wisprflow.ai/articles/3152211871-setup-guide"),
    ("Wispr Flow: supported devices and system requirements", "https://docs.wisprflow.ai/articles/1036674442-supported-devices-and-system-requirements"),
]

VS = {
 "en": dict(lang="en", path="/voice-to-text/wispr-flow-alternative/", home="/voice-to-text/",
  title="Wispr Flow Alternative for iPhone and Mac: Voice to Text vs Wispr Flow (2026)",
  desc="Voice to Text vs Wispr Flow, checked December 1, 2026: $29.99 a year vs $143.99, speech recognized on your device instead of the cloud, and where Wispr Flow still wins.",
  kicker="Wispr Flow alternative · Updated December 1, 2026",
  h1=("A Wispr Flow alternative for", "a fifth", "of the price"),
  lead="Voice to Text Pro costs $29.99 a year. Wispr Flow Pro costs $143.99. Both turn your voice into text on iPhone and Mac. Here is what the extra $114 buys you, and where your voice goes in each one.",
  disc="We make Voice to Text, so keep that in mind. We checked every price and fact on this page on December 1, 2026, and linked the sources at the end. Where Wispr Flow is the better choice, we say so.",
  bars=(("Wispr Flow Pro", "$143.99 a year", 100), ("Voice to Text Pro", "$29.99 a year", 20.83)),
  cap="Yearly Pro plans in the US App Store on December 1, 2026. Paying monthly: $15.00 for Wispr Flow, $5.99 for Voice to Text.",
  body="""
<h2>Is Voice to Text a good Wispr Flow alternative?</h2>
<p>Yes, if you dictate on an iPhone or a Mac and mainly want your words typed accurately. You pay about a fifth as much, your speech is recognized on your own device instead of a server, and you can start without an account.</p>
<p>Stay with Wispr Flow if you need Windows or Android, more than 25 languages, or an AI that rewrites and formats what you say.</p>

<h2>Voice to Text vs Wispr Flow at a glance</h2>
<div class="tbl"><table>
<thead><tr><th scope="col"><span class="skip">Feature</span></th><th scope="col">Voice to Text</th><th scope="col">Wispr Flow</th></tr></thead>
<tbody>
<tr><th scope="row">Pro, paid yearly</th><td>$29.99 a year</td><td>$143.99 a year ($12 a month)</td></tr>
<tr><th scope="row">Pro, paid monthly</th><td>$5.99</td><td>$15.00</td></tr>
<tr><th scope="row">Free plan</th><td>Weekly allowance in iPhone 1.0.1 and Mac 1.0.0. iPhone 1.0.2 requires Pro.</td><td>2,000 words a week at full speed on Mac and Windows, then slower up to 5,000. A weekly limit on iPhone and Android, with no number published</td></tr>
<tr><th scope="row">Free trial of Pro</th><td>3 days, on the yearly plan</td><td>14 days</td></tr>
<tr><th scope="row">Where speech becomes text</th><td>On your iPhone or Mac</td><td>In the cloud</td></tr>
<tr><th scope="row">Without internet</th><td>On iPhone, yes, in airplane mode too, after the one-time download of the speech model</td><td>No. Its help pages say an internet connection is required</td></tr>
<tr><th scope="row">Account</th><td>Not needed to dictate</td><td>Sign-in is part of setup</td></tr>
<tr><th scope="row">App Store privacy label: Data Used to Track You</th><td>None</td><td>Identifiers, Usage Data</td></tr>
<tr><th scope="row">Works on</th><td>iPhone (iOS 17 or later) and Mac (macOS 14 or later)</td><td>Mac, Windows, iPhone (iOS 18.3 or later) and Android</td></tr>
<tr><th scope="row">Languages</th><td>More than 25</td><td>More than 100</td></tr>
<tr><th scope="row">AI rewriting, styles and snippets</th><td>No. The Mac app removes um and uh</td><td>Yes</td></tr>
</tbody></table></div>

<h2>Where Voice to Text is better</h2>
<ul>
<li><strong>It costs a fifth as much.</strong> $29.99 a year against $143.99, or $5.99 a month against $15. Even Wispr Flow's student plan, at $72 a year, costs more than twice Voice to Text's yearly plan.</li>
<li><strong>Your voice is recognized on your device.</strong> Voice to Text turns speech into text on your iPhone or Mac, and the audio is not sent to any server. Wispr Flow's data page says it plainly: "Transcription always occurs on the cloud." To be fair to them, they keep zero data retention agreements with their AI providers, and you can turn off the use of your data for training.</li>
<li><strong>It dictates without internet on iPhone.</strong> On iPhone, after the one-time download of the speech model, Voice to Text dictates without internet, in airplane mode too. We tested it in airplane mode on iPhone on December 4, 2026. Signing in, buying Pro and downloading the model do need a connection. Wispr Flow's help pages say an internet connection is required.</li>
<li><strong>No account to start.</strong> Install it, let it download the speech model once, and dictate. You only sign in to buy Pro on Mac, or to use one Pro subscription on both devices. Wispr Flow asks you to sign in during setup, and its iPhone keyboard hides dictation while you are signed out.</li>
<li><strong>Nothing under "Data Used to Track You".</strong> That section of Voice to Text's App Store privacy label is empty. Wispr Flow's lists identifiers and usage data.</li>
</ul>

<h2>Where Wispr Flow is better</h2>
<ul>
<li><strong>Windows, Android and older Macs.</strong> Voice to Text only exists for iPhone and for Macs with macOS 14 or later. Wispr Flow also runs on Windows, Android and macOS 12.</li>
<li><strong>AI editing.</strong> Wispr Flow cleans up filler words, formats your text and offers writing styles, a personal dictionary and snippets. Voice to Text writes down what you say. On Mac it also drops um and uh, and that is all.</li>
<li><strong>More languages.</strong> Over 100, against Voice to Text's 25 or so.</li>
<li><strong>A longer trial.</strong> 14 days free, against our 3.</li>
<li><strong>The iPhone keyboard stays put.</strong> Wispr Flow's help page says its keyboard records on its own. Voice to Text opens its app for the first dictation of each session to switch the microphone on. You go back to what you were doing, and the rest of that session's dictations happen right in the keyboard.</li>
<li><strong>Teams and compliance.</strong> Team plans, SSO and audit logs on Enterprise, and Wispr Flow says it is SOC 2 Type 2 compliant and supports HIPAA. Voice to Text has none of that.</li>
</ul>

<h2>Switching from Wispr Flow</h2>
<ol>
<li><strong>iPhone:</strong> install Voice to Text from the App Store, add its keyboard in Settings and allow Full Access. The app walks you through it.</li>
<li><strong>Mac:</strong> download the app, allow the microphone and Accessibility, then hold Fn while you talk. You can pick another key.</li>
<li><strong>Both:</strong> sign in with the same account on each if you want one Pro subscription for both.</li>
<li><strong>Cancel Wispr Flow</strong> where you bought it. If you subscribed in the iPhone app, that is Settings, your name, Subscriptions.</li>
</ol>
""",
  faq_h="Questions",
  faqs=[("How much does Wispr Flow cost?", "Wispr Flow Pro costs $15 a month, or $144 a year if you pay yearly ($143.99 in the US App Store). The free plan gives 2,000 words a week at full speed on Mac and Windows, then slows down up to 5,000. Team plans start at $18 per person per month, paid yearly."),
        ("Is there a cheaper alternative to Wispr Flow?", "Yes. Voice to Text costs $29.99 a year or $5.99 a month and works on iPhone and Mac. The annual subscription offers eligible users a 3-day trial. It does not rewrite your text with AI, and it has no Windows or Android app."),
        ("Does Wispr Flow work offline?", "No. Its help pages say an internet connection is required and that dictation is transcribed in the cloud. On iPhone, after the one-time download of the speech model, Voice to Text, by contrast, dictates without internet, in airplane mode too."),
        ("Is Wispr Flow safe to use?", "Wispr Flow uploads your voice to transcribe it in the cloud. It says it is SOC 2 Type 2 compliant, keeps zero data retention agreements with its AI providers and lets you opt out of model training. If you would rather your voice stayed on your device, Voice to Text never uploads the audio."),
        ("Does Voice to Text work on Windows or Android?", "No. Voice to Text is for iPhone and Mac only. If you need Windows or Android, Wispr Flow covers them."),
        ("Can one Voice to Text subscription cover iPhone and Mac?", "Yes. Pro is tied to your Voice to Text account, so it works on both once you sign in on each.")],
  src_h="Sources, checked December 1, 2026",
  src=WISPR_SRC + [("Wispr Flow on the App Store (US)", "https://apps.apple.com/us/app/wispr-flow/id6497229487"),
                   ("Voice to Text on the App Store (US)", "https://apps.apple.com/us/app/id6834709098")],
  src_note="Voice to Text facts come from our own app: version 1.0 for iPhone and 1.0.0 for Mac.",
  cta_h="Try Voice to Text", cta="Eligible users can try the annual plan free for 3 days, then pay $29.99 a year in the US."),
 "es": dict(lang="es", path="/voice-to-text/es/alternativa-a-wispr-flow/", home="/voice-to-text/es/",
  title="Alternativa a Wispr Flow para iPhone y Mac: Voice to Text vs Wispr Flow (2026)",
  desc="Voice to Text vs Wispr Flow, revisado el 1 de diciembre de 2026: 34,99 € al año frente a 143,99 €, tu voz se reconoce en tu dispositivo y no en la nube, y en qué gana Wispr Flow.",
  kicker="Alternativa a Wispr Flow · Actualizado el 1 de diciembre de 2026",
  h1=("Una alternativa a Wispr Flow por", "un cuarto", "del precio"),
  lead="Voice to Text Pro cuesta 34,99 € al año. Wispr Flow Pro, 143,99 €. Las dos convierten tu voz en texto en el iPhone y el Mac. Aquí tienes lo que obtienes por esos 109 € de más y adónde va tu voz en cada una.",
  disc="Voice to Text es nuestra, tenlo en cuenta. Comprobamos cada precio y cada dato de esta página el 1 de diciembre de 2026 y enlazamos las fuentes al final. Donde Wispr Flow es mejor opción, lo decimos.",
  bars=(("Wispr Flow Pro", "143,99 € al año", 100), ("Voice to Text Pro", "34,99 € al año", 24.3)),
  cap="Planes Pro anuales en la App Store de España el 1 de diciembre de 2026. Pagando al mes: 15,00 € Wispr Flow y 6,99 € Voice to Text.",
  body="""
<h2>¿Es Voice to Text una buena alternativa a Wispr Flow?</h2>
<p>Sí, si dictas en el iPhone o en el Mac y lo que quieres es que tus palabras se escriban bien. Pagas menos de la cuarta parte, tu voz se reconoce en tu propio dispositivo y no en un servidor, y puedes empezar sin cuenta.</p>
<p>Quédate con Wispr Flow si necesitas Windows o Android, más de 25 idiomas o una IA que reescriba y dé formato a lo que dices.</p>

<h2>Voice to Text vs Wispr Flow, de un vistazo</h2>
<div class="tbl"><table>
<thead><tr><th scope="col"><span class="skip">Característica</span></th><th scope="col">Voice to Text</th><th scope="col">Wispr Flow</th></tr></thead>
<tbody>
<tr><th scope="row">Pro, pago anual</th><td>34,99 € al año</td><td>143,99 € al año</td></tr>
<tr><th scope="row">Pro, pago mensual</th><td>6,99 €</td><td>15,00 €</td></tr>
<tr><th scope="row">Plan gratis</th><td>Cuota semanal en iPhone 1.0.1 y Mac 1.0.0. iPhone 1.0.2 requiere Pro.</td><td>2.000 palabras a la semana a velocidad normal en Mac y Windows; después, más lento hasta 5.000. En iPhone y Android hay un límite semanal, sin cifra publicada</td></tr>
<tr><th scope="row">Prueba gratis de Pro</th><td>3 días, en el plan anual</td><td>14 días</td></tr>
<tr><th scope="row">Dónde se convierte la voz en texto</th><td>En tu iPhone o tu Mac</td><td>En la nube</td></tr>
<tr><th scope="row">Sin internet</th><td>En el iPhone, sí, también en modo avión, después de descargar una vez el modelo de voz</td><td>No. Su ayuda dice que necesita conexión a internet</td></tr>
<tr><th scope="row">Cuenta</th><td>No hace falta para dictar</td><td>Iniciar sesión es parte de la configuración</td></tr>
<tr><th scope="row">Etiqueta de privacidad de la App Store: Datos usados para rastrearte</th><td>Ninguno</td><td>Identificadores, Datos de uso</td></tr>
<tr><th scope="row">Funciona en</th><td>iPhone (iOS 17 o posterior) y Mac (macOS 14 o posterior)</td><td>Mac, Windows, iPhone (iOS 18.3 o posterior) y Android</td></tr>
<tr><th scope="row">Idiomas</th><td>Más de 25</td><td>Más de 100</td></tr>
<tr><th scope="row">Reescritura con IA, estilos y fragmentos</th><td>No. La app de Mac quita los «eh» y «um»</td><td>Sí</td></tr>
</tbody></table></div>

<h2>En qué es mejor Voice to Text</h2>
<ul>
<li><strong>Cuesta menos de la cuarta parte.</strong> 34,99 € al año frente a 143,99 €, o 6,99 € al mes frente a 15 €. Hasta el plan de estudiante de Wispr Flow, 72 € al año, cuesta más del doble que el anual de Voice to Text.</li>
<li><strong>Tu voz se reconoce en tu dispositivo.</strong> Voice to Text convierte la voz en texto en tu iPhone o tu Mac, y el audio no se envía a ningún servidor. La página de datos de Wispr Flow lo dice sin rodeos: «Transcription always occurs on the cloud», la transcripción siempre se hace en la nube. Para ser justos, tienen acuerdos de retención cero con sus proveedores de IA y puedes desactivar el uso de tus datos para entrenar modelos.</li>
<li><strong>Dicta sin internet en el iPhone.</strong> En el iPhone, después de descargar una vez el modelo de voz, Voice to Text dicta sin internet, también en modo avión. Lo probamos en modo avión en un iPhone el 4 de diciembre de 2026. Iniciar sesión, comprar Pro y descargar el modelo sí necesitan conexión. La ayuda de Wispr Flow dice que necesita conexión a internet.</li>
<li><strong>Sin cuenta para empezar.</strong> La instalas, dejas que descargue el modelo de voz una vez y dictas. Solo inicias sesión para comprar Pro en Mac o para usar una misma suscripción Pro en los dos dispositivos. Wispr Flow te pide iniciar sesión al configurarla, y su teclado del iPhone oculta el dictado mientras no la has iniciado.</li>
<li><strong>Nada en «Datos usados para rastrearte».</strong> Esa sección de la etiqueta de privacidad de Voice to Text en la App Store está vacía. La de Wispr Flow incluye identificadores y datos de uso.</li>
</ul>

<h2>En qué es mejor Wispr Flow</h2>
<ul>
<li><strong>Windows, Android y Macs más antiguos.</strong> Voice to Text solo existe para iPhone y para Mac con macOS 14 o posterior. Wispr Flow funciona también en Windows, Android y macOS 12.</li>
<li><strong>Edición con IA.</strong> Wispr Flow quita muletillas, da formato al texto y tiene estilos de escritura, diccionario personal y fragmentos. Voice to Text escribe lo que dices. En Mac, además, quita los «eh» y «um», y nada más.</li>
<li><strong>Más idiomas.</strong> Más de 100, frente a los 25 y pico de Voice to Text.</li>
<li><strong>Una prueba más larga.</strong> 14 días gratis, frente a nuestros 3.</li>
<li><strong>El teclado del iPhone no se mueve de tu app.</strong> La ayuda de Wispr Flow dice que su teclado graba por sí solo. Voice to Text abre su app en el primer dictado de cada sesión para activar el micrófono. Vuelves a lo que estabas haciendo, y el resto de dictados de esa sesión se hacen en el propio teclado.</li>
<li><strong>Equipos y normativa.</strong> Planes de equipo, SSO y registros de auditoría en Enterprise, y Wispr Flow dice que cumple SOC 2 Type 2 y admite HIPAA. Voice to Text no tiene nada de eso.</li>
</ul>

<h2>Cómo pasarte de Wispr Flow</h2>
<ol>
<li><strong>iPhone:</strong> instala Voice to Text desde la App Store, añade su teclado en Ajustes y permite el acceso total. La app te guía.</li>
<li><strong>Mac:</strong> descarga la app, permite el micrófono y la accesibilidad, y mantén pulsada la tecla Fn mientras hablas. Puedes elegir otra tecla.</li>
<li><strong>Los dos:</strong> inicia sesión con la misma cuenta en cada uno si quieres una sola suscripción Pro.</li>
<li><strong>Cancela Wispr Flow</strong> donde lo contrataste. Si te suscribiste en la app del iPhone: Ajustes, tu nombre, Suscripciones.</li>
</ol>
""",
  faq_h="Preguntas frecuentes",
  faqs=[("¿Cuánto cuesta Wispr Flow?", "Wispr Flow Pro cuesta 15 € al mes o 143,99 € al año en la App Store de España. En su web, 15 $ al mes o 144 $ al año. El plan gratis da 2.000 palabras a la semana a velocidad normal en Mac y Windows y luego va más lento hasta 5.000. Los planes de equipo empiezan en 18 $ por persona y mes, pagando al año."),
        ("¿Wispr Flow es gratis?", "Tiene un plan gratis con límite semanal: en Mac y Windows, 2.000 palabras a velocidad normal y después más lento hasta un máximo de 5.000. En iPhone y Android también hay límite, pero no publica la cifra. Para dictar sin límite hay que pagar Pro. Nuestro plan anual ofrece 3 días de prueba a quienes cumplan las condiciones."),
        ("¿Hay una alternativa más barata a Wispr Flow?", "Sí. Voice to Text cuesta 34,99 € al año o 6,99 € al mes en la App Store de España y funciona en iPhone y Mac. No reescribe tu texto con IA y no tiene app para Windows ni Android."),
        ("¿Wispr Flow funciona en español?", "Sí. Wispr Flow admite más de 100 idiomas, español incluido. Voice to Text también dicta en español, en iPhone y en Mac."),
        ("¿Wispr Flow funciona sin internet?", "No. Su ayuda dice que necesita conexión a internet y que el dictado se transcribe en la nube. En el iPhone, después de descargar una vez el modelo de voz, Voice to Text, en cambio, dicta sin internet, también en modo avión."),
        ("¿Wispr Flow es seguro?", "Wispr Flow sube tu voz para transcribirla en la nube. Dice que cumple SOC 2 Type 2, que tiene acuerdos de retención cero con sus proveedores de IA y que puedes desactivar el uso de tus datos para entrenar modelos. Si prefieres que tu voz no salga de tu dispositivo, Voice to Text no sube el audio."),
        ("¿Voice to Text funciona en Windows o Android?", "No. Voice to Text es solo para iPhone y Mac. Si necesitas Windows o Android, Wispr Flow los cubre."),
        ("¿Una suscripción sirve para iPhone y Mac?", "Sí. Pro va ligado a tu cuenta de Voice to Text y funciona en los dos cuando inicias sesión en cada uno.")],
  src_h="Fuentes, comprobadas el 1 de diciembre de 2026",
  src=WISPR_SRC + [("Wispr Flow en la App Store (España)", "https://apps.apple.com/es/app/wispr-flow/id6497229487"),
                   ("Wispr Flow en la App Store (EE. UU.)", "https://apps.apple.com/us/app/wispr-flow/id6497229487"),
                   ("Voice to Text en la App Store (España)", "https://apps.apple.com/es/app/id6834709098")],
  src_note="Los datos de Voice to Text salen de nuestra propia app: versión 1.0 para iPhone y 1.0.0 para Mac.",
  cta_h="Prueba Voice to Text", cta="El anual en el App Store español cuesta 34,99 € al año tras los 3 días de prueba para cuentas elegibles."),
}


def vs_page(v):
    e = H.escape
    t = T[v["lang"]]
    url = SITE + v["path"]
    a, em, b = v["h1"]
    bars = "".join('<div class="bar%s"><p><span>%s</span><span>%s</span></p><i style="width:%s%%"></i></div>'
                   % (" sb" if n.startswith("Voice to Text") else "", e(n), e(p), w) for n, p, w in v["bars"])
    faqs = "".join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(x)) for q, x in v["faqs"])
    src = "".join('<li><a href="%s" rel="nofollow">%s</a></li>' % (e(u), e(n)) for n, u in v["src"])
    btns = '<div class="btns"><a class="btn mac" href="%s" download>%s%s</a><a class="btn ios" href="%s">%s%s</a></div>' % (DMG, LAPTOP, e(t["mac"]), STORE, PHONE, e(t["ios"]))
    org = {"@type": "Organization", "name": "Saga Lab", "url": SITE + "/"}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": v["title"], "description": v["desc"], "inLanguage": v["lang"],
         "datePublished": "2026-12-01", "dateModified": "2026-12-01", "author": org, "publisher": org,
         "mainEntityOfPage": url, "image": SITE + "/images/apps/voice-to-text/icon.webp"},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in v["faqs"]]}]}
    jsonld = json.dumps(ld, ensure_ascii=False, indent=1).replace("</", "<\\/")
    return f'''<!DOCTYPE html>
<html lang="{v['lang']}">
<head>
<meta charset="UTF-8">
<meta name="darkreader-lock">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(v['title'])}</title>
<meta name="description" content="{e(v['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}{VS['en']['path']}">
<link rel="alternate" hreflang="es" href="{SITE}{VS['es']['path']}">
<link rel="alternate" hreflang="x-default" href="{SITE}{VS['en']['path']}">
<meta property="og:title" content="{e(v['title'])}">
<meta property="og:description" content="{e(v['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<meta property="og:image" content="{SITE}/images/apps/voice-to-text/icon.webp">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#F2EDE4">
<link rel="icon" href="/images/apps/voice-to-text/icon.webp" type="image/webp">
<link rel="preload" href="/fonts/fredoka.woff2" as="font" type="font/woff2" crossorigin>
<style>@font-face{{font-family:"Fredoka";src:url("/fonts/fredoka.woff2") format("woff2");font-weight:300 700;font-display:swap}}{CSS}{VS_CSS}</style>
<script type="application/ld+json">
{jsonld}
</script>
<script src="/umami.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="top">
  <a class="brand" href="{v['home']}"><img src="/images/apps/voice-to-text/icon.webp" alt="" width="36" height="36">Voice to Text</a>
  <nav aria-label="Voice to Text"><a href="{v['home']}#pricing">{e(t['price'])}</a></nav>
</header>
<main id="main" class="art">
  <article class="col">
    <p class="kicker">{e(v['kicker'])}</p>
    <h1>{e(a)} <span class="em">{e(em)}{UNDERLINE}</span> {e(b)}</h1>
    <p class="lead">{e(v['lead'])}</p>
    <p class="disc">{e(v['disc'])}</p>
    <figure class="bars">{bars}<figcaption>{e(v['cap'])}</figcaption></figure>
{v['body']}
    <section class="sec-faq"><h2>{e(v['faq_h'])}</h2><div class="qs">{faqs}</div></section>
    <section class="cta">{MASCOT}<h2>{e(v['cta_h'])}</h2><p>{e(v['cta'])}</p>{btns}</section>
    <section class="srcs"><h2>{e(v['src_h'])}</h2><ul class="src">{src}</ul><p class="src">{e(v['src_note'])}</p></section>
  </article>
</main>
<footer class="foot">
  <div class="wide">
    <span>&copy; 2026 Saga Lab</span>
    <nav aria-label="Saga Lab"><a href="{t['home']}">{t['foot'][0]}</a><a href="{t['privu']}">{t['foot'][1]}</a><a href="{t['termsu']}">{t['foot'][2]}</a><a href="{t['supu']}">{t['foot'][3]}</a></nav>
  </div>
</footer>
</body>
</html>
'''


# Rutas viejas -> nuevas. No borrar: hay enlaces publicados a las viejas.
REDIRECTS = [
    ("speakboard/", "/voice-to-text/", "en"),
    ("speakboard/es/", "/voice-to-text/es/", "es"),
    ("speakboard/wispr-flow-alternative/", "/voice-to-text/wispr-flow-alternative/", "en"),
    ("speakboard/es/alternativa-a-wispr-flow/", "/voice-to-text/es/alternativa-a-wispr-flow/", "es"),
    ("speakboard/demo/", "/voice-to-text/demo/", "en"),
    ("speakboard/ja/demo/", "/voice-to-text/ja/demo/", "ja"),
]
MOVED = {"en": ("This page has moved", "Continue to the new page"),
         "es": ("Esta página se ha movido", "Ir a la página nueva"),
         "ja": ("このページは移動しました", "新しいページへ")}


def redirect_page(new, lang):
    """HTML minimo en la ruta vieja: canonical y meta refresh a la nueva. El script conserva
    ?utm_source=... y #pricing (la demo cambia el ct de la tienda segun utm_source)."""
    title, go = MOVED[lang]
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<link rel="canonical" href="{SITE}{new}">
<script>location.replace("{new}" + location.search + location.hash)</script>
<meta http-equiv="refresh" content="0; url={new}">
</head>
<body>
<p>{title}. <a href="{new}">{go}</a></p>
</body>
</html>
'''


def main():
    from speakboard_demo import build as build_demo
    build_demo()
    import os
    for old, new, lang in REDIRECTS:
        os.makedirs(old, exist_ok=True)
        open(old + "index.html", "w", encoding="utf-8").write(redirect_page(new, lang))
        print(old + "index.html -> " + new)
    for t, p in ((T["en"], "voice-to-text/index.html"), (T["es"], "voice-to-text/es/index.html")):
        open(p, "w", encoding="utf-8").write(page(t))
        print(p)
    for v in VS.values():
        p = v["path"].strip("/") + "/index.html"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(vs_page(v))
        print(p)


if __name__ == "__main__":
    main()
