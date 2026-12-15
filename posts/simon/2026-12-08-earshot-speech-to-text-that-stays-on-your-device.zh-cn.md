# Earshot：留在你设备上的语音转文字工具

**日期：** 2026-12-08 22:38 UTC
**链接：** https://simonwillison.net/2026/Dec/8/earshot/
**标签：** ai, webassembly, generative-ai, llms, claude, cohere, coding-agents, speech-to-text

---

> *内容摘要：Earshot：留在你设备上的语音转文字工具
我昨天写了关于 Cohere Transcript 2 Nano 的文章，以及如何让它在 Mac 上实现实时转录。那个模型仍然有 933M*

# [Simon Willison 的网络日志](/)

[新闻通讯](/newsletters/)

**赞助方：** Oracle——给你的 AI 一个所有工具都能通过 MCP 共享的第二大脑。[打造你自己的](https://fandf.co/4jjPySW)

2026 年 12 月 8 日 - 链接博客

**[Earshot：留在你设备上的语音转文字工具](https://robert.wittams.com/posts/earshot/)**（[来源](https://twitter.com/rjwittams/status/2130394749550924055 "@rjwittams")）我[昨天写了关于 Cohere Transcript 2 Nano 的文章](https://simonwillison.net/2026/Dec/7/transcribe-2/)，以及如何让它在 Mac 上实现实时转录。不过那个模型仍然有 933MB，所以在浏览器中用 WebAssembly 运行还是太大了……

……至少我原本是这么想的。Robert Wittams 使用 Opus 5.5 帮助[将模型移植到 ONNX](https://huggingface.co/rjwittams/cohere-transcribe-2-nano-onnx-q4)，并将其量化到 4 位，把体积缩减到了约 290 MB。然后他在浏览器中成功运行了它——这是 [Hugging Face Spaces 演示](https://huggingface.co/spaces/rjwittams/earshot)，它在我 iPhone 的 Mobile Safari 上加载并成功通过该模型运行了实时转录！

发布于 [2026 年 12 月 8 日](/2026/Dec/8/) 晚上 10:38

## 近期文章

* [一个通过 Cohere Transcribe 2 运行实时转录的网页应用](/2026/Dec/7/transcribe-2/) - 2026 年 12 月 7 日
* [Lenny 的播客：编程已经解决了——接下来我们做什么？](/2026/Nov/29/lennys-podcast/) - 2026 年 11 月 29 日
* [代码驱动的 AI 插图比专用图像模型生成的图像更有用](/2026/Nov/28/code-driven-ai-illustrations/) - 2026 年 11 月 28 日
* [十二个月内的三个 LLM 拐点](/2026/Nov/24/llm-inflection-points/) - 2026 年 11 月 24 日

这是 Simon Willison 的一篇**链接博文**，发布于 [2026 年 12 月 8 日](/2026/Dec/8/)。

[ai
2,354](/tags/ai/)
[webassembly
140](/tags/webassembly/)
[generative-ai
2,089](/tags/generative-ai/)
[llms
2,053](/tags/llms/)
[claude
334](/tags/claude/)
[cohere
8](/tags/cohere/)
[coding-agents
274](/tags/coding-agents/)
[speech-to-text
24](/tags/speech-to-text/)

### 每月简报

赞助我 **每月 10 美元**，即可获得当月最重要的 LLM 进展的精选邮件摘要。

付钱让我给你发更少的内容！

[赞助并订阅](https://github.com/sponsors/simonw/)

* [信息披露](/about/#disclosures)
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
