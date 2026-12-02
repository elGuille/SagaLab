"""Secondary Dora Video links for eligible editorial pages, during builds or backfills."""
from html import escape, unescape
from hashlib import sha256
import re
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent
MAIN = re.compile(r"(<main\b[^>]*>)(.*?)(</main\s*>)", re.I | re.S)
ARTICLE = re.compile(r"(<article\b[^>]*>)(.*?)(</article\s*>)", re.I | re.S)
META = re.compile(r'<meta\b[^>]*property=["\']og:type["\'][^>]*content=["\']article["\']', re.I)
SCHEMA = re.compile(r'\{\s*"@context"\s*:\s*"https?://schema\.org/?"\s*,\s*"@type"\s*:\s*"(?:BlogPosting|NewsArticle|Article)"', re.I)
DORA_ID = re.compile(r'\b(?:6754180384|com\.sagalabs\.aivideo|(?:www\.)?doravideo\.com|aisagalab\.com/dora)\b', re.I)
DORA_NAME = re.compile(r'\bDora\b|ドーラ|도라\s*(?:AI|비디오)|\bДора\b|\bدورا\b', re.I)
STRIP_BLOCKS = re.compile(r'<(script|style|nav|aside|footer)\b[^>]*>.*?</\1\s*>', re.I | re.S)
SECTION = re.compile(r'<p class="dora-platform-links"[^>]*>.*?</p>\n?', re.S)

def add_dora_links(source: str, site: str, path: str) -> str:
    original = source
    source = SECTION.sub("", source)
    main = MAIN.search(source)
    if not main:
        return original

    article = ARTICLE.search(main[2])
    editorial = META.search(source) if site == "aisagalab" else article
    if not (editorial or SCHEMA.search(source)):
        return original
    content = article[2] if article else main[2]
    content = STRIP_BLOCKS.sub("", content)
    visible = unescape(re.sub(r'<[^>]*>', ' ', content))
    if not (DORA_ID.search(content) or DORA_NAME.search(visible)):
        return original

    page = path.removesuffix("index.html").removesuffix(".html").strip("/")
    safe = re.sub(r"[^a-zA-Z0-9-]+", "-", page).strip("-").lower()
    tag = sha256(page.encode()).hexdigest()[:7]
    prefix = f"{site}-links-"
    apple_ct = f"{prefix}{safe[:39 - len(prefix) - len(tag)]}-{tag}" if site == "aisagalab" else f"{site}-dora"
    ref = urlencode(dict(utm_source=site, utm_medium="blog_android", utm_campaign=page))
    urls = (
        ("Web", "web", "https://doravideo.com/create?" + urlencode(dict(utm_source=site, utm_medium="blog_platform", utm_campaign=page))),
        ("iOS", "ios", "https://apps.apple.com/app/apple-store/id6754180384?" + urlencode(dict(pt="118348020", ct=apple_ct, mt=8))),
        ("Android", "android", "https://play.google.com/store/apps/details?" + urlencode(dict(id="com.sagalabs.aivideo", referrer=ref))),
    )
    links = " · ".join(
        f'<a href="{escape(url, quote=True)}" data-umami-event="dora-blog-link" data-umami-event-platform="{platform}" data-umami-event-slug="{escape(page, quote=True)}">{label}</a>'
        for label, platform, url in urls
    )
    block = f'<p class="dora-platform-links"><strong>Dora Video</strong> · {links}</p>\n'
    position = main.start(2) + article.start(3) if article else main.start(3)
    return source[:position] + block + source[position:]


def backfill(site: str, root: Path = ROOT, apply: bool = True) -> list[str]:
    updated = []
    for file in sorted(root.rglob("*.html")):
        rel = file.relative_to(root)
        if any(part.startswith(".") or part == "node_modules" for part in rel.parts):
            continue
        source = file.read_text(encoding="utf-8")
        result = add_dora_links(source, site, rel.as_posix())
        if result != source:
            updated.append(rel.as_posix())
            if apply:
                file.write_text(result, encoding="utf-8")
    return updated


if __name__ == "__main__":
    import sys
    for path in backfill(sys.argv[1], apply="--apply" in sys.argv[2:]):
        print(path)
