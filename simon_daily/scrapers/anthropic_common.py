"""Shared helpers for Anthropic's JSON listing API (2026 site redesign)."""
import re
import sys

import requests

LISTING_URL = "https://www.anthropic.com/listing/{segment}/default/{page}"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; simon-daily/1.0)"}


def fetch_anthropic_listing(segment, max_pages=50):
    """Return normalized article dicts from /listing/<segment>/default/<page>."""
    articles = []
    seen = set()
    page = 1
    while page <= max_pages:
        url = LISTING_URL.format(segment=segment, page=page)
        try:
            resp = requests.get(url, timeout=25, headers=HEADERS)
            resp.raise_for_status()
            data = resp.json()
        except Exception as e:  # noqa: BLE001
            print(f"  [ERROR] Failed to fetch listing page {page}: {e}", file=sys.stderr)
            break

        for post in data.get("posts") or []:
            slug = (post.get("slug") or {}).get("current", "")
            link = post.get("linkedUrl") or (
                f"https://www.anthropic.com/research/{slug}" if slug else ""
            )
            if link.startswith("/"):
                link = f"https://www.anthropic.com{link}"
            if not link or not post.get("title") or link in seen:
                continue
            seen.add(link)
            articles.append({
                "url": link,
                "title": post["title"],
                "date_str": (post.get("publishedOn") or "")[:10],
            })

        if not data.get("hasNextPage"):
            break
        page += 1
    return articles


def existing_article_slugs(post_dir):
    """Canonical slugs already on disk, so old /engineering/ URLs dedup too."""
    slugs = set()
    for f in post_dir.glob("*.md"):
        if ".zh-cn" in f.name or ".zh." in f.name or f.name.endswith(".summary.md"):
            continue
        m = re.search(r'\*\*Link:\*\*\s*(\S+)', f.read_text(encoding="utf-8")[:3000])
        if m:
            slugs.add(m.group(1).rstrip("/").rsplit("/", 1)[-1].lower())
    return slugs


def clean_article_content(markdown):
    """Drop the skip-link and duplicated page title from fetched markdown."""
    markdown = re.sub(r'^\[Skip to main content\]\([^)]*\)\s*\n*', '', markdown, flags=re.I)
    markdown = re.sub(r'^#\s+.*?\n', '', markdown, count=1)
    return markdown.strip()
