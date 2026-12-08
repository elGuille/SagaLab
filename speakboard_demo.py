"""Owned iPhone demo pages. Both movies show the same example using the app's keyboard UI."""
from pathlib import Path
from html import escape
import json

SITE = "https://aisagalab.com"
PAGES = {
    "en": ("/voice-to-text/demo/", "Dictate a reply on iPhone", "See how an iPhone voice keyboard turns a spoken message into a draft you can check before sending.",
           "Tap the keyboard mic, say your reply, then check the draft before you send.", "Get the iPhone keyboard", "Watch the 10-second example", "Spoken in the demo", "I’ll be there at eight. Want me to save you a seat?", "English", "日本語版"),
    "ja": ("/voice-to-text/ja/demo/", "iPhoneで返信を音声入力する", "キーボードのマイクをタップして、話した言葉を返信の下書きに。音声入力から送信前の確認までを10秒の例で紹介します。",
           "キーボードのマイクをタップして話すと、返信の下書きができます。送る前に、時刻や言葉を読み返せます。", "App Storeでキーボードを見る", "10秒の使用例を見る", "動画で話した言葉", "8時に着くよ。席を取っておこうか？", "日本語", "English"),
}

def build():
    for lang, (path,title,desc,lead,cta,watch,caption,quote,track_name,other_label) in PAGES.items():
        other = "ja" if lang == "en" else "en"
        url = SITE + path
        token = "reply-demo-" + lang
        store = f"https://apps.apple.com/{'jp/' if lang == 'ja' else ''}app/id6834709098?pt=118348020&amp;ct={token}&amp;mt=8"
        alts = "".join(f'<link rel="alternate" hreflang="{code}" href="{SITE}{v[0]}">' for code,v in PAGES.items())
        schema = {"@context":"https://schema.org","@type":"VideoObject","name":title,"description":desc,"contentUrl":url+"dictate-a-reply.mp4","thumbnailUrl":url+"dictate-a-reply.webp","uploadDate":"2026-12-07T21:00:00+09:00","duration":"PT10S","inLanguage":lang}
        html = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | Saga Labs</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{alts}<link rel="alternate" hreflang="x-default" href="{SITE}{PAGES['en'][0]}">
<meta property="og:type" content="video.other"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{url}dictate-a-reply.webp"><meta property="og:url" content="{url}"><meta property="og:video" content="{url}dictate-a-reply.mp4"><meta property="og:video:type" content="video/mp4"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/images/apps/voice-to-text/icon.webp"><link rel="stylesheet" href="/voice-to-text/demo/demo.css"><script src="/umami.js" defer></script><script src="/voice-to-text/demo/demo.js" defer></script><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head>
<body><nav aria-label="Saga Labs"><a href="/"><img src="/images/apps/voice-to-text/icon.webp" width="36" height="36" alt="">Saga Labs</a><a href="{PAGES[other][0]}" hreflang="{other}" lang="{other}">{other_label}</a></nav>
<main><section><h1>{title}</h1><p class="lead">{lead}</p><a id="get-keyboard" class="store" href="{store}">{cta}<span aria-hidden="true"> ↗</span></a>
<details><summary>{caption}</summary><p lang="{lang}">“{escape(quote)}”</p></details></section>
<video aria-label="{watch}" width="660" height="1434" controls playsinline preload="none" poster="dictate-a-reply.webp"><source src="dictate-a-reply.mp4" type="video/mp4"><track default kind="captions" src="dictate-a-reply.vtt" srclang="{lang}" label="{track_name}"><a href="dictate-a-reply.mp4">{watch}</a></video></main></body></html>"""
        Path(path.strip("/"),"index.html").write_text(html+"\n")
