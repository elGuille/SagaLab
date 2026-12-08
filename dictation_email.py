"""English email dictation guide."""
import json
from html import escape

PATH = "blog/best-speech-to-text-apps-for-email-iphone-mac.html"
TITLE = "Best speech-to-text apps for writing email on iPhone and Mac"
DESC = "Dictate a reply in Apple Mail, draft a formal email in Google Docs, or use a dictation keyboard. See which workflow fits and what to check before sending."


def build(render):
    body = """<p>For a quick reply on iPhone, the shortest route is the microphone on the Apple keyboard inside your email draft. On a Mac, Apple Dictation can do the same thing in Mail. A shared draft that needs a colleague’s edits is a different job. Google Docs voice typing lets you start where those edits will happen.</p>
<h2>What should you use for each kind of email?</h2>
<table><thead><tr><th>Email task</th><th>Where to dictate</th><th>What you still do by hand</th></tr></thead><tbody>
<tr><td>Reply to an existing thread on iPhone</td><td>Apple keyboard in Mail</td><td>Check who is on the thread and where your reply starts.</td></tr>
<tr><td>Write a longer email at a Mac</td><td>Apple Dictation in a Mail draft</td><td>Enter the subject separately and attach the files.</td></tr>
<tr><td>Get a second pair of eyes on a sensitive announcement</td><td>Google Docs voice typing on a computer</td><td>Resolve comments before copying the approved text to Mail.</td></tr>
<tr><td>Try a different recognizer in the iPhone compose field</td><td>Saga Labs’ dictation keyboard</td><td>Set up the keyboard and download its speech model first.</td></tr></tbody></table>
<h2>Dictating a useful email involves more than getting the words right</h2>
<p>Imagine a supplier writes, “Can we send the blue samples on Friday?” Open a reply and dictate: “Please send the blue samples on Friday. New paragraph. Hold the green ones until I confirm the delivery address.” Two colors and two different instructions make this a good rehearsal. Check that the paragraph break landed and that “hold” survived. Then choose the recipients and add a subject if you started a new thread. A color or a missing verb matters more here than an extra comma.</p>
<p>On iPhone, tap in the body, then tap the keyboard microphone. If it is missing, look under Settings → General → Keyboard → Enable Dictation. On Mac, look under System Settings → Keyboard → Dictation for its shortcut, then use it with the cursor in Mail. <a href="https://support.apple.com/en-us/guide/iphone/iph2c0651d2/ios">Apple’s iPhone instructions</a> · <a href="https://support.apple.com/en-us/guide/mac-help/mh40584/mac">Mac dictation settings</a></p>
<h2>When a separate draft earns its keep</h2><p>If two people must sign off, open a shared Google Doc on a computer and choose Tools → Voice typing in a supported browser. Ask your reviewer to mark only facts that would change the meaning, such as dates, amounts and commitments. Copy the final paragraphs into the email after review. <a href="https://support.google.com/docs/answer/4492226?hl=en">Google Docs voice typing</a></p>
<p>If Apple repeatedly misses words you use at work, try the same unsent reply with our on-device dictation keyboard. Count how many corrections you need before you would send it. Saga Labs publishes the keyboard. <a href="https://apps.apple.com/app/apple-store/id6834709098?pt=118348020&amp;ct=saga-email-en&amp;mt=8">Keyboard on the App Store</a> · <a href="/blog/dictate-a-text-message-iphone.html">Try the shorter text-message exercise</a></p>"""
    return render_email(render, "en", PATH, TITLE, DESC, body, "December 7, 2026")


JA_PATH = PATH.replace("blog/", "blog/ja/")
JA_TITLE = "iPhoneとMacでメールを音声入力するには？ 返信・長文・共同編集で使い分ける"
JA_DESC = "メールの返信には標準の音声入力、共同で確認する案内にはGoogle ドキュメント。操作手順と、色や納期の誤変換を見つける例文を紹介します。"


