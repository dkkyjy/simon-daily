# Repository Guidelines

## Project Overview

Multi-source blog ETL for 10 English blogs. Fetches posts (Atom/RSS feed or HTML listing scrape), converts bodies to Markdown, stores them under `posts/<source>/`, and optionally translates to Chinese or summarizes via the external `fabric-ai` CLI. A FastAPI backend serves the saved files; a Vite/React SPA reads that API. A separate, opt-in pipeline copies Chinese translations into a personal Astro site.

State is the filesystem only: no database, no cache, no manifest. Dedup is file existence.

## Architecture & Data Flow

```
fetch.py ─► simon_daily/cli.py ─┐
daily_task.py ─► deploy.py ─────┤
server.py ──────────────────────┤
                                ▼
                    simon_daily/__init__.py  (facade; re-exports public API)
                                ▼
                     fetcher.fetch / fetch_from_listing
                        │                        │
             feed_url present?                no feed_url
                        ▼                        ▼
         formatters.format_post        scrapers/<source>.py
                        ▼                        ▼
              content.fetch_article_content (requests + bs4 + markdownify)
                        ▼
                 io.save_post  ─►  posts/<dir>/<YYYY-MM-DD>-<slug>.md
                        ▼
              translate.translate_post ─►  <same>.zh-cn.md   (fabric subprocess)
```

Dependency layering (all imports absolute, `simon_daily.*`; no cycles):

```
sources  ──► io, content ──► formatters ──► fetcher ──► cli / server / deploy
   └─────► scrapers/* ─────────────────────────┘
```

- `simon_daily/__init__.py` eagerly imports the whole graph, so any `import simon_daily` pulls in `requests`, `bs4`, `markdownify`.
- `deploy.py` and `sync_simon_to_site.py` write to an external repo at `~/storage/github/ac-site-template/src/content/blog/`.
- Deployment is **disabled by default**: `SIMON_SITE_DEPLOY` must be `1/true/yes/on` for copy/restart/push. `daily_task.py` still fetches and translates all 11 sources.

### Fetch dispatch

- `SOURCES[key]["feed_url"]` non-empty → feed path (`fetch`); empty → `fetch_from_listing`.
- `fetch_from_listing` hard-routes `claude`, `anthropic-research`, `anthropic-engineering`, `openai-research`, `openai-news`, and `simon_guides`. Every other listing source falls through to a generic scraper that expects Addy Osmani's `article.card` / `time.card-date` / `h3.card-title` markup and hardcodes `https://addyosmani.com` for relative links — add a dedicated scraper + dispatch branch for any new listing source.
- `days` only applies to feeds. Listing mode filters by `year` (default current UTC year); CLI `--listing` pins `2026`.

### Post files and dedup

```
posts/<source dir>/<YYYY-MM-DD>-<slug(title)>.md          # original
posts/<source dir>/<YYYY-MM-DD>-<slug(title)>.zh-cn.md    # translation
posts/<source dir>/<YYYY-MM-DD>-<slug(title)>.summary.md  # summary
```

- `save_post` returns `None` when the target filename already exists; that is the primary dedup. Slug collisions within a source silently skip.
- `list_posts` ignores `.zh-cn`, `.zh.`, and `.summary` stems. It dedups across sources by normalized `**Link:**` only when no `source` filter is given (Google feeds syndicate the same post).
- Titles come from line 1 (`# `), so files with frontmatter before the H1 (e.g. some `posts/simon_guides/`) display as their slug.
- Translation headers are localized (`**日期：**`, `**链接：**`, `**标签：**`). `deploy.py` and `sync_simon_to_site.py` regex those exact strings — change all three together.

### Known traps (verified against code)

- `server.py` defaults to port 8081 (`python server.py` or `python server.py 8080`); Vite proxies `/api` to 8081. The launchd supervisor runs the backend on 8080 and serves the built `ui/dist` SPA.
- `days` applies only to feeds. Listing scrapers sync their full listing and filter by year (default current UTC year); CLI `--listing` pins `2026`.
- Feed-written posts before the `textwrap` fix have 8-space-indented header lines; new posts are flush-left. Both parse correctly, so do not bulk-rewrite history.

