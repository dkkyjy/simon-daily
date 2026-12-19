# datasette-unsafe-root-for-all 0.1a0

**Date:** 2026-12-18 15:33 UTC
**Link:** https://simonwillison.net/2026/Dec/18/datasette-unsafe-root-for-all/
**Tags:** datasette, uv

---

> *Feed summary: Release: datasette-unsafe-root-for-all 0.1a0
        A really simple Datasette plugin - here's the full implementation:
from datasette import hookimpl

@hookimpl
def actor_from_request():
    return {*

18th December 2026

[Release](/elsewhere/release/)
[datasette-unsafe-root-for-all 0.1a0](https://github.com/datasette/datasette-unsafe-root-for-all/releases/tag/0.1a0)
— Extremely unsafe Datasette plugin that treats every request as root, including anonymous requests

A really simple Datasette plugin - here's the full implementation:

```
from datasette import hookimpl

@hookimpl
def actor_from_request():
    return {"id": "root"}
```

I found myself wanting this for my local development servers - running this to get a root session for all requests is useful for testing new plugins:

```
uvx --with datasette-unsafe-root-for-all datasette
```

Posted [18th December 2026](/2026/Dec/18/) at 3:33 pm