def build_ja(render):
    body = """<p>iPhoneでメールにひと言返すなら、返信欄を開いてキーボードのマイクをタップするのが手軽です。Macでも「メール」の本文にカーソルを置けば、そのまま音声入力できます。上司や同僚に文面を確認してもらう案内なら、共有のGoogle ドキュメントで下書きすると、誰がどこを直したか分かります。</p>
<h2>書くメールに合わせて選ぶ</h2>
<table><thead><tr><th>やりたいこと</th><th>音声入力する場所</th><th>送る前の確認</th></tr></thead><tbody>
<tr><td>iPhoneで届いたメールに返信する</td><td>「メール」の返信欄でAppleのキーボードを使う</td><td>宛先と、引用文のどこに返信を書いたか</td></tr>
<tr><td>Macで長めのメールを書く</td><td>「メール」の下書きでMacの音声入力を起動する</td><td>件名を入力したか、ファイルを添付したか</td></tr>
<tr><td>社外向けの案内を二人で校正する</td><td>パソコンで共有のGoogle ドキュメントを開く</td><td>指摘を反映した最終稿をメールに貼り付けたか</td></tr>
<tr><td>仕事で使う言葉を別の認識モデルで試す</td><td>iPhoneの返信欄でSaga Labsの音声入力キーボードを使う</td><td>キーボードの設定とモデルのダウンロードが済んでいるか</td></tr></tbody></table>
<h2>色と納期を間違えないか、送信前の下書きで試す</h2>
<p>取引先から「青の見本は金曜に発送してよろしいですか」と聞かれたとします。返信欄に「青い見本は金曜日に発送してください。緑の見本は、納品先を確認するまでお待ちください」と吹き込みます。二つの指示の間で段落を変え、読み返してください。「緑の見本」まで金曜発送に読めてしまうなら、句読点より先にそこを直します。宛先と件名は最後にもう一度確認します。</p>
<p>iPhoneでマイクが見当たらないときは、「設定」→「一般」→「キーボード」で「音声入力を有効にする」を確認します。Macは「システム設定」→「キーボード」→「音声入力」でショートカットを確認してから、「メール」の本文で使います。<a href="https://support.apple.com/ja-jp/guide/iphone/iph2c0651d2/ios">iPhoneでの手順</a> · <a href="https://support.apple.com/ja-jp/guide/mac-help/mh40584/mac">Macでの手順</a></p>
<h2>共同で確認するメールは、文書を共有してから話す</h2>
<p>対応ブラウザで共有のGoogle ドキュメントを開き、「ツール」→「音声入力」を選びます。日付、金額、納品の約束など、違うと困る箇所を相手にコメントしてもらい、確認が済んだ段落をメールへ移します。<a href="https://support.google.com/docs/answer/4492226?hl=ja">Googleの音声入力ガイド</a></p>
<p>取引先の名前や製品名が何度も誤変換される場合は、同じ下書きを別のキーボードでも試してみてください。Saga Labsでは、端末内で音声を認識するキーボードを提供しています。送れる状態にするまでに、何か所を手で直したかを比べると、自分の仕事に合うか判断できます。<a href="https://apps.apple.com/jp/app/id6834709098?pt=118348020&amp;ct=saga-email-ja&amp;mt=8">App Storeで見る</a></p>"""
    return render_email(render, "ja", JA_PATH, JA_TITLE, JA_DESC, body, "2026年12月7日")


def render_email(render, lang, path, title, desc, body, date):
    site = "https://aisagalab.com/"
    alternates = "".join(f'<link rel="alternate" hreflang="{code}" href="{site}{target}">\n'
                         for code, target in (("en", PATH), ("ja", JA_PATH), ("x-default", PATH)))
    other, label = (JA_PATH, "日本語") if lang == "en" else (PATH, "English")
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": title,
              "datePublished": "2026-12-07", "inLanguage": lang,
              "author": {"@type": "Organization", "name": "Saga Labs", "url": site},
              "mainEntityOfPage": site + path}
    demo_path = "/voice-to-text/ja/demo/" if lang == "ja" else "/voice-to-text/demo/"
    demo_label = "iPhoneの音声入力を10秒の動画で見る" if lang == "ja" else "Watch a 10-second iPhone dictation example"
    body += f'<p><a href="{demo_path}?utm_source=sagalab">{demo_label}</a></p>'
    article = f'<article><h1>{title}</h1><p class="article-meta">Saga Labs · <time datetime="2026-12-07">{date}</time> · <a href="/{other}">{label}</a></p><div class="article-body">{body}</div></article>'
    return render(path=path, lang=lang, title=title + " | Saga Labs", og_title=title,
                  desc=escape(desc, quote=True), body=article, jsonld=json.dumps(schema, ensure_ascii=False), alternates=alternates)
