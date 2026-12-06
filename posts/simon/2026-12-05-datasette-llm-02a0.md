# datasette-llm 0.2a0

**Date:** 2026-12-05 23:12 UTC
**Link:** https://simonwillison.net/2026/Dec/5/datasette-llm/
**Tags:** llm, datasette, generative-ai, datasette-agent, ai, llms

---

> *Feed summary: Release: datasette-llm 0.2a0
        Installing Datasette Agent always pulls in the datasette-llm dependency, which itself pulls in LLM.
datasette-llm now adds a datasette llm sub-command to Datasette*

5th December 2026

[Release](/elsewhere/release/)
[datasette-llm 0.2a0](https://github.com/datasette/datasette-llm/releases/tag/0.2a0)
— LLM integration plugin for other plugins to depend on

Installing Datasette Agent always pulls in the `datasette-llm` dependency, which itself pulls in [LLM](https://llm.datasette.io/).

`datasette-llm` now adds a `datasette llm` sub-command to Datasette which makes all of the standard LLM commands available. This means that you can configure an API key like this:

```
datasette llm keys set openai
# Paste key here
```

Previously you needed to use LLM directly, but if you had installed Datasette using Homebrew or `uv tool install datasette` followed by the plugin then LLM would not be on your `$PATH`.

Posted [5th December 2026](/2026/Dec/5/) at 11:12 pm
