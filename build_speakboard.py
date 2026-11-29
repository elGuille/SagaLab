# -*- coding: utf-8 -*-
"""Pagina de Speakboard (dictado en iPhone y Mac): /speakboard/ (EN) y /speakboard/es/.

Estilo de las capturas de App Store v3 (crema, tinta, violeta, amarillo) en una sola
columna, como Ko-fi. Fuente Fredoka (licencia OFL, alojada en fonts/fredoka.woff2).
No carga studio.css: la pagina lleva todo su CSS. Solo los precios van en recuadro.
Dos dibujos: la mascota (micro) y el candado. El DMG y appcast.xml (Sparkle) viven en
speakboard/downloads/ y los sube quien compila la app.

Uso: python3 build_speakboard.py
"""
import html as H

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
@media(prefers-reduced-motion:reduce){.btn{transition:none}.btn:hover{transform:none}}
"""

T = {
 "en": dict(lang="en", path="/speakboard/", other="/speakboard/es/", skip="Skip to content",
  title="Speakboard: voice dictation for iPhone and Mac, on your device | Saga Lab",
  desc="Dictation for iPhone and Mac. Speech recognition runs on your device, your voice is never uploaded, and Pro costs less than the alternatives.",
  plat="Dictation · iPhone and Mac", h1="Speak. It types.",
  lead="Voice dictation for iPhone and Mac that runs on your device. Your voice is never uploaded.",
  mac="Download for Mac", macn="macOS 14+ · Apple silicon", ios="Get it on iPhone",
  how="How it works", steps=[("Press the key or the microphone", "On iPhone, switch to the Speakboard keyboard and tap the microphone. On Mac, hold the dictation key (Fn by default) and release it when you finish."), ("Speak normally", "Speech is recognized on your device."), ("Text appears where you type", "Messages, mail, notes or a browser: it is inserted where your cursor is. The Mac app also drops hesitation sounds such as um and uh.")],
  priv="Your voice stays on your device", privp=("Speech recognition runs locally on your iPhone and your Mac. Audio is never sent to a server.", "Nothing is processed in the cloud."), privl="Privacy policy", privu="/privacy.html",
  price="Pricing", free="Free", freeli=["3,000 words a week on Mac, 1,500 on iPhone", "iPhone sessions of up to 5 minutes", "Last 20 dictations in history"], mo="/ month", yr="/ year",
  pro="Pro Monthly", proa="Pro Annual", proli=["Unlimited words", "iPhone sessions of 20 minutes or until you stop", "Full history", "One account on iPhone and Mac"], annli=["Unlimited words", "iPhone sessions of 20 minutes or until you stop", "Full history", "One account on iPhone and Mac", "3-day free trial"],
  pn="One Pro account works on iPhone and Mac. On iPhone you subscribe in the app. On Mac you subscribe from the app after signing in.",
  faq="Questions",
  faqs=[("Which languages are supported?", "More than 25, including most European languages plus others such as Japanese, Chinese and Korean. The full list is in the language settings of the app."), ("Is one subscription enough for iPhone and Mac?", "Yes. Pro is tied to one account and works on both devices."), ("Can I cancel anytime?", "Yes. Cancel whenever you want and Pro stays active until the end of the paid period."), ("Is my voice uploaded?", "No. Audio is processed on your device and is not sent anywhere.")],
  foot=("Saga Lab", "Privacy", "Terms", "Support"), termsu="/terms.html", supu="/support.html", home="/index.html", hreflang_other="es"),
 "es": dict(lang="es", path="/speakboard/es/", other="/speakboard/", skip="Saltar al contenido",
  title="Speakboard: dictado por voz para iPhone y Mac, en tu dispositivo | Saga Lab",
  desc="Dictado para iPhone y Mac. El reconocimiento de voz se ejecuta en tu dispositivo, tu voz nunca se sube y Pro cuesta menos que las alternativas.",
  plat="Dictado · iPhone y Mac", h1="Habla. Se escribe.",
  lead="Dictado por voz para iPhone y Mac que funciona en tu dispositivo. Tu voz nunca se sube a ningún servidor.",
  mac="Descargar para Mac", macn="macOS 14+ · Apple silicon", ios="Instalar en iPhone",
  how="Cómo funciona", steps=[("Pulsa la tecla o el micrófono", "En iPhone, cambia al teclado Speakboard y toca el micrófono. En Mac, mantén pulsada la tecla de dictado (Fn por defecto) y suéltala al terminar."), ("Habla con normalidad", "La voz se reconoce en tu dispositivo."), ("El texto aparece donde escribes", "Mensajes, correo, notas o el navegador: se inserta donde está el cursor. La app de Mac también quita muletillas como eh y um.")],
  priv="Tu voz no sale de tu dispositivo", privp=("El reconocimiento de voz se ejecuta en local, en tu iPhone y en tu Mac. El audio no se envía a ningún servidor.", "No se procesa nada en la nube."), privl="Política de privacidad", privu="/privacy.html",
  price="Precios", free="Gratis", freeli=["3.000 palabras a la semana en Mac, 1.500 en iPhone", "Sesiones de hasta 5 minutos en iPhone", "Últimos 20 dictados en el historial"], mo="/ mes", yr="/ año",
  pro="Pro mensual", proa="Pro anual", proli=["Palabras ilimitadas", "Sesiones de 20 minutos o hasta que las pares en iPhone", "Historial completo", "Una cuenta en iPhone y Mac"], annli=["Palabras ilimitadas", "Sesiones de 20 minutos o hasta que las pares en iPhone", "Historial completo", "Una cuenta en iPhone y Mac", "3 días de prueba gratis"],
  pn="Una cuenta Pro funciona en iPhone y Mac. En iPhone te suscribes en la app. En Mac te suscribes desde la app tras iniciar sesión.",
  faq="Preguntas frecuentes",
  faqs=[("¿Qué idiomas admite?", "Más de 25, entre ellos la mayoría de los idiomas europeos y otros como japonés, chino y coreano. La lista completa está en los ajustes de idioma de la app."), ("¿Una suscripción sirve para iPhone y Mac?", "Sí. Pro va ligado a una cuenta y funciona en ambos dispositivos."), ("¿Puedo cancelar cuando quiera?", "Sí. Cancela en cualquier momento y Pro sigue activo hasta el final del periodo pagado."), ("¿Se sube mi voz?", "No. El audio se procesa en tu dispositivo y no se envía a ningún sitio.")],
  foot=("Saga Lab", "Privacidad", "Términos", "Soporte"), termsu="/terms.html", supu="/support.html", home="/index.html", hreflang_other="en"),
}


def page(t):
    up = "../../" if t["lang"] == "es" else "../"
    e = H.escape
    first, rest = t["h1"].split(" ", 1)
    steps = "".join('<li><span class="n" aria-hidden="true">%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(t["steps"]))
    faqs = "".join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in t["faqs"])
    li = lambda xs: "".join("<li>%s</li>" % e(x) for x in xs)
    en_url, es_url = SITE + "/speakboard/", SITE + "/speakboard/es/"
    btns = '<div class="btns"><a class="btn mac" href="%s" download>%s%s</a><a class="btn ios" href="https://apps.apple.com/app/id6834709098">%s%s</a></div>' % (DMG, LAPTOP, e(t["mac"]), PHONE, e(t["ios"]))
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
<meta property="og:title" content="Speakboard: {e(t['h1'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{SITE}{t['path']}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}/images/apps/speakboard/icon.webp">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#F2EDE4">
<link rel="icon" href="{up}images/apps/speakboard/icon.webp" type="image/webp">
<link rel="preload" href="{up}fonts/fredoka.woff2" as="font" type="font/woff2" crossorigin>
<style>@font-face{{font-family:"Fredoka";src:url("{up}fonts/fredoka.woff2") format("woff2");font-weight:300 700;font-display:swap}}{CSS}</style>
<script src="/umami.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="top">
  <a class="brand" href="{t['path']}"><img src="{up}images/apps/speakboard/icon.webp" alt="" width="36" height="36">Speakboard</a>
  <nav aria-label="Speakboard"><a href="#pricing">{e(t['price'])}</a><a href="{t['other']}" hreflang="{t['hreflang_other']}" lang="{t['hreflang_other']}">{'Español' if t['lang'] == 'en' else 'English'}</a></nav>
</header>
<main id="main">
  <section class="hero"><div class="col">
    <p class="kicker">{e(t['plat'])}</p>
    <h1>{e(first)} <span class="em">{e(rest)}{UNDERLINE}</span></h1>
    <p class="lead">{e(t['lead'])}</p>
    {btns}
    <p class="note">{e(t['macn'])}</p>
    {MASCOT}
  </div></section>
  <section class="how" id="how"><div class="wide"><h2>{e(t['how'])}</h2><ol class="steps">{steps}</ol></div></section>
  <section class="sec priv" id="privacy"><div class="col">{LOCK}<h2>{e(t['priv'])}</h2><p>{e(t['privp'][0])}</p><p>{e(t['privp'][1])} <a href="{t['privu']}">{e(t['privl'])}</a></p></div></section>
  <section class="sec" id="pricing"><div class="wide"><h2>{e(t['price'])}</h2><div class="plans">
    <div class="plan"><h3>{e(t['free'])}</h3><p class="price">$0</p><ul>{li(t['freeli'])}</ul></div>
    <div class="plan"><h3>{e(t['pro'])}</h3><p class="price">$5.99 <small>{e(t['mo'])}</small></p><ul>{li(t['proli'])}</ul></div>
    <div class="plan best"><h3>{e(t['proa'])}</h3><p class="price">$29.99 <small>{e(t['yr'])}</small></p><ul>{li(t['annli'])}</ul></div>
  </div><p class="pnote">{e(t['pn'])}</p>{btns}</div></section>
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


def main():
    for t, p in ((T["en"], "speakboard/index.html"), (T["es"], "speakboard/es/index.html")):
        open(p, "w", encoding="utf-8").write(page(t))
        print(p)


if __name__ == "__main__":
    main()
