"""Anthropic Engineering listing scraper."""
import re
import sys
from datetime import datetime, timezone

import requests
from bs4 import BeautifulSoup

from simon_daily.content import fetch_article_content
from simon_daily.io import save_post, get_post_dir
from simon_daily.translate import translate_post
from simon_daily.sources import SOURCES, slugify
from simon_daily.scrapers.anthropic_common import (
    fetch_anthropic_listing, clean_article_content, existing_article_slugs,
)


def _parse_anthropic_engineering_listing(soup, base_url="https://www.anthropic.com"):
    """Parse the Anthropic engineering blog listing for article URLs."""
    articles = []
    seen = set()
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.startswith("/engineering/") and href != "/engineering/" and href not in seen:
            title_el = a.find("h2") or a.find("h3")
            title = title_el.get_text(strip=True) if title_el else ""
            if title:
                seen.add(href)
                articles.append({
                    "url": f"{base_url}{href}",
                    "title": title,
                })
    return articles


def _extract_anthropic_engineering_date(url):
    """Extract the publication date from an Anthropic engineering article page."""
    try:
        resp = requests.get(url, timeout=20, headers={
            "User-Agent": "Mozilla/5.0 (compatible; simon-daily/1.0)"
        })
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        # Prefer JSON-LD datePublished (ISO); visible text uses abbreviated months.
        m = re.search(r'"datePublished"\s*:\s*"(\d{4}-\d{2}-\d{2})', resp.text)
        if m:
            return datetime.fromisoformat(m.group(1))
        text = soup.get_text(" ")
        m = re.search(r'(\w{3,9})\.?\s+(\d{1,2}),?\s*(\d{4})', text)
        if m:
            month, day, year = m.groups()
            months = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
                      "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}
            m_num = months.get(month[:3].lower())
            if m_num:
                return datetime(int(year), m_num, int(day))
        return None
    except Exception as e:
        print(f"  [WARN] Failed to extract date from {url}: {e}", file=sys.stderr)
        return None


def fetch_from_listing_anthropic_engineering(lang_code="zh-cn", model=None, no_translate=False, max_articles=None):
    """Fetch all Anthropic Engineering articles."""
    url = "https://www.anthropic.com/engineering"
    print(f"Scraping Anthropic Engineering listing from {url} ...")
    articles = fetch_anthropic_listing("team-engineering")
    print(f"Found {len(articles)} articles")

    articles = articles[:max_articles] if max_articles else articles

    post_dir = get_post_dir("anthropic-engineering")
    existing_slugs = set()
    for f in post_dir.glob("*.md"):
        if ".zh-cn" not in f.name and ".zh." not in f.name:
            existing_slugs.add(f.stem)
    existing_links = existing_article_slugs(post_dir)

    new_count = 0
    saved = []
    translated = []

    for i, art in enumerate(articles):
        print(f"\n  [{i+1}/{len(articles)}] {art['title'][:60]}")

        date_str = art["date_str"]
        try:
            pub_date = datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            print(f"    [SKIP] Could not parse date: {date_str!r}")
            continue

        safe_title = slugify(art["title"])
        slug = f"{date_str}-{safe_title}"
        if slug in existing_slugs or art["url"].rstrip("/").rsplit("/", 1)[-1].lower() in existing_links:
            print(f"    [SKIP] Already saved")
            continue

        full_content = fetch_article_content(art["url"])
        if not full_content:
            print(f"    [SKIP] Failed to fetch content")
            continue

        content = clean_article_content(full_content)

        md = f"""# {art['title']}

**Date:** {pub_date.strftime('%Y-%m-%d %H:%M UTC')}
**Link:** {art['url']}

---

{content}
"""
        filepath = save_post(date_str, md, art["title"], "anthropic-engineering")
        if filepath:
            saved.append(filepath)
            new_count += 1

    if not no_translate and saved:
        print(f"\nTranslating {len(saved)} new posts...")
        for fp in saved:
            zh = translate_post(fp, lang_code=lang_code, model=model)
            if zh:
                translated.append(zh)

    print(f"\nDone: {new_count} new, {len(saved)} saved, {len(translated)} translated")
    return 0
