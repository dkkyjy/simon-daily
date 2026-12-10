# datasette-llama-server 0.1a0

**Date:** 2026-12-09 22:49 UTC
**Link:** https://simonwillison.net/2026/Dec/9/datasette-llama-server/
**Tags:** datasette-agent, llama-cpp, llm, datasette, hugging-face

---

> *Feed summary: Release: datasette-llama-server 0.1a0
        The llama-server binary from the llama.cpp project is a gem - it can serve any GGUF model from Hugging Face with an OpenAI-compatible API (both chat compl*

9th December 2026

[Release](/elsewhere/release/)
[datasette-llama-server 0.1a0](https://github.com/datasette/datasette-llama-server/releases/tag/0.1a0)
— Run llama.cpp llama-server inside Datasette

The [llama-server](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) binary from the [llama.cpp](https://github.com/ggml-org/llama.cpp) project is a gem - it can serve any GGUF model from Hugging Face with an OpenAI-compatible API (both chat completion and responses variations) and a neat JavaScript UI as well.

The server also provides HTTP API endpoints for loading new models and checking on the server status... which enabled this new Datasette plugin.

Install `datasette-llama-server` and Datasette gains a new page for managing a `llama-server` subprocess, including selecting which models are loading and even installing new ones from Hugging Face:

There's a full demo of the plugin in [the latest Datasette Advent calendar video](https://simonwillison.net/2026/Dec/9/running-local-llms/).

Posted [9th December 2026](/2026/Dec/9/) at 10:49 pm
