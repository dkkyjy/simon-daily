# 在 Datasette 中运行 Qwen 等本地 LLM 来分析数据并构建自定义应用（降临节第 9 天）

**日期：** 2026-12-09 23:56 UTC
**链接：** https://simonwillison.net/2026/Dec/9/running-local-llms/
**标签：** youtube, ai, datasette, generative-ai, local-llms, llms, qwen, datasette-agent

---

> *信息流摘要：在 Datasette 中运行 Qwen 等本地 LLM 来分析数据并构建自定义应用（降临节第 9 天）
datasette-llama-server 是 Datasette 的一个全新插件，它使用一个 llama-server 子进程（来自*

# [Simon Willison 的网络日志](/)

[新闻通讯](/newsletters/)

**赞助商：** Oracle —— 给你的 AI 一个所有工具都能通过 MCP 共享的第二大脑。[构建你自己的](https://fandf.co/4jjPySW)

2026 年 12 月 9 日 - 链接博客

**[在 Datasette 中运行 Qwen 等本地 LLM 来分析数据并构建自定义应用（降临节第 9 天）](https://www.youtube.com/watch?v=_cUd4W6HMXI)**。[datasette-llama-server](https://github.com/datasette/datasette-llama-server) 是 Datasette 的一个全新插件，它使用一个 `llama-server` 子进程（来自 [llama.cpp](https://github.com/ggml-org/llama.cpp)）来提供本地模型服务，随后可通过 [Datasette Agent](https://agent.datasette.io/) 对其进行提示。

在这个视频中，我演示了这个新插件同时运行 [Qwen 3.5 4B](https://huggingface.co/Qwen/Qwen3.5-4B)（2.7 GB）和 [Qwen 4 35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)（58.8 GB），在 Datasette 中探索数据、回答问题，甚至使用 [Datasette Apps](https://github.com/datasette/datasette-apps) 构建了一个自定义仪表板。

由于这些是本地模型，一旦模型本身安装完成，所有这些都可以在完全离线的状态下运行。

发布于 [2026 年 12 月 9 日](/2026/Dec/9/) 晚上 11:56

## 最新文章

* [dbshare.town 通过 AT Protocol 和 Bluesky 发布 SQLite 数据库](/2026/Dec/9/dbshare-town/) - 2026 年 12 月 9 日
* [一个用于通过 Cohere Transcribe 2 运行实时转录的 Web 应用](/2026/Dec/7/transcribe-2/) - 2026 年 12 月 7 日
* [Lenny 的播客：编程已被攻克——那我们接下来该做什么？](/2026/Nov/29/lennys-podcast/) - 2026 年 11 月 29 日
* [代码驱动的 AI 插图比专用图像模型生成的图像更有用](/2026/Nov/28/code-driven-ai-illustrations/) - 2026 年 11 月 28 日

这是 Simon Willison 的一篇**链接文章**，发布于 [2026 年 12 月 9 日](/2026/Dec/9/)。

[youtube
76](/tags/youtube/)
[ai
2,355](/tags/ai/)
[datasette
1,601](/tags/datasette/)
[generative-ai
2,090](/tags/generative-ai/)
[local-llms
167](/tags/local-llms/)
[llms
2,054](/tags/llms/)
[qwen
65](/tags/qwen/)
[datasette-agent
35](/tags/datasette-agent/)

### 每月简报

每月赞助我 **10 美元**，即可获得一份精选的月度邮件摘要，内容涵盖当月最重要的 LLM 进展。

付钱让我给你发更少的内容！

[赞助并订阅](https://github.com/sponsors/simonw/)

* [披露声明](/about/#disclosures)
* [版本说明](/about/#about-site)
* ©
* [2002](/2002/)
* [2003](/2003/)
* [2004](/2004/)
* [2005](/2005/)
* [2006](/2006/)
* [2007](/2007/)
* [2008](/2008/)
* [2009](/2009/)
* [2010](/2010/)
* [2011](/2011/)
* [2012](/2012/)
* [2013](/2013/)
* [2014](/2014/)
* [2015](/2015/)
* [2016](/2016/)
* [2017](/2017/)
* [2018](/2018/)
* [2019](/2019/)
* [2020](/2020/)
* [2021](/2021/)
* [2022](/2022/)
* [2023](/2023/)
* [2024](/2024/)
* [2025](/2025/)
* [2026](/2026/)
