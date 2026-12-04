"""Simon Willison Guides listing scraper."""
import re
from datetime import datetime, timezone

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md_convert

from simon_daily.io import save_post, get_post_dir
from simon_daily.translate import translate_post
from simon_daily.sources import SOURCES, slugify

_UA = "Mozilla/5.0 (compatible; simon-daily/1.0)"
_BASE = "https://simonwillison.net"


def _parse_guides_listing(soup):
    """Return chapter URLs from the guides index (guide index pages excluded)."""
    urls = []
    seen = set()
    for a in soup.select('#primary a[href^="/guides/"]'):
        href = a.get("href", "")
        parts = [p for p in href.split("/") if p]
        if len(parts) < 3:  # /guides/<guide>/<chapter>/ only
            continue
        url = _BASE + href
        if url not in seen:
            seen.add(url)
            urls.append(url)
    return urls


def _guide_extract_article(url):
    """Fetch a guide chapter and return (title, date_display, markdown)."""
    try:
        resp = requests.get(url, timeout=25, headers={"User-Agent": _UA})
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        title_el = soup.select_one("h2.archive-h2") or soup.select_one("#primary h1")
        body_el = soup.select_one("div.note") or soup.select_one("#primary")
        if not title_el or not body_el:
            return None

        # Fallback body (#primary) carries navigation blocks; div.note does not.
        for tag in body_el.select(".metabox, .series-info, script, style, nav"):
            tag.decompose()

        updated = soup.select_one('meta[property="og:updated_time"]')
        pub = (
            datetime.fromtimestamp(int(updated["content"]), timezone.utc)
            if updated and updated.get("content", "").isdigit()
            else datetime.now(timezone.utc)
        )

        content = md_convert(str(body_el), heading_style="ATX", strip=["img", "figure"])
        content = re.sub(r"\n{3,}", "\n\n", content).strip()
        return title_el.get_text(strip=True), pub.strftime("%Y-%m-%d %H:%M UTC"), content
    except Exception as e:
        print(f"    [ERROR] Failed to extract guide: {e}")
        return None


def _existing_links(post_dir):
    links = set()
    for f in post_dir.glob("*.md"):
        if ".zh-cn" in f.name or ".zh." in f.name or f.name.endswith(".summary.md"):
            continue
        head = f.read_text(encoding="utf-8")[:2000]
        m = re.search(r'(?m)^originalLink:\s*["\']([^"\']+)', head) \
            or re.search(r'\*\*Link:\*\*\s*(\S+)', head)
        if m:
            links.add(m.group(1).rstrip("/"))
    return links


def fetch_from_listing_simon_guides(lang_code="zh-cn", model=None, no_translate=False):
    """Fetch guide chapters by scraping the guides index."""
    src = SOURCES["simon_guides"]
    url = src["listing_url"]
    print(f"Scraping Simon Willison Guides listing from {url} ...")

    try:
        resp = requests.get(url, timeout=25, headers={"User-Agent": _UA})
        resp.raise_for_status()
    except Exception as e:
        print(f"  [ERROR] Failed to fetch listing: {e}")
        return 1

    articles = _parse_guides_listing(BeautifulSoup(resp.text, "html.parser"))
    print(f"Found {len(articles)} guide chapters")

    post_dir = get_post_dir("simon_guides")
    existing = _existing_links(post_dir)

    saved = []
    translated = []

    for i, art_url in enumerate(articles):
        print(f"\n  [{i+1}/{len(articles)}] {art_url}")
        if art_url.rstrip("/") in existing:
            print("    [SKIP] Already saved")
            continue

        result = _guide_extract_article(art_url)
        if result is None:
            print("    [SKIP] Failed to fetch content")
            continue
        title, date_display, content = result

        md = (
            f"# {title}\n\n"
            f"**Date:** {date_display}\n"
            f"**Link:** {art_url}\n"
            f"\n---\n\n{content}\n"
        )
        filepath = save_post(date_display[:10], md, title, "simon_guides")
        if filepath:
            saved.append(filepath)

    if not no_translate and saved:
        print(f"\nTranslating {len(saved)} new posts...")
        for fp in saved:
            zh = translate_post(fp, lang_code=lang_code, model=model)
            if zh:
                translated.append(zh)

    print(f"\nDone: {len(saved)} saved, {len(translated)} translated")
    return 0
