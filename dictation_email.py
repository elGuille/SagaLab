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
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": TITLE,
              "datePublished": "2026-12-07", "inLanguage": "en",
              "author": {"@type": "Organization", "name": "Saga Labs", "url": "https://aisagalab.com/"},
              "mainEntityOfPage": "https://aisagalab.com/" + PATH}
    article = f'<article><h1>{TITLE}</h1><p class="article-meta">Saga Labs · <time datetime="2026-12-07">December 7, 2026</time></p><div class="article-body">{body}</div></article>'
    return render(path=PATH, lang="en", title=TITLE + " | Saga Labs", og_title=TITLE,
                  desc=escape(DESC, quote=True), body=article, jsonld=json.dumps(schema))
