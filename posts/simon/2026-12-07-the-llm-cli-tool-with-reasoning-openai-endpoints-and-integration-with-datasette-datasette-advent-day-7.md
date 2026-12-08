# The LLM CLI tool with reasoning, OpenAI endpoints, and integration with Datasette (Datasette Advent Day 7)

**Date:** 2026-12-07 23:57 UTC
**Link:** https://simonwillison.net/2026/Dec/7/llm/
**Tags:** youtube, ai, datasette, openai, generative-ai, llms, llm, datasette-agent

---

> *Feed summary: The LLM CLI tool with reasoning, OpenAI endpoints, and integration with Datasette (Datasette Advent Day 7)
I've expanded the scope of my advent calendar series to include other projects in the wider D*

7th December 2026 - Link Blog

**[The LLM CLI tool with reasoning, OpenAI endpoints, and integration with Datasette (Datasette Advent Day 7)](https://www.youtube.com/watch?v=Sseapp4W3yk)**. I've expanded the scope of my [advent calendar series](https://datasette.io/advent) to include other projects in the wider Datasette ecosystem, so today's video is about [LLM](https://llm.datasette.io/).

I demonstrate the two biggest features to land in LLM this year, both [from LLM 0.32 in August](https://llm.datasette.io/en/stable/changelog.html#openai-responses-api-and-reasoning).

The first is reasoning support: LLM can now display reasoning tokens from models as grey text on standard error, and those get logged and made available via the Python API as well.

The second is the [llm openai endpoint](https://llm.datasette.io/en/stable/other-models.html#run-against-an-endpoint-without-configuring-it) command, which can be. used to run prompts against any OpenAI-compatible API endpoint in a single command. Thanks to `uvx` you don't even need to install LLM first. Here's the command I use in the video to have Qwen 4 35B-A3B running locally via `llama-server` describe [a photograph](https://static.simonwillison.net/static/2026/pelicans.jpg) I took of some pelicans:

```
uvx llm openai endpoint http://localhost:8080/v1 \
  --model Qwen4-35B-A3B \
  'describe this photo' -a pelicans.jpg --responses
```

The video also includes a demo of a feature I adde [to datasette-llm](https://github.com/datasette/datasette-llm) today: an interface for managing with models are available within LLM for which purposes.

Posted [7th December 2026](/2026/Dec/7/) at 11:57 pm