## Key Directories

| Path | Purpose |
|---|---|
| `simon_daily/` | Python package: registry, fetch orchestration, disk I/O, fabric wrappers, deploy |
| `simon_daily/scrapers/` | One listing scraper per site; add here + register in `simon_daily/fetcher.py` and `simon_daily/scrapers/__init__.py` |
| `posts/<source>/` | Committed Markdown corpus (originals + `.zh-cn` + `.summary`) |
| `posts/agentic_engineering_patterns/` | Manually maintained wiki; not a `SOURCES` entry |
| `posts/monthly-newsletter-archive/` | Nested git repo (`simonw/monthly-newsletter-archive`) with its own `sync.sh`/`index.json` |
| `ui/src/` | React entry, API client, components |
| `ui/dist/` | Production SPA build, served by FastAPI if present at startup |
| `docs/superpowers/` | Historical refactor spec/plan (2026-07); useful context, not authoritative |
| `.venv/` | Local Python environment |

## Development Commands

Dependencies are not declared in any manifest; install manually:

```bash
source .venv/bin/activate
pip install feedparser requests beautifulsoup4 markdownify fastapi uvicorn
# fabric-ai (or fabric) must be on PATH for translation/summarization
```

Fetch / translate / summarize:

```bash
python fetch.py                                     # simon, 1 day, translate
python fetch.py --source addy --days 3
python fetch.py --source claude --no-translate
python fetch.py summarize --source claude
python fetch.py translate-remaining --source claude
python fetch.py fetch-all-anthropic
python fetch.py --lang ja-jp --model gpt-4o
```

Backend + UI:

```bash
python server.py 8081                  # API + built SPA on 127.0.0.1:8081
cd ui && npm install && npm run dev    # Vite :5173, proxies /api → :8081
cd ui && npm run build                 # tsc -b && vite build → ui/dist/
```

`ui/package.json` depends on `animal-island-ui` via `file:../../animal-island-ui`; install/build fails if that sibling repo is absent.

Daily pipeline (all 11 sources):

```bash
python daily_task.py [--days N] [--dry-run] [--no-deploy] [--no-restart] [--no-push]
SIMON_SITE_DEPLOY=1 python daily_task.py   # enable Astro copy/restart/push
```

## Code Conventions & Common Patterns

- **Registry as config.** `SOURCES` in `simon_daily/sources.py` is the source of truth: `name`, `author` (unused), `feed_url`, `dir`, `feed_type` (`atom|rss|listing`), `home_url`, `listing_url`. Read config from it; never hardcode source names in callers.
- **Paths from code, not cwd.** `BASE_DIR = Path(__file__).resolve().parent.parent`; post paths derive from `get_post_dir(source_key)`.
- **Soft failures.** Batch loops print `[SKIP]` / `[WARN]` / `[ERROR]` and continue. Missing `fabric-ai` is a soft skip (translate) or `None` (summarize), never a crash. Scrapers skip an article on fetch failure.
- **Fabric is a subprocess.** `fabric-ai -p translate --suppress-think -v lang_code:<lang> -r`, full Markdown on stdin, output written to `<stem>.<lang>.md`. `post_process` strips leaked think blocks/instructions and restores localized tag labels. `FABRIC_TIMEOUT` (default 3600 s) applies to translation; summary is hardcoded to 180 s.
- **Server concurrency.** Only `POST /api/fetch/{source}` and `POST /api/translate/{slug}` spawn bare daemon threads and return `{"status":"started"}`; there is no job ID or status endpoint. Summary generation is synchronous and can block ~180 s.
- **UI patterns.** React 18 function components; `useState`/`useEffect` in `App.tsx`; all API calls through typed helpers in `ui/src/api.ts` (`BASE = '/api'`). `MarkdownRenderer.tsx` is hand-rolled (no markdown library) and supports a limited subset; its Tailwind class names are inert because Tailwind is not installed.
- **UI/log copy is Chinese.** Keep user-facing strings in Chinese when editing the server or UI.
- **Adding a source:** add a `SOURCES` entry → add `scrapers/<name>.py` if listing-based → add the dispatch branch in `simon_daily/fetcher.py` → export it from `simon_daily/scrapers/__init__.py` and `simon_daily/__init__.py` → add to `DEPLOY_SOURCES` if it should publish → verify with `python fetch.py --source <key> --no-translate` before translating.

