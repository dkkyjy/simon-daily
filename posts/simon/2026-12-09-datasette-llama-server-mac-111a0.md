# datasette-llama-server-mac 1.1.1a0

**Date:** 2026-12-09 22:58 UTC
**Link:** https://simonwillison.net/2026/Dec/9/datasette-llama-server-mac/
**Tags:** llama-cpp, datasette, uv

---

> *Feed summary: Release: datasette-llama-server-mac 1.1.1a0
        A cheeky little plugin that bundles the latest complied macOS binary of llama-server from llama.cpp - I built this so I could include this uvx one-l*

9th December 2026

[Release](/elsewhere/release/)
[datasette-llama-server-mac 1.1.1a0](https://github.com/datasette/datasette-llama-server-mac/releases/tag/1.1.1a0)
— llama-server Apple Silicon packaged for Datasette Agent

A cheeky little plugin that bundles the latest complied macOS binary of `llama-server` from [llama.cpp](https://github.com/ggml-org/llama.cpp) - I built this so I could include this `uvx` one-liner in my [demo video](https://simonwillison.net/2026/Dec/9/running-local-llms/) and have it start a working Datasette + Datasette Agent + `llama-server` combination with a single command:

```
uvx --with datasette-llama-server-mac \
  --with datasette-apps --with datasette-agent \
  datasette --root --internal internal.db
```

Running that command on a Mac should bring up a Datasette server that runs the bundled `llama-server` binary and provides a UI for installing and running local models.

Posted [9th December 2026](/2026/Dec/9/) at 10:58 pm