## Important Files

| File | Role |
|---|---|
| `fetch.py` | Thin CLI wrapper → `simon_daily.cli.main` |
| `daily_task.py` | Thin wrapper → `simon_daily.deploy.daily_main` |
| `server.py` | FastAPI app; static SPA mount; positional port argument |
| `simon_daily/sources.py` | `SOURCES` registry, `BASE_DIR`, `slugify`, `get_post_dir`, `published_or_updated` |
| `simon_daily/fetcher.py` | `fetch`, `fetch_from_listing`, feed retry/UA, generic listing scraper |
| `simon_daily/io.py` | `save_post`, `list_posts`, `get_post` (unused), `read_post_content`, dedup |
| `simon_daily/formatters.py` | Atom/RSS entry → post Markdown |
| `simon_daily/content.py` | URL → Markdown; picks largest text container |
| `simon_daily/translate.py` | fabric translate/summarize, artifact cleanup |
| `simon_daily/cli.py` | Argparse flags and subcommands |
| `simon_daily/scrapers/simon_guides.py` | Guides index scrape; `h2.archive-h2` + `div.note`, dedup by `originalLink` |
| `simon_daily/deploy.py` | Daily orchestration, Astro copy/push/restart, `SIMON_SITE_DEPLOY` gate |
| `simon_daily/sync_simon_to_site.py` | Manual one-shot publisher for `simon` + `anthropic-engineering` |
| `ui/src/App.tsx`, `ui/src/api.ts` | UI state/layout and typed API client |
| `ui/vite.config.ts` | Dev port 5173, `/api` proxy → 8081 |
| `daily-task-wrapper.sh` | Cron wrapper (`python3 daily_task.py --no-restart`) |
| `.github/workflows/fetch.yml` | Twice-daily Simon-only fetch, bot commit of `posts/` |

## Runtime/Tooling Preferences

- Python 3.14 local virtualenv (`.venv`); CI uses unpinned `3.x`. `pip` only — no `requirements.txt`, `pyproject.toml`, lockfile, or packaging metadata.
- UI: npm (`ui/package-lock.json`, lockfile v3), React 18.3, Vite 6, TypeScript 5.9 strict (`noEmit`). No Node version pin; Vite requires Node `^18 || ^20 || >=22`.
- External tools: `fabric-ai`/`fabric` on PATH; `git`, `npx`, `lsof`, `curl` for deployment. The Astro target repo uses Node 20 + pnpm 9.
- Environment variables: `SIMON_SITE_DEPLOY` (site writes, default off), `FABRIC_TIMEOUT` (translate timeout seconds), `PATH` (Homebrew dirs appended by `deploy.setup_env`).
- No linter, formatter, pre-commit hook, or `.editorconfig`. Match surrounding style: PEP 8-ish Python, 4 spaces; TypeScript 2 spaces, single quotes, semicolons.

## Testing & QA

There is **no automated test suite, no lint/typecheck script, and no test CI**. Verification is manual and must be scoped to the change:

```bash
# import smoke (fastest signal after Python edits)
python -c "from simon_daily import SOURCES, fetch, list_posts; print('ok')"

# targeted fetch without fabric dependency
python fetch.py --source simon --no-translate

# backend smoke
python server.py 8081 &
curl -s http://127.0.0.1:8081/api/sources

# frontend typecheck + build (the only TS check)
cd ui && npm run build
```

- Prefer a single-source, `--no-translate` fetch when validating scraper/registry changes; do not run the full 11-source daily task.
- CI is not a correctness gate: `fetch.yml` runs only the Simon feed path twice daily and commits `posts/` with `github-actions[bot]`. Treat a green run as evidence for that path only.
- For UI changes, verify in a browser against `npm run dev` + `server.py 8081`; there is no unit-test harness.
